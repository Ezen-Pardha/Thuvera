# -*- coding: utf-8 -*-

import names


def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    doubleClick(waitForObject(names.wdKeypad_pushButton_0_QPushButton), 73, 77, Qt.NoModifier, Qt.LeftButton)
    doubleClick(waitForObject(names.wdKeypad_pushButton_0_QPushButton), 73, 76, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.sclProfiles_Default_ProfileButton))
    clickButton(waitForObject(names.apollo_btSettings_QPushButton))
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 189, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Български (Bulgaria)"), 135, 52, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Български (Bulgaria)"), 135, 52, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    clickButton(waitForObject(names.question_QPushButton))
    clickButton(waitForObject(names.apollo_tbAssistant_QToolButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_WizardButton_2))
    clickButton(waitForObject(names.frWizardPlace_6_WizardButton))
    clickButton(waitForObject(names.frWizardPlace_500_WizardButton))
    test.compare(str(waitForObjectExists(names.frWizardPlace_500_WizardButton).text), "Мек\n(<500)")
