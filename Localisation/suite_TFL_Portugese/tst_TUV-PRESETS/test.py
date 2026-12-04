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
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 591, 21, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(

        objects=[
            
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.nOME_DA_PREDEFINI_O_HeaderViewItem),
            waitForObject(names.eNERGIA_HeaderViewItem),
            waitForObject(names.fREQU_NCIA_HeaderViewItem),
            waitForObject(names.pOT_NCIA_HeaderViewItem),
            waitForObject(names.lARGURA_DO_IMPULSO_HeaderViewItem),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Pó dos rins (elevado)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Pó dos rins (Baixo)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Cistos renais"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragmento de rim (Alto)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragmento de rim (Baixo)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ureter (Fragmento)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Pó de ureter"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragmento de bexiga"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAG"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enucleação da próstata (Alta)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enucleação da próstata (Baixa)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporização de tecidos (Pulsado)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporização de tecidos (CW)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ablação/Excisão de tumores ")
            
        ],

        screen_name="PRESETS",

        expected_strings=[  
            
            "PRESETS",
            "PRESET NAME",
            "ENERGY",
            "FREQUENCY",
            "POWER",
            "PULSE WIDTH",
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
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "PREDEFINIÇÕES")
    if str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text) == "PREDEFINIÇÕES": 
        test.passes("PRESETS Screen verified")
    else: test.fail("PRESETS Screen verification failed")
