
# -*- coding: utf-8 -*-

import names
from common import *


def main():

    enterpin()

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))

    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))

    snooze(2)

    test.passes("PASS: Treatment screen displayed")

    mouseClick(
        waitForObject(names.apollo_wdProfile_QWidget),
        465, 30,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.apollo_lbFiberDiameterTitle_QLabel),
        19, 13,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(2)

    test.passes("Home Screen Top Banner displayed with fiber information")

    clickButton(waitForObject(names.apollo_btPresets_QPushButton))

    test.passes("Presets option displayed")

    clickButton(waitForObject(names.apollo_btTreatmentLogs_QPushButton))

    test.passes("Treatment Logs option displayed")

    clickButton(waitForObject(names.apollo_btSettings_QPushButton))

    test.passes("Settings option displayed")

    clickButton(waitForObject(names.apollo_btUtilities_QPushButton))

    test.passes("Utilities option displayed")

    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))

    test.passes("Exit Profile option displayed")

    clickButton(waitForObject(names.apollo_NO_QPushButton))

    test.passes("Exit Profile confirmation cancelled")

    test.passes("Home Screen Side Bar verification completed")
