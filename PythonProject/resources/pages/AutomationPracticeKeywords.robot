# resources/pages/AutomationPracticeKeywords.robot
*** Settings ***
Library    SeleniumLibrary
Resource    ../locators/AutomationPracticeLocators.robot


*** Keywords ***


Play with radio button
    [Arguments]  ${radiobuttonValue}
    ${radios}=    Get WebElements    ${radio_click}
    ${count}=     Get Length    ${radios}
    Log    Found ${count} radio buttons

    FOR    ${radio}    IN    @{radios}
        ${value}=    Get Element Attribute    ${radio}    value
        IF    '${value}' == '${radiobuttonValue}'
            Wait Until Element Is Visible    ${radio_click}
            Click Element    ${radio}
            Exit For Loop
        END
    END


Play with suggestions
    [Arguments]  ${country}
    Input Text    ${txt_country}  ${country}



Play with list
    [Arguments]    ${index}  ${value}  ${label}
    Select From List By Index    ${select_dropdown}  ${index}
    Sleep    2s
    Capture Page Screenshot
    Select From List By Value    ${select_dropdown}  ${value}
    Sleep    2s
    Capture Page Screenshot
    Select From List By Label    ${select_dropdown}  ${label}
    Sleep    2s
    Capture Page Screenshot

Play with Checkbox
   [Arguments]  ${checkboxValue}
    ${checks}=    Get WebElements    ${checkbox_click}
    ${count}=     Get Length    ${checks}
    Log    Found ${count} radio buttons

    FOR    ${check}    IN    @{checks}
        ${value}=    Get Element Attribute    ${check}    value
        IF    '${value}' == '${checkboxValue}'
            Click Element    ${check}
            Exit For Loop
        END
    END

Capture Screenshot
    Capture Page Screenshot

