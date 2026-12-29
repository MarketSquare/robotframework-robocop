from __future__ import annotations

from typing import TYPE_CHECKING

from robot.api.parsing import Comment, If, Token

try:
    from robot.api.parsing import InlineIfHeader, ReturnStatement
except ImportError:
    InlineIfHeader = None
    ReturnStatement = None

from robocop.formatter.disablers import skip_if_disabled, skip_section_if_disabled
from robocop.formatter.formatters import Formatter
from robocop.formatter.utils import misc

if TYPE_CHECKING:
    from robot.parsing.model.blocks import File, For, Keyword, Section, TestCase, Try, While
    from robot.parsing.model.statements import Documentation, KeywordCall, Statement


class NormalizeSeparators(Formatter):
    """
    Normalize separators and indents.

    All separators (pipes included) are converted to fixed length of 4 spaces (configurable via global argument
    ``--space-count``).

    Documentation is ignored by default. Set ``skip_documentation`` to ``False`` to format documentation.
    """

    HANDLES_SKIP = frozenset(
        {
            "skip_documentation",
            "skip_keyword_call",
            "skip_keyword_call_pattern",
            "skip_comments",
            "skip_block_comments",
            "skip_sections",
        }
    )

    def __init__(
        self,
        flatten_lines: bool = False,
        align_new_line: bool = False,
        skip_documentation: str = "True",  # noqa: ARG002 - override skip_documentation from Skip
    ) -> None:
        super().__init__()
        self.indent = 0
        self.flatten_lines = flatten_lines
        self.is_inline = False
        self.inline_if_comments: list[Token] = []
        self.is_step_in_name_line = False
        self.align_new_line = align_new_line
        self._allowed_line_length: int | None = None  # we can only retrieve it after all formatters are initialized

    @property
    def allowed_line_length(self) -> int:
        """Get line length from SplitTooLongLine formatter or global config."""
        if self._allowed_line_length is None:
            if "SplitTooLongLine" in self.formatters:
                line_length = self.formatters["SplitTooLongLine"].line_length
            else:
                line_length = self.formatting_config.line_length
            self._allowed_line_length = int(line_length) if line_length is not None else 120
        return self._allowed_line_length

    def visit_File(self, node: File) -> File:  # noqa: N802
        self.indent = 0
        return self.generic_visit(node)

    @skip_section_if_disabled
    def visit_Section(self, node: Section) -> Section:  # noqa: N802
        return self.generic_visit(node)

    def indented_block(self, node: TestCase | Keyword | For | While) -> TestCase | Keyword | For | While:
        self.visit_Statement(node.header)
        self.indent += 1
        node.body = [self.visit(item) for item in node.body]
        self.indent -= 1
        return node

    def visit_TestCase(self, node: TestCase) -> TestCase:  # noqa: N802
        self.is_step_in_name_line = any(
            child.lineno == node.lineno and not isinstance(child, Comment) for child in node.body
        )
        self.indented_block(node)
        self.is_step_in_name_line = False
        return node

    visit_Keyword = visit_TestCase  # noqa: N815
    visit_While = indented_block  # noqa: N815

    def visit_For(self, node: For) -> For:  # noqa: N802
        node = self.indented_block(node)
        self.visit_Statement(node.end)
        return node

    visit_Group = visit_For  # noqa: N815

    def visit_Try(self, node: Try) -> Try:  # noqa: N802
        node = self.indented_block(node)
        if node.next:
            self.visit(node.next)
        if node.end:
            self.visit_Statement(node.end)
        return node

    def visit_If(self, node: If) -> If:  # noqa: N802
        if self.is_inline and InlineIfHeader and isinstance(node.header, InlineIfHeader):  # nested inline if is ignored
            return node
        self.is_inline = self.is_inline or (InlineIfHeader and isinstance(node.header, InlineIfHeader))
        self.visit_Statement(node.header)
        self.indent += 1
        node.body = [self.visit(item) for item in node.body]
        self.indent -= 1
        if node.orelse:
            self.visit_If(node.orelse)
        elif self.inline_if_comments:
            self.add_comments_to_inline_if(node)
        if node.end:
            self.visit_Statement(node.end)
        self.is_inline = False
        return node

    def add_comments_to_inline_if(self, last_branch: If) -> None:
        """Move comments from the middle of the flattened inline IF to its end, before the comments that are there."""
        statement = last_branch
        while isinstance(statement, If):  # nested inline IF is not valid, but it can be parsed
            statement = statement.orelse or (statement.body[-1] if statement.body else statement.header)
        tokens = list(statement.tokens)
        index = next((i for i, token in enumerate(tokens) if token.type in (Token.COMMENT, Token.EOL)), len(tokens))
        separator, *comments = misc.join_comments(self.inline_if_comments)
        if any(token.type == Token.COMMENT for token in tokens[index : index + 1]):
            tokens[index:index] = [*comments, separator]
        elif self.has_trailing_sep(tokens[:index]):
            tokens[index:index] = comments
        else:
            tokens[index:index] = [Token(Token.SEPARATOR, self.formatting_config.separator), *comments]
        statement.tokens = tokens
        self.inline_if_comments = []

    @skip_if_disabled
    def visit_Documentation(self, doc: Documentation) -> Documentation:  # noqa: N802
        if misc.has_pipes(doc):
            # Pipes are separators only if the line starts with a pipe. The line with the name doesn't, and
            # OrderSettings can move the documentation there if the name has a step or a setting in its line.
            if self.skip.documentation and not self.is_step_in_name_line:
                return doc
        elif self.skip.documentation or self.flatten_lines:
            return self.handle_spaces(doc, has_pipes=False, only_indent=True)
        return self.visit_Statement(doc)

    def visit_KeywordCall(self, keyword: KeywordCall) -> KeywordCall:  # noqa: N802
        if self.skip.keyword_call(keyword):
            return keyword
        return self.visit_Statement(keyword)

    @skip_if_disabled
    def visit_Comment(self, node: Comment) -> Comment:  # noqa: N802
        if self.skip.comment(node):
            return node
        has_pipes = misc.has_pipes(node)
        return self.handle_spaces(node, has_pipes)

    def is_keyword_inside_inline_if(self, node: Statement) -> bool:
        return self.is_inline and not isinstance(node, InlineIfHeader)

    @skip_if_disabled
    def visit_Statement(self, statement: Statement | None) -> Statement | None:  # noqa: N802
        if statement is None:  # can it be None?
            return None
        has_pipes = misc.has_pipes(statement)
        if not self.is_inline and (has_pipes or not self.flatten_lines):
            return self.handle_spaces(statement, has_pipes)
        return self.handle_spaces_and_flatten_lines(statement)

    @staticmethod
    def has_trailing_sep(tokens: list[Token]) -> bool:
        return bool(tokens) and tokens[-1].type == Token.SEPARATOR

    def handle_spaces_and_flatten_lines(self, statement: Statement) -> Statement:
        """Normalize separators and flatten multiline statements to one line."""
        prev_sep = False
        # branch of the inline IF can be continued in the next line, which starts with the next branch
        add_eol = statement.tokens[-1].type == Token.EOL
        add_indent = not self.is_keyword_inside_inline_if(statement)
        new_tokens: list[Token] = []
        comments: list[Token] = []
        for token in statement.tokens:
            if token.type == Token.SEPARATOR:
                if prev_sep:
                    continue
                prev_sep = True
                if add_indent:
                    token.value = self.formatting_config.indent * self.indent
                else:
                    token.value = self.formatting_config.separator
            elif token.type in (Token.EOL, Token.CONTINUATION):
                continue
            elif token.type == Token.COMMENT:
                comments.append(token)
                continue
            else:
                prev_sep = False
            new_tokens.append(token)
            add_indent = False
        if not self.is_inline and self.has_trailing_sep(new_tokens):
            new_tokens.pop()
        if comments and self.is_inline and not add_eol:
            self.inline_if_comments.extend(comments)
        elif comments:
            joined_comments = misc.join_comments(comments)
            if self.has_trailing_sep(new_tokens):
                joined_comments = joined_comments[1:]
            new_tokens.extend(joined_comments)
        if add_eol:
            new_tokens.append(Token(Token.EOL))
        statement.tokens = new_tokens
        self.generic_visit(statement)
        return statement

    def handle_spaces(self, statement: Statement, has_pipes: bool, only_indent: bool = False) -> Statement:
        new_tokens: list[Token] = []
        prev_token: Token | None = None
        first_col_width = 0
        first_data_token = True
        is_sep_after_first_data_token = False
        align_continuation = self.align_new_line
        for line in statement.lines:
            prev_sep = False
            line_length = 0
            for index, token in enumerate(line):
                if token.type == Token.SEPARATOR:
                    if prev_sep:
                        continue
                    prev_sep = True
                    if index == 0 and not self.is_keyword_inside_inline_if(statement):
                        token.value = self.formatting_config.indent * self.indent
                    elif not only_indent:
                        if prev_token and prev_token.type == Token.CONTINUATION:
                            if align_continuation:
                                token.value = first_col_width * " "
                            else:
                                token.value = self.formatting_config.continuation_indent
                        else:
                            token.value = self.formatting_config.separator
                else:
                    prev_sep = False
                    if align_continuation:
                        if first_data_token:
                            first_col_width += max(len(token.value), 3) - 3  # remove ... token length
                            # Check if first line is not longer than allowed line length - we can't align over limit
                            align_continuation = align_continuation and first_col_width < self.allowed_line_length
                            first_data_token = False
                        elif not is_sep_after_first_data_token and token.type != Token.EOL:
                            is_sep_after_first_data_token = True
                            first_col_width += len(self.formatting_config.separator)
                    prev_token = token
                if has_pipes and index == len(line) - 2:
                    token.value = token.value.rstrip()
                line_length += len(token.value)
                # removed pipes leave empty separators, and other formatters expect the setting name in the first token
                if token.value or token.type != Token.SEPARATOR:
                    new_tokens.append(token)
        statement.tokens = new_tokens
        self.generic_visit(statement)
        return statement
