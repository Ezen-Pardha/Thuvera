
# -*- coding: utf-8 -*-

import names
from common import *


def verify_laser_parameters():

    test.compare(
        str(waitForObjectExists(
            names.centralWidget_lbValue_FlashableLabel_3
        ).text),
        "0.5",
        "Left pedal pulse energy unchanged"
    )

    test.compare(
        str(waitForObjectExists(
            names.centralWidget_lbValue_FlashableLabel_4
        ).text),
        "20",
        "Left pedal frequency unchanged"
    )

    test.compare(
        str(waitForObjectExists(
            names.centralWidget_lbPowerValue_FlashableLabel
        ).text),
        "10.0",
        "Left pedal power unchanged"
    )

    test.compare(
        str(waitForObjectExists(
            names.centralWidget_lbValue_FlashableLabel
        ).text),
        "0.5",
        "Right pedal pulse energy unchanged"
    )

    test.compare(
        str(waitForObjectExists(
            names.centralWidget_lbValue_FlashableLabel_2
        ).text),
        "20",
        "Right pedal frequency unchanged"
    )

    test.compare(
        str(waitForObjectExists(
            names.centralWidget_lbPowerValue_FlashableLabel_2
        ).text),
        "10.0",
        "Right pedal power unchanged"
    )


def main():

    # Login
    enterpin()

    clickButton(
        waitForObject(names.frmPopup_pbAccept_QPushButton)
    )

    clickButton(
        waitForObject(names.sclProfiles_Default_ProfileButton)
    )

    snooze(2)

    test.log("Treatment screen opened")


    test.log("Dropdown outside-click verification started")

    mouseClick(
        waitForObject(names.centralWidget_comboBox_ComboBox),
        351, 31,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin),
        451, 42,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.centralWidget_comboBox_ComboBox_2),
        444, 37,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin),
        446, 37,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.centralWidget_comboBox_ComboBox),
        403, 44,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin),
        390, 28,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.centralWidget_comboBox_ComboBox_2),
        402, 13,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin),
        395, 38,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.centralWidget_comboBox_ComboBox),
        437, 47,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    mouseClick(
        waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin),
        412, 46,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    test.log("Verifying laser parameters")

    verify_laser_parameters()


    mouseClick(
        waitForObject(names.comboBox_lbLogo_QLabel_2),
        4, 15,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.apollo_frmComboBoxShadow_QFrame),
        684, 336,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.centralWidget_comboBox_ComboBox),
        358, 18,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.apollo_frmComboBoxShadow_QFrame),
        703, 479,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.centralWidget_comboBox_ComboBox_2),
        376, 11,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.apollo_frmComboBoxShadow_QFrame),
        673, 379,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel_2),
        235, 26,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.apollo_frmComboBoxShadow_QFrame),
        658, 389,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    verify_laser_parameters()

   
