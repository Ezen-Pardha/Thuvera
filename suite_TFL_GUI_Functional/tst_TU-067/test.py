
# -*- coding: utf-8 -*-

import names
from common import *


PRESETS = [
    "Kidney Dust (High)",
    "Kidney Dust (Low)",
    "Kidney Popcorn"
]


def verify_preset_parameters(pedal_name, preset):

    preset_item = waitForObjectItem(
        names.apollo_aivComboBoxPopup_QTreeView,
        preset
    )

    test.compare(
        str(preset_item.text),
        preset,
        pedal_name + ": Verify preset name - " + preset
    )

  
    test.compare(
        str(waitForObjectExists(
            names.aivComboBoxPopup_0_5_QModelIndex
        ).text),
        "0.5",
        pedal_name + " / " + preset + ": Verify 0.5"
    )

    
    test.compare(
        str(waitForObjectExists(
            names.aivComboBoxPopup_20_QModelIndex
        ).text),
        "20",
        pedal_name + " / " + preset + ": Verify 20"
    )

    test.compare(
        str(waitForObjectExists(
            names.aivComboBoxPopup_10_QModelIndex
        ).text),
        "10",
        pedal_name + " / " + preset + ": Verify 10"
    )


def verify_pedal_presets(combo, pedal_name):

    
    for preset in PRESETS:

        

        mouseClick(
            combo,
            375,
            32,
            Qt.NoModifier,
            Qt.LeftButton
        )

        

        verify_preset_parameters(
            pedal_name,
            preset
        )

        preset_item = waitForObjectItem(
            names.apollo_aivComboBoxPopup_QTreeView,
            preset
        )

        mouseClick(
            preset_item,
            116,
            33,
            Qt.NoModifier,
            Qt.LeftButton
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

    left_combo = waitForObject(
        names.centralWidget_comboBox_ComboBox
    )

    verify_pedal_presets(
        left_combo,
        "Left Pedal"
    )

  
    right_combo = waitForObject(
        names.centralWidget_comboBox_ComboBox_2
    )

    verify_pedal_presets(
        right_combo,
        "Right Pedal"
    )

