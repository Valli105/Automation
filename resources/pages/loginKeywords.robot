*** Settings ***
Resource    ../commonresource/common.robot

*** Variables ***
${logname}    Execution

*** Keywords ***
Login with UserId and Password
    ${logs}=    Get Environment Variable    logsheet
    ${ival}=    Get Environment Variable    rspointer
    Log To Console    Logsheet path: ${logs}
    
    [Arguments]    ${datasheet}
    ${starttime}=    Get Current Date
    Open Excel    ${datasheet}
    ${username}=    Read Cell    2    2    0
    ${pwd}=         Read Cell    2    3    0
    
    
    Input Text    ${txt_UserId}    ${username}
    Input Password    ${txt_Password}    ${pwd}
    Click Button    ${btn_login}
    Sleep    3s
    ${pagetile}=    Get Title
    Log    ${pagetile}
    ${endtime}=    Get Current Date

    Run Keyword If    '${pagetile}'=='Leaftaps - TestLeaf Automation Platform'
    ...    ReportEvent    login page
    ...    Web page title should be Leaftaps - TestLeaf Automation Platform
    ...    Web page title is ${pagetile}
    ...    PASS    ${starttime}    ${endtime}    Web page title is ${pagetile}

    Run Keyword If    '${pagetile}'!='Leaftaps - TestLeaf Automation Platform'
    ...    ReportEvent    login page
    ...    Web page title should be Leaftaps - TestLeaf Automation Platform
    ...    Web page title is ${pagetile}
    ...    FAIL    ${starttime}    ${endtime}    Web page title is ${pagetile}

    Log To Console    Logsheet path: ${logs}
