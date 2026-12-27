*** Settings ***
Test Template    Should Be Equal


*** Test Cases ***
Inline IF
    longer value    longer value
    IF    '${ENV}' == 'ci'    b    c
    IF    $first    a    a    ELSE IF    $second    b    b    ELSE    c    c
    short           short

Inline IF in FOR
    FOR    ${item}    IN    a    b
        IF    '${item}' == 'some long condition'    ${item}    a
        ${item}         ${item}
    END

Block IF
    IF    '${ENV}' == 'ci'
        b               c
    END

Name line
    IF    $first    a    a
    a               a
