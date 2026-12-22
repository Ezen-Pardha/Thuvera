from common import *
import names


def main():
    test.log("This TC contains TU-071 to TU-219")
    test.log("Verification for TU-071")
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    navigate_to_kidney_lithotripsy()

    clickButton(waitForObject(names.frWizardPlace_Small_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Medium_500_1000_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_ADVANCE_WizardApplyButton))
    mouseClick(waitForObject(names.centralWidget_comboBox_ComboBox))

    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin).enabled, True)
    test.compare(str(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin).objectName), "frmComboBoxHeader")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Kidney_Fragment_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Kidney_Fragment_QModelIndex).displayText, "Kidney Fragment")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Kidney_Fragment_QModelIndex).text, "Kidney Fragment")
    mouseClick(waitForObject(names.apollo_frmComboBoxShadow_QFrame))
    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel_2))

    mouseClick(waitForObject(names.apollo_frmComboBoxShadow_QFrame))
    mouseClick(waitForObject(names.comboBox_lbValue_AutoReducibleFontSizeLabel_2))

    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin_2).enabled, True)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Kidney_Fragment_QModelIndex_2).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Kidney_Fragment_QModelIndex_2).text, "Kidney Fragment")

    
    mouseClick(waitForObject(names.apollo_frmComboBoxShadow_QFrame))
    for i in range(3):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton))
    test.imagePresent("Exit_mode")
    
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    for i in range(2):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    test.imagePresent("Exit_mode")
    
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    for i in range(11):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton))
    test.imagePresent("Exit_mode")
    
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    for i in range(12):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_3))
    test.imagePresent("Exit_mode")
    
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    for i in range(4):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_2))

    test.imagePresent("Exit_mode")
    
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    for i in range(16):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_4))
    test.imagePresent("Exit_mode")
    
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    for i in range(4):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_4))
    test.imagePresent("Exit_mode")
    
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    for i in range(4):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_3))
    test.imagePresent("Exit_mode")
    
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_YES_QPushButton))
    
    navigate_to_ureter_lithotripsy()

    clickButton(waitForObject(names.frWizardPlace_Medium_6_10_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_Soft_500_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_ADVANCE_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel))

    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin_2).enabled, True)

    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin_2).enabled, True)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragment_QModelIndex).text, "Ureter Fragment")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragment_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ureter_Dust_QModelIndex_2).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ureter_Dust_QModelIndex_2).text, "Ureter Dust")



    mouseClick(waitForObject(names.apollo_frmComboBoxShadow_QFrame))
    mouseClick(waitForObject(names.comboBox_lbLogo_QLabel))

    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin_2).enabled, True)
    test.compare(str(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin_2).objectName), "frmComboBoxHeader")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragment_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragment_QModelIndex).displayText, "Ureter Fragment")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Ureter_Fragment_QModelIndex).text, "Ureter Fragment")

    mouseClick(waitForObject(names.apollo_frmComboBoxHeader_ComboBoxTwin_3))


    mouseClick(waitForObject(names.apollo_frmComboBoxShadow_QFrame))
    for i in range(4):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    
    for i in range(13):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    
    for i in range(3):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    
    for i in range(5):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_3))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    
    for i in range(2):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_4))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    
    for i in range(6):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_2))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    
    for i in range(8):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_4))
    test.imagePresent("Exit_mode")
    
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_YES_QPushButton))
    
    navigate_to_bph_enucleation_hemostasis()

    clickButton(waitForObject(names.frWizardPlace_ADVANCE_WizardApplyButton))
    mouseClick(waitForObject(names.comboBox_lbPixmap_QLabel))

    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin_2).enabled, True)
    test.compare(str(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin_2).objectName), "frmComboBoxHeader")

    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin_3).enabled, True)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enucleation_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enucleation_QModelIndex).text, "Enucleation")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Hemostasis_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Hemostasis_QModelIndex).text, "Hemostasis")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel_2))


    mouseClick(waitForObject(names.apollo_frmComboBoxShadow_QFrame))
    mouseClick(waitForObject(names.comboBox_lbLogo_QLabel))
    
    test.compare(waitForObjectExists(names.apollo_frmComboBoxHeader_ComboBoxTwin_3).enabled, True)
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enucleation_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Enucleation_QModelIndex).text, "Enucleation")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Hemostasis_QModelIndex).backgroundColor, "#FFD69B55")
    test.compare(waitForObjectExists(names.aivComboBoxPopup_Hemostasis_QModelIndex).text, "Hemostasis")
    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel_2))


    mouseClick(waitForObject(names.frmComboBoxHeader_lbPixmap_QLabel))
    for i in range(6):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    for i in range(8):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    
    for i in range(11):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_2))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    
    for i in range(2):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_3))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))

    clickButton(waitForObject(names.centralWidget_btDualPulse_ButtonWithClickSound))
    clickButton(waitForObject(names.centralWidget_btShortPulse_ButtonWithClickSound))
    clickButton(waitForObject(names.centralWidget_btLongPulse_ButtonWithClickSound))
    clickButton(waitForObject(names.centralWidget_btMiddlePulse_ButtonWithClickSound))
    for i in range(5):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_4))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    
    for i in range(6):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_2))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    
    for i in range(19):
        clickButton(waitForObject(names.centralWidget_pbReduce_QPushButton_3))
    test.imagePresent("Exit_mode")
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    
    for i in range(9):
        clickButton(waitForObject(names.centralWidget_pbEnlarge_QPushButton_4))
    test.imagePresent("Exit_mode")
    
    clickButton(waitForObject(names.apollo_NO_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_YES_QPushButton))
    
    
