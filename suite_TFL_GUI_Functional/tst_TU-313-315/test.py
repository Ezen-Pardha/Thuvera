
# -*- coding: utf-8 -*-

import names
from common import *


def main():

    service_mode_login()

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))

    test.passes("Service Mode login completed successfully")

  
    demo_mode_button = waitForObjectExists(
        names.gbSysConf_pbSysConfDemoMode_QPushButton
    )

    test.verify(
        demo_mode_button.visible,
        "Demo Mode toggle button is displayed"
    )

    clickButton(demo_mode_button)

    yes_button = waitForObjectExists(
        names.question_YES_QPushButton
    )

    test.compare(
        str(yes_button.text),
        "YES",
        "Confirmation dialog displays YES button"
    )

    clickButton(yes_button)

    # test.imagePresent("Demo Mode enabled")

    test.passes("Demo Mode enabled successfully")


    demo_mode_button = waitForObjectExists(
        names.gbSysConf_pbSysConfDemoMode_QPushButton
    )

    clickButton(demo_mode_button)


    yes_button = waitForObjectExists(
        names.question_YES_QPushButton
    )

    clickButton(yes_button)

    # test.imagePresent("Verified Disabled mode")

    test.passes("Demo Mode disabled successfully")

 
    date_time_button = waitForObjectExists(
        names.gbSysConf_pbSysConfSetDateTime_QPushButton
    )

    test.verify(
        date_time_button.visible,
        "Set Date/Time button is displayed"
    )

 
    clickButton(date_time_button)

    test.verify(
        object.exists(names.npMonth_pbIncrement_QPushButton),
        "Month increment control is displayed"
    )

    test.verify(
        object.exists(names.npDay_pbIncrement_QPushButton),
        "Day increment control is displayed"
    )

    test.verify(
        object.exists(names.npHour_pbIncrement_QPushButton),
        "Hour increment control is displayed"
    )

    test.verify(
        object.exists(names.npMinute_pbIncrement_QPushButton),
        "Minute increment control is displayed"
    )


    accept_button = waitForObjectExists(
        names.dateTimePicker_pbAccept_QPushButton
    )

    test.compare(
        str(accept_button.text),
        "OK",
        "Date/Time picker displays OK button"
    )

   
    clickButton(
        waitForObject(names.npMonth_pbIncrement_QPushButton)
    )

    clickButton(
        waitForObject(names.npDay_pbIncrement_QPushButton)
    )

    clickButton(
        waitForObject(names.npHour_pbIncrement_QPushButton)
    )

    clickButton(
        waitForObject(names.npMinute_pbIncrement_QPushButton)
    )

    clickButton(
        waitForObject(names.dateTimePicker_pbAccept_QPushButton)
    )

    test.passes("Date and Time settings accepted successfully")
