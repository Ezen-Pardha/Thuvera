# -*- coding: utf-8 -*-
 
import names
from squish import *
from common import *
 
def main():
 
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 465, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "română (Romania)"), 118, 28, Qt.NoModifier, Qt.LeftButton)
   
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))

    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "PRESETĂRI")
    test.compare(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).visible, True)
    test.log("Presets Screen Verification")
    
    validate_localization(
        objects=[
 
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.nUME_PRESETAT_HeaderViewItem),
            waitForObject(names.eNERGIE_HeaderViewItem),
            waitForObject(names.fRECVEN_HeaderViewItem),
            waitForObject(names.pUTERE_HeaderViewItem),
            waitForObject(names.dURATA_IMPULSURILOR_HeaderViewItem),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Praf de calculi renali (Nivel înalt)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Praf de calculi renali (Nivel scăzut)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Popcorn renal"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragment renal (Nivel înalt)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragment renal (Nivel scăzut)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ureter (Fragment)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Praf ureteral"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragment în vezică urinară"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAG"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enucleat prostată (Nivel înalt)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enucleat prostată (Nivel scăzut)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporizare țesut (pulsatil)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporizare țesut (CW)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ablația/excizia tumorii "),
            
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
