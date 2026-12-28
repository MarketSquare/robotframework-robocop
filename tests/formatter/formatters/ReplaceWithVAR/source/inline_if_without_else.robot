*** Test Cases ***
Else If
    ${var}    IF    ${condition}    Set Variable    1    ELSE IF    ${other}    Custom Keyword

Several variables
    ${first}    ${second} =    IF    ${condition}    Set Variable    1    2

List and dictionary
    @{list}    IF    ${condition}    Create List    1    2
    &{dict}    IF    ${condition}    Create Dictionary    key=value
    ${scalar}    IF    ${condition}    Create List    1    2

No assignment
    IF    ${condition}    Set Test Variable    ${var}    1
