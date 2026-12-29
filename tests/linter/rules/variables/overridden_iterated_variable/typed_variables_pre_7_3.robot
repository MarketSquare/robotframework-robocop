*** Test Cases ***
Colon Suffix Treated Literally Before RF 7.3
    FOR    ${item}    IN    @{list}
        ${list: list} =    Create List    a    b
        ${list: list} =    IF    ${cond}    Create List    a    ELSE    Create List    b
    END
    FOR    ${list: str}    IN    @{list}
        Log    ${list}
    END
    FOR    ${item}    IN    @{items: list}
        ${items: list} =    Create List    a    b
    END
