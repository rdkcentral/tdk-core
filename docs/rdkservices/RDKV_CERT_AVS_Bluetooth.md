## TestScript Name
RDKV_CERT_AVS_Bluetooth

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [Bluetooth_Set_And_Get_Name](#bluetooth_set_and_get_name)
   - [Bluetooth_Toggle_Discoverable_Status](#bluetooth_toggle_discoverable_status)
   - [Bluetooth_On_Request_Failed](#bluetooth_on_request_failed)
   - [Bluetooth_Get_Discovered_LE_Profile_Devices](#bluetooth_get_discovered_le_profile_devices)
   - [Bluetooth_API_Version_Number](#bluetooth_api_version_number)
   - [Bluetooth_ActivateDeactivate_Event_Test](#bluetooth_activatedeactivate_event_test)
   - [Bluetooth_Pair_Unpair_LoudSpeaker_Device](#bluetooth_pair_unpair_loudspeaker_device)
   - [Bluetooth_Connect_Disconnect_LoudSpeaker_Device](#bluetooth_connect_disconnect_loudspeaker_device)
   - [Bluetooth_ActivateDeactivate_All_Event_Test](#bluetooth_activatedeactivate_all_event_test)
   - [Bluetooth_Connect_Error](#bluetooth_connect_error)
   - [Bluetooth_Disable_Enable_Stack](#bluetooth_disable_enable_stack)
   - [Bluetooth_Enable_Stack](#bluetooth_enable_stack)
   - [Bluetooth_Get_Audio_Info_Valid_DeviceID](#bluetooth_get_audio_info_valid_deviceid)
   - [Bluetooth_Get_Audio_Info_Empty_DeviceID](#bluetooth_get_audio_info_empty_deviceid)
   - [Bluetooth_Get_Audio_Info_Invalid_DeviceID](#bluetooth_get_audio_info_invalid_deviceid)
   - [Bluetooth_Get_Device_Volume_Mute_Info_Valid](#bluetooth_get_device_volume_mute_info_valid)
   - [Bluetooth_Get_Device_Volume_Mute_Info_Empty_DeviceID](#bluetooth_get_device_volume_mute_info_empty_deviceid)
   - [Bluetooth_Get_Device_Volume_Mute_Info_Invalid_Profile](#bluetooth_get_device_volume_mute_info_invalid_profile)
   - [Bluetooth_Set_Device_Volume_Mute_Info_Valid](#bluetooth_set_device_volume_mute_info_valid)
   - [Bluetooth_Set_Device_Volume_Mute_Info_Empty_DeviceID](#bluetooth_set_device_volume_mute_info_empty_deviceid)
   - [Bluetooth_Set_Device_Volume_Mute_Info_Volume_Out_Of_Range](#bluetooth_set_device_volume_mute_info_volume_out_of_range)
   - [Bluetooth_Respond_To_Event_Valid](#bluetooth_respond_to_event_valid)
   - [Bluetooth_Respond_To_Event_Invalid_Response](#bluetooth_respond_to_event_invalid_response)
   - [Bluetooth_Respond_To_Event_Empty_DeviceID](#bluetooth_respond_to_event_empty_deviceid)
   - [Bluetooth_Send_Audio_Playback_Command_Loop](#bluetooth_send_audio_playback_command_loop)
   - [Bluetooth_Send_Audio_Playback_Command_Invalid_Command](#bluetooth_send_audio_playback_command_invalid_command)
   - [Bluetooth_Send_Audio_Playback_Command_Empty_DeviceID](#bluetooth_send_audio_playback_command_empty_deviceid)
   - [Bluetooth_Set_Audio_Stream_Loop](#bluetooth_set_audio_stream_loop)
   - [Bluetooth_Set_Audio_Stream_Invalid_Stream](#bluetooth_set_audio_stream_invalid_stream)
   - [Bluetooth_Set_Audio_Stream_Empty_DeviceID](#bluetooth_set_audio_stream_empty_deviceid)
   - [Bluetooth_On_Connection_Request_Event](#bluetooth_on_connection_request_event)
   - [Bluetooth_On_Device_Found_Event](#bluetooth_on_device_found_event)
   - [Bluetooth_On_Device_Lost_Event](#bluetooth_on_device_lost_event)
   - [Bluetooth_On_Discovered_Device_Event_Scan](#bluetooth_on_discovered_device_event_scan)
   - [Bluetooth_On_Pairing_Request_Event](#bluetooth_on_pairing_request_event)
   - [Bluetooth_On_Playback_Change_Event](#bluetooth_on_playback_change_event)
   - [Bluetooth_On_Playback_New_Track_Event](#bluetooth_on_playback_new_track_event)
   - [Bluetooth_On_Playback_Progress_Event](#bluetooth_on_playback_progress_event)
   - [Bluetooth_On_Playback_Request_Event](#bluetooth_on_playback_request_event)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **Bluetooth** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.Bluetooth` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Bluetooth"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Activate_System_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of System plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.System"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate System plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.System"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of System plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.System"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 3: Bluetooth_Stack_Enable

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Enable Bluetooth stack | Enable on Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.enable"}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is enabled successfully |

### Plugin Pre-condition 4: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the onDiscoveredDevice event | Register a WebSocket event listener for `onDiscoveredDevice` to receive `onDiscoveredDevice` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.register", "params": {"event": "onDiscoveredDevice", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 2 | Subscribe to the onStatusChanged event | Register a WebSocket event listener for `onStatusChanged` to receive `onStatusChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.register", "params": {"event": "onStatusChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 3 | Subscribe to the onRequestFailed event | Register a WebSocket event listener for `onRequestFailed` to receive `onRequestFailed` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.register", "params": {"event": "onRequestFailed", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 4 | Subscribe to the statechange event | Register a WebSocket event listener for `statechange` to receive `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.register", "params": {"event": "statechange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 5 | Subscribe to the all event | Register a WebSocket event listener for `all` to receive `all` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.register", "params": {"event": "all", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

### Plugin Pre-condition 5: Configure_Device_Parameter

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure Bluetooth emulator support | `BT_EMULATOR_SUPPORT` must be set to `yes` if a Bluetooth emulator is available in the test setup, otherwise set to `no` | The Bluetooth emulator support flag should be correctly configured in the device-specific config file |
| 2 | Configure Bluetooth emulator IP | `BT_EMU_IP` must be set to the IP address of the Bluetooth emulator device accessible from the DUT. Required only when `BT_EMULATOR_SUPPORT = yes` | The Bluetooth emulator IP address should be correctly configured in the device-specific config file |
| 3 | Configure Bluetooth emulator user name | `BT_EMU_USER_NAME` must be set to the username used to connect to the Bluetooth emulator. Required only when `BT_EMULATOR_SUPPORT = yes` | The Bluetooth emulator username should be correctly configured in the device-specific config file |
| 4 | Configure Bluetooth emulator password | `BT_EMU_PWD` must be set to the password used to authenticate with the Bluetooth emulator. Required only when `BT_EMULATOR_SUPPORT = yes` | The Bluetooth emulator password should be correctly configured in the device-specific config file |
| 5 | Configure Bluetooth emulator device name | `BT_EMU_DEVICE_NAME` must be set to the name of the Bluetooth emulator device as visible during scanning on the DUT. Required only when `BT_EMULATOR_SUPPORT = yes` | The Bluetooth emulator device name should be correctly configured in the device-specific config file |

## Test Cases

<a id="bluetooth_set_and_get_name"></a>
### TestCase Name
Bluetooth_Set_And_Get_Name

### TestCase ID
BT_01

### TestCase Objective
Check whether name of the device can be set and get

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get Bluetooth device name | Invoke getName on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getName"}' http://127.0.0.1:9998/jsonrpc` | Verify that the device name is returned successfully (`success` : `true`) |
| 2 | Set Bluetooth device name | Invoke setName on org.rdk.Bluetooth with name: "Test Value"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.setName", "params": {"name": "Test Value"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the name is set successfully (`success` : `true`) |
| 3 | Get Bluetooth device name | Invoke getName on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getName"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned device name matches `Test Value` set in step 2 with `success`: `true` |

---

<a id="bluetooth_toggle_discoverable_status"></a>
### TestCase Name
Bluetooth_Toggle_Discoverable_Status

### TestCase ID
BT_02

### TestCase Objective
Toggle bluetooth discoverable status

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Is Bluetooth device discoverable | Invoke isDiscoverable on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.isDiscoverable"}' http://127.0.0.1:9998/jsonrpc` | Verify that the current discoverable status is returned as `true` or `false` with `success`: `true`  |
| 2 | Set Bluetooth device discoverable | Invoke setDiscoverable on org.rdk.Bluetooth with timeout: 10<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.setDiscoverable", "params": {"discoverable": <toggled_value>, "timeout": 10}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the discoverable status is set successfully (`success` : `true`) |
| 3 | Is Bluetooth device discoverable | Invoke isDiscoverable on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.isDiscoverable"}' http://127.0.0.1:9998/jsonrpc` | Verify that the discoverable status matches the toggled value from step 1 and `success` is `true`  |

---

<a id="bluetooth_on_request_failed"></a>
### TestCase Name
Bluetooth_On_Request_Failed

### TestCase ID
BT_03

### TestCase Objective
Checks on request failed event

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start Bluetooth device scan | Invoke startScan on org.rdk.Bluetooth with profile: "LOUDSPEAKER", timeout: 30<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.startScan", "params": {"timeout": 30, "profile": "LOUDSPEAKER"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the LOUDSPEAKER scan is started successfully with `STATUS`: `AVAILABLE` |
| 2 | Stop Bluetooth device scan | Invoke stopScan on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.stopScan"}' http://127.0.0.1:9998/jsonrpc` | Confirm that the scan is closed successfully |
| 3 | Get discovered devices | Invoke getDiscoveredDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getDiscoveredDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that the discovered devices list is returned and `<BT_EMU_DEVICE_NAME>` is found in the list |
| 4 | Send Bluetooth pairing request | Invoke pair on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.pair", "params": {"deviceID": <invalid_device_id>}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the pair request is sent successfully |
| 5 | Check on request failed event | Listen for event Event_On_Request_Failed | Ensure the `onRequestFailed` event is received with `NEWSTATUS` as `PAIRING_FAILED`, `PAIRED` as `false`, and `CONNECTED` as `false`, confirming the pairing request failed  |

---

<a id="bluetooth_get_discovered_le_profile_devices"></a>
### TestCase Name
Bluetooth_Get_Discovered_LE_Profile_Devices

### TestCase ID
BT_04

### TestCase Objective
Checks whether LE profile devices are getting discovered

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start Bluetooth device scan | Invoke startScan on org.rdk.Bluetooth with profile: "LE", timeout: 30<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.startScan", "params": {"timeout": 30, "profile": "LE"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that LE scan is started successfully |
| 2 | Stop Bluetooth device scan | Invoke stopScan on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.stopScan"}' http://127.0.0.1:9998/jsonrpc` | Confirm that the scan is closed successfully |
| 3 | Get discovered devices | Invoke getDiscoveredDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getDiscoveredDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that the discovered devices list does not contain `<BT_EMU_DEVICE_NAME>`  |

---

<a id="bluetooth_api_version_number"></a>
### TestCase Name
Bluetooth_API_Version_Number

### TestCase ID
BT_05

### TestCase Objective
Checks the API version Number

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get API version number | Invoke getApiVersionNumber on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getApiVersionNumber"}' http://127.0.0.1:9998/jsonrpc` | Verify that the API version number is returned successfully with value `1` |

---

<a id="bluetooth_activatedeactivate_event_test"></a>
### TestCase Name
Bluetooth_ActivateDeactivate_Event_Test

### TestCase ID
BT_06

### TestCase Objective
Validates statechange event on activating/deactivating the plugin

### TestCase Pre-condition

#### TestCase Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Bluetooth"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate Bluetooth plugin | Invoke deactivate on Controller with callsign: "org.rdk.Bluetooth"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.Bluetooth"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is disabled successfully |
| 2 | Check state change event | Listen for event Event_Controller_State_Changed | Verify that the event is received with callsign `org.rdk.bluetooth`, state `deactivated`, and reason `requested`  |
| 3 | Check plugin active status | Invoke status on Controller for org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |
| 4 | Activate Bluetooth plugin | Invoke activate on Controller with callsign: "org.rdk.Bluetooth"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Bluetooth"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is enabled successfully |
| 5 | Check state change event | Listen for event Event_Controller_State_Changed | Verify that the event is received with callsign `org.rdk.bluetooth`, state `activated`, and reason `requested`  |
| 6 | Check plugin active status | Invoke status on Controller for org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

---

<a id="bluetooth_pair_unpair_loudspeaker_device"></a>
### TestCase Name
Bluetooth_Pair_Unpair_LoudSpeaker_Device

### TestCase ID
BT_07

### TestCase Objective
Verify bluetooth scanning, pairing, discoverydevice, state change, deviceinfo and unpairing functionality

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start Bluetooth device scan | Invoke startScan on org.rdk.Bluetooth with timeout: 30, profile: "LOUDSPEAKER"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.startScan", "params": {"timeout": 30, "profile": "LOUDSPEAKER"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the scan is started successfully |
| 2 | Stop Bluetooth device scan | Invoke stopScan on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.stopScan"}' http://127.0.0.1:9998/jsonrpc` | Confirm that the scan is closed successfully |
| 3 | Get discovered devices | Invoke getDiscoveredDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getDiscoveredDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that `<BT_EMU_DEVICE_NAME>` is found in the discovered devices list |
| 4 | Send Bluetooth pairing request | Invoke pair on org.rdk.Bluetooth with deviceID<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.pair", "params": {"deviceID": "<result_step_4>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the pair request is sent successfully with `success`: `true` |
| 5 | Check on status changed event | Listen for event Event_On_Status_Changed | Ensure the `onStatusChanged` event is received with `NEWSTATUS` as `PAIRING_CHANGE` |
| 6 | Get paired devices | Invoke getPairedDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getPairedDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that device `<BT_EMU_DEVICE_NAME>` is found in the paired devices list  |
| 7 | Get device info | Invoke getDeviceInfo on org.rdk.Bluetooth with deviceID<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getDeviceInfo", "params": {"deviceID": "<result_step_4>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that device info is returned successfully |
| 8 | Start Bluetooth device scan | Invoke startScan on org.rdk.Bluetooth with profile: "LOUDSPEAKER", timeout: 30<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.startScan", "params": {"timeout": 30, "profile": "LOUDSPEAKER"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the scan is started successfully |
| 9 | Stop Bluetooth device scan | Invoke stopScan on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.stopScan"}' http://127.0.0.1:9998/jsonrpc` | Confirm that the scan is closed successfully |
| 10 | Get discovered devices | Invoke getDiscoveredDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getDiscoveredDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that the paired device ID is not present in the discovered devices list (device may appear under a different ID after pairing)  |
| 11 | Unpair Bluetooth device | Invoke unpair on org.rdk.Bluetooth with deviceID<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.unpair", "params": {"deviceID": "<result_step_4>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the unpair is completed successfully with `success`: `true` |
| 12 | Check on status changed event | Listen for event Event_On_Status_Changed | Ensure the `onStatusChanged` event is received with `NEWSTATUS` as `PAIRING_CHANGE`, `PAIRED` as `false`, and `CONNECTED` as `false`  |
| 13 | Get discovered devices | Invoke getDiscoveredDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getDiscoveredDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that device `<BT_EMU_DEVICE_NAME>` is NOT found in the discovered devices list after unpair  |

### TestCase Post-condition

#### TestCase Post-condition 1: Unpairing_BT_EMU_Device

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get paired devices | Get Paired Devices from Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getPairedDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that `<BT_EMU_DEVICE_NAME>` is found in the paired devices list |
| 2 | Unpair Bluetooth device | *(Conditional statement executed only if previous step condition is met)*<br>Unpair on Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.unpair", "params": {"deviceID": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the unpair request is completed successfully with `success`: `true` |
| 3 | Get paired devices | *(Conditional statement executed only if previous step condition is met)*<br>Get Paired Devices from Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getPairedDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that the paired devices list is empty  |

---

<a id="bluetooth_connect_disconnect_loudspeaker_device"></a>
### TestCase Name
Bluetooth_Connect_Disconnect_LoudSpeaker_Device

### TestCase ID
BT_08

### TestCase Objective
Verify bluetooth scanning, pairing, discoverydevice, state change, connect, disconnect and unpairing functionality

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start Bluetooth device scan | Invoke startScan on org.rdk.Bluetooth with profile: "LOUDSPEAKER", timeout: 30<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.startScan", "params": {"timeout": 30, "profile": "LOUDSPEAKER"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the LOUDSPEAKER scan is started successfully with `STATUS`: `AVAILABLE` |
| 2 | Stop Bluetooth device scan | Invoke stopScan on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.stopScan"}' http://127.0.0.1:9998/jsonrpc` | Confirm that the scan is closed successfully |
| 3 | Get discovered devices | Invoke getDiscoveredDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getDiscoveredDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that `<BT_EMU_DEVICE_NAME>` is found in the discovered devices list |
| 4 | Send Bluetooth pairing request | Invoke pair on org.rdk.Bluetooth with deviceID<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.pair", "params": {"deviceID": "<result_step_4>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the pair request is sent successfully with `success`: `true` |
| 5 | Check paired devices | Invoke getPairedDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getPairedDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that device `<BT_EMU_DEVICE_NAME>` is paired with connected state `False`  |
| 6 | Get device Bluetooth mac | Invoke getDeviceInfo on org.rdk.System with params: "bluetooth_mac"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.System.1.getDeviceInfo", "params": {"params": "bluetooth_mac"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the Bluetooth MAC address is retrieved successfully |
| 7 | Connect to Bluetooth device | Invoke connect on org.rdk.Bluetooth with deviceID, deviceType: "LOUDSPEAKER", profile: "LOUDSPEAKER"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.connect", "params": {"deviceID": "<result_step_4>", "deviceType": "LOUDSPEAKER", "profile": "LOUDSPEAKER"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the connection is established successfully |
| 8 | Check on status changed event | Listen for event Event_On_Status_Changed | Ensure the `onStatusChanged` event is received with `NEWSTATUS` as `CONNECTION_CHANGE` |
| 9 | Check connected device active state | Invoke getConnectedDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getConnectedDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that device `<BT_EMU_DEVICE_NAME>` is connected with active state `true`  |
| 10 | Check paired device connection status | Invoke getPairedDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getPairedDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that device `<BT_EMU_DEVICE_NAME>` is paired with connected state `True`  |
| 11 | Disconnect from Bluetooth device | Invoke disconnect on org.rdk.Bluetooth with deviceID, deviceType: "LOUDSPEAKER"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.disconnect", "params": {"deviceID": "<result_step_4>", "deviceType": "LOUDSPEAKER"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the disconnection is successful |
| 12 | Check on status changed event | Listen for event Event_On_Status_Changed | Ensure the `onStatusChanged` event is received with `NEWSTATUS` as `CONNECTION_CHANGE` |
| 13 | Get connected devices | Invoke getConnectedDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getConnectedDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that the connected devices list is empty  |
| 14 | Unpair Bluetooth device | Invoke unpair on org.rdk.Bluetooth with deviceID<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.unpair", "params": {"deviceID": "<result_step_4>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the unpair is completed successfully with `success`: `true` |
| 15 | Get discovered devices | Invoke getDiscoveredDevices on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getDiscoveredDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that device `<BT_EMU_DEVICE_NAME>` is NOT found in the discovered devices list, confirming the device was unpaired successfully  |

### TestCase Post-condition

#### TestCase Post-condition 1: Unpairing_BT_EMU_Device

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get connected devices | Get Connected Devices from Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getConnectedDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that the connected devices list is checked for cleanup — disconnects `<BT_EMU_DEVICE_NAME>` if still connected (may be empty if already disconnected)  |
| 2 | Disconnect from Bluetooth device | *(Conditional statement executed only if the condition in Step 1 is met)*<br>Disconnect on Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.disconnect", "params": {"deviceID": "<result_step_1>", "deviceType": "LOUDSPEAKER"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the disconnection is successful |
| 3 | Get connected devices | *(Conditional statement executed only if the condition in Step 1 is met)*<br>Get Connected Devices from Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getConnectedDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that the connected devices list is empty |
| 4 | Get paired devices | Get Paired Devices from Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getPairedDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that the paired devices list is checked for cleanup — unpairs `<BT_EMU_DEVICE_NAME>` if still paired (may be empty if already unpaired)  |
| 5 | Unpair Bluetooth device | *(Conditional statement executed only if the condition in Step 4 is met)*<br>Unpair on Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.unpair", "params": {"deviceID": "<result_step_4>"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the unpair operation is successful with `success`: `true`  |
| 6 | Get paired devices | *(Conditional statement executed only if the condition in Step 4 is met)*<br>Get Paired Devices from Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getPairedDevices"}' http://127.0.0.1:9998/jsonrpc` | Verify that the paired devices list is empty |

---

<a id="bluetooth_activatedeactivate_all_event_test"></a>
### TestCase Name
Bluetooth_ActivateDeactivate_All_Event_Test

### TestCase ID
BT_09

### TestCase Objective
Validates all event on activating/deactivating the plugin

### TestCase Pre-condition

#### TestCase Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Bluetooth"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate Bluetooth plugin | Invoke deactivate on Controller with callsign: "org.rdk.Bluetooth"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.Bluetooth"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is disabled successfully |
| 2 | Check all event | Listen for event Event_Controller_All | Verify that the event is received with callsign `org.rdk.bluetooth`, state `deactivated`, and reason `requested`  |
| 3 | Check plugin active status | Invoke status on Controller for org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |
| 4 | Activate Bluetooth plugin | Invoke activate on Controller with callsign: "org.rdk.Bluetooth"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Bluetooth"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is enabled successfully |
| 5 | Check all event | Listen for event Event_Controller_All | Verify that the event is received with callsign `org.rdk.bluetooth`, state `activated`, and reason `requested`  |
| 6 | Check plugin active status | Invoke status on Controller for org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

---

<a id="bluetooth_connect_error"></a>
### TestCase Name
Bluetooth_Connect_Error

### TestCase ID
BT_10

### TestCase Objective
Verify that the connect method returns an error when the plugin is in a deactivated state

### TestCase Pre-condition

#### TestCase Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check plugin active status | Check active status of Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Bluetooth"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check plugin active status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check active status of Bluetooth plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Deactivate Bluetooth plugin | Invoke deactivate on Controller with callsign: "org.rdk.Bluetooth"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.deactivate", "params": {"callsign": "org.rdk.Bluetooth"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is disabled successfully |
| 2 | Check state change event | Listen for event Event_Controller_State_Changed | Verify that the event is received with callsign `org.rdk.bluetooth`, state `deactivated`, and reason `requested`  |
| 3 | Check plugin active status | Invoke status on Controller for org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is deactivated |
| 4 | Check Bluetooth connect API response | Invoke connect on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.connect"}' http://127.0.0.1:9998/jsonrpc` | Verify that the API returns the expected error: `Service is not active` / `ERROR_UNAVAILABLE` / `The service is in an illegal state!!!.`  |
| 5 | Activate Bluetooth plugin | Invoke activate on Controller with callsign: "org.rdk.Bluetooth"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Bluetooth"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is enabled successfully |
| 6 | Check state change event | Listen for event Event_Controller_State_Changed | Verify that the event is received with callsign `org.rdk.bluetooth`, state `activated`, and reason `requested`  |
| 7 | Check plugin active status | Invoke status on Controller for org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Bluetooth"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

---

<a id="bluetooth_disable_enable_stack"></a>
### TestCase Name
Bluetooth_Disable_Enable_Stack

### TestCase ID
BT_18

### TestCase Objective
Disables and re-enables the Bluetooth stack

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Disable Bluetooth stack | Invoke disable on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.disable"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 2 | Enable Bluetooth stack | Invoke enable on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.enable"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="bluetooth_enable_stack"></a>
### TestCase Name
Bluetooth_Enable_Stack

### TestCase ID
BT_19

### TestCase Objective
Enables the Bluetooth stack

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Enable Bluetooth stack | Invoke enable on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.enable"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="bluetooth_get_audio_info_valid_deviceid"></a>
### TestCase Name
Bluetooth_Get_Audio_Info_Valid_DeviceID

### TestCase ID
BT_20

### TestCase Objective
Gets audio track info for a connected source device (needs a connected device)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get audio info | Invoke getAudioInfo on org.rdk.Bluetooth with deviceID: 61579454946360<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getAudioInfo", "params": {"deviceID": 61579454946360}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and the requested field is returned in the response |

---

<a id="bluetooth_get_audio_info_empty_deviceid"></a>
### TestCase Name
Bluetooth_Get_Audio_Info_Empty_DeviceID

### TestCase ID
BT_21

### TestCase Objective
Get audio info with empty deviceID

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get audio info | Invoke getAudioInfo on org.rdk.Bluetooth with deviceID: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getAudioInfo", "params": {"deviceID": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_get_audio_info_invalid_deviceid"></a>
### TestCase Name
Bluetooth_Get_Audio_Info_Invalid_DeviceID

### TestCase ID
BT_22

### TestCase Objective
Get audio info with an unknown deviceID

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get audio info | Invoke getAudioInfo on org.rdk.Bluetooth with deviceID: "INVALID_DEVICE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getAudioInfo", "params": {"deviceID": "INVALID_DEVICE"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_get_device_volume_mute_info_valid"></a>
### TestCase Name
Bluetooth_Get_Device_Volume_Mute_Info_Valid

### TestCase ID
BT_23

### TestCase Objective
Gets volume and mute info of a connected device (needs a connected device)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get device volume mute info | Invoke getDeviceVolumeMuteInfo on org.rdk.Bluetooth with deviceID: 61579454946360, deviceProfile: "SMARTPHONE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getDeviceVolumeMuteInfo", "params": {"deviceID": 61579454946360, "deviceProfile": "SMARTPHONE"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and the requested field is returned in the response |

---

<a id="bluetooth_get_device_volume_mute_info_empty_deviceid"></a>
### TestCase Name
Bluetooth_Get_Device_Volume_Mute_Info_Empty_DeviceID

### TestCase ID
BT_24

### TestCase Objective
Get volume info with empty deviceID

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get device volume mute info | Invoke getDeviceVolumeMuteInfo on org.rdk.Bluetooth with deviceID: "", deviceProfile: "SMARTPHONE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getDeviceVolumeMuteInfo", "params": {"deviceID": "", "deviceProfile": "SMARTPHONE"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_get_device_volume_mute_info_invalid_profile"></a>
### TestCase Name
Bluetooth_Get_Device_Volume_Mute_Info_Invalid_Profile

### TestCase ID
BT_25

### TestCase Objective
Get volume info with invalid deviceProfile

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get device volume mute info | Invoke getDeviceVolumeMuteInfo on org.rdk.Bluetooth with deviceID: 61579454946360, deviceProfile: "INVALID_PROFILE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.getDeviceVolumeMuteInfo", "params": {"deviceID": 61579454946360, "deviceProfile": "INVALID_PROFILE"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_set_device_volume_mute_info_valid"></a>
### TestCase Name
Bluetooth_Set_Device_Volume_Mute_Info_Valid

### TestCase ID
BT_26

### TestCase Objective
Sets volume and mute on a connected device and checks onDeviceMediaStatus (needs a connected device)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set device volume mute info | Invoke setDeviceVolumeMuteInfo on org.rdk.Bluetooth with deviceID: 61579454946360, deviceProfile: "SMARTPHONE", volume: 50, mute: 1<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.setDeviceVolumeMuteInfo", "params": {"deviceID": 61579454946360, "deviceProfile": "SMARTPHONE", "volume": 50, "mute": 1}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 2 | Listen for device media status event | Listen for `Event_On_Device_Media_Status` event and wait up to 3 second(s) | Ensure the media status event is received for `deviceID` `61579454946360` |
| 3 | Set device volume mute info | Invoke setDeviceVolumeMuteInfo on org.rdk.Bluetooth with deviceID: 61579454946360, deviceProfile: "SMARTPHONE", volume: 50, mute: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.setDeviceVolumeMuteInfo", "params": {"deviceID": 61579454946360, "deviceProfile": "SMARTPHONE", "volume": 50, "mute": 0}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="bluetooth_set_device_volume_mute_info_empty_deviceid"></a>
### TestCase Name
Bluetooth_Set_Device_Volume_Mute_Info_Empty_DeviceID

### TestCase ID
BT_27

### TestCase Objective
Set volume info with empty deviceID

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set device volume mute info | Invoke setDeviceVolumeMuteInfo on org.rdk.Bluetooth with deviceID: "", deviceProfile: "SMARTPHONE", volume: 50, mute: 1<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.setDeviceVolumeMuteInfo", "params": {"deviceID": "", "deviceProfile": "SMARTPHONE", "volume": 50, "mute": 1}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_set_device_volume_mute_info_volume_out_of_range"></a>
### TestCase Name
Bluetooth_Set_Device_Volume_Mute_Info_Volume_Out_Of_Range

### TestCase ID
BT_28

### TestCase Objective
Set volume above the documented maximum of 255

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set device volume mute info | Invoke setDeviceVolumeMuteInfo on org.rdk.Bluetooth with deviceID: 61579454946360, deviceProfile: "SMARTPHONE", volume: 1000, mute: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.setDeviceVolumeMuteInfo", "params": {"deviceID": 61579454946360, "deviceProfile": "SMARTPHONE", "volume": 1000, "mute": 0}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_respond_to_event_valid"></a>
### TestCase Name
Bluetooth_Respond_To_Event_Valid

### TestCase ID
BT_29

### TestCase Objective
Responds ACCEPTED to a pairing request (needs a pending request from a remote device)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Respond to event | Invoke respondToEvent on org.rdk.Bluetooth with deviceID: 61579454946360, eventType: "onPairingRequest", responseValue: "ACCEPTED"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.respondToEvent", "params": {"deviceID": 61579454946360, "eventType": "onPairingRequest", "responseValue": "ACCEPTED"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="bluetooth_respond_to_event_invalid_response"></a>
### TestCase Name
Bluetooth_Respond_To_Event_Invalid_Response

### TestCase ID
BT_30

### TestCase Objective
Respond with an invalid responseValue

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Respond to event | Invoke respondToEvent on org.rdk.Bluetooth with deviceID: 61579454946360, eventType: "onPairingRequest", responseValue: "INVALID_VALUE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.respondToEvent", "params": {"deviceID": 61579454946360, "eventType": "onPairingRequest", "responseValue": "INVALID_VALUE"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_respond_to_event_empty_deviceid"></a>
### TestCase Name
Bluetooth_Respond_To_Event_Empty_DeviceID

### TestCase ID
BT_31

### TestCase Objective
Respond with empty deviceID

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Respond to event | Invoke respondToEvent on org.rdk.Bluetooth with deviceID: "", eventType: "onPairingRequest", responseValue: "ACCEPTED"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.respondToEvent", "params": {"deviceID": "", "eventType": "onPairingRequest", "responseValue": "ACCEPTED"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_send_audio_playback_command_loop"></a>
### TestCase Name
Bluetooth_Send_Audio_Playback_Command_Loop

### TestCase ID
BT_32

### TestCase Objective
Sends each documented playback command to a connected source (needs a connected device)

### Test Steps

> **Value Loop (Step 1):** Step 1 repeats **11 times**, once for each value of `command`: `PLAY`, `PAUSE`, `RESUME`, `STOP`, `SKIP_NEXT`, `SKIP_PREV`, `RESTART`, `MUTE`, `UNMUTE`, `VOLUME_UP`, `VOLUME_DOWN`.

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send audio playback command | *(Value loop: iterates for each `command` value: `PLAY`, `PAUSE`, `RESUME`, `STOP`, `SKIP_NEXT`, `SKIP_PREV`, `RESTART`, `MUTE`, `UNMUTE`, `VOLUME_UP`, `VOLUME_DOWN`)*<br>Invoke sendAudioPlaybackCommand on org.rdk.Bluetooth with deviceID: 61579454946360, command: each of PLAY, PAUSE, RESUME, STOP, SKIP_NEXT, SKIP_PREV, RESTART, MUTE, UNMUTE, VOLUME_UP, VOLUME_DOWN<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.sendAudioPlaybackCommand", "params": {"deviceID": 61579454946360, "command": "<COMMAND_VALUE>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="bluetooth_send_audio_playback_command_invalid_command"></a>
### TestCase Name
Bluetooth_Send_Audio_Playback_Command_Invalid_Command

### TestCase ID
BT_33

### TestCase Objective
Send an invalid playback command

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send audio playback command | Invoke sendAudioPlaybackCommand on org.rdk.Bluetooth with deviceID: 61579454946360, command: "INVALID_COMMAND"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.sendAudioPlaybackCommand", "params": {"deviceID": 61579454946360, "command": "INVALID_COMMAND"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_send_audio_playback_command_empty_deviceid"></a>
### TestCase Name
Bluetooth_Send_Audio_Playback_Command_Empty_DeviceID

### TestCase ID
BT_34

### TestCase Objective
Send playback command with empty deviceID

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send audio playback command | Invoke sendAudioPlaybackCommand on org.rdk.Bluetooth with deviceID: "", command: "PLAY"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.sendAudioPlaybackCommand", "params": {"deviceID": "", "command": "PLAY"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_set_audio_stream_loop"></a>
### TestCase Name
Bluetooth_Set_Audio_Stream_Loop

### TestCase ID
BT_35

### TestCase Objective
Sets PRIMARY and AUXILIARY audio stream on a connected device (needs a connected device)

### Test Steps

> **Value Loop (Step 1):** Step 1 repeats **2 times**, once for each value of `audioStreamName`: `PRIMARY`, `AUXILIARY`.

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set audio stream | *(Value loop: iterates for each `audioStreamName` value: `PRIMARY`, `AUXILIARY`)*<br>Invoke setAudioStream on org.rdk.Bluetooth with deviceID: 61579454946360, audioStreamName: each of PRIMARY, AUXILIARY<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.setAudioStream", "params": {"deviceID": 61579454946360, "audioStreamName": "<AUDIOSTREAMNAME_VALUE>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="bluetooth_set_audio_stream_invalid_stream"></a>
### TestCase Name
Bluetooth_Set_Audio_Stream_Invalid_Stream

### TestCase ID
BT_36

### TestCase Objective
Set audio stream with an invalid audioStreamName

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set audio stream | Invoke setAudioStream on org.rdk.Bluetooth with deviceID: 61579454946360, audioStreamName: "INVALID_STREAM"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.setAudioStream", "params": {"deviceID": 61579454946360, "audioStreamName": "INVALID_STREAM"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_set_audio_stream_empty_deviceid"></a>
### TestCase Name
Bluetooth_Set_Audio_Stream_Empty_DeviceID

### TestCase ID
BT_37

### TestCase Objective
Set audio stream with empty deviceID

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set audio stream | Invoke setAudioStream on org.rdk.Bluetooth with deviceID: "", audioStreamName: "PRIMARY"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.setAudioStream", "params": {"deviceID": "", "audioStreamName": "PRIMARY"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="bluetooth_on_connection_request_event"></a>
### TestCase Name
Bluetooth_On_Connection_Request_Event

### TestCase ID
BT_38

### TestCase Objective
Waits for onConnectionRequest from a remote device (needs a remote device to initiate a connection)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for connection request event | Listen for `Event_On_Connection_Request` event and wait up to 30 second(s) | Ensure the device event is received and validated |

---

<a id="bluetooth_on_device_found_event"></a>
### TestCase Name
Bluetooth_On_Device_Found_Event

### TestCase ID
BT_39

### TestCase Objective
Waits for onDeviceFound (needs a device to appear in range)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for device found event | Listen for `Event_On_Device_Found` event and wait up to 30 second(s) | Ensure the device event is received and validated |

---

<a id="bluetooth_on_device_lost_event"></a>
### TestCase Name
Bluetooth_On_Device_Lost_Event

### TestCase ID
BT_40

### TestCase Objective
Waits for onDeviceLost (needs a device to leave range)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for device lost event | Listen for `Event_On_Device_Lost` event and wait up to 30 second(s) | Ensure the device event is received and validated |

---

<a id="bluetooth_on_discovered_device_event_scan"></a>
### TestCase Name
Bluetooth_On_Discovered_Device_Event_Scan

### TestCase ID
BT_41

### TestCase Objective
Starts a scan and waits for onDiscoveredDevice (needs a discoverable device nearby)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start scan | Invoke startScan on org.rdk.Bluetooth with timeout: "<value>", profile: "LOUDSPEAKER"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.startScan", "params": {"timeout": "<value>", "profile": "LOUDSPEAKER"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and the returned `status` is `AVAILABLE` |
| 2 | Listen for discovered device event | Listen for `Event_On_Discovered_Device` event and wait up to 20 second(s) | Ensure the device event is received and validated |
| 3 | Stop scan | Invoke stopScan on org.rdk.Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.stopScan"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="bluetooth_on_pairing_request_event"></a>
### TestCase Name
Bluetooth_On_Pairing_Request_Event

### TestCase ID
BT_42

### TestCase Objective
Waits for onPairingRequest from a remote device (needs a remote device to initiate pairing)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for pairing request event | Listen for `Event_On_Pairing_Request` event and wait up to 30 second(s) | Ensure the device event is received and validated |

---

<a id="bluetooth_on_playback_change_event"></a>
### TestCase Name
Bluetooth_On_Playback_Change_Event

### TestCase ID
BT_43

### TestCase Objective
Sends a playback command and waits for onPlaybackChange (needs a connected source device)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send audio playback command | Invoke sendAudioPlaybackCommand on org.rdk.Bluetooth with deviceID: 61579454946360, command: "PLAY"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.sendAudioPlaybackCommand", "params": {"deviceID": 61579454946360, "command": "PLAY"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 2 | Listen for playback change event | Listen for `Event_On_Playback_Change` event and wait up to 10 second(s) | Ensure the device event is received for `deviceID` `61579454946360` |

---

<a id="bluetooth_on_playback_new_track_event"></a>
### TestCase Name
Bluetooth_On_Playback_New_Track_Event

### TestCase ID
BT_44

### TestCase Objective
Sends a playback command and waits for onPlaybackNewTrack (needs a connected source device)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send audio playback command | Invoke sendAudioPlaybackCommand on org.rdk.Bluetooth with deviceID: 61579454946360, command: "PLAY"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.sendAudioPlaybackCommand", "params": {"deviceID": 61579454946360, "command": "PLAY"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 2 | Listen for playback new track event | Listen for `Event_On_Playback_New_Track` event and wait up to 10 second(s) | Ensure the device event is received for `deviceID` `61579454946360` |

---

<a id="bluetooth_on_playback_progress_event"></a>
### TestCase Name
Bluetooth_On_Playback_Progress_Event

### TestCase ID
BT_45

### TestCase Objective
Sends a playback command and waits for onPlaybackProgress (needs a connected source device)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send audio playback command | Invoke sendAudioPlaybackCommand on org.rdk.Bluetooth with deviceID: 61579454946360, command: "PLAY"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.sendAudioPlaybackCommand", "params": {"deviceID": 61579454946360, "command": "PLAY"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 2 | Listen for playback progress event | Listen for `Event_On_Playback_Progress` event and wait up to 10 second(s) | Ensure the device event is received for `deviceID` `61579454946360` |

---

<a id="bluetooth_on_playback_request_event"></a>
### TestCase Name
Bluetooth_On_Playback_Request_Event

### TestCase ID
BT_46

### TestCase Objective
Waits for onPlaybackRequest from a remote device (needs a remote device to request playback)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for playback request event | Listen for `Event_On_Playback_Request` event and wait up to 30 second(s) | Ensure the device event is received and validated |

## Plugin Post-conditions


### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the onDiscoveredDevice event | Unregister the WebSocket event listener for `onDiscoveredDevice` to stop receiving `onDiscoveredDevice` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.unregister", "params": {"event": "onDiscoveredDevice", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 2 | Unsubscribe from the onStatusChanged event | Unregister the WebSocket event listener for `onStatusChanged` to stop receiving `onStatusChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.unregister", "params": {"event": "onStatusChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 3 | Unsubscribe from the onRequestFailed event | Unregister the WebSocket event listener for `onRequestFailed` to stop receiving `onRequestFailed` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.unregister", "params": {"event": "onRequestFailed", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 4 | Unsubscribe from the statechange event | Unregister the WebSocket event listener for `statechange` to stop receiving `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.unregister", "params": {"event": "statechange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 5 | Unsubscribe from the all event | Unregister the WebSocket event listener for `all` to stop receiving `all` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.unregister", "params": {"event": "all", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

### Plugin Post-condition 2: Bluetooth_Stack_Disable

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Disable Bluetooth stack | Disable on Bluetooth<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Bluetooth.1.disable"}' http://127.0.0.1:9998/jsonrpc` | Confirm that the feature is disabled successfully |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : 35 mins

**Priority** : High

**Release Version** : M81

<div align="right"><a href="#testscript-name">Go to Top</a></div>
