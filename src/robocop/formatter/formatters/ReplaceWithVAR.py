from __future__ import annotations

from robot.api.parsing import Comment, ElseHeader, ElseIfHeader, End, If, IfHeader, KeywordCall, Token
from robot.utils.escaping import split_from_equals
from robot.variables.search import is_dict_variable, is_list_variable, is_scalar_variable, search_variable

try:
    from robot.api.parsing import InlineIfHeader, Var
except ImportError:
    InlineIfHeader, Var = None, None

from robocop.formatter.disablers import skip_if_disabled
from robocop.formatter.formatters import Formatter
from robocop.formatter.utils import misc


class ReplaceWithVAR(Formatter):
    """
    Replace ``Set Variable``, ``Create Dictionary``, ``Create List`` and ``Catenate`` keywords with ``VAR``.

    Following code:

    ```robotframework
    *** Keywords ***
    Custom Keyword
        ${var}    Set Variable    value
        Set Suite Variable    ${SUITE_VAR}    ${var}
        ${list}    Create List    ${var}    second value
        ${string}    Catenate    join  with  spaces

    ``

    will be replaced to:

    ```robotframework
    *** Keywords ***
    Custom Keyword
        VAR    ${var}    value
        VAR    ${SUITE_VAR}    ${var}    scope=SUITE
        VAR    @{list}    ${var}    second value
        VAR    ${string}    join    with    spaces    separator=${SPACE}

    ```
    """

    ENABLED = False
    MIN_VERSION = 7
    SET_SCOPE = {
        "setlocalvariable": "local",
        "settaskvariable": "task",
        "settestvariable": "test",
        "setsuitevariable": "suite",
        "setglobalvariable": "global",
    }
    SUPPORTS_CHILDREN_ARG = "setsuitevariable"
    # values assigned by Robot Framework if no branch of inline IF is run
    INLINE_IF_DEFAULTS = {"$": "${None}", "@": "@{EMPTY}", "&": "&{EMPTY}"}

    def __init__(
        self,
        explicit_local: bool = False,
        replace_catenate: bool = True,
        replace_create_list: bool = True,
        replace_create_dictionary: bool = True,
        replace_set_variable_if: bool = True,
    ) -> None:
        super().__init__()
        self.explicit_local = explicit_local
        self.replace_catenate = replace_catenate
        self.replace_create_list = replace_create_list
        self.replace_create_dictionary = replace_create_dictionary
        self.replace_set_variable_if = replace_set_variable_if
        self.SET_KW = {
            "setvariable": self.replace_set_variable,
            "setlocalvariable": self.replace_set_variable_scope,
            "settaskvariable": self.replace_set_variable_scope,
            "settestvariable": self.replace_set_variable_scope,
            "setsuitevariable": self.replace_set_variable_scope,
            "setglobalvariable": self.replace_set_variable_scope,
            "setvariableif": self.replace_set_variable_if_kw,
            "catenate": self.replace_catenate_kw,
            "createlist": self.replace_create_list_kw,
            "createdictionary": self.replace_create_dictionary_kw,
        }

    @skip_if_disabled
    def visit_KeywordCall(self, node: KeywordCall) -> KeywordCall:  # noqa: N802
        if node.errors:
            return node
        kw_name = misc.after_last_dot(misc.normalize_name(node.keyword))
        if kw_name not in self.SET_KW:
            return node
        comments = node.get_tokens(Token.COMMENT)
        indent = node.get_token(Token.SEPARATOR)
        assign = list(node.assign)
        if self.assign_is_item_access(assign):
            return node
        converted_node = self.SET_KW[kw_name](node, kw_name, indent.value, assign)
        if converted_node is None:
            return node
        return self.restore_comments(converted_node, comments, indent.value)

    @skip_if_disabled
    def visit_If(self, node: If) -> If:  # noqa: N802,PLR0915  TODO
        if not self.is_inline_if(node):
            return self.generic_visit(node)
        if self.assign_is_item_access(node.assign):
            return node
        indent = node.header.get_token(Token.SEPARATOR).value
        block_indent = indent + self.formatting_config.indent
        block_indent_token = Token(Token.SEPARATOR, block_indent)
        sep_token = Token(Token.SEPARATOR, self.formatting_config.separator)
        assign_tokens = misc.join_tokens_with_token(
            [Token(Token.ASSIGN, assign_val) for assign_val in node.assign], sep_token
        )
        modified = False
        head = tail = None
        source_node = node
        while True:
            if source_node.errors:
                return node
            branch_statement = source_node.body[0]
            if isinstance(branch_statement, KeywordCall):
                if branch_statement.errors:
                    return node
                kw_name = misc.after_last_dot(misc.normalize_name(branch_statement.keyword))
                if kw_name in self.SET_KW:
                    comments = branch_statement.get_tokens(Token.COMMENT)
                    branch_statement = self.SET_KW[kw_name](branch_statement, kw_name, block_indent, node.assign)
                    if branch_statement is None:
                        return node
                    branch_statement = self.restore_comments(branch_statement, comments, block_indent)
                    modified = True
                else:
                    if node.assign:
                        kw_tokens = [block_indent_token, *assign_tokens, sep_token, *list(branch_statement.tokens[1:])]
                    else:
                        kw_tokens = [block_indent_token, *list(branch_statement.tokens[1:])]
                    if kw_tokens[-1].type == Token.SEPARATOR:
                        kw_tokens[-1] = Token(Token.EOL)
                    branch_statement = KeywordCall.from_tokens(kw_tokens)
            else:
                kw_tokens = [block_indent_token, *list(branch_statement.tokens[1:])]
                if kw_tokens[-1].type == Token.SEPARATOR:
                    kw_tokens[-1] = Token(Token.EOL)
                branch_statement = KeywordCall.from_tokens(kw_tokens)
            if tail:
                if isinstance(source_node.header, ElseIfHeader):
                    header = ElseIfHeader.from_params(condition=source_node.header.condition, indent=indent)
                else:
                    header = ElseHeader.from_params(indent=indent)
            else:
                header = IfHeader.from_params(condition=source_node.header.condition, indent=indent)
            if not isinstance(branch_statement, (list, tuple)):
                branch_statement = [branch_statement]
            if_node = If(header=header, body=list(branch_statement))
            if head:
                tail.orelse = if_node  # type: ignore[union-attr]
            else:
                head = if_node
                head.end = End.from_params(indent=indent)
            source_node = source_node.orelse
            tail = if_node
            if not source_node:
                break
        if node.assign and not isinstance(tail.header, ElseHeader):
            tail.orelse = self.create_missing_else(node.assign, indent, block_indent)
        return head if modified else node

    def create_missing_else(self, assign: list[str], indent: str, block_indent: str) -> If:
        scope = "LOCAL" if self.explicit_local else None
        variables = [
            Var.from_params(
                name=name,
                value=self.INLINE_IF_DEFAULTS[name[0]],
                separator=self.formatting_config.separator,
                indent=block_indent,
                scope=scope,
            )
            for name in assign
        ]
        return If(header=ElseHeader.from_params(indent=indent), body=variables)

    def is_inline_if(self, node: If) -> bool:
        return isinstance(node.header, InlineIfHeader)

    @staticmethod
    def update_statement_in_inline_if(statement: KeywordCall, indent_token: Token) -> KeywordCall:
        updated_tokens = [indent_token, *list(statement.tokens[1:])]
        if updated_tokens[-1].type == Token.SEPARATOR:
            updated_tokens[-1] = Token(Token.EOL)
        statement.tokens = tuple(updated_tokens)
        return statement

    def restore_comments(
        self, node: If | Var | list[Var], comments: list[Token], indent: str
    ) -> If | Var | list[Var] | tuple[Comment, If] | tuple[Comment, Var] | tuple[Comment, ...]:
        if not comments:
            return node
        nodes = node if isinstance(node, list) else [node]  # list of VARs if there are several variables
        if len(comments) == 1 and len(nodes) == 1:
            # insert comment between last data token and EOL
            if hasattr(node, "header"):  # i.e. from Set Variable If -> IF
                node.header.tokens = [
                    *node.header.tokens[:-1],
                    Token(Token.SEPARATOR, "  "),
                    comments[0],
                    node.header.tokens[-1],
                ]
            else:
                node.tokens = [*node.tokens[:-1], Token(Token.SEPARATOR, "  "), comments[0], node.tokens[-1]]  # type: ignore[union-attr]
            return node
        comment_nodes = [
            Comment.from_params(comment=comment, indent=indent) for comment in self.merge_comment_values(comments)
        ]
        return *comment_nodes, *nodes

    @staticmethod
    def merge_comment_values(comments: list[Token]) -> list[str]:
        """
        Merge comment tokens that belong to the same comment.

        A single inline comment is tokenized into one token per cell, and only the first one starts with ``#``.
        Emitting the remaining cells as separate comments would turn them into executable lines.
        """
        merged: list[str] = []
        for comment in comments:
            if merged and not comment.value.startswith("#"):
                merged[-1] = f"{merged[-1]}    {comment.value}"
            else:
                merged.append(comment.value)
        return merged

    @staticmethod
    def create_var(name: str, value: str | list[str], scope: str | None = None, **kwargs: str | None) -> Var:
        """
        Create VAR and escape the value that would be read as its option.

        Options are read from the end of the statement, up to the first value that isn't an option, so it's enough to
        escape the last value. Each option can be set once, so options that are already set don't need escaping.
        """
        options = {"scope", "separator"} if name.startswith("$") else {"scope"}
        if scope:
            options.discard("scope")
        if kwargs.get("value_separator") is not None:
            options.discard("separator")
        values = [value] if isinstance(value, str) else list(value)
        option, equal_sign, option_value = values[-1].partition("=")
        if equal_sign and option in options:
            # escaped equal sign would not split the key and the value of the dictionary item
            values[-1] = f"\\{values[-1]}" if name.startswith("&") else f"{option}\\={option_value}"
        return Var.from_params(name=name, value=values, scope=scope, **kwargs)

    @staticmethod
    def resolve_variable_name(name: str) -> str | None:
        name = name.removeprefix("\\")
        if len(name) < 2 or name[0] not in "$@&":
            return None
        if name[1] != "{":
            name = f"{name[0]}{{{name[1:]}}}"
        return name

    @staticmethod
    def assign_is_item_access(assign: list[str]) -> bool:
        """Check whether the assignment is item access like ${var.item} or ${var}[item]."""
        for var_name in assign:
            var_parsed = search_variable(var_name)
            if var_parsed.items or "." in var_parsed.base:
                return True
        return False

    def replace_set_variable(
        self, node: KeywordCall, _kw_name: str, indent: str, assign: list[str]
    ) -> Var | list[Var] | None:
        args = node.get_tokens(Token.ARGUMENT)
        if not assign or (len(assign) != 1 and len(assign) != len(args)):
            return None
        if args:
            values = [arg.value if arg.value else "${EMPTY}" for arg in args]
        else:
            values = ["${EMPTY}"]
        scope = "LOCAL" if self.explicit_local else None
        if len(assign) == 1:
            var_name = assign[0]
            if len(values) > 1:
                var_name = "@" + var_name[1:]
            elif var_name.startswith("$") and is_list_variable(values[0]):
                # Set Variable returns a list here, but VAR would join its items into a string
                return None
            elif not var_name.startswith("$") and is_scalar_variable(values[0]):
                # value is converted to a list or dictionary here, but VAR would use it as a single item
                return None
            return self.create_var(
                name=var_name, value=values, separator=self.formatting_config.separator, indent=indent, scope=scope
            )
        if any(is_list_variable(value) for value in values):
            return None  # number of the values is not known
        return [
            self.create_var(
                name=var_assign, value=value, separator=self.formatting_config.separator, indent=indent, scope=scope
            )
            for var_assign, value in zip(assign, values, strict=False)
        ]

    def replace_set_variable_scope(self, node: KeywordCall, kw_name: str, indent: str, assign: list[str]) -> Var | None:
        args = node.get_tokens(Token.ARGUMENT)
        if not args or assign:
            return None
        scope_str = self.SET_SCOPE[kw_name]
        var_name = args[0].value
        var_name = self.resolve_variable_name(var_name)
        if not var_name:
            return None
        if len(args) > 1:
            values = [arg.value for arg in args[1:]]
            if kw_name == self.SUPPORTS_CHILDREN_ARG and any(value.startswith("children=") for value in values):
                return None
            # several values can't be set to a scalar, but @{list} and &{dict} already have the right type
            if len(values) > 1 and var_name.startswith("$"):
                if all("=" in value for value in values):
                    var_name = "&" + var_name[1:]
                else:
                    var_name = "@" + var_name[1:]
        else:
            values = [var_name]
        scope = scope_str.upper() if self.explicit_local or scope_str != "local" else None
        return self.create_var(
            name=var_name, value=values, separator=self.formatting_config.separator, indent=indent, scope=scope
        )

    def replace_set_variable_if_kw(self, node: KeywordCall, _kw_name: str, indent: str, assign: list[str]) -> If | None:
        """
        Replace Set Variable If keyword with IF.

        # ${var}    Set Variable If    ${cond}    1
        # IF    ${cond}    VAR    1    ELSE    VAR    ${None}

        # ${var}    Set Variable If    ${cond}    1    2
        # IF    ${cond}    VAR    1    ELSE    VAR    2

        # ${var}    Set Variable If    ${cond}    1    ${cond2}    1
        # IF    ${cond}    VAR    1    ELSE IF    ${cond2}    VAR    1    ELSE    VAR    ${None}

        # Set Variable If    @{ITEMS} -> cannot be converted
        # @{var}    Set Variable If    ${cond}    ${items} -> VAR would use ${items} as a single item
        """
        if not self.replace_set_variable_if or len(assign) != 1 or not assign[0].startswith("$"):
            return None
        args = [arg.value for arg in node.get_tokens(Token.ARGUMENT)]
        if len(args) < 2 or any(is_list_variable(arg) for arg in args):
            return None
        scope = "LOCAL" if self.explicit_local else None
        in_block_indent = indent + self.formatting_config.indent
        separator = self.formatting_config.separator
        var_name = assign[0]
        head = tail = None
        while True:
            if not args:
                condition, value = None, "${None}"
            elif len(args) == 1:
                condition, value = None, args[0]
            else:
                condition, value = args[:2]
            variable = self.create_var(
                name=var_name, value=value, separator=separator, indent=in_block_indent, scope=scope
            )
            if tail:
                if condition:
                    header = ElseIfHeader.from_params(condition=condition, indent=indent, separator=separator)
                else:
                    header = ElseHeader.from_params(indent=indent)
            else:
                header = IfHeader.from_params(condition=condition, indent=indent, separator=separator)
            if_node = If(header=header, body=[variable])
            if head:
                tail.orelse = if_node  # type: ignore[union-attr]
            else:
                head = if_node
                head.end = End.from_params(indent=indent)
            tail = if_node
            if len(args) < 2:
                return head
            args = args[2:]

    def replace_catenate_kw(self, node: KeywordCall, _kw_name: str, indent: str, assign: list[str]) -> Var | None:
        # not items - VAR with ${EMPTY}
        if not self.replace_catenate or len(assign) != 1:
            return None
        args = node.get_tokens(Token.ARGUMENT)
        if not args:
            return None
        var_name = assign[0]
        values = [arg.value if arg.value else "${EMPTY}" for arg in args]
        if values[0].startswith("SEPARATOR="):
            separator = values[0].replace("SEPARATOR=", "", 1) or "${EMPTY}"
            values = values[1:]
            if not values:
                values = ["${EMPTY}"]
        else:
            separator = "${SPACE}"
        scope = "LOCAL" if self.explicit_local else None
        return self.create_var(name=var_name, value=values, indent=indent, value_separator=separator, scope=scope)

    def replace_create_list_kw(self, node: KeywordCall, _kw_name: str, indent: str, assign: list[str]) -> Var | None:
        if not self.replace_create_list or len(assign) != 1:
            return None
        var_name = assign[0]
        var_name = "@" + var_name[1:]
        args = node.get_tokens(Token.ARGUMENT)
        if args:
            values = [arg.value if arg.value else "${EMPTY}" for arg in args]
        else:
            values = ["@{EMPTY}"]
        scope = "LOCAL" if self.explicit_local else None
        return self.create_var(
            name=var_name, value=values, separator=self.formatting_config.separator, indent=indent, scope=scope
        )

    def _split_dict_items(self, items: list[str]) -> tuple[list[str], list[str]]:
        separate = []
        for item in items:
            _name, value = split_from_equals(item)
            if value is not None or is_dict_variable(item):
                break
            separate.append(item)
        return separate, items[len(separate) :]

    @staticmethod
    def _combine_separated_items(items: list[str]) -> list[str]:
        if not items:
            return items
        combined = [f"{key}={value}" for key, value in zip(items[::2], items[1::2], strict=False)]
        if len(items) % 2 != 0:
            combined.append(items[-1])
        return combined

    def replace_create_dictionary_kw(
        self, node: KeywordCall, _kw_name: str, indent: str, assign: list[str]
    ) -> Var | None:
        if not self.replace_create_dictionary or len(assign) != 1:
            return None
        var_name = assign[0]
        var_name = "&" + var_name[1:]
        args = node.get_tokens(Token.ARGUMENT)
        if args:
            values = [arg.value for arg in args]
            if any(not value for value in values):
                return None
            separate, combined = self._split_dict_items(values)
            values = self._combine_separated_items(separate) + combined
        else:
            values = ["&{EMPTY}"]
        scope = "LOCAL" if self.explicit_local else None
        return self.create_var(
            name=var_name, value=values, separator=self.formatting_config.separator, indent=indent, scope=scope
        )
