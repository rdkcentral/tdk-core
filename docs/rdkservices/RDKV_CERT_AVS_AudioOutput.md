## TestScript Name
RDKV_CERT_AVS_AudioOutput

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [AudioOutput_Dolby_Atmos_Experience](#audiooutput_dolby_atmos_experience)
   - [AudioOutput_Get_Muted_Valid_Port](#audiooutput_get_muted_valid_port)
   - [AudioOutput_Get_Volume_Level_Valid_Port](#audiooutput_get_volume_level_valid_port)
   - [AudioOutput_Set_Muted_Valid_Params](#audiooutput_set_muted_valid_params)
   - [AudioOutput_Set_Volume_Level_Valid_Params](#audiooutput_set_volume_level_valid_params)
   - [AudioOutput_Set_Volume_Level_Above_Max](#audiooutput_set_volume_level_above_max)
   - [AudioOutput_Set_Volume_Level_Non_Integer](#audiooutput_set_volume_level_non_integer)
   - [AudioOutput_Set_Volume_Level_Without_VolumeLevel](#audiooutput_set_volume_level_without_volumelevel)
   - [AudioOutput_Set_Muted_Non_Boolean](#audiooutput_set_muted_non_boolean)
   - [AudioOutput_Set_Muted_Without_Muted](#audiooutput_set_muted_without_muted)
   - [AudioOutput_Muted_Set_And_Get](#audiooutput_muted_set_and_get)
   - [AudioOutput_Volume_Level_Set_And_Get](#audiooutput_volume_level_set_and_get)
   - [AudioOutput_Volume_Level_Boundary_Set_And_Get](#audiooutput_volume_level_boundary_set_and_get)
   - [AudioOutput_Dolby_Atmos_Experience_Changed_Event](#audiooutput_dolby_atmos_experience_changed_event)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **AudioOutput** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.AudioOutput` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of AudioOutput Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AudioOutput"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate AudioOutput Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.AudioOutput"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of AudioOutput Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AudioOutput"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |

### Plugin Pre-condition 2: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the onDolbyAtmosExperienceChanged event | Register a WebSocket event listener for `onDolbyAtmosExperienceChanged` to receive `onDolbyAtmosExperienceChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AudioOutput.1.register", "params": {"event": "onDolbyAtmosExperienceChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 2 | Subscribe to the onMuteStatusChanged event | Register a WebSocket event listener for `onMuteStatusChanged` to receive `onMuteStatusChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AudioOutput.1.register", "params": {"event": "onMuteStatusChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 3 | Subscribe to the onVolumeLevelChanged event | Register a WebSocket event listener for `onVolumeLevelChanged` to receive `onVolumeLevelChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AudioOutput.1.register", "params": {"event": "onVolumeLevelChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 4 | Subscribe to the statechange event | Register a WebSocket event listener for `statechange` to receive `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.register", "params": {"event": "statechange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="audiooutput_dolby_atmos_experience"></a>
### TestCase Name
AudioOutput_Dolby_Atmos_Experience

### TestCase ID
AO_01

### TestCase Objective
Calls dolbyAtmosExperience and verifies a boolean enabled field is returned

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Dolby atmos experience | Invoke dolbyAtmosExperience on org.rdk.AudioOutput<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AudioOutput.1.dolbyAtmosExperience"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `enabled` is a boolean (`true` / `false`) |

---

<a id="audiooutput_get_muted_valid_port"></a>
### TestCase Name
AudioOutput_Get_Muted_Valid_Port

### TestCase ID
AO_02

### TestCase Objective
Calls getMuted with SPEAKER0 and verifies success and a boolean muted value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get muted | Invoke getMuted on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getMuted", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `muted` is a boolean (`true` / `false`) with `affectedAudioPort` returned |

---

<a id="audiooutput_get_volume_level_valid_port"></a>
### TestCase Name
AudioOutput_Get_Volume_Level_Valid_Port

### TestCase ID
AO_03

### TestCase Objective
Calls getVolumeLevel with SPEAKER0 and verifies success and a level in 0-100

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get volume level | Invoke getVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getVolumeLevel", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `volumeLevel` is between `0` and `100` with `affectedAudioPort` returned |

---

<a id="audiooutput_set_muted_valid_params"></a>
### TestCase Name
AudioOutput_Set_Muted_Valid_Params

### TestCase ID
AO_04

### TestCase Objective
Calls setMuted with SPEAKER0 and muted=false and verifies success, then restores the original mute state

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get muted | Invoke getMuted on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getMuted", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `muted` is a boolean (`true` / `false`) with `affectedAudioPort` returned |
| 2 | Set muted | Invoke setMuted on org.rdk.DisplaySettings with audioPort: "SPEAKER0", muted: "false"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.setMuted", "params": {"audioPort": "SPEAKER0", "muted": false}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 3 | Get muted | Invoke getMuted on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getMuted", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `muted` is `false` with `affectedAudioPort` returned |

---

<a id="audiooutput_set_volume_level_valid_params"></a>
### TestCase Name
AudioOutput_Set_Volume_Level_Valid_Params

### TestCase ID
AO_05

### TestCase Objective
Calls setVolumeLevel with SPEAKER0 and volumeLevel=30 and verifies success, then restores the original volume

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get volume level | Invoke getVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getVolumeLevel", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `volumeLevel` is between `0` and `100` with `affectedAudioPort` returned |
| 2 | Set volume level | Invoke setVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0", volumeLevel: 30<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.setVolumeLevel", "params": {"audioPort": "SPEAKER0", "volumeLevel": 30}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 3 | Get volume level | Invoke getVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getVolumeLevel", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `volumeLevel` is `30` with `affectedAudioPort` returned |

---

<a id="audiooutput_set_volume_level_above_max"></a>
### TestCase Name
AudioOutput_Set_Volume_Level_Above_Max

### TestCase ID
AO_06

### TestCase Objective
setVolumeLevel with 101 is rejected by the implementation (valid range 0-100)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set volume level | Invoke setVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0", volumeLevel: 101<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.setVolumeLevel", "params": {"audioPort": "SPEAKER0", "volumeLevel": 101}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="audiooutput_set_volume_level_non_integer"></a>
### TestCase Name
AudioOutput_Set_Volume_Level_Non_Integer

### TestCase ID
AO_07

### TestCase Objective
setVolumeLevel with a non-numeric volumeLevel returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set volume level | Invoke setVolumeLevel on org.rdk.AudioOutput with audioPort: "SPEAKER0", volumeLevel: "invalid"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AudioOutput.1.setVolumeLevel", "params": {"audioPort": "SPEAKER0", "volumeLevel": "invalid"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="audiooutput_set_volume_level_without_volumelevel"></a>
### TestCase Name
AudioOutput_Set_Volume_Level_Without_VolumeLevel

### TestCase ID
AO_08

### TestCase Objective
setVolumeLevel without the volumeLevel parameter returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set volume level | Invoke setVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0", volumeLevel: "null"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.setVolumeLevel", "params": {"audioPort": "SPEAKER0", "volumeLevel": null}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="audiooutput_set_muted_non_boolean"></a>
### TestCase Name
AudioOutput_Set_Muted_Non_Boolean

### TestCase ID
AO_09

### TestCase Objective
setMuted with a non-boolean muted value returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set muted | Invoke setMuted on org.rdk.AudioOutput with audioPort: "SPEAKER0", muted: "invalid"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AudioOutput.1.setMuted", "params": {"audioPort": "SPEAKER0", "muted": "invalid"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="audiooutput_set_muted_without_muted"></a>
### TestCase Name
AudioOutput_Set_Muted_Without_Muted

### TestCase ID
AO_10

### TestCase Objective
setMuted without the muted parameter returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set muted | Invoke setMuted on org.rdk.AudioOutput with audioPort: "SPEAKER0", muted: "null"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AudioOutput.1.setMuted", "params": {"audioPort": "SPEAKER0", "muted": null}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="audiooutput_muted_set_and_get"></a>
### TestCase Name
AudioOutput_Muted_Set_And_Get

### TestCase ID
AO_L2_01

### TestCase Objective
Toggles the mute state on SPEAKER0, verifies via getMuted and the onMuteStatusChanged event, then reverts

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get muted | Invoke getMuted on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getMuted", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `muted` is a boolean (`true` / `false`) with `affectedAudioPort` returned |
| 2 | Set muted | Invoke setMuted on org.rdk.DisplaySettings with audioPort: "SPEAKER0", muted: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.setMuted", "params": {"audioPort": "SPEAKER0", "muted": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 3 | Listen for mute status changed event | Listen for `Event_On_Mute_Status_Changed` event and wait up to 3 second(s) | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |
| 4 | Get muted | Invoke getMuted on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getMuted", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="audiooutput_volume_level_set_and_get"></a>
### TestCase Name
AudioOutput_Volume_Level_Set_And_Get

### TestCase ID
AO_L2_02

### TestCase Objective
Sets a different volume level on SPEAKER0, verifies via getVolumeLevel and the onVolumeLevelChanged event, then reverts

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get volume level | Invoke getVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getVolumeLevel", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `volumeLevel` is between `0` and `100` with `affectedAudioPort` returned |
| 2 | Set volume level | Invoke setVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0", volumeLevel: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.setVolumeLevel", "params": {"audioPort": "SPEAKER0", "volumeLevel": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 3 | Listen for volume level changed event | Listen for `Event_On_Volume_Level_Changed` event and wait up to 3 second(s) | API should return `success`: `true` and audiooutput derive volume level matches value from step 1 |
| 4 | Get volume level | Invoke getVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getVolumeLevel", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and audiooutput derive volume level matches value from step 1 |

---

<a id="audiooutput_volume_level_boundary_set_and_get"></a>
### TestCase Name
AudioOutput_Volume_Level_Boundary_Set_And_Get

### TestCase ID
AO_L2_03

### TestCase Objective
Sets volume level to the boundary value 100 and verifies it via getVolumeLevel, then reverts. The framework revert re-applies the original volume saved by the revertGet step 1 (not the literal 100); if the original is already 100 the set is a no-op

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get volume level | Invoke getVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getVolumeLevel", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `volumeLevel` is between `0` and `100` with `affectedAudioPort` returned |
| 2 | Set volume level | Invoke setVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0", volumeLevel: 100<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.setVolumeLevel", "params": {"audioPort": "SPEAKER0", "volumeLevel": 100}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 3 | Get volume level | Invoke getVolumeLevel on org.rdk.DisplaySettings with audioPort: "SPEAKER0"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.DisplaySettings.1.getVolumeLevel", "params": {"audioPort": "SPEAKER0"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `volumeLevel` is `100` with `affectedAudioPort` returned |

---

<a id="audiooutput_dolby_atmos_experience_changed_event"></a>
### TestCase Name
AudioOutput_Dolby_Atmos_Experience_Changed_Event

### TestCase ID
AO_L2_04

### TestCase Objective
Listens for onDolbyAtmosExperienceChanged; the event depends on a device sound mode or Atmos capability change and has no API trigger, so this requires an external trigger during the listen window

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Dolby atmos experience | Invoke dolbyAtmosExperience on org.rdk.AudioOutput<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AudioOutput.1.dolbyAtmosExperience"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `enabled` is a boolean (`true` / `false`) |
| 2 | Listen for dolby atmos experience changed event | Listen for `Event_On_Dolby_Atmos_Experience_Changed` event and wait up to 10 second(s) | Ensure the Dolby Atmos experience changed event is received with `dolbyAtmosExperience` as `true` or `false` |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the onDolbyAtmosExperienceChanged event | Unregister the WebSocket event listener for `onDolbyAtmosExperienceChanged` to stop receiving `onDolbyAtmosExperienceChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AudioOutput.1.unregister", "params": {"event": "onDolbyAtmosExperienceChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 2 | Unsubscribe from the onMuteStatusChanged event | Unregister the WebSocket event listener for `onMuteStatusChanged` to stop receiving `onMuteStatusChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AudioOutput.1.unregister", "params": {"event": "onMuteStatusChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 3 | Unsubscribe from the onVolumeLevelChanged event | Unregister the WebSocket event listener for `onVolumeLevelChanged` to stop receiving `onVolumeLevelChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AudioOutput.1.unregister", "params": {"event": "onVolumeLevelChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 4 | Unsubscribe from the statechange event | Unregister the WebSocket event listener for `statechange` to stop receiving `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.unregister", "params": {"event": "statechange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
