*** Test Cases ***
Values Would Change
    Log in as admin
    Select cat from the list


*** Keywords ***
Log In As ${user}
    Should Be Equal    ${user}    admin

Select ${animal} From The List
    Should Be Equal    ${animal}    cat
