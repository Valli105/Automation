#Resource  ../Resources/pages/AutomationPracticeKeywords.robot
*** Settings ***
Library  SeleniumLibrary
Resource    ../resources/pages/CustKeywords.robot
Resource    ../resources/pages/AutomationPracticeKeywords.robot
Suite Setup    Open Browser And Launch App    ${APP_URL}    ${BROWSER}
Suite Teardown    Close Browser

*** Variables ***
${BROWSER}  Chrome
${APP_URL}  https://rahulshettyacademy.com/AutomationPractice/
${radiobuttonValue}  radio2
${index}  1
${value}  option3
${label}  Option1
${checkboxValue}  option2


*** Test Cases ***

LoginTest

    Play with radio button  ${radiobuttonValue}
    Capture Screenshot
    Play with list  ${index}  ${value}  ${label}
    Play with Checkbox  ${checkboxValue}
    Capture Screenshot


