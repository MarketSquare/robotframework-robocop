*** Settings ***
Resource    flow.resource

*** Test Cases ***
Shadowed By Suite Keyword
    Flow

*** Keywords ***
Step
    Log    from suite
