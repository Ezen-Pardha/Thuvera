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
    clickButton(waitForObject(names.apollo_btHome_QPushButton))
    
    validate_localization(

        objects=[

            waitForObject(names.apollo_lbProfileTitle_QLabel),
            waitForObject(names.apollo_lbProfileName_QLabel),
            waitForObject(names.apollo_lbLasingTimeTitle_QLabel),
            waitForObject(names.apollo_lbTotalEnergyTitle_QLabel),
            waitForObject(names.apollo_lbFiberDiameterTitle_QLabel),
            waitForObject(names.apollo_lbUsesLeftTitle_QLabel),
            waitForObject(names.apollo_lbExpirationTitle_QLabel),
            
        ],

        screen_name="Top Navigation bar",

        expected_strings=[
            "DEFAULT",
            "PROFILE",
            "LASING TIME",
            "TOTAL Kj",
            "FIBER (μm)",
            "USES LEFT",
            "EXPIRATION"
        ],
    )

    test.compare(str(waitForObjectExists(names.apollo_lbProfileTitle_QLabel).text), "PROFILS")
    if str(waitForObjectExists(names.apollo_lbProfileTitle_QLabel).text) == "PROFILS": 
        test.passes("Top Navigation Bar verified")
    else: test.fail("Top Navigation Bar verification failed")

    
