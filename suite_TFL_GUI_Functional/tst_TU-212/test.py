# -*- coding: utf-8 -*-


import names
from common import *

def getValues(energy_object):
    energy_slider = waitForObject(energy_object)   
    energy_widget = energy_slider.parent()  
    energy = energy_widget.property("value")  
    test.passes("energy raw property: {}".format(energy))

def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()

    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider), 148, 49, -19, 0, 1, Qt.LeftButton)
    getValues(names.centralWidget_wdSlider_Slider)
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider), 129, 49, -17, -3, 1, Qt.LeftButton)
    getValues(names.centralWidget_wdSlider_Slider)
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider), 112, 46, 40, 3, 1, Qt.LeftButton)
    getValues(names.centralWidget_wdSlider_Slider)
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider_2), 150, 45, -20, -2, 1, Qt.LeftButton)
    getValues(names.centralWidget_wdSlider_Slider_2)
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider_2), 134, 46, -23, -3, 1, Qt.LeftButton)
    getValues(names.centralWidget_wdSlider_Slider_2)
    mouseDrag(waitForObject(names.centralWidget_wdSlider_Slider_2), 119, 45, 36, 1, 1, Qt.LeftButton)
    getValues(names.centralWidget_wdSlider_Slider_2)


    
    
