*** Settings ***
Library    OperatingSystem
Library    SeleniumLibrary
Library    DateTime
Library    Collections
Library    String

###### Custom Library #####
Library    ../libraries/ExcelLibrary.py
Library    ../libraries/exceloperation.py
Library    ../libraries/ExcelReport.py
Library    ../libraries/excellog.py

##### Locators ######
Resource   ../locators/loginLocators.robot
Resource   ../locators/leaftapsLocators.robot

####### Keywords ###########
*** Settings ***

Resource   ../pages/Initiate.robot
Resource   ../pages/CustKeywords.robot
Resource   ../pages/loginKeywords.robot
Resource   ../pages/leaftapsKeywords.robot
