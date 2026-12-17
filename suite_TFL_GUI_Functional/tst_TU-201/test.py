# -*- coding: utf-8 -*-

import names
from common import *

def getValues(power_object):
    power_slider = waitForObject(power_object)   
    power_widget = power_slider.parent()  
    power = power_widget.property("value")  
    test.passes("Power raw property: {}".format(power))


def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel), 177, 9, Qt.NoModifier, Qt.LeftButton)
    scrollTo(waitForObject(names.aivComboBoxPopup_QScrollBar), 0)
    mouseDrag(waitForObject(names.aivComboBoxPopup_QScrollBar), 5, 197, -9, -427, 1, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Tissue Vaporize (CW)"), 148, 22, Qt.NoModifier, Qt.LeftButton)
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider_3), 211, 46, 31, -1, 1, Qt.LeftButton)
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider_3), 248, 44, -54, -11, 1, Qt.LeftButton)
    getValues(names.centralWidget_wdSlider_Slider_3)
    clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_3))
    getValues(names.centralWidget_wdSlider_Slider_3)
    clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_3))
    getValues(names.centralWidget_wdSlider_Slider_3)
    clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_3))
    getValues(names.centralWidget_wdSlider_Slider_3)
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    getValues(names.centralWidget_wdSlider_Slider_3)
    clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    getValues(names.centralWidget_wdSlider_Slider_3)

   
    
