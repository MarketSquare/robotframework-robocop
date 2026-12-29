*** Keywords ***
Comment Before IF
    ${page}    # the start page
    ...    IF    ${ADMIN}    Open Admin Page    ELSE    Open Page
    Log    ${page}

Comment Before IF In Loop
    FOR    ${user}    IN    @{USERS}
        ${page}
        # the start page
        ...    IF    $user == 'admin'
        ...    Open Admin Page
        Log    ${page}
    END
    Log    done

Other Keyword
    ${page}    IF    ${ADMIN}    Open Admin Page    # an IF without a comment inside
    Open Admin Page         admin
