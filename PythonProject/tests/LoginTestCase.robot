*** Settings ***
Library    OperatingSystem
Library    SeleniumLibrary
Library    String
Library    Collections
#Resource    ../commonresource/common.robot
Suite Setup    Open Browser And Launch App    ${APP_URL}    ${BROWSER}
Suite Teardown    Close Browser
Resource   ../resources/pages/loginKeywords.robot
Resource   ../resources/pages/leaftapsKeywords.robot

*** Variables ***
${BROWSER}    Chrome
${APP_URL}    http://leaftaps.com/opentaps/control/logout
${datasheet}    ./testdata/input.xlsx


*** Test Cases ***

LoginTest
    Initiate    LoginTest
    Login with UserId and Password    ${datasheet}
    Enter into Demo Sales Manager
    Close Browser
