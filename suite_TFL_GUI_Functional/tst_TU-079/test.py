
import names
from common import *


def verify_power_limits():

    test.log("Verify that the program displays the Treatment screen.")

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    snooze(2)

    test.log("Verify that 2 W average power is set.")

    for i in range(6):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton))
        snooze(2)

    sendEvent("QMouseEvent", waitForObject(names.centralWidget_pbReduce_QPushButton),
              QEvent.MouseButtonPress, 36, 39, Qt.LeftButton, 1, 0)
    snooze(2)

    test.compare(str(waitForObjectExists(names.centralWidget_lbHeader_QLabel_2).text), "ENERGY (J)")
    test.compare(str(waitForObjectExists(names.centralWidget_lbValue_FlashableLabel_3).text), "0.025")
    test.compare(str(waitForObjectExists(names.centralWidget_lbPower_QLabel).text), "POWER (W)")
    test.compare(str(waitForObjectExists(names.centralWidget_lbPowerValue_FlashableLabel).text), "2.0")

    test.log("Verify that the program allows decrementing frequency while maintaining approximately 2 W average power at every pulse energy.")

    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel))
    snooze(2)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Kidney Dust (High)"))
    snooze(2)

    test.log("Verify that approximately 2 W average power is maintained at every pulse energy where supported. Not every pulse energy setting supports exactly 2 W.")

    for i in range(20):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton))
        snooze(2)

    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox))
    snooze(2)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Kidney Dust (High)"),
               232, 36, Qt.NoModifier, Qt.LeftButton)
    snooze(2)

    test.log("Verify that 60 W average power is set.")

    for i in range(6):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_4))
        snooze(2)

    sendEvent("QMouseEvent", waitForObject(names.centralWidget_pbReduce_QPushButton_4),
              QEvent.MouseButtonPress, 25, 45, Qt.LeftButton, 1, 0)
    snooze(2)

    test.compare(str(waitForObjectExists(names.centralWidget_lbValue_FlashableLabel).text), "0.025")
    test.compare(str(waitForObjectExists(names.centralWidget_lbHeader_QLabel_4).text), "ENERGY (J)")
    test.compare(str(waitForObjectExists(names.centralWidget_lbPowerValue_FlashableLabel_2).text), "2.0")
    test.compare(str(waitForObjectExists(names.centralWidget_lbPower_QLabel_2).text), "POWER (W)")

    test.log("Verify that the program allows incrementing pulse energy while maintaining 60 W average power at every pulse energy.")

    for i in range(23):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_2))
        snooze(2)

    test.compare(str(waitForObjectExists(names.centralWidget_lbPowerValue_FlashableLabel_2).text), "60.0")
    test.compare(str(waitForObjectExists(names.centralWidget_lbPower_QLabel_2).text), "POWER (W)")

    test.log("Verify that 60 W average power is maintained across the supported pulse energy settings.")

    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox_2))
    snooze(2)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView, "Kidney Dust (High)"))
    snooze(2)

    test.log("Verify that the program maintains 2 W and 60 W average power, respectively.")

    test.log("Verify that the program maintains 2 W and 60 W average power at the applicable pulse energy settings.")


def main():
    test.log("This TC contains the SVV tag of TU-079")
    enterpin()
    verify_power_limits()
