# -*- coding: utf-8 -*-
 
import names
from squish import *
from common import *
 
def main():
 
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 463, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "LLietuvių k\\. (Lithuania)"), 161, 32, Qt.NoModifier, Qt.LeftButton)
    
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    
    test.compare(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).visible, True)
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "IŠANKSTINĖS NUOSTATOS")

    test.log("Presets Screen Verification")
    validate_localization(
        objects=[
 
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.i_ANKSTIN_S_NUOSTATOS_VARDAS_HeaderViewItem),
            waitForObject(names.eNERGIJA_HeaderViewItem),
            waitForObject(names.dA_NIS_HeaderViewItem),
            waitForObject(names.gALIA_HeaderViewItem),
            waitForObject(names.iMPULSO_PLOTIS_HeaderViewItem),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Inkstų dulkės (didelė)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Inkstų dulkės (maža)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Smulkūs inkstų akmenys"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Inkstų fragmentai (didelė)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Inkstų fragmentai (maža)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Šlapimtakis (fragmentas)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Šlapimtakio dulkės"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Šlapimo pūslės fragmentas"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAG"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prostatos enukleacija (didelė)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prostatos enukleacija (maža)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Audinių išgarinimas (impulsinis)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Audinių išgarinimas (CW)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Naviko abliacija / ekscizija "),
     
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
