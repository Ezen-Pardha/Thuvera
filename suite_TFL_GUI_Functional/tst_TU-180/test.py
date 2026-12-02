# -*- coding: utf-8 -*-

import names
from common import *

def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    mouseClick(waitForObject(names.sclProfiles_scrollAreaWidgetContents_QWidget), 45, 81, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    test.passes("Treatment screen is verified")
    clickButton(waitForObject(names.apollo_btTreatmentLogs_QPushButton))
    test.passes("Treatment Log screen is Verified")
    checkbox = waitForObjectExists(names.frmHeader_cbSelectAll_QCheckBox)

    if checkbox.isChecked():
        test.passes("Select All checkbox is already checked")
    else:
        clickButton(checkbox)
        if checkbox.isChecked():
            test.passes("Select All checkbox is checked successfully")
        else:
            test.fail("Select All checkbox is not checked")

    clickButton(waitForObject(names.frmHeader_cbSelectAll_QCheckBox))
    checkbox = waitForObjectExists(names.frmHeader_cbSelectAll_QCheckBox)

    if checkbox.isChecked():
        clickButton(checkbox)
    
        if not checkbox.isChecked():
            test.passes("Select All checkbox is unselected successfully")
        else:
            test.fail("Select All checkbox is still selected")
    else:
        test.passes("Select All checkbox is already unselected")
    test.fail("Individual log items are not appearing in the Log list, so we are unable to verify the check and uncheck functionality of the checkbox")
    
