*** Test Cases ***
Override Iterator With Assignment
    FOR    ${item}    IN    @{list}
        @{list}    Set Variable    stuff
        ${list} =    Set Variable    stuff
        ${LIST}=    Set Variable    stuff
    END

Override Normalized Name And Sigils
    FOR    ${item}    IN    @{my_list}
        ${My List} =    Create List    a    b
    END
    FOR    ${key}    ${value}    IN    &{my_dict}
        ${MYDICT} =    Create Dictionary    k=v
    END

Override Multiple Iterators And Multiple Assignments
    FOR    ${item}    IN    @{list1}    @{list2}
        ${list1}    ${other}    ${list2} =    Get Three Values
    END

Override Multiline For Header
    FOR    ${item}    IN
    ...    @{first_list}
    ...    @{second_list}
        @{second_list}    Set Variable    stuff
    END

Override Other For Flavors
    FOR    ${index}    ${item}    IN ENUMERATE    @{items}    start=1
        @{items} =    Create List
    END
    FOR    ${a}    ${b}    IN ZIP    ${first}    ${second}
        ${first} =    Create List    1
        ${second} =    Create List    2
    END
    FOR    ${i}    IN RANGE    ${start}    ${limit}
        ${limit} =    Evaluate    ${limit} - 1
    END

Override With Set Variable Keywords
    FOR    ${item}    IN    @{list}
        Set Local Variable    ${list}    stuff
        Set Test Variable    @{list}    a    b
        Set Task Variable    \${list}    stuff
        Set Suite Variable    $list    stuff
        Set Global Variable    @list    a    b
        BuiltIn.Set Suite Variable    &list    k=v
        Set Suite Variable    ${list}    stuff    children=True
    END

Promote Scope Without Overriding Value
    FOR    ${item}    IN    @{list}
        Set Local Variable    ${list}
        Set Test Variable    ${list}
        Set Task Variable    ${list}
        Set Suite Variable    ${list}
        Set Suite Variable    ${list}    children=True
        Set Global Variable    ${list}
    END

Override Inside Control Flow Blocks
    FOR    ${item}    IN    @{list}
        ${list} =    IF    ${cond}    Set Variable    a    ELSE    Set Variable    b
        IF    ${cond}
            @{list} =    Set Variable    c
        ELSE IF    ${other}
            Set Test Variable    ${list}    d
        ELSE
            ${list} =    Set Variable    e
        END
        TRY
            No Operation
        EXCEPT    AS    ${list}
            Log    ${list}
        EXCEPT    Error    AS    ${err}
            @{list} =    Set Variable    f
        ELSE
            @{list} =    Set Variable    g
        FINALLY
            @{list} =    Set Variable    h
        END
        WHILE    ${running}
            @{list} =    Set Variable    i
        END
    END

Nested Loops And Loop Variables
    FOR    ${item}    IN    @{outer}
        FOR    ${sub}    IN    @{inner}
            @{outer} =    Set Variable    bad1
            @{inner} =    Set Variable    bad2
            @{unrelated} =    Set Variable    ok
        END
        @{inner} =    Set Variable    ok_after_inner
        @{outer} =    Set Variable    bad3
    END
    FOR    ${item}    IN    @{outer}
        FOR    ${outer}    IN    a    b
            Log    ${outer}
        END
    END
    FOR    ${list}    IN    @{list}
        Log    ${list}
    END
    FOR    ${a}    IN    @{shared}
        FOR    ${b}    IN    @{shared}
            @{shared} =    Set Variable    once
        END
    END

Indexed Iterator With Ordinary Assignment
    FOR    ${item}    IN    @{dict}[items]
        ${dict} =    Create Dictionary
    END
    FOR    ${item}    IN    @{dict}[${key}]
        ${dict} =    Create Dictionary
    END

Literal Type Suffix In Non Typed Contexts
    FOR    ${x}    IN    @{items}
        Set Local Variable    \${items: list}    other
        Set Test Variable    ${items: list}    other
        Set Suite Variable    $items: list    other
    END
    FOR    ${x}    IN    @{items: list}
        ${items} =    Create List
        Set Local Variable    \${items: list}    other
    END

Valid Non Overriding Cases
    FOR    ${item}    IN    @{list}
        ${item} =    Strip String    ${item}
        ${copy} =    Set Variable    @{list}
        Log Many    @{list}
    END
    @{list} =    Set Variable    after_loop
    FOR    ${url}    IN    ${base}/a    ${base}/b
        ${base} =    Set Variable    other
    END
    FOR    ${literal}    IN    \@{escaped}
        @{escaped} =    Create List
    END
    FOR    ${env}    IN    %{ENV_VAR}
        ${ENV_VAR} =    Set Variable    local
    END
    FOR    IN RANGE    3
        Log    invalid header ignored
    END


*** Keywords ***
Keyword With Overridden Iterator
    [Arguments]    @{items}
    FOR    ${item}    IN    @{items}
        @{items}    Set Variable    other
    END
