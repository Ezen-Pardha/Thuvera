
# -*- coding: utf-8 -*-

import names
from common import *


def main():

    enterpin()

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))

    test.log("Treatment screen navigation completed")

   
    left_frequency_down = waitForObject(
        names.centralWidget_pbReduce_QPushButton_2
    )

    for i in range(100):
        if not left_frequency_down.enabled:
            break

        clickButton(left_frequency_down)
        snooze(0.2)

   
    if not left_frequency_down.enabled:
        test.passes("PASS: Left pedal frequency down button is disabled at 1 Hz")
    else:
        test.fail("FAIL: Left pedal frequency down button is still enabled")

  
    right_frequency_down = waitForObject(
        names.centralWidget_pbReduce_QPushButton_3
    )

   
    for i in range(100):
        if not right_frequency_down.enabled:
            break

        clickButton(right_frequency_down)
        snooze(0.2)
    if not right_frequency_down.enabled:
        test.passes("PASS: Right pedal frequency down button is disabled at 1 Hz")
    else:
        test.fail("FAIL: Right pedal frequency down button is still enabled")
