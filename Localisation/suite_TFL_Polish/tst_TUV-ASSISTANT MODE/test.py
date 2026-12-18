# -*- coding: utf-8 -*-

import names
from squish import *
from common import *

def main():

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings() 
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 467, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Polski (Poland)"), 127, 20, Qt.NoModifier, Qt.LeftButton)
    
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAK_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    
    validate_localization(
        objects=[

            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_RODZAJ_LECZENIA_WizardTitle),
            waitForObject(names.frWizardPlace_Litotrypsja_WizardButton),
            waitForObject(names.frWizardPlace_Tkanki_mi_kkie_WizardButton),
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

    clickButton(waitForObject(names.frWizardPlace_Litotrypsja_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Nerka_WizardButton))

    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_LOKALIZACJA_WizardTitle),
            waitForObject(names.frWizardPlace_Nerka_WizardButton),
            waitForObject(names.frWizardPlace_Moczow_d_WizardButton),
            waitForObject(names.frWizardPlace_P_cherz_WizardButton),
            waitForObject(names.frWizardPlace_ROZMIAR_KAMIENIA_MM_WizardTitle),
            waitForObject(names.frWizardPlace_G_STO_KAMIENIA_HU_WizardTitle),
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
    
    clickButton(waitForObject(names.frWizardPlace_Ma_y_6_WizardButton))
    
    validate_localization(
        objects=[

            waitForObject(names.frWizardPlace_Ma_y_6_WizardButton),
            waitForObject(names.frWizardPlace_redni_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Du_y_10_WizardButton),
            waitForObject(names.frWizardPlace_Nieznany_WizardButton),
            waitForObject(names.frWizardPlace_Mi_kki_500_WizardButton),
            waitForObject(names.frWizardPlace_redni_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Twardy_1000_WizardButton),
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

    clickButton(waitForObject(names.frWizardPlace_Tkanki_mi_kkie_WizardButton))
    
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_LEWY_PEDA_PRAWY_PEDA_WizardTitle),
            waitForObject(names.frWizardPlace_Waporyzacja_Hemostaza_WizardButton),
            waitForObject(names.frWizardPlace_Guz_Hemostaza_WizardButton),
            waitForObject(names.frWizardPlace_Naci_cie_Hemostaza_WizardButton),
            waitForObject(names.frWizardPlace_Tkanki_mi_kkie_WizardButton),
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
    clickButton(waitForObject(names.frWizardPlace_Enukleacja_Niska_moc_WizardButton))

    validate_localization(
        objects=[

        waitForObject(names.frWizardPlace_Enukleacja_Hemostaza_WizardButton),
        waitForObject(names.frWizardPlace_Enukleacja_Niska_moc_WizardButton),
        waitForObject(names.frWizardPlace_DALEJ_WizardApplyButton),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    clickButton(waitForObject(names.frWizardPlace_DALEJ_WizardApplyButton))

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
    
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 60, 23, Qt.NoModifier, Qt.LeftButton)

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
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 171, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 25, 21, Qt.NoModifier, Qt.LeftButton)
  
    validate_localization(
        objects=[        
        
            waitForObjectExists(names.aivComboBoxPopup_Enukleacja_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Niska_moc_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Piasek_w_nerkach_wysoki_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Piasek_w_nerkach_niski_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Drobne_kamienie_nerkowe_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragment_nerki_wysoki_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragment_nerki_niski_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Moczow_d_fragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Piasek_w_moczowodzie_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragment_p_cherza_moczowego_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enukleacja_prostaty_wysoki_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enukleacja_prostaty_niski_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Waporyzacja_tkanki_pulsacyjny_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Waporyzacja_tkanki_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ablacja_wyci_cie_guza_QModelIndex),      
            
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
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 31, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 20, 21, Qt.NoModifier, Qt.LeftButton)

    validate_localization(
        objects=[        
        
            waitForObjectExists(names.aivComboBoxPopup_Enukleacja_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Niska_moc_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Piasek_w_nerkach_wysoki_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Piasek_w_nerkach_niski_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Drobne_kamienie_nerkowe_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragment_nerki_wysoki_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragment_nerki_niski_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Moczow_d_fragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Piasek_w_moczowodzie_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragment_p_cherza_moczowego_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enukleacja_prostaty_wysoki_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enukleacja_prostaty_niski_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Waporyzacja_tkanki_pulsacyjny_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Waporyzacja_tkanki_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ablacja_wyci_cie_guza_QModelIndex),      
            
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
    clickButton(waitForObject(names.question_TAK_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotrypsja_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Nerka_WizardButton))
    
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "ASYSTENT")
    test.compare(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).visible, True)
    test.compare(waitForObjectExists(names.apollo_WizardScreen_WizardScreen).visible, True)
    test.compare(str(waitForObjectExists(names.apollo_WizardScreen_WizardScreen).windowIconText), "")
    test.log("Assistant Screen Verification")
    
    clickButton(waitForObject(names.frWizardPlace_DALEJ_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 21, 30, Qt.NoModifier, Qt.LeftButton)

    test.compare(str(waitForObjectExists(names.apollo_aivComboBoxPopup_QTreeView).windowIconText), "")
    test.compare(waitForObjectExists(names.apollo_aivComboBoxPopup_QTreeView).visible, True)
    test.log("Presets Color Verification in Assistant Treatment Screen")
    
    validate_localization(
        objects=[

            waitForObjectExists(names.aivComboBoxPopup_Fragment_nerki_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Piasek_w_nerkach_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 15, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 32, 26, Qt.NoModifier, Qt.LeftButton)

    validate_localization(
        objects=[

            waitForObjectExists(names.aivComboBoxPopup_Fragment_nerki_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Piasek_w_nerkach_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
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
    
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 60, 23, Qt.NoModifier, Qt.LeftButton)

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
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 171, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAK_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotrypsja_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Moczow_d_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_DALEJ_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Moczow_d_fragment_QModelIndex_2),
           waitForObjectExists(names.aivComboBoxPopup_Piasek_w_moczowodzie_QModelIndex),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 15, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 32, 26, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Moczow_d_fragment_QModelIndex_2),
           waitForObjectExists(names.aivComboBoxPopup_Piasek_w_moczowodzie_QModelIndex),
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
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
    
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 60, 23, Qt.NoModifier, Qt.LeftButton)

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
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 171, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAK_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotrypsja_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_P_cherz_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_DALEJ_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 29, 36, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
            
          waitForObjectExists(names.aivComboBoxPopup_Fragmentacja_p_cherza_moczowego_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
             "Bladder Fragmentation"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 15, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 32, 26, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            
          waitForObjectExists(names.aivComboBoxPopup_Fragmentacja_p_cherza_moczowego_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
             "Bladder Fragmentation"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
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
    
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 60, 23, Qt.NoModifier, Qt.LeftButton)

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
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 171, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAK_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tkanki_mi_kkie_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Waporyzacja_Hemostaza_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_DALEJ_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 24, 29, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[

            waitForObjectExists(names.aivComboBoxPopup_Waporyzacja_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaza_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 15, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 32, 26, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[

            waitForObjectExists(names.aivComboBoxPopup_Waporyzacja_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaza_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Waporyzacja"), 115, 23, Qt.NoModifier, Qt.LeftButton)
    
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
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 60, 23, Qt.NoModifier, Qt.LeftButton)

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
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 171, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAK_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tkanki_mi_kkie_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Guz_Hemostaza_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_DALEJ_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 24, 31, Qt.NoModifier, Qt.LeftButton)
   
    validate_localization(
        objects=[

            waitForObject(names.aivComboBoxPopup_Guz_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 15, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 32, 26, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[

            waitForObject(names.aivComboBoxPopup_Guz_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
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
    
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 60, 23, Qt.NoModifier, Qt.LeftButton)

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
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 171, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAK_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tkanki_mi_kkie_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Naci_cie_Hemostaza_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_DALEJ_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 18, 26, Qt.NoModifier, Qt.LeftButton)
   
    validate_localization(
        objects=[

           waitForObject(names.aivComboBoxPopup_Naci_cie_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    test.log("Left Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 15, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 32, 26, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[

           waitForObject(names.aivComboBoxPopup_Naci_cie_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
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
    
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 60, 23, Qt.NoModifier, Qt.LeftButton)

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
    test.log("Right Side Parameter Strings Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 171, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_TAK_QPushButton))
