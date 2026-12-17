
# -*- coding: utf-8 -*-

import names
from common import *


def verify_items(items, pedal_name):
    """Verify preset names and corresponding laser parameters."""

    test.log("Starting {} preset verification".format(pedal_name))

    for object_name, expected_value in items:
        actual_value = waitForObjectExists(
            getattr(names, object_name)
        ).displayText

        test.compare(
            actual_value,
            expected_value,
            "{} - Expected: {} | Actual: {}".format(
                pedal_name, expected_value, actual_value
            )
        )


preset_items = [

    ("aivComboBoxPopup_Kidney_Dust_High_QModelIndex", "Kidney Dust (High)"),
    ("aivComboBoxPopup_0_5_QModelIndex", "0.5 J"),
    ("aivComboBoxPopup_20_QModelIndex", "20 Hz"),
    ("aivComboBoxPopup_10_QModelIndex", "10 W"),

    ("aivComboBoxPopup_Kidney_Dust_Low_QModelIndex", "Kidney Dust (Low)"),
    ("aivComboBoxPopup_0_5_QModelIndex_2", "0.5 J"),
    ("aivComboBoxPopup_15_QModelIndex", "15 Hz"),
    ("aivComboBoxPopup_7_5_QModelIndex", "7.5 W"),

    ("aivComboBoxPopup_Kidney_Popcorn_QModelIndex", "Kidney Popcorn"),
    ("aivComboBoxPopup_0_800000011920929_QModelIndex", "0.8 J"),
    ("aivComboBoxPopup_20_QModelIndex_2", "20 Hz"),
    ("aivComboBoxPopup_16_QModelIndex", "16 W"),

    
    ("aivComboBoxPopup_Kidney_Fragment_High_QModelIndex", "Kidney Fragment (High)"),
    ("aivComboBoxPopup_1_QModelIndex", "1.0 J"),
    ("aivComboBoxPopup_10_QModelIndex_2", "10 Hz"),
    ("aivComboBoxPopup_10_QModelIndex_3", "10 W"),

    
    ("aivComboBoxPopup_Kidney_Fragment_Low_QModelIndex", "Kidney Fragment (Low)"),
    ("aivComboBoxPopup_1_QModelIndex_2", "1.0 J"),
    ("aivComboBoxPopup_6_QModelIndex", "6 Hz"),
    ("aivComboBoxPopup_6_QModelIndex_2", "6.0 W"),

    
    ("aivComboBoxPopup_1_QModelIndex_3", "1.0 J"),
    ("aivComboBoxPopup_6_QModelIndex_3", "6 Hz"),
    ("aivComboBoxPopup_6_QModelIndex_4", "6.0 W"),

  
    ("aivComboBoxPopup_Ureter_Dust_QModelIndex", "Ureter Dust"),
    ("aivComboBoxPopup_0_5_QModelIndex_3", "0.5 J"),
    ("aivComboBoxPopup_8_QModelIndex", "8 Hz"),
    ("aivComboBoxPopup_4_QModelIndex", "4.0 W"),

 
    ("aivComboBoxPopup_Bladder_Fragment_QModelIndex", "Bladder Fragment"),
    ("aivComboBoxPopup_2_QModelIndex", "2.0 J"),
    ("aivComboBoxPopup_15_QModelIndex_2", "15 Hz"),
    ("aivComboBoxPopup_30_QModelIndex", "30 W"),

   
    ("aivComboBoxPopup_COAG_QModelIndex", "COAG"),
    ("aivComboBoxPopup_0_5_QModelIndex_4", "0.5 J"),
    ("aivComboBoxPopup_40_QModelIndex", "40 Hz"),
    ("aivComboBoxPopup_20_QModelIndex_3", "20 W"),

   
    ("aivComboBoxPopup_Prostate_Enucleate_Low_QModelIndex", "Prostate Enucleate (Low)"),
    ("aivComboBoxPopup_1_5_QModelIndex", "1.5 J"),
    ("aivComboBoxPopup_20_QModelIndex_4", "20 Hz"),
    ("aivComboBoxPopup_30_QModelIndex_2", "30 W"),

    
    ("aivComboBoxPopup_Tissue_Vaporize_Pulsed_QModelIndex", "Tissue Vaporize (Pulsed)"),
    ("aivComboBoxPopup_2_QModelIndex_2", "2.0 J"),

   
    ("aivComboBoxPopup_Tissue_Vaporize_CW_QModelIndex", "Tissue Vaporize (CW)"),
    ("aivComboBoxPopup_50_QModelIndex", "50 W"),

   
    ("aivComboBoxPopup_Tumor_Ablation_Excision_QModelIndex", "Tumor Ablation/Excision"),
    ("aivComboBoxPopup_1_QModelIndex_4", "1.0 J"),
    ("aivComboBoxPopup_10_QModelIndex_4", "10 Hz"),
    ("aivComboBoxPopup_10_QModelIndex_5", "10 W")
]


def verify_complete_dropdown(pedal_name):

    verify_items(
        preset_items[:26],
        pedal_name
    )

    scrollTo(
        waitForObject(names.aivComboBoxPopup_QScrollBar),
        36
    )

    mouseDrag(
        waitForObject(names.aivComboBoxPopup_QScrollBar),
        4, 199,
        -21, -446,
        1,
        Qt.LeftButton
    )

    verify_items(
        preset_items[26:],
        pedal_name
    )


def main():

    enterpin()

    clickButton(
        waitForObject(names.frmPopup_pbAccept_QPushButton)
    )

    clickButton(
        waitForObject(names.sclProfiles_Default_ProfileButton)
    )

 

    test.log("LEFT FOOT PEDAL VERIFICATION STARTED")

    mouseClick(
        waitForObject(names.centralWidget_comboBox_ComboBox),
        402, 34,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObjectItem(
            names.apollo_aivComboBoxPopup_QTreeView,
            "Kidney Dust (High)"
        ),
        166, 27,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel_2),
        82, 17,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.comboBox_lbLogo_QLabel_2),
        32, 33,
        Qt.NoModifier,
        Qt.LeftButton
    )

    verify_complete_dropdown("LEFT FOOT PEDAL")

    scrollTo(
        waitForObject(names.aivComboBoxPopup_QScrollBar),
        0
    )

    mouseClick(
        waitForObject(names.centralWidget_comboBox_ComboBox_2),
        402, 34,
        Qt.NoModifier,
        Qt.LeftButton
    )

    verify_complete_dropdown("RIGHT FOOT PEDAL")

  
