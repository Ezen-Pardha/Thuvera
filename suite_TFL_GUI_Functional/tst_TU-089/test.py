
# -*- coding: utf-8 -*-

import re
import names
from common import *


def get_power(label_name):

    obj = waitForObject(label_name)
    text_value = str(obj.text).strip()

    match = re.search(r"\d+(?:\.\d+)?", text_value)

    if not match:
        raise Exception(
            "Unable to read Power value: {}".format(text_value)
        )

    return round(float(match.group()), 2)


def verify_pedal(pedal_name, label_name, increase_buttons):

    test.log("========== {} POWER TEST STARTED ==========".format(
        pedal_name
    ))

    current_power = get_power(label_name)

    test.log("{} Initial Power: {} W".format(
        pedal_name, current_power
    ))

    if current_power != 2.0:
        test.fail(
            "{} Power should start at 2 W, but found {} W".format(
                pedal_name, current_power
            )
        )
        return

    click_count = 0
    max_clicks = 200

    while current_power < 60.0 and click_count < max_clicks:

        increased = False

        for button_name in increase_buttons:

            previous_power = get_power(label_name)

            clickButton(waitForObject(button_name))
            snooze(0.3)

            updated_power = get_power(label_name)

            if updated_power > previous_power:

                click_count += 1
                current_power = updated_power
                increased = True

                test.log(
                    "{} Power increased: {} W -> {} W".format(
                        pedal_name,
                        previous_power,
                        updated_power
                    )
                )

                test.verify(
                    updated_power > previous_power,
                    "{} Power increased successfully".format(
                        pedal_name
                    )
                )

                break

            elif updated_power >= 60.0:
                current_power = updated_power
                increased = True
                break

        if not increased:
            test.fail(
                "{} Power did not increase. Current value: {} W".format(
                    pedal_name, current_power
                )
            )
            return

    final_power = get_power(label_name)

    test.log(
        "{} Final Power: {} W".format(
            pedal_name, final_power
        )
    )

    test.verify(
        final_power == 60.0,
        "{} Power reached 60 W".format(pedal_name)
    )

    if final_power == 60.0:
        test.passes(
            "{} Power range verification completed: 2 W to 60 W".format(
                pedal_name
            )
        )


def main():

    enterpin()

    clickButton(
        waitForObject(names.frmPopup_pbAccept_QPushButton)
    )

    clickButton(
        waitForObject(names.sclProfiles_Default_ProfileButton)
    )

    snooze(1)

   
    left_buttons = [
        names.centralWidget_pbEnlarge_QPushButton_3,
        names.centralWidget_pbEnlarge_QPushButton
    ]

    verify_pedal(
        "LEFT PEDAL",
        names.centralWidget_lbPowerValue_FlashableLabel,
        left_buttons
    )

    snooze(1)

  
    right_buttons = [
        names.centralWidget_pbEnlarge_QPushButton_4,
        names.centralWidget_pbEnlarge_QPushButton_2
    ]

    verify_pedal(
        "RIGHT PEDAL",
        names.centralWidget_lbPowerValue_FlashableLabel_2,
        right_buttons
    )

  
