from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

import robocop.linter.reports
from robocop.exceptions import FatalError
from robocop.files import get_relative_path

if TYPE_CHECKING:
    from robocop.config.schema import Config
    from robocop.linter.diagnostics import Diagnostics


class TextFile(robocop.linter.reports.FileReport):
    """
    **Report name**: ``text_file``

    Report that output issues in the file. Issues format follows PrintIssues simple report format.

    You can configure output path:

        robocop check --configure text_file.output_path=output/robocop.txt

    ``text_file`` report supports only the `` simple `` issue output format.

    Set ``skip_on_empty`` to ``True`` to not generate the file when there are no issues to report:

        robocop check --configure text_file.skip_on_empty=True
    """

    NO_ALL = False

    def __init__(self, config: Config) -> None:
        self.name = "text_file"
        self.description = "Print rules messages to the file"
        self.output_path = Path("robocop.txt")
        super().__init__(config)

    def generate_report(self, diagnostics: Diagnostics, **kwargs: object) -> None:  # type: ignore[override]  # noqa: ARG002
        if self.should_skip(diagnostics):
            return
        cwd = Path.cwd()
        messages: list[str] = []
        for source, diag_by_source in diagnostics.diag_by_source.items():
            source_rel = get_relative_path(source, cwd)
            messages.extend(
                self.config.linter.issue_format.format(
                    source=source_rel,
                    source_abs=Path(source).resolve(),
                    line=diagnostic.range.start.line,
                    col=diagnostic.range.start.character,
                    end_line=diagnostic.range.end.line,
                    end_col=diagnostic.range.end.character,
                    severity=diagnostic.severity.value,
                    rule_id=diagnostic.rule.rule_id,
                    desc=diagnostic.message,
                    name=diagnostic.rule.name,
                )
                for diagnostic in diag_by_source
            )
        output_path = Path(self.output_path)
        try:
            output_path.parent.mkdir(exist_ok=True, parents=True)
            with open(output_path, "w", encoding="utf-8") as text_file:
                text_file.write("\n".join(messages))
        except OSError as err:
            raise FatalError(f"Failed to write TextFile report to {output_path}: {err}") from None

    def configure(self, name: str, value: str) -> None:
        if name == "output_path":
            self.output_path = Path(value)
            self.output_path.parent.mkdir(parents=True, exist_ok=True)
        else:
            super().configure(name, value)
