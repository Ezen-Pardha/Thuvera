# -*- coding: utf-8 -*-
 
import names
from squish import *
from common import *
 
def main():
 
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 467, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Magyar (Hungary)"), 97, 37, Qt.NoModifier, Qt.LeftButton)  
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
 
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "ELŐBEÁLLÍTÁSOK")
    test.compare(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).visible, True)
    test.log("Presets Screen Verification")
    validate_localization(
        objects=[
 
        waitForObject(names.apollo_lbScreenTitle_QLabel),
        waitForObject(names.eL_BE_LL_T_S_NEVE_HeaderViewItem),
        waitForObject(names.eNERGIA_HeaderViewItem),
        waitForObject(names.fREKVENCIA_HeaderViewItem),
        waitForObject(names.tELJES_TM_NY_HeaderViewItem),
        waitForObject(names.iMPULZUSSZ_LESS_G_HeaderViewItem),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vesekőpor (magas)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vesekőpor (alacsony)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vesekő popcorn"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vesekő törmelék (magas)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vesekő törmelék (alacsony)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Uréter (törmelék)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Uréterpor"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Húgyhólyag törmelék"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "KOAG"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prosztata enukleáció (magas)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prosztata enukleáció (alacsony)"),
        waitForObject(names.apollo_tvPresets_PresetsTable),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Szövegelpárologtatás (impulzusos)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Szövegelpárologtatás (folytonos)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Tumor ablatio/excisio "),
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