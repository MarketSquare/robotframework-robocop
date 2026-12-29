"""Tests for the order in which a call with a BDD prefix is resolved."""

from __future__ import annotations

import pytest

from robocop.run import check_files
from robocop.version_handling import ROBOT_VERSION, Version


def run(source, select):
    return check_files(
        sources=[source],
        select=select,
        root=source,
        ignore_file_config=True,
        return_result=True,
        cache=False,
        silent=True,
    )


def reported(diagnostics):
    return sorted(f"{diag.source.path.name}:{diag.range.start.line} {diag.rule.name}" for diag in diagnostics)


BDD_ORDER_SUITE = """\
*** Test Cases ***
Prefixed Call
    Given Ready    with argument


*** Keywords ***
Given Ready
    No Operation

Ready
    [Arguments]    ${value}
    Log    ${value}
"""


class TestBddResolutionOrder:
    """Robot Framework 7.1+ tries the name without the BDD prefix first, older versions the full name."""

    def test_names_to_check_order(self, tmp_path):
        (tmp_path / "test.robot").write_text(BDD_ORDER_SUITE, encoding="utf-8")
        diagnostics = run(tmp_path, ["invalid-argument-count"])
        if ROBOT_VERSION >= Version("7.1"):  # noqa: SIM300
            assert reported(diagnostics) == []
        else:
            assert reported(diagnostics) == ["test.robot:3 invalid-argument-count"]

    @pytest.mark.parametrize(
        ("resource_keyword", "suite_keyword", "reported_since_7_1", "reported_before_7_1"),
        [
            ("Step", "Given Step", True, False),
            ("Given Step", "Step", False, True),
            ("Step", "Step", False, False),
        ],
    )
    def test_ambiguous_keyword_defined_in_importing_suite(
        self, tmp_path, resource_keyword, suite_keyword, reported_since_7_1, reported_before_7_1
    ):
        """The suite keyword wins only if its name is not looked up after the name defined in several resources."""
        for name in ("a", "b"):
            (tmp_path / f"{name}.resource").write_text(f"*** Keywords ***\n{resource_keyword}\n    Log    {name}\n")
        (tmp_path / "flow.resource").write_text(
            "*** Settings ***\nResource    a.resource\nResource    b.resource\n\n"
            "*** Keywords ***\nFlow\n    Given Step\n"
        )
        (tmp_path / "suite.robot").write_text(
            "*** Settings ***\nResource    flow.resource\n\n*** Test Cases ***\nTest\n    Flow\n\n"
            f"*** Keywords ***\n{suite_keyword}\n    Log    suite\n"
        )
        is_reported = reported_since_7_1 if ROBOT_VERSION >= Version("7.1") else reported_before_7_1  # noqa: SIM300
        expected = ["flow.resource:7 ambiguous-keyword-name"] if is_reported else []
        assert reported(run(tmp_path, ["ambiguous-keyword-name"])) == expected
