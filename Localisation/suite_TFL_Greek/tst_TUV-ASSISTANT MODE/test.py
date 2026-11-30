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
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_WizardTitle_2),
            waitForObject(names.frWizardPlace_WizardButton_3),
            waitForObject(names.frWizardPlace_WizardButton_4),
            waitForObject(names.frWizardPlace_WizardButton_5)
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
    
    clickButton(waitForObject(names.frWizardPlace_WizardButton_3))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_4))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_5))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_3))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_WizardTitle_3),
            waitForObject(names.frWizardPlace_WizardTitle_4),
            waitForObject(names.frWizardPlace_HU_WizardTitle),
            waitForObject(names.frWizardPlace_WizardButton_6),
            waitForObject(names.frWizardPlace_WizardButton_7),
            waitForObject(names.frWizardPlace_WizardButton_8)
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
    
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_3), 144, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_4), 81, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_HU_WizardTitle), 111, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_WizardButton_6))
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
    
    clickButton(waitForObject(names.frWizardPlace_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_9))
    clickButton(waitForObject(names.frWizardPlace_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_7))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_8))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_6_WizardButton),
            waitForObject(names.frWizardPlace_6_10_WizardButton),
            waitForObject(names.frWizardPlace_10_WizardButton),
            waitForObject(names.frWizardPlace_WizardButton_9),
            waitForObject(names.frWizardPlace_500_WizardButton),
            waitForObject(names.frWizardPlace_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_1000_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_WizardTitle_3).text), "ΘΕΣΗ")
    if str(waitForObjectExists(names.frWizardPlace_WizardTitle_3).text) == "ΘΕΣΗ": 
        test.passes("Assistant Lithotripsy Screen verified")
    else: test.fail("Assistant Lithotripsy Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_WizardButton_4))
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_5), 119, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_WizardTitle_5), 386, 19, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_WizardButton_11))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_12))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_13))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_11))  
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_WizardTitle_5),
            waitForObject(names.frWizardPlace_WizardTitle_5),
            waitForObject(names.frWizardPlace_WizardButton_11),
            waitForObject(names.frWizardPlace_WizardButton_12),
            waitForObject(names.frWizardPlace_WizardButton_13),
            waitForObject(names.frWizardPlace_WizardButton_11)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_WizardButton_11).text), "Εξάχνωση|Αιμόσταση")
    if str(waitForObjectExists(names.frWizardPlace_WizardButton_11).text) == "Εξάχνωση|Αιμόσταση": 
        test.passes("Assistant Soft Tissue Screen verified")
    else: test.fail("Assistant Soft Tissue Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_WizardButton_5))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_14))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_15))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_WizardButton_14),
            waitForObject(names.frWizardPlace_WizardButton_15),
            waitForObject(names.frWizardPlace_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    test.compare(str(waitForObjectExists(names.frWizardPlace_WizardButton_15).text), "Εκπυρήνιση|Χαμηλή ισχύς")
    if str(waitForObjectExists(names.frWizardPlace_WizardButton_15).text) == "Εκπυρήνιση|Χαμηλή ισχύς": 
        test.passes("Assistant BPH Screen verified")
    else: test.fail("Assistant BPH Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 52, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.apollo_lbHeader_QLabel), 24, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 39, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 137, 37, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.centralWidget_PulseModeWidget_PulseModeWidget), 457, 469, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbReady_QLabel), 179, 44, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.stateSwitch_lbStandby_QLabel), 119, 28, Qt.NoModifier, Qt.LeftButton)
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
    validate_aiming_beam_label()
    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel), 47, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Εκπυρήνιση"), 192, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_14),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_3),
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

    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13).text, "Εκπυρήνιση")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_13).text) == "Εκπυρήνιση"): 
        test.passes("BPH Adv Screen verified")
    else: test.fail("BPH Adv Screen verification failed")

    mouseClick(waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin), 289, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_3))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_6))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_15),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_16)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_15).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_15).text, "Τμήμα λίθου νεφρού")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_15).backgroundColor == "#FFD69B55"
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_15).text) == "Τμήμα λίθου νεφρού"): 
        test.passes("Lithotripsy Kidney Adv Screen Verified")
    else: test.fail("Lithotripsy Kidney Adv Screen Verification failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_3))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_7))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 28, 32, Qt.NoModifier, Qt.LeftButton)      
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_17),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_7)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_17).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_17).text, "Ουρητήρας Θραύσμα λίθου")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_17).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_17).text) == "Ουρητήρας Θραύσμα λίθου"): 
        test.passes("Lithotripsy Ureter Adv Screen Verified")
    else: test.fail("Lithotripsy Ureter Adv Screen Verification Failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 33, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_3))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_8))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox), 396, 19, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_QModelIndex_18) 
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_18).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_18).text, "Κατακερματισμός της ουροδόχου κύστης")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_18).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_18).text) == "Κατακερματισμός της ουροδόχου κύστης"): 
        test.passes("Lithotripsy Bladder Adv screen verified")
    else: test.fail("Lithotripsy Bladder Adv screen screen verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_4))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_11))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 30, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_19),
            waitForObjectExists(names.aivComboBoxPopup_QModelIndex_22)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_19).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_19).text, "Εξάχνωση")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_19).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_19).text) == "Εξάχνωση"): 
        test.passes("Soft Tissue Vaporize Adv verified")
    else: test.fail("Soft Tissue Vaporize Adv verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_4))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_12))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_QModelIndex_20)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_20).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_20).text, "Όγκος")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_20).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_20).text) == "Όγκος"): 
        test.passes("Soft Tissue Tumor Adv Screen Verified")
    else: test.fail("Soft Tissue Tumor Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 11, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton_3))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_4))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_13))
    clickButton(waitForObject(names.frWizardPlace_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 28, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_QModelIndex_21)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_21).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_21).text, "Τομή")
    if (waitForObjectExists(names.aivComboBoxPopup_QModelIndex_21).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_QModelIndex_21).text) == "Τομή"): 
        test.passes("Soft Tissue Incision Adv Screen Verified")
    else: test.fail("Soft Tissue Incision Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 8, 32, Qt.NoModifier, Qt.LeftButton)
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
    
