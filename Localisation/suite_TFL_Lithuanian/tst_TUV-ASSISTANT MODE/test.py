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
    
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAIP_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
      
    validate_localization(
        objects=[

            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_GYDYMO_TIPAS_WizardTitle),
            waitForObject(names.frWizardPlace_Litotripsija_WizardButton),
            waitForObject(names.frWizardPlace_Mink_tieji_audiniai_WizardButton),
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

    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Inkstas_WizardButton))
  
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_VIETA_WizardTitle),
            waitForObject(names.frWizardPlace_AKMENS_DYDIS_MM_WizardTitle),
            waitForObject(names.frWizardPlace_AKMENS_TANKIS_HU_WizardTitle),
            waitForObject(names.frWizardPlace_Inkstas_WizardButton),
            waitForObject(names.frWizardPlace_lapimtakis_WizardButton),
            waitForObject(names.frWizardPlace_lapimo_p_sl_WizardButton),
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
    
    mouseClick(waitForObject(names.frWizardPlace_Title_QLabel), 272, 32, Qt.NoModifier, Qt.LeftButton)

    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Title_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "RECOMMENDED FIBER"
        ],
    )
    
    clickButton(waitForObject(names.frWizardPlace_Ma_as_6_WizardButton))
    
    validate_localization(
        objects=[

            waitForObject(names.frWizardPlace_Ma_as_6_WizardButton),
            waitForObject(names.frWizardPlace_Vidutinis_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Didelis_10_WizardButton),
            waitForObject(names.frWizardPlace_Ne_inomas_WizardButton),
            waitForObject(names.frWizardPlace_Mink_tas_500_WizardButton),
            waitForObject(names.frWizardPlace_Vidutinis_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Kietas_1000_WizardButton),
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

    clickButton(waitForObject(names.frWizardPlace_Mink_tieji_audiniai_WizardButton))
    
    validate_localization(
        objects=[

            waitForObject(names.frWizardPlace_KAIRYSIS_PEDALAS_DE_INYSIS_PEDALAS_WizardTitle),
            waitForObject(names.frWizardPlace_Garinti_Hemostaz_WizardButton),
            waitForObject(names.frWizardPlace_Navikas_Hemostaz_WizardButton),
            waitForObject(names.frWizardPlace_Pj_vis_Hemostaz_WizardButton),
           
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
    clickButton(waitForObject(names.frWizardPlace_Enukleacija_Ma_a_galia_WizardButton))

    validate_localization(
        objects=[

        waitForObject(names.frWizardPlace_Enukleacija_Hemostaz_WizardButton),
        waitForObject(names.frWizardPlace_Enukleacija_Ma_a_galia_WizardButton),
        waitForObject(names.frWizardPlace_PIRMYN_WizardApplyButton),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    clickButton(waitForObject(names.frWizardPlace_PIRMYN_WizardApplyButton))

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
    test.log("Left Side Parameter Strings in Standby Screen")   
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
    test.log("Right Side Parameter Strings in Standby Screen")  
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 60, 33, Qt.NoModifier, Qt.LeftButton)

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
    test.log("Left Side Parameter Strings in Ready Screen") 
  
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
    test.log("Right Side Parameter Strings in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 150, 41, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 25, 21, Qt.NoModifier, Qt.LeftButton)
  
    validate_localization(
        objects=[        
        
            waitForObjectExists(names.aivComboBoxPopup_Enukleacija_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ma_a_galia_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_dulk_s_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_dulk_s_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Smulk_s_inkst_akmenys_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_fragmentai_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_fragmentai_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimtakis_fragmentas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatos_enukleacija_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatos_enukleacija_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimtakio_dulk_s_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimo_p_sl_s_fragmentas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audini_i_garinimas_impulsinis_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audini_i_garinimas_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Naviko_abliacija_ekscizija_QModelIndex),       
            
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
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 34, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[        
        
            waitForObjectExists(names.aivComboBoxPopup_Enukleacija_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ma_a_galia_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_dulk_s_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_dulk_s_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Smulk_s_inkst_akmenys_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_fragmentai_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_fragmentai_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimtakis_fragmentas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatos_enukleacija_didel_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatos_enukleacija_ma_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimtakio_dulk_s_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_lapimo_p_sl_s_fragmentas_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audini_i_garinimas_impulsinis_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audini_i_garinimas_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Naviko_abliacija_ekscizija_QModelIndex),       
            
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
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 15, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAIP_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Inkstas_WizardButton))
    
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "PAGELBYKLĖ")
    test.compare(waitForObjectExists(names.apollo_WizardScreen_WizardScreen).visible, True)
    test.log("Assistant Screen Verification")
    clickButton(waitForObject(names.frWizardPlace_PIRMYN_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 27, Qt.NoModifier, Qt.LeftButton)

    test.compare(str(waitForObjectExists(names.apollo_aivComboBoxPopup_QTreeView).windowIconText), "")
    test.compare(waitForObjectExists(names.apollo_aivComboBoxPopup_QTreeView).visible, True)
    test.log("Presets Color Verification in Assistant Treatment Screen")
    
    validate_localization(
        objects=[

            waitForObjectExists(names.aivComboBoxPopup_Inkst_fragmentai_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_dulk_s_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 34, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[

            waitForObjectExists(names.aivComboBoxPopup_Inkst_fragmentai_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Inkst_dulk_s_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)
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
    test.log("Left Side Parameter Strings in Standby Screen")   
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
    test.log("Right Side Parameter Strings in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel))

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
    test.log("Left Side Parameter Strings in Ready Screen") 
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel))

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
    test.log("Right Side Parameter Strings in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 150, 41, Qt.NoModifier, Qt.LeftButton)  
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAIP_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))

    clickButton(waitForObject(names.frWizardPlace_lapimtakis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_PIRMYN_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 19, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_lapimtakis_fragmentas_QModelIndex_2),
           waitForObjectExists(names.aivComboBoxPopup_lapimtakio_dulk_s_QModelIndex),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 34, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_lapimtakis_fragmentas_QModelIndex_2),
           waitForObjectExists(names.aivComboBoxPopup_lapimtakio_dulk_s_QModelIndex),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    test.log("Right Side Presets Validation")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 25, 21, Qt.NoModifier, Qt.LeftButton)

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
    test.log("Left Side Parameter Strings in Standby Screen")   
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
    test.log("Right Side Parameter Strings in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel))
    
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
    test.log("Left Side Parameter Strings in Ready Screen") 
   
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
    test.log("Right Side Parameter Strings in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 150, 41, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAIP_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    doubleClick(waitForObject(names.frWizardPlace_lapimo_p_sl_WizardButton), 130, 82, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_PIRMYN_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 29, 36, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
          waitForObjectExists(names.aivComboBoxPopup_lapimo_p_sl_s_fragmentacija_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
             "Bladder Fragmentation"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 34, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
          waitForObjectExists(names.aivComboBoxPopup_lapimo_p_sl_s_fragmentacija_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
             "Bladder Fragmentation"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)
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
    test.log("Left Side Parameter Strings in Standby Screen")   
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
    test.log("Right Side Parameter Strings in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel))
    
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
    test.log("Left Side Parameter Strings in Ready Screen") 
   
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
    test.log("Right Side Parameter Strings in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 150, 41, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAIP_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Mink_tieji_audiniai_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Garinti_Hemostaz_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_PIRMYN_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 24, 29, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Garinti_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaz_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 34, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Garinti_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaz_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Garinti"), 164, 38, Qt.NoModifier, Qt.LeftButton)
    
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
    test.log("Left Side Parameter Strings in Standby Screen")   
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
    test.log("Right Side Parameter Strings in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel))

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
    test.log("Left Side Parameter Strings in Ready Screen") 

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
    test.log("Right Side Parameter Strings in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 150, 41, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAIP_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Mink_tieji_audiniai_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Navikas_Hemostaz_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_PIRMYN_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 24, 31, Qt.NoModifier, Qt.LeftButton)
   
    validate_localization(
        objects=[

            waitForObject(names.aivComboBoxPopup_Navikas_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 34, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[

            waitForObject(names.aivComboBoxPopup_Navikas_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)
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
    test.log("Left Side Parameter Strings in Standby Screen")   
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
    test.log("Right Side Parameter Strings in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel))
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
    test.log("Left Side Parameter Strings in Ready Screen") 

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
    test.log("Right Side Parameter Strings in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 150, 41, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAIP_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Mink_tieji_audiniai_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Pj_vis_Hemostaz_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_PIRMYN_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 18, 26, Qt.NoModifier, Qt.LeftButton)
   
    validate_localization(
        objects=[
           waitForObject(names.aivComboBoxPopup_Pj_vis_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 34, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObject(names.aivComboBoxPopup_Pj_vis_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)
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
    test.log("Left Side Parameter Strings in Standby Screen")   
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
    test.log("Right Side Parameter Strings in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel))
    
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
    test.log("Left Side Parameter Strings in Ready Screen") 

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
    test.log("Right Side Parameter Strings in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 150, 41, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAIP_QPushButton))
