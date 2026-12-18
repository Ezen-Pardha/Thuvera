# -*- coding: utf-8 -*-

import names
from squish import *
from common import *

def main():

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 480, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "suomi (Finland)"), 136, 27, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btHome_QPushButton))

    test.compare(waitForObjectExists(names.stateSwitch_lbStandby_QLabel).visible, True)
    test.log("Home/Treatment Screen Standby Mode Verification")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 65, 31, Qt.NoModifier, Qt.LeftButton)
    test.compare(waitForObjectExists(names.stateSwitch_lbReady_QLabel).visible, True)
    test.log("Home/Treatment Screen Ready Mode Verification")
    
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
    test.log("Left Side Parameter Strings Validation in Ready Mode Screen")
    
    validate_aiming_beam_label()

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
            "STANDBY",
            "READY",
        ],
    )
    test.log("Right Side Parameter Strings Validation in Ready Mode screen")
    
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
            waitForObjectExists(names.aivComboBoxPopup_Munuaiskivihiukkaset_paljon_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Munuaiskivihiukkaset_v_h_n_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Munuaispopcorn_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Munuaiskivipalat_paljon_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Munuaiskivipalat_v_h_n_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Virtsaputki_pala_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hiukkaset_virtsaputkessa_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Pala_virtsarakossa_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Eturauhasen_enukleaatio_suuri_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Eturauhasen_enukleaatio_pieni_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Kudoken_h_yrystys_pulssinen_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Kudoksen_h_yrystys_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Tuumorin_ablaatio_poistaminen_QModelIndex),
                   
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
    test.log("Left Side Presets Validation")  
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 21, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 27, 19, Qt.NoModifier, Qt.LeftButton)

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
            waitForObjectExists(names.aivComboBoxPopup_Munuaiskivihiukkaset_paljon_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Munuaiskivihiukkaset_v_h_n_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Munuaispopcorn_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Munuaiskivipalat_paljon_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Munuaiskivipalat_v_h_n_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Virtsaputki_pala_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hiukkaset_virtsaputkessa_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Pala_virtsarakossa_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Eturauhasen_enukleaatio_suuri_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Eturauhasen_enukleaatio_pieni_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Kudoken_h_yrystys_pulssinen_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Kudoksen_h_yrystys_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Tuumorin_ablaatio_poistaminen_QModelIndex),
                     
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
    test.log("Right Side Presets Validation")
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
    
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 21, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Munuaiskivihiukkaset (paljon)"), 269, 30, Qt.NoModifier, Qt.LeftButton)
