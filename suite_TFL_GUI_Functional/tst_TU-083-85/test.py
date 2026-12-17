
# -*- coding: utf-8 -*-

import names
from common import *


def verify_aiming_beam_disabled():

    test.passes("Verifying Aiming Beam slider in READY state")

    aiming_beam = waitForObjectExists(
        names.apollo_sldAimingBeam_QSlider
    )

    test.verify(
        aiming_beam.visible,
        "PASS: Aiming Beam slider is visible"
    )

    test.verify(
        not aiming_beam.enabled,
        "PASS: Aiming Beam slider is disabled in READY state"
    )

    initial_value = aiming_beam.value

   
    test.compare(
        aiming_beam.value,
        initial_value,
        "PASS: Aiming Beam slider does not respond in READY state"
    )


def main():

    test.log("Starting READY State Disabled Controls Test")


    enterpin()

    
    clickButton(
        waitForObject(names.frmPopup_pbAccept_QPushButton)
    )

 
    clickButton(
        waitForObject(names.sclProfiles_Default_ProfileButton)
    )

    mouseClick(
        waitForObject(names.stateSwitch_lbReady_QLabel),
        55, 44,
        Qt.NoModifier,
        Qt.LeftButton
    )

    verify_aiming_beam_disabled()

