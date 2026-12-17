# -*- coding: utf-8 -*-

import names
from common import *
def main():
    test.log("This TC contains the SVV tags from TU-199 to TU-200")
    enterpin()
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox))
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Kidney Fragment (High)"))
    test.compare(str(waitForObjectExists(names.comboBox_lbValue_AutoReducibleFontSizeLabel).text), "Kidney Fragment (High)")
    test.compare(waitForObjectExists(names.centralWidget_pbEnlarge_QPushButton).enabled, True)
    test.compare(waitForObjectExists(names.centralWidget_pbReduce_QPushButton).enabled, True)
    test.compare(waitForObjectExists(names.centralWidget_wdSlider_Slider).enabled, True)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel))
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "0\\.5_1"))

    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel_2))
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Kidney Dust (Low)"))
    test.compare(waitForObjectExists(names.centralWidget_pbReduce_QPushButton_4).enabled, True)
    test.compare(waitForObjectExists(names.centralWidget_wdSlider_Slider_2).enabled, True)
    test.compare(waitForObjectExists(names.centralWidget_pbEnlarge_QPushButton_2).enabled, True)
    test.compare(str(waitForObjectExists(names.comboBox_lbValue_AutoReducibleFontSizeLabel_2).text), "Kidney Dust (Low)")
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2))
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Kidney Dust (High)"))

    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox))
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 322, 205, -120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 281, 300, -120, 0, 2)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Tissue Vaporize (CW)"))
    test.compare(str(waitForObjectExists(names.comboBox_lbValue_AutoReducibleFontSizeLabel).text), "Tissue Vaporize (CW)")
    test.compare(waitForObjectExists(names.centralWidget_pbReduce_QPushButton_2).enabled, True)
    test.compare(waitForObjectExists(names.centralWidget_pbEnlarge_QPushButton_3).enabled, True)
    test.compare(waitForObjectExists(names.centralWidget_wdSlider_Slider_3).enabled, True)
    mouseClick(waitForObject(names.comboBox_lbLogo_QLabel_2))
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 369, 183, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 369, 187, 120, 0, 2)


    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Kidney Dust (High)"))
    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel_2))
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 269, 200, -120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 269, 200, -120, 0, 2)
    test.compare(waitForObjectExists(names.centralWidget_pbReduce_QPushButton_3).enabled, True)
    test.compare(waitForObjectExists(names.centralWidget_pbEnlarge_QPushButton_4).enabled, True)
    test.compare(waitForObjectExists(names.centralWidget_wdSlider_Slider_4).enabled, True)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Tissue Vaporize (CW)"))
    test.compare(waitForObjectExists(names.centralWidget_pbEnlarge_QPushButton_4).enabled, True)
    test.compare(waitForObjectExists(names.centralWidget_pbReduce_QPushButton_3).enabled, True)
    test.compare(waitForObjectExists(names.centralWidget_wdSlider_Slider_4).enabled, True)
    test.compare(waitForObjectExists(names.comboBox_lbValue_AutoReducibleFontSizeLabel_2).enabled, True)
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel_2))
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 283, 41, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 283, 41, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 283, 41, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 283, 41, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 283, 41, 120, 0, 2)
    sendEvent("QWheelEvent", waitForObject(names.apollo_aivComboBoxPopup_QTreeView), 282, 40, 120, 0, 2)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Kidney Dust (High)"))

    
