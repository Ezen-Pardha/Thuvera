# -*- coding: utf-8 -*-

import names
from squish import *
from common import *

def main():

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 471, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Nederlands (The Netherlands)"), 177, 47, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btHome_QPushButton))

    test.compare(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).visible, True)
    test.compare(str(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).text), "STAND-BY")
    test.log("Home/Treatment Screen Standby Mode Verification")
    
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 65, 31, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.stateSwitch_lbReady_QLabel).text), "GEREED")
    test.compare(waitForObjectExists(names.stateSwitch_lbReady_QLabel).visible, True)
    test.log("Home/Treatment Screen Ready Mode Verification")
   
    validate_localization(

        objects=[

            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObjectExists(names.stateSwitch_lbStandby_QLabel),
            waitForObjectExists(names.stateSwitch_lbReady_QLabel),  
        ],

        screen_name="HOME SCREEN/TREATMENT",

        expected_strings=[

            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "STANDBY",
            "READY",

        ],
    )
    test.log("Left Side Strings in Ready Mode Screen")
    
    validate_localization(

        objects=[
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObjectExists(names.stateSwitch_lbStandby_QLabel),
            waitForObjectExists(names.stateSwitch_lbReady_QLabel),
        ],

        screen_name="HOME SCREEN/TREATMENT",

        expected_strings=[

            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "STANDBY",
            "READY",

        ],
    )
    test.log("Right Side Strings in Ready Mode Screen")  
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 177, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 12, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()

    validate_localization(

        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObjectExists(names.aivComboBoxPopup_Niergruis_hoog_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Niergruis_laag_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Niersteenfragmenten_met_popcornstructuur_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nierfragment_Hoog_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nierfragment_Laag_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Uretergruis_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Blaasfragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostaatenucleatie_hoog_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostaatenucleatie_laag_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Weefsel_verdampen_gepulseerd_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Weefsel_verdampen_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Tumorablatie_excisie_QModelIndex),

        ],

        screen_name="HOME SCREEN/TREATMENT",

        expected_strings=[

            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "STANDBY",
            "READY",
            "Kidney Dust (High)",
            "Kidney Dust (Low)",
            "Kidney Popcorn",
            "Kidney Fragment (High)",
            "Kidney Fragment (Low)",
            "Ureter (Fragment)",
            "Ureter Dust",
            "Bladder Fragment",
            "COAG",
            "Prostate Enucleate (High)",
            "Prostate Enucleate (Low)",
            "Tissue Vaporize (Pulsed)",
            "Tissue Vaporize (CW)",
            "Tumor Ablation/Excision"

        ],
    )
    test.log("Left-Side Presets Validation - Home Screen")   
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 27, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 24, 23, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()

    validate_localization(

        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObjectExists(names.aivComboBoxPopup_Niergruis_hoog_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Niergruis_laag_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Niersteenfragmenten_met_popcornstructuur_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nierfragment_Hoog_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nierfragment_Laag_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Uretergruis_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Blaasfragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostaatenucleatie_hoog_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostaatenucleatie_laag_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Weefsel_verdampen_gepulseerd_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Weefsel_verdampen_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Tumorablatie_excisie_QModelIndex),

        ],

        screen_name="HOME SCREEN/TREATMENT",

        expected_strings=[

            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "STANDBY",
            "READY",
            "Kidney Dust (High)",
            "Kidney Dust (Low)",
            "Kidney Popcorn",
            "Kidney Fragment (High)",
            "Kidney Fragment (Low)",
            "Ureter (Fragment)",
            "Ureter Dust",
            "Bladder Fragment",
            "COAG",
            "Prostate Enucleate (High)",
            "Prostate Enucleate (Low)",
            "Tissue Vaporize (Pulsed)",
            "Tissue Vaporize (CW)",
            "Tumor Ablation/Excision"

        ],
    )
    test.log("Right-Side Presets Validation - Home Screen")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 16, 22, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton))
    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel), 69, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frmComboBoxHeader_lbValue_AutoReducibleFontSizeLabel), 69, 20, Qt.NoModifier, Qt.LeftButton)

    clickButton(waitForObject(names.centralWidget_pbSaveSettings_QPushButton))
    clickButton(waitForObject(names.apollo_btCancel_QPushButton))

    validate_localization(
         objects=[
             waitForObjectExists(names.comboBox_lbValue_AutoReducibleFontSizeLabel),
             waitForObjectExists(names.centralWidget_pbSaveSettings_QPushButton)

        ],

        screen_name="HOME SCREEN/TREATMENT",

        expected_strings=[
            "CUSTOM",
            "Save Settings"
        ]
    )

    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel), 105, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Niergruis (hoog)"), 239, 34, Qt.NoModifier, Qt.LeftButton)
