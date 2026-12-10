*** Test Cases ***
Override Indexed Iterator
    FOR    ${item}    IN    @{dict}[items]
        ${dict}[items] =    Create List
    END
