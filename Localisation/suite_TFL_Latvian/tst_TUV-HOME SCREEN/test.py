# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 99, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "latviešu valoda (Latvia)"), 168, 31, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btHome_QPushButton))
    mouseClick(waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget), 18, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 57, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.apollo_lbHeader_QLabel), 52, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 38, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 105, 33, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel), 225, 26, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_putek_i_augsts_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_putek_i_zems_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_p_rka_o_an_s_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_fragmenti_augsts_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_fragmenti_zems_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_nvads_fragmenti_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_nvada_putek_i_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_np_a_fragments_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_koagul_cijas_tests_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatas_enukle_cija_augsta_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatas_enukle_cija_zema_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audu_iztvaiko_ana_puls_jo_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audu_iztvaiko_ana_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audz_ja_abl_cija_izgrie_ana_QModelIndex)
        ],
        screen_name="HOME SCREEN/TREATMENT",

        expected_strings=[
            
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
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
    test.log("Left Pedal strings verifed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 28, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_4), 38, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_5), 69, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 42, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 98, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton_2))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 30, 26, Qt.NoModifier, Qt.LeftButton)
    validate_localization(

        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel_4),
            waitForObject(names.centralWidget_lbHeader_QLabel_5),
            waitForObject(names.centralWidget_lbPower_QLabel_2),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObject(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_putek_i_augsts_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_putek_i_zems_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_p_rka_o_an_s_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_fragmenti_augsts_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_fragmenti_zems_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_nvads_fragmenti_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_nvada_putek_i_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_np_a_fragments_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_koagul_cijas_tests_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatas_enukle_cija_augsta_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatas_enukle_cija_zema_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audu_iztvaiko_ana_puls_jo_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audu_iztvaiko_ana_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audz_ja_abl_cija_izgrie_ana_QModelIndex)
          
        ],
        screen_name="HOME SCREEN/TREATMENT",

        expected_strings=[
            
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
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
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 30, 26, Qt.NoModifier, Qt.LeftButton)
    test.log("Right pedal strings are verified")

    validate_aiming_beam_label()
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 155, 48, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel)
        ],
        screen_name="HOME SCREEN/TREATMENT",
        
        expected_strings=[
            "STANDBY",
            "READY"
        ]
    )
    test.log("Standby screen strings verified")
    test.compare(str(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).text), "GAIDREŽĪMS")
    if str(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).text) == "GAIDREŽĪMS": 
        test.passes("Home Screen STANDBY verified")
    else: test.fail("Home Screen STANDBY verification failed")
    
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 104, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel), 146, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel), 171, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 121, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 141, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel), 34, 71, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2), 128, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2), 143, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 116, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 105, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2), 36, 64, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
         objects=[
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObject(names.centralWidget_lbPower_QLabel_2),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2)
        ],

        screen_name="HOME SCREEN/TREATMENT",

        expected_strings=[
            "READY",
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED"
        ]
    )
    validate_aiming_beam_label()
    test.log("Ready screen right and left pedal strings verified")
    test.compare(str(waitForObjectExists(names.stateSwitch_lbReady_QLabel).text), "GATAVS")
    if str(waitForObjectExists(names.stateSwitch_lbReady_QLabel).text) == "GATAVS":
        test.passes("Home Screen READY verified")
    else: test.fail("Home Screen READY verification failed")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 176, 34, Qt.NoModifier, Qt.LeftButton) 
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
   
    test.compare(str(waitForObjectExists(names.comboBox_lbValue_AutoReducibleFontSizeLabel).text), "PIELĀGOJUMS")
    if str(waitForObjectExists(names.comboBox_lbValue_AutoReducibleFontSizeLabel).text) == "PIELĀGOJUMS": 
        test.passes("Home Screen CUSTOM verified")
    else: test.fail("Home Screen CUSTOM verification failed")
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 27, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Nieru putekļi (augsts)"), 158, 20, Qt.NoModifier, Qt.LeftButton)
    
