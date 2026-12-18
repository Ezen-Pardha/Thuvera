# encoding: UTF-8

from objectmaphelper import *

apollo_MainWindow = {"type": "MainWindow", "unnamed": 1, "visible": 1, "windowTitle": "Apollo"}
apollo_AlarmsListScreen_AlarmsListScreen = {"name": "AlarmsListScreen", "type": "AlarmsListScreen", "visible": 1, "window": apollo_MainWindow}
alarmsListScreen_frmPopup_AlarmNotificationPopup = {"container": apollo_AlarmsListScreen_AlarmsListScreen, "name": "frmPopup", "type": "AlarmNotificationPopup", "visible": 1}
frmPopup_pbAccept_QPushButton = {"container": alarmsListScreen_frmPopup_AlarmNotificationPopup, "name": "pbAccept", "type": "QPushButton", "visible": 1}
apollo_PasswordScreen_PasswordScreen = {"name": "PasswordScreen", "type": "PasswordScreen", "visible": 1, "window": apollo_MainWindow}
passwordScreen_wdKeypad_Keypad = {"container": apollo_PasswordScreen_PasswordScreen, "name": "wdKeypad", "type": "Keypad", "visible": 1}
wdKeypad_pushButton_0_QPushButton = {"container": passwordScreen_wdKeypad_Keypad, "name": "pushButton_0", "type": "QPushButton", "visible": 1}
apollo_ProfileSelectionScreen_ProfileSelectionScreen = {"name": "ProfileSelectionScreen", "type": "ProfileSelectionScreen", "visible": 1, "window": apollo_MainWindow}
apollo_sclProfiles_ProfilesScroll = {"name": "sclProfiles", "type": "ProfilesScroll", "visible": 1, "window": apollo_MainWindow}
sclProfiles_Default_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "Default", "type": "ProfileButton", "unnamed": 1, "visible": 1}
apollo_btSettings_QPushButton = {"name": "btSettings", "type": "QPushButton", "visible": 1, "window": apollo_MainWindow}
apollo_centralWidget_QFrame = {"name": "centralWidget", "type": "QFrame", "visible": 1, "window": apollo_MainWindow}
centralWidget_frmComboBox_QFrame = {"container": apollo_centralWidget_QFrame, "name": "frmComboBox", "type": "QFrame", "visible": 1}
frmComboBox_cbLang_QComboBox = {"container": centralWidget_frmComboBox_QFrame, "name": "cbLang", "type": "QComboBox", "visible": 1}
apollo_btHome_QPushButton = {"name": "btHome", "type": "QPushButton", "visible": 1, "window": apollo_MainWindow}
apollo_btExitProfile_QPushButton = {"name": "btExitProfile", "type": "QPushButton", "visible": 1, "window": apollo_MainWindow}
apollo_Question_MessageBox = {"name": "Question", "type": "MessageBox", "visible": 1, "window": apollo_MainWindow}
question_QPushButton = {"container": apollo_Question_MessageBox, "text": "ДА", "type": "QPushButton", "unnamed": 1, "visible": 1}
apollo_lbTitle_QLabel = {"name": "lbTitle", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
sclProfiles_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "По подразбиране", "type": "ProfileButton", "unnamed": 1, "visible": 1}
apollo_lbProfileTitle_QLabel = {"name": "lbProfileTitle", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_lbProfileName_QLabel = {"name": "lbProfileName", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_lbLasingTimeTitle_QLabel = {"name": "lbLasingTimeTitle", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_lbTotalEnergyTitle_QLabel = {"name": "lbTotalEnergyTitle", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_lbFiberDiameterTitle_QLabel = {"name": "lbFiberDiameterTitle", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_lbUsesLeftTitle_QLabel = {"name": "lbUsesLeftTitle", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_lbExpirationTitle_QLabel = {"name": "lbExpirationTitle", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_frToolbar_QFrame = {"name": "frToolbar", "type": "QFrame", "visible": 1, "window": apollo_MainWindow}
frToolbar_tbAddProfile_QToolButton = {"container": apollo_frToolbar_QFrame, "name": "tbAddProfile", "type": "QToolButton", "visible": 1}
apollo_keyboardFrame_QFrame = {"name": "keyboardFrame", "type": "QFrame", "visible": 1, "window": apollo_MainWindow}
keyboardFrame_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "т", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
keyboardFrame_e_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "e", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
keyboardFrame_KeyButton = {"container": apollo_keyboardFrame_QFrame, "text": "⌫", "type": "KeyButton", "unnamed": 1, "visible": 1}
keyboardFrame_123_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "&123\nЧисла", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
keyboardFrame_1_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": 1, "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
keyboardFrame_2_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": 2, "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
keyboardFrame_3_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": 3, "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
keyboardFrame_4_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": 4, "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
keyboardFrame_5_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": 5, "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
keyboardFrame_Enter_KeyButtonEnter = {"container": apollo_keyboardFrame_QFrame, "text": "Enter", "type": "KeyButtonEnter", "unnamed": 1, "visible": 1}
frToolbar_tbEditProfile_QToolButton = {"container": apollo_frToolbar_QFrame, "name": "tbEditProfile", "type": "QToolButton", "visible": 1}
sclProfiles_12345_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": 12345, "type": "ProfileButton", "unnamed": 1, "visible": 1}
keyboardFrame_6_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": 6, "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
keyboardFrame_7_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": 7, "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
keyboardFrame_8_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": 8, "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
keyboardFrame_9_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": 9, "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
frToolbar_tbDeleteProfile_QToolButton = {"container": apollo_frToolbar_QFrame, "name": "tbDeleteProfile", "type": "QToolButton", "visible": 1}
sclProfiles_123456789_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": 123456789, "type": "ProfileButton", "unnamed": 1, "visible": 1}
apollo_MessageBoxBackground = {"type": "MessageBoxBackground", "unnamed": 1, "visible": 1, "window": apollo_MainWindow}
question_OK_QPushButton = {"container": apollo_Question_MessageBox, "text": "OK", "type": "QPushButton", "unnamed": 1, "visible": 1}
question_TextLabel_QLabel = {"container": apollo_Question_MessageBox, "name": "TextLabel", "type": "QLabel", "visible": 1}
question_QPushButton_2 = {"container": apollo_Question_MessageBox, "text": "ANNULEREN", "type": "QPushButton", "unnamed": 1, "visible": 1}
apollo_btTreatmentLogs_QPushButton = {"name": "btTreatmentLogs", "type": "QPushButton", "visible": 1, "window": apollo_MainWindow}
apollo_lbExpirationDate_QLabel = {"name": "lbExpirationDate", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_lbHeader_QLabel = {"name": "lbHeader", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_frmTable_QFrame = {"name": "frmTable", "type": "QFrame", "visible": 1, "window": apollo_MainWindow}
frmTable_frmHeader_QFrame = {"container": apollo_frmTable_QFrame, "name": "frmHeader", "type": "QFrame", "visible": 1}
frmHeader_lbDate_QLabel = {"container": frmTable_frmHeader_QFrame, "name": "lbDate", "type": "QLabel", "visible": 1}
frmHeader_lbTime_QLabel = {"container": frmTable_frmHeader_QFrame, "name": "lbTime", "type": "QLabel", "visible": 1}
frmHeader_lbLasingTime_QLabel = {"container": frmTable_frmHeader_QFrame, "name": "lbLasingTime", "type": "QLabel", "visible": 1}
frmHeader_lbTotal_QLabel = {"container": frmTable_frmHeader_QFrame, "name": "lbTotal", "type": "QLabel", "visible": 1}
frmHeader_lbFiber_QLabel = {"container": frmTable_frmHeader_QFrame, "name": "lbFiber", "type": "QLabel", "visible": 1}
apollo_btUtilities_QPushButton = {"name": "btUtilities", "type": "QPushButton", "visible": 1, "window": apollo_MainWindow}
apollo_stackedWidget_QStackedWidget = {"name": "stackedWidget", "type": "QStackedWidget", "visible": 1, "window": apollo_MainWindow}
stackedWidget_systemInformationPage_QFrame = {"container": apollo_stackedWidget_QStackedWidget, "name": "systemInformationPage", "type": "QFrame", "visible": 1}
systemInformationPage_label_2_QLabel = {"container": stackedWidget_systemInformationPage_QFrame, "name": "label_2", "type": "QLabel", "visible": 1}
systemInformationPage_label_3_QLabel = {"container": stackedWidget_systemInformationPage_QFrame, "name": "label_3", "type": "QLabel", "visible": 1}
systemInformationPage_label_QLabel = {"container": stackedWidget_systemInformationPage_QFrame, "name": "label", "type": "QLabel", "visible": 1}
sclProfiles_scrollAreaWidgetContents_QWidget = {"container": apollo_sclProfiles_ProfilesScroll, "name": "scrollAreaWidgetContents", "type": "QWidget", "visible": 1}
apollo_lbModeHelp_QLabel = {"name": "lbModeHelp", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
sclProfiles_123_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": 123, "type": "ProfileButton", "unnamed": 1, "visible": 1}
apollo_frmHeader_QFrame = {"name": "frmHeader", "type": "QFrame", "visible": 1, "window": apollo_MainWindow}
frmHeader_rbErrorLogs_QRadioButton = {"container": apollo_frmHeader_QFrame, "name": "rbErrorLogs", "type": "QRadioButton", "visible": 1}
frmHeader_rbFiberInfo_QRadioButton = {"container": apollo_frmHeader_QFrame, "name": "rbFiberInfo", "type": "QRadioButton", "visible": 1}
stackedWidget_stackedWidget_QStackedWidget = {"container": apollo_stackedWidget_QStackedWidget, "name": "stackedWidget", "type": "QStackedWidget", "visible": 1}
stackedWidget_lbDiameterTitle_QLabel = {"container": stackedWidget_stackedWidget_QStackedWidget, "name": "lbDiameterTitle", "type": "QLabel", "visible": 1}
stackedWidget_lbMaximumPowerTitle_QLabel = {"container": stackedWidget_stackedWidget_QStackedWidget, "name": "lbMaximumPowerTitle", "type": "QLabel", "visible": 1}
stackedWidget_lbUsesReminingTitle_QLabel = {"container": stackedWidget_stackedWidget_QStackedWidget, "name": "lbUsesReminingTitle", "type": "QLabel", "visible": 1}
stackedWidget_lbSerialNumberTitle_QLabel = {"container": stackedWidget_stackedWidget_QStackedWidget, "name": "lbSerialNumberTitle", "type": "QLabel", "visible": 1}
stackedWidget_lbExpirationDateTitle_QLabel = {"container": stackedWidget_stackedWidget_QStackedWidget, "name": "lbExpirationDateTitle", "type": "QLabel", "visible": 1}
stackedWidget_errorLogsPage_QFrame = {"container": apollo_stackedWidget_QStackedWidget, "name": "errorLogsPage", "type": "QFrame", "visible": 1}
treatmentLogs_pbDownload_QPushButton = {"name": "pbDownload", "type": "QPushButton", "visible": 1, "window": apollo_MainWindow}
errorLogsPage_pbDownload_QPushButton = {"container": stackedWidget_errorLogsPage_QFrame, "name": "pbDownload", "type": "QPushButton", "visible": 1}
errorLogsPage_tvErrorLog_QTreeView = {"container": stackedWidget_errorLogsPage_QFrame, "name": "tvErrorLog", "type": "QTreeView", "visible": 1}
tvErrorLog_QHeaderView = {"container": errorLogsPage_tvErrorLog_QTreeView, "orientation": 1, "type": "QHeaderView", "unnamed": 1, "visible": 1}
o_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "ЧАС/ДАТА", "type": "HeaderViewItem", "visible": True}
o_HeaderViewItem_2 = {"container": tvErrorLog_QHeaderView, "text": "РЕГИСТРИ ЗА ГРЕШКИ", "type": "HeaderViewItem", "visible": True}
o_HeaderViewItem_3 = {"container": tvErrorLog_QHeaderView, "text": "ОПИСАНИЕ НА ГРЕШКА", "type": "HeaderViewItem", "visible": True}
apollo_btPresets_QPushButton = {"name": "btPresets", "type": "QPushButton", "visible": 1, "window": apollo_MainWindow}
apollo_lbScreenTitle_QLabel = {"name": "lbScreenTitle", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_tvPresets_PresetsTable = {"name": "tvPresets", "type": "PresetsTable", "visible": 1, "window": apollo_MainWindow}
tvPresets_QHeaderView = {"container": apollo_tvPresets_PresetsTable, "orientation": 1, "type": "QHeaderView", "unnamed": 1, "visible": 1}
o_HeaderViewItem_4 = {"container": tvPresets_QHeaderView, "text": "ИМЕ НА ПРЕДВАРИТЕЛНА НАСТРОЙКА", "type": "HeaderViewItem", "visible": True}
o_HeaderViewItem_5 = {"container": tvPresets_QHeaderView, "text": "ЕНЕРГИЯ", "type": "HeaderViewItem", "visible": True}
o_HeaderViewItem_6 = {"container": tvPresets_QHeaderView, "text": "ЧЕСТОТА", "type": "HeaderViewItem", "visible": True}
o_HeaderViewItem_7 = {"container": tvPresets_QHeaderView, "text": "МОЩНОСТ", "type": "HeaderViewItem", "visible": True}
o_HeaderViewItem_8 = {"container": tvPresets_QHeaderView, "text": "ШИРИНА НА ИМПУЛСА", "type": "HeaderViewItem", "visible": True}
centralWidget_lbLang_QLabel = {"container": apollo_centralWidget_QFrame, "name": "lbLang", "type": "QLabel", "visible": 1}
centralWidget_lbVolume_QLabel = {"container": apollo_centralWidget_QFrame, "name": "lbVolume", "type": "QLabel", "visible": 1}
centralWidget_lbBrightness_QLabel = {"container": apollo_centralWidget_QFrame, "name": "lbBrightness", "type": "QLabel", "visible": 1}
apollo_centralWidget_QStackedWidget = {"name": "centralWidget", "type": "QStackedWidget", "visible": 1, "window": apollo_MainWindow}
centralWidget_lbHeader_QLabel = {"container": apollo_centralWidget_QStackedWidget, "name": "lbHeader", "occurrence": 2, "type": "QLabel", "visible": 1}
centralWidget_lbPower_QLabel = {"container": apollo_centralWidget_QStackedWidget, "name": "lbPower", "type": "QLabel", "visible": 1}
centralWidget_pbPulsedMode_QToolButton = {"container": apollo_centralWidget_QStackedWidget, "name": "pbPulsedMode", "type": "QToolButton", "visible": 1}
centralWidget_pbCwMode_QToolButton = {"container": apollo_centralWidget_QStackedWidget, "name": "pbCwMode", "type": "QToolButton", "visible": 1}
centralWidget_lbDualPulse_QLabel = {"container": apollo_centralWidget_QStackedWidget, "name": "lbDualPulse", "type": "QLabel", "visible": 1}
centralWidget_lbPulseWidth_QLabel = {"container": apollo_centralWidget_QStackedWidget, "name": "lbPulseWidth", "type": "QLabel", "visible": 1}
centralWidget_PulseModeWidget_PulseModeWidget = {"container": apollo_centralWidget_QStackedWidget, "name": "PulseModeWidget", "type": "PulseModeWidget", "visible": 1}
apollo_stateSwitch_StateSwitch = {"name": "stateSwitch", "type": "StateSwitch", "visible": 1, "window": apollo_MainWindow}
stateSwitch_lbStandby_QLabel = {"container": apollo_stateSwitch_StateSwitch, "name": "lbStandby", "type": "QLabel", "visible": 1}
stateSwitch_lbReady_QLabel = {"container": apollo_stateSwitch_StateSwitch, "name": "lbReady", "type": "QLabel", "visible": 1}
centralWidget_pbCwMode_QToolButton_2 = {"container": apollo_centralWidget_QStackedWidget, "name": "pbCwMode", "occurrence": 2, "type": "QToolButton", "visible": 1}
question_QPushButton_3 = {"container": apollo_Question_MessageBox, "text": "НЕ", "type": "QPushButton", "unnamed": 1, "visible": 1}
frToolbar_tbAddPreset_QToolButton = {"container": apollo_frToolbar_QFrame, "name": "tbAddPreset", "type": "QToolButton", "visible": 1}
apollo_lbScreenTitle_QLabel_2 = {"name": "lbScreenTitle", "occurrence": 2, "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_lbName_QLabel = {"name": "lbName", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
apollo_pagesWidget_QStackedWidget = {"name": "pagesWidget", "type": "QStackedWidget", "visible": 1, "window": apollo_MainWindow}
pagesWidget_lbHeader_QLabel = {"container": apollo_pagesWidget_QStackedWidget, "name": "lbHeader", "occurrence": 2, "type": "QLabel", "visible": 1}
pagesWidget_lbPower_QLabel = {"container": apollo_pagesWidget_QStackedWidget, "name": "lbPower", "type": "QLabel", "visible": 1}
pagesWidget_lbPulseWidth_QLabel = {"container": apollo_pagesWidget_QStackedWidget, "name": "lbPulseWidth", "type": "QLabel", "visible": 1}
apollo_btPulsedMode_QToolButton = {"name": "btPulsedMode", "type": "QToolButton", "visible": 1, "window": apollo_MainWindow}
apollo_btCwMode_QToolButton = {"name": "btCwMode", "type": "QToolButton", "visible": 1, "window": apollo_MainWindow}
apollo_edName_QLineEdit = {"name": "edName", "type": "QLineEdit", "visible": 1, "window": apollo_MainWindow}
keyboardFrame_KeyButtonLetter_2 = {"container": apollo_keyboardFrame_QFrame, "text": "а", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
keyboardFrame_KeyButtonLetter_3 = {"container": apollo_keyboardFrame_QFrame, "text": "с", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
apollo_btSave_QPushButton = {"name": "btSave", "type": "QPushButton", "visible": 1, "window": apollo_MainWindow}
keyboardFrame_KeyButtonLetter_4 = {"container": apollo_keyboardFrame_QFrame, "text": "ь", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
apollo_btCancel_QPushButton = {"name": "btCancel", "type": "QPushButton", "visible": 1, "window": apollo_MainWindow}
frToolbar_tbEditPreset_QToolButton = {"container": apollo_frToolbar_QFrame, "name": "tbEditPreset", "type": "QToolButton", "visible": 1}
frToolbar_tbDeletePreset_QToolButton = {"container": apollo_frToolbar_QFrame, "name": "tbDeletePreset", "type": "QToolButton", "visible": 1}
apollo_wdNavigationBar_QWidget = {"name": "wdNavigationBar", "occurrence": 2, "type": "QWidget", "visible": 1, "window": apollo_MainWindow}
apollo_btClearName_QToolButton = {"name": "btClearName", "type": "QToolButton", "visible": 1, "window": apollo_MainWindow}
apollo_centralWidget_QWidget = {"name": "centralWidget", "occurrence": 2, "type": "QWidget", "visible": 1, "window": apollo_MainWindow}
keyboardFrame_KeyButtonLetter_5 = {"container": apollo_keyboardFrame_QFrame, "text": "ъ", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
sclProfiles_12_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": 12, "type": "ProfileButton", "unnamed": 1, "visible": 1}
centralWidget_comboBox_ComboBox = {"container": apollo_centralWidget_QStackedWidget, "name": "comboBox", "type": "ComboBox", "visible": 1}
comboBox_lbValue_AutoReducibleFontSizeLabel = {"container": centralWidget_comboBox_ComboBox, "name": "lbValue", "type": "AutoReducibleFontSizeLabel", "visible": 1}
apollo_aivComboBoxPopup_QTreeView = {"name": "aivComboBoxPopup", "type": "QTreeView", "visible": 1, "window": apollo_MainWindow}
comboBox_lbLogo_QLabel = {"container": centralWidget_comboBox_ComboBox, "name": "lbLogo", "type": "QLabel", "visible": 1}
apollo_frmComboBoxHeader_ComboBoxTwin = {"name": "frmComboBoxHeader", "type": "ComboBoxTwin", "visible": 1, "window": apollo_MainWindow}
frmComboBoxHeader_lbValue_AutoReducibleFontSizeLabel = {"container": apollo_frmComboBoxHeader_ComboBoxTwin, "name": "lbValue", "type": "AutoReducibleFontSizeLabel", "visible": 1}
comboBox_lbPixmap_QLabel = {"container": centralWidget_comboBox_ComboBox, "name": "lbPixmap", "type": "QLabel", "visible": 1}
frmComboBoxHeader_lbPixmap_QLabel = {"container": apollo_frmComboBoxHeader_ComboBoxTwin, "name": "lbPixmap", "type": "QLabel", "visible": 1}
centralWidget_frmSettings_QFrame = {"container": apollo_centralWidget_QStackedWidget, "name": "frmSettings", "type": "QFrame", "visible": 1}
sclProfiles_uu_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "uu", "type": "ProfileButton", "unnamed": 1, "visible": 1}
apollo_editFrame_QFrame = {"name": "editFrame", "type": "QFrame", "visible": 1, "window": apollo_MainWindow}
editFrame_tbClear_QToolButton = {"container": apollo_editFrame_QFrame, "name": "tbClear", "type": "QToolButton", "visible": 1}
keyboardFrame_t_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "t", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
apollo_Warning_MessageBox = {"name": "Warning", "type": "MessageBox", "visible": 1, "window": apollo_MainWindow}
warning_OK_QPushButton = {"container": apollo_Warning_MessageBox, "text": "OK", "type": "QPushButton", "unnamed": 1, "visible": 1}
keyboardFrame_Cancel_KeyButtonCancel = {"container": apollo_keyboardFrame_QFrame, "text": "Cancel", "type": "KeyButtonCancel", "unnamed": 1, "visible": 1}
wdKeypad_pushButton_8_QPushButton = {"container": passwordScreen_wdKeypad_Keypad, "name": "pushButton_8", "type": "QPushButton", "visible": 1}
sclProfiles_uut_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "uut", "type": "ProfileButton", "unnamed": 1, "visible": 1}
keyboardFrame_i_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "i", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
sclProfiles_i_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "i", "type": "ProfileButton", "unnamed": 1, "visible": 1}
centralWidget_pbReduce_QPushButton = {"container": apollo_centralWidget_QStackedWidget, "name": "pbReduce", "type": "QPushButton", "visible": 1}
keyboardFrame_keyboardWidget_KeyboardWidget = {"container": apollo_keyboardFrame_QFrame, "name": "keyboardWidget", "type": "KeyboardWidget", "visible": 1}
question_S_QPushButton = {"container": apollo_Question_MessageBox, "text": "SÍ", "type": "QPushButton", "unnamed": 1, "visible": 1}
sclProfiles_1_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": 1, "type": "ProfileButton", "unnamed": 1, "visible": 1}
warning_TextLabel_QLabel = {"container": apollo_Warning_MessageBox, "name": "TextLabel", "type": "QLabel", "visible": 1}
keyboardFrame_0_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": 0, "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
sclProfiles_90_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": 90, "type": "ProfileButton", "unnamed": 1, "visible": 1}
sclProfiles_909_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": 909, "type": "ProfileButton", "unnamed": 1, "visible": 1}
sclProfiles_10_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": 10, "type": "ProfileButton", "unnamed": 1, "visible": 1}
sclProfiles_107_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": 107, "type": "ProfileButton", "unnamed": 1, "visible": 1}
apollo_tbAssistant_QToolButton = {"name": "tbAssistant", "type": "QToolButton", "visible": 1, "window": apollo_MainWindow}
apollo_frWizardPlace_WizardWidget = {"name": "frWizardPlace", "type": "WizardWidget", "visible": 1, "window": apollo_MainWindow}
frWizardPlace_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Литотрипсия", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardButton_2 = {"container": apollo_frWizardPlace_WizardWidget, "text": "Бъбрек", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_6_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Малък\n(<6)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_500_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Мек\n(<500)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_HU_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "ПЛЪТНОСТ НА КАМЪКА (HU)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_MM_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "РАЗМЕР НА КАМЪКА (MM)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "МЕСТОПОЛОЖЕНИЕ", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_WizardTitle_2 = {"container": apollo_frWizardPlace_WizardWidget, "text": "ТИП ТЕРАПИЯ", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_WizardButton_3 = {"container": apollo_frWizardPlace_WizardWidget, "text": "Меки тъкани", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardButton_4 = {"container": apollo_frWizardPlace_WizardWidget, "text": "Тумор|Хемостаза", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_BPH_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "BPH", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardButton_5 = {"container": apollo_frWizardPlace_WizardWidget, "text": "Енуклеация|Хемостаза", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardButton_6 = {"container": apollo_frWizardPlace_WizardWidget, "text": "Пикочен мехур", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardButton_7 = {"container": apollo_frWizardPlace_WizardWidget, "text": "Неизвестно", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardButton_8 = {"container": apollo_frWizardPlace_WizardWidget, "occurrence": 2, "text": "Неизвестно", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Title_QLabel = {"container": apollo_frWizardPlace_WizardWidget, "name": "Title", "type": "QLabel", "visible": 1}
frWizardPlace_WizardApplyButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "ПРОДЪЛЖАВАНЕ>>>", "type": "WizardApplyButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardTitle_3 = {"container": apollo_frWizardPlace_WizardWidget, "text": "Среден\n(6-10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_6_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Среден\n(6-10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_500_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Среден\n(500-1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Голям\n(>10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Твърд\n(>1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardButton_9 = {"container": apollo_frWizardPlace_WizardWidget, "text": "Уретер", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardButton_10 = {"container": apollo_frWizardPlace_WizardWidget, "text": "Вапориране|Хемостаза", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardButton_11 = {"container": apollo_frWizardPlace_WizardWidget, "text": "Разрез|Хемостаза", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardButton_12 = {"container": apollo_frWizardPlace_WizardWidget, "text": "Енуклеация|Ниска мощност", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WizardTitle_4 = {"container": apollo_frWizardPlace_WizardWidget, "text": "ЛЯВ ПЕДАЛ|ДЕСЕН ПЕДАЛ", "type": "WizardTitle", "unnamed": 1, "visible": 1}
keyboardFrame_KeyButtonShift = {"aboveWidget": keyboardFrame_KeyButtonLetter_3, "container": apollo_keyboardFrame_QFrame, "type": "KeyButtonShift", "unnamed": 1, "visible": 1}
keyboardFrame_KeyButtonLetter_6 = {"container": apollo_keyboardFrame_QFrame, "text": "Х", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}
aivComboBoxPopup_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Енуклеация", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_2 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ниска мощност", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_3 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Песъчинки в бъбрека (високо)", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_4 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Песъчинки в бъбрека (ниско)", "type": "QModelIndex"}
aivComboBoxPopup_Popcorn_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Техника Popcorn в бъбрека", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_5 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Фрагментиране в бъбрека (високо)", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_6 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Фрагментиране в бъбрека (ниско)", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_7 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Уретер (фрагментиране)", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_8 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Песъчинки, уретер", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_9 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Фрагментиране в пикочния мехур", "type": "QModelIndex"}
aivComboBoxPopup_QScrollBar = {"container": apollo_aivComboBoxPopup_QTreeView, "type": "QScrollBar", "unnamed": 1, "visible": 1}
aivComboBoxPopup_QModelIndex_10 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "КОАГУЛАЦИЯ", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_11 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Енуклеация в простатата (високо)", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_12 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Енуклеация в простатата (ниско)", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_13 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Вапориране за тъкан (с импулс)", "type": "QModelIndex"}
aivComboBoxPopup_CW_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Вапориране за тъкан (CW)", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_14 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Аблация/ексцизия на тумор ", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_15 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Фрагментиране в бъбрека", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_16 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Песъчинки в бъбрека", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_17 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Уретер фрагментиране", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_18 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Фрагментация на пикочния мехур", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_19 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Вапориране", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_20 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Хемостаза", "type": "QModelIndex"}
aivComboBoxPopup_QModelIndex_21 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Тумор", "type": "QModelIndex"}
frWizardPlace_tbHome_QToolButton = {"container": apollo_frWizardPlace_WizardWidget, "name": "tbHome", "type": "QToolButton", "visible": 1}
centralWidget_wdLeftPedal_PedalSettingsWidget = {"container": apollo_centralWidget_QStackedWidget, "name": "wdLeftPedal", "type": "PedalSettingsWidget", "visible": 1}
centralWidget_pbSaveSettings_QPushButton = {"container": apollo_centralWidget_QStackedWidget, "name": "pbSaveSettings", "type": "QPushButton", "visible": 1}
tvPresets_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Песъчинки в бъбрека (високо)", "type": "QModelIndex"}
tvPresets_QModelIndex_2 = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Песъчинки в бъбрека (ниско)", "type": "QModelIndex"}
tvPresets_Popcorn_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Техника Popcorn в бъбрека", "type": "QModelIndex"}
tvPresets_QModelIndex_3 = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Фрагментиране в бъбрека (високо)", "type": "QModelIndex"}
tvPresets_QModelIndex_4 = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Фрагментиране в бъбрека (ниско)", "type": "QModelIndex"}
tvPresets_QModelIndex_5 = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Уретер (фрагментиране)", "type": "QModelIndex"}
tvPresets_QModelIndex_6 = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Песъчинки, уретер", "type": "QModelIndex"}
tvPresets_QModelIndex_7 = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Фрагментиране в пикочния мехур", "type": "QModelIndex"}
tvPresets_QModelIndex_8 = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "КОАГУЛАЦИЯ", "type": "QModelIndex"}
tvPresets_QModelIndex_9 = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Енуклеация в простатата (високо)", "type": "QModelIndex"}
tvPresets_QModelIndex_10 = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Енуклеация в простатата (ниско)", "type": "QModelIndex"}
tvPresets_QModelIndex_11 = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Вапориране за тъкан (с импулс)", "type": "QModelIndex"}
tvPresets_CW_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Вапориране за тъкан (CW)", "type": "QModelIndex"}
tvPresets_QModelIndex_12 = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Аблация/ексцизия на тумор ", "type": "QModelIndex"}


# Additional object definitions from names.py (missing in Bulgarian file)
frmPopup_lbTitle_QLabel = {"container": alarmsListScreen_frmPopup_AlarmNotificationPopup, "name": "lbTitle", "type": "QLabel", "visible": 1}

centralWidget_lbHeader_QLabel_2 = {"container": apollo_centralWidget_QStackedWidget, "name": "lbHeader", "type": "QLabel", "visible": 1}

centralWidget_btDualPulse_ButtonWithClickSound = {"container": apollo_centralWidget_QStackedWidget, "name": "btDualPulse", "type": "ButtonWithClickSound", "visible": 1}

centralWidget_PulseModeWidget_PulseModeWidget_2 = {"container": apollo_centralWidget_QStackedWidget, "name": "PulseModeWidget", "occurrence": 2, "type": "PulseModeWidget", "visible": 1}

apollo_frmComboBoxShadow_QFrame = {"name": "frmComboBoxShadow", "type": "QFrame", "visible": 1, "window": apollo_MainWindow}

pRESET_NAME_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "PRESET NAME", "type": "HeaderViewItem", "visible": True}

eNERGY_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "ENERGY", "type": "HeaderViewItem", "visible": True}

fREQUENCY_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "FREQUENCY", "type": "HeaderViewItem", "visible": True}

pOWER_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "POWER", "type": "HeaderViewItem", "visible": True}

pULSE_WIDTH_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "PULSE WIDTH", "type": "HeaderViewItem", "visible": True}

pagesWidget_PulseModeWidget_PulseModeWidget = {"container": apollo_pagesWidget_QStackedWidget, "name": "PulseModeWidget", "type": "PulseModeWidget", "visible": 1}

pagesWidget_lbHeader_QLabel_2 = {"container": apollo_pagesWidget_QStackedWidget, "name": "lbHeader", "type": "QLabel", "visible": 1}

centralWidget_lbHeader_QLabel_3 = {"container": apollo_centralWidget_QFrame, "name": "lbHeader", "type": "QLabel", "visible": 1}

frmHeader_lbHeader_QLabel = {"container": apollo_frmHeader_QFrame, "name": "lbHeader", "type": "QLabel", "visible": 1}

dATE_TIME_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DATE TIME", "type": "HeaderViewItem", "visible": True}

eRROR_CODE_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "ERROR CODE", "type": "HeaderViewItem", "visible": True}

eRROR_DESCRIPTION_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "ERROR DESCRIPTION", "type": "HeaderViewItem", "visible": True}

stackedWidget_lbTitle_QLabel = {"container": stackedWidget_stackedWidget_QStackedWidget, "name": "lbTitle", "type": "QLabel", "visible": 1}

question_YES_QPushButton = {"container": apollo_Question_MessageBox, "text": "YES", "type": "QPushButton", "unnamed": 1, "visible": 1}

wdKeypad_pushButton_5_QPushButton = {"container": passwordScreen_wdKeypad_Keypad, "name": "pushButton_5", "type": "QPushButton", "visible": 1}

passwordScreen_mInvalidPassNotif_QLabel = {"container": apollo_PasswordScreen_PasswordScreen, "name": "mInvalidPassNotif", "type": "QLabel", "visible": 1}

passwordScreen_pbBackspace_QPushButton = {"container": apollo_PasswordScreen_PasswordScreen, "name": "pbBackspace", "type": "QPushButton", "visible": 1}

keyboardFrame_h_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "h", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}

keyboardFrame_u_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "u", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}

keyboardFrame_v_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "v", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}

keyboardFrame_r_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "r", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}

keyboardFrame_a_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "a", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}

keyboardFrame_x_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "x", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}

keyboardFrame_123_KeyButtonSpace = {"aboveWidget": keyboardFrame_x_KeyButtonLetter, "container": apollo_keyboardFrame_QFrame, "leftWidget": keyboardFrame_123_KeyButtonNumSwitch, "type": "KeyButtonSpace", "unnamed": 1, "visible": 1}

sclProfiles_thuvera_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "thuvera", "type": "ProfileButton", "unnamed": 1, "visible": 1}

sclProfiles_thuvera_1_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "thuvera 1", "type": "ProfileButton", "unnamed": 1, "visible": 1}

question_CANCEL_QPushButton = {"container": apollo_Question_MessageBox, "text": "CANCEL", "type": "QPushButton", "unnamed": 1, "visible": 1}

keyboardFrame_p_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "p", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}

keyboardFrame_s_KeyButtonLetter = {"container": apollo_keyboardFrame_QFrame, "text": "s", "type": "KeyButtonLetter", "unnamed": 1, "visible": 1}

aivComboBoxPopup_Kidney_Dust_High_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Kidney Dust (High)", "type": "QModelIndex"}

aivComboBoxPopup_Kidney_Dust_Low_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Kidney Dust (Low)", "type": "QModelIndex"}

aivComboBoxPopup_Kidney_Popcorn_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Kidney Popcorn", "type": "QModelIndex"}

aivComboBoxPopup_Kidney_Fragment_High_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Kidney Fragment (High)", "type": "QModelIndex"}

aivComboBoxPopup_Kidney_Fragment_Low_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Kidney Fragment (Low)", "type": "QModelIndex"}

aivComboBoxPopup_Ureter_Fragment_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ureter (Fragment)", "type": "QModelIndex"}

aivComboBoxPopup_Ureter_Dust_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ureter Dust", "type": "QModelIndex"}

aivComboBoxPopup_Bladder_Fragment_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Bladder Fragment", "type": "QModelIndex"}

aivComboBoxPopup_COAG_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "COAG", "type": "QModelIndex"}

aivComboBoxPopup_Prostate_Enucleate_High_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prostate Enucleate (High)", "type": "QModelIndex"}

aivComboBoxPopup_Prostate_Enucleate_Low_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prostate Enucleate (Low)", "type": "QModelIndex"}

aivComboBoxPopup_Tissue_Vaporize_Pulsed_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Tissue Vaporize (Pulsed)", "type": "QModelIndex"}

aivComboBoxPopup_Tissue_Vaporize_CW_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Tissue Vaporize (CW)", "type": "QModelIndex"}

aivComboBoxPopup_Tumor_Ablation_Excision_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Tumor Ablation/Excision", "type": "QModelIndex"}

apollo_wdLogo_QWidget = {"name": "wdLogo", "type": "QWidget", "visible": 1, "window": apollo_MainWindow}

question_NO_QPushButton = {"container": apollo_Question_MessageBox, "text": "NO", "type": "QPushButton", "unnamed": 1, "visible": 1}

sclProfiles_thuveraa_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "thuveraa", "type": "ProfileButton", "unnamed": 1, "visible": 1}

frWizardPlace_TREATMENT_TYPE_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "TREATMENT TYPE", "type": "WizardTitle", "unnamed": 1, "visible": 1}

frWizardPlace_Lithotripsy_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Lithotripsy", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Soft_Tissue_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Soft Tissue", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_LOCATION_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "LOCATION", "type": "WizardTitle", "unnamed": 1, "visible": 1}

frWizardPlace_STONE_SIZE_MM_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "STONE SIZE (MM)", "type": "WizardTitle", "unnamed": 1, "visible": 1}

frWizardPlace_STONE_DENSITY_HU_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "STONE DENSITY (HU)", "type": "WizardTitle", "unnamed": 1, "visible": 1}

frWizardPlace_Kidney_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Kidney", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Small_6_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Small\n(<6)", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Medium_6_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Medium\n(6-10)", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Large_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Large\n(>10)", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Unknown_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Unknown", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Soft_500_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Soft\n(<500)", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Medium_500_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Medium\n(500-1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Hard_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Hard\n(>1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Ureter_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Ureter", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Bladder_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Bladder", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_LEFT_PEDAL_RIGHT_PEDAL_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "LEFT PEDAL|RIGHT PEDAL", "type": "WizardTitle", "unnamed": 1, "visible": 1}

frWizardPlace_Vaporize_Hemostasis_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Vaporize|Hemostasis", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Tumor_Hemostasis_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Tumor|Hemostasis", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Incision_Hemostasis_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Incision|Hemostasis", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Enucleation_Hemostasis_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enucleation|Hemostasis", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_Enucleation_Low_Power_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enucleation|Low Power", "type": "WizardButton", "unnamed": 1, "visible": 1}

frWizardPlace_ADVANCE_WizardApplyButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "ADVANCE>>>", "type": "WizardApplyButton", "unnamed": 1, "visible": 1}

sclProfiles_thuveraaa_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "thuveraaa", "type": "ProfileButton", "unnamed": 1, "visible": 1}

aivComboBoxPopup_Low_Power_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Low Power", "type": "QModelIndex"}

aivComboBoxPopup_Enucleation_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enucleation", "type": "QModelIndex"}

aivComboBoxPopup_Kidney_Fragment_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Kidney Fragment", "type": "QModelIndex"}

aivComboBoxPopup_Kidney_Dust_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Kidney Dust", "type": "QModelIndex"}

aivComboBoxPopup_Ureter_Fragment_QModelIndex_2 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ureter Fragment", "type": "QModelIndex"}

aivComboBoxPopup_Bladder_Fragmentation_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Bladder Fragmentation", "type": "QModelIndex"}

aivComboBoxPopup_Vaporize_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporize", "type": "QModelIndex"}

aivComboBoxPopup_Hemostasis_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Hemostasis", "type": "QModelIndex"}

aivComboBoxPopup_Tumor_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Tumor", "type": "QModelIndex"}

aivComboBoxPopup_Incision_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Incision", "type": "QModelIndex"}

centralWidget_pbReduce_QPushButton_2 = {"container": apollo_centralWidget_QStackedWidget, "name": "pbReduce", "occurrence": 2, "type": "QPushButton", "visible": 1}

apollo_TextLabel_QLabel = {"name": "TextLabel", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}

apollo_YES_QPushButton = {"text": "YES", "type": "QPushButton", "unnamed": 1, "visible": 1, "window": apollo_MainWindow}

apollo_NO_QPushButton = {"text": "NO", "type": "QPushButton", "unnamed": 1, "visible": 1, "window": apollo_MainWindow}

apollo_pbDownload_QPushButton = {"name": "pbDownload", "type": "QPushButton", "visible": 1, "window": apollo_MainWindow}

apollo_wdTotalEnergy_QWidget = {"name": "wdTotalEnergy", "type": "QWidget", "visible": 1, "window": apollo_MainWindow}
question_ANO_QPushButton = {"container": apollo_Question_MessageBox, "text": "ANO", "type": "QPushButton", "unnamed": 1, "visible": 1}
question_NE_QPushButton = {"container": apollo_Question_MessageBox, "text": "NE", "type": "QPushButton", "unnamed": 1, "visible": 1}
apollo_lbApolloLogo_QLabel = {"name": "lbApolloLogo", "type": "QLabel", "visible": 1, "window": apollo_MainWindow}
tvErrorLog_Device_Configuration_Error_Please_restart_the_system_Contact_manufacturer_if_the_error_persists_QModelIndex = {"column": 2, "container": errorLogsPage_tvErrorLog_QTreeView, "text": "Device Configuration Error Please restart the system. Contact manufacturer if the error persists.", "type": "QModelIndex"}
dATUM_TIJD_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DATUM TIJD", "type": "HeaderViewItem", "visible": True}
fOUTCODE_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "FOUTCODE", "type": "HeaderViewItem", "visible": True}
fOUTBESCHRIJVING_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "FOUTBESCHRIJVING", "type": "HeaderViewItem", "visible": True}
question_JA_QPushButton = {"container": apollo_Question_MessageBox, "text": "JA", "type": "QPushButton", "unnamed": 1, "visible": 1}
question_GEEN_QPushButton = {"container": apollo_Question_MessageBox, "text": "KYLLÄ", "type": "QPushButton", "unnamed": 1, "visible": 1}
keyboardFrame_123_Cijfers_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "&123\nCijfers", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
question_ANNULEREN_QPushButton = {"container": apollo_Question_MessageBox, "text": "ANNULEREN", "type": "QPushButton", "unnamed": 1, "visible": 1}
aivComboBoxPopup_Niergruis_hoog_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Niergruis (hoog)", "type": "QModelIndex"}
aivComboBoxPopup_Niergruis_laag_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Niergruis (laag)", "type": "QModelIndex"}
aivComboBoxPopup_Niersteenfragmenten_met_popcornstructuur_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Niersteenfragmenten met popcornstructuur", "type": "QModelIndex"}
aivComboBoxPopup_Nierfragment_Hoog_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Nierfragment (Hoog)", "type": "QModelIndex"}
aivComboBoxPopup_Nierfragment_Laag_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Nierfragment (Laag)", "type": "QModelIndex"}
aivComboBoxPopup_Uretergruis_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Uretergruis", "type": "QModelIndex"}
aivComboBoxPopup_Blaasfragment_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Blaasfragment", "type": "QModelIndex"}
aivComboBoxPopup_Prostaatenucleatie_hoog_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prostaatenucleatie (hoog)", "type": "QModelIndex"}
aivComboBoxPopup_Prostaatenucleatie_laag_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prostaatenucleatie (laag)", "type": "QModelIndex"}
aivComboBoxPopup_Weefsel_verdampen_gepulseerd_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Weefsel verdampen (gepulseerd)", "type": "QModelIndex"}
aivComboBoxPopup_Weefsel_verdampen_CW_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Weefsel verdampen (CW)", "type": "QModelIndex"}
aivComboBoxPopup_Tumorablatie_excisie_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Tumorablatie/-excisie ", "type": "QModelIndex"}
apollo_centralWidget_QWidget_2 = {"name": "centralWidget", "type": "QWidget", "visible": 1, "window": apollo_MainWindow}
tvPresets_QScrollBar = {"container": apollo_tvPresets_PresetsTable, "type": "QScrollBar", "unnamed": 1, "visible": 1}
nAAM_VOORINSTELLING_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "NAAM VOORINSTELLING", "type": "HeaderViewItem", "visible": True}
eNERGIE_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "ENERGIE", "type": "HeaderViewItem", "visible": True}
fREQUENTIE_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "FREQUENTIE", "type": "HeaderViewItem", "visible": True}
vERMOGEN_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "VERMOGEN", "type": "HeaderViewItem", "visible": True}
pULSBREEDTE_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "PULSBREEDTE", "type": "HeaderViewItem", "visible": True}
tvPresets_Niergruis_hoog_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Niergruis (hoog)", "type": "QModelIndex"}
tvPresets_Niergruis_laag_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Niergruis (laag)", "type": "QModelIndex"}
tvPresets_Niersteenfragmenten_met_popcornstructuur_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Niersteenfragmenten met popcornstructuur", "type": "QModelIndex"}
tvPresets_Nierfragment_Hoog_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Nierfragment (Hoog)", "type": "QModelIndex"}
tvPresets_Nierfragment_Laag_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Nierfragment (Laag)", "type": "QModelIndex"}
tvPresets_Ureter_Fragment_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Ureter (Fragment)", "type": "QModelIndex"}
tvPresets_Uretergruis_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Uretergruis", "type": "QModelIndex"}
tvPresets_Blaasfragment_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Blaasfragment", "type": "QModelIndex"}
tvPresets_COAG_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "COAG", "type": "QModelIndex"}
tvPresets_Prostaatenucleatie_hoog_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Prostaatenucleatie (hoog)", "type": "QModelIndex"}
tvPresets_Prostaatenucleatie_laag_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Prostaatenucleatie (laag)", "type": "QModelIndex"}
tvPresets_Weefsel_verdampen_gepulseerd_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Weefsel verdampen (gepulseerd)", "type": "QModelIndex"}
tvPresets_Weefsel_verdampen_CW_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Weefsel verdampen (CW)", "type": "QModelIndex"}
tvPresets_Tumorablatie_excisie_QModelIndex = {"column": 0, "container": apollo_tvPresets_PresetsTable, "text": "Tumorablatie/-excisie ", "type": "QModelIndex"}
frWizardPlace_TYPE_BEHANDELING_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "TYPE BEHANDELING", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Lithotripsie_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Lithotripsie", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Weke_delen_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Weke delen", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_LOCATIE_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "LOCATIE", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_STEENGROOTTE_MM_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "STEENGROOTTE (MM)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_STEENDICHTHEID_HU_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "STEENDICHTHEID (HU)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Nier_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Nier", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Blaas_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Blaas", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Klein_6_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Klein\n(<6)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Zacht_500_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Zacht\n(<500)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Groot_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Groot\n(>10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Onbekend_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Onbekend", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_PEDAAL_LINKS_PEDAAL_RECHTS_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "PEDAAL LINKS|PEDAAL RECHTS", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Verdampen_Hemostase_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Verdampen|Hemostase", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Tumor_Hemostase_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Tumor|Hemostase", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Incisie_Hemostase_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Incisie|Hemostase", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enucleatie_Hemostase_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enucleatie|Hemostase", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enucleatie_Laag_vermogen_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enucleatie|Laag vermogen", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_OPVOEREN_WizardApplyButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "OPVOEREN>>>", "type": "WizardApplyButton", "unnamed": 1, "visible": 1}
aivComboBoxPopup_Enucleatie_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enucleatie", "type": "QModelIndex"}
aivComboBoxPopup_Hemostase_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Hemostase", "type": "QModelIndex"}
aivComboBoxPopup_Laag_vermogen_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Laag vermogen", "type": "QModelIndex"}
aivComboBoxPopup_Nierfragment_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Nierfragment", "type": "QModelIndex"}
aivComboBoxPopup_Niergruis_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Niergruis", "type": "QModelIndex"}
aivComboBoxPopup_Blaasfragmentatie_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Blaasfragmentatie", "type": "QModelIndex"}
aivComboBoxPopup_Blaasfragmentatie_QModelIndex_2 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "occurrence": 2, "text": "Blaasfragmentatie", "type": "QModelIndex"}
aivComboBoxPopup_Verdampen_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Verdampen", "type": "QModelIndex"}
aivComboBoxPopup_Incisie_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Incisie", "type": "QModelIndex"}
apollo_wdProfile_QWidget = {"name": "wdProfile", "type": "QWidget", "visible": 1, "window": apollo_MainWindow}
p_IV_MM_R_N_KELLONAIKA_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "PÄIVÄMMÄÄRÄN KELLONAIKA", "type": "HeaderViewItem", "visible": True}
vIAN_KUVAUS_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "VIAN KUVAUS", "type": "HeaderViewItem", "visible": True}
vIKAKOODI_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "VIKAKOODI", "type": "HeaderViewItem", "visible": True}
aivComboBoxPopup_Munuaiskivihiukkaset_paljon_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Munuaiskivihiukkaset (paljon)", "type": "QModelIndex"}
aivComboBoxPopup_Munuaiskivihiukkaset_v_h_n_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Munuaiskivihiukkaset (vähän)", "type": "QModelIndex"}
aivComboBoxPopup_Munuaispopcorn_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Munuaispopcorn", "type": "QModelIndex"}
aivComboBoxPopup_Munuaiskivipalat_paljon_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Munuaiskivipalat (paljon)", "type": "QModelIndex"}
aivComboBoxPopup_Munuaiskivipalat_v_h_n_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Munuaiskivipalat (vähän)", "type": "QModelIndex"}
aivComboBoxPopup_Virtsaputki_pala_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Virtsaputki (pala)", "type": "QModelIndex"}
aivComboBoxPopup_Hiukkaset_virtsaputkessa_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Hiukkaset virtsaputkessa", "type": "QModelIndex"}
aivComboBoxPopup_Pala_virtsarakossa_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Pala virtsarakossa", "type": "QModelIndex"}
aivComboBoxPopup_Eturauhasen_enukleaatio_suuri_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Eturauhasen enukleaatio (suuri)", "type": "QModelIndex"}
aivComboBoxPopup_Eturauhasen_enukleaatio_pieni_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Eturauhasen enukleaatio (pieni)", "type": "QModelIndex"}
aivComboBoxPopup_Kudoken_h_yrystys_pulssinen_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Kudoken höyrystys (pulssinen)", "type": "QModelIndex"}
aivComboBoxPopup_Kudoksen_h_yrystys_CW_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Kudoksen höyrystys (CW)", "type": "QModelIndex"}
aivComboBoxPopup_Tuumorin_ablaatio_poistaminen_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Tuumorin ablaatio/poistaminen ", "type": "QModelIndex"}
eSIASETUKSEN_NIMI_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "ESIASETUKSEN NIMI", "type": "HeaderViewItem", "visible": True}
eNERGIA_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "ENERGIA", "type": "HeaderViewItem", "visible": True}
tAAJUUS_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "TAAJUUS", "type": "HeaderViewItem", "visible": True}
tEHO_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "TEHO", "type": "HeaderViewItem", "visible": True}
pULSSINLEVEYS_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "PULSSINLEVEYS", "type": "HeaderViewItem", "visible": True}
keyboardFrame_123_Numerot_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "&123\nNumerot", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
question_KYLL_QPushButton = {"container": apollo_Question_MessageBox, "text": "KYLLÄ", "type": "QPushButton", "unnamed": 1, "visible": 1}
stateSwitch_lbError_QLabel = {"container": apollo_stateSwitch_StateSwitch, "name": "lbError", "type": "QLabel", "visible": 1}
question_OUI_QPushButton = {"container": apollo_Question_MessageBox, "text": "OUI", "type": "QPushButton", "unnamed": 1, "visible": 1}
sclProfiles_Par_d_faut_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "Par défaut", "type": "ProfileButton", "unnamed": 1, "visible": 1}
question_EI_QPushButton = {"container": apollo_Question_MessageBox, "text": "EI", "type": "QPushButton", "unnamed": 1, "visible": 1}
sclProfiles_Oletus_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "Oletus", "type": "ProfileButton", "unnamed": 1, "visible": 1}
question_PERUUTA_QPushButton = {"container": apollo_Question_MessageBox, "text": "PERUUTA", "type": "QPushButton", "unnamed": 1, "visible": 1}
frWizardPlace_HOIDON_TYYPPI_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "HOIDON TYYPPI", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_litotripsia_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "litotripsia", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_pehmyt_kudos_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "pehmyt kudos", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Hyv_nlaatuinen_eturauhasen_liikakasvu_BPH_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Hyvänlaatuinen eturauhasen\nliikakasvu (BPH)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_SIJAINTI_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "SIJAINTI", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_KIVEN_KOKO_mm_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "KIVEN KOKO (mm)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_KIVEN_TIHEYS_HU_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "KIVEN TIHEYS (HU)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_munuainen_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "munuainen", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_virtsaputki_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "virtsaputki", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_virtsarakko_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "virtsarakko", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_pieni_6_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "pieni\n(<6)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_keskikokoinen_6_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "keskikokoinen\n(6-10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_suuri_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "suuri\n(>10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_tuntematon_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "tuntematon", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_pehme_500_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "pehmeä\n(<500)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_keskikokoinen_500_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "keskikokoinen\n(500-1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_kova_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "kova\n(>1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_VASEMMANPUOLEINEN_POLJIN_OIKEANPUOLEINEN_POLJIN_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "VASEMMANPUOLEINEN POLJIN|OIKEANPUOLEINEN POLJIN", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_h_yrysty_hemostaasi_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "höyrystyä|hemostaasi", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_tuumori_hemostaasi_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "tuumori|hemostaasi", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_viilto_hemostaasi_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "viilto|hemostaasi", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_enukleaatio_hemostaasi_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "enukleaatio|hemostaasi", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_enukleaatio_pieni_teho_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "enukleaatio|pieni teho", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_ENNAKKO_WizardApplyButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "ENNAKKO>>>", "type": "WizardApplyButton", "unnamed": 1, "visible": 1}
aivComboBoxPopup_enukleaatio_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "enukleaatio", "type": "QModelIndex"}
aivComboBoxPopup_pieni_teho_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "pieni teho", "type": "QModelIndex"}
aivComboBoxPopup_Munuaiskivipalat_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Munuaiskivipalat", "type": "QModelIndex"}
aivComboBoxPopup_Munuaiskivihiukkaset_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Munuaiskivihiukkaset", "type": "QModelIndex"}
aivComboBoxPopup_Virtsaputki_pala_QModelIndex_2 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Virtsaputki pala", "type": "QModelIndex"}
aivComboBoxPopup_Virtsarakon_pirstoutuminen_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Virtsarakon pirstoutuminen", "type": "QModelIndex"}
aivComboBoxPopup_h_yrysty_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "höyrystyä", "type": "QModelIndex"}
aivComboBoxPopup_hemostaasi_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "hemostaasi", "type": "QModelIndex"}
aivComboBoxPopup_tuumori_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "tuumori", "type": "QModelIndex"}
aivComboBoxPopup_viilto_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "viilto", "type": "QModelIndex"}
apollo_WizardScreen_WizardScreen = {"name": "WizardScreen", "type": "WizardScreen", "visible": 1, "window": apollo_MainWindow}
question_NEIN_QPushButton = {"container": apollo_Question_MessageBox, "text": "NEIN", "type": "QPushButton", "unnamed": 1, "visible": 1}
sclProfiles_Standard_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "Standard", "type": "ProfileButton", "unnamed": 1, "visible": 1}
keyboardFrame_123_Ziffern_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "&123\nZiffern", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
question_ABBRECHEN_QPushButton = {"container": apollo_Question_MessageBox, "text": "ABBRECHEN", "type": "QPushButton", "unnamed": 1, "visible": 1}
dATUM_ZEIT_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DATUM ZEIT", "type": "HeaderViewItem", "visible": True}
fEHLERCODE_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "FEHLERCODE", "type": "HeaderViewItem", "visible": True}
fEHLERBESCHREIBUNG_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "FEHLERBESCHREIBUNG", "type": "HeaderViewItem", "visible": True}
aivComboBoxPopup_Nieren_Dust_hoch_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Nieren-Dust (hoch)", "type": "QModelIndex"}
aivComboBoxPopup_Nieren_Dust_niedrig_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Nieren-Dust (niedrig)", "type": "QModelIndex"}
aivComboBoxPopup_Nieren_Popcorn_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Nieren-Popcorn", "type": "QModelIndex"}
aivComboBoxPopup_Nieren_Fragment_hoch_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Nieren-Fragment (hoch)", "type": "QModelIndex"}
aivComboBoxPopup_Nieren_Fragment_niedrig_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Nieren-Fragment (niedrig)", "type": "QModelIndex"}
aivComboBoxPopup_Ureter_Dust_QModelIndex_2 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ureter-Dust", "type": "QModelIndex"}
aivComboBoxPopup_Harnblasen_Fragment_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Harnblasen-Fragment", "type": "QModelIndex"}
aivComboBoxPopup_Prostata_Enukleat_hoch_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prostata-Enukleat (hoch)", "type": "QModelIndex"}
aivComboBoxPopup_Prostata_Enukleat_niedrig_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prostata-Enukleat (niedrig)", "type": "QModelIndex"}
aivComboBoxPopup_Gewebe_Vaporisation_gepulst_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Gewebe-Vaporisation (gepulst)", "type": "QModelIndex"}
aivComboBoxPopup_Gewebe_Vaporisation_CW_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Gewebe-Vaporisation (CW)", "type": "QModelIndex"}
aivComboBoxPopup_Tumorablation_Exzision_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Tumorablation/Exzision ", "type": "QModelIndex"}
frWizardPlace_BEHANDLUNGSART_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "BEHANDLUNGSART", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Lithotrypsie_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Lithotrypsie", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Weichteilgewebe_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Weichteilgewebe", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_BEREICH_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "BEREICH", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_STEINGR_SSE_MM_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "STEINGRÖSSE (MM)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_STEINDICHTE_HU_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "STEINDICHTE (HU)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Niere_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Niere", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Harnblase_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Harnblase", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Mittel_6_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Mittel\n(6-10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Gro_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Groß\n(>10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Unbekannt_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Unbekannt", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Weich_500_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Weich\n(<500)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Mittel_500_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Mittel\n(500-1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Hart_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Hart\n(>1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_PEDAL_LINKS_PEDAL_RECHTS_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "PEDAL LINKS|PEDAL RECHTS", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Vaporisieren_H_mostase_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Vaporisieren|Hämostase", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Tumor_H_mostase_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Tumor|Hämostase", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Inzision_H_mostase_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Inzision|Hämostase", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enukleation_H_mostase_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enukleation|Hämostase", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enukleation_Niedrige_Leistung_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enukleation|Niedrige Leistung", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_WEITER_WizardApplyButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "WEITER>>>", "type": "WizardApplyButton", "unnamed": 1, "visible": 1}
aivComboBoxPopup_Enukleation_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enukleation", "type": "QModelIndex"}
aivComboBoxPopup_Niedrige_Leistung_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Niedrige Leistung", "type": "QModelIndex"}
aivComboBoxPopup_Nieren_Fragment_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Nieren-Fragment", "type": "QModelIndex"}
aivComboBoxPopup_Nieren_Dust_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Nieren-Dust", "type": "QModelIndex"}
aivComboBoxPopup_Blasenfragmentierung_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Blasenfragmentierung", "type": "QModelIndex"}
aivComboBoxPopup_Vaporisieren_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporisieren", "type": "QModelIndex"}
aivComboBoxPopup_H_mostase_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Hämostase", "type": "QModelIndex"}
aivComboBoxPopup_Inzision_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Inzision", "type": "QModelIndex"}
nAME_DER_VOREINSTELLUNG_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "NAME DER VOREINSTELLUNG", "type": "HeaderViewItem", "visible": True}
fREQUENZ_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "FREQUENZ", "type": "HeaderViewItem", "visible": True}
lEISTUNG_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "LEISTUNG", "type": "HeaderViewItem", "visible": True}
iMPULSBREITE_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "IMPULSBREITE", "type": "HeaderViewItem", "visible": True}
d_TUM_S_ID_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DÁTUM ÉS IDŐ", "type": "HeaderViewItem", "visible": True}
hIBAK_D_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "HIBAKÓD", "type": "HeaderViewItem", "visible": True}
hIBALE_R_S_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "HIBALEÍRÁS", "type": "HeaderViewItem", "visible": True}
eL_BE_LL_T_S_NEVE_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "ELŐBEÁLLÍTÁS NEVE", "type": "HeaderViewItem", "visible": True}
fREKVENCIA_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "FREKVENCIA", "type": "HeaderViewItem", "visible": True}
tELJES_TM_NY_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "TELJESÍTMÉNY", "type": "HeaderViewItem", "visible": True}
iMPULZUSSZ_LESS_G_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "IMPULZUSSZÉLESSÉG", "type": "HeaderViewItem", "visible": True}
aivComboBoxPopup_Vesek_por_magas_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vesekőpor (magas)", "type": "QModelIndex"}
aivComboBoxPopup_Vesek_por_alacsony_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vesekőpor (alacsony)", "type": "QModelIndex"}
aivComboBoxPopup_Vesek_popcorn_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vesekő popcorn", "type": "QModelIndex"}
aivComboBoxPopup_Vesek_t_rmel_k_magas_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vesekő törmelék (magas)", "type": "QModelIndex"}
aivComboBoxPopup_Vesek_t_rmel_k_alacsony_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vesekő törmelék (alacsony)", "type": "QModelIndex"}
aivComboBoxPopup_Ur_ter_t_rmel_k_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Uréter (törmelék)", "type": "QModelIndex"}
aivComboBoxPopup_Ur_terpor_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Uréterpor", "type": "QModelIndex"}
aivComboBoxPopup_H_gyh_lyag_t_rmel_k_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Húgyhólyag törmelék", "type": "QModelIndex"}
aivComboBoxPopup_KOAG_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "KOAG", "type": "QModelIndex"}
aivComboBoxPopup_Prosztata_enukle_ci_magas_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prosztata enukleáció (magas)", "type": "QModelIndex"}
aivComboBoxPopup_Prosztata_enukle_ci_alacsony_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prosztata enukleáció (alacsony)", "type": "QModelIndex"}
aivComboBoxPopup_Sz_vegelp_rologtat_s_impulzusos_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Szövegelpárologtatás (impulzusos)", "type": "QModelIndex"}
aivComboBoxPopup_Sz_vegelp_rologtat_s_folytonos_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Szövegelpárologtatás (folytonos)", "type": "QModelIndex"}
aivComboBoxPopup_Tumor_ablatio_excisio_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Tumor ablatio/excisio ", "type": "QModelIndex"}
keyboardFrame_123_Sz_mok_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "&123\nSzámok", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
question_M_GSE_QPushButton = {"container": apollo_Question_MessageBox, "text": "MÉGSE", "type": "QPushButton", "unnamed": 1, "visible": 1}
question_IGEN_QPushButton = {"container": apollo_Question_MessageBox, "text": "IGEN", "type": "QPushButton", "unnamed": 1, "visible": 1}
frWizardPlace_KEZEL_S_T_PUSA_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "KEZELÉS TÍPUSA", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_K_z_z_s_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Kőzúzás", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_L_gysz_vet_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Lágyszövet", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_HELY_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "HELY", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_K_M_RETE_MM_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "KŐ MÉRETE (MM)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_K_S_R_S_GE_HU_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "KŐ SŰRŰSÉGE (HU)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Vese_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Vese", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Ur_ter_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Uréter", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_H_gyh_lyag_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Húgyhólyag", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Kis_6_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Kis\n(<6)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_K_zepes_6_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Közepes\n(6-10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Nagy_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Nagy\n(>10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Ismeretlen_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Ismeretlen", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_L_gy_500_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Lágy\n(<500)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_K_zepes_500_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Közepes\n(500-1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Kem_ny_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Kemény\n(>1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_BAL_PED_L_JOBB_PED_L_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "BAL PEDÁL|JOBB PEDÁL", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Enukle_ci_Hemoszt_zis_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enukleáció|Hemosztázis", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enukle_ci_Kis_teljes_tm_ny_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enukleáció|Kis teljesítmény", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Elp_rologtat_s_Hemoszt_zis_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Elpárologtatás|Hemosztázis", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Tumor_Hemoszt_zis_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Tumor|Hemosztázis", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Bev_g_s_Hemoszt_zis_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Bevágás|Hemosztázis", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_EL_RE_WizardApplyButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "ELŐRE>>>", "type": "WizardApplyButton", "unnamed": 1, "visible": 1}
aivComboBoxPopup_Enukle_ci_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enukleáció", "type": "QModelIndex"}
aivComboBoxPopup_Kis_teljes_tm_ny_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Kis teljesítmény", "type": "QModelIndex"}
aivComboBoxPopup_Vesek_t_rmel_k_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vesekő törmelék", "type": "QModelIndex"}
aivComboBoxPopup_Vesek_por_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vesekőpor", "type": "QModelIndex"}
aivComboBoxPopup_Ur_ter_t_rmel_k_QModelIndex_2 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Uréter törmelék", "type": "QModelIndex"}
aivComboBoxPopup_H_lyagfragment_ci_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Hólyagfragmentáció", "type": "QModelIndex"}
aivComboBoxPopup_H_lyagfragment_ci_QModelIndex_2 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "occurrence": 2, "text": "Hólyagfragmentáció", "type": "QModelIndex"}
aivComboBoxPopup_Elp_rologtat_s_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Elpárologtatás", "type": "QModelIndex"}
aivComboBoxPopup_Hemoszt_zis_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Hemosztázis", "type": "QModelIndex"}
aivComboBoxPopup_Bev_g_s_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Bevágás", "type": "QModelIndex"}
question_NEM_QPushButton = {"container": apollo_Question_MessageBox, "text": "NEM", "type": "QPushButton", "unnamed": 1, "visible": 1}
sclProfiles_Alap_rtelmezett_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "Alapértelmezett", "type": "ProfileButton", "unnamed": 1, "visible": 1}
dATA_ORA_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DATA/ORA", "type": "HeaderViewItem", "visible": True}
cODICE_ERRORE_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "CODICE ERRORE", "type": "HeaderViewItem", "visible": True}
dESCRIZIONE_ERRORE_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DESCRIZIONE ERRORE", "type": "HeaderViewItem", "visible": True}
nOME_PREIMPOSTAZIONE_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "NOME PREIMPOSTAZIONE", "type": "HeaderViewItem", "visible": True}
fREQUENZA_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "FREQUENZA", "type": "HeaderViewItem", "visible": True}
pOTENZA_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "POTENZA", "type": "HeaderViewItem", "visible": True}
aMPIEZZA_IMPULSO_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "AMPIEZZA IMPULSO", "type": "HeaderViewItem", "visible": True}
question_S_QPushButton_2 = {"container": apollo_Question_MessageBox, "text": "SÌ", "type": "QPushButton", "unnamed": 1, "visible": 1}
sclProfiles_Predefinito_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "Predefinito", "type": "ProfileButton", "unnamed": 1, "visible": 1}
keyboardFrame_123_Numeri_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "&123\nNumeri", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
question_ANNULLA_QPushButton = {"container": apollo_Question_MessageBox, "text": "ANNULLA", "type": "QPushButton", "unnamed": 1, "visible": 1}
frWizardPlace_TIPO_TRATTAMENTO_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "TIPO TRATTAMENTO", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Litotripsia_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Litotripsia", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Tessuto_molle_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Tessuto molle", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_POSIZIONE_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "POSIZIONE", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_DIM_CALCOLO_MM_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "DIM. CALCOLO (MM)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_DENSIT_CALCOLO_HU_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "DENSITÀ CALCOLO (HU)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Rene_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Rene", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Uretere_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Uretere", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Vescica_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Vescica", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Piccolo_6_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Piccolo\n(<6)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Medio_6_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Medio\n(6-10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Grande_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Grande\n(>10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Sconosciuto_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Sconosciuto", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Morbido_500_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Morbido\n(<500)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Medio_500_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Medio\n(500-1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Duro_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Duro\n(>1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_PEDALE_SX_PEDALE_DX_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "PEDALE SX|PEDALE DX", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Vaporizza_Emostasi_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Vaporizza|Emostasi", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Tumore_Emostasi_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Tumore|Emostasi", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Incisione_Emostasi_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Incisione|Emostasi", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enucleazione_Emostasi_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enucleazione|Emostasi", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enucleazione_Bassa_potenza_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enucleazione|Bassa potenza", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_AVANZA_WizardApplyButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "AVANZA>>>", "type": "WizardApplyButton", "unnamed": 1, "visible": 1}
aivComboBoxPopup_Enucleazione_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enucleazione", "type": "QModelIndex"}
aivComboBoxPopup_Bassa_potenza_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Bassa potenza", "type": "QModelIndex"}
aivComboBoxPopup_Renella_alta_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Renella (alta)", "type": "QModelIndex"}
aivComboBoxPopup_Renella_bassa_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Renella (bassa)", "type": "QModelIndex"}
aivComboBoxPopup_Popcorn_rene_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Popcorn rene", "type": "QModelIndex"}
aivComboBoxPopup_Frammento_rene_alto_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Frammento rene (alto)", "type": "QModelIndex"}
aivComboBoxPopup_Frammento_rene_basso_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Frammento rene (basso)", "type": "QModelIndex"}
aivComboBoxPopup_Uretere_frammento_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Uretere (frammento)", "type": "QModelIndex"}
aivComboBoxPopup_Sabbia_uretere_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Sabbia uretere", "type": "QModelIndex"}
aivComboBoxPopup_Frammento_vescica_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Frammento vescica", "type": "QModelIndex"}
aivComboBoxPopup_Enucleazione_prostata_alta_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enucleazione prostata (alta)", "type": "QModelIndex"}
aivComboBoxPopup_Enucleazione_prostata_bassa_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enucleazione prostata (bassa)", "type": "QModelIndex"}
aivComboBoxPopup_Vaporizzazione_tessuto_pulsato_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporizzazione tessuto (pulsato)", "type": "QModelIndex"}
aivComboBoxPopup_Vaporizzazione_tessuto_CW_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporizzazione tessuto (CW)", "type": "QModelIndex"}
aivComboBoxPopup_Ablazione_escissione_tumore_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ablazione/escissione tumore ", "type": "QModelIndex"}
aivComboBoxPopup_Frammento_rene_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Frammento rene", "type": "QModelIndex"}
aivComboBoxPopup_Renella_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Renella", "type": "QModelIndex"}
aivComboBoxPopup_Uretere_frammento_QModelIndex_2 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Uretere frammento", "type": "QModelIndex"}
aivComboBoxPopup_Frammentazione_della_vescica_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Frammentazione della vescica", "type": "QModelIndex"}
aivComboBoxPopup_Vaporizza_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporizza", "type": "QModelIndex"}
aivComboBoxPopup_Emostasi_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Emostasi", "type": "QModelIndex"}
aivComboBoxPopup_Tumore_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Tumore", "type": "QModelIndex"}
aivComboBoxPopup_Incisione_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Incisione", "type": "QModelIndex"}

keyboardFrame_123_Skai_iai_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "&123\nSkaičiai", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
warning_GERAI_QPushButton = {"container": apollo_Warning_MessageBox, "text": "GERAI", "type": "QPushButton", "unnamed": 1, "visible": 1}
question_ATSISAKYTI_QPushButton = {"container": apollo_Question_MessageBox, "text": "ATSISAKYTI", "type": "QPushButton", "unnamed": 1, "visible": 1}
question_GERAI_QPushButton = {"container": apollo_Question_MessageBox, "text": "GERAI", "type": "QPushButton", "unnamed": 1, "visible": 1}
question_TAIP_QPushButton = {"container": apollo_Question_MessageBox, "text": "TAIP", "type": "QPushButton", "unnamed": 1, "visible": 1}
frWizardPlace_GYDYMO_TIPAS_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "GYDYMO TIPAS", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Litotripsija_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Litotripsija", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Mink_tieji_audiniai_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Minkštieji audiniai", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Inkstas_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Inkstas", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_VIETA_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "VIETA", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_AKMENS_DYDIS_MM_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "AKMENS DYDIS (MM)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_AKMENS_TANKIS_HU_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "AKMENS TANKIS (HU)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_lapimtakis_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Šlapimtakis", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_lapimo_p_sl_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Šlapimo pūslė", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Ma_as_6_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Mažas\n(<6)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Vidutinis_6_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Vidutinis\n(6-10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Didelis_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Didelis\n(>10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Ne_inomas_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Nežinomas", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Mink_tas_500_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Minkštas\n(<500)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Vidutinis_500_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Vidutinis\n(500-1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Kietas_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Kietas\n(>1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_KAIRYSIS_PEDALAS_DE_INYSIS_PEDALAS_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "KAIRYSIS PEDALAS|DEŠINYSIS PEDALAS", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Garinti_Hemostaz_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Garinti|Hemostazė", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Navikas_Hemostaz_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Navikas|Hemostazė", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Pj_vis_Hemostaz_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Pjūvis|Hemostazė", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enukleacija_Hemostaz_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enukleacija|Hemostazė", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enukleacija_Ma_a_galia_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enukleacija|Maža galia", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_PIRMYN_WizardApplyButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "PIRMYN>>>", "type": "WizardApplyButton", "unnamed": 1, "visible": 1}
aivComboBoxPopup_Enukleacija_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enukleacija", "type": "QModelIndex"}
aivComboBoxPopup_Ma_a_galia_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Maža galia", "type": "QModelIndex"}
aivComboBoxPopup_Inkst_dulk_s_didel_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Inkstų dulkės (didelė)", "type": "QModelIndex"}
aivComboBoxPopup_Inkst_dulk_s_ma_a_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Inkstų dulkės (maža)", "type": "QModelIndex"}
aivComboBoxPopup_Smulk_s_inkst_akmenys_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Smulkūs inkstų akmenys", "type": "QModelIndex"}
aivComboBoxPopup_Inkst_fragmentai_didel_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Inkstų fragmentai (didelė)", "type": "QModelIndex"}
aivComboBoxPopup_Inkst_fragmentai_ma_a_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Inkstų fragmentai (maža)", "type": "QModelIndex"}
aivComboBoxPopup_lapimtakis_fragmentas_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Šlapimtakis (fragmentas)", "type": "QModelIndex"}
aivComboBoxPopup_lapimtakio_dulk_s_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Šlapimtakio dulkės", "type": "QModelIndex"}
aivComboBoxPopup_lapimo_p_sl_s_fragmentas_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Šlapimo pūslės fragmentas", "type": "QModelIndex"}
aivComboBoxPopup_Audini_i_garinimas_impulsinis_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Audinių išgarinimas (impulsinis)", "type": "QModelIndex"}
aivComboBoxPopup_Audini_i_garinimas_CW_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Audinių išgarinimas (CW)", "type": "QModelIndex"}
aivComboBoxPopup_Naviko_abliacija_ekscizija_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Naviko abliacija / ekscizija ", "type": "QModelIndex"}
aivComboBoxPopup_Prostatos_enukleacija_didel_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prostatos enukleacija (didelė)", "type": "QModelIndex"}
aivComboBoxPopup_Prostatos_enukleacija_ma_a_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prostatos enukleacija (maža)", "type": "QModelIndex"}
aivComboBoxPopup_Inkst_fragmentai_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Inkstų fragmentai", "type": "QModelIndex"}
aivComboBoxPopup_Inkst_dulk_s_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Inkstų dulkės", "type": "QModelIndex"}
aivComboBoxPopup_lapimtakis_fragmentas_QModelIndex_2 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Šlapimtakis fragmentas", "type": "QModelIndex"}
aivComboBoxPopup_lapimo_p_sl_s_fragmentacija_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Šlapimo pūslės fragmentacija", "type": "QModelIndex"}
aivComboBoxPopup_Garinti_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Garinti", "type": "QModelIndex"}
aivComboBoxPopup_Hemostaz_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Hemostazė", "type": "QModelIndex"}
aivComboBoxPopup_Pj_vis_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Pjūvis", "type": "QModelIndex"}
aivComboBoxPopup_Navikas_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Navikas", "type": "QModelIndex"}
dATA_IR_LAIKAS_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DATA IR LAIKAS", "type": "HeaderViewItem", "visible": True}
kLAIDOS_KODAS_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "KLAIDOS KODAS", "type": "HeaderViewItem", "visible": True}
kLAIDOS_APRA_AS_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "KLAIDOS APRAŠAS", "type": "HeaderViewItem", "visible": True}
i_ANKSTIN_S_NUOSTATOS_VARDAS_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "IŠANKSTINĖS NUOSTATOS VARDAS", "type": "HeaderViewItem", "visible": True}
eNERGIJA_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "ENERGIJA", "type": "HeaderViewItem", "visible": True}
dA_NIS_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "DAŽNIS", "type": "HeaderViewItem", "visible": True}
gALIA_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "GALIA", "type": "HeaderViewItem", "visible": True}
iMPULSO_PLOTIS_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "IMPULSO PLOTIS", "type": "HeaderViewItem", "visible": True}
sclProfiles_Numatytasis_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "Numatytasis", "type": "ProfileButton", "unnamed": 1, "visible": 1}
keyboardFrame_123_Cyfry_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "&123\nCyfry", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
keyboardFrame_ABC_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "ABC", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
question_ANULUJ_QPushButton = {"container": apollo_Question_MessageBox, "text": "ANULUJ", "type": "QPushButton", "unnamed": 1, "visible": 1}
question_TAK_QPushButton = {"container": apollo_Question_MessageBox, "text": "TAK", "type": "QPushButton", "unnamed": 1, "visible": 1}
frWizardPlace_RODZAJ_LECZENIA_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "RODZAJ LECZENIA", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Litotrypsja_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Litotrypsja", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Tkanki_mi_kkie_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Tkanki miękkie", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_LOKALIZACJA_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "LOKALIZACJA", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Nerka_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Nerka", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Moczow_d_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Moczowód", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_P_cherz_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Pęcherz", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_ROZMIAR_KAMIENIA_MM_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "ROZMIAR KAMIENIA (MM)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_G_STO_KAMIENIA_HU_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "GĘSTOŚĆ KAMIENIA (HU)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Ma_y_6_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Mały\n(<6)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_redni_6_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Średni\n(6-10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Du_y_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Duży\n(>10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Nieznany_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Nieznany", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Mi_kki_500_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Miękki\n(<500)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_redni_500_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Średni\n(500-1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Twardy_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Twardy\n(>1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_LEWY_PEDA_PRAWY_PEDA_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "LEWY PEDAŁ|PRAWY PEDAŁ", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Waporyzacja_Hemostaza_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Waporyzacja|Hemostaza", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Guz_Hemostaza_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Guz|Hemostaza", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Naci_cie_Hemostaza_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Nacięcie|Hemostaza", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enukleacja_Hemostaza_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enukleacja|Hemostaza", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enukleacja_Niska_moc_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enukleacja|Niska moc", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_DALEJ_WizardApplyButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "DALEJ>>>", "type": "WizardApplyButton", "unnamed": 1, "visible": 1}
aivComboBoxPopup_Enukleacja_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enukleacja", "type": "QModelIndex"}
aivComboBoxPopup_Niska_moc_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Niska moc", "type": "QModelIndex"}
aivComboBoxPopup_Piasek_w_nerkach_wysoki_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Piasek w nerkach (wysoki)", "type": "QModelIndex"}
aivComboBoxPopup_Piasek_w_nerkach_niski_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Piasek w nerkach (niski)", "type": "QModelIndex"}
aivComboBoxPopup_Drobne_kamienie_nerkowe_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Drobne kamienie nerkowe", "type": "QModelIndex"}
aivComboBoxPopup_Fragment_nerki_wysoki_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Fragment nerki (wysoki)", "type": "QModelIndex"}
aivComboBoxPopup_Fragment_nerki_niski_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Fragment nerki (niski)", "type": "QModelIndex"}
aivComboBoxPopup_Moczow_d_fragment_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Moczowód (fragment)", "type": "QModelIndex"}
aivComboBoxPopup_Piasek_w_moczowodzie_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Piasek w moczowodzie", "type": "QModelIndex"}
aivComboBoxPopup_Fragment_p_cherza_moczowego_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Fragment pęcherza moczowego", "type": "QModelIndex"}
aivComboBoxPopup_Enukleacja_prostaty_wysoki_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enukleacja prostaty (wysoki)", "type": "QModelIndex"}
aivComboBoxPopup_Enukleacja_prostaty_niski_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enukleacja prostaty (niski)", "type": "QModelIndex"}
aivComboBoxPopup_Waporyzacja_tkanki_pulsacyjny_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Waporyzacja tkanki (pulsacyjny)", "type": "QModelIndex"}
aivComboBoxPopup_Waporyzacja_tkanki_CW_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Waporyzacja tkanki (CW)", "type": "QModelIndex"}
aivComboBoxPopup_Ablacja_wyci_cie_guza_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ablacja/wycięcie guza ", "type": "QModelIndex"}
aivComboBoxPopup_Fragment_nerki_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Fragment nerki", "type": "QModelIndex"}
aivComboBoxPopup_Piasek_w_nerkach_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Piasek w nerkach", "type": "QModelIndex"}
aivComboBoxPopup_Moczow_d_fragment_QModelIndex_2 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Moczowód fragment", "type": "QModelIndex"}
aivComboBoxPopup_Fragmentacja_p_cherza_moczowego_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Fragmentacja pęcherza moczowego", "type": "QModelIndex"}
aivComboBoxPopup_Waporyzacja_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Waporyzacja", "type": "QModelIndex"}
aivComboBoxPopup_Hemostaza_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Hemostaza", "type": "QModelIndex"}
aivComboBoxPopup_Guz_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Guz", "type": "QModelIndex"}
aivComboBoxPopup_Naci_cie_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Nacięcie", "type": "QModelIndex"}
dATA_GODZINA_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DATA GODZINA", "type": "HeaderViewItem", "visible": True}
kOD_B_DU_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "KOD BŁĘDU", "type": "HeaderViewItem", "visible": True}
oPIS_B_DU_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "OPIS BŁĘDU", "type": "HeaderViewItem", "visible": True}
nAZWA_USTAWIENIA_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "NAZWA USTAWIENIA", "type": "HeaderViewItem", "visible": True}
cZ_STOTLIWO_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "CZĘSTOTLIWOŚĆ", "type": "HeaderViewItem", "visible": True}
mOC_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "MOC", "type": "HeaderViewItem", "visible": True}
sZER_IMPULSU_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "SZER. IMPULSU", "type": "HeaderViewItem", "visible": True}
question_NIE_QPushButton = {"container": apollo_Question_MessageBox, "text": "NIE", "type": "QPushButton", "unnamed": 1, "visible": 1}
sclProfiles_Domy_lny_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "Domyślny", "type": "ProfileButton", "unnamed": 1, "visible": 1}
keyboardFrame_123_Cifre_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "&123\nCifre", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
question_ANULARE_QPushButton = {"container": apollo_Question_MessageBox, "text": "ANULARE", "type": "QPushButton", "unnamed": 1, "visible": 1}
dAT_OR_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DATĂ ORĂ", "type": "HeaderViewItem", "visible": True}
cOD_DE_EROARE_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "COD DE EROARE", "type": "HeaderViewItem", "visible": True}
dESCRIEREA_ERORII_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DESCRIEREA ERORII", "type": "HeaderViewItem", "visible": True}
aivComboBoxPopup_Praf_de_calculi_renali_Nivel_nalt_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Praf de calculi renali (Nivel înalt)", "type": "QModelIndex"}
aivComboBoxPopup_Praf_de_calculi_renali_Nivel_sc_zut_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Praf de calculi renali (Nivel scăzut)", "type": "QModelIndex"}
aivComboBoxPopup_Popcorn_renal_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Popcorn renal", "type": "QModelIndex"}
aivComboBoxPopup_Fragment_renal_Nivel_nalt_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Fragment renal (Nivel înalt)", "type": "QModelIndex"}
aivComboBoxPopup_Fragment_renal_Nivel_sc_zut_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Fragment renal (Nivel scăzut)", "type": "QModelIndex"}
aivComboBoxPopup_Praf_ureteral_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Praf ureteral", "type": "QModelIndex"}
aivComboBoxPopup_Fragment_n_vezic_urinar_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Fragment în vezică urinară", "type": "QModelIndex"}
aivComboBoxPopup_Enucleat_prostat_Nivel_nalt_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enucleat prostată (Nivel înalt)", "type": "QModelIndex"}
aivComboBoxPopup_Enucleat_prostat_Nivel_sc_zut_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enucleat prostată (Nivel scăzut)", "type": "QModelIndex"}
aivComboBoxPopup_Vaporizare_esut_pulsatil_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporizare țesut (pulsatil)", "type": "QModelIndex"}
aivComboBoxPopup_Vaporizare_esut_CW_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporizare țesut (CW)", "type": "QModelIndex"}
aivComboBoxPopup_Abla_ia_excizia_tumorii_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ablația/excizia tumorii ", "type": "QModelIndex"}
nUME_PRESETAT_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "NUME PRESETAT", "type": "HeaderViewItem", "visible": True}
fRECVEN_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "FRECVENȚĂ", "type": "HeaderViewItem", "visible": True}
pUTERE_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "PUTERE", "type": "HeaderViewItem", "visible": True}
dURATA_IMPULSURILOR_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "DURATA IMPULSURILOR", "type": "HeaderViewItem", "visible": True}
question_DA_QPushButton = {"container": apollo_Question_MessageBox, "text": "DA", "type": "QPushButton", "unnamed": 1, "visible": 1}
question_NU_QPushButton = {"container": apollo_Question_MessageBox, "text": "NU", "type": "QPushButton", "unnamed": 1, "visible": 1}
sclProfiles_Implicit_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "Implicit", "type": "ProfileButton", "unnamed": 1, "visible": 1}
keyboardFrame_123_tevilke_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "&123\nŠtevilke", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
warning_V_REDU_QPushButton = {"container": apollo_Warning_MessageBox, "text": "V REDU", "type": "QPushButton", "unnamed": 1, "visible": 1}
question_V_REDU_QPushButton = {"container": apollo_Question_MessageBox, "text": "V REDU", "type": "QPushButton", "unnamed": 1, "visible": 1}
question_PREKLI_I_QPushButton = {"container": apollo_Question_MessageBox, "text": "PREKLIČI", "type": "QPushButton", "unnamed": 1, "visible": 1}
sclProfiles_Privzeto_ProfileButton = {"container": apollo_sclProfiles_ProfilesScroll, "text": "Privzeto", "type": "ProfileButton", "unnamed": 1, "visible": 1}
aivComboBoxPopup_Ledvi_ni_pesek_visoka_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ledvični pesek (visoka)", "type": "QModelIndex"}
aivComboBoxPopup_Ledvi_ni_pesek_nizka_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ledvični pesek (nizka)", "type": "QModelIndex"}
aivComboBoxPopup_Ledvi_ni_kamni_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ledvični kamni", "type": "QModelIndex"}
aivComboBoxPopup_Drobci_ledvi_nih_kamnov_visoka_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Drobci ledvičnih kamnov (visoka)", "type": "QModelIndex"}
aivComboBoxPopup_Drobci_ledvi_nih_kamnov_nizka_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Drobci ledvičnih kamnov (nizka)", "type": "QModelIndex"}
aivComboBoxPopup_Se_nica_fragmentacija_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Sečnica (fragmentacija)", "type": "QModelIndex"}
aivComboBoxPopup_Se_ni_pesek_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Sečni pesek", "type": "QModelIndex"}
aivComboBoxPopup_Drobci_se_nih_kamnov_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Drobci sečnih kamnov", "type": "QModelIndex"}
aivComboBoxPopup_Enukleacija_prostate_visoka_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enukleacija prostate (visoka)", "type": "QModelIndex"}
aivComboBoxPopup_Enukleacija_prostate_nizka_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Enukleacija prostate (nizka)", "type": "QModelIndex"}
aivComboBoxPopup_Vaporizacija_tkiva_pulzno_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporizacija tkiva (pulzno)", "type": "QModelIndex"}
aivComboBoxPopup_Vaporizacija_tkiva_neprekinjeno_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporizacija tkiva (neprekinjeno)", "type": "QModelIndex"}
aivComboBoxPopup_Ablacija_ekscizija_tumorja_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Ablacija/ekscizija tumorja ", "type": "QModelIndex"}
iME_PREDNASTAVITVE_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "IME PREDNASTAVITVE", "type": "HeaderViewItem", "visible": True}
fREKVENCA_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "FREKVENCA", "type": "HeaderViewItem", "visible": True}
mO_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "MOČ", "type": "HeaderViewItem", "visible": True}
o_IRINA_PULZA_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "ŠIRINA PULZA", "type": "HeaderViewItem", "visible": True}
dATUM_IN_AS_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DATUM IN ČAS", "type": "HeaderViewItem", "visible": True}
kODA_NAPAKE_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "KODA NAPAKE", "type": "HeaderViewItem", "visible": True}
oPIS_NAPAKE_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "OPIS NAPAKE", "type": "HeaderViewItem", "visible": True}
keyboardFrame_123_Siffror_KeyButtonNumSwitch = {"container": apollo_keyboardFrame_QFrame, "text": "&123\nSiffror", "type": "KeyButtonNumSwitch", "unnamed": 1, "visible": 1}
question_AVBRYT_QPushButton = {"container": apollo_Question_MessageBox, "text": "AVBRYT", "type": "QPushButton", "unnamed": 1, "visible": 1}
dATUM_TID_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "DATUM TID", "type": "HeaderViewItem", "visible": True}
fELKOD_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "FELKOD", "type": "HeaderViewItem", "visible": True}
fELBESKRIVNING_HeaderViewItem = {"container": tvErrorLog_QHeaderView, "text": "FELBESKRIVNING", "type": "HeaderViewItem", "visible": True}
aivComboBoxPopup_Njurgrus_H_g_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Njurgrus (Hög)", "type": "QModelIndex"}
aivComboBoxPopup_Njurgrus_L_g_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Njurgrus (Låg)", "type": "QModelIndex"}
aivComboBoxPopup_Njurpopcorn_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Njurpopcorn", "type": "QModelIndex"}
aivComboBoxPopup_Njurfragment_H_g_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Njurfragment (Hög)", "type": "QModelIndex"}
aivComboBoxPopup_Njurfragment_L_g_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Njurfragment (Låg)", "type": "QModelIndex"}
aivComboBoxPopup_Urinledare_Fragment_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Urinledare (Fragment)", "type": "QModelIndex"}
aivComboBoxPopup_Urinledargrus_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Urinledargrus", "type": "QModelIndex"}
aivComboBoxPopup_Bl_sfragment_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Blåsfragment", "type": "QModelIndex"}
aivComboBoxPopup_Prostataenukleation_H_g_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prostataenukleation (Hög)", "type": "QModelIndex"}
aivComboBoxPopup_Prostataenukleation_L_g_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Prostataenukleation (Låg)", "type": "QModelIndex"}
aivComboBoxPopup_Vaporisera_v_vnad_Pulsstyrd_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporisera vävnad (Pulsstyrd)", "type": "QModelIndex"}
aivComboBoxPopup_Vaporisera_v_vnad_CW_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporisera vävnad (CW)", "type": "QModelIndex"}
aivComboBoxPopup_Tum_rablation_Excision_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Tumörablation/Excision ", "type": "QModelIndex"}
f_RINST_LLNINGSNAMN_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "FÖRINSTÄLLNINGSNAMN", "type": "HeaderViewItem", "visible": True}
eNERGI_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "ENERGI", "type": "HeaderViewItem", "visible": True}
fREKVENS_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "FREKVENS", "type": "HeaderViewItem", "visible": True}
eNERGI_HeaderViewItem_2 = {"container": tvPresets_QHeaderView, "occurrence": 2, "text": "ENERGI", "type": "HeaderViewItem", "visible": True}
pULSBREDD_HeaderViewItem = {"container": tvPresets_QHeaderView, "text": "PULSBREDD", "type": "HeaderViewItem", "visible": True}
question_XX_QPushButton = {"container": apollo_Question_MessageBox, "text": "XX", "type": "QPushButton", "unnamed": 1, "visible": 1}
frWizardPlace_BEHANDLINGSTYP_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "BEHANDLINGSTYP", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Litotripsi_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Litotripsi", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Mjukv_vnad_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Mjukvävnad", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_PLATS_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "PLATS", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_STEN_STL_MM_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "STEN STL (MM)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_STEN_DENSITET_HU_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "STEN DENSITET (HU)", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Njure_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Njure", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Urinledare_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Urinledare", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Bl_sa_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Blåsa", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Liten_6_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Liten\n(<6)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Stor_10_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Stor\n(>10)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Xxxxxxx_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Xxxxxxx", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Mjuk_500_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Mjuk\n(<500)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_H_rd_1000_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Hård\n(>1000)", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Xxxxxxx_WizardButton_2 = {"container": apollo_frWizardPlace_WizardWidget, "occurrence": 2, "text": "Xxxxxxx", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_V_NSTER_PEDAL_H_GER_PEDAL_WizardTitle = {"container": apollo_frWizardPlace_WizardWidget, "text": "VÄNSTER PEDAL|HÖGER PEDAL", "type": "WizardTitle", "unnamed": 1, "visible": 1}
frWizardPlace_Vaporisera_Hemostas_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Vaporisera|Hemostas", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Tum_r_Hemostas_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Tumör|Hemostas", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Snitt_Hemostas_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Snitt|Hemostas", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enukleation_Hemostas_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enukleation|Hemostas", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_Enukleation_L_g_energi_WizardButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "Enukleation|Låg energi", "type": "WizardButton", "unnamed": 1, "visible": 1}
frWizardPlace_F_R_FRAM_WizardApplyButton = {"container": apollo_frWizardPlace_WizardWidget, "text": "FÖR FRAM>>>", "type": "WizardApplyButton", "unnamed": 1, "visible": 1}
aivComboBoxPopup_L_g_energi_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Låg energi", "type": "QModelIndex"}
aivComboBoxPopup_Njurfragment_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Njurfragment", "type": "QModelIndex"}
aivComboBoxPopup_Njurgrus_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Njurgrus", "type": "QModelIndex"}
aivComboBoxPopup_Urinledare_Fragment_QModelIndex_2 = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Urinledare Fragment", "type": "QModelIndex"}
aivComboBoxPopup_Bl_sfragmentering_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Blåsfragmentering", "type": "QModelIndex"}
aivComboBoxPopup_Vaporisera_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Vaporisera", "type": "QModelIndex"}
aivComboBoxPopup_Hemostas_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Hemostas", "type": "QModelIndex"}
aivComboBoxPopup_Tum_r_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Tumör", "type": "QModelIndex"}
aivComboBoxPopup_Snitt_QModelIndex = {"column": 0, "container": apollo_aivComboBoxPopup_QTreeView, "text": "Snitt", "type": "QModelIndex"}
centralWidget_wdSlider_Slider = {"container": apollo_centralWidget_QStackedWidget, "name": "wdSlider", "occurrence": 2, "type": "Slider", "visible": 1}
apollo_JA_QPushButton = {"text": "JA", "type": "QPushButton", "unnamed": 1, "visible": 1, "window": apollo_MainWindow}
apollo_XX_QPushButton = {"text": "XX", "type": "QPushButton", "unnamed": 1, "visible": 1, "window": apollo_MainWindow}
frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget = {"container": centralWidget_frmSettings_QFrame, "name": "SelectedPulseModeWidget", "type": "SelectedPulseModeWidget", "visible": 1}
selectedPulseModeWidget_lbEnergy_QLabel = {"container": frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget, "name": "lbEnergy", "type": "QLabel", "visible": 1}
selectedPulseModeWidget_lbFrequency_QLabel = {"container": frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget, "name": "lbFrequency", "type": "QLabel", "visible": 1}
selectedPulseModeWidget_lbModeName_QLabel = {"container": frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget, "name": "lbModeName", "type": "QLabel", "visible": 1}
centralWidget_frmSettings_QFrame_2 = {"container": apollo_centralWidget_QStackedWidget, "name": "frmSettings", "occurrence": 2, "type": "QFrame", "visible": 1}
frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget_2 = {"container": centralWidget_frmSettings_QFrame_2, "name": "SelectedPulseModeWidget", "type": "SelectedPulseModeWidget", "visible": 1}
selectedPulseModeWidget_lbEnergy_QLabel_2 = {"container": frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget_2, "name": "lbEnergy", "type": "QLabel", "visible": 1}
selectedPulseModeWidget_lbFrequency_QLabel_2 = {"container": frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget_2, "name": "lbFrequency", "type": "QLabel", "visible": 1}
selectedPulseModeWidget_lbPower_QLabel = {"container": frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget_2, "name": "lbPower", "type": "QLabel", "visible": 1}
selectedPulseModeWidget_lbPulseWidth_QLabel = {"container": frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget_2, "name": "lbPulseWidth", "type": "QLabel", "visible": 1}
selectedPulseModeWidget_lbModeName_QLabel_2 = {"container": frmSettings_SelectedPulseModeWidget_SelectedPulseModeWidget_2, "name": "lbModeName", "type": "QLabel", "visible": 1}
centralWidget_comboBox_ComboBox_2 = {"container": apollo_centralWidget_QStackedWidget, "name": "comboBox", "occurrence": 2, "type": "ComboBox", "visible": 1}
comboBox_lbPixmap_QLabel_2 = {"container": centralWidget_comboBox_ComboBox_2, "name": "lbPixmap", "type": "QLabel", "visible": 1}
centralWidget_lbHeader_QLabel_4 = {"container": apollo_centralWidget_QStackedWidget, "name": "lbHeader", "occurrence": 4, "type": "QLabel", "visible": 1}
centralWidget_lbHeader_QLabel_5 = {"container": apollo_centralWidget_QStackedWidget, "name": "lbHeader", "occurrence": 3, "type": "QLabel", "visible": 1}
centralWidget_lbPower_QLabel_2 = {"container": apollo_centralWidget_QStackedWidget, "name": "lbPower", "occurrence": 2, "type": "QLabel", "visible": 1}
centralWidget_lbDualPulse_QLabel_2 = {"container": apollo_centralWidget_QStackedWidget, "name": "lbDualPulse", "occurrence": 2, "type": "QLabel", "visible": 1}
centralWidget_lbPulseWidth_QLabel_2 = {"container": apollo_centralWidget_QStackedWidget, "name": "lbPulseWidth", "occurrence": 2, "type": "QLabel", "visible": 1}
centralWidget_pbPulsedMode_QToolButton_2 = {"container": apollo_centralWidget_QStackedWidget, "name": "pbPulsedMode", "occurrence": 2, "type": "QToolButton", "visible": 1}
frmSettings_SelectedCWModeWidget_SelectedCWModeWidget = {"container": centralWidget_frmSettings_QFrame, "name": "SelectedCWModeWidget", "type": "SelectedCWModeWidget", "visible": 1}
selectedCWModeWidget_lbModeName_QLabel = {"container": frmSettings_SelectedCWModeWidget_SelectedCWModeWidget, "name": "lbModeName", "type": "QLabel", "visible": 1}
frmSettings_SelectedCWModeWidget_SelectedCWModeWidget_2 = {"container": centralWidget_frmSettings_QFrame_2, "name": "SelectedCWModeWidget", "type": "SelectedCWModeWidget", "visible": 1}
selectedCWModeWidget_lbModeName_QLabel_2 = {"container": frmSettings_SelectedCWModeWidget_SelectedCWModeWidget_2, "name": "lbModeName", "type": "QLabel", "visible": 1}
