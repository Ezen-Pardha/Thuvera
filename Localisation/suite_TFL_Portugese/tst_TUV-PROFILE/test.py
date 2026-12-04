# -*- coding: utf-8 -*-

import names
from squish import *
from common import *
def main():
    clickButton(waitForObject(names.frmPopup_pbAccept_QPushButton))
    enterpin()
    open_default_profile_settings()
    mouseClick(waitForObject(names.frmComboBox_cbLang_QComboBox), 316, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObjectItem(names.frmComboBox_cbLang_QComboBox, "Português (Portugal)"), 182, 31, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.apollo_btHome_QPushButton))
    clickButton(waitForObject(names.apollo_btExitProfile_QPushButton))
    validate_localization(
        objects=[
            waitForObjectExists(names.question_TextLabel_QLabel),
            waitForObjectExists(names.question_SIM_QPushButton),
            waitForObjectExists(names.question_N_O_QPushButton)
        ],
        screen_name="PROFILE",
        expected_strings=[
            "Confirm Exit?",
            "NO",
            "YES"
        ],
    )

    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "Confirmar a saída?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "Confirmar a saída?": 
        test.passes("Confirmar a saída? popup is verified")
    else: test.fail("Confirmar a saída? popup verification failed")
    clickButton(waitForObject(names.question_SIM_QPushButton))
    clickButton(waitForObject(names.frToolbar_tbAddProfile_QToolButton))
    clickButton(waitForObject(names.keyboardFrame_Enter_KeyButtonEnter))
    validate_localization(
        objects=[
            waitForObjectExists(names.warning_TextLabel_QLabel),
            waitForObjectExists(names.warning_OK_QPushButton)
        ],
        screen_name="PROFILE",
        expected_strings=[
            "The minimum profile name length is 1 character",
            "OK"
        ],
    )

    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "O comprimento mínimo do nome do perfil é de 1 carácter ")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "O comprimento mínimo do nome do perfil é de 1 carácter ": 
        test.passes("O comprimento mínimo do nome do perfil é de 1 carácter warning popup is verified")
    else: test.fail("O comprimento mínimo do nome do perfil é de 1 carácter warning popup verification failed")
    clickButton(waitForObject(names.warning_OK_QPushButton))
    clickButton(waitForObject(names.keyboardFrame_t_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_h_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_u_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_v_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_e_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_r_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_a_KeyButtonLetter))
    validate_localization(
        objects=[
            waitForObjectExists(names.keyboardFrame_Enter_KeyButtonEnter),
            waitForObjectExists(names.keyboardFrame_Cancel_KeyButtonCancel)
        ],
        screen_name="PROFILE",
        expected_strings=[
            "Enter",
            "Cancel"
        ],
    )
    
    clickButton(waitForObject(names.keyboardFrame_Enter_KeyButtonEnter))
    clickButton(waitForObject(names.frToolbar_tbAddProfile_QToolButton))
    clickButton(waitForObject(names.keyboardFrame_t_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_h_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_u_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_v_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_e_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_r_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_a_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_Enter_KeyButtonEnter))
    validate_localization(
        objects=[
            waitForObjectExists(names.warning_TextLabel_QLabel),
            waitForObjectExists(names.warning_OK_QPushButton)
        ],
        screen_name="PROFILE",
        expected_strings=[
            "The profile name \"XXXX\" already exists.",
            "OK"
        ],
    )

    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "O nome do perfil \"thuvera\"<br>já existe.")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "O nome do perfil \"thuvera\"<br>já existe.": 
        test.passes("O nome do perfil \"thuvera\"<br>já existe. warning popup is verified")
    else: test.fail("O nome do perfil \"thuvera\"<br>já existe. warning popup verification failed")
    clickButton(waitForObject(names.warning_OK_QPushButton))
    clickButton(waitForObject(names.keyboardFrame_a_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_a_KeyButtonLetter))
    clickButton(waitForObject(names.keyboardFrame_Enter_KeyButtonEnter))
    clickButton(waitForObject(names.frToolbar_tbEditProfile_QToolButton))
    validate_localization(
        objects=[
            waitForObjectExists(names.apollo_lbModeHelp_QLabel)
        ],
        screen_name="PROFILE",
        expected_strings=[
            "Select Profile to Rename"
        ],
    )

    clickButton(waitForObject(names.frToolbar_tbDeleteProfile_QToolButton))
    validate_localization(
        objects=[
            waitForObjectExists(names.apollo_lbModeHelp_QLabel)
        ],
        screen_name="PROFILE",
        expected_strings=[
            "Select Profile to Delete"
        ],
    )

    clickButton(waitForObject(names.sclProfiles_thuvera_ProfileButton))
    validate_localization(
        objects=[
            waitForObjectExists(names.question_TextLabel_QLabel),
            waitForObjectExists(names.question_OK_QPushButton),
            waitForObjectExists(names.question_CANCELAR_QPushButton)
        ],
        screen_name="PROFILE",
        expected_strings=[
            "DELETE PROFILE?",
            "OK",
            "CANCEL"
        ],
    )

    test.compare(str(waitForObjectExists(names.apollo_TextLabel_QLabel).text), "ELIMINAR PERFIL?")
    if str(waitForObjectExists(names.apollo_TextLabel_QLabel).text) == "ELIMINAR PERFIL?": 
        test.passes("ELIMINAR PERFIL? popup is verified")
    else: test.fail("ELIMINAR PERFIL? popup verification failed")
    clickButton(waitForObject(names.question_OK_QPushButton))
    clickButton(waitForObject(names.frToolbar_tbDeleteProfile_QToolButton))
    clickButton(waitForObject(names.sclProfiles_thuveraaa_ProfileButton))
    clickButton(waitForObject(names.question_OK_QPushButton))
    validate_assistant_label()
    validate_localization(
        objects=[
            waitForObjectExists(names.sclProfiles_Predefini_o_ProfileButton),
        ],
        screen_name="PROFILE",
        expected_strings=[
            "Default",
        ],
    )
    test.compare(str(waitForObjectExists(names.sclProfiles_Predefini_o_ProfileButton).text), "Predefinição")
    if str(waitForObjectExists(names.sclProfiles_Predefini_o_ProfileButton).text) == "Predefinição":
        test.passes("Profile Screen verified")
    else: test.fail("Profile Screen verification failed")
   
        

    
