*** Test Cases ***
Nested Run Keywords
    Run Keyword If    ${condition}    Run Keywords    First    Second
    Run Keyword If    ${condition}    Run Keywords    First    ${arg}    AND    Second
    Run Keyword Unless    ${condition}    BuiltIn.Run Keywords    First    Second

In One Branch
    Run Keyword If    ${condition}    First
    ...    ELSE    Run Keywords    Second    Third

With Assign
    ${result}    Run Keyword If    ${condition}    Run Keywords    First    AND    Second

Without Keywords
    Run Keyword If    ${condition}    Run Keywords
