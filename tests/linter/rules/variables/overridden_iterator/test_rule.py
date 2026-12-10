from tests.linter.utils import RuleAcceptance


class TestRuleAcceptance(RuleAcceptance):
    def test_rule(self):
        self.check_rule(src_files=["test.robot"], expected_file="expected_output.txt", issue_format="end_col")

    def test_item_assignment(self):
        self.check_rule(
            src_files=["item_assignment.robot"],
            expected_file="expected_output_item.txt",
            issue_format="end_col",
            test_on_version=">=6.1",
        )

    def test_extended(self):
        self.check_rule(src_files=["extended.robot"], expected_file="expected_extended.txt", output_format="extended")

    def test_tasks(self):
        self.check_rule(src_files=["tasks.robot"], expected_file="expected_output_tasks.txt", issue_format="end_col")

    def test_var_syntax(self):
        self.check_rule(
            src_files=["var_syntax.robot"],
            expected_file="expected_output_var.txt",
            issue_format="end_col",
            test_on_version=">=7",
        )

    def test_group_syntax(self):
        self.check_rule(
            src_files=["group_syntax.robot"],
            expected_file="expected_output_group.txt",
            issue_format="end_col",
            test_on_version=">=7.2",
        )

    def test_typed_variables(self):
        self.check_rule(
            src_files=["typed_variables.robot"],
            expected_file="expected_output_typed.txt",
            issue_format="end_col",
            test_on_version=">=7.3",
        )

    def test_disablers(self):
        self.check_rule(
            src_files=["disablers.robot"], expected_file="expected_output_disablers.txt", issue_format="end_col"
        )
