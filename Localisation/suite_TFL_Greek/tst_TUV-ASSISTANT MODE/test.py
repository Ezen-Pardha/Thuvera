# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 235, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Ελληνικά (Greece)"), 180, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 635, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_2), 184, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_WizardButton_3))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_4))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_5))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_3))
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_3), 116, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_4), 162, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_HU_WizardTitle), 100, 9, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_WizardButton_6))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_7))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_8))
    clickButton(waitForObject(names.frWizardPlace_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_9))
    clickButton(waitForObject(names.frWizardPlace_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_10))
    mouseClick(waitForObject(names.frWizardPlace_Title_QLabel), 238, 37, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_WizardTitle_2),
            waitForObject(names.frWizardPlace_WizardButton_3),
            waitForObject(names.frWizardPlace_WizardButton_4),
            waitForObject(names.frWizardPlace_WizardButton_5),
            waitForObject(names.frWizardPlace_WizardTitle_3),
            waitForObject(names.frWizardPlace_WizardTitle_4),
            waitForObject(names.frWizardPlace_HU_WizardTitle),
            waitForObject(names.frWizardPlace_WizardButton_6),
            waitForObject(names.frWizardPlace_WizardButton_7),
            waitForObject(names.frWizardPlace_WizardButton_8),
            waitForObject(names.frWizardPlace_6_WizardButton),
            waitForObject(names.frWizardPlace_6_10_WizardButton),
            waitForObject(names.frWizardPlace_10_WizardButton),
            waitForObject(names.frWizardPlace_WizardButton_9),
            waitForObject(names.frWizardPlace_500_WizardButton),
            waitForObject(names.frWizardPlace_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_1000_WizardButton),
            waitForObject(names.frWizardPlace_WizardButton_10),
            waitForObject(names.frWizardPlace_Title_QLabel),
            waitForObject(names.frWizardPlace_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ASSISTANT",
            "TREATMENT TYPE",
            "Lithotripsy",
            "Soft Tissue",
            "BPH",
            "LOCATION",
            "STONE SIZE (MM)",
            "STONE DENSITY (HU)",
            "Kidney",
            "Ureter",
            "Bladder",
            "Small",
            "Medium",
            "Large",
            "Unknown",
            "Soft",
            "Medium",
            "Hard",
            "Unknown",
            "RECOMMENDED FIBER",
            "ADVANCE"
        ],
    )
    test.compare(str(waitForObjectExists(names.frWizardPlace_WizardTitle_3).text), "ΘΕΣΗ")
    if str(waitForObjectExists(names.frWizardPlace_WizardTitle_3).text) == "ΘΕΣΗ": 
        test.passes("Assistant Lithotripsy Screen verified")
    else: test.fail("Assistant Lithotripsy Screen verification failed")
    
    clickButton(waitForObject(names.frWizardPlace_WizardButton_4))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 632, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_2), 182, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_5), 129, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_5), 383, 13, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_WizardButton_11))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_11))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_12))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_12))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_13))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_13))
    mouseClick(waitForObject(names.frWizardPlace_Title_QLabel), 129, 41, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_WizardButton_4),
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_WizardTitle_2),
            waitForObject(names.frWizardPlace_WizardTitle_5),
            waitForObject(names.frWizardPlace_WizardTitle_5),
            waitForObject(names.frWizardPlace_WizardButton_11),
            waitForObject(names.frWizardPlace_WizardButton_11),
            waitForObject(names.frWizardPlace_WizardButton_12),
            waitForObject(names.frWizardPlace_WizardButton_12),
            waitForObject(names.frWizardPlace_WizardButton_13),
            waitForObject(names.frWizardPlace_WizardButton_13),
            waitForObject(names.frWizardPlace_Title_QLabel),
            waitForObject(names.frWizardPlace_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Soft Tissue",
            "ASSISTANT",
            "TREATMENT TYPE",
            "LEFT PEDAL",
            "RIGHT PEDAL",
            "Vaporize",
            "Hemostasis",
            "Tumor",
            "Hemostasis",
            "Incision",
            "Hemostasis",
            "RECOMMENDED FIBER",
            "ADVANCE"
        ],
    )
    test.compare(str(waitForObjectExists(names.frWizardPlace_WizardButton_11).text), "Εξάχνωση|Αιμόσταση")
    if str(waitForObjectExists(names.frWizardPlace_WizardButton_11).text) == "Εξάχνωση|Αιμόσταση": 
        test.passes("Assistant Soft Tissue Screen verified")
    else: test.fail("Assistant Soft Tissue Screen verification failed")
    
    clickButton(waitForObject(names.frWizardPlace_WizardButton_5))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 665, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_2), 166, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_5), 152, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_5), 380, 9, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_WizardButton_14))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_14))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_15))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_15))
    mouseClick(waitForObject(names.frWizardPlace_Title_QLabel), 107, 27, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_WizardButton_5),
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_WizardTitle_2),
            waitForObject(names.frWizardPlace_WizardTitle_5),
            waitForObject(names.frWizardPlace_WizardTitle_5),
            waitForObject(names.frWizardPlace_WizardButton_14),
            waitForObject(names.frWizardPlace_WizardButton_14),
            waitForObject(names.frWizardPlace_WizardButton_15),
            waitForObject(names.frWizardPlace_WizardButton_15),
            waitForObject(names.frWizardPlace_Title_QLabel),
            waitForObject(names.frWizardPlace_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "BPH",
            "ASSISTANT",
            "TREATMENT TYPE",
            "LEFT PEDAL",
            "RIGHT PEDAL",
            "Enucleation",
            "Hemostasis",
            "Enucleation",
            "Low Power",
            "RECOMMENDED FIBER",
            "ADVANCE"
        ],
    )
    test.compare(str(waitForObjectExists(names.frWizardPlace_WizardButton_15).text), "Εκπυρήνιση|Χαμηλή ισχύς")
    if str(waitForObjectExists(names.frWizardPlace_WizardButton_15).text) == "Εκπυρήνιση|Χαμηλή ισχύς": 
        test.passes("Assistant BPH Screen verified")
    else: test.fail("Assistant BPH Screen verification failed")
    
    clickButton(waitForObject(names.frWizardPlace_WizardButton_3))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_6))
    clickButton(waitForObject(names.frWizardPlace_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 42, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.apollo_lbHeader_QLabel), 37, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 30, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 106, 34, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 39, 40, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_15),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_16),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_3),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_23),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_4),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_5),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_6),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_7),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_8),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_9),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_10),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_11),
            waitForObjectExists(names.aivComboBoxPopup_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_12)
            
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Kidney Fragment",
            "Kidney Dust",
            "Kidney Popcorn",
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
    test.log("Assistant Lithotripsy kidney screen left pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 31, 26, Qt.NoModifier, Qt.LeftButton)    
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_4), 39, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_5), 42, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 24, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 94, 31, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton_2))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 39, 25, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel_4),
            waitForObject(names.centralWidget_lbHeader_QLabel_5),
            waitForObject(names.centralWidget_lbPower_QLabel_2),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObject(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_15),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_16),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_3)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Kidney Fragment",
            "Kidney Dust",
            "Kidney Popcorn"
        ],
    )
    test.log("Assistant Lithotripsy kidney screen right pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 36, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 168, 53, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    validate_localization(
        objects=[
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        
        expected_strings=[
            "STANDBY",
            "READY"
        ]
    )
    test.log("Assistant Lithotripsy kidney standby mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 147, 48, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel), 131, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel), 136, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget), 118, 198, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 124, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel), 40, 77, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2), 130, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2), 95, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 96, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 86, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2), 63, 70, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel),
            waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel),
            waitForObject(names.frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel),
            waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObject(names.centralWidget_lbPower_QLabel_2),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2)
        ],
        screen_name="ASSISTANT MODE",
        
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
    test.log("Assistant Lithotripsy kidney ready mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 104, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_15).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_15).text, "Τμήμα λίθου νεφρού")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_15).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_15).text) == "Τμήμα λίθου νεφρού"): 
        test.passes("Lithotripsy Kidney Adv Screen verified")
    else: test.fail("Lithotripsy Kidney Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))

    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_3))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_7))
    clickButton(waitForObject(names.frWizardPlace_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 19, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.apollo_lbHeader_QLabel), 90, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 57, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 83, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 27, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_17),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_7)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    test.log("Assistant Lithotripsy ureter screen left pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 13, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_4), 34, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_5), 39, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 29, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 134, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton_2))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 21, 24, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel_4),
            waitForObject(names.centralWidget_lbHeader_QLabel_5),
            waitForObject(names.centralWidget_lbPower_QLabel_2),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObject(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_17),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_7)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    test.log("Assistant Lithotripsy ureter screen right pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 28, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 179, 45, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    validate_localization(
        objects=[
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        
        expected_strings=[
            "STANDBY",
            "READY"
        ]
    )
    test.log("Assistant Lithotripsy ureter standby mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 71, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel), 110, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel), 101, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 138, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 116, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel), 35, 79, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2), 107, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2), 139, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 111, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 143, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2), 31, 70, Qt.NoModifier, Qt.LeftButton)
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
        screen_name="ASSISTANT MODE",
        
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
    test.log("Assistant Lithotripsy ureter ready mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 199, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 28, 32, Qt.NoModifier, Qt.LeftButton) 
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_17).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_17).text, "Ουρητήρας Θραύσμα λίθου")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_17).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_17).text) == "Ουρητήρας Θραύσμα λίθου"): 
        test.passes("Lithotripsy Ureter Adv Screen verified")
    else: test.fail("Lithotripsy Ureter Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 46, 21, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_3))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_8))
    clickButton(waitForObject(names.frWizardPlace_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 54, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget), 25, 159, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 53, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 84, 34, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 37, 27, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_18),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_24)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Bladder Fragmentation",
            "Bladder Fragmentation"
        ],
    )
    test.log("Assistant Lithotripsy bladder screen left pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 46, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_4), 60, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget_2), 84, 158, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 50, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 103, 27, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton_2))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 20, 27, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel_4),
            waitForObject(names.centralWidget_lbHeader_QLabel_5),
            waitForObject(names.centralWidget_lbPower_QLabel_2),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObject(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_18),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_24)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Bladder Fragmentation",
            "Bladder Fragmentation"
        ],
    )
    test.log("Assistant Lithotripsy bladder screen right pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 18, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 145, 44, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    validate_localization(
        objects=[
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        
        expected_strings=[
            "STANDBY",
            "READY"
        ]
    )
    test.log("Assistant Lithotripsy bladder standby mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 127, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel), 97, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel), 90, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 87, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 97, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel), 54, 77, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2), 106, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2), 126, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 110, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 107, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2), 26, 80, Qt.NoModifier, Qt.LeftButton)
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
        screen_name="ASSISTANT MODE",
        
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
    test.log("Assistant Lithotripsy bladder ready mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 137, 48, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 33, 29, Qt.NoModifier, Qt.LeftButton)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_18).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_18).text, "Κατακερματισμός της ουροδόχου κύστης")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_18).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_18).text) == "Κατακερματισμός της ουροδόχου κύστης"): 
        test.passes("Lithotripsy Bladder Adv Screen verified")
    else: test.fail("Lithotripsy Bladder Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_4))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_11))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.apollo_lbHeader_QLabel), 65, 5, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 17, 27, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_19),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_22)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "POWER (W)",
            "PULSED",
            "CW",
            "Vaporize",
            "Hemostasis"
        ],
    )
    test.log("Assistant Soft Tissue Vaporize screen left pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 25, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_5), 74, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 107, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 61, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 150, 30, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton_2))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 43, 16, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel_5),
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObject(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_19),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_22)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Vaporize",
            "Hemostasis"
        ],
    )
    test.log("Assistant Soft Tissue Vaporize screen right pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 44, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 166, 47, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    validate_localization(
        objects=[
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        
        expected_strings=[
            "STANDBY",
            "READY"
        ]
    )
    test.log("Assistant Soft Tissue Vaporize standby mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 134, 44, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 138, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedCWModeWidget_lbModeName_QLabel), 67, 75, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2), 153, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2), 136, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 110, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 107, 316, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2), 29, 73, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.stateSwitch_lbReady_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.selectedCWModeWidget_lbModeName_QLabel),
            waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2),
            waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2),
            waitForObject(names.centralWidget_lbPower_QLabel_2),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2)
        ],
        screen_name="ASSISTANT MODE",
        
        expected_strings=[
            "READY",
            "POWER (W)",
            "CW",
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED"
        ]
    )
    validate_aiming_beam_label()
    test.log("Assistant Soft Tissue Vaporize ready mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 134, 40, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 30, Qt.NoModifier, Qt.LeftButton)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_19).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_19).text, "Εξάχνωση")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_19).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_19).text) == "Εξάχνωση"): 
        test.passes("Soft Tissue Vaporize Adv Screen verified")
    else: test.fail("Soft Tissue Vaporize Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_4))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_12))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 52, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.apollo_lbHeader_QLabel), 58, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 47, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 117, 34, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 43, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_20),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_22)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Tumor",
            "Hemostasis"
        ],
    )
    test.log("Assistant Soft Tissue Tumor screen left pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 27, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_4), 30, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_5), 38, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 29, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 108, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton_2))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 12, 44, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel_4),
            waitForObject(names.centralWidget_lbHeader_QLabel_5),
            waitForObject(names.centralWidget_lbPower_QLabel_2),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObject(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_20),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_22)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Tumor",
            "Hemostasis"
        ],
    )
    test.log("Assistant Soft Tissue Tumor screen right pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 17, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 161, 32, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    validate_localization(
        objects=[
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        
        expected_strings=[
            "STANDBY",
            "READY"
        ]
    )
    test.log("Assistant Soft Tissue Tumor standby mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 130, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel), 105, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel), 127, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 110, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 124, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel), 41, 63, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2), 138, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2), 85, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 99, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 112, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2), 42, 67, Qt.NoModifier, Qt.LeftButton)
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
        screen_name="ASSISTANT MODE",
        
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
    test.log("Assistant Soft Tissue Tumor ready mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 139, 51, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 35, 35, Qt.NoModifier, Qt.LeftButton)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_20).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_20).text, "Όγκος")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_20).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_20).text) == "Όγκος"): 
        test.passes("Soft Tissue Tumor Adv Screen verified")
    else: test.fail("Soft Tissue Tumor Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_4))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_13))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 46, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.apollo_lbHeader_QLabel), 84, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 59, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 148, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 8, 23, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_21),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_22)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Incision",
            "Hemostasis"
        ],
    )
    test.log("Assistant Soft Tissue Incision screen left pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 11, 28, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_4, 43555), 48, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_5), 73, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 49, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 133, 30, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton_2))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 23, 36, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel_4),
            waitForObject(names.centralWidget_lbHeader_QLabel_5),
            waitForObject(names.centralWidget_lbPower_QLabel_2),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObject(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_21),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_22)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Incision",
            "Hemostasis"
        ],
    )
    test.log("Assistant Soft Tissue Incision screen right pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 32, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 113, 50, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    validate_localization(
        objects=[
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        
        expected_strings=[
            "STANDBY",
            "READY"
        ]
    )
    test.log("Assistant Soft Tissue Incision standby mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 159, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel), 164, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel), 123, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 111, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 87, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel), 33, 63, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2), 112, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2), 146, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 115, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 106, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2), 32, 62, Qt.NoModifier, Qt.LeftButton)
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
        screen_name="ASSISTANT MODE",
        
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
    test.log("Assistant Soft Tissue Incision ready mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 141, 63, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 15, 31, Qt.NoModifier, Qt.LeftButton)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_21).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_21).text, "Τομή")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_21).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_21).text) == "Τομή"): 
        test.passes("Soft Tissue Incision Adv Screen verified")
    else: test.fail("Soft Tissue Incision Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 14, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_5))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_14))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 50, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.apollo_lbHeader_QLabel), 51, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 63, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 85, 34, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 37, 27, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_22)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Enucleation",
            "Hemostasis"
        ],
    )
    test.log("Assistant BPH Enucleation hemostasis screen left pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 47, 44, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_4), 29, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_5), 76, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 34, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 141, 37, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton_2))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 11, 33, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel_4),
            waitForObject(names.centralWidget_lbHeader_QLabel_5),
            waitForObject(names.centralWidget_lbPower_QLabel_2),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObject(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_22)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Enucleation",
            "Hemostasis"
        ],
    )
    test.log("Assistant BPH Enucleation hemostasis screen right pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 34, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 166, 36, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    validate_localization(
        objects=[
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        
        expected_strings=[
            "STANDBY",
            "READY"
        ]
    )
    test.log("Assistant BPH Enucleation hemostasis standby mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 186, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel), 121, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel), 135, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 168, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 133, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel), 41, 68, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2), 119, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2), 112, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 95, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 110, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2), 16, 73, Qt.NoModifier, Qt.LeftButton)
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
        screen_name="ASSISTANT MODE",
        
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
    test.log("Assistant BPH Enucleation hemostasis ready mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 146, 58, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 35, 18, Qt.NoModifier, Qt.LeftButton)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13).text, "Εκπυρήνιση")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13).text) == "Εκπυρήνιση"): 
        test.passes("BPH Enucleation Hemostasis Adv Screen verified")
    else: test.fail("BPH Enucleation Hemostasis Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_5))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_15))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 67, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.apollo_lbHeader_QLabel), 81, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 49, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 132, 37, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 28, 25, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_14)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Enucleation",
            "Low Power"
        ],
    )
    test.log("Assistant BPH Enucleation Low power screen left pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 22, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_4), 44, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_5), 52, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 28, 7, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 103, 27, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton_2))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 16, 15, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel_4),
            waitForObject(names.centralWidget_lbHeader_QLabel_5),
            waitForObject(names.centralWidget_lbPower_QLabel_2),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel_2),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObject(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_14)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "ENERGY (J)",
            "FREQUENCY (Hz)",
            "POWER (W)",
            "PULSE WIDTH",
            "PULSED",
            "CW",
            "Enucleation",
            "Low Power"
        ],
    )
    test.log("Assistant BPH Enucleation Low power screen right pedal strings verified")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 24, 36, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 173, 44, Qt.NoModifier, Qt.LeftButton)
    validate_aiming_beam_label()
    validate_localization(
        objects=[
            waitForObject(names.stateSwitch_lbStandby_QLabel),
            waitForObject(names.stateSwitch_lbReady_QLabel)
        ],
        screen_name="ASSISTANT MODE",
        
        expected_strings=[
            "STANDBY",
            "READY"
        ]
    )
    test.log("Assistant BPH Enucleation Low power standby mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 157, 43, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel), 137, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel), 123, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 100, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 176, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel), 32, 70, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbEnergy_QLabel_2), 128, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbFrequency_QLabel_2), 89, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel_2), 150, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel_2), 137, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.selectedPulseModeWidget_lbModeName_QLabel_2), 32, 60, Qt.NoModifier, Qt.LeftButton)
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
        screen_name="ASSISTANT MODE",
        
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
    test.log("Assistant BPH Enucleation Low power ready mode strings verified")
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 169, 45, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 20, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 16, 32, Qt.NoModifier, Qt.LeftButton)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_14).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_14).text, "Χαμηλή ισχύς")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_14).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_14).text) == "Χαμηλή ισχύς"): 
        test.passes("BPH Enucleation Low power Adv Screen verified")
    else: test.fail("BPH Enucleation Low power Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 49, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_3))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_6))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    mouseClick(waitForObject(names.apollo_TextLabel_QLabel), 219, 59, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Έξοδος από τη λειτουργία Βοηθού;")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Έξοδος από τη λειτουργία Βοηθού;": 
        test.passes("Έξοδος από τη λειτουργία Βοηθού; popup verified")
    else: test.fail("Έξοδος από τη λειτουργία Βοηθού; popup verification failed")
    validate_localization(
        objects=[
           waitForObjectExists(names.apollo_TextLabel_QLabel),
           waitForObjectExists(names.apollo_QPushButton),
           waitForObjectExists(names.apollo_QPushButton_2)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Exit Assistant mode?",
            "YES",
            "NO"
        ],
    )
    
    clickButton(waitForObject(names.apollo_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Επιβεβαίωση Εξόδου;")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Επιβεβαίωση Εξόδου;": 
        test.passes("Επιβεβαίωση Εξόδου; popup is verified")
    else: test.fail("Επιβεβαίωση Εξόδου; popup verification failed")
    clickButton(waitForObject(names.apollo_QPushButton))
    
