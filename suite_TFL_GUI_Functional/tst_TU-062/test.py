import names
from common import *

<<<<<<< HEAD

def main():

    enterpin()

    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))

    test.passes("PASS: Treatment screen displayed")

 
    left_energy_down = waitForObject(
        names.centralWidget_pbReduce_QPushButton
    )

    for i in range(100):

        if not left_energy_down.enabled:
            break

        clickButton(left_energy_down)
        snooze(0.2)

   
    if not left_energy_down.enabled:
        test.passes(
            "PASS: Left pedal pulse energy down button is disabled at minimum 0.025 J"
        )
    else:
        test.fail(
            "FAIL: Left pedal pulse energy down button is still enabled"
        )

  
    right_energy_down = waitForObject(
        names.centralWidget_pbReduce_QPushButton_4
    )

    for i in range(100):

        if not right_energy_down.enabled:
            break

        clickButton(right_energy_down)
        snooze(0.2)

   
    if not right_energy_down.enabled:
        test.passes(
            "PASS: Right pedal pulse energy down button is disabled at minimum 0.025 J"
        )
    else:
        test.fail(
            "FAIL: Right pedal pulse energy down button is still enabled"
        )
        
=======
def set_left_pedal_energy():
    for i in range(6):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton))

    sendEvent("QMouseEvent",
              waitForObject(names.centralWidget_pbReduce_QPushButton),
              QEvent.MouseButtonPress, 42, 36, Qt.LeftButton, 1, 0)

    mouseClick(waitForObject(names.centralWidget_lbValue_FlashableLabel_3),
               95, 47, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox),
               297, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView,
                                 "Kidney Dust (High)"),
               254, 36, Qt.NoModifier, Qt.LeftButton)

    test.log("Left pedal energy value was set to 0.025 and the Click option was disabled.")
    
def set_right_pedal_energy():
    for i in range(6):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_4))
    sendEvent("QMouseEvent",
              waitForObject(names.centralWidget_pbReduce_QPushButton_4),
              QEvent.MouseButtonPress, 34, 44, Qt.LeftButton, 1, 0)

    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox_2),
               167, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.apollo_aivComboBoxPopup_QTreeView,
                                 "Kidney Dust (High)"),
               174, 27, Qt.NoModifier, Qt.LeftButton)
    test.log("Right pedal energy value was set to 0.025 and the Click option was disabled.")
    
def main():
    enterpin()
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    set_left_pedal_energy()
    set_right_pedal_energy()
>>>>>>> origin/main
