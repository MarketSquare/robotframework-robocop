*** Test Cases ***
Branches In Separate Lines
    IF  $condition  Keyword  argument
    ...  ELSE IF  $condition2  Keyword 2
    ...  ELSE  Keyword 3  argument
    Keyword

Branches And Keywords In Separate Lines
    IF  $condition
    ...  Keyword  argument
    ...  ELSE
    ...  Keyword 2  argument
    ...  argument2

Condition In Separate Line
    IF
    ...  $condition  Keyword

Assignment
    ${value}  IF  $condition  Keyword
    ...  ELSE  Keyword 2
    ${value}
    ...  IF  $condition  Keyword  ELSE  Keyword 2

Nested In Loop
    FOR  ${var}  IN RANGE  10
        IF  $condition  CONTINUE
        ...  ELSE  BREAK
    END

Comments
    IF  $condition  Keyword  # first
    ...  ELSE IF  $condition2  Keyword 2
    # second
    ...  ELSE  Keyword 3  # third
    IF  $condition  Keyword  # first
    ...  ELSE  Keyword 2
