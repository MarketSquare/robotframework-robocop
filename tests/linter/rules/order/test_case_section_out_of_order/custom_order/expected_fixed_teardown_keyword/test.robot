*** Test Cases ***
Two Items
    [Teardown]    Log    cleanup
    Log    first

Settings Only At The Start
    [Tags]    tag
    [Documentation]    Documentation
    Log    first

Settings Between Statements
    Log    first
    [Tags]    tag
    IF    True    Log    second
    [Documentation]    Documentation
    Log    third

All Kinds Of Items
    [Teardown]    Log    cleanup
    [Timeout]    10s
    FOR    ${item}    IN    a    b
        Log    ${item}
    END
    # about the tags
    [Tags]    tag
    Log
    ...    multi line
    IF    True
        Log    if
    END
    [Documentation]    Documentation
    Log    last
