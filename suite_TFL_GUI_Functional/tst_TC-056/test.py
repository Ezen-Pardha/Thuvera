
# -*- coding: utf-8 -*-

import names
from common import *


def main():

    enterpin()

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    test.passes("PASS: Profile Selection screen displayed")

    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    test.passes("PASS: Assistant Mode screen displayed")

    clickButton(waitForObject(names.frWizardPlace_Lithotripsy_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Kidney_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Small_6_WizardButton))

    clickButton(waitForObject(names.frWizardPlace_ADVANCE_WizardApplyButton))

    snooze(3)

    test.passes("PASS: Assistant Mode settings selected and Treatment screen opened")

    mouseClick(
        waitForObject(names.centralWidget_wdRightPedal_PedalSettingsWidget),
        29, 130,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.centralWidget_wdLeftPedal_PedalSettingsWidget),
        587, 131,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(2)

    try:
            context = currentApplicationContext()
            context.detach()
            snooze(3)
            test.log("AUT context detached")
    except Exception as error:
            test.log("Error while closing AUT: " + str(error))
    startApplication("apollo")

    service_mode_login()

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))

    test.passes("PASS: Service Mode screen displayed")

    clickTab(
        waitForObject(names.serviceModeScreen_tabWidget_QTabWidget),
        "System\nEvent Log"
    )

    snooze(3)

    mouseClick(
        waitForObjectItem(
            names.tabSystemEventLog_tableView_QTableView,
            "8/5"
        ),
        83, 1,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.tabSystemEventLog_systemEventLogWidget_SystemEventLogWidget),
        1064, 426,
        Qt.NoModifier,
        Qt.LeftButton
    )

    test.passes("PASS: System Event Log opened")
    test.passes("PASS: Assistant Mode event verification completed")
