## TestScript Name
RDKV_CERT_AVS_RemoteControl

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [RemoteControl_Check_API_Version](#remotecontrol_check_api_version)
   - [RemoteControl_Check_GetNetStatus](#remotecontrol_check_getnetstatus)
   - [RemoteControl_Configure_WakeupKeys_Set_to_All](#remotecontrol_configure_wakeupkeys_set_to_all)
   - [RemoteControl_Configure_WakeupKeys_Set_to_None](#remotecontrol_configure_wakeupkeys_set_to_none)
   - [RemoteControl_Configure_WakeupKeys_Set_to_Custom](#remotecontrol_configure_wakeupkeys_set_to_custom)
   - [RemoteControl_Get_LastKeypress_SourceDetails](#remotecontrol_get_lastkeypress_sourcedetails)
   - [RemoteControl_Find_MyRemote](#remotecontrol_find_myremote)
   - [RemoteControl_Factory_Reset](#remotecontrol_factory_reset)
   - [RemoteControl_ActivateDeactivate_Event_Test](#remotecontrol_activatedeactivate_event_test)
   - [RemoteControl_ActivateDeactivate_All_Event_Test](#remotecontrol_activatedeactivate_all_event_test)
   - [RemoteControl_GetNetStatus_Without_Parameter](#remotecontrol_getnetstatus_without_parameter)
   - [RemoteControl_GetNetStatus_With_InvalidNetType](#remotecontrol_getnetstatus_with_invalidnettype)
   - [RemoteControl_Get_IRDBManufacturers_With_EmptyParameters](#remotecontrol_get_irdbmanufacturers_with_emptyparameters)
   - [RemoteControl_Get_IRDBManufacturers_Without_Parameters](#remotecontrol_get_irdbmanufacturers_without_parameters)
   - [RemoteControl_Get_IRDBModels_With_EmptyParameters](#remotecontrol_get_irdbmodels_with_emptyparameters)
   - [RemoteControl_Get_IRDBModels_Without_Parameters](#remotecontrol_get_irdbmodels_without_parameters)
   - [RemoteControl_ConfigureWakeupKeys_With_EmptyParameters](#remotecontrol_configurewakeupkeys_with_emptyparameters)
   - [RemoteControl_ConfigureWakeupKeys_Without_Parameters](#remotecontrol_configurewakeupkeys_without_parameters)
   - [RemoteControl_Verify_Get_NetStatus_Error](#remotecontrol_verify_get_netstatus_error)
   - [RemoteControl_Verify_ConfigureWakeupKeys_Error](#remotecontrol_verify_configurewakeupkeys_error)
   - [RemoteControl_GetIRCodesByAutoLookup](#remotecontrol_getircodesbyautolookup)
   - [RemoteControl_GetIRCodesByNames_Valid_Params](#remotecontrol_getircodesbynames_valid_params)
   - [RemoteControl_GetIRCodesByNames_Invalid_AvDevType](#remotecontrol_getircodesbynames_invalid_avdevtype)
   - [RemoteControl_GetIRCodesByNames_Empty_Params](#remotecontrol_getircodesbynames_empty_params)
   - [RemoteControl_GetIRCodesByNames_Numeric_Model](#remotecontrol_getircodesbynames_numeric_model)
   - [RemoteControl_GetIRCodesByNames_SpecialChar_Manufacturer](#remotecontrol_getircodesbynames_specialchar_manufacturer)
   - [RemoteControl_GetIRCodesByNames_Without_Parameters](#remotecontrol_getircodesbynames_without_parameters)
   - [RemoteControl_ClearIRCodes_Valid_RemoteId](#remotecontrol_clearircodes_valid_remoteid)
   - [RemoteControl_ClearIRCodes_Invalid_RemoteId](#remotecontrol_clearircodes_invalid_remoteid)
   - [RemoteControl_ClearIRCodes_Empty_RemoteId](#remotecontrol_clearircodes_empty_remoteid)
   - [RemoteControl_ClearIRCodes_SpecialChar_RemoteId](#remotecontrol_clearircodes_specialchar_remoteid)
   - [RemoteControl_ClearIRCodes_Without_Parameters](#remotecontrol_clearircodes_without_parameters)
   - [RemoteControl_SetIRCode_Valid_Params](#remotecontrol_setircode_valid_params)
   - [RemoteControl_SetIRCode_Invalid_AvDevType](#remotecontrol_setircode_invalid_avdevtype)
   - [RemoteControl_SetIRCode_Empty_Code](#remotecontrol_setircode_empty_code)
   - [RemoteControl_SetIRCode_Invalid_RemoteId](#remotecontrol_setircode_invalid_remoteid)
   - [RemoteControl_SetIRCode_SpecialChar_Code](#remotecontrol_setircode_specialchar_code)
   - [RemoteControl_SetIRCode_Empty_RemoteId](#remotecontrol_setircode_empty_remoteid)
   - [RemoteControl_SetIRCode_Without_Parameters](#remotecontrol_setircode_without_parameters)
   - [RemoteControl_StatusFirmwareUpdate_Valid_SessionId](#remotecontrol_statusfirmwareupdate_valid_sessionid)
   - [RemoteControl_StatusFirmwareUpdate_Empty_SessionId](#remotecontrol_statusfirmwareupdate_empty_sessionid)
   - [RemoteControl_StatusFirmwareUpdate_Numeric_SessionId](#remotecontrol_statusfirmwareupdate_numeric_sessionid)
   - [RemoteControl_StatusFirmwareUpdate_SpecialChar_SessionId](#remotecontrol_statusfirmwareupdate_specialchar_sessionid)
   - [RemoteControl_StatusFirmwareUpdate_Without_Parameters](#remotecontrol_statusfirmwareupdate_without_parameters)
   - [RemoteControl_CancelFirmwareUpdate_Valid_SessionId](#remotecontrol_cancelfirmwareupdate_valid_sessionid)
   - [RemoteControl_CancelFirmwareUpdate_Empty_SessionId](#remotecontrol_cancelfirmwareupdate_empty_sessionid)
   - [RemoteControl_CancelFirmwareUpdate_Numeric_SessionId](#remotecontrol_cancelfirmwareupdate_numeric_sessionid)
   - [RemoteControl_CancelFirmwareUpdate_SpecialChar_SessionId](#remotecontrol_cancelfirmwareupdate_specialchar_sessionid)
   - [RemoteControl_CancelFirmwareUpdate_Without_Parameters](#remotecontrol_cancelfirmwareupdate_without_parameters)
   - [RemoteControl_StartFirmwareUpdate_Valid_Params](#remotecontrol_startfirmwareupdate_valid_params)
   - [RemoteControl_StartFirmwareUpdate_Empty_FileName](#remotecontrol_startfirmwareupdate_empty_filename)
   - [RemoteControl_StartFirmwareUpdate_Invalid_FileName](#remotecontrol_startfirmwareupdate_invalid_filename)
   - [RemoteControl_StartFirmwareUpdate_SpecialChar_FileName](#remotecontrol_startfirmwareupdate_specialchar_filename)
   - [RemoteControl_StartFirmwareUpdate_Invalid_MacAddress](#remotecontrol_startfirmwareupdate_invalid_macaddress)
   - [RemoteControl_StartFirmwareUpdate_PercentIncrement_AboveMax](#remotecontrol_startfirmwareupdate_percentincrement_abovemax)
   - [RemoteControl_StartFirmwareUpdate_PercentIncrement_SpecialChar](#remotecontrol_startfirmwareupdate_percentincrement_specialchar)
   - [RemoteControl_StartFirmwareUpdate_Without_Parameters](#remotecontrol_startfirmwareupdate_without_parameters)
   - [RemoteControl_StartPairing_Valid_Params](#remotecontrol_startpairing_valid_params)
   - [RemoteControl_StartPairing_Invalid_Timeout_Type](#remotecontrol_startpairing_invalid_timeout_type)
   - [RemoteControl_StartPairing_Invalid_ScreenBindEnable_Type](#remotecontrol_startpairing_invalid_screenbindenable_type)
   - [RemoteControl_StartPairing_Invalid_ScanEnable_Type](#remotecontrol_startpairing_invalid_scanenable_type)
   - [RemoteControl_StartPairing_Invalid_MacAddress](#remotecontrol_startpairing_invalid_macaddress)
   - [RemoteControl_StopPairing_Valid_Params](#remotecontrol_stoppairing_valid_params)
   - [RemoteControl_StopPairing_Invalid_ScreenBindDisable_Type](#remotecontrol_stoppairing_invalid_screenbinddisable_type)
   - [RemoteControl_StopPairing_Invalid_ScanDisable_Type](#remotecontrol_stoppairing_invalid_scandisable_type)
   - [RemoteControl_Unpair_Invalid_MacAddress](#remotecontrol_unpair_invalid_macaddress)
   - [RemoteControl_Unpair_SpecialChar_MacAddress](#remotecontrol_unpair_specialchar_macaddress)
   - [RemoteControl_Unpair_Valid_MacAddress](#remotecontrol_unpair_valid_macaddress)
   - [RemoteControl_InitializeIRDB](#remotecontrol_initializeirdb)
   - [RemoteControl_FirmwareUpdate_Progress_Event](#remotecontrol_firmwareupdate_progress_event)
   - [RemoteControl_StartPairing_OnStatus_Event](#remotecontrol_startpairing_onstatus_event)
   - [RemoteControl_StartPairing_OnValidation_Event](#remotecontrol_startpairing_onvalidation_event)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **RemoteControl** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.RemoteControl` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Check_.RemoteControl_Plugin_State

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Plugin Active Status<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status", "params": {"plugin": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Check_ControlManager_Service_Status

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Control Manager Service Status | Check Control Manager Service Status | Verify that the status is validated successfully |

### Plugin Pre-condition 3: Check_Bluetooth_Plugin_State

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Plugin Active Status<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status", "params": {"plugin": "org.rdk.Bluetooth"}}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 4: Get_Connected_Remote_Device

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get Connected Remote Device | Get Connected Devices from Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getConnectedDevices"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true`, the test device is present in `connectedDevices` and its `activeState` is 0, 1 or 2 |

### Plugin Pre-condition 5: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the statechange event | Register a WebSocket event listener for `statechange` to receive `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.register", "params": {"event": "statechange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 2 | Subscribe to the all event | Register a WebSocket event listener for `all` to receive `all` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.register", "params": {"event": "all", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 3 | Subscribe to the onFirmwareUpdateProgress event | Register a WebSocket event listener for `onFirmwareUpdateProgress` to receive `onFirmwareUpdateProgress` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.register", "params": {"event": "onFirmwareUpdateProgress", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 4 | Subscribe to the onStatus event | Register a WebSocket event listener for `onStatus` to receive `onStatus` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.register", "params": {"event": "onStatus", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 5 | Subscribe to the onValidation event | Register a WebSocket event listener for `onValidation` to receive `onValidation` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.register", "params": {"event": "onValidation", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="remotecontrol_check_api_version"></a>
### TestCase Name
RemoteControl_Check_API_Version

### TestCase ID
RC_01

### TestCase Objective
Check if the current API version number can be fetched

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get api version number | Invoke getApiVersionNumber on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getApiVersionNumber"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `<REMOTECONTROL_API_VERSION>` |

---

<a id="remotecontrol_check_getnetstatus"></a>
### TestCase Name
RemoteControl_Check_GetNetStatus

### TestCase ID
RC_02

### TestCase Objective
Check if the getNetStatus API is returning a response after the device connects to the remote

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get net status | Invoke getNetStatus on org.rdk.RemoteControl with netType: "<REMOTECONTROL_NETTYPE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getNetStatus", "params": {"netType": "<REMOTECONTROL_NETTYPE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the net status is returned successfully |

---

<a id="remotecontrol_configure_wakeupkeys_set_to_all"></a>
### TestCase Name
RemoteControl_Configure_WakeupKeys_Set_to_All

### TestCase ID
RC_03

### TestCase Objective
Check if the configureWakeupKeys API is returning a success status (true) or not when set to all

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure wakeup keys | Invoke configureWakeupKeys on org.rdk.RemoteControl with netType: "<REMOTECONTROL_NETTYPE>", wakeupConfig: "all"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.configureWakeupKeys", "params": {"netType": "<REMOTECONTROL_NETTYPE>", "wakeupConfig": "all"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that wakeup keys is set successfully |

---

<a id="remotecontrol_configure_wakeupkeys_set_to_none"></a>
### TestCase Name
RemoteControl_Configure_WakeupKeys_Set_to_None

### TestCase ID
RC_04

### TestCase Objective
Check if the configureWakeupKeys API is returning a success status (true) or not when set to none

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure wakeup keys | Invoke configureWakeupKeys on org.rdk.RemoteControl with netType: "<REMOTECONTROL_NETTYPE>", wakeupConfig: "none"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.configureWakeupKeys", "params": {"netType": "<REMOTECONTROL_NETTYPE>", "wakeupConfig": "none"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that wakeup keys is set successfully |

---

<a id="remotecontrol_configure_wakeupkeys_set_to_custom"></a>
### TestCase Name
RemoteControl_Configure_WakeupKeys_Set_to_Custom

### TestCase ID
RC_05

### TestCase Objective
Check if the configureWakeupKeys API is returning a success status (true) or not when set to custom

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure wakeup keys | Invoke configureWakeupKeys on org.rdk.RemoteControl with netType: "<REMOTECONTROL_NETTYPE>", wakeupConfig: "custom", customKeys: "<REMOTECONTROL_CUSTOMKEYS>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.configureWakeupKeys", "params": {"netType": "<REMOTECONTROL_NETTYPE>", "wakeupConfig": "custom", "customKeys": "<REMOTECONTROL_CUSTOMKEYS>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that wakeup keys is set successfully |

---

<a id="remotecontrol_get_lastkeypress_sourcedetails"></a>
### TestCase Name
RemoteControl_Get_LastKeypress_SourceDetails

### TestCase ID
RC_06

### TestCase Objective
Check that the getLastKeypressSource API returns key details when any key is pressed in remote

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get last keypress source | Invoke getLastKeypressSource on org.rdk.RemoteControl with netType: "<REMOTECONTROL_NETTYPE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getLastKeypressSource", "params": {"netType": "<REMOTECONTROL_NETTYPE>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the last keypress source is returned successfully |

---

<a id="remotecontrol_find_myremote"></a>
### TestCase Name
RemoteControl_Find_MyRemote

### TestCase ID
RC_07

### TestCase Objective
Check if the findMyRemote API is returning a success status (true) or not

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Find my remote | Invoke findMyRemote on org.rdk.RemoteControl with netType: "<REMOTECONTROL_NETTYPE>", level: "<REMOTECONTROL_BEEPLEVEL>" (wait 20 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.findMyRemote", "params": {"netType": "<REMOTECONTROL_NETTYPE>", "level": "<REMOTECONTROL_BEEPLEVEL>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |

---

<a id="remotecontrol_factory_reset"></a>
### TestCase Name
RemoteControl_Factory_Reset

### TestCase ID
RC_08

### TestCase Objective
Check if the factoryReset API is returning a success status (true) or not

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Factory reset | Invoke factoryReset on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.factoryReset"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |

---

<a id="remotecontrol_activatedeactivate_event_test"></a>
### TestCase Name
RemoteControl_ActivateDeactivate_Event_Test

### TestCase ID
RC_09

### TestCase Objective
Validates statechange event on Activating/deactivating the plugin

### TestCase Pre-condition

#### TestCase Pre-condition 1: Activate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate remote control plugin | Invoke deactivate on Controller with callsign: "org.rdk.RemoteControl"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 2 | Listen for event controller state changed event | Listen for `Event_Controller_State_Changed` event and wait up to 2 second(s) | Verify that the `statechange` event is received for callsign `org.rdk.remotecontrol` with state `deactivated` |
| 3 | Check plugin active status | Invoke status on Controller<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |
| 4 | Activate remote control plugin | Invoke activate on Controller with callsign: "org.rdk.RemoteControl" (wait 1 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 5 | Listen for event controller state changed event | Listen for `Event_Controller_State_Changed` event and wait up to 2 second(s) | Verify that the `statechange` event is received for callsign `org.rdk.remotecontrol` with state `activated` |
| 6 | Check plugin active status | Invoke status on Controller<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

---

<a id="remotecontrol_activatedeactivate_all_event_test"></a>
### TestCase Name
RemoteControl_ActivateDeactivate_All_Event_Test

### TestCase ID
RC_10

### TestCase Objective
Validates all event on Activating/deactivating the plugin

### TestCase Pre-condition

#### TestCase Pre-condition 1: Activate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate remote control plugin | Invoke deactivate on Controller with callsign: "org.rdk.RemoteControl"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 2 | Listen for event controller all event | Listen for `Event_Controller_All` event and wait up to 2 second(s) | Verify that the `all` event is received for callsign `org.rdk.remotecontrol` with state `deactivated` |
| 3 | Check plugin active status | Invoke status on Controller<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |
| 4 | Activate remote control plugin | Invoke activate on Controller with callsign: "org.rdk.RemoteControl" (wait 1 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 5 | Listen for event controller all event | Listen for `Event_Controller_All` event and wait up to 2 second(s) | Verify that the `all` event is received for callsign `org.rdk.remotecontrol` with state `activated` |
| 6 | Check plugin active status | Invoke status on Controller<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

---

<a id="remotecontrol_getnetstatus_without_parameter"></a>
### TestCase Name
RemoteControl_GetNetStatus_Without_Parameter

### TestCase ID
RC_11

### TestCase Objective
Check that the getNetStatus method returns an error when the netType parameter is not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get net status | Invoke getNetStatus on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getNetStatus"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response for invalid input) |

---

<a id="remotecontrol_getnetstatus_with_invalidnettype"></a>
### TestCase Name
RemoteControl_GetNetStatus_With_InvalidNetType

### TestCase ID
RC_12

### TestCase Objective
Check that the getNetStatus method returns an error when the netType parameter is set to an invalid value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get net status | Invoke getNetStatus on org.rdk.RemoteControl with netType: -1<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getNetStatus", "params": {"netType": -1}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response for invalid input) |

---

<a id="remotecontrol_get_irdbmanufacturers_with_emptyparameters"></a>
### TestCase Name
RemoteControl_Get_IRDBManufacturers_With_EmptyParameters

### TestCase ID
RC_13

### TestCase Objective
Check that the getIRDBManufacturers method returns an error when an empty parameters are provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get i r d b manufacturers | Invoke getIRDBManufacturers on org.rdk.RemoteControl with netType: "", avDevType: "", manufacturer: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getIRDBManufacturers", "params": {"netType": "", "avDevType": "", "manufacturer": ""}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response for invalid input) |

---

<a id="remotecontrol_get_irdbmanufacturers_without_parameters"></a>
### TestCase Name
RemoteControl_Get_IRDBManufacturers_Without_Parameters

### TestCase ID
RC_14

### TestCase Objective
Check that the getIRDBManufacturers method returns an error when parameters are not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get i r d b manufacturers | Invoke getIRDBManufacturers on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getIRDBManufacturers"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response for invalid input) |

---

<a id="remotecontrol_get_irdbmodels_with_emptyparameters"></a>
### TestCase Name
RemoteControl_Get_IRDBModels_With_EmptyParameters

### TestCase ID
RC_15

### TestCase Objective
Check that the IRDBModels method returns an error when an empty parameters are provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get i r d b models | Invoke getIRDBModels on org.rdk.RemoteControl with netType: "", avDevType: "", manufacturer: "", model: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getIRDBModels", "params": {"netType": "", "avDevType": "", "manufacturer": "", "model": ""}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response for invalid input) |

---

<a id="remotecontrol_get_irdbmodels_without_parameters"></a>
### TestCase Name
RemoteControl_Get_IRDBModels_Without_Parameters

### TestCase ID
RC_16

### TestCase Objective
Check that the IRDBModels method returns an error when parameters are not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get i r d b models | Invoke getIRDBModels on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getIRDBModels"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response for invalid input) |

---

<a id="remotecontrol_configurewakeupkeys_with_emptyparameters"></a>
### TestCase Name
RemoteControl_ConfigureWakeupKeys_With_EmptyParameters

### TestCase ID
RC_17

### TestCase Objective
Check that the ConfigureWakeupKeys method returns an error when an empty parameters are provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure wakeup keys | Invoke configureWakeupKeys on org.rdk.RemoteControl with netType: "", wakeupConfig: "", customKeys: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.configureWakeupKeys", "params": {"netType": "", "wakeupConfig": "", "customKeys": ""}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response for invalid input) |

---

<a id="remotecontrol_configurewakeupkeys_without_parameters"></a>
### TestCase Name
RemoteControl_ConfigureWakeupKeys_Without_Parameters

### TestCase ID
RC_18

### TestCase Objective
Check that the ConfigureWakeupKeys method returns an error when parameters are not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure wakeup keys | Invoke configureWakeupKeys on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.configureWakeupKeys"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response for invalid input) |

---

<a id="remotecontrol_verify_get_netstatus_error"></a>
### TestCase Name
RemoteControl_Verify_Get_NetStatus_Error

### TestCase ID
RC_19

### TestCase Objective
Verify that the getNetStatus method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Activate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate remote control plugin | Invoke deactivate on Controller with callsign: "org.rdk.RemoteControl"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 2 | Listen for event controller state changed event | Listen for `Event_Controller_State_Changed` event and wait up to 2 second(s) | Verify that the `statechange` event is received for callsign `org.rdk.remotecontrol` with state `deactivated` |
| 3 | Check plugin active status | Invoke status on Controller<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |
| 4 | Get net status | Invoke getNetStatus on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getNetStatus"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |
| 5 | Activate remote control plugin | Invoke activate on Controller with callsign: "org.rdk.RemoteControl" (wait 1 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 6 | Listen for event controller state changed event | Listen for `Event_Controller_State_Changed` event and wait up to 2 second(s) | Verify that the `statechange` event is received for callsign `org.rdk.remotecontrol` with state `activated` |
| 7 | Check plugin active status | Invoke status on Controller<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

---

<a id="remotecontrol_verify_configurewakeupkeys_error"></a>
### TestCase Name
RemoteControl_Verify_ConfigureWakeupKeys_Error

### TestCase ID
RC_20

### TestCase Objective
Verify that the configureWakeupKeys method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Activate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of RemoteControl Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate remote control plugin | Invoke deactivate on Controller with callsign: "org.rdk.RemoteControl"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is deactivated successfully |
| 2 | Listen for event controller state changed event | Listen for `Event_Controller_State_Changed` event and wait up to 2 second(s) | Verify that the `statechange` event is received for callsign `org.rdk.remotecontrol` with state `deactivated` |
| 3 | Check plugin active status | Invoke status on Controller<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |
| 4 | Configure wakeup keys | Invoke configureWakeupKeys on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.configureWakeupKeys"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.` |
| 5 | Activate remote control plugin | Invoke activate on Controller with callsign: "org.rdk.RemoteControl" (wait 1 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.RemoteControl"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 6 | Listen for event controller state changed event | Listen for `Event_Controller_State_Changed` event and wait up to 2 second(s) | Verify that the `statechange` event is received for callsign `org.rdk.remotecontrol` with state `activated` |
| 7 | Check plugin active status | Invoke status on Controller<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.RemoteControl"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

---

<a id="remotecontrol_getircodesbyautolookup"></a>
### TestCase Name
RemoteControl_GetIRCodesByAutoLookup

### TestCase ID
RC_21

### TestCase Objective
Check that getIRCodesByAutoLookup returns success

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get i r codes by auto lookup | Invoke getIRCodesByAutoLookup on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getIRCodesByAutoLookup"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and verify that the i r codes by auto lookup is returned successfully |

---

<a id="remotecontrol_getircodesbynames_valid_params"></a>
### TestCase Name
RemoteControl_GetIRCodesByNames_Valid_Params

### TestCase ID
RC_22

### TestCase Objective
Check that getIRCodesByNames returns success for documented parameters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get i r codes by names | Invoke getIRCodesByNames on org.rdk.RemoteControl with avDevType: "TV", manufacturer: "ACME", model: "ACM"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getIRCodesByNames", "params": {"avDevType": "TV", "manufacturer": "ACME", "model": "ACM"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and verify that the i r codes by names is returned successfully |

---

<a id="remotecontrol_getircodesbynames_invalid_avdevtype"></a>
### TestCase Name
RemoteControl_GetIRCodesByNames_Invalid_AvDevType

### TestCase ID
RC_23

### TestCase Objective
Check that getIRCodesByNames fails for an invalid avDevType

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get i r codes by names | Invoke getIRCodesByNames on org.rdk.RemoteControl with avDevType: "INVALID_TYPE", manufacturer: "ACME", model: "ACM"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getIRCodesByNames", "params": {"avDevType": "INVALID_TYPE", "manufacturer": "ACME", "model": "ACM"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_getircodesbynames_empty_params"></a>
### TestCase Name
RemoteControl_GetIRCodesByNames_Empty_Params

### TestCase ID
RC_24

### TestCase Objective
Check that getIRCodesByNames fails when all parameters are empty

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get i r codes by names | Invoke getIRCodesByNames on org.rdk.RemoteControl with avDevType: "", manufacturer: "", model: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getIRCodesByNames", "params": {"avDevType": "", "manufacturer": "", "model": ""}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_getircodesbynames_numeric_model"></a>
### TestCase Name
RemoteControl_GetIRCodesByNames_Numeric_Model

### TestCase ID
RC_25

### TestCase Objective
Check that getIRCodesByNames fails for a numeric model

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get i r codes by names | Invoke getIRCodesByNames on org.rdk.RemoteControl with avDevType: "TV", manufacturer: "ACME", model: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getIRCodesByNames", "params": {"avDevType": "TV", "manufacturer": "ACME", "model": 123}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_getircodesbynames_specialchar_manufacturer"></a>
### TestCase Name
RemoteControl_GetIRCodesByNames_SpecialChar_Manufacturer

### TestCase ID
RC_26

### TestCase Objective
Check that getIRCodesByNames fails for special characters in manufacturer

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get i r codes by names | Invoke getIRCodesByNames on org.rdk.RemoteControl with avDevType: "TV", manufacturer: "()^*!", model: "ACM"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getIRCodesByNames", "params": {"avDevType": "TV", "manufacturer": "()^*!", "model": "ACM"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_getircodesbynames_without_parameters"></a>
### TestCase Name
RemoteControl_GetIRCodesByNames_Without_Parameters

### TestCase ID
RC_27

### TestCase Objective
Check that getIRCodesByNames fails when no parameters are provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get i r codes by names | Invoke getIRCodesByNames on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.getIRCodesByNames"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_clearircodes_valid_remoteid"></a>
### TestCase Name
RemoteControl_ClearIRCodes_Valid_RemoteId

### TestCase ID
RC_28

### TestCase Objective
Check that clearIRCodes returns success for a valid remoteId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear i r codes | Invoke clearIRCodes on org.rdk.RemoteControl with remoteId: 1<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.clearIRCodes", "params": {"remoteId": 1}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that i r codes is cleared successfully |

---

<a id="remotecontrol_clearircodes_invalid_remoteid"></a>
### TestCase Name
RemoteControl_ClearIRCodes_Invalid_RemoteId

### TestCase ID
RC_29

### TestCase Objective
Check that clearIRCodes fails for a non-existent remoteId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear i r codes | Invoke clearIRCodes on org.rdk.RemoteControl with remoteId: 9999<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.clearIRCodes", "params": {"remoteId": 9999}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_clearircodes_empty_remoteid"></a>
### TestCase Name
RemoteControl_ClearIRCodes_Empty_RemoteId

### TestCase ID
RC_30

### TestCase Objective
Check that clearIRCodes fails for an empty remoteId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear i r codes | Invoke clearIRCodes on org.rdk.RemoteControl with remoteId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.clearIRCodes", "params": {"remoteId": ""}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_clearircodes_specialchar_remoteid"></a>
### TestCase Name
RemoteControl_ClearIRCodes_SpecialChar_RemoteId

### TestCase ID
RC_31

### TestCase Objective
Check that clearIRCodes fails for special characters in remoteId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear i r codes | Invoke clearIRCodes on org.rdk.RemoteControl with remoteId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.clearIRCodes", "params": {"remoteId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_clearircodes_without_parameters"></a>
### TestCase Name
RemoteControl_ClearIRCodes_Without_Parameters

### TestCase ID
RC_32

### TestCase Objective
Check that clearIRCodes fails when remoteId is not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Clear i r codes | Invoke clearIRCodes on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.clearIRCodes"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_setircode_valid_params"></a>
### TestCase Name
RemoteControl_SetIRCode_Valid_Params

### TestCase ID
RC_33

### TestCase Objective
Check that setIRCode returns success for documented parameters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set i r code | Invoke setIRCode on org.rdk.RemoteControl with remoteId: 1, avDevType: "TV", code: "PANASONIC_3DTV"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.setIRCode", "params": {"remoteId": 1, "avDevType": "TV", "code": "PANASONIC_3DTV"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that i r code is set successfully |

---

<a id="remotecontrol_setircode_invalid_avdevtype"></a>
### TestCase Name
RemoteControl_SetIRCode_Invalid_AvDevType

### TestCase ID
RC_34

### TestCase Objective
Check that setIRCode fails for an invalid avDevType

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set i r code | Invoke setIRCode on org.rdk.RemoteControl with remoteId: 1, avDevType: "INVALID_TYPE", code: "PANASONIC_3DTV"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.setIRCode", "params": {"remoteId": 1, "avDevType": "INVALID_TYPE", "code": "PANASONIC_3DTV"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_setircode_empty_code"></a>
### TestCase Name
RemoteControl_SetIRCode_Empty_Code

### TestCase ID
RC_35

### TestCase Objective
Check that setIRCode fails for an empty code

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set i r code | Invoke setIRCode on org.rdk.RemoteControl with remoteId: 1, avDevType: "TV", code: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.setIRCode", "params": {"remoteId": 1, "avDevType": "TV", "code": ""}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_setircode_invalid_remoteid"></a>
### TestCase Name
RemoteControl_SetIRCode_Invalid_RemoteId

### TestCase ID
RC_36

### TestCase Objective
Check that setIRCode fails for a non-existent remoteId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set i r code | Invoke setIRCode on org.rdk.RemoteControl with remoteId: 9999, avDevType: "TV", code: "PANASONIC_3DTV"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.setIRCode", "params": {"remoteId": 9999, "avDevType": "TV", "code": "PANASONIC_3DTV"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_setircode_specialchar_code"></a>
### TestCase Name
RemoteControl_SetIRCode_SpecialChar_Code

### TestCase ID
RC_37

### TestCase Objective
Check that setIRCode fails for special characters in code

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set i r code | Invoke setIRCode on org.rdk.RemoteControl with remoteId: 1, avDevType: "TV", code: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.setIRCode", "params": {"remoteId": 1, "avDevType": "TV", "code": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_setircode_empty_remoteid"></a>
### TestCase Name
RemoteControl_SetIRCode_Empty_RemoteId

### TestCase ID
RC_38

### TestCase Objective
Check that setIRCode fails for an empty remoteId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set i r code | Invoke setIRCode on org.rdk.RemoteControl with remoteId: "", avDevType: "TV", code: "PANASONIC_3DTV"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.setIRCode", "params": {"remoteId": "", "avDevType": "TV", "code": "PANASONIC_3DTV"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_setircode_without_parameters"></a>
### TestCase Name
RemoteControl_SetIRCode_Without_Parameters

### TestCase ID
RC_39

### TestCase Objective
Check that setIRCode fails when no parameters are provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set i r code | Invoke setIRCode on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.setIRCode"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_statusfirmwareupdate_valid_sessionid"></a>
### TestCase Name
RemoteControl_StatusFirmwareUpdate_Valid_SessionId

### TestCase ID
RC_40

### TestCase Objective
Check that statusFirmwareUpdate succeeds for a session started by startFirmwareUpdate, then cancel the session. Requires firmware file and remote on the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start firmware update | Invoke startFirmwareUpdate on org.rdk.RemoteControl with macAddress: "AA:BB:CC:DD:EE:FF", fileName: "/tmp/remote_firmware.bin", fileType: "mfg", percentIncrement: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startFirmwareUpdate", "params": {"macAddress": "AA:BB:CC:DD:EE:FF", "fileName": "/tmp/remote_firmware.bin", "fileType": "mfg", "percentIncrement": 10}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that firmware update is launched successfully |
| 2 | Status firmware update | Invoke statusFirmwareUpdate on org.rdk.RemoteControl with sessionId: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.statusFirmwareUpdate", "params": {"sessionId": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |
| 3 | Cancel firmware update | Invoke cancelFirmwareUpdate on org.rdk.RemoteControl with sessionId: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.cancelFirmwareUpdate", "params": {"sessionId": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |

---

<a id="remotecontrol_statusfirmwareupdate_empty_sessionid"></a>
### TestCase Name
RemoteControl_StatusFirmwareUpdate_Empty_SessionId

### TestCase ID
RC_41

### TestCase Objective
Check that statusFirmwareUpdate fails for an empty sessionId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Status firmware update | Invoke statusFirmwareUpdate on org.rdk.RemoteControl with sessionId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.statusFirmwareUpdate", "params": {"sessionId": ""}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_statusfirmwareupdate_numeric_sessionid"></a>
### TestCase Name
RemoteControl_StatusFirmwareUpdate_Numeric_SessionId

### TestCase ID
RC_42

### TestCase Objective
Check that statusFirmwareUpdate fails for a numeric non-existent sessionId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Status firmware update | Invoke statusFirmwareUpdate on org.rdk.RemoteControl with sessionId: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.statusFirmwareUpdate", "params": {"sessionId": 123}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_statusfirmwareupdate_specialchar_sessionid"></a>
### TestCase Name
RemoteControl_StatusFirmwareUpdate_SpecialChar_SessionId

### TestCase ID
RC_43

### TestCase Objective
Check that statusFirmwareUpdate fails for special characters in sessionId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Status firmware update | Invoke statusFirmwareUpdate on org.rdk.RemoteControl with sessionId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.statusFirmwareUpdate", "params": {"sessionId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_statusfirmwareupdate_without_parameters"></a>
### TestCase Name
RemoteControl_StatusFirmwareUpdate_Without_Parameters

### TestCase ID
RC_44

### TestCase Objective
Check that statusFirmwareUpdate fails when sessionId is not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Status firmware update | Invoke statusFirmwareUpdate on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.statusFirmwareUpdate"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_cancelfirmwareupdate_valid_sessionid"></a>
### TestCase Name
RemoteControl_CancelFirmwareUpdate_Valid_SessionId

### TestCase ID
RC_45

### TestCase Objective
Check that cancelFirmwareUpdate returns success for an active session id. Requires an active firmware update session on the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start firmware update | Invoke startFirmwareUpdate on org.rdk.RemoteControl with macAddress: "AA:BB:CC:DD:EE:FF", fileName: "/tmp/remote_firmware.bin", fileType: "mfg", percentIncrement: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startFirmwareUpdate", "params": {"macAddress": "AA:BB:CC:DD:EE:FF", "fileName": "/tmp/remote_firmware.bin", "fileType": "mfg", "percentIncrement": 10}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that firmware update is launched successfully |
| 2 | Cancel firmware update | Invoke cancelFirmwareUpdate on org.rdk.RemoteControl with sessionId: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.cancelFirmwareUpdate", "params": {"sessionId": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |

---

<a id="remotecontrol_cancelfirmwareupdate_empty_sessionid"></a>
### TestCase Name
RemoteControl_CancelFirmwareUpdate_Empty_SessionId

### TestCase ID
RC_46

### TestCase Objective
Check that cancelFirmwareUpdate fails for an empty sessionId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Cancel firmware update | Invoke cancelFirmwareUpdate on org.rdk.RemoteControl with sessionId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.cancelFirmwareUpdate", "params": {"sessionId": ""}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_cancelfirmwareupdate_numeric_sessionid"></a>
### TestCase Name
RemoteControl_CancelFirmwareUpdate_Numeric_SessionId

### TestCase ID
RC_47

### TestCase Objective
Check that cancelFirmwareUpdate fails for a numeric non-existent sessionId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Cancel firmware update | Invoke cancelFirmwareUpdate on org.rdk.RemoteControl with sessionId: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.cancelFirmwareUpdate", "params": {"sessionId": 123}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_cancelfirmwareupdate_specialchar_sessionid"></a>
### TestCase Name
RemoteControl_CancelFirmwareUpdate_SpecialChar_SessionId

### TestCase ID
RC_48

### TestCase Objective
Check that cancelFirmwareUpdate fails for special characters in sessionId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Cancel firmware update | Invoke cancelFirmwareUpdate on org.rdk.RemoteControl with sessionId: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.cancelFirmwareUpdate", "params": {"sessionId": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_cancelfirmwareupdate_without_parameters"></a>
### TestCase Name
RemoteControl_CancelFirmwareUpdate_Without_Parameters

### TestCase ID
RC_49

### TestCase Objective
Check that cancelFirmwareUpdate fails when sessionId is not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Cancel firmware update | Invoke cancelFirmwareUpdate on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.cancelFirmwareUpdate"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_startfirmwareupdate_valid_params"></a>
### TestCase Name
RemoteControl_StartFirmwareUpdate_Valid_Params

### TestCase ID
RC_50

### TestCase Objective
Check that startFirmwareUpdate returns success for documented parameters. Requires the firmware file to exist on the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start firmware update | Invoke startFirmwareUpdate on org.rdk.RemoteControl with macAddress: "AA:BB:CC:DD:EE:FF", fileName: "/tmp/remote_firmware.bin", fileType: "mfg", percentIncrement: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startFirmwareUpdate", "params": {"macAddress": "AA:BB:CC:DD:EE:FF", "fileName": "/tmp/remote_firmware.bin", "fileType": "mfg", "percentIncrement": 10}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that firmware update is launched successfully |

---

<a id="remotecontrol_startfirmwareupdate_empty_filename"></a>
### TestCase Name
RemoteControl_StartFirmwareUpdate_Empty_FileName

### TestCase ID
RC_51

### TestCase Objective
Check that startFirmwareUpdate fails for an empty fileName

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start firmware update | Invoke startFirmwareUpdate on org.rdk.RemoteControl with macAddress: "AA:BB:CC:DD:EE:FF", fileName: "", fileType: "mfg", percentIncrement: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startFirmwareUpdate", "params": {"macAddress": "AA:BB:CC:DD:EE:FF", "fileName": "", "fileType": "mfg", "percentIncrement": 10}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_startfirmwareupdate_invalid_filename"></a>
### TestCase Name
RemoteControl_StartFirmwareUpdate_Invalid_FileName

### TestCase ID
RC_52

### TestCase Objective
Check that startFirmwareUpdate fails for a non-existent firmware file

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start firmware update | Invoke startFirmwareUpdate on org.rdk.RemoteControl with macAddress: "AA:BB:CC:DD:EE:FF", fileName: "/tmp/invalid_nonexistent_file.bin", fileType: "mfg", percentIncrement: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startFirmwareUpdate", "params": {"macAddress": "AA:BB:CC:DD:EE:FF", "fileName": "/tmp/invalid_nonexistent_file.bin", "fileType": "mfg", "percentIncrement": 10}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_startfirmwareupdate_specialchar_filename"></a>
### TestCase Name
RemoteControl_StartFirmwareUpdate_SpecialChar_FileName

### TestCase ID
RC_53

### TestCase Objective
Check that startFirmwareUpdate fails for special characters in fileName

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start firmware update | Invoke startFirmwareUpdate on org.rdk.RemoteControl with macAddress: "AA:BB:CC:DD:EE:FF", fileName: "()^*!", fileType: "mfg", percentIncrement: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startFirmwareUpdate", "params": {"macAddress": "AA:BB:CC:DD:EE:FF", "fileName": "()^*!", "fileType": "mfg", "percentIncrement": 10}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_startfirmwareupdate_invalid_macaddress"></a>
### TestCase Name
RemoteControl_StartFirmwareUpdate_Invalid_MacAddress

### TestCase ID
RC_54

### TestCase Objective
Check that startFirmwareUpdate fails for an invalid macAddress

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start firmware update | Invoke startFirmwareUpdate on org.rdk.RemoteControl with macAddress: "INVALID_MAC", fileName: "/tmp/remote_firmware.bin", fileType: "mfg", percentIncrement: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startFirmwareUpdate", "params": {"macAddress": "INVALID_MAC", "fileName": "/tmp/remote_firmware.bin", "fileType": "mfg", "percentIncrement": 10}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_startfirmwareupdate_percentincrement_abovemax"></a>
### TestCase Name
RemoteControl_StartFirmwareUpdate_PercentIncrement_AboveMax

### TestCase ID
RC_55

### TestCase Objective
Check that startFirmwareUpdate fails when percentIncrement is above the documented maximum of 100

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start firmware update | Invoke startFirmwareUpdate on org.rdk.RemoteControl with macAddress: "AA:BB:CC:DD:EE:FF", fileName: "/tmp/remote_firmware.bin", fileType: "mfg", percentIncrement: 101<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startFirmwareUpdate", "params": {"macAddress": "AA:BB:CC:DD:EE:FF", "fileName": "/tmp/remote_firmware.bin", "fileType": "mfg", "percentIncrement": 101}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_startfirmwareupdate_percentincrement_specialchar"></a>
### TestCase Name
RemoteControl_StartFirmwareUpdate_PercentIncrement_SpecialChar

### TestCase ID
RC_56

### TestCase Objective
Check that startFirmwareUpdate fails when percentIncrement is a non-numeric string

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start firmware update | Invoke startFirmwareUpdate on org.rdk.RemoteControl with macAddress: "AA:BB:CC:DD:EE:FF", fileName: "/tmp/remote_firmware.bin", fileType: "mfg", percentIncrement: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startFirmwareUpdate", "params": {"macAddress": "AA:BB:CC:DD:EE:FF", "fileName": "/tmp/remote_firmware.bin", "fileType": "mfg", "percentIncrement": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_startfirmwareupdate_without_parameters"></a>
### TestCase Name
RemoteControl_StartFirmwareUpdate_Without_Parameters

### TestCase ID
RC_57

### TestCase Objective
Check that startFirmwareUpdate fails when mandatory fileName is not provided

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start firmware update | Invoke startFirmwareUpdate on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startFirmwareUpdate"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_startpairing_valid_params"></a>
### TestCase Name
RemoteControl_StartPairing_Valid_Params

### TestCase ID
RC_58

### TestCase Objective
Check that startPairing returns success for documented parameters. Requires a pairable remote; physical pairing outcome must be verified manually

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start pairing | Invoke startPairing on org.rdk.RemoteControl with timeout: 30, screenBindEnable: "true", scanEnable: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startPairing", "params": {"timeout": 30, "screenBindEnable": true, "scanEnable": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that pairing is launched successfully |
| 2 | Stop pairing | Invoke stopPairing on org.rdk.RemoteControl with screenBindDisable: "true", scanDisable: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.stopPairing", "params": {"screenBindDisable": true, "scanDisable": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that pairing is stopped successfully |

---

<a id="remotecontrol_startpairing_invalid_timeout_type"></a>
### TestCase Name
RemoteControl_StartPairing_Invalid_Timeout_Type

### TestCase ID
RC_59

### TestCase Objective
Check that startPairing fails when timeout is not an integer

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start pairing | Invoke startPairing on org.rdk.RemoteControl with timeout: "INVALID", screenBindEnable: "true", scanEnable: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startPairing", "params": {"timeout": "INVALID", "screenBindEnable": true, "scanEnable": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_startpairing_invalid_screenbindenable_type"></a>
### TestCase Name
RemoteControl_StartPairing_Invalid_ScreenBindEnable_Type

### TestCase ID
RC_60

### TestCase Objective
Check that startPairing fails when screenBindEnable is not a boolean

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start pairing | Invoke startPairing on org.rdk.RemoteControl with timeout: 30, screenBindEnable: "()^*!", scanEnable: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startPairing", "params": {"timeout": 30, "screenBindEnable": "()^*!", "scanEnable": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_startpairing_invalid_scanenable_type"></a>
### TestCase Name
RemoteControl_StartPairing_Invalid_ScanEnable_Type

### TestCase ID
RC_61

### TestCase Objective
Check that startPairing fails when scanEnable is not a boolean

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start pairing | Invoke startPairing on org.rdk.RemoteControl with timeout: 30, screenBindEnable: "true", scanEnable: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startPairing", "params": {"timeout": 30, "screenBindEnable": true, "scanEnable": 123}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_startpairing_invalid_macaddress"></a>
### TestCase Name
RemoteControl_StartPairing_Invalid_MacAddress

### TestCase ID
RC_62

### TestCase Objective
Check that startPairing fails for an invalid MAC address in macAddressList

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start pairing | Invoke startPairing on org.rdk.RemoteControl with timeout: 30, macAddressList: "INVALID_MAC"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startPairing", "params": {"timeout": 30, "macAddressList": ["INVALID_MAC"]}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_stoppairing_valid_params"></a>
### TestCase Name
RemoteControl_StopPairing_Valid_Params

### TestCase ID
RC_63

### TestCase Objective
Check that stopPairing returns success for documented parameters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop pairing | Invoke stopPairing on org.rdk.RemoteControl with screenBindDisable: "true", scanDisable: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.stopPairing", "params": {"screenBindDisable": true, "scanDisable": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that pairing is stopped successfully |

---

<a id="remotecontrol_stoppairing_invalid_screenbinddisable_type"></a>
### TestCase Name
RemoteControl_StopPairing_Invalid_ScreenBindDisable_Type

### TestCase ID
RC_64

### TestCase Objective
Check that stopPairing fails when screenBindDisable is not a boolean

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop pairing | Invoke stopPairing on org.rdk.RemoteControl with screenBindDisable: "()^*!", scanDisable: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.stopPairing", "params": {"screenBindDisable": "()^*!", "scanDisable": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_stoppairing_invalid_scandisable_type"></a>
### TestCase Name
RemoteControl_StopPairing_Invalid_ScanDisable_Type

### TestCase ID
RC_65

### TestCase Objective
Check that stopPairing fails when scanDisable is not a boolean

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop pairing | Invoke stopPairing on org.rdk.RemoteControl with screenBindDisable: "true", scanDisable: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.stopPairing", "params": {"screenBindDisable": true, "scanDisable": 123}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_unpair_invalid_macaddress"></a>
### TestCase Name
RemoteControl_Unpair_Invalid_MacAddress

### TestCase ID
RC_66

### TestCase Objective
Check that unpair fails for a MAC address that is not paired

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unpair Bluetooth device | Invoke unpair on org.rdk.RemoteControl with macAddressList: "00:00:00:00:00:00"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.unpair", "params": {"macAddressList": ["00:00:00:00:00:00"]}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_unpair_specialchar_macaddress"></a>
### TestCase Name
RemoteControl_Unpair_SpecialChar_MacAddress

### TestCase ID
RC_67

### TestCase Objective
Check that unpair fails for special characters in macAddressList

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unpair Bluetooth device | Invoke unpair on org.rdk.RemoteControl with macAddressList: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.unpair", "params": {"macAddressList": ["()^*!"]}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="remotecontrol_unpair_valid_macaddress"></a>
### TestCase Name
RemoteControl_Unpair_Valid_MacAddress

### TestCase ID
RC_68

### TestCase Objective
Check that unpair returns success for a paired remote MAC address. Destructive: unpairs the remote from the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unpair Bluetooth device | Invoke unpair on org.rdk.RemoteControl with macAddressList: "AA:BB:CC:DD:EE:FF"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.unpair", "params": {"macAddressList": ["AA:BB:CC:DD:EE:FF"]}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |

---

<a id="remotecontrol_initializeirdb"></a>
### TestCase Name
RemoteControl_InitializeIRDB

### TestCase ID
RC_69

### TestCase Objective
Check that initializeIRDB returns success. Depends on IR database availability on the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Initialize i r d b | Invoke initializeIRDB on org.rdk.RemoteControl<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.initializeIRDB"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |

---

<a id="remotecontrol_firmwareupdate_progress_event"></a>
### TestCase Name
RemoteControl_FirmwareUpdate_Progress_Event

### TestCase ID
RC_70

### TestCase Objective
Start a firmware update, validate onFirmwareUpdateProgress event and cancel the session. Requires firmware file and remote on the device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start firmware update | Invoke startFirmwareUpdate on org.rdk.RemoteControl with macAddress: "AA:BB:CC:DD:EE:FF", fileName: "/tmp/remote_firmware.bin", fileType: "mfg", percentIncrement: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startFirmwareUpdate", "params": {"macAddress": "AA:BB:CC:DD:EE:FF", "fileName": "/tmp/remote_firmware.bin", "fileType": "mfg", "percentIncrement": 10}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that firmware update is launched successfully |
| 2 | Listen for firmware update progress event | Listen for `Event_On_FirmwareUpdateProgress` event and wait up to 5 second(s) | Verify that the `ontrolCheckFirmwareUpdateProgressEvent` event is received and validated |
| 3 | Cancel firmware update | Invoke cancelFirmwareUpdate on org.rdk.RemoteControl with sessionId: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.cancelFirmwareUpdate", "params": {"sessionId": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |

---

<a id="remotecontrol_startpairing_onstatus_event"></a>
### TestCase Name
RemoteControl_StartPairing_OnStatus_Event

### TestCase ID
RC_71

### TestCase Objective
Start pairing and validate onStatus event with pairing state; stop pairing afterwards. Requires remote hardware; outcome of physical pairing is manual

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start pairing | Invoke startPairing on org.rdk.RemoteControl with timeout: 30, screenBindEnable: "true", scanEnable: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startPairing", "params": {"timeout": 30, "screenBindEnable": true, "scanEnable": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that pairing is launched successfully |
| 2 | Listen for status event | Listen for `Event_On_Status` event and wait up to 5 second(s) | Verify that the `ontrolCheckStatusEvent` event is received and validated |
| 3 | Stop pairing | Invoke stopPairing on org.rdk.RemoteControl with screenBindDisable: "true", scanDisable: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.stopPairing", "params": {"screenBindDisable": true, "scanDisable": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that pairing is stopped successfully |

---

<a id="remotecontrol_startpairing_onvalidation_event"></a>
### TestCase Name
RemoteControl_StartPairing_OnValidation_Event

### TestCase ID
RC_72

### TestCase Objective
Start pairing and validate onValidation event status; stop pairing afterwards. Requires manual pairing flow on a remote (key presses) to generate the event

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start pairing | Invoke startPairing on org.rdk.RemoteControl with timeout: 30, screenBindEnable: "true", scanEnable: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.startPairing", "params": {"timeout": 30, "screenBindEnable": true, "scanEnable": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that pairing is launched successfully |
| 2 | Listen for validation event | Listen for `Event_On_Validation` event and wait up to 10 second(s) | Verify that the `ontrolCheckValidationEvent` event is received and validated |
| 3 | Stop pairing | Invoke stopPairing on org.rdk.RemoteControl with screenBindDisable: "true", scanDisable: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.stopPairing", "params": {"screenBindDisable": true, "scanDisable": true}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that pairing is stopped successfully |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the statechange event | Unregister the WebSocket event listener for `statechange` to stop receiving `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.unregister", "params": {"event": "statechange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 2 | Unsubscribe from the all event | Unregister the WebSocket event listener for `all` to stop receiving `all` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.unregister", "params": {"event": "all", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 3 | Unsubscribe from the onFirmwareUpdateProgress event | Unregister the WebSocket event listener for `onFirmwareUpdateProgress` to stop receiving `onFirmwareUpdateProgress` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.unregister", "params": {"event": "onFirmwareUpdateProgress", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 4 | Unsubscribe from the onStatus event | Unregister the WebSocket event listener for `onStatus` to stop receiving `onStatus` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.unregister", "params": {"event": "onStatus", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 5 | Unsubscribe from the onValidation event | Unregister the WebSocket event listener for `onValidation` to stop receiving `onValidation` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.RemoteControl.1.unregister", "params": {"event": "onValidation", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~6 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
