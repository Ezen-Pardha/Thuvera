# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 451, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Norsk (Norway)"), 94, 21, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 635, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_BEHANDLINGSTYPE_WizardTitle), 184, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_BEHANDLINGSTYPE_WizardTitle),
            waitForObject(names.frWizardPlace_Litotripsi_WizardButton),
            waitForObject(names.frWizardPlace_Bl_tvev_WizardButton),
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
    clickButton(waitForObject(names.frWizardPlace_Bl_tvev_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_BPH_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsi_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_PLASSERING_WizardTitle),
            waitForObject(names.frWizardPlace_STEINST_RRELSE_MM_WizardTitle),
            waitForObject(names.frWizardPlace_STEINTETTHET_HU_WizardTitle),
            waitForObject(names.frWizardPlace_Nyre_WizardButton),
            waitForObject(names.frWizardPlace_Ureter_WizardButton),
            waitForObject(names.frWizardPlace_Bl_re_WizardButton)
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
    
    mouseClick(waitForObject(names.frWizardPlace_PLASSERING_WizardTitle), 144, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_STEINST_RRELSE_MM_WizardTitle), 81, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_STEINTETTHET_HU_WizardTitle), 111, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Nyre_WizardButton))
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
    
    clickButton(waitForObject(names.frWizardPlace_Liten_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Medium_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Stor_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ukjent_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Bl_t_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Medium_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Hard_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ureter_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Bl_re_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Liten_6_WizardButton),
            waitForObject(names.frWizardPlace_Medium_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Stor_10_WizardButton),
            waitForObject(names.frWizardPlace_Ukjent_WizardButton),
            waitForObject(names.frWizardPlace_Bl_t_500_WizardButton),
            waitForObject(names.frWizardPlace_Medium_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Hard_1000_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_PLASSERING_WizardTitle).text), "PLASSERING")
    if str(waitForObjectExists(names.frWizardPlace_PLASSERING_WizardTitle).text) == "PLASSERING": 
        test.passes("Assistant Lithotripsy Screen verified")
    else: test.fail("Assistant Lithotripsy Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_Bl_tvev_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_VENSTRE_PEDAL_H_YRE_PEDAL_WizardTitle), 121, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_VENSTRE_PEDAL_H_YRE_PEDAL_WizardTitle), 361, 13, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Vaporiser_Hemostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumor_Hemostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Insisjon_Hemostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporiser_Hemostase_WizardButton))  
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_VENSTRE_PEDAL_H_YRE_PEDAL_WizardTitle),
            waitForObject(names.frWizardPlace_VENSTRE_PEDAL_H_YRE_PEDAL_WizardTitle),
            waitForObject(names.frWizardPlace_Vaporiser_Hemostase_WizardButton),
            waitForObject(names.frWizardPlace_Tumor_Hemostase_WizardButton),
            waitForObject(names.frWizardPlace_Insisjon_Hemostase_WizardButton),
            waitForObject(names.frWizardPlace_Vaporiser_Hemostase_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_Vaporiser_Hemostase_WizardButton).text), "Vaporiser|Hemostase")
    if str(waitForObjectExists(names.frWizardPlace_Vaporiser_Hemostase_WizardButton).text) == "Vaporiser|Hemostase": 
        test.passes("Assistant Soft Tissue Screen verified")
    else: test.fail("Assistant Soft Tissue Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_BPH_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukleasjon_Hemostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukleasjon_Lav_effekt_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Enukleasjon_Hemostase_WizardButton),
            waitForObject(names.frWizardPlace_Enukleasjon_Lav_effekt_WizardButton),
            waitForObject(names.frWizardPlace_F_R_FREM_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    test.compare(str(waitForObjectExists(names.frWizardPlace_Enukleasjon_Lav_effekt_WizardButton).text), "Enukleasjon|Lav effekt")
    if str(waitForObjectExists(names.frWizardPlace_Enukleasjon_Lav_effekt_WizardButton).text) == "Enukleasjon|Lav effekt": 
        test.passes("Assistant BPH Screen verified")
    else: test.fail("Assistant BPH Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_F_R_FREM_WizardApplyButton))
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
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Enukleasjon"), 162, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Enukleasjon_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Lav_effekt_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nyrest_v_h_y_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nyrest_v_lav_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nyre_popcorn_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nyrefragment_h_y_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nyrefragment_lav_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ureter_fragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ureterst_v_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Bl_refragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_KOAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostata_enukleert_h_y_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Prostata_enukleert_lav_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vevsvaporisering_pulset_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vevsvaporisering_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Tumorablasjon_eksisjon_QModelIndex)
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

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enukleasjon_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enukleasjon_QModelIndex).text, "Enukleasjon")
    if (waitForObjectExists(names.aivComboBoxPopup_Enukleasjon_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Enukleasjon_QModelIndex).text) == "Enukleasjon"): 
        test.passes("BPH Adv Screen verified")
    else: test.fail("BPH Adv Screen verification failed")
    
    mouseClick(waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin), 289, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Nyre_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_F_R_FREM_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Nyrefragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Nyrest_v_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Nyrefragment_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Nyrefragment_QModelIndex).text, "Nyrefragment")
    if (waitForObjectExists(names.aivComboBoxPopup_Nyrefragment_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Nyrefragment_QModelIndex).text) == "Nyrefragment"): 
        test.passes("Lithotripsy Kidney Adv Screen Verified")
    else: test.fail("Lithotripsy Kidney Adv Screen Verification failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ureter_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_F_R_FREM_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 28, 32, Qt.NoModifier, Qt.LeftButton)      
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Ureter_fragment_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_Ureterst_v_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ureter_fragment_QModelIndex_2).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ureter_fragment_QModelIndex_2).text, "Ureter fragment")
    if (waitForObjectExists(names.aivComboBoxPopup_Ureter_fragment_QModelIndex_2).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Ureter_fragment_QModelIndex_2).text) == "Ureter fragment"): 
        test.passes("Lithotripsy Ureter Adv Screen Verified")
    else: test.fail("Lithotripsy Ureter Adv Screen Verification Failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 33, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Bl_re_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_F_R_FREM_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox), 396, 19, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Bl_refragmentering_QModelIndex) 
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Bl_refragmentering_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Bl_refragmentering_QModelIndex).text, "Blærefragmentering")
    if (waitForObjectExists(names.aivComboBoxPopup_Bl_refragmentering_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Bl_refragmentering_QModelIndex).text) == "Blærefragmentering"): 
        test.passes("Lithotripsy Bladder Adv screen verified")
    else: test.fail("Lithotripsy Bladder Adv screen screen verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Bl_tvev_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporiser_Hemostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_F_R_FREM_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 30, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Vaporiser_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostase_QModelIndex)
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
    clickButton(waitForObject(names.question_JA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Bl_tvev_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumor_Hemostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_F_R_FREM_WizardApplyButton))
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
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Tumor_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Tumor_QModelIndex).text, "Tumor")
    if (waitForObjectExists(names.aivComboBoxPopup_Tumor_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Tumor_QModelIndex).text) == "Tumor"): 
        test.passes("Soft Tissue Tumor Adv Screen Verified")
    else: test.fail("Soft Tissue Tumor Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 26, 11, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Bl_tvev_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Insisjon_Hemostase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_F_R_FREM_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 28, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Insisjon_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Insisjon_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Insisjon_QModelIndex).text, "Insisjon")
    if (waitForObjectExists(names.aivComboBoxPopup_Insisjon_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Insisjon_QModelIndex).text) == "Insisjon"): 
        test.passes("Soft Tissue Incision Adv Screen Verified")
    else: test.fail("Soft Tissue Incision Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 8, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JA_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsi_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Nyre_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_F_R_FREM_WizardApplyButton))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    mouseClick(waitForObject(names.apollo_TextLabel_QLabel), 219, 59, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Avslutte assistentmodus?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Avslutte assistentmodus?": 
        test.passes("Avslutte assistentmodus? popup verified")
    else: test.fail("Avslutte assistentmodus? popup verification failed")
    validate_localization(
        objects=[
           waitForObjectExists(names.apollo_TextLabel_QLabel),
           waitForObjectExists(names.apollo_JA_QPushButton),
           waitForObjectExists(names.apollo_NEI_QPushButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Exit Assistant mode?",
            "YES",
            "NO"
        ],
    )
    
    clickButton(waitForObject(names.apollo_JA_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Bekrefte avslutning?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Bekrefte avslutning?": 
        test.passes("Bekrefte avslutning? popup is verified")
    else: test.fail("Bekrefte avslutning? popup verification failed")
    clickButton(waitForObject(names.apollo_JA_QPushButton))
    
