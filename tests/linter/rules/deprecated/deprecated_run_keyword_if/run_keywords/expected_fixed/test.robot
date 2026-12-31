*** Test Cases ***
Without AND
    IF    ${condition}
        First
        Second
    END
    IF    not (${condition})
        First
        Second
    END
    IF    ${condition}
        First
    ELSE
        Second
        Third
    END

With AND
    IF    ${condition}
        First    ${arg}
        Second
    END

Keyword Name From Variable
    IF    ${condition}
        Run Keyword    ${keyword}    ${arg}
        Second
    END
    IF    ${condition}
        First
        Run Keyword    ${keyword}
    END
    IF    ${condition}
        Run Keyword    @{keyword_with_args}
    END

List Variable
    IF    ${condition}
        Run Keywords    @{keywords}
    END
    IF    ${condition}
        Run Keywords    First    @{keywords}
    END
    IF    ${condition}
        First    @{args}
        Second
    END

Returned Value
    IF    ${condition}
        ${result}    Run Keywords    First    AND    Second
    ELSE
        ${result}    Set Variable    ${None}
    END

Invalid
    IF    ${condition}
        Run Keywords
    END
    IF    ${condition}
        Run Keywords    First    AND
    END
