# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 219, 51, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Türkçe (Turkey)"), 41, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_EVET_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 635, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_TEDAV_T_R_WizardTitle), 184, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_TEDAV_T_R_WizardTitle),
            waitForObject(names.frWizardPlace_Litotripsi_WizardButton),
            waitForObject(names.frWizardPlace_Yumu_ak_Doku_WizardButton),
            waitForObject(names.frWizardPlace_BPH_WizardButton)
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
    
    clickButton(waitForObject(names.frWizardPlace_Litotripsi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Yumu_ak_Doku_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_BPH_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsi_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_KONUM_WizardTitle),
            waitForObject(names.frWizardPlace_TA_B_Y_KL_MM_WizardTitle),
            waitForObject(names.frWizardPlace_TA_YO_UNLU_U_HU_WizardTitle),
            waitForObject(names.frWizardPlace_B_brek_WizardButton),
            waitForObject(names.frWizardPlace_reter_WizardButton),
            waitForObject(names.frWizardPlace_Mesane_WizardButton)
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
    
    mouseClick(waitForObject(names.frWizardPlace_KONUM_WizardTitle), 144, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_TA_B_Y_KL_MM_WizardTitle), 81, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_TA_YO_UNLU_U_HU_WizardTitle), 111, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_B_brek_WizardButton))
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
    
    clickButton(waitForObject(names.frWizardPlace_K_k_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Orta_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_B_y_k_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Bilinmiyor_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Yumu_ak_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Orta_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Sert_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_reter_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mesane_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_K_k_6_WizardButton),
            waitForObject(names.frWizardPlace_Orta_6_10_WizardButton),
            waitForObject(names.frWizardPlace_B_y_k_10_WizardButton),
            waitForObject(names.frWizardPlace_Bilinmiyor_WizardButton),
            waitForObject(names.frWizardPlace_Yumu_ak_500_WizardButton),
            waitForObject(names.frWizardPlace_Orta_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Sert_1000_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_KONUM_WizardTitle).text), "KONUM")
    if str(waitForObjectExists(names.frWizardPlace_KONUM_WizardTitle).text) == "KONUM": 
        test.passes("Assistant Lithotripsy Screen verified")
    else: test.fail("Assistant Lithotripsy Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_Yumu_ak_Doku_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_SOL_PEDAL_SA_PEDAL_WizardTitle), 121, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_SOL_PEDAL_SA_PEDAL_WizardTitle), 361, 13, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Vaporize_Hemostaz_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_T_m_r_Hemostaz_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_nsizyon_Hemostaz_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporize_Hemostaz_WizardButton))  
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_SOL_PEDAL_SA_PEDAL_WizardTitle),
            waitForObject(names.frWizardPlace_SOL_PEDAL_SA_PEDAL_WizardTitle),
            waitForObject(names.frWizardPlace_Vaporize_Hemostaz_WizardButton),
            waitForObject(names.frWizardPlace_T_m_r_Hemostaz_WizardButton),
            waitForObject(names.frWizardPlace_nsizyon_Hemostaz_WizardButton),
            waitForObject(names.frWizardPlace_Vaporize_Hemostaz_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_Vaporize_Hemostaz_WizardButton).text), "Vaporize|Hemostaz")
    if str(waitForObjectExists(names.frWizardPlace_Vaporize_Hemostaz_WizardButton).text) == "Vaporize|Hemostaz": 
        test.passes("Assistant Soft Tissue Screen verified")
    else: test.fail("Assistant Soft Tissue Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_BPH_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_En_kleasyon_Hemostaz_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_En_kleasyon_D_k_G_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_En_kleasyon_Hemostaz_WizardButton),
            waitForObject(names.frWizardPlace_En_kleasyon_D_k_G_WizardButton),
            waitForObject(names.frWizardPlace_LER_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    test.compare(str(waitForObjectExists(names.frWizardPlace_En_kleasyon_D_k_G_WizardButton).text), "Enükleasyon|Düşük Güç")
    if str(waitForObjectExists(names.frWizardPlace_En_kleasyon_D_k_G_WizardButton).text) == "Enükleasyon|Düşük Güç": 
        test.passes("Assistant BPH Screen verified")
    else: test.fail("Assistant BPH Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_LER_WizardApplyButton))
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
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Enükleasyon"), 220, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_En_kleasyon_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_D_k_G_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_B_brek_Tozu_Y_ksek_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_B_brek_Tozu_D_k_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_B_brek_M_s_r_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_B_brek_Par_as_Y_ksek_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_B_brek_Par_as_D_k_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_reter_Par_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_reter_Tozu_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Mesane_Par_as_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostat_En_kleat_Y_ksek_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostat_En_kleat_D_k_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Doku_Vaproizasyonu_Pulslu_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Doku_Vaproizasyonu_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_T_m_r_Ablasyonu_Eksizyonu_QModelIndex)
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

    test.compare(waitForObjectExists(names.aivComboBoxPopup_En_kleasyon_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_En_kleasyon_QModelIndex).text, "Enükleasyon")
    if (waitForObjectExists(names.aivComboBoxPopup_En_kleasyon_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_En_kleasyon_QModelIndex).text) == "Enükleasyon"): 
        test.passes("BPH Adv Screen verified")
    else: test.fail("BPH Adv Screen verification failed")
    
    mouseClick(waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin), 289, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_EVET_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_B_brek_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_LER_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_B_brek_Par_as_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_B_brek_Tozu_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_B_brek_Par_as_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_B_brek_Par_as_QModelIndex).text, "Böbrek Parçası")
    if (waitForObjectExists(names.aivComboBoxPopup_B_brek_Par_as_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_B_brek_Par_as_QModelIndex).text) == "Böbrek Parçası"): 
        test.passes("Lithotripsy Kidney Adv Screen Verified")
    else: test.fail("Lithotripsy Kidney Adv Screen Verification failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_EVET_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_reter_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_LER_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 28, 32, Qt.NoModifier, Qt.LeftButton)      
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_reter_Par_a_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_reter_Tozu_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_reter_Par_a_QModelIndex_2).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_reter_Par_a_QModelIndex_2).text, "Üreter Parça")
    if (waitForObjectExists(names.aivComboBoxPopup_reter_Par_a_QModelIndex_2).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_reter_Par_a_QModelIndex_2).text) == "Üreter Parça"): 
        test.passes("Lithotripsy Ureter Adv Screen Verified")
    else: test.fail("Lithotripsy Ureter Adv Screen Verification Failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 33, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_EVET_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mesane_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_LER_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox), 396, 19, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Mesane_Par_alanmas_QModelIndex) 
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Mesane_Par_alanmas_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Mesane_Par_alanmas_QModelIndex).text, "Mesane Parçalanması")
    if (waitForObjectExists(names.aivComboBoxPopup_Mesane_Par_alanmas_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Mesane_Par_alanmas_QModelIndex).text) == "Mesane Parçalanması"): 
        test.passes("Lithotripsy Bladder Adv screen verified")
    else: test.fail("Lithotripsy Bladder Adv screen screen verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_EVET_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Yumu_ak_Doku_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporize_Hemostaz_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_LER_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 30, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaz_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).text, "Vaporize")
    if (waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).text) == "Vaporize"): 
        test.passes("Soft Tissue Vaporize Adv verified")
    else: test.fail("Soft Tissue Vaporize Adv verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_EVET_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Yumu_ak_Doku_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_T_m_r_Hemostaz_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_LER_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_T_m_r_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_T_m_r_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_T_m_r_QModelIndex).text, "Tümör")
    if (waitForObjectExists(names.aivComboBoxPopup_T_m_r_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_T_m_r_QModelIndex).text) == "Tümör"): 
        test.passes("Soft Tissue Tumor Adv Screen Verified")
    else: test.fail("Soft Tissue Tumor Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 11, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_EVET_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Yumu_ak_Doku_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_nsizyon_Hemostaz_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_LER_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 28, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_nsizyon_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_nsizyon_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_nsizyon_QModelIndex).text, "İnsizyon")
    if (waitForObjectExists(names.aivComboBoxPopup_nsizyon_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_nsizyon_QModelIndex).text) == "İnsizyon"): 
        test.passes("Soft Tissue Incision Adv Screen Verified")
    else: test.fail("Soft Tissue Incision Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 8, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_EVET_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_B_brek_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_LER_WizardApplyButton))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    mouseClick(waitForObject(names.apollo_TextLabel_QLabel), 219, 59, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Asistan modundan çık?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Asistan modundan çık?": 
        test.passes("Asistan modundan çık? popup verified")
    else: test.fail("Asistan modundan çık? popup verification failed")
    validate_localization(
        objects=[
           waitForObjectExists(names.apollo_TextLabel_QLabel),
           waitForObjectExists(names.apollo_EVET_QPushButton),
           waitForObjectExists(names.apollo_HAYIR_QPushButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Exit Assistant mode?",
            "YES",
            "NO"
        ],
    )
    
    clickButton(waitForObject(names.apollo_EVET_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Çıkışı Onayla?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Çıkışı Onayla?": 
        test.passes("Çıkışı Onayla? popup is verified")
    else: test.fail("Çıkışı Onayla? popup verification failed")
    clickButton(waitForObject(names.question_EVET_QPushButton))
    
