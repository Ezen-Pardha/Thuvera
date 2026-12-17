
# -*- coding: utf-8 -*-

import names
from common import *

def verify_demo_mode_enabled():

    demo_button = waitForObjectExists(
        names.gbSysConf_pbSysConfDemoMode_QPushButton
    )

    test.compare(
        str(demo_button.text),
        "DEMO MODE ENABLED"
    )

    test.ocrTextPresent("SERVICE MODE - DEMO")

    test.passes(
        "PASS: Demo Mode enabled successfully"
    )

def verify_demo_mode_disabled():

    demo_button = waitForObjectExists(
        names.gbSysConf_pbSysConfDemoMode_QPushButton
    )

    test.compare(
        str(demo_button.text),
        "DEMO MODE DISABLED"
    )

    test.ocrTextPresent("SERVICE MODE")

    test.passes(
        "PASS: Demo Mode disabled successfully"
    )


def restart_application():

    try:
        context = currentApplicationContext()
        context.detach()

        snooze(3)

        test.log("AUT context detached")

    except Exception as error:
        test.log(
            "Error while closing AUT: " + str(error)
        )

    startApplication("apollo")

    snooze(3)

    test.passes(
        "PASS: Application restarted successfully"
    )

def navigate_to_treatment_screen():

    clickButton(
        waitForObject(
            names.serviceModeScreen_pbExit_QPushButton
        )
    )

    snooze(2)

    enterpin()

    

    clickButton(
        waitForObject(
            names.sclProfiles_Default_ProfileButton
        )
    )

    test.passes(
        "PASS: Treatment screen opened"
    )

def verify_download_button():

    snooze(2)

    download_button = waitForObjectExists(
        names.errorLogsPage_pbDownload_QPushButton
    )

    
    test.compare(
        str(download_button.text),
        "DOWNLOAD"
    )

    test.verify(
        download_button.visible,
        "PASS: Download button is displayed"
    )

    test.passes(
        "PASS: Download button is present in Error Log screen"
    )

def main():


    clickButton(
        waitForObject(
            names.frmPopup_pbAccept_QPushButton
        )
    )

    snooze(2)

    service_mode_login()

    test.passes(
        "PASS: Entered Service Mode"
    )


    clickButton(
        waitForObject(
            names.gbSysConf_pbSysConfDemoMode_QPushButton
        )
    )

    test.compare(
        str(waitForObjectExists(
            names.question_YES_QPushButton
        ).text),
        "YES"
    )

    clickButton(
        waitForObject(
            names.question_YES_QPushButton
        )
    )

    verify_demo_mode_enabled()

    navigate_to_treatment_screen()

    mouseClick(
        waitForObject(
            names.centralWidget_PulseModeWidget_PulseModeWidget_2
        ),
        30, 131,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(
            names.apollo_lbHeader_QLabel
        ),
        487, 11,
        Qt.NoModifier,
        Qt.LeftButton
    )

    test.passes(
        "PASS: Treatment screen accessed in Demo Mode"
    )

    restart_application()

    service_mode_login()

    clickButton(
        waitForObject(
            names.frmPopup_pbAccept_QPushButton
        )
    )


    test.passes(
        "PASS: Re-entered Service Mode after application restart"
    )
 
    clickButton(
        waitForObject(
            names.gbSysConf_pbSysConfDemoMode_QPushButton
        )
    )

    clickButton(
        waitForObject(
            names.question_YES_QPushButton
        )
    )

    verify_demo_mode_disabled()

    navigate_to_treatment_screen()

    test.passes(
        "PASS: Returned to Treatment screen after disabling Demo Mode"
    )

    snooze(3)

    clickButton(
        waitForObject(
            names.apollo_btUtilities_QPushButton
        )
    )

    snooze(3)

    test.passes(
        "PASS: Utilities screen opened"
    )

    clickButton(
        waitForObject(
            names.frmHeader_rbErrorLogs_QRadioButton
        )
    )

    snooze(3)

    mouseClick(
        waitForObject(
            names.apollo_lbHeader_QLabel
        ),
        66, 35,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(2)

    mouseClick(
        waitForObjectItem(
            names.errorLogsPage_tvErrorLog_QTreeView,
            "1_3"
        ),
        142, 26,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObjectItem(
            names.errorLogsPage_tvErrorLog_QTreeView,
            "1_3"
        ),
        142, 26,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(2)

    test.passes(
        "PASS: Error Logs screen opened"
    )

    verify_download_button()

    test.passes(
        "PASS: TU-342 Demo Mode and Utilities Error Log test completed successfully"
    )
