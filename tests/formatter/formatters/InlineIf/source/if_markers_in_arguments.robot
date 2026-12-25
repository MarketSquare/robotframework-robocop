*** Test Cases ***
Run Keyword If With ELSE
    IF    $condition
        Run Keyword If    $other    Log    1    ELSE    Log    2
    END
    IF    $condition
        ${var}    Run Keyword If    $other    Keyword    ELSE    Keyword 2
    ELSE
        ${var}    Keyword 3
    END

Run Keyword If With ELSE IF
    IF    $condition
        Run Keyword If    $a    Log    1    ELSE IF    $b    Log    2
    END

Marker In ELSE Branch
    IF    $condition
        Keyword
    ELSE
        Run Keyword If    $other    Log    1    ELSE    Log    2
    END

Marker As Argument
    IF    $condition
        Log Many    IF    THEN    ELSE
    END
    IF    $condition
        RETURN    ELSE
    END

Not Markers
    IF    $condition
        Run Keyword If    $other    Log    1
    END
    IF    $condition
        Log Many    if    else if    else    IF ELSE    \ELSE
    END
