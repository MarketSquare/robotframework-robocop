*** Test Cases ***
Override Iterator Inside Group
    FOR    ${item}    IN    @{list}
        GROUP    Nested Group
            @{list} =    Set Variable    stuff
        END
    END
