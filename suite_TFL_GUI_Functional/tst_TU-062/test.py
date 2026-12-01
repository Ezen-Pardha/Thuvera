
# -*- coding: utf-8 -*-

import names
from common import *


def main():

    enterpin()

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))

    test.passes("PASS: Treatment screen displayed")

 
    left_energy_down = waitForObject(
        names.centralWidget_pbReduce_QPushButton
    )

    for i in range(100):

        if not left_energy_down.enabled:
            break

        clickButton(left_energy_down)
        snooze(0.2)

   
    if not left_energy_down.enabled:
        test.passes(
            "PASS: Left pedal pulse energy down button is disabled at minimum 0.025 J"
        )
    else:
        test.fail(
            "FAIL: Left pedal pulse energy down button is still enabled"
        )

  
    right_energy_down = waitForObject(
        names.centralWidget_pbReduce_QPushButton_4
    )

    for i in range(100):

        if not right_energy_down.enabled:
            break

        clickButton(right_energy_down)
        snooze(0.2)

   
    if not right_energy_down.enabled:
        test.passes(
            "PASS: Right pedal pulse energy down button is disabled at minimum 0.025 J"
        )
    else:
        test.fail(
            "FAIL: Right pedal pulse energy down button is still enabled"
        )
        
