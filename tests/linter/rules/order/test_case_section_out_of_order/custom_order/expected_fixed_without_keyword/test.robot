*** Test Cases ***
Two Items
    Log    first
    [Teardown]    Log    cleanup

Settings Only At The Start
    [Documentation]    Documentation
    [Tags]    tag
    Log    first

Settings Between Statements
    Log    first
    [Documentation]    Documentation
    IF    True    Log    second
    [Tags]    tag
    Log    third

All Kinds Of Items
    [Timeout]    10s
    FOR    ${item}    IN    a    b
        Log    ${item}
    END
    [Documentation]    Documentation
    Log
    ...    multi line
    [Teardown]    Log    cleanup
    IF    True
        Log    if
    END
    # about the tags
    [Tags]    tag
    Log    last
