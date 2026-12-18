# -*- coding: utf-8 -*-

import names
from squish import *
from common import *

def main():

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 463, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "LLietuvių k\\. (Lithuania)"), 161, 32, Qt.NoModifier, Qt.LeftButton)
    
    clickButton(waitForObject(names.apollo_btHome_QPushButton)) 
    test.compare(str(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).text), "MIEGO\nBŪSENA")
    test.compare(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).visible, True)
    test.log("Home/Treatment Screen Standby Mode Verification")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 65, 31, Qt.NoModifier, Qt.LeftButton)
   
    test.compare(str(waitForObjectExists(names.stateSwitch_lbReady_QLabel).text), "PARUOŠTAS")
    test.compare(waitForObjectExists(names.stateSwitch_lbReady_QLabel).visible, True)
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
            waitForObjectExists(names.aivComboBoxPopup_Inkst_dulk_s_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_dulk_s_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Smulk_s_inkst_akmenys_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_fragmentai_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_fragmentai_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimtakis_fragmentas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimtakio_dulk_s_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimo_p_sl_s_fragmentas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatos_enukleacija_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatos_enukleacija_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audini_i_garinimas_impulsinis_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audini_i_garinimas_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Naviko_abliacija_ekscizija_QModelIndex),
                                  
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
    test.log("Left-Side Presets Validation -Home Screen")   
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 31, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 31, Qt.NoModifier, Qt.LeftButton)
    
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
            waitForObjectExists(names.aivComboBoxPopup_Inkst_dulk_s_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_dulk_s_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Smulk_s_inkst_akmenys_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_fragmentai_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_fragmentai_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimtakis_fragmentas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimtakio_dulk_s_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimo_p_sl_s_fragmentas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatos_enukleacija_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatos_enukleacija_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audini_i_garinimas_impulsinis_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audini_i_garinimas_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Naviko_abliacija_ekscizija_QModelIndex),
                                  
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
    test.log("Right-Side Presets Validation -Home Screen")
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
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Inkstų dulkės (didelė)"), 142, 30, Qt.NoModifier, Qt.LeftButton)
