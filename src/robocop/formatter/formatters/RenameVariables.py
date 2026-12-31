from __future__ import annotations

import re
from enum import Enum
from re import Pattern
from typing import TYPE_CHECKING

from robot.api.parsing import Arguments, Token
from robot.errors import VariableError
from robot.variables.search import search_variable

from robocop.exceptions import InvalidParameterValueError
from robocop.formatter.disablers import skip_if_disabled, skip_section_if_disabled
from robocop.formatter.formatters import Formatter
from robocop.formatter.utils import misc
from robocop.linter.utils.misc import remove_variable_type_conversion
from robocop.parsing.variables import VariableMatches  # type: ignore[attr-defined]

if TYPE_CHECKING:
    from robot.parsing.model.blocks import For, Keyword, Section, TestCase, Try, While
    from robot.parsing.model.statements import (
        If,
        KeywordCall,
        KeywordName,
        LibraryImport,
        Setup,
        Template,
        TemplateArguments,
        TestCaseName,
        Var,
        Variable,
    )


SET_GLOBAL_VARIABLES = {"settestvariable", "settaskvariable", "setsuitevariable", "setglobalvariable"}
SET_LOCAL_VARIABLE = "setlocalvariable"


class RobocopEnumParam(Enum):
    def __str__(self) -> str:
        return str(self.value)


class VariableCase(RobocopEnumParam):
    UPPER = "upper"
    LOWER = "lower"
    IGNORE = "ignore"
    AUTO = "auto"

    @staticmethod
    def configurable_value() -> str:
        return "upper, lower, ignore"


class VariableSeparator(RobocopEnumParam):
    UNDERSCORE = "underscore"
    SPACE = "space"
    IGNORE = "ignore"

    @staticmethod
    def configurable_value() -> str:
        return ", ".join(field.value for field in VariableSeparator)


def is_set_global_variable(keyword: str) -> bool:
    """Check if keyword call is Set Test/Suite/Global keyword."""
    normalized_name = misc.normalize_name(misc.after_last_dot(keyword))
    return normalized_name in SET_GLOBAL_VARIABLES


def is_set_local_variable(keyword: str) -> bool:
    normalized_name = misc.normalize_name(misc.after_last_dot(keyword))
    return normalized_name == SET_LOCAL_VARIABLE


def is_nested_variable(variable: str) -> bool:
    """
    Check if variable name is nested.

    name -> not nested
    ${name} -> not nested
    ${name_${VAR}} -> nested
    """
    match = search_variable(variable, ignore_errors=True)
    if not match.base:
        return False
    match = search_variable(match.base, ignore_errors=True)
    return bool(match.base)


def is_name_hex_or_binary(variable: str) -> bool:
    if "x" in variable:
        base = 16
    elif "b" in variable:
        base = 2
    else:
        return False
    try:
        int(variable, base)
    except ValueError:
        return False
    return True


def resolve_var_name(name: str) -> str:
    r"""Resolve name of the variable from \${name} or $name syntax."""
    name = name.removeprefix("\\")
    if len(name) < 2 or name[0] not in "$@&":
        return name
    if name[1] != "{":
        name = f"{name[0]}{{{name[1:]}}}"  # Add {} brackets around name
    return name


class VariablesScope:
    def __init__(self) -> None:
        self._local: set[str] = set()
        self._global: set[str] = set()

    @staticmethod
    def _get_var_name(variable: str) -> str | None:
        if len(variable) > 1 and variable[0] in "$@&" and variable[1] != "{":
            variable = f"{variable[0]}{{{variable[1:]}}}"
        match = search_variable(variable, ignore_errors=True)
        if match.base is None:  # not a variable, for example [Arguments]    name
            return None
        return remove_variable_type_conversion(match.base)

    def add_global(self, variable: str) -> None:
        var_name = self._get_var_name(variable)
        if not var_name:
            return
        self._global.add(misc.normalize_name(var_name))

    def add_local(self, variable: str, split_pattern: bool = False) -> None:
        """
        Add variable name to local cache.

        If the variable is embedded argument, it can contain pattern we need to ignore (${var:[^pattern]})
        """
        var_name = self._get_var_name(variable)
        if not var_name:
            return
        if split_pattern:
            var_name = var_name.split(":", maxsplit=1)[0]
        self._local.add(misc.normalize_name(var_name))

    def change_scope_from_local_to_global(self, variable: str) -> None:
        """Change the variable scope from local to global by removing it from local cache and adding to global one."""
        var_name = self._get_var_name(variable)
        if not var_name:
            return
        self._local.discard(misc.normalize_name(var_name))
        self._global.add(misc.normalize_name(var_name))

    def is_local(self, variable: str) -> bool:
        return misc.normalize_name(variable) in self._local

    def is_global(self, variable: str) -> bool:
        return misc.normalize_name(variable) in self._global


class RenameVariables(Formatter):
    """
    Rename and normalize variable names.

    Variable names in Settings, Variables, Test Cases and Keywords section are renamed. Variables in arguments are
    also affected.

    Following conventions are applied:

    - variable case depends on the variable scope (lowercase for local variables and uppercase for non-local variables)
    - leading and trailing whitespace is stripped
    - more than 2 consecutive whitespace in name replaced by 1
    - whitespace replaced by _
    - camelCase is converted to snake_case

    Conventions can be configured or switched off using parameters - read more in the documentation.

    Following code:

    ```robotframework
    *** Settings ***
    Suite Setup    ${keyword}

    *** Variables ***
    ${global}    String with {other global}

    *** Test Cases ***
    Test
        ${local}    Set Variable    value
        Log    ${local}
        Log    ${global}
        Log    ${local['item']}

    *** Keywords ***
    Keyword
        [Arguments]    ${ARG}
        Log    ${arg}

    Keyword With ${EMBEDDED}
        Log    ${emb   eded}

    ```

    will be formatted to:

    ```robotframework
    *** Settings ***
    Suite Setup    ${KEYWORD}

    *** Variables ***
    ${GLOBAL}    String with {OTHER_GLOBAL}

    *** Test Cases ***
    Test
        ${local}    Set Variable    value
        Log    ${local}
        Log    ${GLOBAL}
        Log    ${local['item']}

    *** Keywords ***
    Keyword
        [Arguments]    ${arg}
        Log    ${arg}

    Keyword With ${embedded}
        Log    ${emb_eded}

    ```
    """

    ENABLED = False
    HANDLES_SKIP = frozenset({"skip_sections"})
    MORE_THAN_2_SPACES: Pattern[str] = re.compile(r"\s{2,}")
    REPLACE_SPACES: Pattern[str] = re.compile(r"(?<![+\-*|/%=!><&^~]) (?![+\-*|/%=!><&^~])")
    CAMEL_CASE: Pattern[str] = re.compile(r"((?<=[a-z])[A-Z]|(?!^)[A-Z](?=[a-z]))")
    EXTENDED_SYNTAX: Pattern[str] = re.compile(r"(.+?)([^\s\w].+)", re.UNICODE)
    DEFAULT_IGNORE_CASE = {"\\n", "None", "True", "False"}

    def __init__(
        self,
        settings_section_case: str | VariableCase = VariableCase.UPPER,
        variables_section_case: str | VariableCase = VariableCase.UPPER,
        unknown_variables_case: str | VariableCase = VariableCase.UPPER,
        variable_separator: str | VariableSeparator = VariableSeparator.UNDERSCORE,
        convert_camel_case: bool = True,
        ignore_case: str | None = None,
    ) -> None:
        super().__init__()
        self.variable_separator = self.parse_variable_separator(variable_separator)
        self.settings_section_case = self.parse_variable_case("settings_section_case", settings_section_case)
        self.variables_section_case = self.parse_variable_case("variables_section_case", variables_section_case)
        self.unknown_variables_case = self.parse_variable_case("unknown_variables_case", unknown_variables_case)
        self.convert_camel_case = convert_camel_case
        self.ignore_case = self.get_ignored_variables_case(ignore_case)
        self.variables_scope = VariablesScope()

    def parse_variable_case(self, param_name: str, case: str | VariableCase) -> VariableCase:
        try:
            return VariableCase(case)
        except ValueError:
            raise InvalidParameterValueError(
                self.__class__.__name__,
                param_name,
                case,
                f"Invalid case type. Allowed case types are: {VariableCase.configurable_value()}",
            ) from None

    def parse_variable_separator(self, variable_separator: str | VariableSeparator) -> VariableSeparator:
        try:
            return VariableSeparator(variable_separator)
        except ValueError:
            raise InvalidParameterValueError(  # TODO Improve parameter parsing, ie automatic errors
                self.__class__.__name__,
                "variable_separator",
                variable_separator,
                f"Allowed values are: {VariableSeparator.configurable_value()}",
            ) from None

    def get_ignored_variables_case(self, ignore_vars: str | None) -> set[str]:
        if ignore_vars is None:
            return self.DEFAULT_IGNORE_CASE
        ignored_vars = {var.strip() for var in ignore_vars.split(",")}
        return ignored_vars.union(self.DEFAULT_IGNORE_CASE)

    @skip_section_if_disabled
    def visit_Section(self, node: Section) -> Section:  # noqa: N802
        return self.generic_visit(node)

    @skip_if_disabled
    def visit_LibraryImport(self, node: LibraryImport) -> LibraryImport:  # noqa: N802
        for data_token in node.data_tokens[1:]:
            data_token.value = self.rename_value(
                data_token.value, variable_case=self.settings_section_case, is_var=False
            )
        return self.generic_visit(node)

    visit_Tags = visit_DefaultTags = visit_TestTags = visit_ForceTags = visit_Metadata = visit_SuiteSetup = (  # noqa: N815
        visit_SuiteTeardown  # noqa: N815
    ) = visit_TestSetup = visit_TestTeardown = visit_TestTemplate = visit_TestTimeout = visit_VariablesImport = (  # noqa: N815
        visit_ResourceImport  # noqa: N815
    ) = visit_LibraryImport

    @skip_if_disabled
    def visit_Setup(self, node: Setup) -> Setup:  # noqa: N802
        for data_token in node.data_tokens[1:]:
            data_token.value = self.rename_value(data_token.value, variable_case=VariableCase.AUTO, is_var=False)
        return self.generic_visit(node)

    visit_Teardown = visit_Timeout = visit_Return = visit_ReturnStatement = visit_ReturnSetting = (  # noqa: N815
        visit_Setup
    )

    @skip_if_disabled
    def visit_Template(self, node: Template) -> Template:  # noqa: N802
        for data_token in node.data_tokens[1:]:
            data_token.value = self.rename_value(data_token.value, variable_case=VariableCase.LOWER, is_var=False)
        return self.generic_visit(node)

    @skip_if_disabled
    def visit_Variable(self, node: Variable) -> Variable:  # noqa: N802
        if node.errors:
            return node
        for data_token in node.data_tokens:
            if data_token.type == Token.VARIABLE:
                data_token.value = self.rename_value(
                    data_token.value, variable_case=self.variables_section_case, is_var=True
                )
            elif data_token.type == Token.ARGUMENT:
                data_token.value = self.rename_value(
                    data_token.value, variable_case=self.variables_section_case, is_var=False
                )
        return node

    @skip_if_disabled
    def visit_TestCase(self, node: TestCase) -> TestCase:  # noqa: N802
        self.variables_scope = VariablesScope()
        return self.generic_visit(node)

    @skip_if_disabled
    def visit_TemplateArguments(self, node: TemplateArguments) -> TemplateArguments:  # noqa: N802
        for arg_template in node.get_tokens(Token.ARGUMENT):
            arg_template.value = self.rename_value(arg_template.value, variable_case=VariableCase.AUTO, is_var=False)
        return self.generic_visit(node)

    @skip_if_disabled
    def visit_TestCaseName(self, node: TestCaseName) -> TestCaseName:  # noqa: N802
        for token in node.data_tokens:
            name = ""
            for name_token in token.tokenize_variables():
                if name_token.type == Token.VARIABLE:
                    name_token.value = self.rename_value(
                        name_token.value, variable_case=VariableCase.UPPER, is_var=True
                    )
                name += name_token.value
            token.value = name
        return self.generic_visit(node)

    @skip_if_disabled
    def visit_KeywordName(self, node: KeywordName) -> KeywordName:  # noqa: N802
        for token in node.data_tokens:
            name = ""
            for name_token in token.tokenize_variables():
                if name_token.type == Token.VARIABLE:
                    self.variables_scope.add_local(name_token.value, split_pattern=True)
                    name_token.value = self.rename_value(
                        name_token.value, variable_case=VariableCase.LOWER, is_var=True
                    )
                name += name_token.value
            token.value = name
        return self.generic_visit(node)

    @skip_if_disabled
    def visit_Keyword(self, node: Keyword) -> Keyword:  # noqa: N802
        self.variables_scope = VariablesScope()
        # we need to find arguments before visiting body
        for statement in node.body:
            if isinstance(statement, Arguments):
                for arg in statement.get_tokens(Token.ARGUMENT):
                    if "=" in arg.value:
                        variable, default = arg.value.split("=", maxsplit=1)
                        self.variables_scope.add_local(variable)
                        # is_var=False because it can contain space ie ${var} =
                        variable = self.rename_value(variable, variable_case=VariableCase.LOWER, is_var=False)
                        # default value can contain other argument, so we need to auto-detect case
                        default = self.rename_value(default, variable_case=VariableCase.AUTO, is_var=False)
                        arg.value = f"{variable}={default}"
                    else:
                        self.variables_scope.add_local(arg.value)
                        arg.value = self.rename_value(arg.value, variable_case=VariableCase.LOWER, is_var=True)
        return self.generic_visit(node)

    def visit_KeywordCall(self, node: KeywordCall) -> KeywordCall:  # noqa: N802
        self.handle_set_local_variable(node)
        if not self.disablers.is_node_disabled("RenameVariables", node):
            for token in node.data_tokens:
                if token.type == Token.ASSIGN:
                    token.value = self.rename_value(token.value, variable_case=VariableCase.LOWER, is_var=False)
                elif token.type in (Token.ARGUMENT, Token.KEYWORD):
                    token.value = self.rename_value(token.value, variable_case=VariableCase.AUTO, is_var=False)
        # we need to add assign to local scope after iterating keyword call because of
        # ${overwritten_scope}  Set Variable  ${OVERWRITTEN_SCOPE}  case
        for assign_token in node.get_tokens(Token.ASSIGN):
            self.variables_scope.add_local(assign_token.value)
        self.uppercase_global_name_in_set_variable(node)
        return node

    def handle_set_local_variable(self, node: KeywordCall) -> None:
        """Define local variable or reset scope of existing one to local."""
        if not is_set_local_variable(node.keyword):
            return
        first_arg = node.get_token(Token.ARGUMENT)
        if first_arg:
            self.variables_scope.add_local(resolve_var_name(first_arg.value))

    def uppercase_global_name_in_set_variable(self, node: KeywordCall) -> None:
        if not is_set_global_variable(node.keyword):
            return
        args = node.get_tokens(Token.ARGUMENT)
        if len(args) < 1:
            return
        if not search_variable(resolve_var_name(args[0].value), ignore_errors=True).base:
            return
        if not is_nested_variable(args[0].value):
            args[0].value = args[0].value.upper()
            resolved_var = resolve_var_name(args[0].value)  # convert $name
            self.variables_scope.change_scope_from_local_to_global(resolved_var)

    @skip_if_disabled
    def visit_For(self, node: For) -> For:  # noqa: N802
        for token in node.header:
            if token.type == Token.VARIABLE:
                self.variables_scope.add_local(token.value)
                token.value = self.rename_value(token.value, variable_case=VariableCase.LOWER, is_var=True)
            elif token.type == Token.ARGUMENT:
                token.value = self.rename_value(token.value, variable_case=VariableCase.AUTO, is_var=False)
        return self.generic_visit(node)

    @skip_if_disabled
    def visit_Try(self, node: Try) -> Try:  # noqa: N802
        for token in node.header.get_tokens(Token.ARGUMENT):
            token.value = self.rename_value(token.value, variable_case=VariableCase.AUTO, is_var=False)
        for token in node.header.get_tokens(Token.VARIABLE):
            self.variables_scope.add_local(token.value)
            token.value = self.rename_value(token.value, variable_case=VariableCase.AUTO, is_var=True)
        return self.generic_visit(node)

    @skip_if_disabled
    def visit_If(self, node: If) -> If:  # noqa: N802
        if node.errors:
            return node
        for token in node.header.data_tokens:
            if token.type == Token.ASSIGN:
                self.variables_scope.add_local(token.value)
                token.value = self.rename_value(token.value, variable_case=VariableCase.LOWER, is_var=False)
            elif token.type == Token.ARGUMENT:
                token.value = self.rename_value(token.value, variable_case=VariableCase.AUTO, is_var=False)
        return self.generic_visit(node)

    @skip_if_disabled
    def visit_While(self, node: While) -> While:  # noqa: N802
        for arg in node.header.get_tokens(Token.ARGUMENT, Token.OPTION):
            arg.value = self.rename_value(arg.value, variable_case=VariableCase.AUTO, is_var=False)
        return self.generic_visit(node)

    visit_Group = visit_While  # noqa: N815

    @skip_if_disabled
    def visit_Var(self, node: Var) -> Var:  # noqa: N802
        if node.errors:
            return node
        for argument in node.get_tokens(Token.ARGUMENT):
            argument.value = self.rename_value(argument.value, variable_case=VariableCase.AUTO, is_var=False)
        variable = node.get_token(Token.VARIABLE)
        if variable:
            if self._is_var_scope_local(node):
                self.variables_scope.add_local(variable.value)
                variable.value = self.rename_value(variable.value, variable_case=VariableCase.LOWER, is_var=False)
            else:
                self.variables_scope.change_scope_from_local_to_global(variable.value)
                variable.value = self.rename_value(variable.value, variable_case=VariableCase.UPPER, is_var=False)
        return node

    @staticmethod
    def _is_var_scope_local(node: Var) -> bool:
        is_local = True
        for option in node.get_tokens(Token.OPTION):
            if "scope=" in option.value:
                is_local = option.value.lower() == "scope=local"
        return is_local

    def rename_value(self, value: str, variable_case: VariableCase, is_var: bool = False) -> str:
        try:
            variables = list(VariableMatches(value))
        except VariableError:  # for example ${variable which wasn't closed properly
            variables = []
        if not variables:
            if is_var:
                return self.rename(value, case=variable_case, strip_fn="strip")
            return value
        name, after = "", ""
        for match in variables:
            if match.before:
                if is_var:
                    name += self.rename(match.before, case=variable_case, strip_fn="lstrip")
                else:
                    name += match.before
            # inline eval will start and end with {}
            if not (match.base.startswith("{") and match.base.endswith("}")):
                # handle environment variable with default %{ENV=default}
                if match.identifier == "%" and "=" in match.base:
                    base, default = match.base.split("=", maxsplit=1)
                    default = self.rename_value(default, variable_case=variable_case, is_var=False)
                else:
                    base, default = match.base, ""
                base = self.rename_value(base, variable_case=variable_case, is_var=True)
                if default:
                    base = f"{base}={default}"
                base = f"{match.name[:2]}{base}}}"
            else:
                base = match.name
            for item in match.items:
                renamed_item = self.rename_value(item, variable_case=variable_case, is_var=False)
                base += f"[{renamed_item}]"
            name += base
            after = match.after
        if after:
            if not is_var or after.strip() == "=":
                name += after
            else:
                name += self.rename(after, case=variable_case, strip_fn="rstrip")
        return name

    def set_name_case(self, name: str, case: VariableCase) -> str:
        if name in self.ignore_case:
            return name
        if case == VariableCase.UPPER:
            return name.upper()
        if case == VariableCase.LOWER:
            return name.lower()
        if case == VariableCase.AUTO:
            return self.set_case_for_local_and_global(name)
        return name

    def set_case_for_local_and_global(self, name: str) -> str:
        if self.variables_scope.is_local(name):
            return name.lower()
        if self.variables_scope.is_global(name):
            return name.upper()
        extended_syntax = self.EXTENDED_SYNTAX.match(name)
        if extended_syntax is None:
            return self.set_name_case(name, self.unknown_variables_case)
        base_name, extended = extended_syntax.groups()
        return self.set_case_for_local_and_global(base_name) + extended

    def rename(self, variable_value: str, case: VariableCase, strip_fn: str = "strip") -> str:
        if not variable_value:
            return variable_value
        if is_name_hex_or_binary(variable_value):
            return variable_value
        # split on variable attribute access like ${var['item']}, ${var.item}, ${var(method)}..
        variable_name, item_access = split_string_on_delimiter(variable_value)
        if self.convert_camel_case:
            var_sep = " " if self.variable_separator == VariableSeparator.SPACE else "_"
            variable_name = self.CAMEL_CASE.sub(rf"{var_sep}\1", variable_name)
        if self.variable_separator != VariableSeparator.IGNORE:
            variable_name = variable_name.replace("_", " ")
            variable_name = self.MORE_THAN_2_SPACES.sub(" ", variable_name)
        if variable_name in (" ", "_"):  # ${ } or ${_}
            return "_" + item_access
        # to handle cases like ${var_${variable}_} we need to only strip whitespace at start/end depending on the type
        variable_name = getattr(variable_name, strip_fn)()
        if self.variable_separator == VariableSeparator.UNDERSCORE:
            variable_name = self.REPLACE_SPACES.sub("_", variable_name)
        variable_name = self.set_name_case(variable_name, case)
        return variable_name + item_access


def split_string_on_delimiter(string: str) -> tuple[str, str]:
    """
    Split string on the first occurrence of the delimiters.

    Return string before and after split, retaining delimiter.

    Following strings returns:

        item -> 'item', ''
        item.value -> 'item', '.value'
        item['value'] -> 'item', '['value']

    """
    delimiters = {".", "[", "(", ":"}
    for index, char in enumerate(string):
        if char in delimiters:
            return string[:index], string[index:]
    return string, ""
