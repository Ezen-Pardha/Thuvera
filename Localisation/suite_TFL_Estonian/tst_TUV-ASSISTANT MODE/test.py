# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 146, 54, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Eesti (Estonia)"), 98, 23, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JAH_QPushButton))  
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 635, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_RAVI_T_P_WizardTitle), 184, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Pehme_kude_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Eesn_rme_healoomuline_h_perplaasia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_ASUKOHT_WizardTitle), 116, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_KIVI_SUURUS_MM_WizardTitle), 162, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_KIVI_TIHENDUS_HU_WizardTitle), 100, 9, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Neer_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Kusejuha_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_P_is_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_V_ike_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Keskmise_suurusega_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Suur_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Teadmata_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Pehme_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Keskmise_suurusega_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_K_va_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Teadmata_WizardButton_2))
    mouseClick(waitForObject(names.frWizardPlace_Title_QLabel), 238, 37, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_RAVI_T_P_WizardTitle),
            waitForObject(names.frWizardPlace_Litotripsia_WizardButton),
            waitForObject(names.frWizardPlace_Pehme_kude_WizardButton),
            waitForObject(names.frWizardPlace_Eesn_rme_healoomuline_h_perplaasia_WizardButton),
            waitForObject(names.frWizardPlace_ASUKOHT_WizardTitle),
            waitForObject(names.frWizardPlace_KIVI_SUURUS_MM_WizardTitle),
            waitForObject(names.frWizardPlace_KIVI_TIHENDUS_HU_WizardTitle),
            waitForObject(names.frWizardPlace_Neer_WizardButton),
            waitForObject(names.frWizardPlace_Kusejuha_WizardButton),
            waitForObject(names.frWizardPlace_P_is_WizardButton),
            waitForObject(names.frWizardPlace_V_ike_6_WizardButton),
            waitForObject(names.frWizardPlace_Keskmise_suurusega_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Suur_10_WizardButton),
            waitForObject(names.frWizardPlace_Teadmata_WizardButton),
            waitForObject(names.frWizardPlace_Pehme_500_WizardButton),
            waitForObject(names.frWizardPlace_Keskmise_suurusega_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_K_va_1000_WizardButton),
            waitForObject(names.frWizardPlace_Teadmata_WizardButton_2),
            waitForObject(names.frWizardPlace_Title_QLabel),
            waitForObject(names.frWizardPlace_EDASI_WizardApplyButton)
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
    test.compare(str(waitForObjectExists(names.frWizardPlace_ASUKOHT_WizardTitle).text), "ASUKOHT")
    if str(waitForObjectExists(names.frWizardPlace_ASUKOHT_WizardTitle).text) == "ASUKOHT": 
        test.passes("Assistant Lithotripsy Screen verified")
    else: test.fail("Assistant Lithotripsy Screen verification failed")
    
    clickButton(waitForObject(names.frWizardPlace_Pehme_kude_WizardButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 632, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_RAVI_T_P_WizardTitle), 182, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_VASAK_PEDAAL_PAREM_PEDAAL_WizardTitle), 129, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_VASAK_PEDAAL_PAREM_PEDAAL_WizardTitle), 383, 13, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Aurustamine_Hemostaas_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Aurustamine_Hemostaas_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Kasvaja_Hemostaas_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Kasvaja_Hemostaas_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Sissel_ige_Hemostaas_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Sissel_ige_Hemostaas_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_Title_QLabel), 129, 41, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Pehme_kude_WizardButton),
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_RAVI_T_P_WizardTitle),
            waitForObject(names.frWizardPlace_VASAK_PEDAAL_PAREM_PEDAAL_WizardTitle),
            waitForObject(names.frWizardPlace_VASAK_PEDAAL_PAREM_PEDAAL_WizardTitle),
            waitForObject(names.frWizardPlace_Aurustamine_Hemostaas_WizardButton),
            waitForObject(names.frWizardPlace_Aurustamine_Hemostaas_WizardButton),
            waitForObject(names.frWizardPlace_Kasvaja_Hemostaas_WizardButton),
            waitForObject(names.frWizardPlace_Kasvaja_Hemostaas_WizardButton),
            waitForObject(names.frWizardPlace_Sissel_ige_Hemostaas_WizardButton),
            waitForObject(names.frWizardPlace_Sissel_ige_Hemostaas_WizardButton),
            waitForObject(names.frWizardPlace_Title_QLabel),
            waitForObject(names.frWizardPlace_EDASI_WizardApplyButton)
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
    test.compare(str(waitForObjectExists(names.frWizardPlace_Aurustamine_Hemostaas_WizardButton).text), "Aurustamine|Hemostaas")
    if str(waitForObjectExists(names.frWizardPlace_Aurustamine_Hemostaas_WizardButton).text) == "Aurustamine|Hemostaas": 
        test.passes("Assistant Soft Tissue Screen verified")
    else: test.fail("Assistant Soft Tissue Screen verification failed")
    
    clickButton(waitForObject(names.frWizardPlace_Eesn_rme_healoomuline_h_perplaasia_WizardButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 665, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_RAVI_T_P_WizardTitle), 166, 19, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_VASAK_PEDAAL_PAREM_PEDAAL_WizardTitle), 152, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_VASAK_PEDAAL_PAREM_PEDAAL_WizardTitle), 380, 9, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Enukleatsioon_Hemostaas_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukleatsioon_Hemostaas_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukleatsioon_V_ike_v_imsus_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukleatsioon_V_ike_v_imsus_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_Title_QLabel), 107, 27, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Eesn_rme_healoomuline_h_perplaasia_WizardButton),
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_RAVI_T_P_WizardTitle),
            waitForObject(names.frWizardPlace_VASAK_PEDAAL_PAREM_PEDAAL_WizardTitle),
            waitForObject(names.frWizardPlace_VASAK_PEDAAL_PAREM_PEDAAL_WizardTitle),
            waitForObject(names.frWizardPlace_Enukleatsioon_Hemostaas_WizardButton),
            waitForObject(names.frWizardPlace_Enukleatsioon_Hemostaas_WizardButton),
            waitForObject(names.frWizardPlace_Enukleatsioon_V_ike_v_imsus_WizardButton),
            waitForObject(names.frWizardPlace_Enukleatsioon_V_ike_v_imsus_WizardButton),
            waitForObject(names.frWizardPlace_Title_QLabel),
            waitForObject(names.frWizardPlace_EDASI_WizardApplyButton)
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
    test.compare(str(waitForObjectExists(names.frWizardPlace_Enukleatsioon_V_ike_v_imsus_WizardButton).text), "Enukleatsioon|Väike võimsus")
    if str(waitForObjectExists(names.frWizardPlace_Enukleatsioon_V_ike_v_imsus_WizardButton).text) == "Enukleatsioon|Väike võimsus": 
        test.passes("Assistant BPH Screen verified")
    else: test.fail("Assistant BPH Screen verification failed")
    
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Neer_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_V_ike_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Pehme_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EDASI_WizardApplyButton))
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
            waitForObjectExists(names.aivComboBoxPopup_Neerukivi_fragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Neerukivid_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_L_henenud_neerukivid_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Neerukivid_k_rge_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Neerukivid_madal_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_L_henenud_neerukivid_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_Neerukivi_fragment_k_rge_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Neerukivi_fragment_madal_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Kusejuha_fragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Kusejuhakivide_tolm_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_P_iekivi_fragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_KOAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Eesn_rme_enukleatsioon_k_rge_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Eesn_rme_enukleatsioon_madal_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Koe_aurustamine_pulseeritud_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Koe_aurustamine_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Kasvaja_ablatsioon_ekstsisioon_QModelIndex)
            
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
            waitForObjectExists(names.aivComboBoxPopup_Neerukivi_fragment_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Neerukivid_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_L_henenud_neerukivid_QModelIndex)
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
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Neerukivi_fragment_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Neerukivi_fragment_QModelIndex).text, "Neerukivi fragment")
    if (waitForObjectExists(names.aivComboBoxPopup_Neerukivi_fragment_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Neerukivi_fragment_QModelIndex).text) == "Neerukivi fragment"): 
        test.passes("Lithotripsy Kidney Adv Screen verified")
    else: test.fail("Lithotripsy Kidney Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JAH_QPushButton))

    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Kusejuha_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_V_ike_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Pehme_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EDASI_WizardApplyButton))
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
            waitForObjectExists(names.aivComboBoxPopup_Kusejuha_fragment_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_Kusejuhakivide_tolm_QModelIndex)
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
            waitForObjectExists(names.aivComboBoxPopup_Kusejuha_fragment_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_Kusejuhakivide_tolm_QModelIndex)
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
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Kusejuha_fragment_QModelIndex_2).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Kusejuha_fragment_QModelIndex_2).text, "Kusejuha fragment")
    if (waitForObjectExists(names.aivComboBoxPopup_Kusejuha_fragment_QModelIndex_2).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Kusejuha_fragment_QModelIndex_2).text) == "Kusejuha fragment"): 
        test.passes("Lithotripsy Ureter Adv Screen verified")
    else: test.fail("Lithotripsy Ureter Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 46, 21, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JAH_QPushButton))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_P_is_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_V_ike_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Pehme_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EDASI_WizardApplyButton))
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
            waitForObjectExists(names.aivComboBoxPopup_Kusep_ie_killustumine_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Kusep_ie_killustumine_QModelIndex_2)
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
            waitForObjectExists(names.aivComboBoxPopup_Kusep_ie_killustumine_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Kusep_ie_killustumine_QModelIndex_2)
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
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Kusep_ie_killustumine_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Kusep_ie_killustumine_QModelIndex).text, "Kusepõie killustumine")
    if (waitForObjectExists(names.aivComboBoxPopup_Kusep_ie_killustumine_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Kusep_ie_killustumine_QModelIndex).text) == "Kusepõie killustumine"): 
        test.passes("Lithotripsy Bladder Adv Screen verified")
    else: test.fail("Lithotripsy Bladder Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JAH_QPushButton))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Pehme_kude_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Aurustamine_Hemostaas_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EDASI_WizardApplyButton))
    mouseClick(waitForObject(names.apollo_lbHeader_QLabel), 65, 5, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 17, 27, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbHeader_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton),
            waitForObject(names.centralWidget_pbCwMode_QToolButton),
            waitForObjectExists(names.aivComboBoxPopup_Aurustamine_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaas_QModelIndex)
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
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel_4), 74, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbHeader_QLabel), 107, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPower_QLabel), 61, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.centralWidget_lbPulseWidth_QLabel), 150, 30, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2))
    clickButton(waitForObject(names.centralWidget_pbCwMode_QToolButton_2))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2), 43, 16, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.centralWidget_lbHeader_QLabel_4),
            waitForObject(names.centralWidget_lbHeader_QLabel),
            waitForObject(names.centralWidget_lbPower_QLabel),
            waitForObject(names.centralWidget_lbPulseWidth_QLabel),
            waitForObject(names.centralWidget_pbPulsedMode_QToolButton_2),
            waitForObject(names.centralWidget_pbCwMode_QToolButton_2),
            waitForObjectExists(names.aivComboBoxPopup_Aurustamine_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaas_QModelIndex)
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
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Aurustamine_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Aurustamine_QModelIndex).text, "Aurustamine")
    if (waitForObjectExists(names.aivComboBoxPopup_Aurustamine_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Aurustamine_QModelIndex).text) == "Aurustamine"): 
        test.passes("Soft Tissue Vaporize Adv Screen verified")
    else: test.fail("Soft Tissue Vaporize Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JAH_QPushButton))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Pehme_kude_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Kasvaja_Hemostaas_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EDASI_WizardApplyButton))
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
            waitForObjectExists(names.aivComboBoxPopup_Kasvaja_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaas_QModelIndex)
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
            waitForObjectExists(names.aivComboBoxPopup_Kasvaja_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaas_QModelIndex)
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
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Kasvaja_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Kasvaja_QModelIndex).text, "Kasvaja")
    if (waitForObjectExists(names.aivComboBoxPopup_Kasvaja_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Kasvaja_QModelIndex).text) == "Kasvaja"): 
        test.passes("Soft Tissue Tumor Adv Screen verified")
    else: test.fail("Soft Tissue Tumor Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JAH_QPushButton))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Pehme_kude_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Sissel_ige_Hemostaas_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EDASI_WizardApplyButton))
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
            waitForObjectExists(names.aivComboBoxPopup_Sissel_ige_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaas_QModelIndex)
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
            waitForObjectExists(names.aivComboBoxPopup_Sissel_ige_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaas_QModelIndex)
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
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Sissel_ige_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Sissel_ige_QModelIndex).text, "Sisselõige")
    if (waitForObjectExists(names.aivComboBoxPopup_Sissel_ige_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Sissel_ige_QModelIndex).text) == "Sisselõige"): 
        test.passes("Soft Tissue Incision Adv Screen verified")
    else: test.fail("Soft Tissue Incision Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 14, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JAH_QPushButton))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Eesn_rme_healoomuline_h_perplaasia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukleatsioon_Hemostaas_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EDASI_WizardApplyButton))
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
            waitForObjectExists(names.aivComboBoxPopup_Enukleatsioon_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaas_QModelIndex)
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
            waitForObjectExists(names.aivComboBoxPopup_Enukleatsioon_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostaas_QModelIndex)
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
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enukleatsioon_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enukleatsioon_QModelIndex).text, "Enukleatsioon")
    if (waitForObjectExists(names.aivComboBoxPopup_Enukleatsioon_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Enukleatsioon_QModelIndex).text) == "Enukleatsioon"): 
        test.passes("BPH Enucleation Hemostasis Adv Screen verified")
    else: test.fail("BPH Enucleation Hemostasis Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JAH_QPushButton))
    
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Eesn_rme_healoomuline_h_perplaasia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enukleatsioon_V_ike_v_imsus_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EDASI_WizardApplyButton))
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
            waitForObjectExists(names.aivComboBoxPopup_Enukleatsioon_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_V_ike_v_imsus_QModelIndex)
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
            waitForObjectExists(names.aivComboBoxPopup_Enukleatsioon_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_V_ike_v_imsus_QModelIndex)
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
    test.compare(waitForObjectExists(names.aivComboBoxPopup_V_ike_v_imsus_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_V_ike_v_imsus_QModelIndex).text, "Väike võimsus")
    if (waitForObjectExists(names.aivComboBoxPopup_V_ike_v_imsus_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_V_ike_v_imsus_QModelIndex).text) == "Väike võimsus"): 
        test.passes("BPH Enucleation Low power Adv Screen verified")
    else: test.fail("BPH Enucleation Low power Adv Screen verification failed")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 49, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_JAH_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Neer_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_EDASI_WizardApplyButton))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    mouseClick(waitForObject(names.apollo_TextLabel_QLabel), 219, 59, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Kas sulgeda abiliserežiim?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Kas sulgeda abiliserežiim?": 
        test.passes("Exit Assistant mode? popup verified")
    else: test.fail("Exit Assistant mode? popup verification failed")
    validate_localization(
        objects=[
           waitForObjectExists(names.apollo_TextLabel_QLabel),
           waitForObjectExists(names.apollo_JAH_QPushButton),
           waitForObjectExists(names.apollo_EI_QPushButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Exit Assistant mode?",
            "YES",
            "NO"
        ],
    )
    
    clickButton(waitForObject(names.apollo_JAH_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Kas kinnitada sulgemine?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Kas kinnitada sulgemine?": 
        test.passes("Confirm Exit? popup is verified")
    else: test.fail("Confirm Exit? popup verification failed")
    clickButton(waitForObject(names.apollo_JAH_QPushButton))
    
