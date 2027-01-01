import os
import textwrap
from pathlib import Path

from robocop.linter.diagnostics import Diagnostics
from robocop.linter.reports.text_file import TextFile
from tests import working_directory
from tests.linter.reports import generate_issues


class TestJSONReport:
    def test_configure_output_path(self, empty_config, tmp_path):
        # arrange
        output_path = "path/to/file.txt"
        expected_path = tmp_path / output_path

        # act
        with working_directory(tmp_path):
            report = TextFile(empty_config)
            report.configure("output_path", output_path)

        # assert
        assert report.output_path == Path(output_path)
        assert expected_path.parent.exists()

    def test_text_file_report(self, empty_config, rule, rule2, tmp_path):
        # arrange
        expected_report = (
            textwrap.dedent("""
        tests/atest/rules/comments/ignored-data/test.robot:50:10 [W] 0101 Some description (some-message)
        tests/atest/rules/comments/ignored-data/test.robot:50:10 [E] 0902 Some description. Example (other-message)
        tests/atest/rules/misc/empty-return/test.robot:11:10 [E] 0902 Some description. Example (other-message)
        tests/atest/rules/misc/empty-return/test.robot:50:10 [W] 0101 Some description (some-message)""")
            .replace("/", os.path.sep)
            .lstrip()
        )
        issues = generate_issues(empty_config, rule, rule2, tmp_path)

        # act
        report = TextFile(empty_config)
        with working_directory(tmp_path):
            report.generate_report(Diagnostics(issues))

        # assert
        actual_report = (tmp_path / "robocop.txt").read_text()
        assert actual_report == expected_report

    def test_non_ascii_message(self, empty_config, rule, rule2, tmp_path):
        # arrange
        rule.message = "Some description with Á →"
        issues = generate_issues(empty_config, rule, rule2, tmp_path)

        # act
        report = TextFile(empty_config)
        with working_directory(tmp_path):
            report.generate_report(Diagnostics(issues))

        # assert
        actual_report = (tmp_path / "robocop.txt").read_text(encoding="utf-8")
        assert actual_report.count("[W] 0101 Some description with Á → (some-message)") == 2

    def test_empty_results(self, empty_config, tmp_path):
        # Arrange
        output_file = tmp_path / "report.txt"
        report = TextFile(empty_config)
        report.configure("output_path", str(output_file))
        diagnostics = Diagnostics([])

        # Act
        report.generate_report(diagnostics)

        # Assert
        assert output_file.exists()
        assert output_file.read_text() == ""
