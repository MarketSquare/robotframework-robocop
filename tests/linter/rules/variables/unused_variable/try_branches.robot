*** Test Cases ***
Used in except
    TRY
        ${used}    Set Variable    value
        Fail    error
    EXCEPT    AS    ${err}
        Log    ${used} ${err}
    END

Used in finally
    TRY
        ${used}    Set Variable    value
        Fail    error
    FINALLY
        Log    ${used}
    END

Used in else
    TRY
        ${used}    Set Variable    value
    EXCEPT
        No Operation
    ELSE
        Log    ${used}
    END

Used in except pattern
    TRY
        ${pattern}    Set Variable    error
        Fail    error
    EXCEPT    ${pattern}
        No Operation
    END

Used in nested branch
    TRY
        ${used}    Set Variable    value
        Fail    error
    EXCEPT
        IF    True
            Log    ${used}
        END
    END

Unused in try
    TRY
        ${unused}    Set Variable    value
    EXCEPT
        No Operation
    FINALLY
        No Operation
    END

Only branch assignment used
    TRY
        ${value}    Set Variable    original
    EXCEPT
        ${value}    Set Variable    replacement
        Log    ${value}
    END

Used before branch assignment
    TRY
        ${value}    Set Variable    original
    EXCEPT
        Log    ${value}
        ${value}    Set Variable    replacement
        Log    ${value}
    END

Used after loop in branch
    TRY
        ${value}    Set Variable    original
    EXCEPT
        FOR    ${item}    IN    one
            Log    ${item}
        END
        Log    ${value}
    END

Used in nested try branch
    TRY
        ${outer}    Set Variable    value
        Fail    error
    EXCEPT
        TRY
            ${inner}    Set Variable    value
            Fail    error
        FINALLY
            Log    ${outer} ${inner}
        END
    END

Used as expression in finally
    TRY
        ${value}    Set Variable    1
    FINALLY
        IF    $value == 1
            No Operation
        END
    END
