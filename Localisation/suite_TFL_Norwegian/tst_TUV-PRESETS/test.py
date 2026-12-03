# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 421, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Norsk (Norway)"), 94, 21, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 591, 21, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(

        objects=[
            
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.nAVN_P_FORH_NDSINNSTILLING_HeaderViewItem),
            waitForObject(names.eNERGI_HeaderViewItem),
            waitForObject(names.fREKVENS_HeaderViewItem),
            waitForObject(names.eFFEKT_HeaderViewItem),
            waitForObject(names.pULSBREDDE_HeaderViewItem),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Nyrestøv (høy)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Nyrestøv (lav)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Nyre popcorn"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Nyrefragment (høy)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Nyrefragment (lav)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ureter (fragment)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ureterstøv"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Blærefragment"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "KOAG"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prostata enukleert (høy)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prostata enukleert (lav)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vevsvaporisering (pulset)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vevsvaporisering (CW)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Tumorablasjon/-eksisjon ")
            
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
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "FORHÅNDSINNSTILLINGER")
    if str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text) == "FORHÅNDSINNSTILLINGER": 
        test.passes("PRESETS Screen verified")
    else: test.fail("PRESETS Screen verification failed")
