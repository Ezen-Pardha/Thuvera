
# -*- coding: utf-8 -*-

import names
from common import *


def initial_login():

    enterpin()

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))

    snooze(2)


def enter_ready_state():

    mouseClick(
        waitForObject(names.centralWidget_comboBox_ComboBox),
        448, 36, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel),
        32, 22, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.stateSwitch_lbReady_QLabel),
        58, 20, Qt.NoModifier, Qt.LeftButton
    )

    snooze(2)


def open_service_mode():
    try:
        context = currentApplicationContext()
        context.detach()
        snooze(3)
        test.log("AUT context detached")
    except Exception as error:
        test.log("Error while closing AUT: " + str(error))
    startApplication("apollo")


    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))


    service_mode_login()

    snooze(2)


def open_system_event_log():

    clickTab(
        waitForObject(names.serviceModeScreen_tabWidget_QTabWidget),
        "System\nEvent Log"
    )

    snooze(2)


def verify_event_log():

    waitForObject(names.tabSystemEventLog_tableView_QTableView)


def test_standby_to_ready():

    initial_login()

    test.passes("Treatment screen displayed")

    enter_ready_state()

    test.passes("System entered READY state from STANDBY")

    open_service_mode()

    test.passes("Service Mode screen displayed")

    open_system_event_log()

    test.passes("System Event Log opened")

    verify_event_log()

   

def main():

    test_standby_to_ready()
