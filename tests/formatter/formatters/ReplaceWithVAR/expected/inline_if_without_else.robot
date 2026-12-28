*** Test Cases ***
Else If
    IF    ${condition}
        VAR    ${var}    1
    ELSE IF    ${other}
        ${var}    Custom Keyword
    ELSE
        VAR    ${var}    ${None}
    END

Several variables
    IF    ${condition}
        VAR    ${first}    1
        VAR    ${second} =    2
    ELSE
        VAR    ${first}    ${None}
        VAR    ${second} =    ${None}
    END

List and dictionary
    IF    ${condition}
        VAR    @{list}    1    2
    ELSE
        VAR    @{list}    @{EMPTY}
    END
    IF    ${condition}
        VAR    &{dict}    key=value
    ELSE
        VAR    &{dict}    &{EMPTY}
    END
    IF    ${condition}
        VAR    @{scalar}    1    2
    ELSE
        VAR    ${scalar}    ${None}
    END

No assignment
    IF    ${condition}
        VAR    ${var}    1    scope=TEST
    END
