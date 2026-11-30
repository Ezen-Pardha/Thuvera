# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 451, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Français (France)"), 177, 42, Qt.NoModifier, Qt.LeftButton)  
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_OUI_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 635, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_TYPE_DE_TRAITEMENT_WizardTitle), 184, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_TYPE_DE_TRAITEMENT_WizardTitle),
            waitForObject(names.frWizardPlace_Lithotripsie_WizardButton),
            waitForObject(names.frWizardPlace_Tissus_mous_WizardButton),
            waitForObject(names.frWizardPlace_HPB_WizardButton)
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
    
    clickButton(waitForObject(names.frWizardPlace_Lithotripsie_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tissus_mous_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_HPB_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Lithotripsie_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_EMPLACEMENT_WizardTitle),
            waitForObject(names.frWizardPlace_TAILLE_DU_CALCUL_MM_WizardTitle),
            waitForObject(names.frWizardPlace_DENSIT_DU_CALCUL_HU_WizardTitle),
            waitForObject(names.frWizardPlace_Rein_WizardButton),
            waitForObject(names.frWizardPlace_Uret_re_WizardButton),
            waitForObject(names.frWizardPlace_Vessie_WizardButton)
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
    
    mouseClick(waitForObject(names.frWizardPlace_EMPLACEMENT_WizardTitle), 144, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_TAILLE_DU_CALCUL_MM_WizardTitle), 81, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_DENSIT_DU_CALCUL_HU_WizardTitle), 111, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Rein_WizardButton))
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
    
    clickButton(waitForObject(names.frWizardPlace_Petit_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Moyen_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Grand_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Inconnu_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mou_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Moyen_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Dur_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Uret_re_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vessie_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Petit_6_WizardButton),
            waitForObject(names.frWizardPlace_Moyen_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Grand_10_WizardButton),
            waitForObject(names.frWizardPlace_Inconnu_WizardButton),
            waitForObject(names.frWizardPlace_Mou_500_WizardButton),
            waitForObject(names.frWizardPlace_Moyen_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Dur_1000_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_EMPLACEMENT_WizardTitle).text), "EMPLACEMENT")
    if str(waitForObjectExists(names.frWizardPlace_EMPLACEMENT_WizardTitle).text) == "EMPLACEMENT": 
        test.passes("Assistant Lithotripsy Screen verified")
    else: test.fail("Assistant Lithotripsy Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_Tissus_mous_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_P_DALE_GAUCHE_P_DALE_DROITE_WizardTitle), 121, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_P_DALE_GAUCHE_P_DALE_DROITE_WizardTitle), 361, 13, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Vaporiser_H_mostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumeur_H_mostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Incision_H_mostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporiser_H_mostase_WizardButton))  
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_P_DALE_GAUCHE_P_DALE_DROITE_WizardTitle),
            waitForObject(names.frWizardPlace_P_DALE_GAUCHE_P_DALE_DROITE_WizardTitle),
            waitForObject(names.frWizardPlace_Vaporiser_H_mostase_WizardButton),
            waitForObject(names.frWizardPlace_Tumeur_H_mostase_WizardButton),
            waitForObject(names.frWizardPlace_Incision_H_mostase_WizardButton),
            waitForObject(names.frWizardPlace_Vaporiser_H_mostase_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_Vaporiser_H_mostase_WizardButton).text), "Vaporiser|Hémostase")
    if str(waitForObjectExists(names.frWizardPlace_Vaporiser_H_mostase_WizardButton).text) == "Vaporiser|Hémostase": 
        test.passes("Assistant Soft Tissue Screen verified")
    else: test.fail("Assistant Soft Tissue Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_HPB_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enucl_ation_H_mostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enucl_ation_Faible_puissance_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Enucl_ation_H_mostase_WizardButton),
            waitForObject(names.frWizardPlace_Enucl_ation_Faible_puissance_WizardButton),
            waitForObject(names.frWizardPlace_AVANC_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    test.compare(str(waitForObjectExists(names.frWizardPlace_Enucl_ation_Faible_puissance_WizardButton).text), "Enucléation|Faible puissance")
    if str(waitForObjectExists(names.frWizardPlace_Enucl_ation_Faible_puissance_WizardButton).text) == "Enucléation|Faible puissance": 
        test.passes("Assistant BPH Screen verified")
    else: test.fail("Assistant BPH Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_AVANC_WizardApplyButton))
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
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Enucléation"), 242, 33, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Enucl_ation_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Faible_puissance_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sable_r_nal_lev_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sable_r_nal_faible_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Rein_effet_Popcorn_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Rein_Fragmentation_lev_e_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Rein_Fragmentation_faible_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Uret_re_Fragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sable_ur_t_ral_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vessie_Fragmentation_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enucl_ation_de_la_prostate_lev_e_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enucl_ation_de_la_prostate_faible_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporisation_des_tissus_par_impulsions_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporisation_des_tissus_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ablation_excision_de_tumeur_QModelIndex)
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

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enucl_ation_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enucl_ation_QModelIndex).text, "Enucléation")
    if (waitForObjectExists(names.aivComboBoxPopup_Enucl_ation_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Enucl_ation_QModelIndex).text) == "Enucléation"): 
        test.passes("BPH Adv Screen verified")
    else: test.fail("BPH Adv Screen verification failed")
    
    mouseClick(waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin), 289, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_OUI_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Lithotripsie_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Rein_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANC_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Rein_Fragmentation_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Sable_r_nal_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Rein_Fragmentation_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Rein_Fragmentation_QModelIndex).text, "Rein Fragmentation")
    if (waitForObjectExists(names.aivComboBoxPopup_Rein_Fragmentation_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Rein_Fragmentation_QModelIndex).text) == "Rein Fragmentation"): 
        test.passes("Lithotripsy Kidney Adv Screen Verified")
    else: test.fail("Lithotripsy Kidney Adv Screen Verification failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_OUI_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Lithotripsie_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Uret_re_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANC_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 28, 32, Qt.NoModifier, Qt.LeftButton)      
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Uret_re_Fragment_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_Sable_ur_t_ral_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Uret_re_Fragment_QModelIndex_2).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Uret_re_Fragment_QModelIndex_2).text, "Uretère Fragment")
    if (waitForObjectExists(names.aivComboBoxPopup_Uret_re_Fragment_QModelIndex_2).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Uret_re_Fragment_QModelIndex_2).text) == "Uretère Fragment"): 
        test.passes("Lithotripsy Ureter Adv Screen Verified")
    else: test.fail("Lithotripsy Ureter Adv Screen Verification Failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 33, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_OUI_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Lithotripsie_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vessie_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANC_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox), 396, 19, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Fragmentation_de_la_vessie_QModelIndex) 
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmentation_de_la_vessie_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmentation_de_la_vessie_QModelIndex).text, "Fragmentation de la vessie")
    if (waitForObjectExists(names.aivComboBoxPopup_Fragmentation_de_la_vessie_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Fragmentation_de_la_vessie_QModelIndex).text) == "Fragmentation de la vessie"): 
        test.passes("Lithotripsy Bladder Adv screen verified")
    else: test.fail("Lithotripsy Bladder Adv screen screen verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_OUI_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tissus_mous_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporiser_H_mostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANC_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 30, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Vaporiser_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_H_mostase_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporiser_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporiser_QModelIndex).text, "Vaporiser")
    if (waitForObjectExists(names.aivComboBoxPopup_Vaporiser_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Vaporiser_QModelIndex).text) == "Vaporiser"): 
        test.passes("Soft Tissue Vaporize Adv verified")
    else: test.fail("Soft Tissue Vaporize Adv verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_OUI_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tissus_mous_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumeur_H_mostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANC_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Tumeur_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Tumor"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Tumeur_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Tumeur_QModelIndex).text, "Tumeur")
    if (waitForObjectExists(names.aivComboBoxPopup_Tumeur_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Tumeur_QModelIndex).text) == "Tumeur"): 
        test.passes("Soft Tissue Tumor Adv Screen Verified")
    else: test.fail("Soft Tissue Tumor Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 11, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_OUI_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tissus_mous_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Incision_H_mostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANC_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 28, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Incision_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Incision_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Incision_QModelIndex).text, "Incision")
    if (waitForObjectExists(names.aivComboBoxPopup_Incision_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Incision_QModelIndex).text) == "Incision"): 
        test.passes("Soft Tissue Incision Adv Screen Verified")
    else: test.fail("Soft Tissue Incision Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 8, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_OUI_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Lithotripsie_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Rein_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANC_WizardApplyButton))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    mouseClick(waitForObject(names.apollo_TextLabel_QLabel), 219, 59, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Quitter le mode assistant ?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Quitter le mode assistant ?": 
        test.passes("Quitter le mode assistant ? popup verified")
    else: test.fail("Quitter le mode assistant ? popup verification failed")
    validate_localization(
        objects=[
           waitForObjectExists(names.apollo_TextLabel_QLabel),
           waitForObjectExists(names.apollo_OUI_QPushButton),
           waitForObjectExists(names.apollo_NON_QPushButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Exit Assistant mode?",
            "YES",
            "NO"
        ],
    )
    
    clickButton(waitForObject(names.apollo_OUI_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Confirmer la sortie ?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Confirmer la sortie ?": 
        test.passes("Confirmer la sortie ? popup is verified")
    else: test.fail("Confirmer la sortie ? popup verification failed")
    clickButton(waitForObject(names.apollo_OUI_QPushButton))
    
