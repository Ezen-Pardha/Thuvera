#
# # -*- coding: utf-8 -*-
#
import names
from common import *

def verify_firmware_update_provided():
    clickTab(waitForObject(names.serviceModeScreen_tabWidget_QTabWidget), "Firmware\nUpdate")
    snooze(2)

    test.log("Verify that the Laser Board MCU firmware update option is provided.")
    test.compare(str(waitForObjectExists(names.gbLaserBoard_lbLaserBoardSysConf_QLabel).text), "Laser Board")
    test.compare(str(waitForObjectExists(names.gbLaserBoard_lbLaserBoardMcuTitle_QLabel).text), "MCU")

    test.log("Verify that the Laser Board FPGA firmware update option is provided.")
    test.compare(str(waitForObjectExists(names.gbLaserBoard_lbLaserBoardFpgaTitle_QLabel).text), "FPGA")

    test.log("Verify that the Laser Board Bootloader firmware update option is provided.")
    test.compare(str(waitForObjectExists(names.gbLaserBoard_lbLaserBoardBootloaderTitle_QLabel).text), "BOOTLOADER")

    test.log("Verify that the Safety Board MCU firmware update option is provided.")
    test.compare(str(waitForObjectExists(names.gbSafetyBoard_lbSafetyBoardSysConf_QLabel).text), "Safety Board")
    test.compare(str(waitForObjectExists(names.gbSafetyBoard_lbSafetyBoardMcuTitle_QLabel).text), "MCU")

    test.log("Verify that the Safety Board FPGA firmware update option is provided.")
    test.compare(str(waitForObjectExists(names.gbSafetyBoard_lbSafetyBoardFpgaTitle_QLabel).text), "FPGA")
    test.log("Verify that the Safety Board Bootloader firmware update option is provided.")
    test.compare(str(waitForObjectExists(names.gbSafetyBoard_lbSafetyBoardBootloaderTitle_QLabel).text), "BOOTLOADER")
    test.log("Verify that the Optical Board MCU firmware update option is provided.")
    test.compare(str(waitForObjectExists(names.gbOpticalBoard_lbOpticalBoardSysConf_QLabel).text), "Optical Board")
    test.compare(str(waitForObjectExists(names.gbOpticalBoard_lbOpticalBoardMcuTitle_QLabel).text), "MCU")
    test.log("Verify that the Optical Board FPGA firmware update option is provided.")
    test.compare(str(waitForObjectExists(names.gbOpticalBoard_lbOpticalBoardFpgaTitle_QLabel).text), "FPGA")
    test.log("Verify that the Optical Board Bootloader firmware update option is provided.")
    test.compare(str(waitForObjectExists(names.gbOpticalBoard_lbOpticalBoardBootloaderTitle_QLabel).text), "BOOTLOADER")


def main():
    test.log("This TC verifies the firmware update options provided in Service Mode.")
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    snooze(2)
    service_mode_login()
    verify_firmware_update_provided()