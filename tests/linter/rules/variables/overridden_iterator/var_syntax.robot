*** Test Cases ***
Override Iterator With VAR
    FOR    ${item}    IN    @{list}
        VAR    @{list}    stuff
        VAR    ${list} =    stuff
        VAR    @{list}    stuff    scope=TEST
        VAR    @{list}    stuff    scope=SUITE
        VAR    @{list}    stuff    scope=GLOBAL
        VAR    @{list}
        VAR    ${other}    @{list}
    END
    VAR    @{list}    after_loop
