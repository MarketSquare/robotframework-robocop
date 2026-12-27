*** Settings ***
Documentation  doc


*** Test Cases ***
Test
    [Documentation]  doc
    [Tags]  sometag
    Correct Keyword    arg


*** Keywords ***
Correct Keyword
    [Documentation]  this is doc
    [Tags]    xd
    [Arguments]    ${argument1}
    [Timeout]    30
    No Operation
    No Operation
    Fail
    [Teardown]    Log    Cleaning

Documentation After Tags
    [Documentation]  this is doc
    [Tags]    xd
    No Operation

Tags After Arguments
    [Documentation]  this is doc
    [Tags]    xd
    [Arguments]    ${argument1}
    Fail

Arguments After Timeout
    [Documentation]  this is doc
    [Arguments]    ${argument1}
    [Timeout]    30
    No Operation

Teardown After Teardown
    [Documentation]  this is doc
    No Operation
    No Operation
    [Teardown]    Log    Cleaning
