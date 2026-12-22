*** Test Cases ***
List
    Set Test Variable    @{ARGS}    --env=ci    --retries=2
    Set Suite Variable    @{URLS}    http://host/?a=1    http://host/?b=2
    Set Test Variable    @LIST    a=1    b=2
    Set Test Variable    @{LIST}    first    b=2

Dictionary
    Set Test Variable    &{DICT}    a=1    b=2
    Set Test Variable    &{DICT}    &{BASE}    b=2
    Set Global Variable    &DICT    &{BASE}    &{OTHER}
