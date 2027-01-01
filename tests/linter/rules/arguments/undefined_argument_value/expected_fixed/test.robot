*** Test Cases ***
With undefined value
    Log    message=${EMPTY}
    Log    message=${EMPTY}    level=${EMPTY}
    Log    Hello world    level=${EMPTY}    html=${True}
    Log    A great log message=${EMPTY}
    Log    A great log message =${EMPTY}

With escaped equals sign
    Log    A great log message \=
    Log    A great log message\=
    Log    Hello\=world
    Log    mess\=age=foo

With defined values
    Log    Hello = world
    Log    message=Hello world
    Log    message==
    Log    =
    Log    = amazing!

Assertion engine keywords
    TRY
        Get Url   *=   ${url}
    EXCEPT
        ${current}=   Get Url
    END
    Get Text   ${selector}   *=   ${alv_check}
