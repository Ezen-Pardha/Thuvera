
import names
from common import *


def getValues(power_object):
    power_slider = waitForObject(power_object)
    power_widget = power_slider.parent()
    power = power_widget.property("value")
    test.passes("Power Value: {}".format(power))


def select_treatment_mode(mode):
    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel))
    snooze(2)

    scrollTo(waitForObject(names.aivComboBoxPopup_QScrollBar), 0)
    mouseDrag(waitForObject(names.aivComboBoxPopup_QScrollBar),
              5, 197, -9, -427, 1, Qt.LeftButton)
    snooze(3)

    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, mode),
               148, 22, Qt.NoModifier, Qt.LeftButton)
    snooze(2)

    actual_text = str(waitForObjectExists(
        names.comboBox_lbValue_AutoReducibleFontSizeLabel).text)

    if actual_text == mode:
        test.passes("PASS: Selected Treatment Mode: {}".format(actual_text))
    else:
        test.fail("FAIL: Expected Treatment Mode: {} | Actual Treatment Mode: {}".format(
            mode, actual_text))


def verify_power_adjustment():
    snooze(3)

    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider_3),
              211, 46, 31, -1, 1, Qt.LeftButton)
    snooze(3)

    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider_3),
              248, 44, -54, -11, 1, Qt.LeftButton)

    getValues(names.centralWidget_wdSlider_Slider_3)
    snooze(2)

    clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_3))
    getValues(names.centralWidget_wdSlider_Slider_3)
    snooze(2)

    clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_3))
    getValues(names.centralWidget_wdSlider_Slider_3)
    snooze(2)

    clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_3))
    getValues(names.centralWidget_wdSlider_Slider_3)
    snooze(2)

    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    getValues(names.centralWidget_wdSlider_Slider_3)
    snooze(2)

    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    getValues(names.centralWidget_wdSlider_Slider_3)


def select_kidney_dust_high():
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox))
    snooze(2)

    for i in range(3):
        sendEvent("QWheelEvent",
                  waitForObject(names.apollo_aivComboBoxPopup_QTreeView),
                  294, 54, 120, 0, 2)
        snooze(2)

    mouseClick(waitForObjectItem(
        names.apollo_aivComboBoxPopup_QTreeView, "Kidney Dust (High)"))
    snooze(2)


def select_tissue_vaporize_cw():
    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel_2))
    snooze(2)

    for i in range(2):
        sendEvent("QWheelEvent",
                  waitForObject(names.apollo_aivComboBoxPopup_QTreeView),
                  191, 170, -120, 0, 2)
        snooze(2)

    mouseClick(waitForObjectItem(
        names.apollo_aivComboBoxPopup_QTreeView, "Tissue Vaporize (CW)"))
    snooze(2)


def adjust_second_power():
    clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_4))
    snooze(2)

    clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_4))
    snooze(2)

    clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_4))
    snooze(2)

    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_3))
    snooze(2)

    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_3))
    snooze(2)


def select_final_kidney_dust():
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2))
    snooze(2)

    for i in range(2):
        sendEvent("QWheelEvent",
                  waitForObject(names.apollo_aivComboBoxPopup_QTreeView),
                  184, 82, 120, 0, 2)
        snooze(2)

    mouseClick(waitForObjectItem(
        names.apollo_aivComboBoxPopup_QTreeView, "Kidney Dust (High)"))


def main():
    test.log("Verify treatment mode and power adjustment functionality.")

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()

    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    snooze(2)

    select_treatment_mode("Tissue Vaporize (CW)")
    
    verify_power_adjustment()

    select_kidney_dust_high()

    select_tissue_vaporize_cw()

    adjust_second_power()

    select_final_kidney_dust()

    test.passes("Treatment mode selection and power adjustment sequence completed.")
