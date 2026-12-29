from tests.linter.utils import RuleAcceptance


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
        self.check_rule_fix(src_files=["test.robot", "execution_order.robot", "indented_block.md"])

    def test_fix_var(self):
        test_dir = self.test_class_dir / "var_statement"
        self.check_rule_fix(src_files=["test.robot"], test_dir=test_dir, test_on_version=">=7")

    def test_fix_custom_order(self):
        for name, order in (
            ("teardown_keyword", "teardown,keyword"),
            ("keyword_first", "keyword,documentation,tags,teardown"),
            ("without_keyword", "documentation,tags"),
        ):
            self.check_rule_fix(
                src_files=["test.robot"],
                test_dir=self.test_class_dir / "custom_order",
                expected_dir=f"expected_fixed_{name}",
                configure=[f"{self.rule_name}.sections_order={order}"],
            )
