*** Test Cases ***
One comment
    ${user}    ${password}    Set Variable    admin    secret    # credentials

Comment for each value
    ${user}    ${password}    Set Variable
    ...    admin    # default user
    ...    secret    # default password
    Log    ${user}

Inline IF
    ${user}    ${password}    IF    ${guest}    Set Variable    guest    guest    ELSE    Set Variable    admin    secret    # credentials
    ${user}    IF    ${guest}    Set Variable    # first
    ...    guest    # second
    ...    ELSE    Set Variable    admin
