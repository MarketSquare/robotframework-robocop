*** Test Cases ***
Two Items
    Log    first
    [Teardown]    Log    cleanup

Settings Only At The Start
    Log    first
    [Documentation]    Documentation
    [Tags]    tag

Settings Between Statements
    Log    first
    IF    True    Log    second
    Log    third
    [Documentation]    Documentation
    [Tags]    tag

All Kinds Of Items
    [Timeout]    10s
    FOR    ${item}    IN    a    b
        Log    ${item}
    END
    Log
    ...    multi line
    IF    True
        Log    if
    END
    Log    last
    [Documentation]    Documentation
    # about the tags
    [Tags]    tag
    [Teardown]    Log    cleanup
