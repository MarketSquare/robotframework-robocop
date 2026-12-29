*** Test Cases ***
Set Variable
    ${local}    Set Variable    value
    Set Test Variable    name    ${LOCAL}
    Set Suite Variable    $    ${LOCAL}
    Set Local Variable    name    ${LOCAL}
    Set Local Variable    $    ${LOCAL}
    Log    ${LOCAL}    ${other}


*** Keywords ***
Arguments
    [Arguments]    name    default=${VALUE}    ${ARG}
    Log    ${ARG}    ${name}
