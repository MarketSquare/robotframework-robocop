from itertools import chain, permutations

import pytest
import typer
from robot.api import get_model

from robocop.linter.rules.order import BODY_SETTINGS
from robocop.run import check_files
from tests.linter.utils import RuleAcceptance

BODY_ITEMS = (
    "    [Tags]    tag\n",
    "    [Teardown]    Log    cleanup\n",
    "    Log    single line\n",
    "    Log\n    ...    multi line\n",
    "    VAR    ${value}    variable\n",
    "    IF    True    Log    inline if\n",
    "    FOR    ${item}    IN    a    b\n        Log    ${item}\n    END\n",
)


def get_body_lines(path):
    """Return source lines of the settings and of the other items for every test case in the file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    tests = []
    for test in get_model(path).sections[0].body:
        settings, executed = [], []
        for item in test.body:
            target = settings if getattr(item, "type", None) in BODY_SETTINGS else executed
            target.append(lines[item.lineno - 1 : item.end_lineno])
        tests.append((sorted(settings), executed))
    return tests


class TestRuleAcceptance(RuleAcceptance):
    def test_rule(self):
        self.check_rule(src_files=["test.robot"], expected_file="expected_output.txt")

    def test_extended(self):
        self.check_rule(src_files=["test.robot"], expected_file="expected_extended.txt", output_format="extended")

    def test_rule_teardown_keyword(self):
        self.check_rule(
            src_files=["test.robot"],
            configure=["test-case-section-out-of-order.sections_order=teardown,keyword"],
            expected_file="expected_output_teardown_keyword.txt",
        )

    def test_metadata(self):
        self.check_rule(
            src_files=["test_metadata.robot"],
            expected_file="expected_output_metadata.txt",
            test_on_version=">=7.5",
        )

    def test_fix(self):
        self.check_rule_fix(src_files=["test.robot", "execution_order.robot"])

    def test_fix_does_not_change_execution_order(self, tmp_path):
        bodies = chain.from_iterable(permutations(BODY_ITEMS, length) for length in range(2, 6))
        source = tmp_path / "test.robot"
        tests = "".join(f"Test {index}\n{''.join(body)}" for index, body in enumerate(bodies))
        source.write_text(f"*** Test Cases ***\n{tests}", encoding="utf-8")
        before = get_body_lines(source)

        with pytest.raises(typer.Exit) as exc_info:
            check_files(sources=[source], select=[self.rule_name], ignore_file_config=True, fix=True, cache=False)

        assert exc_info.value.exit_code == 0, "all issues should be fixed"
        assert get_body_lines(source) == before
