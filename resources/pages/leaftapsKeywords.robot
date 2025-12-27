# resources/pages/AutomationPracticeKeywords.robot
*** Settings ***
Resource    ../commonresource/common.robot

*** Keywords ***

Enter into Demo Sales Manager
    ${logs}=    Get Environment Variable    logsheet
    ${ival}=    Get Environment Variable    rspointer

    ${starttime}=    Get Current Date
    Click Link    ${lnk_crmsfa}
    Sleep    3s
    ${pagetitle}=    Get Title
    Log    ${pagetitle}
    ${endtime}=    Get Current Date


    Run Keyword If    '${pagetitle}'=='My Home | opentaps CRM'
    ...    ReportEvent    login page
    ...    Expected title: My Home | opentaps CRM
    ...    Actual title: ${pagetitle}
    ...    PASS    ${starttime}    ${endtime}    Title validation


    Run Keyword If    '${pagetitle}'!='My Home | opentaps CRM'
    ...    ReportEvent    login page
    ...    Expected title: My Home | opentaps CRM
    ...    Actual title: ${pagetitle}
    ...    FAIL    ${starttime}    ${endtime}    Title validation

    Log To Console    Logsheet path: ${logs}
