# -*- coding: utf-8 -*-
 
import names
from squish import *
from common import *
 
def main():
 
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 350, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "slovenščina (Slovenia)"), 112, 33, Qt.NoModifier, Qt.LeftButton)
   
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))

    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "PREDNASTAVITVE")
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).windowIconText), "")
    test.compare(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).visible, True)
    test.log("Presets Screen Verification")
    
    validate_localization(
        objects=[
 
                waitForObject(names.apollo_lbScreenTitle_QLabel),
                waitForObject(names.iME_PREDNASTAVITVE_HeaderViewItem),
                waitForObject(names.eNERGIJA_HeaderViewItem),
                waitForObject(names.fREKVENCA_HeaderViewItem),
                waitForObject(names.mO_HeaderViewItem),
                waitForObject(names.o_IRINA_PULZA_HeaderViewItem),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ledvični pesek (visoka)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ledvični pesek (nizka)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ledvični kamni"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Drobci ledvičnih kamnov (visoka)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Drobci ledvičnih kamnov (nizka)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Sečnica (fragmentacija)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Sečni pesek"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Drobci sečnih kamnov"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAG"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enukleacija prostate (visoka)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Enukleacija prostate (nizka)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporizacija tkiva (pulzno)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Vaporizacija tkiva (neprekinjeno)"),
                waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Ablacija/ekscizija tumorja "),
            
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
