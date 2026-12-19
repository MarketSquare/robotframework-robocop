*** Test Cases ***
Indexed Iterators And Item Assignments
    FOR    ${item}    IN    @{list}
        ${list}[0] =    Set Variable    ${item}
    END
    FOR    ${item}    IN    @{dict}[items]
        ${dict} =    Create Dictionary
        ${dict}[items] =    Create List
        ${dict}[other] =    Set Variable    ${item}
        ${dict}[items][0] =    Set Variable    ${item}
    END

Distinct Case Sensitive Literal Keys
    FOR    ${item}    IN    @{dict}[Key]
        ${dict}[key] =    Create List
        ${dict}[KEY] =    Create List
        ${dict}[Key] =    Create List
    END
    FOR    ${item}    IN    @{dict}[my_key]
        ${dict}[my key] =    Create List
        ${dict}[my_key] =    Create List
    END

Equivalent Variable Indexes
    FOR    ${item}    IN    @{dict}[${key}]
        ${dict}[${KEY}] =    Create List
        ${dict}[${k_e_y}] =    Create List
        ${dict}[${other}] =    Create List
        ${dict}[${KEY}][0] =    Set Variable    ${item}
    END
    FOR    ${item}    IN    @{dict}[${my_var}]
        ${dict}[${MY VAR}] =    Create List
        ${dict}[${myvar}] =    Create List
    END
    FOR    ${item}    IN    @{dict}[prefix_${my_var}_Suffix]
        ${dict}[prefix_${MY VAR}_Suffix] =    Create List
        ${dict}[Prefix_${my_var}_Suffix] =    Create List
        ${dict}[prefix_${my_var}_suffix] =    Create List
    END
    FOR    ${item}    IN    @{dict}[${key}][items]
        ${dict}[${KEY}] =    Create Dictionary
        ${dict}[${KEY}][items] =    Create List
        ${dict}[${KEY}][Items] =    Create List
        ${dict}[${KEY}][items][0] =    Set Variable    ${item}
    END
    FOR    ${item}    IN    @{dict}[${keys}[${idx}]]
        ${dict}[${KEYS}[${I D X}]] =    Create List
    END
    FOR    ${item}    IN    @{dict}[${keys}[Key]]
        ${dict}[${KEYS}[Key]] =    Create List
        ${dict}[${KEYS}[key]] =    Create List
    END
