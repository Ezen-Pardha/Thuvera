
# -*- coding: utf-8 -*-

import names
from common import *


def main():

    service_mode_login()

    clickButton(
        waitForObject(names.frmPopup_pbAccept_QPushButton)
    )

    test.passes("Service Mode main screen displayed successfully")

    clickTab(
        waitForObject(names.serviceModeScreen_tabWidget_QTabWidget),
        "Firmware\nUpdate"
    )

    test.passes("Firmware Update tab opened successfully")


    test.verify(
        object.exists(names.gbLaserBoard_lbLaserBoardSysConf_QLabel),
        "Laser Board section is displayed"
    )

    test.verify(
        object.exists(names.gbLaserBoard_lbLaserBoardMcuTitle_QLabel),
        "Laser Board MCU Firmware Update option is displayed"
    )

    test.verify(
        object.exists(names.gbLaserBoard_lbLaserBoardFpgaTitle_QLabel),
        "Laser Board FPGA Firmware Update option is displayed"
    )

    test.verify(
        object.exists(names.gbLaserBoard_lbLaserBoardBootloaderTitle_QLabel),
        "Laser Board Bootloader Firmware Update option is displayed"
    )

     
    test.verify(
        object.exists(names.gbSafetyBoard_lbSafetyBoardSysConf_QLabel),
        "Safety Board section is displayed"
    )

    test.verify(
        object.exists(names.gbSafetyBoard_lbSafetyBoardMcuTitle_QLabel),
        "Safety Board MCU Firmware Update option is displayed"
    )

   
    test.verify(
        object.exists(names.gbSafetyBoard_lbSafetyBoardFpgaTitle_QLabel),
        "Safety Board FPGA Firmware Update option is displayed"
    )

    
    test.verify(
        object.exists(names.gbSafetyBoard_lbSafetyBoardBootloaderTitle_QLabel),
        "Safety Board Bootloader Firmware Update option is displayed"
    )

   
    test.verify(
        object.exists(names.gbOpticalBoard_lbOpticalBoardSysConf_QLabel),
        "Optical Board section is displayed"
    )

    
    test.verify(
        object.exists(names.gbOpticalBoard_lbOpticalBoardMcuTitle_QLabel),
        "Optical Board MCU Firmware Update option is displayed"
    )

   
    test.verify(
        object.exists(names.gbOpticalBoard_lbOpticalBoardFpgaTitle_QLabel),
        "Optical Board FPGA Firmware Update option is displayed"
    )

   
    test.verify(
        object.exists(names.gbOpticalBoard_lbOpticalBoardBootloaderTitle_QLabel),
        "Optical Board Bootloader Firmware Update option is displayed"
    )

    test.passes(
        "All nine Firmware Update options are verified successfully"
    )
