*** Settings ***
Library    OperatingSystem
Library    Collections
Library    SeleniumLibrary
Library    DateTime
Library    ../libraries/excellog.py


*** Variables ***
${logname}    Execution

*** Keywords ***
Initiate
    [Arguments]    ${testflow}
    ${logsheet}=    CreateLog    ${logname}_${testflow}
    Set Environment Variable    logsheet    ${logsheet}
    Set Environment Variable    rspointer    0

ReportEvent
    [Arguments]    ${tscena}    ${expected}    ${actual}    ${status}    ${start}    ${end}    ${addcmt}
    ${logs}=    Get Environment Variable    logsheet
    ${ival}=    Get Environment Variable    rspointer
    ${rp}=    Run Report    ${logs}    ${tscena}    ${expected}    ${actual}    ${status}    ${start}    ${end}    ${addcmt}
    Set Environment Variable    rspointer    ${rp}







