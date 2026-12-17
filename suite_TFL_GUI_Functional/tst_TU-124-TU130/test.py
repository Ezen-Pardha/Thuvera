# -*- coding: utf-8 -*-

import names
from common import *


def get_value(object_name):
    obj = waitForObjectExists(object_name)

    try:
        return str(obj.displayText)
    except:
        return str(obj.text)


def verify_value(object_name, expected, label):
    actual = get_value(object_name)
    test.compare(actual, expected, label)
    return actual


def verify_preset(name_obj, expected_name,
                  energy_obj, expected_energy,
                  frequency_obj, expected_frequency,
                  power_obj, expected_power):

    preset = verify_value(name_obj, expected_name, "Preset Name")
    energy = verify_value(energy_obj, expected_energy, "Pulse Energy")
    frequency = verify_value(frequency_obj, expected_frequency, "Frequency")
    power = verify_value(power_obj, expected_power, "Average Power")

    test.passes("{} | Energy: {} | Frequency: {} | Power: {}".format(
        preset, energy, frequency, power
    ))


def verify_power_only(name_obj, expected_name, power_obj, expected_power):
    preset = verify_value(name_obj, expected_name, "Preset Name")
    power = verify_value(power_obj, expected_power, "Average Power")

    test.log("{} | Power: {}".format(preset, power))


def scroll_presets_down():
    table = waitForObject(names.apollo_tvPresets_PresetsTable)

    for i in range(120):
        sendEvent("QWheelEvent", table, 588, 338, -120, 0, 2)

    snooze(2)


def main():

    enterpin()

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    snooze(1)

    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    snooze(2)

    verify_preset(
        names.tvPresets_Kidney_Dust_High_QModelIndex, "Kidney Dust (High)",
        names.tvPresets_0_5_QModelIndex, "0.5 J",
        names.tvPresets_20_QModelIndex, "20 Hz",
        names.tvPresets_10_QModelIndex, "10 W"
    )

    verify_preset(
        names.tvPresets_Kidney_Dust_Low_QModelIndex, "Kidney Dust (Low)",
        names.tvPresets_0_5_QModelIndex_2, "0.5 J",
        names.tvPresets_15_QModelIndex, "15 Hz",
        names.tvPresets_7_5_QModelIndex, "7.5 W"
    )

    verify_preset(
        names.tvPresets_Kidney_Popcorn_QModelIndex, "Kidney Popcorn",
        names.tvPresets_0_800000011920929_QModelIndex, "0.8 J",
        names.tvPresets_20_QModelIndex_2, "20 Hz",
        names.tvPresets_16_QModelIndex, "16 W"
    )

    verify_preset(
        names.tvPresets_Kidney_Fragment_High_QModelIndex, "Kidney Fragment (High)",
        names.tvPresets_1_QModelIndex, "1.0 J",
        names.tvPresets_10_QModelIndex_2, "10 Hz",
        names.tvPresets_10_QModelIndex_3, "10 W"
    )

    verify_preset(
        names.tvPresets_Kidney_Fragment_Low_QModelIndex, "Kidney Fragment (Low)",
        names.tvPresets_1_QModelIndex_2, "1.0 J",
        names.tvPresets_6_QModelIndex, "6 Hz",
        names.tvPresets_6_QModelIndex_2, "6.0 W"
    )

    verify_preset(
        names.tvPresets_Ureter_Fragment_QModelIndex, "Ureter (Fragment)",
        names.tvPresets_1_QModelIndex_3, "1.0 J",
        names.tvPresets_6_QModelIndex_3, "6 Hz",
        names.tvPresets_6_QModelIndex_4, "6.0 W"
    )

    verify_preset(
        names.tvPresets_Ureter_Dust_QModelIndex, "Ureter Dust",
        names.tvPresets_0_5_QModelIndex_3, "0.5 J",
        names.tvPresets_8_QModelIndex, "8 Hz",
        names.tvPresets_4_QModelIndex, "4.0 W"
    )

    verify_preset(
        names.tvPresets_Bladder_Fragment_QModelIndex, "Bladder Fragment",
        names.tvPresets_2_QModelIndex, "2.0 J",
        names.tvPresets_15_QModelIndex_2, "15 Hz",
        names.tvPresets_30_QModelIndex, "30 W"
    )

    verify_preset(
        names.tvPresets_COAG_QModelIndex, "COAG",
        names.tvPresets_0_5_QModelIndex_4, "0.5 J",
        names.tvPresets_40_QModelIndex, "40 Hz",
        names.tvPresets_20_QModelIndex_3, "20 W"
    )

    scroll_presets_down()

    verify_preset(
        names.tvPresets_Prostate_Enucleate_High_QModelIndex,
        "Prostate Enucleate (High)",
        names.tvPresets_1_5_QModelIndex, "1.5 J",
        names.tvPresets_40_QModelIndex_2, "40 Hz",
        names.tvPresets_60_QModelIndex, "60 W"
    )

    verify_preset(
        names.tvPresets_Prostate_Enucleate_Low_QModelIndex,
        "Prostate Enucleate (Low)",
        names.tvPresets_1_5_QModelIndex_2, "1.5 J",
        names.tvPresets_20_QModelIndex_4, "20 Hz",
        names.tvPresets_30_QModelIndex_2, "30 W"
    )

    verify_preset(
        names.tvPresets_Tissue_Vaporize_Pulsed_QModelIndex,
        "Tissue Vaporize (Pulsed)",
        names.tvPresets_2_QModelIndex_2, "2.0 J",
        names.tvPresets_20_QModelIndex_5, "20 Hz",
        names.tvPresets_40_QModelIndex_3, "40 W"
    )

    verify_power_only(
        names.tvPresets_Tumor_Ablation_Excision_QModelIndex,
        "Tumor Ablation/Excision",
        names.tvPresets_50_QModelIndex, "50 W"
    )

    verify_preset(
        names.tvPresets_Tumor_Ablation_Excision_QModelIndex,
        "Tumor Ablation/Excision",
        names.tvPresets_1_QModelIndex_4, "1.0 J",
        names.tvPresets_10_QModelIndex_4, "10 Hz",
        names.tvPresets_10_QModelIndex_5, "10 W"
    )