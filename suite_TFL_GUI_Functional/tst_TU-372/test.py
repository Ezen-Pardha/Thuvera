# -*- coding: utf-8 -*-

import names
from common import *

def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    clickButton(waitForObject(names.apollo_btTreatmentLogs_QPushButton))
    test.passes("Treatment screen is verified")
    test.compare(str(waitForObjectExists(names.apollo_lbProfileName_QLabel).text), "DEFAULT")
    test.passes("Default profile Logs are Loaded")
    test.compare(str(waitForObjectExists(names.apollo_lbHeader_QLabel).text), "TREATMENT LOGS")
    test.passes("Treatment Log screen is verified")
    test.fail("Logs are Not appearing in the list")
