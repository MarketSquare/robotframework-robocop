from __future__ import annotations

import re
from itertools import pairwise
from typing import TYPE_CHECKING, Any

from robot.api import Token

from robocop.linter import sonar_qube
from robocop.linter.fix import Fix, FixApplicability, FixAvailability, TextEdit
from robocop.linter.rules import FixableRule, Rule, RuleParam, RuleSeverity
from robocop.linter.utils.disablers import may_contain_disablers

if TYPE_CHECKING:
    from robot.parsing.model import Block
    from robot.parsing.model.blocks import Keyword, TestCase
    from robot.parsing.model.statements import SectionHeader, Statement

    from robocop.linter.diagnostics import Diagnostic


BODY_SETTINGS = frozenset(
    {
        Token.DOCUMENTATION,
        Token.METADATA,
        Token.TAGS,
        Token.ARGUMENTS,
        Token.TIMEOUT,
        Token.SETUP,
        Token.TEMPLATE,
        Token.TEARDOWN,
    }
)
NOT_EXECUTED = BODY_SETTINGS | {Token.RETURN, Token.COMMENT, Token.EOL, Token.ERROR}


def is_executed(item: Statement | Block) -> bool:
    """Check if the item is executed in place, for example a keyword call, control structure or template data."""
    return getattr(item, "type", None) not in NOT_EXECUTED


def get_item_order(item: Statement | Block, expected_order: list[str]) -> int | None:
    """Return index of the item in the expected order. All executed items are ordered as the keyword."""
    item_type = Token.KEYWORD if is_executed(item) else item.type
    return expected_order.index(item_type) if item_type in expected_order else None


def report_out_of_order_settings(rule: Rule, node: Keyword | TestCase) -> None:
    """
    Report ``rule`` for every setting or body item that breaks the expected order.

    All issues from the same test case or keyword share one fix, which resolves all of them at once.
    """
    expected_order = rule.sections_order
    max_order_indicator = -1
    fix: Fix | None = None
    fix_created = False
    for subnode in node.body:
        this_node_expected_order = get_item_order(subnode, expected_order)
        if this_node_expected_order is None:
            continue
        if this_node_expected_order < max_order_indicator:
            if not fix_created:
                fix = move_out_of_order_settings_fix(rule, node, rule.checker.source_file.fix_source_lines)
                fix_created = True
            error_node = getattr(subnode, "header", subnode).data_tokens[0]
            rule.report(
                section_name=expected_order[this_node_expected_order],
                recommended_order=", ".join(expected_order),
                node=error_node,
                col=error_node.col_offset + 1,
                end_col=error_node.end_col_offset + 1,
                fix=fix,
            )
        else:
            max_order_indicator = this_node_expected_order


def reorder_settings(body: list[Statement | Block], expected_order: list[str]) -> list[Statement | Block]:
    """
    Return the test case or keyword body with the settings moved to their recommended places.

    Follows the OrderSettings formatter: settings are placed before or after the whole body, together with the comments
    directly above them. Other items keep their relative order, so the execution order never changes.
    If the order does not contain the keyword, settings are only swapped with each other.
    """
    settings: list[tuple[int, list[Statement | Block]]] = []
    # None marks the original place of the setting
    others: list[Statement | Block | None] = []
    comments: list[Statement | Block] = []
    call_order = expected_order.index(Token.KEYWORD) if Token.KEYWORD in expected_order else None
    # comments and empty lines following the settings placed after the body stay at the end
    body_end = 0
    after_seen = False
    for item in body:
        if getattr(item, "type", None) == Token.COMMENT:
            comments.append(item)
            continue
        order = None if is_executed(item) else get_item_order(item, expected_order)
        if order is None:
            others += [*comments, item]
            if is_executed(item) or not after_seen:
                body_end = len(others)
        else:
            after_seen = after_seen or (call_order is not None and order > call_order)
            settings.append((order, [*comments, item]))
            others.append(None)
        comments = []
    others += comments
    settings.sort(key=lambda setting: setting[0])

    if call_order is None:
        ordered = iter(settings)
        return [item for other in others for item in (next(ordered)[1] if other is None else [other])]
    before = [item for order, items in settings if order < call_order for item in items]
    after = [item for order, items in settings if order > call_order for item in items]
    main_body = [item for item in others[:body_end] if item is not None]
    trailing = [item for item in others[body_end:] if item is not None]
    return before + main_body + after + trailing


def has_invalid_settings(body: list[Statement | Block]) -> bool:
    """Check if any setting is invalid. Repeated settings are also parsed as errors."""
    return any(
        item.type == Token.ERROR or (item.type in BODY_SETTINGS and item.errors)
        for item in body
        if hasattr(item, "type")
    )


def get_reordered_lines(node: Keyword | TestCase, expected_order: list[str]) -> list[tuple[int, int]]:
    """
    Return line ranges of the items from the part of the body that needs to be changed, in the recommended order.

    The list is empty if the lines cannot be safely moved, for example if the item is in the same line as the name
    of the test case or keyword. It is also empty if there are invalid or repeated settings: only the first of the
    repeated settings is used, and the execution fails in the line with the invalid one.
    """
    if has_invalid_settings(node.body):
        return []
    # comment in the same line as the name always stays there
    body = [item for item in node.body if item.lineno != node.lineno or getattr(item, "type", None) != Token.COMMENT]
    current = [(item.lineno, item.end_lineno) for item in body]
    reordered = [(item.lineno, item.end_lineno) for item in reorder_settings(body, expected_order)]
    changed = [index for index, (old, new) in enumerate(zip(current, reordered, strict=True)) if old != new]
    if not changed:
        return []
    current = current[changed[0] : changed[-1] + 1]
    if current[0][0] <= node.lineno:
        return []
    if any(following[0] != previous[1] + 1 for previous, following in pairwise(current)):
        return []
    return reordered[changed[0] : changed[-1] + 1]


def move_out_of_order_settings_fix(rule: Rule, node: Keyword | TestCase, source_lines: list[str]) -> Fix | None:
    """
    Create a fix that moves all settings from the test case or keyword to their recommended places.

    The fix is not available if the changed lines contain disablers, because moving the code could change what is
    disabled.
    """
    reordered_lines = get_reordered_lines(node, rule.sections_order)
    if not reordered_lines:
        return None
    lines = [line for start, end in reordered_lines for line in source_lines[start - 1 : end]]
    if may_contain_disablers(lines):
        return None
    start_line = min(start for start, _ in reordered_lines)
    end_line = max(end for _, end in reordered_lines)
    replacement = "".join(line if line.endswith("\n") else f"{line}\n" for line in lines)
    return Fix(
        edits=[TextEdit.replace_lines(rule.rule_id, rule.name, start_line, end_line, replacement)],
        message="Move settings to their recommended places",
        applicability=FixApplicability.SAFE,
    )


def parse_order_comma_sep_list(value: str, mapping: dict[str, Any]) -> list[str]:
    ordered = []
    for item in value.split(","):
        item_lower = item.lower()
        if item_lower not in mapping:
            raise ValueError(f"Invalid value: {item}. Supported values: {', '.join(mapping.keys())}")
        ordered.append(mapping[item_lower])
    return ordered


def parse_keyword_order_param(value: str) -> list[str]:
    mapping = {
        "documentation": Token.DOCUMENTATION,
        "tags": Token.TAGS,
        "arguments": Token.ARGUMENTS,
        "timeout": Token.TIMEOUT,
        "setup": Token.SETUP,
        "keyword": Token.KEYWORD,
        "teardown": Token.TEARDOWN,
    }
    return parse_order_comma_sep_list(value, mapping)


def parse_test_case_order_param(value: str) -> list[str]:
    mapping = {
        "documentation": Token.DOCUMENTATION,
        "metadata": Token.METADATA,
        "tags": Token.TAGS,
        "timeout": Token.TIMEOUT,
        "setup": Token.SETUP,
        "template": Token.TEMPLATE,
        "keyword": Token.KEYWORD,
        "teardown": Token.TEARDOWN,
    }
    return parse_order_comma_sep_list(value, mapping)


def configure_sections_order(value: str) -> dict[str, int]:
    section_map: dict[str, str] = {
        "comments": Token.COMMENT_HEADER,
        "settings": Token.SETTING_HEADER,
        "variables": Token.VARIABLE_HEADER,
        "testcase": Token.TESTCASE_HEADER,
        "testcases": Token.TESTCASE_HEADER,
        "task": "TASK HEADER",
        "tasks": "TASK HEADER",
        "keyword": Token.KEYWORD_HEADER,
        "keywords": Token.KEYWORD_HEADER,
    }
    sections_order: dict[str, int] = {}
    for index, name in enumerate(value.split(",")):
        if name.lower() not in section_map or section_map[name.lower()] in sections_order:
            raise ValueError(f"Invalid section name: `{name}`")
        sections_order[section_map[name.lower()]] = index
    if Token.TESTCASE_HEADER in sections_order:
        sections_order["TASK HEADER"] = sections_order[Token.TESTCASE_HEADER]
    return sections_order


class TestCaseSectionOutOfOrderRule(FixableRule):
    """
    Settings or body in the test case are out of order.

    Sections should be defined in order set by the ``sections_order`` parameter.
    Default order: ``documentation,metadata,tags,timeout,setup,template,keyword,teardown``.

    To change the default order, use the following option:

        robocop check --configure test-case-section-out-of-order.sections_order=comma,separated,list,of,sections

    where section should be a case-insensitive name from the list:

    - documentation
    - metadata
    - tags
    - timeout
    - setup
    - template
    - keyword
    - teardown

    Order of not configured sections is ignored. ``keyword`` stands for the whole body: keyword calls, control
    structures (such as ``FOR`` or ``IF``), variables and template data.

    ``metadata`` refers to the test case ``[Metadata]`` setting, which requires Robot Framework 7.5 or newer.

    The settings can be reordered automatically with the ``--fix`` option. Only the settings are moved: keyword calls,
    control structures and variables always keep their order, so the execution order does not change. Comments directly
    above the setting are moved together with it, the same as in the ``OrderSettings`` formatter. Settings are not
    moved if it would require changing the line with the test case name, if there are invalid or repeated settings, or
    if the lines to change contain disablers such as ``# robocop: off``.

    Incorrect code example:

        *** Test Cases ***
        Keyword After Teardown
            [Documentation]    This is test Documentation
            [Tags]    tag1    tag2
            [Teardown]    Log    abc
            Keyword1

    Correct code:

        *** Test Cases ***
        Keyword After Teardown
            [Documentation]    This is test Documentation
            [Tags]    tag1    tag2
            Keyword1
            [Teardown]    Log    abc

    """

    name = "test-case-section-out-of-order"
    rule_id = "ORD01"
    fix_availability = FixAvailability.ALWAYS
    message = (
        "'{section_name}' is in wrong place of Test Case. "
        "Recommended order of elements in Test Cases: {recommended_order}"
    )
    severity = RuleSeverity.WARNING
    parameters = [
        RuleParam(
            name="sections_order",
            default="documentation,metadata,tags,timeout,setup,template,keyword,teardown",
            converter=parse_test_case_order_param,
            show_type="str",
            desc="order of sections in comma-separated list",
        ),
    ]
    added_in_version = "5.3.0"
    style_guide_ref = ["#test-cases-or-tasks"]
    sonar_qube_attrs = sonar_qube.SonarQubeAttributes(
        clean_code=sonar_qube.CleanCodeAttribute.CONVENTIONAL, issue_type=sonar_qube.SonarQubeIssueType.CODE_SMELL
    )
    deprecated_names = ("0927",)

    def check(self, node: TestCase) -> None:
        if not self.enabled:
            return
        report_out_of_order_settings(self, node)

    def fix(self, diag: Diagnostic, source_lines: list[str]) -> Fix | None:  # noqa: ARG002
        """Return the fix created together with the issue."""
        return diag.fix


class KeywordSectionOutOfOrderRule(FixableRule):
    """
    Settings or body in keyword are out of order.

    Sections should be defined in order set by the ``sections_order`` parameter.
    Default order: ``documentation,tags,arguments,timeout,setup,keyword,teardown``.

    To change the default order use following option:

        robocop check --configure keyword-section-out-of-order.sections_order=comma,separated,list,of,sections

    where section should be case-insensitive name from the list:
    documentation, tags, arguments, timeout, setup, keyword, teardown.
    Order of not configured sections is ignored. ``keyword`` stands for the whole body: keyword calls, control
    structures (such as ``FOR`` or ``IF``), variables and template data.

    The settings can be reordered automatically with the ``--fix`` option. Only the settings are moved: keyword calls,
    control structures and variables always keep their order, so the execution order does not change. Comments directly
    above the setting are moved together with it, the same as in the ``OrderSettings`` formatter. Settings are not
    moved if it would require changing the line with the keyword name, if there are invalid or repeated settings, or
    if the lines to change contain disablers such as ``# robocop: off``.

    Incorrect code example:

        *** Keywords ***
        Keyword After Teardown
            [Tags]    tag1    tag2
            [Teardown]    Log    abc
            Keyword1
            [Documentation]    This is keyword Documentation

    Correct code example:

        *** Keywords ***
        Keyword After Teardown
            [Documentation]    This is keyword Documentation
            [Tags]    tag1    tag2
            Keyword1
            [Teardown]    Log    abc

    """

    name = "keyword-section-out-of-order"
    rule_id = "ORD02"
    fix_availability = FixAvailability.ALWAYS
    message = (
        "'{section_name}' is in wrong place of Keyword. Recommended order of elements in Keyword: {recommended_order}"
    )
    severity = RuleSeverity.WARNING
    parameters = [
        RuleParam(
            name="sections_order",
            default="documentation,tags,arguments,timeout,setup,keyword,teardown",
            converter=parse_keyword_order_param,
            show_type="str",
            desc="order of sections in comma-separated list",
        ),
    ]
    added_in_version = "5.3.0"
    style_guide_ref = ["#keyword"]
    sonar_qube_attrs = sonar_qube.SonarQubeAttributes(
        clean_code=sonar_qube.CleanCodeAttribute.CONVENTIONAL, issue_type=sonar_qube.SonarQubeIssueType.CODE_SMELL
    )
    deprecated_names = ("0928",)

    def check(self, node: Keyword) -> None:
        if not self.enabled:
            return
        report_out_of_order_settings(self, node)

    def fix(self, diag: Diagnostic, source_lines: list[str]) -> Fix | None:  # noqa: ARG002
        """Return the fix created together with the issue."""
        return diag.fix


SECTION_HEADER_PATTERN = re.compile(
    r"^\*+\s*(settings?|variables?|test\s*cases?|tasks?|keywords?|comments?)\s*\**\s*$", re.IGNORECASE
)


def _section_end_line(source_lines: list[str], start_line: int) -> int | None:
    """Return the last line of the section starting at ``start_line``, or ``None`` if it cannot be found."""
    for line_number in range(start_line + 1, len(source_lines) + 1):
        if SECTION_HEADER_PATTERN.match(source_lines[line_number - 1].strip()):
            return line_number - 1
    return len(source_lines)


def move_out_of_order_section_fix(rule: Rule, diag: Diagnostic, source_lines: list[str]) -> Fix | None:
    """Move the reported section above the sections that should follow it."""
    order_id = diag.reported_arguments.get("order_id")
    reported_sections = diag.reported_arguments.get("previous_sections")
    previous_sections: list[tuple[int, int]] = reported_sections if isinstance(reported_sections, list) else []
    if not isinstance(order_id, int):
        return None
    start_line = diag.range.start.line
    end_line = diag.reported_arguments.get("section_end_line")
    if not isinstance(end_line, int) or end_line < start_line:
        end_line = _section_end_line(source_lines, start_line)
    if end_line is None or end_line < start_line:
        return None
    insert_line = None
    for previous_id, previous_start in previous_sections:
        if previous_id > order_id:
            insert_line = previous_start
            break
    if insert_line is None or insert_line >= start_line:
        return None
    block = source_lines[start_line - 1 : end_line]
    if not any(line.strip() for line in block):
        return None
    moved = "".join(line if line.endswith("\n") else line + "\n" for line in block)
    kept = source_lines[insert_line - 1 : start_line - 1]
    replacement = moved + "".join(line if line.endswith("\n") else line + "\n" for line in kept)
    edit = TextEdit.replace_lines(rule.rule_id, rule.name, insert_line, end_line, replacement)
    section_name = str(diag.reported_arguments["section_name"])
    return Fix(
        edits=[edit],
        message=f"Move '{section_name}' to its recommended place",
        applicability=FixApplicability.SAFE,
    )


class SectionOutOfOrderRule(FixableRule):
    """
    Section does not follow the recommended order.

    It's advised to use consistent section orders for readability.

    Default order: ``comments,settings,variables,testcases,keywords``.

    To change the default order, use the following option:

        robocop check --configure section-out-of-order.sections_order=comma,separated,list,of,sections

    The order of not configured sections is ignored.

    The section can be moved to its recommended place automatically with the ``--fix`` option. The fix only runs
    when the section boundaries can be read from the source, that is when the next section header starts at the
    first column.

    Incorrect code example:

        *** Settings ***

        *** Keywords ***

        *** Test Cases ***

    Correct code:

        *** Settings ***

        *** Test Cases ***

        *** Keywords ***

    """

    name = "section-out-of-order"
    rule_id = "ORD03"
    fix_availability = FixAvailability.ALWAYS
    message = "'{section_name}' section header is defined in wrong order: {recommended_order}"
    severity = RuleSeverity.WARNING
    added_in_version = "1.0.0"
    parameters = [
        RuleParam(
            name="sections_order",
            default="settings,variables,testcases,keywords",
            converter=configure_sections_order,
            show_type="str",
            desc="order of sections in comma-separated list",
        )
    ]
    style_guide_ref = ["#sections"]
    sonar_qube_attrs = sonar_qube.SonarQubeAttributes(
        clean_code=sonar_qube.CleanCodeAttribute.CONVENTIONAL, issue_type=sonar_qube.SonarQubeIssueType.CODE_SMELL
    )
    deprecated_names = ("0809",)

    def check(
        self,
        node: SectionHeader,
        previous_order_ids: list[int],
        order_id: int,
        previous_sections: list[tuple[int, int]] | None = None,
        section_end_line: int | None = None,
    ) -> None:
        if not self.enabled or not any(previous_id > order_id for previous_id in previous_order_ids):
            return
        token = node.data_tokens[0]
        self.report(
            section_name=token.value,
            recommended_order=self.section_order_to_str(self.sections_order),
            order_id=order_id,
            previous_sections=previous_sections or [],
            section_end_line=section_end_line,
            node=node,
            end_col=token.end_col_offset + 1,
        )

    def fix(self, diag: Diagnostic, source_lines: list[str]) -> Fix | None:
        """Move the reported section to its recommended place."""
        return move_out_of_order_section_fix(self, diag, source_lines)

    @staticmethod
    def section_order_to_str(order: dict[str, int]) -> str:
        by_index = sorted(order.items(), key=lambda x: x[1])
        name_map = {
            Token.COMMENT_HEADER: "Comments",
            Token.SETTING_HEADER: "Settings",
            Token.VARIABLE_HEADER: "Variables",
            Token.TESTCASE_HEADER: "Test Cases / Tasks",
            "TASK HEADER": "Test Cases / Tasks",
            Token.KEYWORD_HEADER: "Keywords",
        }
        order_str: list[str] = []
        for name, _ in by_index:
            mapped_name = name_map[name]
            if mapped_name not in order_str:
                order_str.append(mapped_name)
        return " > ".join(order_str)
