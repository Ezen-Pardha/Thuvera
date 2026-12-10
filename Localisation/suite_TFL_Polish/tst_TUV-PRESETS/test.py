# -*- coding: utf-8 -*-
 
import names
from squish import *
from common import *
 
def main():
 
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 467, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Polski (Poland)"), 127, 20, Qt.NoModifier, Qt.LeftButton)
    
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))

    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "UST. WSTĘPNE")
    test.compare(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).visible, True)
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).windowIconText), "")
    test.log("Presets Screen Verification")
    
    validate_localization(
        objects=[
 
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.nAZWA_USTAWIENIA_HeaderViewItem),
            waitForObject(names.eNERGIA_HeaderViewItem),
            waitForObject(names.cZ_STOTLIWO_HeaderViewItem),
            waitForObject(names.mOC_HeaderViewItem),
            waitForObject(names.sZER_IMPULSU_HeaderViewItem),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Piasek w nerkach (wysoki)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Piasek w nerkach (niski)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Drobne kamienie nerkowe"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragment nerki (wysoki)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragment nerki (niski)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Moczowód (fragment)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Piasek w moczowodzie"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Fragment pęcherza moczowego"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAG"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enukleacja prostaty (wysoki)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enukleacja prostaty (niski)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Waporyzacja tkanki (pulsacyjny)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Waporyzacja tkanki (CW)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ablacja/wycięcie guza "),
     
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
