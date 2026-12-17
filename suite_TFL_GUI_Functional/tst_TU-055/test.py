
# -*- coding: utf-8 -*-

import names
from common import *


def getValues(energy_object, frequency_object):
    energy_slider = waitForObject(energy_object)
    frequency_slider = waitForObject(frequency_object)
 
    energy_widget = energy_slider.parent()
    frequency_widget = frequency_slider.parent()
 
    energy = energy_widget.property("value")
    frequency = frequency_widget.property("value")
 
    test.passes("Energy raw property: {}".format(energy))
    test.passes("Frequency raw property: {}".format(frequency))


def main():
    enterpin()

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton, 30532))
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider), 143, 52, 11, 2, 1, Qt.LeftButton)
    snooze(1)
    getValues(names.centralWidget_wdSlider_Slider, names.centralWidget_wdSlider_Slider_3 )
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider), 154, 55, 9, 1, 1, Qt.LeftButton)
    snooze(1)
    getValues(names.centralWidget_wdSlider_Slider, names.centralWidget_wdSlider_Slider_3)
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider_3), 128, 47, 12, 1, 1, Qt.LeftButton)
    snooze(1)
    getValues(names.centralWidget_wdSlider_Slider, names.centralWidget_wdSlider_Slider_3)
    
    #RIGHT SIDE

    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider_2), 134, 51, 101, -16, 1, Qt.LeftButton)
    snooze(1)
    getValues(names.centralWidget_wdSlider_Slider_2, names.centralWidget_wdSlider_Slider_4)
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider_4), 122, 53, -29, -2, 1, Qt.LeftButton)
    snooze(1)
    getValues(names.centralWidget_wdSlider_Slider_2, names.centralWidget_wdSlider_Slider_4)

    

   
