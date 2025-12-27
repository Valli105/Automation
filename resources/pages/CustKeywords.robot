*** Settings ***
Library    OperatingSystem
Library    SeleniumLibrary
Library    Collections
Library    String

*** Keywords ***

Open Browser And Launch App
    [Arguments]    ${APP_URL}  ${BROWSER}
    Open Browser    ${APP_URL}  ${BROWSER}
    Maximize Browser Window

Close Browser
    Close All Browsers