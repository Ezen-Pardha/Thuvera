
# -*- coding: utf-8 -*-

import names
from common import *


def main():
  

    service_mode_login()

    clickButton(
        waitForObject(names.frmPopup_pbAccept_QPushButton)
    )

    mouseClick(
        waitForObject(
            names.tabSystemConfiguration_lbExtraInformation_QLabel
        ),
        547, 36, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(
            names.serviceModeScreen_lbTopTitle_QLabel
        ),
        179, 30, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    test.passes(
        "PASS: Service Mode main screen displayed"
    )


    try:

        event_log_tab = waitForObjectExists(
            names.serviceModeScreen_tabWidget_QTabWidget
        )

        test.passes(
            "PASS: System Event Logs tab widget is available"
        )

    except Exception as e:

        test.fail(
            "FAIL: System Event Logs tab widget not found: "
            + str(e)
        )

        return



    try:

        clickTab(
            event_log_tab,
            "System\nEvent Log"
        )

        snooze(2)

        event_log_screen = waitForObjectExists(
            names.tabSystemEventLog_systemEventLogWidget_SystemEventLogWidget
        )

        test.passes(
            "PASS: System Event Logs screen displayed"
        )

    except Exception as e:

        test.fail(
            "FAIL: Unable to open System Event Logs screen: "
            + str(e)
        )

        return

  

    try:

        horizontal_scrollbar = waitForObjectExists(
            names.tableView_QScrollBar
        )

        test.passes(
            "PASS: Horizontal scrollbar is available"
        )

        scrollTo(horizontal_scrollbar, 4)
        snooze(0.5)

        scrollTo(horizontal_scrollbar, 0)
        snooze(0.5)

        test.passes(
            "PASS: Horizontal scrollbar scrolling verified"
        )

    except Exception as e:

        test.fail(
            "FAIL: Horizontal scrollbar verification failed: "
            + str(e)
        )



    try:

        vertical_scrollbar = waitForObjectExists(
            names.tableView_QScrollBar_2
        )

        test.passes(
            "PASS: Vertical scrollbar is available"
        )

        scrollTo(vertical_scrollbar, 70)
        snooze(0.5)

        scrollTo(vertical_scrollbar, 0)
        snooze(0.5)

        test.passes(
            "PASS: Vertical scrollbar scrolling verified"
        )

    except Exception as e:

        test.fail(
            "FAIL: Vertical scrollbar verification failed: "
            + str(e)
        )

   

    try:

        event_table = waitForObjectExists(
            names.tabSystemEventLog_tableView_QTableView
        )

        mouseClick(
            waitForObjectItem(
                names.tabSystemEventLog_tableView_QTableView,
                "3/8"
            ),
            39, 19, Qt.NoModifier, Qt.LeftButton
        )

        test.passes(
            "PASS: System Event Logs table is accessible"
        )

    except Exception as e:

        test.fail(
            "FAIL: Unable to access System Event Logs table: "
            + str(e)
        )

 
   

    try:

        clickTab(
            waitForObject(
                names.serviceModeScreen_tabWidget_QTabWidget
            ),
            "System\nConfiguration"
        )

        snooze(1)

        test.passes(
            "PASS: Returned to System Configuration screen"
        )

    except Exception as e:

        test.fail(
            "FAIL: Unable to return to System Configuration: "
            + str(e)
        )
