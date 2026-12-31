*** Test Cases ***
Teardown Before VAR
    [Teardown]    Log    cleanup
    VAR    ${value}    one
    Log    ${value}

Teardown Between Calls And VAR
    Log    first
    [Teardown]    Log    cleanup
    VAR    ${value}
    ...    one
    IF    True    Log    ${value}
    VAR    ${value}    two
    Log    ${value}
