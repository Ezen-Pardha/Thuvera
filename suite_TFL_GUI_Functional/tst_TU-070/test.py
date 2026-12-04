
import names
from common import *

def main():
    enterpin()
<<<<<<< HEAD

    clickButton(
        waitForObject(names.frmPopup_pbAccept_QPushButton)
    )

    clickButton(
        waitForObject(names.sclProfiles_Default_ProfileButton)
    )

    snooze(2)

  
    try:     

        waitForObject(
            names.apollo_centralWidget_QStackedWidget
        )

        test.verify(
            True,
            "Treatment screen displayed successfully"
        )

    except Exception as e:

        test.fail(
            "Treatment screen verification failed: " + str(e)
        )

        return


    try:

        clickButton(
            waitForObject(names.apollo_btPresets_QPushButton)
        )
        
    except Exception as e:

        test.fail(
            "Unable to click Presets button: " + str(e)
        )

        return

   

    try:

        waitForObject(
            names.apollo_tvPresets_PresetsTable
        )

        test.verify(
            True,
            "Program successfully navigated to Presets screen"
        )

    except Exception as e:

        test.fail(
            "Presets screen was not displayed: " + str(e)
        )

  
=======
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    test.compare(waitForObjectExists(names.apollo_wdTopBar_TopBar).visible, True)
    clickButton(waitForObject(names.apollo_btPresets_QPushButton))
    mouseClick(waitForObject(names.apollo_lbScreenTitle_QLabel), 590, 24, Qt.NoModifier, Qt.LeftButton)
    test.compare(waitForObjectExists(names.apollo_lbScreenTitle_QLabel).visible, True)
>>>>>>> origin/main
