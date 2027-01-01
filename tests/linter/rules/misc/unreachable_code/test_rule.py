from tests.linter.utils import RuleAcceptance


class TestRuleAcceptance(RuleAcceptance):
    def test_rule_before(self):
        self.check_rule(
            src_files=["test.robot"],
            expected_file="expected_output.txt",
            test_on_version=">=5.0",
        )

    def test_extended(self):
        self.check_rule(
            src_files=["test.robot"],
            expected_file="expected_extended.txt",
            output_format="extended",
            test_on_version=">=5.0",
        )

    def test_fix(self):
        self.check_rule_fix(src_files=["test.robot"], test_on_version=">=5.0", unsafe_fixes=True)

    def test_with_error_severity(self):
        self.check_rule(
            src_files=["test.robot"],
            expected_file="expected_output_error.txt",
            configure=["unreachable-code.severity=e"],
            test_on_version=">=5.0",
        )
