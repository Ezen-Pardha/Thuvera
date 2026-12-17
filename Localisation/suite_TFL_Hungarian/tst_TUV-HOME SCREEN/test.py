# -*- coding: utf-8 -*-

import names
from squish import *
from common import *

def main():

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 467, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Magyar (Hungary)"), 97, 37, Qt.NoModifier, Qt.LeftButton)
    
    clickButton(waitForObject(names.apollo_btHome_QPushButton))   
    test.compare(str(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).text), "KÉSZENLÉT")
    test.compare(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).visible, True)
    test.log("Home/Treatment Screen Standby Mode Verification")
    
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 65, 31, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel), 131, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel), 111, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 94, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 103, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_frmSettings_QFrame), 445, 489, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel), 56, 66, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel), 131, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel), 111, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 94, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 103, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_frmSettings_QFrame), 445, 489, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel), 56, 66, Qt.NoModifier, Qt.LeftButton)

    test.compare(waitForObjectExists(names.stateSwitch_lbReady_QLabel).visible, True)
    test.compare(str(waitForObjectExists(names.stateSwitch_lbReady_QLabel).text), "KÉSZ")
    test.log("Home/Treatment Screen Ready Mode Verification")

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
            waitForObjectExists(names.aivComboBoxPopup_Vesek_por_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_por_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_popcorn_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_t_rmel_k_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_t_rmel_k_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_ter_t_rmel_k_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_terpor_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_H_gyh_lyag_t_rmel_k_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_KOAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prosztata_enukle_ci_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prosztata_enukle_ci_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sz_vegelp_rologtat_s_impulzusos_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sz_vegelp_rologtat_s_folytonos_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Tumor_ablatio_excisio_QModelIndex),
                                 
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
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 27, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 25, 28, Qt.NoModifier, Qt.LeftButton)
    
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
            waitForObjectExists(names.aivComboBoxPopup_Vesek_por_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_por_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_popcorn_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_t_rmel_k_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_t_rmel_k_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_ter_t_rmel_k_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_terpor_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_H_gyh_lyag_t_rmel_k_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_KOAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prosztata_enukle_ci_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prosztata_enukle_ci_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sz_vegelp_rologtat_s_impulzusos_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sz_vegelp_rologtat_s_folytonos_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Tumor_ablatio_excisio_QModelIndex),
                                 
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
    
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 19, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Vesekőpor (magas)"), 173, 36, Qt.NoModifier, Qt.LeftButton)
