*** Test Cases ***
Scalar converted to list or dictionary
    @{list}    Set Variable    ${items}
    @{list}    Set Variable    ${items}[0]
    &{dict}    Set Variable    ${items}
    @{list}    Set Variable If    ${condition}    ${items}
    @{list}    IF    ${condition}    Set Variable    ${items}    ELSE    Set Variable    ${other}

Unknown number of values
    ${first}    ${second}    Set Variable    @{one}    value
