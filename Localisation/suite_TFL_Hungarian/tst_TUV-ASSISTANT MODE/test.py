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
    
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_IGEN_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))

    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_KEZEL_S_T_PUSA_WizardTitle),
            waitForObject(names.frWizardPlace_K_z_z_s_WizardButton),
            waitForObject(names.frWizardPlace_L_gysz_vet_WizardButton),
            waitForObject(names.frWizardPlace_BPH_WizardButton),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ASSISTANT",
            "TREATMENT TYPE",
            "Lithotripsy",
            "Soft Tissue",
            "BPH"
        ],
    )

    clickButton(waitForObject(names.frWizardPlace_K_z_z_s_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vese_WizardButton))
      
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_HELY_WizardTitle),
            waitForObject(names.frWizardPlace_K_M_RETE_MM_WizardTitle),
            waitForObject(names.frWizardPlace_K_S_R_S_GE_HU_WizardTitle),
            waitForObject(names.frWizardPlace_Vese_WizardButton),
            waitForObject(names.frWizardPlace_Ur_ter_WizardButton),
            waitForObject(names.frWizardPlace_H_gyh_lyag_WizardButton),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "LOCATION",
            "STONE SIZE (MM)",
            "STONE DENSITY (HU)",
            "Kidney",
            "Ureter",
            "Bladder"
        ],
    )
 
    mouseClick(waitForObject(names.frWizardPlace_Title_QLabel), 241, 31, Qt.NoModifier, Qt.LeftButton)

    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Title_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "RECOMMENDED FIBER"
        ],
    )
    
    clickButton(waitForObject(names.frWizardPlace_Kis_6_WizardButton))

    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Kis_6_WizardButton),
            waitForObject(names.frWizardPlace_K_zepes_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Nagy_10_WizardButton),
            waitForObject(names.frWizardPlace_Ismeretlen_WizardButton),
            waitForObject(names.frWizardPlace_L_gy_500_WizardButton),
            waitForObject(names.frWizardPlace_K_zepes_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Kem_ny_1000_WizardButton),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Small",
            "Medium",
            "Large",
            "Unknown",
            "Soft",
            "Medium",
            "Hard"
        ],
    )

    clickButton(waitForObject(names.frWizardPlace_L_gysz_vet_WizardButton))
      
    validate_localization(
        objects=[

            waitForObject(names.frWizardPlace_BAL_PED_L_JOBB_PED_L_WizardTitle),
            waitForObject(names.frWizardPlace_Elp_rologtat_s_Hemoszt_zis_WizardButton),
            waitForObject(names.frWizardPlace_Tumor_Hemoszt_zis_WizardButton),
            waitForObject(names.frWizardPlace_Bev_g_s_Hemoszt_zis_WizardButton),
           
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "LEFT PEDAL",
            "RIGHT PEDAL",
            "Vaporize",
            "Tumor",
            "Incision",
            "Hemostasis"
        ],
    )

    clickButton(waitForObject(names.frWizardPlace_BPH_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukle_ci_Kis_teljes_tm_ny_WizardButton))
   
    validate_localization(
        objects=[

        waitForObject(names.frWizardPlace_Enukle_ci_Hemoszt_zis_WizardButton),
        waitForObject(names.frWizardPlace_Enukle_ci_Kis_teljes_tm_ny_WizardButton),
        waitForObject(names.frWizardPlace_EL_RE_WizardApplyButton),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    clickButton(waitForObject(names.frWizardPlace_EL_RE_WizardApplyButton))

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbDualPulse_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Standby Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),        
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 80, 30, Qt.NoModifier, Qt.LeftButton)
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Ready Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 149, 36, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 15, 21, Qt.NoModifier, Qt.LeftButton)

    validate_localization(
        objects=[        
        
            waitForObjectExists(names.aivComboBoxPopup_Enukle_ci_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Kis_teljes_tm_ny_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_por_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_por_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_popcorn_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_t_rmel_k_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_t_rmel_k_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_terpor_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_H_gyh_lyag_t_rmel_k_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_KOAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prosztata_enukle_ci_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prosztata_enukle_ci_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sz_vegelp_rologtat_s_impulzusos_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sz_vegelp_rologtat_s_folytonos_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Tumor_ablatio_excisio_QModelIndex),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "Kidney Dust (High)",
            "Kidney Dust (Low)",
            "Kidney Popcorn",
            "Kidney Fragment (High)",
            "Kidney Fragment (Low)",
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
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 25, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 24, Qt.NoModifier, Qt.LeftButton)

    validate_localization(
        objects=[        
        
            waitForObjectExists(names.aivComboBoxPopup_Enukle_ci_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Kis_teljes_tm_ny_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_por_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_por_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_popcorn_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_t_rmel_k_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_t_rmel_k_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_terpor_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_H_gyh_lyag_t_rmel_k_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_KOAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prosztata_enukle_ci_magas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prosztata_enukle_ci_alacsony_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sz_vegelp_rologtat_s_impulzusos_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sz_vegelp_rologtat_s_folytonos_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Tumor_ablatio_excisio_QModelIndex),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "Kidney Dust (High)",
            "Kidney Dust (Low)",
            "Kidney Popcorn",
            "Kidney Fragment (High)",
            "Kidney Fragment (Low)",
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
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 27, 23, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_IGEN_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_K_z_z_s_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vese_WizardButton))
    
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "ASSZISZTENS")
    test.compare(waitForObjectExists(names.apollo_WizardScreen_WizardScreen).visible, True)
    test.compare(str(waitForObjectExists(names.apollo_WizardScreen_WizardScreen).windowIconText), "")
    test.log("Assistant Screen Verification")
    clickButton(waitForObject(names.frWizardPlace_EL_RE_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 33, Qt.NoModifier, Qt.LeftButton)
   
    test.compare(str(waitForObjectExists(names.apollo_aivComboBoxPopup_QTreeView).windowIconText), "")
    test.compare(waitForObjectExists(names.apollo_aivComboBoxPopup_QTreeView).visible, True)
    test.log("Presets Color Verification in Assistant Treatment Screen")
    
    validate_localization(
        objects=[

            waitForObjectExists(names.aivComboBoxPopup_Vesek_t_rmel_k_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_por_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 25, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 24, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[

            waitForObjectExists(names.aivComboBoxPopup_Vesek_t_rmel_k_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vesek_por_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 25, 22, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbDualPulse_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Standby Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),        
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 80, 30, Qt.NoModifier, Qt.LeftButton)
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Ready Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 149, 36, Qt.NoModifier, Qt.LeftButton) 
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_IGEN_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_K_z_z_s_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ur_ter_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EL_RE_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 18, 25, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Ur_ter_t_rmel_k_QModelIndex_2),
           waitForObjectExists(names.aivComboBoxPopup_Ur_terpor_QModelIndex),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 29, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 24, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Ur_ter_t_rmel_k_QModelIndex_2),
           waitForObjectExists(names.aivComboBoxPopup_Ur_terpor_QModelIndex),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 24, Qt.NoModifier, Qt.LeftButton)
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbDualPulse_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Standby Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),        
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 80, 30, Qt.NoModifier, Qt.LeftButton)
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Ready Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 149, 36, Qt.NoModifier, Qt.LeftButton) 
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 149, 36, Qt.NoModifier, Qt.LeftButton) 
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_IGEN_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_K_z_z_s_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_H_gyh_lyag_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EL_RE_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 19, 32, Qt.NoModifier, Qt.LeftButton)
   
    validate_localization(
        objects=[
          waitForObjectExists(names.aivComboBoxPopup_H_lyagfragment_ci_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 25, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 24, Qt.NoModifier, Qt.LeftButton)

    validate_localization(
        objects=[
          waitForObjectExists(names.aivComboBoxPopup_H_lyagfragment_ci_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 24, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbDualPulse_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Standby Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),        
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 80, 30, Qt.NoModifier, Qt.LeftButton)
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Ready Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 149, 36, Qt.NoModifier, Qt.LeftButton) 
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_IGEN_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_L_gysz_vet_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Elp_rologtat_s_Hemoszt_zis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EL_RE_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 16, 31, Qt.NoModifier, Qt.LeftButton)
  
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Elp_rologtat_s_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemoszt_zis_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 25, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 24, Qt.NoModifier, Qt.LeftButton)

    
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Elp_rologtat_s_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemoszt_zis_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Elpárologtatás"), 271, 37, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.apollo_lbHeader_QLabel),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "POWER (W)",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Standby Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.centralWidget_lbHeader_QLabel),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "POWER (W)",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 80, 30, Qt.NoModifier, Qt.LeftButton)
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedCWModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
           
            "POWER (W)",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Ready Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.selectedCWModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "POWER (W)",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 149, 36, Qt.NoModifier, Qt.LeftButton) 
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_IGEN_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_L_gysz_vet_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumor_Hemoszt_zis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EL_RE_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 25, 30, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[

            waitForObject(names.aivComboBoxPopup_Tumor_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 25, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 24, Qt.NoModifier, Qt.LeftButton)
 
    validate_localization(
        objects=[

            waitForObject(names.aivComboBoxPopup_Tumor_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 24, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbDualPulse_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Standby Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),        
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 80, 30, Qt.NoModifier, Qt.LeftButton)
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Ready Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 149, 36, Qt.NoModifier, Qt.LeftButton) 
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_IGEN_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_L_gysz_vet_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Bev_g_s_Hemoszt_zis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EL_RE_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 32, 25, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
           waitForObject(names.aivComboBoxPopup_Bev_g_s_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 25, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 24, Qt.NoModifier, Qt.LeftButton)
 
    validate_localization(
        objects=[
           waitForObject(names.aivComboBoxPopup_Bev_g_s_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 24, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbDualPulse_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Standby Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),        
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 80, 30, Qt.NoModifier, Qt.LeftButton)
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameter Strings Validation in Ready Screen")
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 149, 36, Qt.NoModifier, Qt.LeftButton) 
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_IGEN_QPushButton))
