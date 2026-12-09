import names
from squish import *
from common import *

def verify_profile_dropdowns():
    clickButton(waitForObject(names.frWizardPlace_ADVANCE_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel))

    test.log("LEFT dropdown opened.")

    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin).enabled, True)
    test.compare(str(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin).objectName), "frmComboBoxHeader")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).displayText, "Vaporize")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).text, "Vaporize")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel))

    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel_2))
    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin).enabled, True)
    test.compare(str(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin).objectName), "frmComboBoxHeader")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).displayText, "Vaporize")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).text, "Vaporize")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel))


    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))

    mouseClick(waitForObject(names.apollo_Question_MessageBox),
               100, 129, Qt.NoModifier, Qt.LeftButton)

    clickButton(waitForObject(names.apollo_YES_QPushButton))

    test.log("Profile dropdown verification completed.")
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    navigate_to_vaporize_hemostasis()
    verify_profile_dropdowns()
