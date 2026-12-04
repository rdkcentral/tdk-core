## TestScript Name
RDKV_CERT_AVS_AmazonPrime

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [AmazonPrime_Factory_Reset_Request](#amazonprime_factory_reset_request)
   - [AmazonPrime_Personal_Info_Request](#amazonprime_personal_info_request)
   - [AmazonPrime_Set_Deep_Link_Valid_Params](#amazonprime_set_deep_link_valid_params)
   - [AmazonPrime_Set_Deep_Link_Numeric_Command](#amazonprime_set_deep_link_numeric_command)
   - [AmazonPrime_Set_Deep_Link_Without_Command](#amazonprime_set_deep_link_without_command)
   - [AmazonPrime_Set_Launch_Reason_Valid_Params](#amazonprime_set_launch_reason_valid_params)
   - [AmazonPrime_Set_Launch_Reason_Numeric_Command](#amazonprime_set_launch_reason_numeric_command)
   - [AmazonPrime_Set_Launch_Reason_Without_Command](#amazonprime_set_launch_reason_without_command)
   - [AmazonPrime_Set_Launch_Reason_State_Change_Event](#amazonprime_set_launch_reason_state_change_event)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **AmazonPrime** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.AmazonPrime` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_AmazonPrime_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of AmazonPrime Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AmazonPrime"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate AmazonPrime Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.AmazonPrime"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of AmazonPrime Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AmazonPrime"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the StateChange event | Register a WebSocket event listener for `StateChange` to receive `StateChange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AmazonPrime.1.register", "params": {"event": "StateChange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="amazonprime_factory_reset_request"></a>
### TestCase Name
AmazonPrime_Factory_Reset_Request

### TestCase ID
AP_01

### TestCase Objective
Requests factory reset of amazon prime app data; returns null on success

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Factory reset request | Invoke factoryResetRequest on org.rdk.AmazonPrime<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AmazonPrime.1.factoryResetRequest"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="amazonprime_personal_info_request"></a>
### TestCase Name
AmazonPrime_Personal_Info_Request

### TestCase ID
AP_02

### TestCase Objective
Requests personal access token for amazon prime app; returns null on success

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Personal info request | Invoke personalInfoRequest on org.rdk.AmazonPrime<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AmazonPrime.1.personalInfoRequest"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="amazonprime_set_deep_link_valid_params"></a>
### TestCase Name
AmazonPrime_Set_Deep_Link_Valid_Params

### TestCase ID
AP_03

### TestCase Objective
Sets the deeplink command with a string value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set deep link | Invoke setDeepLink on org.rdk.AmazonPrime with command: "amazonprime://home"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AmazonPrime.1.setDeepLink", "params": {"command": "amazonprime://home"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="amazonprime_set_deep_link_numeric_command"></a>
### TestCase Name
AmazonPrime_Set_Deep_Link_Numeric_Command

### TestCase ID
AP_04

### TestCase Objective
Sets the deeplink command with a numeric value instead of a string

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set deep link | Invoke setDeepLink on org.rdk.AmazonPrime with command: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AmazonPrime.1.setDeepLink", "params": {"command": 123}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `invalid` |

---

<a id="amazonprime_set_deep_link_without_command"></a>
### TestCase Name
AmazonPrime_Set_Deep_Link_Without_Command

### TestCase ID
AP_05

### TestCase Objective
Sets the deeplink command without the command parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set deep link | Invoke setDeepLink on org.rdk.AmazonPrime<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AmazonPrime.1.setDeepLink"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `invalid` |

---

<a id="amazonprime_set_launch_reason_valid_params"></a>
### TestCase Name
AmazonPrime_Set_Launch_Reason_Valid_Params

### TestCase ID
AP_06

### TestCase Objective
Sets the launch reason with a string value (manual check of app state required)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set launch reason | Invoke setLaunchReason on org.rdk.AmazonPrime with command: "PLAYBACK_START"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AmazonPrime.1.setLaunchReason", "params": {"command": "PLAYBACK_START"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="amazonprime_set_launch_reason_numeric_command"></a>
### TestCase Name
AmazonPrime_Set_Launch_Reason_Numeric_Command

### TestCase ID
AP_07

### TestCase Objective
Sets the launch reason with a numeric value instead of a string

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set launch reason | Invoke setLaunchReason on org.rdk.AmazonPrime with command: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AmazonPrime.1.setLaunchReason", "params": {"command": 123}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `invalid` |

---

<a id="amazonprime_set_launch_reason_without_command"></a>
### TestCase Name
AmazonPrime_Set_Launch_Reason_Without_Command

### TestCase ID
AP_08

### TestCase Objective
Sets the launch reason without the command parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set launch reason | Invoke setLaunchReason on org.rdk.AmazonPrime<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AmazonPrime.1.setLaunchReason"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `invalid` |

---

<a id="amazonprime_set_launch_reason_state_change_event"></a>
### TestCase Name
AmazonPrime_Set_Launch_Reason_State_Change_Event

### TestCase ID
AP_L2_01

### TestCase Objective
Sets launch reason and listens for StateChange event; state must be PLAYING, STOPPED or SUSPENDING (needs a real app session; no API is documented to fire the event)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set launch reason | Invoke setLaunchReason on org.rdk.AmazonPrime with command: "PLAYBACK_START"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AmazonPrime.1.setLaunchReason", "params": {"command": "PLAYBACK_START"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 2 | Listen for event amazon prime state change event | Listen for `Event_AmazonPrime_State_Change` event and wait up to 10 second(s) | Ensure the state change event is received with `state` as one of `PLAYING,STOPPED,SUSPENDING` |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the StateChange event | Unregister the WebSocket event listener for `StateChange` to stop receiving `StateChange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AmazonPrime.1.unregister", "params": {"event": "StateChange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
