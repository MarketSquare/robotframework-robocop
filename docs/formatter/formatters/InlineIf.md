# InlineIf

Replaces IF blocks with inline IF.

???+ note
    Required Robot Framework version: >=5.0

{{ configure_hint("InlineIf") }}

It will only replace IF block if it can fit in one line shorter than ``line_length`` parameter (default: ``80`` characters).

Simple IF blocks that will be replaced by inline IF:

=== "Before"

    ```robotframework
    *** Keywords ***
    Keyword
        IF    $condition1
            Keyword    argument
        ELSE IF    $condition2
            Keyword    argument2
        END
        IF    $condition2
            RETURN
        END
    ```

=== "After"

    ```robotframework
    *** Keywords ***
    Keyword
        IF    $condition1    Keyword    argument    ELSE IF    $condition2    Keyword    argument2
        IF    $condition2    RETURN
    ```

## Assignments

Assignments are also supported as long as all ELSE and ELSE IF branches have matching return variables and there is ELSE
branch. ELSE branch is required because without it assignment variable would be overwritten with ``None`` without
your consent:

=== "Before"

    ```robotframework
    *** Keywords ***
        Keyword
        # assignment variable but missing ELSE
        IF    $condition
            ${var}    Keyword
        END
        # assignment variables and ELSE branch
        IF    $condition
            ${var}    ${var2}    Keyword
        ELSE
            ${var}    ${var2}    Keyword 2
        END
        # assignment variable and ELSE branch but variable name does not match
        IF    $condition
            ${var}    Keyword
        ELSE
            ${other_var}    Keyword 2
        END
    ```

=== "After"

    ```robotframework
    *** Keywords ***
        Keyword
        # assignment variable but missing ELSE
        IF    $condition
            ${var}    Keyword
        END
        # assignment variables and ELSE branch
        ${var}    ${var2}    IF    $condition    Keyword    ELSE    Keyword 2
        # assignment variable and ELSE branch but variable name does not match
        IF    $condition
            ${var}    Keyword
        ELSE
            ${other_var}    Keyword 2
        END
    ```

## IF, ELSE IF and ELSE in the arguments

Robot Framework splits an inline IF on every ``IF``, ``ELSE IF`` and ``ELSE``, also when they belong to the keyword that
is called. IF blocks with such a keyword are not replaced:

```robotframework
*** Keywords ***
Keyword
    IF    $condition
        Run Keyword If    $other    Keyword    ELSE    Other Keyword
    END
```

## Line length

Inline IF will be only used if resulting IF will be shorter than ``line_length`` parameter (default value is ``80``).
Multi statements IF blocks are also skipped:

=== "Before"

    ```robotframework
    *** Keywords ***
    Keyword
        FOR    ${var}    IN    @{array}
            # Infline IF would not fit under --line-length
            IF    $condition == "some value"
                Longer Keyword That Will Not Fit In One Line    ${argument}    ${argument2}
            ELIF    $condition == "other value"
                Longer Keyword That Will Not Fit In One Line    ${argument3}    ${argument4}
            END
        END
        # multi statements inside IF
        IF    $condition
            Keyword
            Other Keyword
        END
    ```

=== "After"

    ```robotframework
    *** Keywords ***
    Keyword
        FOR    ${var}    IN    @{array}
            # Infline IF would not fit under --line-length
            IF    $condition == "some value"
                Longer Keyword That Will Not Fit In One Line    ${argument}    ${argument2}
            ELIF    $condition == "other value"
                Longer Keyword That Will Not Fit In One Line    ${argument3}    ${argument4}
            END
        END
        # multi statements inside IF
        IF    $condition
            Keyword
            Other Keyword
        END
    ```

``line_length`` parameter is configurable. Note that ``line_length`` is different than global ``--line-length`` (used
in other formatters such as SplitTooLongLine):

=== ":octicons-command-palette-24: cli"

    ```bash
    robocop format --line-length 80 --configure InlineIf.line_length=140
    ```

=== ":material-file-cog-outline: toml"

    ```toml
    [tool.robocop.format]
    line-length = 80
    configure = [
        "InlineIf.line_length=140"
    ]
    ```

With above configuration ``InlineIf`` will be configured to use ``line_length`` of 140 character limits and
global ``--line-length`` is set to 80 (and is not used by ``InlineIf``).

## Too long inline IF

Too long inline IFs (over ``line_length`` character limit) will be replaced with normal IF block:

=== "Before"

    ```robotframework
    *** Keywords ***
    Keyword
        ${var}    ${var2}    IF    $condition != $condition2    Longer Keyword Name    ${argument}    values    ELSE IF    $condition2    Short Keyword    ${arg}  # comment
    ```

=== "After"

    ```robotframework
    *** Keywords ***
    Keyword
        # comment
        IF    $condition != $condition2
            ${var}    ${var2}    Longer Keyword Name    ${argument}    values
        ELSE IF    $condition2
            ${var}    ${var2}    Short Keyword    ${arg}
        ELSE
            ${var}    ${var2}    Set Variable    ${None}    ${None}    # ELSE branch added to replicate missing ELSE in inline if
        END
    ```

Since in above example ``${var}`` and ``${var2}`` variables were used in assignment `Robocop` added missing ``ELSE`` branch
to set variable values to ``None`` if no other condition matches. If there is ``ELSE`` branch, or there are no assignments
in formatted inline IF, `Robocop` will not add it.
