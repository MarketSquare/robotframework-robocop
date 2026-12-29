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
