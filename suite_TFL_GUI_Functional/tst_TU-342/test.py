
# -*- coding: utf-8 -*-

import names
from common import *



def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    snooze(2)
    service_mode_login()
    clickButton(waitForObject(names.gbSysConf_pbSysConfDemoMode_QPushButton))
    test.compare(str(waitForObjectExists(names.question_TextLabel_QLabel).text), "System configuration will be saved\npermanently. Are you sure you want to\nchange system configuration?")
    test.compare(str(waitForObjectExists(names.apollo_YES_QPushButton).text), "YES")
    test.compare(str(waitForObjectExists(names.apollo_NO_QPushButton).text), "NO")
    clickButton(waitForObject(names.apollo_YES_QPushButton))
    test.compare(str(waitForObjectExists(names.gbSysConf_pbSysConfDemoMode_QPushButton).text), "DEMO MODE ENABLED")
    clickButton(waitForObject(names.serviceModeScreen_pbExit_QPushButton))
    enterpin()

    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))

    test.verify(
    test.ocrTextPresent("Thuvera™") and test.ocrTextPresent("DEMO"),
    "Verify that both Thuvera™ and DEMO are present on the screen."
)
    try:
        context = currentApplicationContext()
        context.detach()
        snooze(3)
        test.log("AUT context detached")
    except Exception as error:
        test.log("Error while closing AUT: " + str(error))
    startApplication("apollo")
    
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    snooze(2)
    service_mode_login()
    clickButton(waitForObject(names.gbSysConf_pbSysConfDemoMode_QPushButton))

    clickButton(waitForObject(names.apollo_YES_QPushButton))
    clickButton(waitForObject(names.serviceModeScreen_pbExit_QPushButton))
    enterpin()

    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    test.ocrTextPresent("Thuvera™")
    try:
        context = currentApplicationContext()
        context.detach()
        snooze(3)
        test.log("AUT context detached")
    except Exception as error:
        test.log("Error while closing AUT: " + str(error))
    startApplication("apollo")
    
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    snooze(2)
    service_mode_login()
    
    clickTab(waitForObject(names.serviceModeScreen_tabWidget_QTabWidget), "System\nEvent Log")
    test.compare(str(waitForObjectExists(names.apollo_pbDownload_QPushButton).text), "DOWNLOAD")
    test.compare(waitForObjectExists(names.apollo_pbDownload_QPushButton).checked, False)
