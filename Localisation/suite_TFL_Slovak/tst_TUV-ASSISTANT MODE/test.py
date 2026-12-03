# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 161, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Slovenčina (Slovakia)"), 170, 31, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_NO_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 635, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_TYP_LIE_BY_WizardTitle), 184, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_TYP_LIE_BY_WizardTitle),
            waitForObject(names.frWizardPlace_Litotripsia_WizardButton),
            waitForObject(names.frWizardPlace_M_kk_tkanivo_WizardButton),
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
    
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_M_kk_tkanivo_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_BPH_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_POLOHA_WizardTitle),
            waitForObject(names.frWizardPlace_VE_KOS_KAME_A_MM_WizardTitle),
            waitForObject(names.frWizardPlace_DENZITA_KAME_A_HU_WizardTitle),
            waitForObject(names.frWizardPlace_Obli_ka_WizardButton),
            waitForObject(names.frWizardPlace_Mo_ovod_WizardButton),
            waitForObject(names.frWizardPlace_Mech_r_WizardButton)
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
    
    mouseClick(waitForObject(names.frWizardPlace_POLOHA_WizardTitle), 144, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_VE_KOS_KAME_A_MM_WizardTitle), 81, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_DENZITA_KAME_A_HU_WizardTitle), 111, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Obli_ka_WizardButton))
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
    
    clickButton(waitForObject(names.frWizardPlace_Mal_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Stredn_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ve_k_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Nezn_ma_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_M_kk_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Stredn_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tvrd_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mo_ovod_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mech_r_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Mal_6_WizardButton),
            waitForObject(names.frWizardPlace_Stredn_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Ve_k_10_WizardButton),
            waitForObject(names.frWizardPlace_Nezn_ma_WizardButton),
            waitForObject(names.frWizardPlace_M_kk_500_WizardButton),
            waitForObject(names.frWizardPlace_Stredn_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Tvrd_1000_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_POLOHA_WizardTitle).text), "POLOHA")
    if str(waitForObjectExists(names.frWizardPlace_POLOHA_WizardTitle).text) == "POLOHA": 
        test.passes("Assistant Lithotripsy Screen verified")
    else: test.fail("Assistant Lithotripsy Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_M_kk_tkanivo_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_AV_PED_L_PRAV_PED_L_WizardTitle), 121, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_AV_PED_L_PRAV_PED_L_WizardTitle), 361, 13, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Odpari_Hemost_za_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_N_dor_Hemost_za_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Rez_Hemost_za_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Odpari_Hemost_za_WizardButton))  
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_AV_PED_L_PRAV_PED_L_WizardTitle),
            waitForObject(names.frWizardPlace_AV_PED_L_PRAV_PED_L_WizardTitle),
            waitForObject(names.frWizardPlace_Odpari_Hemost_za_WizardButton),
            waitForObject(names.frWizardPlace_N_dor_Hemost_za_WizardButton),
            waitForObject(names.frWizardPlace_Rez_Hemost_za_WizardButton),
            waitForObject(names.frWizardPlace_Odpari_Hemost_za_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_Odpari_Hemost_za_WizardButton).text), "Odpariť|Hemostáza")
    if str(waitForObjectExists(names.frWizardPlace_Odpari_Hemost_za_WizardButton).text) == "Odpariť|Hemostáza": 
        test.passes("Assistant Soft Tissue Screen verified")
    else: test.fail("Assistant Soft Tissue Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_BPH_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukle_cia_Hemost_za_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukle_cia_N_zky_v_kon_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Enukle_cia_Hemost_za_WizardButton),
            waitForObject(names.frWizardPlace_Enukle_cia_N_zky_v_kon_WizardButton),
            waitForObject(names.frWizardPlace_POKRA_OVA_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    test.compare(str(waitForObjectExists(names.frWizardPlace_Enukle_cia_N_zky_v_kon_WizardButton).text), "Enukleácia|Nízky výkon")
    if str(waitForObjectExists(names.frWizardPlace_Enukle_cia_N_zky_v_kon_WizardButton).text) == "Enukleácia|Nízky výkon": 
        test.passes("Assistant BPH Screen verified")
    else: test.fail("Assistant BPH Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_POKRA_OVA_WizardApplyButton))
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
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Enukleácia"), 116, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Enukle_cia_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_N_zky_v_kon_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Dr_obli_kov_ch_kame_ov_vysok_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Dr_obli_kov_ch_kame_ov_n_zka_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Zmes_drti_a_fragmentov_obli_kov_ch_kame_ov_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragment_obli_kov_ch_kame_ov_vysok_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragment_obli_kov_ch_kame_ov_n_zky_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Mo_ovod_fragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Dr_v_mo_ovode_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragment_v_mech_ri_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_KOAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enukle_t_prostaty_vysok_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enukle_t_prostaty_n_zky_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Odpari_tkanivo_pulzne_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Odpari_tkanivo_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Abl_cia_exc_zia_n_doru_QModelIndex),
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

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enukle_cia_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enukle_cia_QModelIndex).text, "Enukleácia")
    if (waitForObjectExists(names.aivComboBoxPopup_Enukle_cia_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Enukle_cia_QModelIndex).text) == "Enukleácia"): 
        test.passes("BPH Adv Screen verified")
    else: test.fail("BPH Adv Screen verification failed")
    
    mouseClick(waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin), 289, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_NO_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Obli_ka_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_POKRA_OVA_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Fragment_obli_kov_ch_kame_ov_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Dr_obli_kov_ch_kame_ov_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragment_obli_kov_ch_kame_ov_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragment_obli_kov_ch_kame_ov_QModelIndex).text, "Fragment obličkových kameňov")
    if (waitForObjectExists(names.aivComboBoxPopup_Fragment_obli_kov_ch_kame_ov_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Fragment_obli_kov_ch_kame_ov_QModelIndex).text) == "Fragment obličkových kameňov"): 
        test.passes("Lithotripsy Kidney Adv Screen Verified")
    else: test.fail("Lithotripsy Kidney Adv Screen Verification failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_NO_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mo_ovod_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_POKRA_OVA_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 28, 32, Qt.NoModifier, Qt.LeftButton)      
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Mo_ovod_fragment_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_Dr_v_mo_ovode_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Mo_ovod_fragment_QModelIndex_2).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Mo_ovod_fragment_QModelIndex_2).text, "Močovod fragment")
    if (waitForObjectExists(names.aivComboBoxPopup_Mo_ovod_fragment_QModelIndex_2).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Mo_ovod_fragment_QModelIndex_2).text) == "Močovod fragment"): 
        test.passes("Lithotripsy Ureter Adv Screen Verified")
    else: test.fail("Lithotripsy Ureter Adv Screen Verification Failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 33, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_NO_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mech_r_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_POKRA_OVA_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox), 396, 19, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Fragment_cia_mo_ov_ho_mech_ra_QModelIndex) 
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragment_cia_mo_ov_ho_mech_ra_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragment_cia_mo_ov_ho_mech_ra_QModelIndex).text, "Fragmentácia močového mechúra")
    if (waitForObjectExists(names.aivComboBoxPopup_Fragment_cia_mo_ov_ho_mech_ra_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Fragment_cia_mo_ov_ho_mech_ra_QModelIndex).text) == "Fragmentácia močového mechúra"): 
        test.passes("Lithotripsy Bladder Adv screen verified")
    else: test.fail("Lithotripsy Bladder Adv screen screen verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_NO_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_M_kk_tkanivo_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Odpari_Hemost_za_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_POKRA_OVA_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 30, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Odpari_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemost_za_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Odpari_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Odpari_QModelIndex).text, "Odpariť")
    if (waitForObjectExists(names.aivComboBoxPopup_Odpari_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Odpari_QModelIndex).text) == "Odpariť"): 
        test.passes("Soft Tissue Vaporize Adv verified")
    else: test.fail("Soft Tissue Vaporize Adv verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_NO_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_M_kk_tkanivo_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_N_dor_Hemost_za_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_POKRA_OVA_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_N_dor_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_N_dor_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_N_dor_QModelIndex).text, "Nádor")
    if (waitForObjectExists(names.aivComboBoxPopup_N_dor_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_N_dor_QModelIndex).text) == "Nádor"): 
        test.passes("Soft Tissue Tumor Adv Screen Verified")
    else: test.fail("Soft Tissue Tumor Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 11, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_NO_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_M_kk_tkanivo_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Rez_Hemost_za_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_POKRA_OVA_WizardApplyButton))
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
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Rez_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Rez_QModelIndex).text, "Rez")
    if (waitForObjectExists(names.aivComboBoxPopup_Rez_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Rez_QModelIndex).text) == "Rez"): 
        test.passes("Soft Tissue Incision Adv Screen Verified")
    else: test.fail("Soft Tissue Incision Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 8, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_NO_QPushButton_2))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Obli_ka_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_POKRA_OVA_WizardApplyButton))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    mouseClick(waitForObject(names.apollo_TextLabel_QLabel), 219, 59, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Odísť z režimu pomocníka?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Odísť z režimu pomocníka?": 
        test.passes("Odísť z režimu pomocníka? popup verified")
    else: test.fail("Odísť z režimu pomocníka? popup verification failed")
    validate_localization(
        objects=[
           waitForObjectExists(names.apollo_TextLabel_QLabel),
           waitForObjectExists(names.apollo_NO_QPushButton_2),
           waitForObjectExists(names.apollo_NIE_QPushButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Exit Assistant mode?",
            "YES",
            "NO"
        ],
    )
    
    clickButton(waitForObject(names.apollo_NO_QPushButton_2))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Potvrdiť ukončenie?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Potvrdiť ukončenie?": 
        test.passes("Potvrdiť ukončenie? popup is verified")
    else: test.fail("Potvrdiť ukončenie? popup verification failed")
    clickButton(waitForObject(names.apollo_NO_QPushButton_2))
    
