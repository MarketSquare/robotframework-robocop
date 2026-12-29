from pathlib import Path

from tests.linter.utils import RuleAcceptance


class TestRuleAcceptance(RuleAcceptance):
    def test_rule(self):
        self.check_rule(src_files=["test.robot", "templated_suite.robot"], expected_file="expected_output.txt")

    def test_extended(self):
        self.check_rule(src_files=["test.robot"], expected_file="expected_extended.txt", output_format="extended")

    def test_fix(self):
        self.check_rule_fix(src_files=["test.robot"], unsafe_fixes=True)

    def test_fix_guards(self):
        """A name that would become empty, a reserved word or lose a variable attribute is reported but not fixed."""
        guards = Path(self.test_class_dir) / "guards"
        self.check_rule_fix(src_files=["guards.robot"], test_dir=guards, unsafe_fixes=True)
