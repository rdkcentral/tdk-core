## TestScript Name
RDKV_CERT_AVS_VictimSelector

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [VictimSelector_Evict_Valid_Params](#victimselector_evict_valid_params)
   - [VictimSelector_Evict_Invalid_Reason](#victimselector_evict_invalid_reason)
   - [VictimSelector_Evict_Empty_Reason](#victimselector_evict_empty_reason)
   - [VictimSelector_Evict_Numeric_Reason](#victimselector_evict_numeric_reason)
   - [VictimSelector_Evict_SpecialChars_Reason](#victimselector_evict_specialchars_reason)
   - [VictimSelector_Evict_Without_Reason](#victimselector_evict_without_reason)
   - [VictimSelector_Evict_Invalid_Type](#victimselector_evict_invalid_type)
   - [VictimSelector_Evict_Empty_Type](#victimselector_evict_empty_type)
   - [VictimSelector_Evict_Numeric_Type](#victimselector_evict_numeric_type)
   - [VictimSelector_Evict_SpecialChars_Type](#victimselector_evict_specialchars_type)
   - [VictimSelector_Evict_Without_Type](#victimselector_evict_without_type)
   - [VictimSelector_Evict_And_OnEvictComplete_Event](#victimselector_evict_and_onevictcomplete_event)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **VictimSelector** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.VictimSelector` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_AppManager_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of AppManager Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppManager"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate AppManager Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.AppManager"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of AppManager Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppManager"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Activate_VictimSelector_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of VictimSelector Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.VictimSelector"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate VictimSelector Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.VictimSelector"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of VictimSelector Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.VictimSelector"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 3: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the onEvictComplete event | Register a WebSocket event listener for `onEvictComplete` to receive `onEvictComplete` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.register", "params": {"event": "onEvictComplete", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="victimselector_evict_valid_params"></a>
### TestCase Name
VictimSelector_Evict_Valid_Params

### TestCase ID
VS_01

### TestCase Objective
Verify evict with reason RAM and type SOFT returns null result

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict valid params | Invoke evict on org.rdk.VictimSelector with reason: "RAM", type: "SOFT"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"reason": "RAM", "type": "SOFT"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="victimselector_evict_invalid_reason"></a>
### TestCase Name
VictimSelector_Evict_Invalid_Reason

### TestCase ID
VS_02

### TestCase Objective
Verify evict returns an error for an unrecognized reason

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict invalid reason | Invoke evict on org.rdk.VictimSelector with reason: "INVALID_REASON", type: "SOFT"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"reason": "INVALID_REASON", "type": "SOFT"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `ERROR_INVALID_SIGNATURE` / `ERROR_BAD_REQUEST` / `ERROR_UNAVAILABLE` |

---

<a id="victimselector_evict_empty_reason"></a>
### TestCase Name
VictimSelector_Evict_Empty_Reason

### TestCase ID
VS_03

### TestCase Objective
Verify evict returns an error for an empty reason

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict empty reason | Invoke evict on org.rdk.VictimSelector with reason: "", type: "SOFT"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"reason": "", "type": "SOFT"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `ERROR_INVALID_SIGNATURE` / `ERROR_BAD_REQUEST` / `ERROR_UNAVAILABLE` |

---

<a id="victimselector_evict_numeric_reason"></a>
### TestCase Name
VictimSelector_Evict_Numeric_Reason

### TestCase ID
VS_04

### TestCase Objective
Verify evict returns an error for a numeric reason

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict numeric reason | Invoke evict on org.rdk.VictimSelector with reason: 123, type: "SOFT"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"reason": 123, "type": "SOFT"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `ERROR_INVALID_SIGNATURE` / `ERROR_BAD_REQUEST` / `ERROR_UNAVAILABLE` |

---

<a id="victimselector_evict_specialchars_reason"></a>
### TestCase Name
VictimSelector_Evict_SpecialChars_Reason

### TestCase ID
VS_05

### TestCase Objective
Verify evict returns an error for a reason with special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict special chars reason | Invoke evict on org.rdk.VictimSelector with reason: "()^*!", type: "SOFT"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"reason": "()^*!", "type": "SOFT"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `ERROR_INVALID_SIGNATURE` / `ERROR_BAD_REQUEST` / `ERROR_UNAVAILABLE` |

---

<a id="victimselector_evict_without_reason"></a>
### TestCase Name
VictimSelector_Evict_Without_Reason

### TestCase ID
VS_06

### TestCase Objective
Verify evict returns an error when reason is omitted

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict without reason | Invoke evict on org.rdk.VictimSelector with type: "SOFT"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"type": "SOFT"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `ERROR_INVALID_SIGNATURE` / `ERROR_BAD_REQUEST` / `ERROR_UNAVAILABLE` |

---

<a id="victimselector_evict_invalid_type"></a>
### TestCase Name
VictimSelector_Evict_Invalid_Type

### TestCase ID
VS_07

### TestCase Objective
Verify evict returns an error for an unrecognized type

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict invalid type | Invoke evict on org.rdk.VictimSelector with reason: "RAM", type: "INVALID_TYPE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"reason": "RAM", "type": "INVALID_TYPE"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `ERROR_INVALID_SIGNATURE` / `ERROR_BAD_REQUEST` / `ERROR_UNAVAILABLE` |

---

<a id="victimselector_evict_empty_type"></a>
### TestCase Name
VictimSelector_Evict_Empty_Type

### TestCase ID
VS_08

### TestCase Objective
Verify evict returns an error for an empty type

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict empty type | Invoke evict on org.rdk.VictimSelector with reason: "RAM", type: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"reason": "RAM", "type": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `ERROR_INVALID_SIGNATURE` / `ERROR_BAD_REQUEST` / `ERROR_UNAVAILABLE` |

---

<a id="victimselector_evict_numeric_type"></a>
### TestCase Name
VictimSelector_Evict_Numeric_Type

### TestCase ID
VS_09

### TestCase Objective
Verify evict returns an error for a numeric type

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict numeric type | Invoke evict on org.rdk.VictimSelector with reason: "RAM", type: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"reason": "RAM", "type": 123}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `ERROR_INVALID_SIGNATURE` / `ERROR_BAD_REQUEST` / `ERROR_UNAVAILABLE` |

---

<a id="victimselector_evict_specialchars_type"></a>
### TestCase Name
VictimSelector_Evict_SpecialChars_Type

### TestCase ID
VS_10

### TestCase Objective
Verify evict returns an error for a type with special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict special chars type | Invoke evict on org.rdk.VictimSelector with reason: "RAM", type: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"reason": "RAM", "type": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `ERROR_INVALID_SIGNATURE` / `ERROR_BAD_REQUEST` / `ERROR_UNAVAILABLE` |

---

<a id="victimselector_evict_without_type"></a>
### TestCase Name
VictimSelector_Evict_Without_Type

### TestCase ID
VS_11

### TestCase Objective
Verify evict returns an error when type is omitted

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict without type | Invoke evict on org.rdk.VictimSelector with reason: "RAM"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"reason": "RAM"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `ERROR_INVALID_SIGNATURE` / `ERROR_BAD_REQUEST` / `ERROR_UNAVAILABLE` |

---

<a id="victimselector_evict_and_onevictcomplete_event"></a>
### TestCase Name
VictimSelector_Evict_And_OnEvictComplete_Event

### TestCase ID
VS_L2_01

### TestCase Objective
Verify evict completes and onEvictComplete is received with errorCode NONE or NO_CANDIDATE_FOUND. Manual follow-up: the evicted outcome depends on running apps on the device.

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Evict valid params | Invoke evict on org.rdk.VictimSelector with reason: "RAM", type: "SOFT"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.evict", "params": {"reason": "RAM", "type": "SOFT"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Listen for evict complete event | Listen for `Event_On_Evict_Complete` event and wait up to 5 second(s) | Ensure the `onEvictComplete` event is received with an `evicted` field and `errorCode` as one of `NONE` / `NO_CANDIDATE_FOUND` |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the onEvictComplete event | Unregister the WebSocket event listener for `onEvictComplete` to stop receiving `onEvictComplete` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.VictimSelector.1.unregister", "params": {"event": "onEvictComplete", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
