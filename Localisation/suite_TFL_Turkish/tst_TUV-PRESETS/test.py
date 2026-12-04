# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 219, 51, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Türkçe (Turkey)"), 41, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    
    validate_localization(

        objects=[
            
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.pULS_GEN_L_HeaderViewItem),
            waitForObject(names.g_HeaderViewItem),
            waitForObject(names.fREKANS_HeaderViewItem),
            waitForObject(names.eNERJ_HeaderViewItem),
            waitForObject(names.o_N_AYA_ADI_HeaderViewItem),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Böbrek Tozu (Yüksek)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Böbrek Tozu (Düşük)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Böbrek Mısırı"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Böbrek Parçası (Yüksek)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Böbrek Parçası (Düşük)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Üreter (Parça)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Üreter Tozu"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Mesane Parçası"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAG"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prostat Enükleat (Yüksek)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Prostat Enükleat (Düşük)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Doku Vaproizasyonu (Pulslu)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Doku Vaproizasyonu (CW)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "Tümör Ablasyonu/Eksizyonu ")
            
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
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "ÖN AYARLAR")
    if str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text) == "ÖN AYARLAR": 
        test.passes("PRESETS Screen verified")
    else: test.fail("PRESETS Screen verification failed")
