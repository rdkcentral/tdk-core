## TestScript Name
RDKV_CERT_AVS_SystemMode

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [SystemMode_Get_State_Valid_Params](#systemmode_get_state_valid_params)
   - [SystemMode_Request_State_Valid_Params](#systemmode_request_state_valid_params)
   - [SystemMode_Client_Activated_Valid_Params](#systemmode_client_activated_valid_params)
   - [SystemMode_Client_Deactivated_Valid_Params](#systemmode_client_deactivated_valid_params)
   - [SystemMode_Get_State_Invalid_SystemMode](#systemmode_get_state_invalid_systemmode)
   - [SystemMode_Get_State_Empty_SystemMode](#systemmode_get_state_empty_systemmode)
   - [SystemMode_Get_State_Numeric_SystemMode](#systemmode_get_state_numeric_systemmode)
   - [SystemMode_Get_State_Special_Chars_SystemMode](#systemmode_get_state_special_chars_systemmode)
   - [SystemMode_Request_State_Invalid_State](#systemmode_request_state_invalid_state)
   - [SystemMode_Request_State_Empty_State](#systemmode_request_state_empty_state)
   - [SystemMode_Request_State_Numeric_State](#systemmode_request_state_numeric_state)
   - [SystemMode_Request_State_Special_Chars_State](#systemmode_request_state_special_chars_state)
   - [SystemMode_Request_State_Invalid_SystemMode](#systemmode_request_state_invalid_systemmode)
   - [SystemMode_Request_State_Game_And_Get](#systemmode_request_state_game_and_get)
   - [SystemMode_Request_State_Video_And_Get](#systemmode_request_state_video_and_get)
   - [SystemMode_Client_Activate_Deactivate_Lifecycle](#systemmode_client_activate_deactivate_lifecycle)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **SystemMode** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.SystemMode` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of SystemMode Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.SystemMode"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate SystemMode Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.SystemMode"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of SystemMode Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.SystemMode"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |

## Test Cases

<a id="systemmode_get_state_valid_params"></a>
### TestCase Name
SystemMode_Get_State_Valid_Params

### TestCase ID
SYSMODE_01

### TestCase Objective
getState with systemMode device_optimize returns video or game

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get state | Invoke getState on org.rdk.SystemMode with systemMode: "device_optimize"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.getState", "params": {"systemMode": "device_optimize"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds and `state` is one of `video` / `game` |

---

<a id="systemmode_request_state_valid_params"></a>
### TestCase Name
SystemMode_Request_State_Valid_Params

### TestCase ID
SYSMODE_02

### TestCase Objective
requestState with device_optimize and state video succeeds

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Request state | Invoke requestState on org.rdk.SystemMode with systemMode: "device_optimize", state: "video"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.requestState", "params": {"systemMode": "device_optimize", "state": "video"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with no error |

---

<a id="systemmode_client_activated_valid_params"></a>
### TestCase Name
SystemMode_Client_Activated_Valid_Params

### TestCase ID
SYSMODE_03

### TestCase Objective
clientActivated with documented callsign and systemMode succeeds

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Client activated | Invoke clientActivated on org.rdk.SystemMode with callsign: "com.example.client", systemMode: "device_optimize"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.clientActivated", "params": {"callsign": "com.example.client", "systemMode": "device_optimize"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with no error |

---

<a id="systemmode_client_deactivated_valid_params"></a>
### TestCase Name
SystemMode_Client_Deactivated_Valid_Params

### TestCase ID
SYSMODE_04

### TestCase Objective
clientDeactivated with documented callsign and systemMode succeeds

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Client deactivated | Invoke clientDeactivated on org.rdk.SystemMode with callsign: "com.example.client", systemMode: "device_optimize"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.clientDeactivated", "params": {"callsign": "com.example.client", "systemMode": "device_optimize"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with no error |

---

<a id="systemmode_get_state_invalid_systemmode"></a>
### TestCase Name
SystemMode_Get_State_Invalid_SystemMode

### TestCase ID
SYSMODE_05

### TestCase Objective
getState with an unrecognised systemMode returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get state | Invoke getState on org.rdk.SystemMode with systemMode: "INVALID_MODE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.getState", "params": {"systemMode": "INVALID_MODE"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="systemmode_get_state_empty_systemmode"></a>
### TestCase Name
SystemMode_Get_State_Empty_SystemMode

### TestCase ID
SYSMODE_06

### TestCase Objective
getState with empty systemMode returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get state | Invoke getState on org.rdk.SystemMode with systemMode: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.getState", "params": {"systemMode": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="systemmode_get_state_numeric_systemmode"></a>
### TestCase Name
SystemMode_Get_State_Numeric_SystemMode

### TestCase ID
SYSMODE_07

### TestCase Objective
getState with numeric systemMode returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get state | Invoke getState on org.rdk.SystemMode with systemMode: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.getState", "params": {"systemMode": 123}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="systemmode_get_state_special_chars_systemmode"></a>
### TestCase Name
SystemMode_Get_State_Special_Chars_SystemMode

### TestCase ID
SYSMODE_08

### TestCase Objective
getState with special characters in systemMode returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get state | Invoke getState on org.rdk.SystemMode with systemMode: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.getState", "params": {"systemMode": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="systemmode_request_state_invalid_state"></a>
### TestCase Name
SystemMode_Request_State_Invalid_State

### TestCase ID
SYSMODE_09

### TestCase Objective
requestState with an unrecognised state returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Request state | Invoke requestState on org.rdk.SystemMode with systemMode: "device_optimize", state: "INVALID_STATE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.requestState", "params": {"systemMode": "device_optimize", "state": "INVALID_STATE"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="systemmode_request_state_empty_state"></a>
### TestCase Name
SystemMode_Request_State_Empty_State

### TestCase ID
SYSMODE_10

### TestCase Objective
requestState with empty state returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Request state | Invoke requestState on org.rdk.SystemMode with systemMode: "device_optimize", state: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.requestState", "params": {"systemMode": "device_optimize", "state": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="systemmode_request_state_numeric_state"></a>
### TestCase Name
SystemMode_Request_State_Numeric_State

### TestCase ID
SYSMODE_11

### TestCase Objective
requestState with numeric state returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Request state | Invoke requestState on org.rdk.SystemMode with systemMode: "device_optimize", state: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.requestState", "params": {"systemMode": "device_optimize", "state": 123}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="systemmode_request_state_special_chars_state"></a>
### TestCase Name
SystemMode_Request_State_Special_Chars_State

### TestCase ID
SYSMODE_12

### TestCase Objective
requestState with special characters in state returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Request state | Invoke requestState on org.rdk.SystemMode with systemMode: "device_optimize", state: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.requestState", "params": {"systemMode": "device_optimize", "state": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="systemmode_request_state_invalid_systemmode"></a>
### TestCase Name
SystemMode_Request_State_Invalid_SystemMode

### TestCase ID
SYSMODE_13

### TestCase Objective
requestState with an unrecognised systemMode returns an error

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Request state | Invoke requestState on org.rdk.SystemMode with systemMode: "INVALID_MODE", state: "video"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.requestState", "params": {"systemMode": "INVALID_MODE", "state": "video"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="systemmode_request_state_game_and_get"></a>
### TestCase Name
SystemMode_Request_State_Game_And_Get

### TestCase ID
SYSMODE_L2_01

### TestCase Objective
Request game state, verify with getState, then restore the original state

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get state | Invoke getState on org.rdk.SystemMode with systemMode: "device_optimize"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.getState", "params": {"systemMode": "device_optimize"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds and `state` is one of `video` / `game` |
| 2 | Request state | Invoke requestState on org.rdk.SystemMode with systemMode: "device_optimize", state: "game"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.requestState", "params": {"systemMode": "device_optimize", "state": "game"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with no error |
| 3 | Get state | Invoke getState on org.rdk.SystemMode with systemMode: "device_optimize" (wait 3 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.getState", "params": {"systemMode": "device_optimize"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds and `state` is `game` |

---

<a id="systemmode_request_state_video_and_get"></a>
### TestCase Name
SystemMode_Request_State_Video_And_Get

### TestCase ID
SYSMODE_L2_02

### TestCase Objective
Request video state and verify with getState

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get state | Invoke getState on org.rdk.SystemMode with systemMode: "device_optimize"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.getState", "params": {"systemMode": "device_optimize"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds and `state` is one of `video` / `game` |
| 2 | Request state | Invoke requestState on org.rdk.SystemMode with systemMode: "device_optimize", state: "video"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.requestState", "params": {"systemMode": "device_optimize", "state": "video"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with no error |
| 3 | Get state | Invoke getState on org.rdk.SystemMode with systemMode: "device_optimize" (wait 3 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.getState", "params": {"systemMode": "device_optimize"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds and `state` is `video` |

---

<a id="systemmode_client_activate_deactivate_lifecycle"></a>
### TestCase Name
SystemMode_Client_Activate_Deactivate_Lifecycle

### TestCase ID
SYSMODE_L2_03

### TestCase Objective
Activate then deactivate a client for device_optimize

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Client activated | Invoke clientActivated on org.rdk.SystemMode with callsign: "com.example.client", systemMode: "device_optimize"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.clientActivated", "params": {"callsign": "com.example.client", "systemMode": "device_optimize"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with no error |
| 2 | Client deactivated | Invoke clientDeactivated on org.rdk.SystemMode with callsign: "com.example.client", systemMode: "device_optimize"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SystemMode.1.clientDeactivated", "params": {"callsign": "com.example.client", "systemMode": "device_optimize"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with no error |

## Plugin Post-conditions

_No plugin-level post-conditions defined_

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
