# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 235, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Ελληνικά (Greece)"), 180, 35, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 591, 21, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(

        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.o_HeaderViewItem_4),
            waitForObject(names.o_HeaderViewItem_5),
            waitForObject(names.o_HeaderViewItem_6),
            waitForObject(names.o_HeaderViewItem_7),
            waitForObject(names.o_HeaderViewItem_8),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Νεφρική σκόνη (Υψηλή)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Νεφρική σκόνη (Χαμηλή)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Νεφρό με εμφάνιση ποπ-κορν"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Τμήμα λίθου νεφρού (Υψηλό)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Τμήμα λίθου νεφρού (Χαμηλό)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ουρητήρας (Θραύσμα λίθου)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Σκόνη (μικροθραύσματα λίθου) στον ουρητήρα"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Θραύσμα λίθου στην κύστη"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAG (ΠΗΞΗ)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Εκπυρήνιση προστάτη (Υψηλή)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Εκπυρήνιση προστάτη (Χαμηλή)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Εξάχνωση ιστού (Παλμική)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Εξάχνωση ιστού (CW)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Καυτηριασμός/Εκτομή όγκου ")
            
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
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "ΠΡΟΕΠΙΛΟΓΕΣ")
    if str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text) == "ΠΡΟΕΠΙΛΟΓΕΣ": 
        test.passes("PRESETS Screen verified")
    else: test.fail("PRESETS Screen verification failed")
