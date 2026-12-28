*** Test Cases ***
List
    VAR    @{ARGS}    --env=ci    --retries=2    scope=TEST
    VAR    @{URLS}    http://host/?a=1    http://host/?b=2    scope=SUITE
    VAR    @{LIST}    a=1    b=2    scope=TEST
    VAR    @{LIST}    first    b=2    scope=TEST

List assigned to scalar
    ${copy}    Set Variable    @{LIST}
    ${row} =    Set Variable    @{TABLE}[0]
    ${copy}    IF    ${condition}    Set Variable    @{LIST}    ELSE    Set Variable    ${None}
    VAR    @{copy}    @{LIST}

Dictionary
    VAR    &{DICT}    a=1    b=2    scope=TEST
    VAR    &{DICT}    &{BASE}    b=2    scope=TEST
    VAR    &{DICT}    &{BASE}    &{OTHER}    scope=GLOBAL
