*** Test Cases ***
Teardown Before Inline IF
    [Teardown]    Log    cleanup
    IF    True    Set Test Variable    ${value}    one
    Log    ${value}

Teardown Between Calls And Blocks
    [Tags]    tag
    Log    first
    [Teardown]    Log    cleanup
    FOR    ${item}    IN    a    b
        Log    ${item}
    END
    Log
    ...    second

Multiline Settings
    # comment
    [Teardown]    Run Keywords
    ...    Log    first
    ...    AND    Log    second
    ${value}    Set Variable
    ...    one
    [Tags]    tag1
    ...    tag2    # comment
    Log    ${value}
    [Documentation]    Several issues fixed
    ...    at once.

Call In Name Line    Log    first
    [Teardown]    Log    cleanup
    Log    second

Setting In Name Line    [Teardown]    Log    cleanup
    Log    not moved

Repeated Setting
    [Teardown]    Log    cleanup
    Log    not moved
    [Teardown]    Log    ignored

Teardown Before All Kinds Of Statements
    [Teardown]    Log    cleanup
    Log    single line
    Log
    ...    multi line
    IF    True    Log    inline if
    FOR    ${item}    IN    a    b
        Log    ${item}
    END
    IF    True
        Log    if
    ELSE
        Log    else
    END
    Log    last

Settings Between All Kinds Of Statements
    FOR    ${item}    IN    a    b
        Log    ${item}
    END
    [Teardown]    Log    cleanup
    IF    True    Log    inline if
    [Tags]    tag
    Log
    ...    multi line
    [Documentation]    Documentation
    Log    single line

Tags After Blocks
    IF    True    Log    inline if
    Log    single line
    FOR    ${item}    IN    a    b
        Log    ${item}
    END
    [Tags]    tag

Suppressed Setting
    [Tags]    tag
    [Documentation]    not moved    # robocop: off=ORD01
    [Teardown]    Log    cleanup
    Log    not moved

Setting In Disabled Block
    # robocop: off=NAME02
    [Teardown]    log    cleanup
    # robocop: on=NAME02
    Log    not moved

Noqa In Changed Lines
    [Teardown]    Log    cleanup
    Log    not moved    # noqa
    Log    not moved

Disabler Outside Changed Lines
    Log    first    # robocop: off=NAME02
    [Teardown]    Log    cleanup
    Log    second

Comments Above Settings    # stays in the name line
    # about the teardown
    [Teardown]    Log    cleanup
    # about the first call
    Log    first
    # about the tags
    # in two lines
    [Tags]    tag
    FOR    ${item}    IN    a    b
        Log    ${item}
    END
    # last comment

Empty Lines Around Settings
    [Teardown]    Log    cleanup

    Log    first

    [Tags]    tag

    Log    second

Separated Comment Above Teardown
    Log    first
    [Tags]    tag
    # comment

    [Teardown]    Log    cleanup
