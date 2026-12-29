*** Test Cases ***
Two Items
    Log    first
    [Teardown]    Log    cleanup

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
    [Timeout]    10s
    FOR    ${item}    IN    a    b
        Log    ${item}
    END
    # about the tags
    [Tags]    tag
    Log
    ...    multi line
    [Teardown]    Log    cleanup
    IF    True
        Log    if
    END
    [Documentation]    Documentation
    Log    last
