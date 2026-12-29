*** Test Cases ***
Scalar
    ${var}    Set Variable    scope=value
    ${var}    Set Variable    separator=value
    ${first}    ${second}    Set Variable    scope=value    separator=value
    ${var}    Set Variable If    ${condition}    scope=value    separator=value
    ${var}    IF    ${condition}    Set Variable    scope=value    ELSE    Set Variable    value
    ${var}    Catenate    first    scope=value
    ${var}    Catenate    first    separator=value
    Set Test Variable    ${var}    scope=value
    Set Test Variable    ${var}    separator=value

List
    @{list}    Create List    scope=value    first
    @{list}    Create List    first    scope=value
    @{list}    Create List    scope=value    separator=value

Dictionary
    &{dict}    Create Dictionary    scope=value    key=value
    &{dict}    Create Dictionary    key=value    scope=value
