# -*- coding: utf-8 -*-

import names
from squish import *
from common import *

def main():

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings() 
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 470, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Italiano (Italy)"), 98, 47, Qt.NoModifier, Qt.LeftButton)

    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_S_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
      
    validate_localization(
        objects=[

            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_TIPO_TRATTAMENTO_WizardTitle),
            waitForObject(names.frWizardPlace_Litotripsia_WizardButton),
            waitForObject(names.frWizardPlace_Tessuto_molle_WizardButton),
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

    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Rene_WizardButton))
      
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_POSIZIONE_WizardTitle),
            waitForObject(names.frWizardPlace_DIM_CALCOLO_MM_WizardTitle),
            waitForObject(names.frWizardPlace_DENSIT_CALCOLO_HU_WizardTitle),
            waitForObject(names.frWizardPlace_Rene_WizardButton),
            waitForObject(names.frWizardPlace_Uretere_WizardButton),
            waitForObject(names.frWizardPlace_Vescica_WizardButton),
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
    mouseClick(waitForObject(names.frWizardPlace_Title_QLabel), 242, 32, Qt.NoModifier, Qt.LeftButton)

    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Title_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "RECOMMENDED FIBER"
        ],
    )
    
    clickButton(waitForObject(names.frWizardPlace_Piccolo_6_WizardButton))
    
    validate_localization(
        objects=[

            waitForObject(names.frWizardPlace_Medio_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Grande_10_WizardButton),
            waitForObject(names.frWizardPlace_Sconosciuto_WizardButton),
            waitForObject(names.frWizardPlace_Morbido_500_WizardButton),
            waitForObject(names.frWizardPlace_Medio_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Duro_1000_WizardButton),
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

    clickButton(waitForObject(names.frWizardPlace_Tessuto_molle_WizardButton))
    
      
    validate_localization(
        objects=[

            waitForObject(names.frWizardPlace_PEDALE_SX_PEDALE_DX_WizardTitle),
            waitForObject(names.frWizardPlace_Vaporizza_Emostasi_WizardButton),
            waitForObject(names.frWizardPlace_Tumore_Emostasi_WizardButton),
            waitForObject(names.frWizardPlace_Incisione_Emostasi_WizardButton),
           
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
    clickButton(waitForObject(names.frWizardPlace_Enucleazione_Bassa_potenza_WizardButton))
  

    validate_localization(
        objects=[

        waitForObject(names.frWizardPlace_Enucleazione_Emostasi_WizardButton),
        waitForObject(names.frWizardPlace_Enucleazione_Bassa_potenza_WizardButton),
        waitForObject(names.frWizardPlace_AVANZA_WizardApplyButton),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    clickButton(waitForObject(names.frWizardPlace_AVANZA_WizardApplyButton))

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
    test.log("Right Side Parameter Strings in Standby Screen")
    
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 53, 61, Qt.NoModifier, Qt.LeftButton)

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
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 88, 29, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
           
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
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
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 25, 22, Qt.NoModifier, Qt.LeftButton)

    validate_localization(
        objects=[        
        
            waitForObjectExists(names.aivComboBoxPopup_Enucleazione_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Bassa_potenza_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Renella_alta_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Renella_bassa_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Popcorn_rene_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Frammento_rene_alto_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Frammento_rene_basso_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Uretere_frammento_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sabbia_uretere_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Frammento_vescica_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enucleazione_prostata_alta_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enucleazione_prostata_bassa_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporizzazione_tessuto_pulsato_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporizzazione_tessuto_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ablazione_escissione_tumore_QModelIndex),         
            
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
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 34, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 18, Qt.NoModifier, Qt.LeftButton)

    validate_localization(

        objects=[        
        
            waitForObjectExists(names.aivComboBoxPopup_Enucleazione_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Bassa_potenza_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Renella_alta_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Renella_bassa_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Popcorn_rene_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Frammento_rene_alto_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Frammento_rene_basso_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Uretere_frammento_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sabbia_uretere_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Frammento_vescica_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enucleazione_prostata_alta_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enucleazione_prostata_bassa_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporizzazione_tessuto_pulsato_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporizzazione_tessuto_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ablazione_escissione_tumore_QModelIndex),         
            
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

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_S_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Rene_WizardButton))

    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "ASSISTENTE")
    test.compare(waitForObjectExists(names.apollo_WizardScreen_WizardScreen).visible, True)
    test.compare(str(waitForObjectExists(names.apollo_WizardScreen_WizardScreen).windowIconText), "")
    test.log("Assistant Screen Verification")
    clickButton(waitForObject(names.frWizardPlace_AVANZA_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 26, 27, Qt.NoModifier, Qt.LeftButton)
   
    test.compare(waitForObjectExists(names.apollo_aivComboBoxPopup_QTreeView).visible, True)
    test.compare(str(waitForObjectExists(names.apollo_aivComboBoxPopup_QTreeView).windowIconText), "")
    test.log("Presets Color Verification in Assistant Treatment Screen")
    
    validate_localization(
        objects=[

            waitForObjectExists(names.aivComboBoxPopup_Frammento_rene_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Renella_QModelIndex)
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

            waitForObjectExists(names.aivComboBoxPopup_Frammento_rene_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Renella_QModelIndex)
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
    test.log("Right Side Parameter Strings in Standby Screen")  
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 53, 61, Qt.NoModifier, Qt.LeftButton)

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
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 88, 29, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
           
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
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
    clickButton(waitForObject(names.question_S_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Uretere_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZA_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 15, 28, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Uretere_frammento_QModelIndex_2),
           waitForObjectExists(names.aivComboBoxPopup_Sabbia_uretere_QModelIndex),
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
           waitForObjectExists(names.aivComboBoxPopup_Uretere_frammento_QModelIndex_2),
           waitForObjectExists(names.aivComboBoxPopup_Sabbia_uretere_QModelIndex),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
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
    test.log("Right Side Parameter Strings in Standby Screen") 
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 53, 61, Qt.NoModifier, Qt.LeftButton)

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
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 88, 29, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
           
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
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
    clickButton(waitForObject(names.question_S_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vescica_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZA_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 20, 17, Qt.NoModifier, Qt.LeftButton)
   
    validate_localization(
        objects=[

          waitForObjectExists(names.aivComboBoxPopup_Frammentazione_della_vescica_QModelIndex)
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
          waitForObjectExists(names.aivComboBoxPopup_Frammentazione_della_vescica_QModelIndex)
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
    test.log("Right Side Parameter Strings in Standby Screen")  
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 53, 61, Qt.NoModifier, Qt.LeftButton)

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
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 88, 29, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
           
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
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
    clickButton(waitForObject(names.question_S_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tessuto_molle_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporizza_Emostasi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZA_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 12, 28, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Vaporizza_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Emostasi_QModelIndex)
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
            waitForObjectExists(names.aivComboBoxPopup_Vaporizza_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Emostasi_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Vaporizza"), 48, 43, Qt.NoModifier, Qt.LeftButton)
   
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
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 53, 61, Qt.NoModifier, Qt.LeftButton)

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
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 88, 29, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
           
            waitForObjectExists(names.selectedCWModeWidget_lbPower_QLabel),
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
    clickButton(waitForObject(names.question_S_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tessuto_molle_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumore_Emostasi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZA_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 24, 29, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[

            waitForObject(names.aivComboBoxPopup_Tumore_QModelIndex)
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

            waitForObject(names.aivComboBoxPopup_Tumore_QModelIndex)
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
    test.log("Right Side Parameter Strings in Standby Screen") 
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 53, 61, Qt.NoModifier, Qt.LeftButton)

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
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 88, 29, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
           
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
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
    clickButton(waitForObject(names.question_S_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tessuto_molle_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Incisione_Emostasi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZA_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 33, 26, Qt.NoModifier, Qt.LeftButton)
   
    validate_localization(
        objects=[
           waitForObject(names.aivComboBoxPopup_Incisione_QModelIndex)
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
           waitForObject(names.aivComboBoxPopup_Incisione_QModelIndex)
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
    test.log("Right Side Parameter Strings in Standby Screen")   
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 53, 61, Qt.NoModifier, Qt.LeftButton)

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
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 88, 29, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
           
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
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
    clickButton(waitForObject(names.question_S_QPushButton_2))
