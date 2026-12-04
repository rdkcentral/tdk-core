## TestScript Name
RDKV_CERT_AVS_Netflix

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [Netflix_Get_Esn](#netflix_get_esn)
   - [Netflix_Factory_Reset](#netflix_factory_reset)
   - [Netflix_System_Command_Valid_Params](#netflix_system_command_valid_params)
   - [Netflix_System_Command_Empty_Command](#netflix_system_command_empty_command)
   - [Netflix_System_Command_Numeric_Command](#netflix_system_command_numeric_command)
   - [Netflix_System_Command_Without_Command](#netflix_system_command_without_command)
   - [Netflix_Set_Visibility_Loop](#netflix_set_visibility_loop)
   - [Netflix_Voice_Command_Valid_Params](#netflix_voice_command_valid_params)
   - [Netflix_Voice_Command_Without_Command](#netflix_voice_command_without_command)
   - [Netflix_Visibility_Change_Event](#netflix_visibility_change_event)
   - [Netflix_Playback_Change_Event](#netflix_playback_change_event)
   - [Netflix_State_Change_Event](#netflix_state_change_event)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **Netflix** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.Netflix` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Netflix_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of Netflix Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Netflix"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate Netflix Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Netflix"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of Netflix Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Netflix"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the visibilitychange event | Register a WebSocket event listener for `visibilitychange` to receive `visibilitychange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.register", "params": {"event": "visibilitychange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 2 | Subscribe to the playbackchange event | Register a WebSocket event listener for `playbackchange` to receive `playbackchange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.register", "params": {"event": "playbackchange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 3 | Subscribe to the statechange event | Register a WebSocket event listener for `statechange` to receive `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.register", "params": {"event": "statechange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="netflix_get_esn"></a>
### TestCase Name
Netflix_Get_Esn

### TestCase ID
NF_01

### TestCase Objective
Gets the ESN value; must be a non-empty string

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get esn | Invoke esn on org.rdk.Netflix<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.esn"}' http://127.0.0.1:9998/jsonrpc` | Ensure the `esn` value is returned as a non-empty string |

---

<a id="netflix_factory_reset"></a>
### TestCase Name
Netflix_Factory_Reset

### TestCase ID
NF_02

### TestCase Objective
Performs Netflix factory reset; returns null on success

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Factory reset | Invoke factoryreset on org.rdk.Netflix<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.factoryreset"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result or `success` as `true` |

---

<a id="netflix_system_command_valid_params"></a>
### TestCase Name
Netflix_System_Command_Valid_Params

### TestCase ID
NF_03

### TestCase Objective
Executes the documented system command 'config'

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | System command | Invoke systemcommand on org.rdk.Netflix with command: "config"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.systemcommand", "params": {"command": "config"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result or `success` as `true` |

---

<a id="netflix_system_command_empty_command"></a>
### TestCase Name
Netflix_System_Command_Empty_Command

### TestCase ID
NF_04

### TestCase Objective
Executes system command with empty command

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | System command empty | Invoke systemcommand on org.rdk.Netflix with command: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.systemcommand", "params": {"command": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_UNKNOWN_KEY` / `unknown` / `invalid` |

---

<a id="netflix_system_command_numeric_command"></a>
### TestCase Name
Netflix_System_Command_Numeric_Command

### TestCase ID
NF_05

### TestCase Objective
Executes system command with numeric value instead of string

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | System command numeric | Invoke systemcommand on org.rdk.Netflix with command: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.systemcommand", "params": {"command": 123}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `invalid` / `ERROR_UNKNOWN_KEY` |

---

<a id="netflix_system_command_without_command"></a>
### TestCase Name
Netflix_System_Command_Without_Command

### TestCase ID
NF_06

### TestCase Objective
Executes system command without the command parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | System command without param | Invoke systemcommand on org.rdk.Netflix<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.systemcommand"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_UNKNOWN_KEY` / `unknown` / `invalid` |

---

<a id="netflix_set_visibility_loop"></a>
### TestCase Name
Netflix_Set_Visibility_Loop

### TestCase ID
NF_07

### TestCase Objective
Sets visibility to each documented value: visible, hidden

### Test Steps

> **Value Loop (Step 1):** Step 1 repeats **2 times**, once for each value of `visibility`: `hidden`, `visible`.

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set visibility | *(Value loop: iterates for each `visibility` value: `hidden`, `visible`)*<br>Invoke visibility on org.rdk.Netflix with visibility: each of hidden, visible<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.visibility", "params": "<VISIBILITY_VALUE>"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result or `success` as `true` |

---

<a id="netflix_voice_command_valid_params"></a>
### TestCase Name
Netflix_Voice_Command_Valid_Params

### TestCase ID
NF_08

### TestCase Objective
Executes the documented voice command with structured utterance

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Voice command | Invoke voicecommand on org.rdk.Netflix with assistant: "XFINITY", lang: "en-US", micType: "NEAR_FIELD", timeout: 15000, command: "search", intents: "search", resourceType: "Query", resourceValue: "Comedy Movies", utterancetext: "Find Comedy Movies"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.voicecommand", "params": {"assistant": "XFINITY", "lang": "en-US", "micType": "NEAR_FIELD", "timeout": 15000, "utterancetext": "Find Comedy Movies", "utteranceStructured": {"command": "search", "intents": ["search"], "resources": [{"type": "Query", "value": "Comedy Movies"}]}}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result or `success` as `true` |

---

<a id="netflix_voice_command_without_command"></a>
### TestCase Name
Netflix_Voice_Command_Without_Command

### TestCase ID
NF_09

### TestCase Objective
Executes voice command without any parameters; command is not set

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Voice command without params | Invoke voicecommand on org.rdk.Netflix<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.voicecommand"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_UNKNOWN_KEY` / `unknown` / `invalid` |

---

<a id="netflix_visibility_change_event"></a>
### TestCase Name
Netflix_Visibility_Change_Event

### TestCase ID
NF_L2_01

### TestCase Objective
Sets visibility to hidden and validates visibilitychange event (hidden=true)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set visibility hidden | Invoke visibility on org.rdk.Netflix with visibility: "hidden"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.visibility", "params": "hidden"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result or `success` as `true` |
| 2 | Listen for event netflix visibility change event | Listen for `Event_Netflix_Visibility_Change` event and wait up to 5 second(s) | Ensure the `visibilityChange` event is received with `hidden` as `true` |
| 3 | Set visibility visible | Invoke visibility on org.rdk.Netflix with visibility: "visible"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.visibility", "params": "visible"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result or `success` as `true` |

---

<a id="netflix_playback_change_event"></a>
### TestCase Name
Netflix_Playback_Change_Event

### TestCase ID
NF_L2_02

### TestCase Objective
Waits for playbackchange event; requires Netflix playback to be started/stopped on the device (manual trigger)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for event netflix playback change event | Listen for `Event_Netflix_Playback_Change` event and wait up to 30 second(s) | Ensure the `playbackChange` event is received with `playing` as one of `true,false` |

---

<a id="netflix_state_change_event"></a>
### TestCase Name
Netflix_State_Change_Event

### TestCase ID
NF_L2_03

### TestCase Objective
Waits for statechange event; requires Netflix to be suspended/resumed on the device (manual trigger)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Listen for event netflix state change event | Listen for `Event_Netflix_State_Change` event and wait up to 30 second(s) | Ensure the `stateChange` event is received with `suspended` as one of `true,false` |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the visibilitychange event | Unregister the WebSocket event listener for `visibilitychange` to stop receiving `visibilitychange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.unregister", "params": {"event": "visibilitychange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 2 | Unsubscribe from the playbackchange event | Unregister the WebSocket event listener for `playbackchange` to stop receiving `playbackchange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.unregister", "params": {"event": "playbackchange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 3 | Unsubscribe from the statechange event | Unregister the WebSocket event listener for `statechange` to stop receiving `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Netflix.1.unregister", "params": {"event": "statechange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
