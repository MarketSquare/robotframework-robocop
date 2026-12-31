from tests.linter.utils import RuleAcceptance


class TestRuleAcceptance(RuleAcceptance):
    def test_rule(self):
        self.check_rule(src_files=["test.robot"], expected_file="expected_output.txt")

    def test_extended(self):
        self.check_rule(src_files=["test.robot"], expected_file="expected_extended.txt", output_format="extended")

    def test_fix(self):
        self.check_rule_fix(src_files=["test.robot"], unsafe_fixes=True)

    def test_rule_var(self):
        self.check_rule(src_files=["VAR_syntax.robot"], expected_file=None, test_on_version=">=7")
