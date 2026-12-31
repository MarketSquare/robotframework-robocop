*** Test Cases ***
Without AND
    Run Keyword If    ${condition}    Run Keywords    First    Second
    Run Keyword Unless    ${condition}    Run Keywords    First    Second
    Run Keyword If    ${condition}    First    ELSE    Run Keywords    Second    Third

With AND
    Run Keyword If    ${condition}    Run Keywords    First    ${arg}    AND    Second

Keyword Name From Variable
    Run Keyword If    ${condition}    Run Keywords    ${keyword}    ${arg}    AND    Second
    Run Keyword If    ${condition}    Run Keywords    First    ${keyword}
    Run Keyword If    ${condition}    @{keyword_with_args}
    Run Keyword If    ${condition}    Run Keywords    First    ${keywords}[0]
    Run Keyword If    ${condition}    ${keywords}[name]    ${arg}
    Run Keyword If    ${condition}    Open ${name} Page    ${arg}    ELSE    %{KEYWORD}

Keyword Name Like Statement
    Run Keyword If    ${condition}    Run Keywords    First    RETURN
    Run Keyword If    ${condition}    BREAK    ${arg}    ELSE    Return    ${arg}

Escaped Keyword Name
    Run Keyword If    ${condition}    Run Keywords    First    \No Operation

List Variable
    Run Keyword If    ${condition}    Run Keywords    @{keywords}
    Run Keyword If    ${condition}    Run Keywords    First    @{keywords}
    Run Keyword If    ${condition}    Run Keywords    First    @{args}    AND    Second

Returned Value
    ${result}    Run Keyword If    ${condition}    Run Keywords    First    AND    Second

Invalid
    Run Keyword If    ${condition}    Run Keywords
    Run Keyword If    ${condition}    Run Keywords    First    AND
