# -*- coding: utf-8 -*-
 
import names
from squish import *
from common import *
 
def main():
 
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 470, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Italiano (Italy)"), 98, 47, Qt.NoModifier, Qt.LeftButton)
    
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "PREIMPOSTAZIONI")
    test.compare(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).visible, True)
    test.log("Presets Screen Verification")
    validate_localization(
        objects=[
 
        waitForObject(names.apollo_lbScreenTitle_QLabel),
        waitForObject(names.nOME_PREIMPOSTAZIONE_HeaderViewItem),
        waitForObject(names.eNERGIA_HeaderViewItem),
        waitForObject(names.fREQUENZA_HeaderViewItem),
        waitForObject(names.pOTENZA_HeaderViewItem),
        waitForObject(names.aMPIEZZA_IMPULSO_HeaderViewItem),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Renella (alta)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Renella (bassa)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Popcorn rene"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Frammento rene (alto)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Frammento rene (basso)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Uretere (frammento)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Sabbia uretere"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Frammento vescica"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAG"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enucleazione prostata (alta)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enucleazione prostata (bassa)"),
        waitForObject(names.apollo_tvPresets_PresetsTable),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporizzazione tessuto (pulsato)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporizzazione tessuto (CW)"),
        waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ablazione/escissione tumore "),

        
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
