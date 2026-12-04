## TestScript Name
RDKV_CERT_AVS_AppActions

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [AppActions_Action_Start_Valid_Params](#appactions_action_start_valid_params)
   - [AppActions_Action_Start_Without_Optional_HandlerAppId](#appactions_action_start_without_optional_handlerappid)
   - [AppActions_Action_Start_Without_Initiator](#appactions_action_start_without_initiator)
   - [AppActions_Action_Start_Without_Intent](#appactions_action_start_without_intent)
   - [AppActions_Action_Start_Numeric_Initiator](#appactions_action_start_numeric_initiator)
   - [AppActions_Action_Start_Event_Validation](#appactions_action_start_event_validation)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **AppActions** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.AppActions` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_AppActions_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of AppActions Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppActions"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate AppActions Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.AppActions"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of AppActions Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppActions"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the onActionStartRequest event | Register a WebSocket event listener for `onActionStartRequest` to receive `onActionStartRequest` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppActions.1.register", "params": {"event": "onActionStartRequest", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="appactions_action_start_valid_params"></a>
### TestCase Name
AppActions_Action_Start_Valid_Params

### TestCase ID
AA_01

### TestCase Objective
Starts an action with all documented parameters; returns null on success

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Action start | Invoke actionStart on org.rdk.AppActions with initiator: "com.test.initiator", intent: "launch", handlerAppId: "com.test.handler"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppActions.1.actionStart", "params": {"initiator": "com.test.initiator", "intent": "launch", "handlerAppId": "com.test.handler"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="appactions_action_start_without_optional_handlerappid"></a>
### TestCase Name
AppActions_Action_Start_Without_Optional_HandlerAppId

### TestCase ID
AA_02

### TestCase Objective
Starts an action without the optional handlerAppId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Action start | Invoke actionStart on org.rdk.AppActions with initiator: "com.test.initiator", intent: "launch"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppActions.1.actionStart", "params": {"initiator": "com.test.initiator", "intent": "launch"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="appactions_action_start_without_initiator"></a>
### TestCase Name
AppActions_Action_Start_Without_Initiator

### TestCase ID
AA_03

### TestCase Objective
Starts an action without the required initiator

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Action start | Invoke actionStart on org.rdk.AppActions with intent: "launch", handlerAppId: "com.test.handler"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppActions.1.actionStart", "params": {"intent": "launch", "handlerAppId": "com.test.handler"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="appactions_action_start_without_intent"></a>
### TestCase Name
AppActions_Action_Start_Without_Intent

### TestCase ID
AA_04

### TestCase Objective
Starts an action without the required intent

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Action start | Invoke actionStart on org.rdk.AppActions with initiator: "com.test.initiator", handlerAppId: "com.test.handler"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppActions.1.actionStart", "params": {"initiator": "com.test.initiator", "handlerAppId": "com.test.handler"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="appactions_action_start_numeric_initiator"></a>
### TestCase Name
AppActions_Action_Start_Numeric_Initiator

### TestCase ID
AA_05

### TestCase Objective
Starts an action with a numeric initiator where a string is expected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Action start | Invoke actionStart on org.rdk.AppActions with initiator: 123, intent: "launch", handlerAppId: "com.test.handler"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppActions.1.actionStart", "params": {"initiator": 123, "intent": "launch", "handlerAppId": "com.test.handler"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="appactions_action_start_event_validation"></a>
### TestCase Name
AppActions_Action_Start_Event_Validation

### TestCase ID
AA_L2_01

### TestCase Objective
Starts an action and validates the onActionStartRequest event carries the intent

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Action start | Invoke actionStart on org.rdk.AppActions with initiator: "com.test.initiator", intent: "launch", handlerAppId: "com.test.handler"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppActions.1.actionStart", "params": {"initiator": "com.test.initiator", "intent": "launch", "handlerAppId": "com.test.handler"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 2 | Listen for action start request event | Listen for `Event_On_Action_Start_Request` event and wait up to 5 second(s) | Ensure the `onActionStartRequest` event is received with `intent` as `launch` |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the onActionStartRequest event | Unregister the WebSocket event listener for `onActionStartRequest` to stop receiving `onActionStartRequest` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppActions.1.unregister", "params": {"event": "onActionStartRequest", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
