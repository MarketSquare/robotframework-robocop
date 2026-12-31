*** Test Cases ***
Keyword In New Line
    IF    ${ADMIN}
    ...    Open Admin Page
    Page Should Contain    Welcome

Condition And Branches In New Lines
    ${page}    IF
    ...    ${ADMIN}
    ...    Open Admin Page    ${USER}
    ...    ELSE IF    ${GUEST}
    ...    Open Guest Page
    ...    ELSE
    ...    Open Start Page

Empty Lines Before Continuation
    IF    ${ADMIN}

    ...    Open Admin Page

    ...    ELSE    Open Start Page


    Page Should Contain    Welcome

Comments
    ${page}    # who is it
    ...    IF    ${ADMIN}    # admin
    ...    Open Admin Page    # page

*** Keywords ***
In Loop
    FOR    ${user}    IN    @{USERS}
        IF    ${user}
        ...    Open Admin Page

    END
