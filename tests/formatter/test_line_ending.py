import pytest
import typer

from robocop.run import format_files


class TestLineEnding:
    @pytest.mark.parametrize("line_ending", ["\n", "\r\n"])
    def test_auto_with_non_ascii_source(self, tmp_path, line_ending):
        source = tmp_path / "test.robot"
        content = "*** Keywords ***\nKeyword\n    Log  Á →\n"
        source.write_bytes(content.replace("\n", line_ending).encode("utf-8"))

        with pytest.raises(typer.Exit) as exc_info:
            format_files(
                sources=[source], select=["NormalizeSeparators"], line_ending="auto", overwrite=True, cache=False
            )

        assert exc_info.value.exit_code == 0
        expected = content.replace("Log  Á", "Log    Á").replace("\n", line_ending)
        assert source.read_bytes().decode("utf-8") == expected
