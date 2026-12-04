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
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    
    validate_localization(

        objects=[

            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.nOMBRE_PREESTABLECIDO_HeaderViewItem),
            waitForObject(names.eNERG_A_HeaderViewItem),
            waitForObject(names.fRECUENCIA_HeaderViewItem),
            waitForObject(names.pOTENCIA_HeaderViewItem),
            waitForObject(names.aNCHO_DEL_IMPULSO_HeaderViewItem),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Polvo de riñón (alto)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Polvo de riñón (bajo)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Trozo de riñón"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragmento de riñón (alto)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragmento de riñón (bajo)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Uréter (fragmento)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Polvo de uréter"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragmento de vejiga"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAGULACIÓN"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enucleación de próstata (alta)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enucleación de próstata (baja)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Evaporación de tejidos (impulsos)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Evaporación de tejidos (OC)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ablación/extirpación de tumor ")
            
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
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "VALORES PREESTABLECIDOS")
    if str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text) == "VALORES PREESTABLECIDOS": 
        test.passes("PRESETS Screen verified")
    else: test.fail("PRESETS Screen verification failed")
