import names
from squish import *
from common import *


def verify_profile_dropdown_and_reduce_settings():
    clickButton(waitForObject(names.frWizardPlace_ADVANCE_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel))

    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin).enabled, True)
    test.compare(str(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin).objectName), "frmComboBoxHeader")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).enabled, True)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).text, "Vaporize")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).displayText, "Vaporize")

    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel))
    mouseClick(waitForObject(names.centralWidget_wdLeftPedal_PedalSettingsWidget))
    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel_2))
    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin).enabled, True)
    test.compare(str(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin).objectName), "frmComboBoxHeader")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).text, "Vaporize")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Vaporize_QModelIndex).displayText, "Vaporize")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel))
    
    for _ in range(3):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_3))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_YES_QPushButton))

    test.compare(waitForObjectExists(names.centralWidget_comboBox_ComboBox_2).visible, True)

    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.apollo_YES_QPushButton))

    test.log("Profile dropdown and reduce settings verification completed.")


def verify_soft_tissue_vaporize_hemastasis_profile():
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))

    clickButton(waitForObject(names.frWizardPlace_Soft_Tissue_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Vaporize_Hemostasis_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_ADVANCE_WizardApplyButton))
    for _ in range(3):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_YES_QPushButton))
    test.compare(waitForObjectExists(names.centralWidget_comboBox_ComboBox_2).visible, True)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.apollo_YES_QPushButton))
    test.log("Soft Tissue Vaporize/Hemostasis profile verification completed.")
    
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    navigate_to_vaporize_hemostasis()
    verify_profile_dropdown_and_reduce_settings()
    verify_soft_tissue_vaporize_hemastasis_profile()
    
    
    
