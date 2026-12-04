# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 99, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "latviešu valoda (Latvia)"), 168, 31, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 591, 21, Qt.NoModifier, Qt.LeftButton)
    
    validate_localization(

        objects=[
            
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.iEPRIEK_IESTAT_TS_NOSAUKUMS_HeaderViewItem),
            waitForObject(names.eNER_IJA_HeaderViewItem),
            waitForObject(names.bIE_UMS_HeaderViewItem),
            waitForObject(names.jAUDA_HeaderViewItem),
            waitForObject(names.pULSA_PLATUMS_HeaderViewItem),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Nieru putekļi (augsts)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Nieru putekļi (zems)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Nieru pārkaļķošanās"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Nieru fragmenti (augsts)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Nieru fragmenti (zems)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Urīnvads (fragmenti)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Urīnvada putekļi"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Urīnpūšļa fragments"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAG (koagulācijas tests)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prostatas enukleācija (augsta)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prostatas enukleācija (zema)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Audu iztvaikošana (pulsējoša)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Audu iztvaikošana (CW)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Audzēja ablācija/izgriešana ")
            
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

    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "IEPRIEKŠIESTATĪJUMI")
    if str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text) == "IEPRIEKŠIESTATĪJUMI": 
        test.passes("PRESETS Screen verified")
    else: test.fail("PRESETS Screen verification failed")
