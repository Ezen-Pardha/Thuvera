# -*- coding: utf-8 -*-

import names
from common import*

def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    clickButton(waitForObject(names.apollo_btTreatmentLogs_QPushButton))
    button_text = str(waitForObjectExists(names.apollo_pbDownload_QPushButton).text).strip()

    if button_text == "DOWNLOAD":
        test.passes("Download button is verified successfully")
    else:
        test.fail("Download button verification failed. Expected: 'DOWNLOAD', Actual: '{}'".format(button_text))
    
