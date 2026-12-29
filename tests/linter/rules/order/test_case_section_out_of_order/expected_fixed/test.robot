*** Settings ***
Documentation    Test Suite

*** Test Cases ***
Correct
    [Documentation]    This is test Documentation
    [Tags]    tag1    tag2
    Keyword1
    [Teardown]    Teardown

Keyword After Teardown
    [Documentation]    This is test Documentation
    [Tags]    tag1    tag2
    Keyword1
    [Teardown]    Log    abc

Documentation After Tags
    [Documentation]    This is test Documentation
    [Tags]    tag1    tag2
    Keyword1

Tags After Timeout
    [Documentation]    This is test Documentation
    [Tags]    MyTag
    [Timeout]    30
    Keyword1

Timeout After Setup
    [Documentation]    This is test Documentation
    [Timeout]    30
    [Setup]    Log    Setting up
    Keyword1

Setup After Template
    [Documentation]    This is test Documentation
    [Setup]    Log    Setting up
    [Template]    Do Stuff
    a    b

Template After Teardown
    [Documentation]    This is test Documentation
    [Template]    Do Stuff
    a    b
    [Teardown]    Teardown


*** Keywords ***
Keyword1
    No Operation

Teardown
    No Operation

Do Stuff
    [Arguments]    ${arg1}    ${arg2}
    Log    ${arg1}
    Log    ${arg2}
