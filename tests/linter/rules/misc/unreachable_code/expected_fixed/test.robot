*** Settings ***
Documentation  doc


*** Test Cases ***
Test
    [Documentation]  doc
    [Tags]  sometag
    Pass
    Keyword
    One More
    IF    $condition
        RETURN
    END


*** Keywords ***
Keyword
    [Documentation]  this is doc
    No Operation
    Pass
    No Operation
    [Return]    ${var}
    Fail

RETURN valid
    [Documentation]  this is doc
    No Operation
    IF    $condition
        RETURN
    END
    WHILE    $condition
        Keyword
        RETURN
    END
    FOR    ${var}    IN RANGE  10
        Keyword
        RETURN
    END
    TRY
        Keyword
        RETURN
    EXCEPT
        Keyword
        RETURN
    FINALLY
        Keyword
        RETURN
    END
    FOR    ${var}    IN    @{LIST}
        RETURN
        RETURN
    END
    RETURN

RETURN invalid
    [Documentation]  this is doc
    No Operation
    IF    $condition
        RETURN
    END
    WHILE    $condition
        RETURN
    END
    FOR    ${var}    IN RANGE  10
        RETURN
    END
    TRY
        RETURN
    EXCEPT
        RETURN
    FINALLY
        RETURN
    END
    RETURN

Last teardown - [Return]
    [Setup]   Setup
    ${arg}    Step
    [Return]  ${arg}
    [Teardown]    Teardown

Last teardown - RETURN
    [Setup]   Setup
    ${arg}    Step
    RETURN  ${arg}
    [Teardown]    Teardown

Example
    FOR    ${animal}    IN    cat    dog
        IF    '${animal}' == 'cat'
            CONTINUE
        END
        BREAK
    END
    RETURN

Break Example
    FOR    ${animal}    IN    cat    dog
        IF    '${animal}' == 'cat'
            BREAK
        END
    END
    RETURN

Settings after RETURN
    RETURN    ${value}
    [Arguments]    ${value}

Setup after RETURN
    RETURN
    [Setup]    Log    setup still runs
