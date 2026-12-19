from robocop import version_handling
from robocop.linter.rules.variables import _parse_for_variable
from robocop.version_handling import TYPE_SUPPORTED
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

    def test_typed_variables_pre_7_3(self):
        self.check_rule(
            src_files=["typed_variables_pre_7_3.robot"],
            expected_file="expected_output_typed_pre_7_3.txt",
            issue_format="end_col",
            test_on_version="<7.3",
        )

    def test_typed_variables_without_type_support(self, monkeypatch):
        monkeypatch.setattr(version_handling, "TYPE_SUPPORTED", False)
        self.check_rule(
            src_files=["typed_variables_pre_7_3.robot"],
            expected_file="expected_output_typed_pre_7_3.txt",
            issue_format="end_col",
        )

    def test_disablers(self):
        self.check_rule(
            src_files=["disablers.robot"], expected_file="expected_output_disablers.txt", issue_format="end_col"
        )


def test_variable_names_in_indexes_preserve_literal_keys():
    reference = _parse_for_variable("@{dict}[Prefix-${my_key}]")
    assert reference == _parse_for_variable("${DICT}[Prefix-${MY KEY}] =", strip_equals=True)
    assert reference != _parse_for_variable("${dict}[prefix-${my key}] =", strip_equals=True)
    assert _parse_for_variable("@{dict}[${}${key}]") == _parse_for_variable("${dict}[${}${KEY}] =", strip_equals=True)
    assert _parse_for_variable("@{dict}[${outer_${d}[Key]}]") != _parse_for_variable(
        "${dict}[${outer_${d}[key]}] =", strip_equals=True
    )


def test_type_suffix_depends_on_assignment_context_and_version():
    literal = _parse_for_variable("@{items: list}")
    plain = _parse_for_variable("@{items}")
    assert literal != plain
    assert _parse_for_variable(r"\${items: list}", allow_escaped=True) == literal
    assert _parse_for_variable("${items: list} =", strip_equals=True) == literal
    assert _parse_for_variable("${items: list} =", strip_equals=True, strip_type=True) == (
        plain if TYPE_SUPPORTED else literal
    )
