# -*- coding: utf-8 -*-
 
import names
from squish import *
from common import *
 
def main():
 
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 383, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Svenska (Sweden)"), 124, 32, Qt.NoModifier, Qt.LeftButton)
    
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))

    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "FÖRINSTÄLLNINGAR")
    test.compare(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).visible, True)
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).windowIconText), "")
    test.log("Presets Screen Verification")
    
    validate_localization(
        objects=[
 
                waitForObject(names.apollo_lbScreenTitle_QLabel),
                waitForObject(names.f_RINST_LLNINGSNAMN_HeaderViewItem),
                waitForObject(names.eNERGI_HeaderViewItem),
                waitForObject(names.fREKVENS_HeaderViewItem),
                waitForObject(names.eNERGI_HeaderViewItem_2),
                waitForObject(names.pULSBREDD_HeaderViewItem),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Njurgrus (Hög)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Njurgrus (Låg)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Njurpopcorn"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Njurfragment (Hög)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Njurfragment (Låg)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Urinledare (Fragment)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Urinledargrus"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Blåsfragment"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "KOAG"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prostataenukleation (Hög)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prostataenukleation (Låg)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporisera vävnad (Pulsstyrd)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporisera vävnad (CW)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Tumörablation/Excision "),
                
        ],
        screen_name="Presets Screen",
        expected_strings=[
            "PRESETS",
            "PRESET NAME",
            "ENERGY",
            "FREQUENCY",
            "POWER",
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
            "Tumor Ablation/Excision",
        ],
    )
