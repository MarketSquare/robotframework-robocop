*** Test Cases ***
Scalar
    VAR    ${var}    scope\=value
    VAR    ${var}    separator\=value
    VAR    ${first}    scope\=value
    VAR    ${second}    separator\=value
    IF    ${condition}
        VAR    ${var}    scope\=value
    ELSE
        VAR    ${var}    separator\=value
    END
    IF    ${condition}
        VAR    ${var}    scope\=value
    ELSE
        VAR    ${var}    value
    END
    VAR    ${var}    first    scope\=value    separator=${SPACE}
    VAR    ${var}    first    separator=value    separator=${SPACE}
    VAR    ${var}    scope=value    scope=TEST
    VAR    ${var}    separator\=value    scope=TEST

List
    VAR    @{list}    scope=value    first
    VAR    @{list}    first    scope\=value
    VAR    @{list}    scope=value    separator=value

Dictionary
    VAR    &{dict}    scope=value    key=value
    VAR    &{dict}    key=value    \scope=value
