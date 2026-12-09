*** Test Cases ***
Override Iterator With Typed Variables
    FOR    ${item}    IN    @{list}
        ${list: list} =    Create List    a    b
        VAR    ${list: list}    a    b
    END
    FOR    ${list: str}    IN    @{list}
        Log    ${list}
    END
