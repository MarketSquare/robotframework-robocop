from pathlib import Path

from tests.linter.utils import RuleAcceptance


class TestRuleAcceptance(RuleAcceptance):
    def test(self):
        self.check_rule(
            src_files=["test.robot"],
            expected_file="expected_extended_7_3.txt",
            output_format="extended",
            test_on_version=">=7.3",
        )

    def test_rule_pre_var_typing(self):
        self.check_rule(src_files=["test.robot"], expected_file="expected_output.txt", test_on_version=">=7;<7.3")

    def test_extended(self):
        self.check_rule(
            src_files=["test.robot"],
            expected_file="expected_extended.txt",
            output_format="extended",
            test_on_version=">=7;<7.3",
        )

    def test_rule_pre_rf7(self):
        self.check_rule(src_files=["test.robot"], expected_file="expected_output_pre7.txt", test_on_version=">=6.1;<7")

    def test_pre_rf6_1(self):
        self.check_rule(
            src_files=["test.robot"],
            expected_file="expected_output_pre6.1.txt",
            test_on_version=["==4.*", "==5.*", "==6.0"],
        )

    def test_rf3(self):
        self.check_rule(src_files=["test.robot"], expected_file="expected_output_rf3.txt", test_on_version="==3.*")

    def test_groups(self):
        self.check_rule(src_files=["groups.robot"], expected_file="expected_groups.txt", test_on_version=">=7.2")

    def test_set_local_variable(self):
        self.check_rule(src_files=["set_local_variable.robot"], expected_file="expected_output_set_local_variable.txt")

    def test_section_variables(self):
        shared_dir = Path(__file__).parent.parent / "inconsistent_variable_name"
        result = self.check_rule(
            src_files=["section_variables.robot"],
            test_dir=shared_dir,
            compare_output=False,
        )
        assert result is not None
        assert result.strip() == (
            "section_variables.robot:23:5 [W] VAR08 Variable '${myVar}' may overwrite similar variable "
            "inside 'Local Assignment Shadowing Section Variable' TestCase\n\n"
            "Found 1 issue."
        )
