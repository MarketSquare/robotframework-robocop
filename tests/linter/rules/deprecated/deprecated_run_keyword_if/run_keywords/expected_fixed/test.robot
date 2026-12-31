*** Test Cases ***
Nested Run Keywords
    Run Keyword If    ${condition}    Run Keywords    First    Second
    Run Keyword If    ${condition}    Run Keywords    First    ${arg}    AND    Second
    Run Keyword Unless    ${condition}    BuiltIn.Run Keywords    First    Second

In One Branch
    Run Keyword If    ${condition}    First
    ...    ELSE    Run Keywords    Second    Third

Other Run Keyword Variants
    Run Keyword If    ${condition}    Run Keyword And Ignore Error    First
    Run Keyword If    ${condition}    First    ELSE    wait_until_keyword_succeeds    3x    1s    Second

With Assign
    ${result}    Run Keyword If    ${condition}    Run Keywords    First    AND    Second

Without Keywords
    Run Keyword If    ${condition}    Run Keywords

Variable In Keyword Name
    Run Keyword If    ${condition}    @{keyword_with_args}
    Run Keyword If    ${condition}    ${keywords}[0]    ${arg}
    Run Keyword If    ${condition}    First    ELSE    Open ${name} Page

Keyword Name From Variable
    IF    ${condition}
        Run Keyword    ${keyword}    ${arg}
    END
