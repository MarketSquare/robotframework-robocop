*** Keywords ***
Teardown Before Statements
    [Arguments]    ${arg}
    IF    True    Log    inline if
    Log    first
    RETURN    ${arg}
    [Teardown]    Log    cleanup

Invalid Arguments
    Log    not moved
    [Arguments]    ${a}=1    ${b}
