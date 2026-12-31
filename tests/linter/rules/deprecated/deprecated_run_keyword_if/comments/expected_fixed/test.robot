*** Test Cases ***
One Branch
    IF    ${condition}
        Keyword    # why
    END
    IF    not (${condition})
        Keyword    ${arg}    # why not
    END
    IF    ${condition}
        ${var}    Keyword    # assigned
    ELSE
        ${var}    Set Variable    ${None}
    END

Every Branch
    IF    ${condition}
        Keyword    # first
    ELSE IF    ${other_condition}
        Other Keyword    ${arg}    # second
    ELSE
        Final Keyword    # third
    END

Different Positions
    IF    ${condition}
        Keyword    # after the condition    # after the keyword
    END
    IF    ${condition}
        Keyword    # in its own line
    ELSE
        Keyword2
    END

With Separators
    IF    ${condition}
        Keyword    # Log    ${arg}
    END

Skipped Branch
    IF    ${condition}
        ${var}    Keyword    # new value    # old value
    END

Without Condition
    Run Keyword If    ELSE    ELSE    # incomplete
    Run Keyword If    ELSE    Keyword    # incomplete
