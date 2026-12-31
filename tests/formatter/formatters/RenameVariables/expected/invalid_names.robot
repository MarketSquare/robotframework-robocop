*** Test Cases ***
Set Variable
    ${local}    Set Variable    value
    Set Test Variable    name    ${local}
    Set Suite Variable    $    ${local}
    Set Local Variable    name    ${local}
    Set Local Variable    $    ${local}
    Log    ${local}    ${OTHER}


*** Keywords ***
Arguments
    [Arguments]    name    default=${VALUE}    ${arg}
    Log    ${arg}    ${NAME}
