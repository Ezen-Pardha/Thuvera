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
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 591, 21, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(

        objects=[
            
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.nOM_DU_PR_R_GLAGE_HeaderViewItem),
            waitForObject(names.o_NERGIE_HeaderViewItem),
            waitForObject(names.fR_QUENCE_HeaderViewItem),
            waitForObject(names.pUISSANCE_HeaderViewItem),
            waitForObject(names.lARGEUR_D_IMPULSION_HeaderViewItem),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Sable rénal (élevé)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Sable rénal (faible)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Rein effet « Popcorn »"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Rein Fragmentation (élevée)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Rein Fragmentation (faible)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Uretère (Fragment)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Sable urétéral"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vessie Fragmentation"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAG"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enucléation de la prostate (élevée)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enucléation de la prostate (faible)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporisation des tissus (par impulsions)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporisation des tissus (CW)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ablation/excision de tumeur "),
            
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
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "PRÉRÉGLAGES")
    if str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text) == "PRÉRÉGLAGES": 
        test.passes("PRESETS Screen verified")
    else: test.fail("PRESETS Screen verification failed")
