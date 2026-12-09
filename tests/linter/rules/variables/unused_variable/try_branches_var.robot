*** Test Cases ***
Used in except and finally
    TRY
        VAR    ${hello}    Hello
        Fail    I am failing
    EXCEPT    AS    ${err}
        Log    Err: ${hello} ${err}
    FINALLY
        Log    ${hello}
    END
