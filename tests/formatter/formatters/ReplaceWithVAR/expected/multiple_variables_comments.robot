*** Test Cases ***
One comment
    # credentials
    VAR    ${user}    admin
    VAR    ${password}    secret

Comment for each value
    # default user
    # default password
    VAR    ${user}    admin
    VAR    ${password}    secret
    Log    ${user}

Inline IF
    IF    ${guest}
        VAR    ${user}    guest
        VAR    ${password}    guest
    ELSE
        # credentials
        VAR    ${user}    admin
        VAR    ${password}    secret
    END
    IF    ${guest}
        # first
        # second
        VAR    ${user}    guest
    ELSE
        VAR    ${user}    admin
    END
