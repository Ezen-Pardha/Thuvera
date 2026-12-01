
# -*- coding: utf-8 -*-

import names
from common import *


def verify_factory_preset_not_selectable(preset_name):
   
    preset = waitForObjectItem(
        names.apollo_tvPresets_PresetsTable,
        preset_name
    )

    mouseClick(
        preset,
        150,
        20,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

    test.compare(
        preset.selected,
        False,
        "Factory preset '{}' is not selected".format(preset_name)
    )


def verify_button_enabled(button, description):
    obj = waitForObject(button)

    test.compare(
        obj.enabled,
        True,
        "{} button is enabled".format(description)
    )


def main():

    enterpin()

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))

    clickButton(waitForObject(names.apollo_btPresets_QPushButton))

    snooze(2)

    test.log("Presets screen displayed")


    test.log("STARTED: Edit Factory Procedures Not Permitted")

    clickButton(
        waitForObject(names.frToolbar_tbEditPreset_QToolButton)
    )

    snooze(1)

    verify_button_enabled(
        names.frToolbar_tbEditPreset_QToolButton,
        "Edit Presets"
    )

    verify_factory_preset_not_selectable("Tissue Vaporize (CW)")
    verify_factory_preset_not_selectable("Tumor Ablation/Excision")

    test.log("PASSED: Factory presets cannot be selected in Edit mode")

    clickButton(
        waitForObject(names.frToolbar_tbEditPreset_QToolButton)
    )

    snooze(1)


    test.log("STARTED: Delete Factory Procedures Not Permitted")

    clickButton(
        waitForObject(names.frToolbar_tbDeletePreset_QToolButton)
    )

    snooze(1)

    verify_button_enabled(
        names.frToolbar_tbDeletePreset_QToolButton,
        "Delete Presets"
    )

    verify_factory_preset_not_selectable("Tissue Vaporize (CW)")
    verify_factory_preset_not_selectable("Tumor Ablation/Excision")

    test.passes("PASSED: Factory presets cannot be selected in Delete mode")

    clickButton(
        waitForObject(names.frToolbar_tbDeletePreset_QToolButton)
    )

   

