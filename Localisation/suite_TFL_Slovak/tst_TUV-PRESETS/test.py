# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 161, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Slovenčina (Slovakia)"), 170, 31, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))

    validate_localization(

        objects=[
            
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.n_ZOV_PREDBE_N_HO_NASTAVENIA_HeaderViewItem),
            waitForObject(names.eNERGIA_HeaderViewItem),
            waitForObject(names.fREKVENCIA_HeaderViewItem),
            waitForObject(names.v_KON_HeaderViewItem),
            waitForObject(names.o_RKA_PULZU_HeaderViewItem),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Drť obličkových kameňov (vysoká)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Drť obličkových kameňov (nízka)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Zmes drti a fragmentov obličkových kameňov"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragment obličkových kameňov (vysoký)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragment obličkových kameňov (nízky)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Močovod (fragment)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Drť v močovode"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragment v mechúri"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "KOAG"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enukleát prostaty (vysoký)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enukleát prostaty (nízky)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Odpariť tkanivo (pulzne)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Odpariť tkanivo (CW)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ablácia/excízia nádoru ")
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
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "PREDBEŽNÉ NASTAVENIA")
    if str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text) == "PREDBEŽNÉ NASTAVENIA": 
        test.passes("PRESETS Screen verified")
    else: test.fail("PRESETS Screen verification failed")
