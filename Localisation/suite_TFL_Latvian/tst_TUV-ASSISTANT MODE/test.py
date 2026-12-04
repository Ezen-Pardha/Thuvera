# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 99, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "latviešu valoda (Latvia)"), 168, 31, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_J_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 635, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_RST_ANAS_VEIDS_WizardTitle), 176, 11, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_RST_ANAS_VEIDS_WizardTitle),
            waitForObject(names.frWizardPlace_Litotripsija_WizardButton),
            waitForObject(names.frWizardPlace_M_kstie_audi_WizardButton),
            waitForObject(names.frWizardPlace_LPH_WizardButton)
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
    clickButton(waitForObject(names.frWizardPlace_M_kstie_audi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_LPH_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_VIETA_WizardTitle),
            waitForObject(names.frWizardPlace_AKMENS_IZM_RS_MM_WizardTitle),
            waitForObject(names.frWizardPlace_AKME_A_BL_VUMS_HU_WizardTitle),
            waitForObject(names.frWizardPlace_Nieres_WizardButton),
            waitForObject(names.frWizardPlace_Ur_nvads_WizardButton),
            waitForObject(names.frWizardPlace_P_slis_WizardButton)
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
    mouseClick(waitForObject(names.frWizardPlace_VIETA_WizardTitle), 128, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_AKMENS_IZM_RS_MM_WizardTitle), 104, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_AKME_A_BL_VUMS_HU_WizardTitle), 68, 11, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Nieres_WizardButton))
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
    
    clickButton(waitForObject(names.frWizardPlace_Mazs_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vid_js_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Liels_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Nezin_ms_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_M_ksts_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vid_js_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ciets_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_P_slis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Nieres_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Mazs_6_WizardButton),
            waitForObject(names.frWizardPlace_Vid_js_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Liels_10_WizardButton),
            waitForObject(names.frWizardPlace_Nezin_ms_WizardButton),
            waitForObject(names.frWizardPlace_M_ksts_500_WizardButton),
            waitForObject(names.frWizardPlace_Vid_js_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Ciets_1000_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_VIETA_WizardTitle).text), "VIETA")
    if str(waitForObjectExists(names.frWizardPlace_VIETA_WizardTitle).text) == "VIETA": 
        test.passes("Assistant Lithotripsy Screen verified")
    else: test.fail("Assistant Lithotripsy Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_M_kstie_audi_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_KREISAIS_PED_LIS_LABAIS_PED_LIS_WizardTitle), 142, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_KREISAIS_PED_LIS_LABAIS_PED_LIS_WizardTitle), 447, 21, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Iztvaikot_Hemost_ze_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Audz_js_Hemost_ze_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Iegriezums_Hemost_ze_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Iztvaikot_Hemost_ze_WizardButton)) 
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_KREISAIS_PED_LIS_LABAIS_PED_LIS_WizardTitle),
            waitForObject(names.frWizardPlace_KREISAIS_PED_LIS_LABAIS_PED_LIS_WizardTitle),
            waitForObject(names.frWizardPlace_Iztvaikot_Hemost_ze_WizardButton),
            waitForObject(names.frWizardPlace_Audz_js_Hemost_ze_WizardButton),
            waitForObject(names.frWizardPlace_Iegriezums_Hemost_ze_WizardButton),
            waitForObject(names.frWizardPlace_Iztvaikot_Hemost_ze_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_Iztvaikot_Hemost_ze_WizardButton).text), "Iztvaikot|Hemostāze")
    if str(waitForObjectExists(names.frWizardPlace_Iztvaikot_Hemost_ze_WizardButton).text) == "Iztvaikot|Hemostāze": 
        test.passes("Assistant Soft Tissue Screen verified")
    else: test.fail("Assistant Soft Tissue Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_LPH_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukle_cija_Hemost_ze_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukle_cija_Zema_jauda_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Enukle_cija_Hemost_ze_WizardButton),
            waitForObject(names.frWizardPlace_Enukle_cija_Zema_jauda_WizardButton),
            waitForObject(names.frWizardPlace_VIRZ_AN_S_UZ_PRIEK_U_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    test.compare(str(waitForObjectExists(names.frWizardPlace_Enukle_cija_Zema_jauda_WizardButton).text), "Enukleācija|Zema jauda")
    if str(waitForObjectExists(names.frWizardPlace_Enukle_cija_Zema_jauda_WizardButton).text) == "Enukleācija|Zema jauda": 
        test.passes("Assistant BPH Screen verified")
    else: test.fail("Assistant BPH Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_VIRZ_AN_S_UZ_PRIEK_U_WizardApplyButton))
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
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Enukleācija"), 171, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Enukle_cija_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Zema_jauda_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_putek_i_augsts_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_putek_i_zems_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_p_rka_o_an_s_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_fragmenti_augsts_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_fragmenti_zems_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_nvads_fragmenti_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_nvada_putek_i_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_np_a_fragments_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_koagul_cijas_tests_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatas_enukle_cija_augsta_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostatas_enukle_cija_zema_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audu_iztvaiko_ana_puls_jo_a_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audu_iztvaiko_ana_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Audz_ja_abl_cija_izgrie_ana_QModelIndex)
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

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enukle_cija_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enukle_cija_QModelIndex).text, "Enukleācija")
    if (waitForObjectExists(names.aivComboBoxPopup_Enukle_cija_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Enukle_cija_QModelIndex).text) == "Enukleācija"): 
        test.passes("BPH Adv Screen verified")
    else: test.fail("BPH Adv Screen verification failed")
    
    mouseClick(waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin), 289, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_J_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Nieres_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_VIRZ_AN_S_UZ_PRIEK_U_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Nieru_fragmenti_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nieru_putek_i_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Nieru_fragmenti_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Nieru_fragmenti_QModelIndex).text, "Nieru fragmenti")
    if (waitForObjectExists(names.aivComboBoxPopup_Nieru_fragmenti_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Nieru_fragmenti_QModelIndex).text) == "Nieru fragmenti"): 
        test.passes("Lithotripsy Kidney Adv Screen Verified")
    else: test.fail("Lithotripsy Kidney Adv Screen Verification failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_J_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ur_nvads_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_VIRZ_AN_S_UZ_PRIEK_U_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 28, 32, Qt.NoModifier, Qt.LeftButton)      
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Ur_nvads_fragmenti_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_Ur_nvada_putek_i_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ur_nvads_fragmenti_QModelIndex_2).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ur_nvads_fragmenti_QModelIndex_2).text, "Urīnvads fragmenti")
    if (waitForObjectExists(names.aivComboBoxPopup_Ur_nvads_fragmenti_QModelIndex_2).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Ur_nvads_fragmenti_QModelIndex_2).text) == "Urīnvads fragmenti"): 
        test.passes("Lithotripsy Ureter Adv Screen Verified")
    else: test.fail("Lithotripsy Ureter Adv Screen Verification Failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 33, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_J_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_P_slis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_VIRZ_AN_S_UZ_PRIEK_U_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox), 396, 19, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Ur_np_a_fragment_cija_QModelIndex) 
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ur_np_a_fragment_cija_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ur_np_a_fragment_cija_QModelIndex).text, "Urīnpūšļa fragmentācija")
    if (waitForObjectExists(names.aivComboBoxPopup_Ur_np_a_fragment_cija_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Ur_np_a_fragment_cija_QModelIndex).text) == "Urīnpūšļa fragmentācija"): 
        test.passes("Lithotripsy Bladder Adv screen verified")
    else: test.fail("Lithotripsy Bladder Adv screen screen verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_J_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_M_kstie_audi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Iztvaikot_Hemost_ze_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_VIRZ_AN_S_UZ_PRIEK_U_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 30, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Iztvaikot_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemost_ze_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Iztvaikot_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Iztvaikot_QModelIndex).text, "Iztvaikot")
    if (waitForObjectExists(names.aivComboBoxPopup_Iztvaikot_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Iztvaikot_QModelIndex).text) == "Iztvaikot"): 
        test.passes("Soft Tissue Vaporize Adv verified")
    else: test.fail("Soft Tissue Vaporize Adv verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_J_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_M_kstie_audi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Audz_js_Hemost_ze_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_VIRZ_AN_S_UZ_PRIEK_U_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Audz_js_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Audz_js_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Audz_js_QModelIndex).text, "Audzējs")
    if (waitForObjectExists(names.aivComboBoxPopup_Audz_js_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Audz_js_QModelIndex).text) == "Audzējs"): 
        test.passes("Soft Tissue Tumor Adv Screen Verified")
    else: test.fail("Soft Tissue Tumor Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 11, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_J_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_M_kstie_audi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Iegriezums_Hemost_ze_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_VIRZ_AN_S_UZ_PRIEK_U_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 28, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Iegriezums_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Iegriezums_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Iegriezums_QModelIndex).text, "Iegriezums")
    if (waitForObjectExists(names.aivComboBoxPopup_Iegriezums_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Iegriezums_QModelIndex).text) == "Iegriezums"): 
        test.passes("Soft Tissue Incision Adv Screen Verified")
    else: test.fail("Soft Tissue Incision Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 8, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_J_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsija_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Nieres_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_VIRZ_AN_S_UZ_PRIEK_U_WizardApplyButton))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    mouseClick(waitForObject(names.apollo_TextLabel_QLabel), 219, 59, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Iziet no asistenta režīma?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Iziet no asistenta režīma?": 
        test.passes("Iziet no asistenta režīma? popup verified")
    else: test.fail("Iziet no asistenta režīma? popup verification failed")
    validate_localization(
        objects=[
           waitForObjectExists(names.apollo_TextLabel_QLabel),
           waitForObjectExists(names.apollo_J_QPushButton),
           waitForObjectExists(names.apollo_N_QPushButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Exit Assistant mode?",
            "YES",
            "NO"
        ],
    )
    
    clickButton(waitForObject(names.apollo_J_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Apstiprināt izeju?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Apstiprināt izeju?": 
        test.passes("Apstiprināt izeju? popup is verified")
    else: test.fail("Apstiprināt izeju? popup verification failed")
    clickButton(waitForObject(names.apollo_J_QPushButton))
    
