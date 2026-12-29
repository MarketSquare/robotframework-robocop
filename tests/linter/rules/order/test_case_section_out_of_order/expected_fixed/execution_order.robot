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
