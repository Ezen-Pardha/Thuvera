# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 316, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Português (Portugal)"), 182, 31, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_SIM_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 635, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_TIPO_DE_TRATAMENTO_WizardTitle), 184, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_TIPO_DE_TRATAMENTO_WizardTitle),
            waitForObject(names.frWizardPlace_Litotripsia_WizardButton),
            waitForObject(names.frWizardPlace_Tecido_mole_WizardButton),
            waitForObject(names.frWizardPlace_Hiperplasia_benigna_da_pr_stata_WizardButton)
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
    clickButton(waitForObject(names.frWizardPlace_Tecido_mole_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Hiperplasia_benigna_da_pr_stata_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_LOCALIZA_O_WizardTitle),
            waitForObject(names.frWizardPlace_TAMANHO_DA_PEDRA_MM_WizardTitle),
            waitForObject(names.frWizardPlace_DENSIDADE_DA_PEDRA_HU_WizardTitle),
            waitForObject(names.frWizardPlace_Rim_WizardButton),
            waitForObject(names.frWizardPlace_Ureter_WizardButton),
            waitForObject(names.frWizardPlace_Bexiga_WizardButton)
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
    
    mouseClick(waitForObject(names.frWizardPlace_LOCALIZA_O_WizardTitle), 144, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_TAMANHO_DA_PEDRA_MM_WizardTitle), 81, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_DENSIDADE_DA_PEDRA_HU_WizardTitle), 111, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Rim_WizardButton))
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
    
    clickButton(waitForObject(names.frWizardPlace_Pequeno_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_M_dio_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Grande_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Desconhecido_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mole_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_M_dio_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Duro_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ureter_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Bexiga_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Pequeno_6_WizardButton),
            waitForObject(names.frWizardPlace_M_dio_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Grande_10_WizardButton),
            waitForObject(names.frWizardPlace_Desconhecido_WizardButton),
            waitForObject(names.frWizardPlace_Mole_500_WizardButton),
            waitForObject(names.frWizardPlace_M_dio_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Duro_1000_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_LOCALIZA_O_WizardTitle).text), "LOCALIZAÇÃO")
    if str(waitForObjectExists(names.frWizardPlace_LOCALIZA_O_WizardTitle).text) == "LOCALIZAÇÃO": 
        test.passes("Assistant Lithotripsy Screen verified")
    else: test.fail("Assistant Lithotripsy Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_Tecido_mole_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_PEDAL_ESQUERDO_PEDAL_DIREITO_WizardTitle), 121, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_PEDAL_ESQUERDO_PEDAL_DIREITO_WizardTitle), 361, 13, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Vaporizar_Hem_stase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumor_Hem_stase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Incis_o_Hem_stase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporizar_Hem_stase_WizardButton))  
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_PEDAL_ESQUERDO_PEDAL_DIREITO_WizardTitle),
            waitForObject(names.frWizardPlace_PEDAL_ESQUERDO_PEDAL_DIREITO_WizardTitle),
            waitForObject(names.frWizardPlace_Vaporizar_Hem_stase_WizardButton),
            waitForObject(names.frWizardPlace_Tumor_Hem_stase_WizardButton),
            waitForObject(names.frWizardPlace_Incis_o_Hem_stase_WizardButton),
            waitForObject(names.frWizardPlace_Vaporizar_Hem_stase_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_Vaporizar_Hem_stase_WizardButton).text), "Vaporizar|Hemóstase")
    if str(waitForObjectExists(names.frWizardPlace_Vaporizar_Hem_stase_WizardButton).text) == "Vaporizar|Hemóstase": 
        test.passes("Assistant Soft Tissue Screen verified")
    else: test.fail("Assistant Soft Tissue Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_Hiperplasia_benigna_da_pr_stata_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enuclea_o_Hem_stase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enuclea_o_Pot_ncia_baixa_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Enuclea_o_Hem_stase_WizardButton),
            waitForObject(names.frWizardPlace_Enuclea_o_Pot_ncia_baixa_WizardButton),
            waitForObject(names.frWizardPlace_AVAN_O_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    test.compare(str(waitForObjectExists(names.frWizardPlace_Enuclea_o_Pot_ncia_baixa_WizardButton).text), "Enucleação|Potência baixa")
    if str(waitForObjectExists(names.frWizardPlace_Enuclea_o_Pot_ncia_baixa_WizardButton).text) == "Enucleação|Potência baixa": 
        test.passes("Assistant BPH Screen verified")
    else: test.fail("Assistant BPH Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_AVAN_O_WizardApplyButton))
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
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Enucleação"), 163, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Enuclea_o_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Pot_ncia_baixa_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_P_dos_rins_elevado_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_P_dos_rins_Baixo_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Cistos_renais_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_rim_Alto_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_rim_Baixo_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragmento_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_P_de_ureter_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_bexiga_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAG_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enuclea_o_da_pr_stata_Alta_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enuclea_o_da_pr_stata_Baixa_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporiza_o_de_tecidos_Pulsado_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Vaporiza_o_de_tecidos_CW_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Abla_o_Excis_o_de_tumores_QModelIndex)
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

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enuclea_o_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enuclea_o_QModelIndex).text, "Enucleação")
    if (waitForObjectExists(names.aivComboBoxPopup_Enuclea_o_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Enuclea_o_QModelIndex).text) == "Enucleação"): 
        test.passes("BPH Adv Screen verified")
    else: test.fail("BPH Adv Screen verification failed")
    
    mouseClick(waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin), 289, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_SIM_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Rim_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVAN_O_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_rim_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_P_dos_rins_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_rim_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_rim_QModelIndex).text, "Fragmento de rim")
    if (waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_rim_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_rim_QModelIndex).text) == "Fragmento de rim"): 
        test.passes("Lithotripsy Kidney Adv Screen Verified")
    else: test.fail("Lithotripsy Kidney Adv Screen Verification failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_SIM_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ureter_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVAN_O_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 28, 32, Qt.NoModifier, Qt.LeftButton)      
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragmento_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_P_de_ureter_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragmento_QModelIndex_2).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragmento_QModelIndex_2).text, "Ureter Fragmento")
    if (waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragmento_QModelIndex_2).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragmento_QModelIndex_2).text) == "Ureter Fragmento"): 
        test.passes("Lithotripsy Ureter Adv Screen Verified")
    else: test.fail("Lithotripsy Ureter Adv Screen Verification Failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 33, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_SIM_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Bexiga_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVAN_O_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox), 396, 19, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Fragmenta_o_da_bexiga_QModelIndex) 
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmenta_o_da_bexiga_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmenta_o_da_bexiga_QModelIndex).text, "Fragmentação da bexiga")
    if (waitForObjectExists(names.aivComboBoxPopup_Fragmenta_o_da_bexiga_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Fragmenta_o_da_bexiga_QModelIndex).text) == "Fragmentação da bexiga"): 
        test.passes("Lithotripsy Bladder Adv screen verified")
    else: test.fail("Lithotripsy Bladder Adv screen screen verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_SIM_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tecido_mole_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporizar_Hem_stase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVAN_O_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 30, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Vaporizar_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hem_stase_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporizar_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporizar_QModelIndex).text, "Vaporizar")
    if (waitForObjectExists(names.aivComboBoxPopup_Vaporizar_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Vaporizar_QModelIndex).text) == "Vaporizar"): 
        test.passes("Soft Tissue Vaporize Adv verified")
    else: test.fail("Soft Tissue Vaporize Adv verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_SIM_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tecido_mole_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumor_Hem_stase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVAN_O_WizardApplyButton))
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
    clickButton(waitForObject(names.question_SIM_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tecido_mole_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Incis_o_Hem_stase_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVAN_O_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 28, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Incis_o_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Incis_o_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Incis_o_QModelIndex).text, "Incisão")
    if (waitForObjectExists(names.aivComboBoxPopup_Incis_o_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Incis_o_QModelIndex).text) == "Incisão"): 
        test.passes("Soft Tissue Incision Adv Screen Verified")
    else: test.fail("Soft Tissue Incision Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 8, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_SIM_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotripsia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Rim_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVAN_O_WizardApplyButton))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    mouseClick(waitForObject(names.apollo_TextLabel_QLabel), 219, 59, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Sair do modo Assistente?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Sair do modo Assistente?": 
        test.passes("Sair do modo Assistente? popup verified")
    else: test.fail("Sair do modo Assistente? popup verification failed")
    validate_localization(
        objects=[
           waitForObjectExists(names.apollo_TextLabel_QLabel),
           waitForObjectExists(names.apollo_SIM_QPushButton),
           waitForObjectExists(names.apollo_N_O_QPushButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Exit Assistant mode?",
            "YES",
            "NO"
        ],
    )
    
    clickButton(waitForObject(names.apollo_SIM_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Confirmar a saída?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Confirmar a saída?": 
        test.passes("Confirmar a saída? popup is verified")
    else: test.fail("Confirmar a saída? popup verification failed")
    clickButton(waitForObject(names.apollo_SIM_QPushButton))
    
