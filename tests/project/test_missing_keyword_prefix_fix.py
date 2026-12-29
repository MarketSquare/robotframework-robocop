"""Tests for the fix of the ``missing-keyword-prefix`` rule."""

from __future__ import annotations

import pytest

from robocop.run import check_files

RESOURCE = """*** Keywords ***
Login
    [Arguments]    ${username}
    Log    ${username}

Logout
    Log    bye
"""
SOURCE = """*** Settings ***
Resource    login.resource

*** Test Cases ***
Test
    Login    user
    Given Logout
    login.Login    user
    Local Keyword

*** Keywords ***
Local Keyword
    Log    local
"""
FIXED = """*** Settings ***
Resource    login.resource

*** Test Cases ***
Test
    login.Login    user
    Given login.Logout
    login.Login    user
    Local Keyword

*** Keywords ***
Local Keyword
    Log    local
"""


@pytest.fixture
def project(tmp_path):
    (tmp_path / "login.resource").write_text(RESOURCE)
    (tmp_path / "test.robot").write_text(SOURCE)
    return tmp_path


def run(source, **kwargs):
    return check_files(
        sources=[source],
        select=["missing-keyword-prefix"],
        root=source,
        ignore_file_config=True,
        return_result=True,
        cache=False,
        silent=True,
        **kwargs,
    )


class TestMissingKeywordPrefixFix:
    def test_prefix_is_added(self, project):
        diagnostics = run(project, fix=True)

        assert (project / "test.robot").read_text() == FIXED
        assert diagnostics == []

    def test_diff_does_not_modify_the_file(self, project):
        run(project, diff=True)

        assert (project / "test.robot").read_text() == SOURCE

    @pytest.mark.parametrize("conflict", ["suite", "resource"])
    def test_shared_resource_requires_same_target_in_every_suite(self, tmp_path, conflict):
        (tmp_path / "login.resource").write_text(RESOURCE)
        flow = tmp_path / "flow.resource"
        source = (
            "*** Settings ***\nResource    login.resource\n\n*** Keywords ***\nFlow\n    Login    user\n    Logout\n"
        )
        flow.write_text(source)
        imports = "*** Settings ***\nResource    flow.resource\n"
        tests = "\n*** Test Cases ***\nTest\n    Flow\n"
        (tmp_path / "first.robot").write_text(imports + tests)
        keyword = "*** Keywords ***\nLogin\n    Log    other keyword\n"
        if conflict == "suite":
            second = imports + tests + "\n" + keyword
        else:
            (tmp_path / "other.resource").write_text(keyword)
            second = imports + "Resource    other.resource\n" + tests
        (tmp_path / "second.robot").write_text(second)

        run(tmp_path, fix=True)

        assert flow.read_text() == source.replace("    Logout", "    login.Logout")
