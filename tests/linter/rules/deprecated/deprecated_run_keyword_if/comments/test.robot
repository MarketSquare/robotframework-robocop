*** Test Cases ***
One Branch
    Run Keyword If    ${condition}    Keyword    # why
    Run Keyword Unless    ${condition}    Keyword    ${arg}    # why not
    ${var}    Run Keyword If    ${condition}    Keyword    # assigned

Every Branch
    Run Keyword If    ${condition}    Keyword    # first
    ...    ELSE IF    ${other_condition}    Other Keyword    ${arg}    # second
    ...    ELSE    Final Keyword    # third

Different Positions
    Run Keyword If    ${condition}    # after the condition
    ...    Keyword    # after the keyword
    Run Keyword If    ${condition}    Keyword
    # in its own line
    ...    ELSE    Keyword2
    Run Keyword If    ${condition}    Run Keywords    First Keyword    AND    Second Keyword    # after both

With Separators
    Run Keyword If    ${condition}    Keyword    # Log    ${arg}

Skipped Branch
    ${var}    Run Keyword If    ${condition}    Keyword    # new value
    ...    ELSE    Set Variable    ${var}    # old value
