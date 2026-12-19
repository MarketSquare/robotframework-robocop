*** Test Cases ***
Disablers Check
    FOR    ${item}    IN    @{list}
        @{list}    Set Variable    disabled_by_name    # robocop: off=overridden-iterator
        ${list} =    Set Variable    disabled_by_id    # robocop: off=VAR14
        @{list}    Set Variable    reported
    END
    FOR    ${item}    IN    @{other}    # robocop: off=overridden-iterator
        @{other}    Set Variable    disabled_by_block
    END
