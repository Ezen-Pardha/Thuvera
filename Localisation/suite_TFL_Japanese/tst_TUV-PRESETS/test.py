# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 181, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "日本語 (Japan)"), 201, 40, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    
    validate_localization(

        objects=[
            waitForObject(names.apollo_lbScreenTitle_QLabel),
            waitForObject(names.o_HeaderViewItem_4),
            waitForObject(names.o_HeaderViewItem_5),
            waitForObject(names.o_HeaderViewItem_6),
            waitForObject(names.o_HeaderViewItem_7),
            waitForObject(names.o_HeaderViewItem_8),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "腎臓ダスティング (高)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "腎臓ダスティング (低)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "腎臓ポップコーン法"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "腎臓フラグメンテーション (高)_1"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "腎臓フラグメンテーション (高)_2"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "尿管 (フラグメンテーション)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "尿管ダスティング"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "膀胱フラグメンテーション"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "COAG"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "前立腺核出術 (高)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "前立腺核出術 (低)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "組織蒸散 (パルス波)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "組織蒸発 (連続波)"),
            waitForObjectItem(names.apollo_tvPresets_PresetsTable, "腫瘍アブレーション/切除")
            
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
    test.compare(str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text), "プリセット")
    if str(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).text) == "プリセット": 
        test.passes("PRESETS Screen verified")
    else: test.fail("PRESETS Screen verification failed")
