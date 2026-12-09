*** Test Cases ***
Extended Output Check
    FOR    ${item}    IN    @{list}
        @{list}    Set Variable    stuff
        ${list} =    Set Variable    stuff
        Set Test Variable    \${list}    stuff
    END
    FOR    ${list}    IN    @{list}
        Log    ${list}
    END
