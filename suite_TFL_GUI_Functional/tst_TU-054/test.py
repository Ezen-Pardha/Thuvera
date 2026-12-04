
# -*- coding: utf-8 -*-

import names
from common import *
import re


def get_power_value():

    power_obj = waitForObject(
        names.centralWidget_lbPowerValue_FlashableLabel
    )

    display_text = str(power_obj.text).strip()

    match = re.search(r"\d+(?:\.\d+)?", display_text)

    if not match:
        test.fail(
            "Unable to read Power value from display: " +
            display_text
        )
        raise Exception("Power value not found")

    return round(float(match.group()), 1)


def verify_power_range(step, value):

    valid = 2.0 <= value <= 60.0

    test.verify(
        valid,
        step + " - Power range verification: " +
        str(value) + " W (Expected: 2-60 W)"
    )

    return valid


def verify_power_adjustment(step, button):

    before = get_power_value()

    clickButton(waitForObject(button))
    snooze(0.5)

    after = get_power_value()

    verify_power_range(step, after)

    if after > before:

        test.passes(
            step + " - PASS: Power increased from " +
            str(before) + " W to " +
            str(after) + " W"
        )

        return after

    elif after == before:

        test.fail(
            step + " - FAIL: Power did not change. " +
            "Previous: " + str(before) +
            " W, Current: " + str(after) + " W"
        )

        return after

    else:

        test.fail(
            step + " - FAIL: Power decreased from " +
            str(before) + " W to " +
            str(after) + " W"
        )

        return after



def main():


    clickButton(
        waitForObject(names.frmPopup_pbAccept_QPushButton)
    )

    enterpin()

    test.passes("Login completed")


    clickButton(
        waitForObject(names.sclProfiles_Default_ProfileButton)
    )

    snooze(2)

    test.passes("Treatment screen opened")

   
    mouseClick(
        waitForObject(
            names.centralWidget_lbPowerValue_FlashableLabel
        ),
        60, 32,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    initial_power = get_power_value()

    verify_power_range("Initial Power", initial_power)

    test.passes(
        "Initial Power value: " +
        str(initial_power) + " W"
    )

 

    increase_buttons = [

        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton,
        names.centralWidget_pbEnlarge_QPushButton,
        names.centralWidget_pbEnlarge_QPushButton,
        names.centralWidget_pbEnlarge_QPushButton,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton_3
    ]

<<<<<<< HEAD
    for index, button in enumerate(increase_buttons, 1):

        current_power = get_power_value()

        if current_power >= 60.0:
            test.passes(
                "Recorded adjustment " + str(index) +
                " skipped because Power already reached 60 W"
            )
            break

        verify_power_adjustment(
            "Recorded adjustment " + str(index),
            button
        )

   
    mouseClick(
        waitForObject(
            names.centralWidget_lbPowerValue_FlashableLabel
        ),
        60, 32,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    current_power = get_power_value()

    test.passes(
        "Power before final adjustment: " +
        str(current_power) + " W"
    )

    final_step = 0
    max_attempts = 100

 

    final_power_button = (
        names.centralWidget_pbEnlarge_QPushButton
    )

    while current_power < 60.0 and final_step < max_attempts:

        previous_power = current_power

        final_step += 1

        current_power = verify_power_adjustment(
            "Final adjustment " + str(final_step),
            final_power_button
        )

     
        if current_power <= previous_power:
            test.fail(
                "Final adjustment stopped because the selected "
                "button did not increase Power."
            )
            break

  

    final_power = get_power_value()

    verify_power_range("Final Power", final_power)

    test.verify(
        abs(final_power - 60.0) < 0.05,
        "Final Power value: " + str(final_power) +
        " W (Expected: 60 W)"
    )

    if abs(final_power - 60.0) < 0.05:

        test.passes(
            "PASS: Power successfully reached 60 W"
        )

    else:

        test.fail(
            "FAIL: Power did not reach 60 W. " +
            "Actual value: " + str(final_power) + " W"
        )

    
=======
    for button, count in adjustment_sequence:
        for i in range(count):
            clickButton(waitForObject(button))
            snooze(1)
            verifyPower()

    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox), 275, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Kidney Dust (High)"), 250, 26, Qt.NoModifier, Qt.LeftButton)

>>>>>>> origin/main
