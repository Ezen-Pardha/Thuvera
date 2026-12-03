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
    clickButton(waitForObject(names.apollo_btUtilities_QPushButton))
    clickButton(waitForObject(names.frmHeader_rbFiberInfo_QRadioButton))
    validate_localization(

        objects=[
            waitForObject(names.frmHeader_lbHeader_QLabel),
            waitForObject(names.stackedWidget_lbTitle_QLabel),
            waitForObject(names.stackedWidget_lbDiameterTitle_QLabel),
            waitForObject(names.stackedWidget_lbMaximumPowerTitle_QLabel),
            waitForObject(names.stackedWidget_lbUsesReminingTitle_QLabel),
            waitForObject(names.stackedWidget_lbSerialNumberTitle_QLabel),
            waitForObject(names.stackedWidget_lbExpirationDateTitle_QLabel)
            
        ],

        screen_name="FIBER INFORMATION",

        expected_strings=[
            "FIBER INFORMATION",
            "Currently inserted fiber information:",
            "FIBER CORE DIAMETER:",
            "MAXIMUM POWER / ENERGY:",
            "FIBER USES REMAINING:",
            "FIBER SERIAL NUMBER:",
            "EXPIRATION DATE:"
        
        ],
    ) 

    test.compare(str(waitForObjectExists(names.apollo_lbHeader_QLabel).text), "ŠĶIEDRAS INFORMĀCIJA")
    if str(waitForObjectExists(names.apollo_lbHeader_QLabel).text) == "ŠĶIEDRAS INFORMĀCIJA": 
        test.passes("FIBER INFORMATION Screen verified")
    else: test.fail("FIBER INFORMATION Screen verification failed")
    
            
