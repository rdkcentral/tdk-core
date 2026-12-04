## TestScript Name
RDKV_CERT_AVS_AVInput

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [AVInput_GET_NumberOfInputs](#avinput_get_numberofinputs)
   - [AVInput_GET_CurrentVideoMode](#avinput_get_currentvideomode)
   - [AVInput_Is_ContentProtected](#avinput_is_contentprotected)
   - [AVInput_GetARCPortId_Valid](#avinput_getarcportid_valid)
   - [AVInput_GetEdid2AllmSupport_Valid](#avinput_getedid2allmsupport_valid)
   - [AVInput_GetEdid2AllmSupport_Without_PortId](#avinput_getedid2allmsupport_without_portid)
   - [AVInput_GetEdidVersion_Valid](#avinput_getedidversion_valid)
   - [AVInput_GetEdidVersion_Empty_PortId](#avinput_getedidversion_empty_portid)
   - [AVInput_GetGameFeatureStatus_ALLM](#avinput_getgamefeaturestatus_allm)
   - [AVInput_GetGameFeatureStatus_Invalid_Feature](#avinput_getgamefeaturestatus_invalid_feature)
   - [AVInput_GetHdmiVersion_Valid](#avinput_gethdmiversion_valid)
   - [AVInput_GetRawSPD_Valid](#avinput_getrawspd_valid)
   - [AVInput_GetSPD_Valid](#avinput_getspd_valid)
   - [AVInput_GetSupportedGameFeatures_Valid](#avinput_getsupportedgamefeatures_valid)
   - [AVInput_GetVRRFrameRate_Valid](#avinput_getvrrframerate_valid)
   - [AVInput_GetVRRSupport_Valid](#avinput_getvrrsupport_valid)
   - [AVInput_ReadEDID_Valid](#avinput_readedid_valid)
   - [AVInput_WriteEDID_Without_Message](#avinput_writeedid_without_message)
   - [AVInput_SetEdidVersion_Invalid_Version](#avinput_setedidversion_invalid_version)
   - [AVInput_SetMixerLevels_Valid](#avinput_setmixerlevels_valid)
   - [AVInput_SetVideoRectangle_Valid](#avinput_setvideorectangle_valid)
   - [AVInput_StartInput_Stop_Input_Lifecycle](#avinput_startinput_stop_input_lifecycle)
   - [AVInput_StartInput_Invalid_TypeOfInput](#avinput_startinput_invalid_typeofinput)
   - [AVInput_StopInput_Without_TypeOfInput](#avinput_stopinput_without_typeofinput)
   - [AVInput_Edid2AllmSupport_Set_And_Get](#avinput_edid2allmsupport_set_and_get)
   - [AVInput_VRRSupport_Set_And_Get](#avinput_vrrsupport_set_and_get)
   - [AVInput_Event_OnInputStatusChanged](#avinput_event_oninputstatuschanged)
   - [AVInput_Event_OnSignalChanged](#avinput_event_onsignalchanged)
   - [AVInput_Event_OnDevicesChanged](#avinput_event_ondeviceschanged)
   - [AVInput_Event_AviContentTypeUpdate](#avinput_event_avicontenttypeupdate)
   - [AVInput_Event_GameFeatureStatusUpdate](#avinput_event_gamefeaturestatusupdate)
   - [AVInput_Event_VideoStreamInfoUpdate](#avinput_event_videostreaminfoupdate)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **AVInput** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.AVInput` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of AVInput Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AVInput"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate AVInput Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.AVInput"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of AVInput Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AVInput"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the aviContentTypeUpdate event | Register a WebSocket event listener for `aviContentTypeUpdate` to receive `aviContentTypeUpdate` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.register", "params": {"event": "aviContentTypeUpdate", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 2 | Subscribe to the gameFeatureStatusUpdate event | Register a WebSocket event listener for `gameFeatureStatusUpdate` to receive `gameFeatureStatusUpdate` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.register", "params": {"event": "gameFeatureStatusUpdate", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 3 | Subscribe to the onDevicesChanged event | Register a WebSocket event listener for `onDevicesChanged` to receive `onDevicesChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.register", "params": {"event": "onDevicesChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 4 | Subscribe to the onInputStatusChanged event | Register a WebSocket event listener for `onInputStatusChanged` to receive `onInputStatusChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.register", "params": {"event": "onInputStatusChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 5 | Subscribe to the onSignalChanged event | Register a WebSocket event listener for `onSignalChanged` to receive `onSignalChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.register", "params": {"event": "onSignalChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 6 | Subscribe to the videoStreamInfoUpdate event | Register a WebSocket event listener for `videoStreamInfoUpdate` to receive `videoStreamInfoUpdate` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.register", "params": {"event": "videoStreamInfoUpdate", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="avinput_get_numberofinputs"></a>
### TestCase Name
AVInput_GET_NumberOfInputs

### TestCase ID
AVIN_01

### TestCase Objective
Get the number of available inputs

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Number of inputs | Invoke numberOfInputs on org.rdk.AVInput<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.numberOfInputs"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `numberOfInputs` matches the expected value |

---

<a id="avinput_get_currentvideomode"></a>
### TestCase Name
AVInput_GET_CurrentVideoMode

### TestCase ID
AVIN_02

### TestCase Objective
Get the current video mode

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Current video mode | Invoke currentVideoMode on org.rdk.AVInput<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.currentVideoMode"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `currentVideoMode` is `unknown` or a valid resolution and frame rate (for example `1080p60`) |

---

<a id="avinput_is_contentprotected"></a>
### TestCase Name
AVInput_Is_ContentProtected

### TestCase ID
AVIN_03

### TestCase Objective
Checks for content protection

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Content protected | Invoke contentProtected on org.rdk.AVInput<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.contentProtected"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `isContentProtected` matches the expected value |

---

<a id="avinput_getarcportid_valid"></a>
### TestCase Name
AVInput_GetARCPortId_Valid

### TestCase ID
AVIN_04

### TestCase Objective
Get the ARC port id of the panel

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get a r c port ID | Invoke getARCPortId on org.rdk.AVInput<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getARCPortId"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `portId` is returned |

---

<a id="avinput_getedid2allmsupport_valid"></a>
### TestCase Name
AVInput_GetEdid2AllmSupport_Valid

### TestCase ID
AVIN_05

### TestCase Objective
Get the ALLM bit in EDID for a valid port

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get edid2 allm support | Invoke getEdid2AllmSupport on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getEdid2AllmSupport", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `allmSupport` is returned |

---

<a id="avinput_getedid2allmsupport_without_portid"></a>
### TestCase Name
AVInput_GetEdid2AllmSupport_Without_PortId

### TestCase ID
AVIN_06

### TestCase Objective
Get the ALLM bit without portId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get edid2 allm support | Invoke getEdid2AllmSupport on org.rdk.AVInput<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getEdid2AllmSupport"}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="avinput_getedidversion_valid"></a>
### TestCase Name
AVInput_GetEdidVersion_Valid

### TestCase ID
AVIN_07

### TestCase Objective
Get the EDID version for a valid port

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get EDID version | Invoke getEdidVersion on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getEdidVersion", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `edidVersion` is returned |

---

<a id="avinput_getedidversion_empty_portid"></a>
### TestCase Name
AVInput_GetEdidVersion_Empty_PortId

### TestCase ID
AVIN_08

### TestCase Objective
Get the EDID version with an empty portId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get EDID version | Invoke getEdidVersion on org.rdk.AVInput with portId: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getEdidVersion", "params": {"portId": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="avinput_getgamefeaturestatus_allm"></a>
### TestCase Name
AVInput_GetGameFeatureStatus_ALLM

### TestCase ID
AVIN_09

### TestCase Objective
Get the ALLM game feature status

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get game feature status | Invoke getGameFeatureStatus on org.rdk.AVInput with portId: 0, gameFeature: "ALLM"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getGameFeatureStatus", "params": {"portId": 0, "gameFeature": "ALLM"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `mode` is returned |

---

<a id="avinput_getgamefeaturestatus_invalid_feature"></a>
### TestCase Name
AVInput_GetGameFeatureStatus_Invalid_Feature

### TestCase ID
AVIN_10

### TestCase Objective
Get the game feature status with an invalid feature

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get game feature status | Invoke getGameFeatureStatus on org.rdk.AVInput with portId: 0, gameFeature: "INVALID_FEATURE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getGameFeatureStatus", "params": {"portId": 0, "gameFeature": "INVALID_FEATURE"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="avinput_gethdmiversion_valid"></a>
### TestCase Name
AVInput_GetHdmiVersion_Valid

### TestCase ID
AVIN_11

### TestCase Objective
Get the maximum HDMI compatibility version of a port

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get HDMI version | Invoke getHdmiVersion on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getHdmiVersion", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `HdmiCapabilityVersion` is returned |

---

<a id="avinput_getrawspd_valid"></a>
### TestCase Name
AVInput_GetRawSPD_Valid

### TestCase ID
AVIN_12

### TestCase Objective
Get the raw SPD infoFrame of a port

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get raw s p d | Invoke getRawSPD on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getRawSPD", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `HDMISPD` is returned |

---

<a id="avinput_getspd_valid"></a>
### TestCase Name
AVInput_GetSPD_Valid

### TestCase ID
AVIN_13

### TestCase Objective
Get the SPD infoFrame of a port

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get s p d | Invoke getSPD on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getSPD", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `HDMISPD` is returned |

---

<a id="avinput_getsupportedgamefeatures_valid"></a>
### TestCase Name
AVInput_GetSupportedGameFeatures_Valid

### TestCase ID
AVIN_14

### TestCase Objective
Get the supported game features

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get supported game features | Invoke getSupportedGameFeatures on org.rdk.AVInput<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getSupportedGameFeatures"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `supportedGameFeatures` is returned |

---

<a id="avinput_getvrrframerate_valid"></a>
### TestCase Name
AVInput_GetVRRFrameRate_Valid

### TestCase ID
AVIN_15

### TestCase Objective
Get the current VRR frame rate of a port

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get v r r frame rate | Invoke getVRRFrameRate on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getVRRFrameRate", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `currentVRRVideoFrameRate` is returned |

---

<a id="avinput_getvrrsupport_valid"></a>
### TestCase Name
AVInput_GetVRRSupport_Valid

### TestCase ID
AVIN_16

### TestCase Objective
Get the VRR support bit in EDID

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get v r r support | Invoke getVRRSupport on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getVRRSupport", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `vrrSupport` is returned |

---

<a id="avinput_readedid_valid"></a>
### TestCase Name
AVInput_ReadEDID_Valid

### TestCase ID
AVIN_17

### TestCase Objective
Read the EDID of a port

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Read EDID | Invoke readEDID on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.readEDID", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `EDID` is returned |

---

<a id="avinput_writeedid_without_message"></a>
### TestCase Name
AVInput_WriteEDID_Without_Message

### TestCase ID
AVIN_18

### TestCase Objective
Write EDID without the message parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Write EDID | Invoke writeEDID on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.writeEDID", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="avinput_setedidversion_invalid_version"></a>
### TestCase Name
AVInput_SetEdidVersion_Invalid_Version

### TestCase ID
AVIN_19

### TestCase Objective
Set the EDID version with an invalid value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set EDID version | Invoke setEdidVersion on org.rdk.AVInput with portId: 0, edidVersion: "INVALID_VERSION"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.setEdidVersion", "params": {"portId": 0, "edidVersion": "INVALID_VERSION"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="avinput_setmixerlevels_valid"></a>
### TestCase Name
AVInput_SetMixerLevels_Valid

### TestCase ID
AVIN_20

### TestCase Objective
Set the audio mixer levels (manual verification of audible effect needed)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set mixer levels | Invoke setMixerLevels on org.rdk.AVInput with primaryVolume: 50, inputVolume: 50<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.setMixerLevels", "params": {"primaryVolume": 50, "inputVolume": 50}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="avinput_setvideorectangle_valid"></a>
### TestCase Name
AVInput_SetVideoRectangle_Valid

### TestCase ID
AVIN_21

### TestCase Objective
Set the HDMI input video window (manual verification of video window needed)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set video rectangle | Invoke setVideoRectangle on org.rdk.AVInput with x: 0, y: 0, w: 1920, h: 1080, typeOfInput: "HDMI"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.setVideoRectangle", "params": {"x": 0, "y": 0, "w": 1920, "h": 1080, "typeOfInput": "HDMI"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="avinput_startinput_stop_input_lifecycle"></a>
### TestCase Name
AVInput_StartInput_Stop_Input_Lifecycle

### TestCase ID
AVIN_22

### TestCase Objective
Start then stop an HDMI input (requires a connected source)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start input | Invoke startInput on org.rdk.AVInput with portId: 0, typeOfInput: "HDMI"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.startInput", "params": {"portId": 0, "typeOfInput": "HDMI"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 2 | Stop input | Invoke stopInput on org.rdk.AVInput with typeOfInput: "HDMI"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.stopInput", "params": {"typeOfInput": "HDMI"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="avinput_startinput_invalid_typeofinput"></a>
### TestCase Name
AVInput_StartInput_Invalid_TypeOfInput

### TestCase ID
AVIN_23

### TestCase Objective
Start input with an invalid typeOfInput

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start input | Invoke startInput on org.rdk.AVInput with portId: 0, typeOfInput: "INVALID_TYPE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.startInput", "params": {"portId": 0, "typeOfInput": "INVALID_TYPE"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="avinput_stopinput_without_typeofinput"></a>
### TestCase Name
AVInput_StopInput_Without_TypeOfInput

### TestCase ID
AVIN_24

### TestCase Objective
Stop input without typeOfInput

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Stop input | Invoke stopInput on org.rdk.AVInput<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.stopInput"}' http://127.0.0.1:9998/jsonrpc` | API returns an error response or `success` is `false` |

---

<a id="avinput_edid2allmsupport_set_and_get"></a>
### TestCase Name
AVInput_Edid2AllmSupport_Set_And_Get

### TestCase ID
AVIN_25

### TestCase Objective
Set the ALLM bit in EDID and read it back

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get edid2 allm support | Invoke getEdid2AllmSupport on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getEdid2AllmSupport", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `allmSupport` is returned |
| 2 | Set edid2 allm support | Invoke setEdid2AllmSupport on org.rdk.AVInput with portId: 0, allmSupport: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.setEdid2AllmSupport", "params": {"portId": 0, "allmSupport": true}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 3 | Get edid2 allm support | Invoke getEdid2AllmSupport on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getEdid2AllmSupport", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `allmSupport` is one of `true` |

---

<a id="avinput_vrrsupport_set_and_get"></a>
### TestCase Name
AVInput_VRRSupport_Set_And_Get

### TestCase ID
AVIN_26

### TestCase Objective
Set the VRR support bit in EDID and read it back

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get v r r support | Invoke getVRRSupport on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getVRRSupport", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `vrrSupport` is returned |
| 2 | Set v r r support | Invoke setVRRSupport on org.rdk.AVInput with portId: 0, vrrSupport: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.setVRRSupport", "params": {"portId": 0, "vrrSupport": true}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 3 | Get v r r support | Invoke getVRRSupport on org.rdk.AVInput with portId: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.getVRRSupport", "params": {"portId": 0}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `vrrSupport` is one of `true` |

---

<a id="avinput_event_oninputstatuschanged"></a>
### TestCase Name
AVInput_Event_OnInputStatusChanged

### TestCase ID
AVIN_27

### TestCase Objective
Start then stop an HDMI input and validate onInputStatusChanged event (requires a connected source)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Start input | Invoke startInput on org.rdk.AVInput with portId: 0, typeOfInput: "HDMI"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.startInput", "params": {"portId": 0, "typeOfInput": "HDMI"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 2 | Listen for event AV input on input status changed event | Listen for `Event_AVInput_On_Input_Status_Changed` event and wait up to 5 second(s) | Ensure the event is received with `status` as one of `started,stopped` |
| 3 | Stop input | Invoke stopInput on org.rdk.AVInput with typeOfInput: "HDMI"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.stopInput", "params": {"typeOfInput": "HDMI"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="avinput_event_onsignalchanged"></a>
### TestCase Name
AVInput_Event_OnSignalChanged

### TestCase ID
AVIN_28

### TestCase Objective
Validate onSignalChanged event (requires signal change on the HDMI source)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for event AV input on signal changed event | Listen for `Event_AVInput_On_Signal_Changed` event and wait up to 10 second(s) | Ensure the event is received with `signalStatus` as one of `noSignal,unstableSignal,notSupportedSignal,stableSignal` |

---

<a id="avinput_event_ondeviceschanged"></a>
### TestCase Name
AVInput_Event_OnDevicesChanged

### TestCase ID
AVIN_29

### TestCase Objective
Validate onDevicesChanged event (requires hot-plug of an input device)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for event AV input on devices changed event | Listen for `Event_AVInput_On_Devices_Changed` event and wait up to 10 second(s) | Ensure the event is received with `devices` present in the payload |

---

<a id="avinput_event_avicontenttypeupdate"></a>
### TestCase Name
AVInput_Event_AviContentTypeUpdate

### TestCase ID
AVIN_30

### TestCase Objective
Validate aviContentTypeUpdate event (requires AVI content type change from the source)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for event AV input on avi content type update event | Listen for `Event_AVInput_On_AviContentTypeUpdate` event and wait up to 10 second(s) | Ensure the event is received with `id,aviContentType` present in the payload |

---

<a id="avinput_event_gamefeaturestatusupdate"></a>
### TestCase Name
AVInput_Event_GameFeatureStatusUpdate

### TestCase ID
AVIN_31

### TestCase Objective
Validate gameFeatureStatusUpdate event (requires game feature change from the source)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for event AV input on game feature status update event | Listen for `Event_AVInput_On_GameFeatureStatusUpdate` event and wait up to 10 second(s) | Ensure the event is received with `id,gameFeature,mode` present in the payload |

---

<a id="avinput_event_videostreaminfoupdate"></a>
### TestCase Name
AVInput_Event_VideoStreamInfoUpdate

### TestCase ID
AVIN_32

### TestCase Objective
Validate videoStreamInfoUpdate event (requires video stream change from the source)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for event AV input video stream info update event | Listen for `Event_AVInput_Video_Stream_Info_Update` event and wait up to 10 second(s) | Ensure the event is received with `id,width,height,progressive,frameRateN,frameRateD` present in the payload |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the aviContentTypeUpdate event | Unregister the WebSocket event listener for `aviContentTypeUpdate` to stop receiving `aviContentTypeUpdate` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.unregister", "params": {"event": "aviContentTypeUpdate", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 2 | Unsubscribe from the gameFeatureStatusUpdate event | Unregister the WebSocket event listener for `gameFeatureStatusUpdate` to stop receiving `gameFeatureStatusUpdate` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.unregister", "params": {"event": "gameFeatureStatusUpdate", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 3 | Unsubscribe from the onDevicesChanged event | Unregister the WebSocket event listener for `onDevicesChanged` to stop receiving `onDevicesChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.unregister", "params": {"event": "onDevicesChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 4 | Unsubscribe from the onInputStatusChanged event | Unregister the WebSocket event listener for `onInputStatusChanged` to stop receiving `onInputStatusChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.unregister", "params": {"event": "onInputStatusChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 5 | Unsubscribe from the onSignalChanged event | Unregister the WebSocket event listener for `onSignalChanged` to stop receiving `onSignalChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.unregister", "params": {"event": "onSignalChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 6 | Unsubscribe from the videoStreamInfoUpdate event | Unregister the WebSocket event listener for `videoStreamInfoUpdate` to stop receiving `videoStreamInfoUpdate` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AVInput.1.unregister", "params": {"event": "videoStreamInfoUpdate", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~3 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
