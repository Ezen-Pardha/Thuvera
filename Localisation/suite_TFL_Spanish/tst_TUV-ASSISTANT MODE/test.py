# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 99, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Español (Spain)"), 190, 26, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_S_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 635, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_TIPO_DE_TRATAMIENTO_WizardTitle), 184, 18, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.frWizardPlace_TIPO_DE_TRATAMIENTO_WizardTitle),
            waitForObject(names.frWizardPlace_Litotricia_WizardButton),
            waitForObject(names.frWizardPlace_Tejido_blando_WizardButton),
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
    
    clickButton(waitForObject(names.frWizardPlace_Litotricia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tejido_blando_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_HPB_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Litotricia_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_UBICACI_N_WizardTitle),
            waitForObject(names.frWizardPlace_TAMA_O_DE_PIEDRA_MM_WizardTitle),
            waitForObject(names.frWizardPlace_DENSIDAD_DE_PIEDRA_HU_WizardTitle),
            waitForObject(names.frWizardPlace_Ri_n_WizardButton),
            waitForObject(names.frWizardPlace_Ur_ter_WizardButton),
            waitForObject(names.frWizardPlace_Vejiga_WizardButton)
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
    
    mouseClick(waitForObject(names.frWizardPlace_UBICACI_N_WizardTitle), 144, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_TAMA_O_DE_PIEDRA_MM_WizardTitle), 81, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_DENSIDAD_DE_PIEDRA_HU_WizardTitle), 111, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Ri_n_WizardButton))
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
    
    clickButton(waitForObject(names.frWizardPlace_Peque_a_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mediana_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Grande_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Se_desconoce_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Blanda_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Mediana_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Dura_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ur_ter_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vejiga_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Peque_a_6_WizardButton),
            waitForObject(names.frWizardPlace_Mediana_6_10_WizardButton),
            waitForObject(names.frWizardPlace_Grande_10_WizardButton),
            waitForObject(names.frWizardPlace_Se_desconoce_WizardButton),
            waitForObject(names.frWizardPlace_Blanda_500_WizardButton),
            waitForObject(names.frWizardPlace_Mediana_500_1000_WizardButton),
            waitForObject(names.frWizardPlace_Dura_1000_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_UBICACI_N_WizardTitle).text), "UBICACIÓN")
    if str(waitForObjectExists(names.frWizardPlace_UBICACI_N_WizardTitle).text) == "UBICACIÓN": 
        test.passes("Assistant Lithotripsy Screen verified")
    else: test.fail("Assistant Lithotripsy Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_Tejido_blando_WizardButton))
    mouseClick(waitForObject(names.frWizardPlace_PEDAL_IZQUIERDO_PEDAL_DERECHO_WizardTitle), 121, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frWizardPlace_PEDAL_IZQUIERDO_PEDAL_DERECHO_WizardTitle), 361, 13, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frWizardPlace_Evaporaci_n_Hemostasis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumor_Hemostasis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Incisi_n_Hemostasis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Evaporaci_n_Hemostasis_WizardButton))  
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_PEDAL_IZQUIERDO_PEDAL_DERECHO_WizardTitle),
            waitForObject(names.frWizardPlace_PEDAL_IZQUIERDO_PEDAL_DERECHO_WizardTitle),
            waitForObject(names.frWizardPlace_Evaporaci_n_Hemostasis_WizardButton),
            waitForObject(names.frWizardPlace_Tumor_Hemostasis_WizardButton),
            waitForObject(names.frWizardPlace_Incisi_n_Hemostasis_WizardButton),
            waitForObject(names.frWizardPlace_Evaporaci_n_Hemostasis_WizardButton)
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

    test.compare(str(waitForObjectExists(names.frWizardPlace_Evaporaci_n_Hemostasis_WizardButton).text), "Evaporación|Hemostasis")
    if str(waitForObjectExists(names.frWizardPlace_Evaporaci_n_Hemostasis_WizardButton).text) == "Evaporación|Hemostasis": 
        test.passes("Assistant Soft Tissue Screen verified")
    else: test.fail("Assistant Soft Tissue Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_HPB_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enucleaci_n_Hemostasis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Enucleaci_n_Potencia_baja_WizardButton))
    validate_localization(
        objects=[
            waitForObject(names.frWizardPlace_Enucleaci_n_Hemostasis_WizardButton),
            waitForObject(names.frWizardPlace_Enucleaci_n_Potencia_baja_WizardButton),
            waitForObject(names.frWizardPlace_AVANZAR_WizardApplyButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Enucleation",
            "Low Power",
            "ADVANCE"
        ],
    )

    test.compare(str(waitForObjectExists(names.frWizardPlace_Enucleaci_n_Potencia_baja_WizardButton).text), "Enucleación|Potencia baja")
    if str(waitForObjectExists(names.frWizardPlace_Enucleaci_n_Potencia_baja_WizardButton).text) == "Enucleación|Potencia baja": 
        test.passes("Assistant BPH Screen verified")
    else: test.fail("Assistant BPH Screen verification failed")
    clickButton(waitForObject(names.frWizardPlace_AVANZAR_WizardApplyButton))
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
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Enucleación"), 220, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 26, 24, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Enucleaci_n_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Potencia_baja_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Polvo_de_ri_n_alto_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Polvo_de_ri_n_bajo_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Trozo_de_ri_n_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_ri_n_alto_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_ri_n_bajo_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ur_ter_fragmento_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Polvo_de_ur_ter_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_vejiga_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_COAGULACI_N_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enucleaci_n_de_pr_stata_alta_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Enucleaci_n_de_pr_stata_baja_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Evaporaci_n_de_tejidos_impulsos_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Evaporaci_n_de_tejidos_OC_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Ablaci_n_extirpaci_n_de_tumor_QModelIndex)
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

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enucleaci_n_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enucleaci_n_QModelIndex).text, "Enucleación")
    if (waitForObjectExists(names.aivComboBoxPopup_Enucleaci_n_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Enucleaci_n_QModelIndex).text) == "Enucleación"): 
        test.passes("BPH Adv Screen verified")
    else: test.fail("BPH Adv Screen verification failed")
    
    mouseClick(waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin), 289, 25, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_S_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotricia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ri_n_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZAR_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 31, 23, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_ri_n_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Polvo_de_ri_n_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Kidney Fragment",
            "Kidney Dust"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_ri_n_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_ri_n_QModelIndex).text, "Fragmento de riñón")
    if (waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_ri_n_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Fragmento_de_ri_n_QModelIndex).text) == "Fragmento de riñón"): 
        test.passes("Lithotripsy Kidney Adv Screen Verified")
    else: test.fail("Lithotripsy Kidney Adv Screen Verification failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 10, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_S_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotricia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ur_ter_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZAR_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 28, 32, Qt.NoModifier, Qt.LeftButton)      
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Ur_ter_fragmento_QModelIndex_2),
            waitForObjectExists(names.aivComboBoxPopup_Polvo_de_ur_ter_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Ureter Fragment",
            "Ureter Dust"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ur_ter_fragmento_QModelIndex_2).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ur_ter_fragmento_QModelIndex_2).text, "Uréter fragmento")
    if (waitForObjectExists(names.aivComboBoxPopup_Ur_ter_fragmento_QModelIndex_2).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Ur_ter_fragmento_QModelIndex_2).text) == "Uréter fragmento"): 
        test.passes("Lithotripsy Ureter Adv Screen Verified")
    else: test.fail("Lithotripsy Ureter Adv Screen Verification Failed")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 33, 29, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_S_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotricia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vejiga_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZAR_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox), 396, 19, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Fragmentaci_n_de_la_vejiga_QModelIndex) 
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Bladder Fragmentation"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmentaci_n_de_la_vejiga_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Fragmentaci_n_de_la_vejiga_QModelIndex).text, "Fragmentación de la vejiga")
    if (waitForObjectExists(names.aivComboBoxPopup_Fragmentaci_n_de_la_vejiga_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Fragmentaci_n_de_la_vejiga_QModelIndex).text) == "Fragmentación de la vejiga"): 
        test.passes("Lithotripsy Bladder Adv screen verified")
    else: test.fail("Lithotripsy Bladder Adv screen screen verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 20, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_S_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tejido_blando_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Evaporaci_n_Hemostasis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZAR_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 30, 30, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
            waitForObjectExists(names.aivComboBoxPopup_Evaporaci_n_QModelIndex),
            waitForObjectExists(names.aivComboBoxPopup_Hemostasis_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Vaporize",
            "Hemostasis"
        ],
    )

    test.compare(waitForObjectExists(names.aivComboBoxPopup_Evaporaci_n_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Evaporaci_n_QModelIndex).text, "Evaporación")
    if (waitForObjectExists(names.aivComboBoxPopup_Evaporaci_n_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Evaporaci_n_QModelIndex).text) == "Evaporación"): 
        test.passes("Soft Tissue Vaporize Adv verified")
    else: test.fail("Soft Tissue Vaporize Adv verification failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 35, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_S_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tejido_blando_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Tumor_Hemostasis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZAR_WizardApplyButton))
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
    clickButton(waitForObject(names.question_S_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Tejido_blando_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Incisi_n_Hemostasis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZAR_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel), 23, 28, Qt.NoModifier, Qt.LeftButton)
    validate_localization(
        objects=[
           waitForObjectExists(names.aivComboBoxPopup_Incisi_n_QModelIndex)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Incision"
        ],
    )
    
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Incisi_n_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Incisi_n_QModelIndex).text, "Incisión")
    if (waitForObjectExists(names.aivComboBoxPopup_Incisi_n_QModelIndex).backgroundColor == "#FFD69B55" 
        and str(waitForObjectExists(names.aivComboBoxPopup_Incisi_n_QModelIndex).text) == "Incisión"): 
        test.passes("Soft Tissue Incision Adv Screen Verified")
    else: test.fail("Soft Tissue Incision Adv Screen Verification Failed")
    
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel), 8, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_S_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_Litotricia_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Ri_n_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_AVANZAR_WizardApplyButton))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    mouseClick(waitForObject(names.apollo_TextLabel_QLabel), 219, 59, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "¿Salir del modo de asistente?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "¿Salir del modo de asistente?": 
        test.passes("¿Salir del modo de asistente? popup verified")
    else: test.fail("¿Salir del modo de asistente? popup verification failed")
    validate_localization(
        objects=[
           waitForObjectExists(names.apollo_TextLabel_QLabel),
           waitForObjectExists(names.apollo_S_QPushButton),
           waitForObjectExists(names.apollo_NO_QPushButton)
        ],
        screen_name="ASSISTANT MODE",
        expected_strings=[
            "Exit Assistant mode?",
            "YES",
            "NO"
        ],
    )
    
    clickButton(waitForObject(names.apollo_S_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "¿Confirma que desea salir?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "¿Confirma que desea salir?": 
        test.passes("¿Confirma que desea salir? popup is verified")
    else: test.fail("¿Confirma que desea salir? popup verification failed")
    clickButton(waitForObject(names.question_S_QPushButton))
    
