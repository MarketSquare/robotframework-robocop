*** Keywords ***
Teardown Before Statements
    [Teardown]    Log    cleanup
    IF    True    Log    inline if
    Log    first
    [Arguments]    ${arg}
    RETURN    ${arg}

Invalid Arguments
    Log    not moved
    [Arguments]    ${a}=1    ${b}
