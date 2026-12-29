*** Test Cases ***
Teardown Before VAR
    VAR    ${value}    one
    Log    ${value}
    [Teardown]    Log    cleanup

Teardown Between Calls And VAR
    Log    first
    VAR    ${value}
    ...    one
    IF    True    Log    ${value}
    VAR    ${value}    two
    Log    ${value}
    [Teardown]    Log    cleanup
