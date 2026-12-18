# -*- coding: utf-8 -*-

import names
from squish import *
from common import *

def main():

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()

    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 184, 44, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Български (Bulgaria)"), 130, 25, Qt.NoModifier, Qt.LeftButton)
    
    clickButton(waitForObject(names.apollo_btHome_QPushButton))

    test.compare(str(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).text), "В ГОТОВНОСТ")
    test.compare(str(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).windowIconText), "")
    test.compare(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).visible, True)
    test.log("Home Screen Standby Mode Verification")
    
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 104, 35, Qt.NoModifier, Qt.LeftButton)
    test.compare(waitForObjectExists(names.stateSwitch_lbReady_QLabel).textFormat, 2)
    test.compare(str(waitForObjectExists(names.stateSwitch_lbReady_QLabel).windowIconText), "")
    test.compare(waitForObjectExists(names.stateSwitch_lbReady_QLabel).visible, True)
    test.log("Home Screen Ready Mode Verification")
    
    validate_aiming_beam_label()
    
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
            "STANDBY",
            "READY",
        ],
    )
    test.log("Left Side - Ready Screen Validation  Strings")
    
    validate_aiming_beam_label()
    
    validate_localization(
 
        objects=[

        waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
        waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
        waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
        waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
        waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
        waitForObjectExists(names.stateSwitch_lbReady_QLabel),
        waitForObjectExists(names.stateSwitch_lbStandby_QLabel), 
        ],
 
        screen_name="HOME SCREEN/TREATMENT",
 
        expected_strings=[
            
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "STANDBY",
            "READY",
        ],
    )
    test.log("Right Side - Ready Screen Validation  Strings")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 138, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 29, 30, Qt.NoModifier, Qt.LeftButton)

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
            waitForObject(names.comboBox_lbPixmap_QLabel),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_3),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_4),
            waitForObjectExists(names.aivComboBoxPopup_Popcorn_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_5),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_6),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_7),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_8),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_9),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_10),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_11),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_12),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13),
            waitForObjectExists(names.aivComboBoxPopup_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_14),
          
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
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 15, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 18, 29, Qt.NoModifier, Qt.LeftButton)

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
            waitForObject(names.comboBox_lbPixmap_QLabel),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_3),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_4),
            waitForObjectExists(names.aivComboBoxPopup_Popcorn_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_5),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_6),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_7),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_8),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_9),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_10),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_11),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_12),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13),
            waitForObjectExists(names.aivComboBoxPopup_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_14),
          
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
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Песъчинки в бъбрека (високо)"), 248, 38, Qt.NoModifier, Qt.LeftButton)
    
 
