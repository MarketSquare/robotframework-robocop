*** Variables ***
${MY_VAR}         value
${OTHER_VAR}      ${my_var}
${BEFORE_VAR}     ${after_var}
${AFTER_VAR}      value
@{MY_LIST}        a    b
&{MY_DICT}        k=v
${DUP_VAR}        1
${dup_var}        2

*** Test Cases ***
Consistent And Inconsistent Section Variables
    Log    ${MY_VAR}
    Log    ${my_var}
    Log    ${my var}
    Log    @{my_list}
    Log    &{my_dict}
    Log    ${late_var}
    Log    ${DUP_VAR}
    Log    ${dup_var}

Local Assignment Shadowing Section Variable
    ${myVar}    Set Variable    local
    Log    ${myVar}

*** Keywords ***
Keyword Using Section Variables
    Log    ${My_Var}
    Log    ${other var}

Keyword With Shadowing Argument
    [Arguments]    ${my_var}
    Log    ${my_var}

*** Variables ***
${LATE_VAR}       value
