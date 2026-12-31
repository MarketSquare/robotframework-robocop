*** Test Cases ***
Override Iterator With Typed Variables
    FOR    ${item}    IN    @{list}
        ${list: list} =    Create List    a    b
        VAR    ${list: list}    a    b
        ${list: list} =    IF    ${cond}    Create List    a    ELSE    Create List    b
        Set Local Variable    \${list: list}    other
        TRY
            No Operation
        EXCEPT    AS    ${list: str}
            Log    ${list: str}
        END
    END
    FOR    ${list: str}    IN    @{list}
        Log    ${list}
    END
    FOR    ${item}    IN    @{items: list}
        ${items} =    Create List    a
        ${items: list} =    Create List    b
        VAR    ${items: list}    c
    END
