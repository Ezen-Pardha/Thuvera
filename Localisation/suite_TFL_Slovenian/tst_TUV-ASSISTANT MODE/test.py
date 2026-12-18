# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 99, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "slovenščina (Slovenia)"), 112, 33, Qt.NoModifier, Qt.LeftButton)
    
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_DA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 635, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_VRSTA_ZDRAVLJENJA_WizardTitle), 184, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_VRSTA_ZDRAVLJENJA_WizardTitle),
            waitForObject(names.frWizardPlace_Litotripsija_WizardButton),
            waitForObject(names.frWizardPlace_Mehko_tkivo_WizardButton),
            waitForObject(names.frWizardPlace_BENIGNA_HIPERPLAZIJA_PROSTATE_WizardButton)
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
    clickButton(waitForObject(names.frWizardPlace_Mehko_tkivo_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_BENIGNA_HIPERPLAZIJA_PROSTATE_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_LOKACIJA_WizardTitle),
            waitForObject(names.frWizardPlace_VELIKOST_KAMNA_MM_WizardTitle),
            waitForObject(names.frWizardPlace_GOSTOTA_KAMNA_HU_WizardTitle),
            waitForObject(names.frWizardPlace_Ledvice_WizardButton),
            waitForObject(names.frWizardPlace_Se_nica_WizardButton),
            waitForObject(names.frWizardPlace_Mehur_WizardButton)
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
    
    mouseClick(waitForObject(names.frWizardPlace_LOKACIJA_WizardTitle), 144, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_VELIKOST_KAMNA_MM_WizardTitle), 81, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_GOSTOTA_KAMNA_HU_WizardTitle), 111, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Ledvice_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_Title_QLabel), 238, 37, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Title_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "RECOMMENDED FIBER"
        ],
    )
    
    clickButton(waitForObject(names.frWizardPlace_Majhna_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Srednja_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Velika_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Neznana_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mehka_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Srednja_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Trda_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Se_nica_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mehur_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Majhna_6_WizardButton),
            waitForObject(names.frWizardPlace_Srednja_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Velika_10_WizardButton),
            waitForObject(names.frWizardPlace_Neznana_WizardButton),
            waitForObject(names.frWizardPlace_Mehka_500_WizardButton),
            waitForObject(names.frWizardPlace_Srednja_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Trda_1000_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_LOKACIJA_WizardTitle).text), "LOKACIJA")
    if str(waitForObjectExists(names.frWizardPlace_LOKACIJA_WizardTitle).text) == "LOKACIJA": 
        test.passes("Assistant Lithotripsy Screen verified")
    else: test.fail("Assistant Lithotripsy Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_Mehko_tkivo_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_LEVI_PEDAL_DESNI_PEDAL_WizardTitle), 121, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_LEVI_PEDAL_DESNI_PEDAL_WizardTitle), 361, 13, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Vaporizacija_Hemostaza_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumor_Hemostaza_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Rez_Hemostaza_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporizacija_Hemostaza_WizardButton))  
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_LEVI_PEDAL_DESNI_PEDAL_WizardTitle),
            waitForObject(names.frWizardPlace_LEVI_PEDAL_DESNI_PEDAL_WizardTitle),
            waitForObject(names.frWizardPlace_Vaporizacija_Hemostaza_WizardButton),
            waitForObject(names.frWizardPlace_Tumor_Hemostaza_WizardButton),
            waitForObject(names.frWizardPlace_Rez_Hemostaza_WizardButton),
            waitForObject(names.frWizardPlace_Vaporizacija_Hemostaza_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_Vaporizacija_Hemostaza_WizardButton).text), "Vaporizacija|Hemostaza")
    if str(waitForObjectExists(names.frWizardPlace_Vaporizacija_Hemostaza_WizardButton).text) == "Vaporizacija|Hemostaza": 
        test.passes("Assistant Soft Tissue Screen verified")
    else: test.fail("Assistant Soft Tissue Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_BENIGNA_HIPERPLAZIJA_PROSTATE_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukleacija_Hemostaza_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukleacija_Nizka_mo_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Enukleacija_Hemostaza_WizardButton),
            waitForObject(names.frWizardPlace_Enukleacija_Nizka_mo_WizardButton),
            waitForObject(names.frWizardPlace_NAPREJ_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    test.compare(str(waitForObjectExists(names.frWizardPlace_Enukleacija_Nizka_mo_WizardButton).text), "Enukleacija|Nizka moč")
    if str(waitForObjectExists(names.frWizardPlace_Enukleacija_Nizka_mo_WizardButton).text) == "Enukleacija|Nizka moč": 
        test.passes("Assistant BPH Screen verified")
    else: test.fail("Assistant BPH Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_NAPREJ_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 52, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.apollo_lbHeader_QLabel), 24, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 39, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 137, 37, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget), 457, 469, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 179, 44, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 119, 28, Qt.NoModifier, Qt.LeftButton)
    
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Standby Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 179, 44, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Ready Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 119, 28, Qt.NoModifier, Qt.LeftButton)
       
    validate_aiming_beam_label()
    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel), 47, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Enukleacija"), 225, 52, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Enukleacija_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nizka_mo_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ledvi_ni_pesek_visoka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ledvi_ni_pesek_nizka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ledvi_ni_kamni_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Drobci_ledvi_nih_kamnov_visoka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Drobci_ledvi_nih_kamnov_nizka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Se_nica_fragmentacija_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Se_ni_pesek_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Drobci_se_nih_kamnov_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enukleacija_prostate_visoka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enukleacija_prostate_nizka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporizacija_tkiva_pulzno_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporizacija_tkiva_neprekinjeno_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ablacija_ekscizija_tumorja_QModelIndex),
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
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enukleacija_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enukleacija_QModelIndex).text, "Enukleacija")
    if (waitForObjectExists(names.aivComboBoxPopup_Enukleacija_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Enukleacija_QModelIndex).text) == "Enukleacija"): 
        test.passes("BPH Adv Screen verified")
    else: test.fail("BPH Adv Screen verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 25, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 27, 28, Qt.NoModifier, Qt.LeftButton)

    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Enukleacija_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nizka_mo_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ledvi_ni_pesek_visoka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ledvi_ni_pesek_nizka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ledvi_ni_kamni_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Drobci_ledvi_nih_kamnov_visoka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Drobci_ledvi_nih_kamnov_nizka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Se_nica_fragmentacija_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Se_ni_pesek_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Drobci_se_nih_kamnov_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enukleacija_prostate_visoka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enukleacija_prostate_nizka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporizacija_tkiva_pulzno_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporizacija_tkiva_neprekinjeno_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ablacija_ekscizija_tumorja_QModelIndex),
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
    mouseClick(waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin), 289, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_DA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ledvice_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_NAPREJ_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Drobci_ledvi_nih_kamnov_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ledvi_ni_pesek_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )
    test.log("Left Side Presets Validation")
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Drobci_ledvi_nih_kamnov_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Drobci_ledvi_nih_kamnov_QModelIndex).text, "Drobci ledvičnih kamnov")
    if (waitForObjectExists(names.aivComboBoxPopup_Drobci_ledvi_nih_kamnov_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Drobci_ledvi_nih_kamnov_QModelIndex).text) == "Drobci ledvičnih kamnov"): 
        test.passes("Lithotripsy Kidney Adv Screen Verified")
    else: test.fail("Lithotripsy Kidney Adv Screen Verification failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 26, 22, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Drobci_ledvi_nih_kamnov_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ledvi_ni_pesek_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 22, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Standby Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 179, 44, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Ready Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 119, 28, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_DA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Se_nica_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_NAPREJ_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 28, 32, Qt.NoModifier, Qt.LeftButton)      
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Se_nica_fragmentacija_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_Se_ni_pesek_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    test.log("Left Side Presets Validation")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Se_nica_fragmentacija_QModelIndex_2).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Se_nica_fragmentacija_QModelIndex_2).text, "Sečnica fragmentacija")
    if (waitForObjectExists(names.aivComboBoxPopup_Se_nica_fragmentacija_QModelIndex_2).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Se_nica_fragmentacija_QModelIndex_2).text) == "Sečnica fragmentacija"): 
        test.passes("Lithotripsy Ureter Adv Screen Verified")
    else: test.fail("Lithotripsy Ureter Adv Screen Verification Failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 26, 22, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Se_nica_fragmentacija_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_Se_ni_pesek_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 33, 29, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Standby Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 179, 44, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Ready Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 119, 28, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_DA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mehur_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_NAPREJ_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox), 396, 19, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Fragmentacija_mehurja_QModelIndex) 
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    test.log("Left Side Presets Validation")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmentacija_mehurja_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmentacija_mehurja_QModelIndex).text, "Fragmentacija mehurja")
    if (waitForObjectExists(names.aivComboBoxPopup_Fragmentacija_mehurja_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Fragmentacija_mehurja_QModelIndex).text) == "Fragmentacija mehurja"): 
        test.passes("Lithotripsy Bladder Adv screen verified")
    else: test.fail("Lithotripsy Bladder Adv screen screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 26, 22, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Fragmentacija_mehurja_QModelIndex) 
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 18, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Standby Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 179, 44, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Ready Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 119, 28, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_DA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Mehko_tkivo_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporizacija_Hemostaza_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_NAPREJ_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 30, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Vaporizacija_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaza_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )
    test.log("Left Side Presets Validation")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporizacija_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporizacija_QModelIndex).text, "Vaporizacija")
    if (waitForObjectExists(names.aivComboBoxPopup_Vaporizacija_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Vaporizacija_QModelIndex).text) == "Vaporizacija"): 
        test.passes("Soft Tissue Vaporize Adv verified")
    else: test.fail("Soft Tissue Vaporize Adv verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 26, 22, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Vaporizacija_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaza_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Vaporizacija"), 152, 27, Qt.NoModifier, Qt.LeftButton)

    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObjectExists(names.apollo_lbHeader_QLabel),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Standby Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.centralWidget_lbHeader_QLabel),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 179, 44, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedCWModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            
            "POWER (W)",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Left Side Parameters String Validation in Ready Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.selectedCWModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "POWER (W)",
            "CW",
            "READY",
            "STANDBY"
        ],
    )
    test.log("Right Side Parameters String Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 119, 28, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_DA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Mehko_tkivo_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumor_Hemostaza_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_NAPREJ_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Tumor_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    test.log("Left Side Presets Validation")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Tumor_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Tumor_QModelIndex).text, "Tumor")
    if (waitForObjectExists(names.aivComboBoxPopup_Tumor_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Tumor_QModelIndex).text) == "Tumor"): 
        test.passes("Soft Tissue Tumor Adv Screen Verified")
    else: test.fail("Soft Tissue Tumor Adv Screen Verification Failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 26, 22, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Tumor_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 11, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Standby Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 179, 44, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Ready Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 119, 28, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_DA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Mehko_tkivo_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Rez_Hemostaza_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_NAPREJ_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 28, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Rez_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    test.log("Left Side Presets Validation")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Rez_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Rez_QModelIndex).text, "Rez")
    if (waitForObjectExists(names.aivComboBoxPopup_Rez_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Rez_QModelIndex).text) == "Rez"): 
        test.passes("Soft Tissue Incision Adv Screen Verified")
    else: test.fail("Soft Tissue Incision Adv Screen Verification Failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 26, 22, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Rez_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    test.log("Right Side Presets Validation")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 8, 32, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Standby Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_4),
            waitForObjectExists(names.centralWidget_lbHeader_QLabel_5),
            waitForObjectExists(names.centralWidget_lbPower_QLabel_2),
            waitForObjectExists(names.centralWidget_lbDualPulse_QLabel_2),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObjectExists(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObjectExists(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Standby Screen")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 179, 44, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(
        objects=[
    
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObjectExists(names.centralWidget_lbPower_QLabel),
            waitForObjectExists(names.centralWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Left Side Parameters String Validation in Ready Screen")
    validate_localization(
        objects=[
            waitForObjectExists(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObjectExists(names.selectedPulseModeWidget_lbPower_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbPulseWidth_QLabel),
            waitForObjectExists(names.selectedPulseModeWidget_lbModeName_QLabel_2),
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.stateSwitch_lbStandby_QLabel)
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
    test.log("Right Side Parameters String Validation in Ready Screen")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 119, 28, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_DA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ledvice_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_NAPREJ_WizardApplyButton))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    mouseClick(waitForObject(names.apollo_TextLabel_QLabel), 219, 59, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Želite zapreti način pomočnika?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Želite zapreti način pomočnika?": 
        test.passes("Želite zapreti način pomočnika? popup verified")
    else: test.fail("Želite zapreti način pomočnika? popup verification failed")
    validate_localization(
        objects=[
           waitForObjectExists(names.apollo_TextLabel_QLabel),
           waitForObjectExists(names.apollo_DA_QPushButton),
           waitForObjectExists(names.apollo_NE_QPushButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Exit Assistant mode?",
            "YES",
            "NO"
        ],
    )
    
    clickButton(waitForObject(names.apollo_DA_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Želite potrditi zapiranje?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Želite potrditi zapiranje?": 
        test.passes("Želite potrditi zapiranje? popup is verified")
    else: test.fail("Želite potrditi zapiranje? popup verification failed")
    clickButton(waitForObject(names.question_DA_QPushButton))
    
