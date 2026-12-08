
# -*- coding: utf-8 -*-

import names
from common import *




def verify_preset(label_object, expected_preset, step_name):

    snooze(0.5)

    obj = waitForObject(label_object)

    actual_preset = str(obj.text).strip()

    test.log(
        step_name +
        " - Expected: " + expected_preset +
        ", Actual: " + actual_preset
    )

    test.verify(
        actual_preset == expected_preset,
        step_name +
        " - Expected: " + expected_preset +
        ", Actual: " + actual_preset
    )

    if actual_preset == expected_preset:

        test.passes(
            step_name + " - PASS: " +
            expected_preset + " selected"
        )

    else:

        test.fail(
            step_name + " - FAIL: Expected " +
            expected_preset + ", but found " +
            actual_preset
        )



def select_preset(label_object, expected_preset,
                  step_name, x, y):


    mouseClick(
        waitForObject(label_object),
        x, y,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(0.5)

 
    mouseClick(
        waitForObjectItem(
            names.apollo_aivComboBoxPopup_QTreeView,
            expected_preset
        )
    )

    snooze(0.5)

    verify_preset(
        label_object,
        expected_preset,
        step_name
    )


def main():


    enterpin()

    clickButton(
        waitForObject(names.frmPopup_pbAccept_QPushButton)
    )

    clickButton(
        waitForObject(names.sclProfiles_Default_ProfileButton)
    )

    snooze(2)

    test.passes(
        "Step 1 - Treatment screen opened"
    )


    left_pedal = (
        names.comboBox_lbValue_AutoReducibleFontSizeLabel
    )

   
    select_preset(
        left_pedal,
        "Kidney Dust (High)",
        "Left Pedal - Preset 1",
        208, 34
    )

    select_preset(
        left_pedal,
        "Kidney Dust (Low)",
        "Left Pedal - Preset 2",
        194, 31
    )

    select_preset(
        left_pedal,
        "Kidney Popcorn",
        "Left Pedal - Preset 3",
        166, 31
    )

    select_preset(
        left_pedal,
        "Kidney Fragment (High)",
        "Left Pedal - Preset 4",
        152, 31
    )

    test.passes(
        "Left pedal preset verification completed"
    )


    right_pedal = (
        names.comboBox_lbValue_AutoReducibleFontSizeLabel_2
    )

    
    select_preset(
        right_pedal,
        "Kidney Dust (High)",
        "Right Pedal - Preset 1",
        312, 22
    )

    
    select_preset(
        right_pedal,
        "Kidney Dust (Low)",
        "Right Pedal - Preset 2",
        194, 13
    )

    select_preset(
        right_pedal,
        "Kidney Popcorn",
        "Right Pedal - Preset 3",
        151, 23
    )

   
    select_preset(
        right_pedal,
        "Kidney Fragment (High)",
        "Right Pedal - Preset 4",
        177, 21
    )


   
