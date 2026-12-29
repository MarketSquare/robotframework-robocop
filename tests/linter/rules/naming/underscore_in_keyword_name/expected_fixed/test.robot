*** Settings ***
Documentation  doc


*** Test Cases ***
Test
    [Documentation]  doc
    [Tags]  sometag
    Pass
    Keyword
    No Operation

Test Underscore
    Embedded Keyword With ${variable_with_underscore}

Templated test
    [Template]    With Underscore


*** Keywords ***
Keyword
    [Documentation]  this is doc
    No Operation
    Pass
    No Operation
    Fail

Embedded Keyword With ${variable_with_underscore}
    Log    ${variable_with_underscore}

Run Keywords
    Run Keyword If    ${condition}
    ...    Run keywords
    ...        Name    ${arg}    AND
    ...        Underscore    1    AND
    ...        Under sc ore

Short Keyword With Underscores
    [Documentation]    BUG:GITHUB-1417
    Line Longer Than Keyword Name
