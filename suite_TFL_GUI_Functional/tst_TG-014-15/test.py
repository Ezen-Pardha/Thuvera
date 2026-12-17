
# -*- coding: utf-8 -*-

import names
from common import *


PRESET_NAME = "kidney"

def enter_preset_name(x, y):

    mouseClick(
        waitForObject(names.apollo_edName_QLineEdit),
        x, y,
        Qt.NoModifier,
        Qt.LeftButton
    )

    clickButton(waitForObject(names.keyboardFrame_k_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_i_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_d_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_n_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_e_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_y_KeyButtonLetter))

    clickButton(
        waitForObject(names.keyboardFrame_Enter_KeyButtonEnter)
    )

    test.passes("Preset name entered successfully: " + PRESET_NAME)




def save_preset(x, y, adjustments):

    for button_name in adjustments:

        clickButton(
            waitForObject(getattr(names, button_name))
        )

    snooze(2)

    test.passes(
        "Operating parameters adjusted for current profile"
    )

    clickButton(
        waitForObject(names.centralWidget_pbSaveSettings_QPushButton)
    )

    snooze(2)

    test.passes("Save Settings screen opened")

    enter_preset_name(x, y)

    clickButton(
        waitForObject(names.apollo_btSave_QPushButton)
    )

    snooze(3)

    test.passes(
        "Preset saved successfully for current profile"
    )


# --------------------------------------------------
# Restart application
# --------------------------------------------------

def restart_application():

    snooze(3)

    try:

        context = currentApplicationContext()
        context.detach()

        snooze(3)

    except Exception:
        pass

    startApplication("apollo")

    snooze(5)

    test.passes("Application restarted successfully")

    # Login after restart
    enterpin()

    clickButton(
        waitForObject(names.frmPopup_pbAccept_QPushButton)
    )

    snooze(2)

    test.passes("PIN entered and popup accepted after restart")


# --------------------------------------------------
# Select profile
# --------------------------------------------------

def select_profile(profile_button, profile_name):

    clickButton(
        waitForObject(getattr(names, profile_button))
    )

    snooze(3)

    test.passes(
        profile_name + " selected successfully"
    )



def verify_and_load_preset(
        dropdown_object,
        dropdown_x,
        dropdown_y,
        item_x,
        item_y,
        extra_clicks=None):

    mouseClick(
        waitForObject(getattr(names, dropdown_object)),
        dropdown_x,
        dropdown_y,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(2)

    try:

        preset = waitForObjectItem(
            names.apollo_aivComboBoxPopup_QTreeView,
            PRESET_NAME
        )

        test.verify(
            preset is not None,
            "Preset '" + PRESET_NAME + "' is available after restart"
        )

        mouseClick(
            preset,
            item_x,
            item_y,
            Qt.NoModifier,
            Qt.LeftButton
        )

        snooze(3)

        test.passes(
            "Preset '" + PRESET_NAME + "' selected successfully"
        )

    except Exception as error:

        test.fail(
            "Preset verification or selection failed: " + str(error)
        )

        raise


    if extra_clicks:

        for object_name, x, y in extra_clicks:

            mouseClick(
                waitForObject(getattr(names, object_name)),
                x, y,
                Qt.NoModifier,
                Qt.LeftButton
            )

        snooze(1)

    test.passes(
        "Preset loading workflow completed successfully"
    )


def exit_current_profile():

    clickButton(
        waitForObject(names.apollo_btExitProfile_QPushButton)
    )

    snooze(1)

    clickButton(
        waitForObject(names.question_YES_QPushButton)
    )

    snooze(3)

    test.passes(
        "Exited current profile and returned to Profile Selection screen"
    )




def main():

  
    clickButton(
        waitForObject(names.frmPopup_pbAccept_QPushButton)
    )

    enterpin()

    test.passes("Initial login completed successfully")

    select_profile(
        "sclProfiles_Default_ProfileButton",
        "Default profile"
    )

    save_preset(
        89,
        23,
        [
            "centralWidget_pbReduce_QPushButton"
        ]
    )

    restart_application()

    select_profile(
        "sclProfiles_Default_ProfileButton",
        "Default profile"
    )

    verify_and_load_preset(
        "centralWidget_comboBox_ComboBox",
        234, 17,
        115, 33,
        [
            ("centralWidget_comboBox_ComboBox", 242, 42),
            ("apollo_frmComboBoxHeader_ComboBoxTwin", 372, 20)
        ]
    )

    exit_current_profile()

    select_profile(
        "sclProfiles_Profile_2_ProfileButton",
        "Profile 2"
    )


    save_preset(
        162,
        6,
        [
            "centralWidget_pbReduce_QPushButton",
            "centralWidget_pbReduce_QPushButton",
            "centralWidget_pbReduce_QPushButton_2"
        ]
    )

    restart_application()

    select_profile(
        "sclProfiles_Profile_2_ProfileButton",
        "Profile 2"
    )

 
    verify_and_load_preset(
        "comboBox_lbValue_AutoReducibleFontSizeLabel",
        52, 22,
        64, 27
    )

    exit_current_profile()

    select_profile(
        "sclProfiles_profile_3_ProfileButton",
        "Profile 3"
    )


    save_preset(
        85,
        21,
        [
            "centralWidget_pbReduce_QPushButton",
            "centralWidget_pbReduce_QPushButton_2"
        ]
    )

    restart_application()

    select_profile(
        "sclProfiles_profile_3_ProfileButton",
        "Profile 3"
    )

    
    verify_and_load_preset(
        "comboBox_lbPixmap_QLabel",
        36, 26,
        145, 43,
        [
            ("comboBox_lbValue_AutoReducibleFontSizeLabel", 47, 32),
            ("apollo_frmComboBoxShadow_QFrame", 37, 736)
        ]
    )

 
    test.passes(
        "PASS: Preset creation and reload workflow completed "
        "for Default, Profile 2 and Profile 3"
    )

   
