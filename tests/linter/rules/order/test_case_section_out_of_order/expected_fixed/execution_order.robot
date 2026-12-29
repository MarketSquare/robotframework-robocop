*** Test Cases ***
Teardown Before Inline IF
    IF    True    Set Test Variable    ${value}    one
    Log    ${value}
    [Teardown]    Log    cleanup

Teardown Between Calls And Blocks
    [Tags]    tag
    Log    first
    FOR    ${item}    IN    a    b
        Log    ${item}
    END
    Log
    ...    second
    [Teardown]    Log    cleanup

Multiline Settings
    # comment
    [Documentation]    Several issues fixed
    ...    at once.
    [Tags]    tag1
    ...    tag2    # comment
    ${value}    Set Variable
    ...    one
    Log    ${value}
    [Teardown]    Run Keywords
    ...    Log    first
    ...    AND    Log    second

Call In Name Line    Log    first
    Log    second
    [Teardown]    Log    cleanup

Setting In Name Line    [Teardown]    Log    cleanup
    Log    not moved

Repeated Setting
    [Teardown]    Log    cleanup
    Log    not moved
    [Teardown]    Log    ignored

Teardown Before All Kinds Of Statements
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
    [Teardown]    Log    cleanup

Settings Between All Kinds Of Statements
    [Documentation]    Documentation
    FOR    ${item}    IN    a    b
        Log    ${item}
    END
    IF    True    Log    inline if
    [Tags]    tag
    Log
    ...    multi line
    Log    single line
    [Teardown]    Log    cleanup

Tags After Blocks
    [Tags]    tag
    IF    True    Log    inline if
    Log    single line
    FOR    ${item}    IN    a    b
        Log    ${item}
    END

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
    Log    second
    [Teardown]    Log    cleanup
