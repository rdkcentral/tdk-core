## TestScript Name
RDKV_CERT_AVS_Telemetry

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [Telemetry_IsOptOutTelemetry](#telemetry_isoptouttelemetry)
   - [Telemetry_SetOptOutTelemetry_Valid](#telemetry_setoptouttelemetry_valid)
   - [Telemetry_LogApplicationEvent_Valid](#telemetry_logapplicationevent_valid)
   - [Telemetry_LogApplicationEvent_Empty_EventName](#telemetry_logapplicationevent_empty_eventname)
   - [Telemetry_LogApplicationEvent_Empty_EventValue](#telemetry_logapplicationevent_empty_eventvalue)
   - [Telemetry_SetReportProfileStatus_Valid](#telemetry_setreportprofilestatus_valid)
   - [Telemetry_SetReportProfileStatus_Invalid](#telemetry_setreportprofilestatus_invalid)
   - [Telemetry_SetReportProfileStatus_Empty](#telemetry_setreportprofilestatus_empty)
   - [Telemetry_SetReportProfileStatus_Numeric](#telemetry_setreportprofilestatus_numeric)
   - [Telemetry_SetReportProfileStatus_Special_Characters](#telemetry_setreportprofilestatus_special_characters)
   - [Telemetry_SetOptOutTelemetry_String_Type](#telemetry_setoptouttelemetry_string_type)
   - [Telemetry_AbortReport](#telemetry_abortreport)
   - [Telemetry_UploadReport](#telemetry_uploadreport)
   - [Telemetry_OptOut_Set_And_Get](#telemetry_optout_set_and_get)
   - [Telemetry_UploadReport_OnReportUpload_Event](#telemetry_uploadreport_onreportupload_event)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **Telemetry** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.Telemetry` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of Telemetry Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Telemetry"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate Telemetry Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Telemetry"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of Telemetry Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Telemetry"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |

### Plugin Pre-condition 2: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the onReportUpload event | Register a WebSocket event listener for `onReportUpload` to receive `onReportUpload` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.register", "params": {"event": "onReportUpload", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 2 | Subscribe to the statechange event | Register a WebSocket event listener for `statechange` to receive `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.register", "params": {"event": "statechange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="telemetry_isoptouttelemetry"></a>
### TestCase Name
Telemetry_IsOptOutTelemetry

### TestCase ID
TELEM_01

### TestCase Objective
Checks the telemetry opt-out status returns success with a boolean Opt-Out value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Is opt out telemetry | Invoke isOptOutTelemetry on org.rdk.Telemetry<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.isOptOutTelemetry"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `Opt-Out` matches the expected value |

---

<a id="telemetry_setoptouttelemetry_valid"></a>
### TestCase Name
Telemetry_SetOptOutTelemetry_Valid

### TestCase ID
TELEM_02

### TestCase Objective
Sets the telemetry opt-out status to true and restores the original value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Is opt out telemetry | Invoke isOptOutTelemetry on org.rdk.Telemetry<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.isOptOutTelemetry"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `Opt-Out` matches the expected value |
| 2 | Set opt out telemetry | Invoke setOptOutTelemetry on org.rdk.Telemetry with Opt-Out: "true"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.setOptOutTelemetry", "params": {"Opt-Out": true}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 3 | Is opt out telemetry | Invoke isOptOutTelemetry on org.rdk.Telemetry<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.isOptOutTelemetry"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `Opt-Out` is `True` |

---

<a id="telemetry_logapplicationevent_valid"></a>
### TestCase Name
Telemetry_LogApplicationEvent_Valid

### TestCase ID
TELEM_03

### TestCase Objective
Logs an application event with documented eventName and eventValue

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Log application event | Invoke logApplicationEvent on org.rdk.Telemetry with eventName: "UserLogin", eventValue: "Success"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.logApplicationEvent", "params": {"eventName": "UserLogin", "eventValue": "Success"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="telemetry_logapplicationevent_empty_eventname"></a>
### TestCase Name
Telemetry_LogApplicationEvent_Empty_EventName

### TestCase ID
TELEM_04

### TestCase Objective
Logs an application event with empty eventName; implementation returns ERROR_GENERAL

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Log application event | Invoke logApplicationEvent on org.rdk.Telemetry with eventName: "", eventValue: "Success"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.logApplicationEvent", "params": {"eventName": "", "eventValue": "Success"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="telemetry_logapplicationevent_empty_eventvalue"></a>
### TestCase Name
Telemetry_LogApplicationEvent_Empty_EventValue

### TestCase ID
TELEM_05

### TestCase Objective
Logs an application event with empty eventValue; implementation returns ERROR_GENERAL

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Log application event | Invoke logApplicationEvent on org.rdk.Telemetry with eventName: "UserLogin", eventValue: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.logApplicationEvent", "params": {"eventName": "UserLogin", "eventValue": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="telemetry_setreportprofilestatus_valid"></a>
### TestCase Name
Telemetry_SetReportProfileStatus_Valid

### TestCase ID
TELEM_06

### TestCase Objective
Sets the report profile status to the values accepted by the implementation (STARTED, COMPLETE)

### Test Steps

> **Value Loop (Step 1):** Step 1 repeats **2 times**, once for each value of `status`: `STARTED`, `COMPLETE`.

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set report profile status | *(Value loop: iterates for each `status` value: `STARTED`, `COMPLETE`)*<br>Invoke setReportProfileStatus on org.rdk.Telemetry with status: each of STARTED, COMPLETE<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.setReportProfileStatus", "params": {"status": "<STATUS_VALUE>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="telemetry_setreportprofilestatus_invalid"></a>
### TestCase Name
Telemetry_SetReportProfileStatus_Invalid

### TestCase ID
TELEM_07

### TestCase Objective
Sets an unrecognised status; only STARTED or COMPLETE is allowed

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set report profile status | Invoke setReportProfileStatus on org.rdk.Telemetry with status: "INVALID_STATUS"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.setReportProfileStatus", "params": {"status": "INVALID_STATUS"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="telemetry_setreportprofilestatus_empty"></a>
### TestCase Name
Telemetry_SetReportProfileStatus_Empty

### TestCase ID
TELEM_08

### TestCase Objective
Sets an empty status; implementation returns ERROR_GENERAL

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set report profile status | Invoke setReportProfileStatus on org.rdk.Telemetry with status: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.setReportProfileStatus", "params": {"status": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="telemetry_setreportprofilestatus_numeric"></a>
### TestCase Name
Telemetry_SetReportProfileStatus_Numeric

### TestCase ID
TELEM_09

### TestCase Objective
Sets a numeric status value; not an allowed status

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set report profile status | Invoke setReportProfileStatus on org.rdk.Telemetry with status: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.setReportProfileStatus", "params": {"status": 123}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="telemetry_setreportprofilestatus_special_characters"></a>
### TestCase Name
Telemetry_SetReportProfileStatus_Special_Characters

### TestCase ID
TELEM_10

### TestCase Objective
Sets a status with special characters; not an allowed status

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set report profile status | Invoke setReportProfileStatus on org.rdk.Telemetry with status: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.setReportProfileStatus", "params": {"status": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="telemetry_setoptouttelemetry_string_type"></a>
### TestCase Name
Telemetry_SetOptOutTelemetry_String_Type

### TestCase ID
TELEM_11

### TestCase Objective
Sets Opt-Out with a string instead of bool; request is rejected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set opt out telemetry | Invoke setOptOutTelemetry on org.rdk.Telemetry with Opt-Out: "INVALID"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.setOptOutTelemetry", "params": {"Opt-Out": "INVALID"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_INVALID_PARAMETER` / `Invalid Parameter` / `ERROR_GENERAL` |

---

<a id="telemetry_abortreport"></a>
### TestCase Name
Telemetry_AbortReport

### TestCase ID
TELEM_12

### TestCase Objective
Aborts an ongoing telemetry report upload. Without RBus support the implementation returns an error, so the result is device dependent.

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Abort report | Invoke abortReport on org.rdk.Telemetry<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.abortReport"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="telemetry_uploadreport"></a>
### TestCase Name
Telemetry_UploadReport

### TestCase ID
TELEM_13

### TestCase Objective
Uploads the telemetry report. Needs RBus and network; result is device dependent.

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Upload report | Invoke uploadReport on org.rdk.Telemetry<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.uploadReport"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="telemetry_optout_set_and_get"></a>
### TestCase Name
Telemetry_OptOut_Set_And_Get

### TestCase ID
TELEM_L2_01

### TestCase Objective
Toggles the telemetry opt-out status, verifies it with get and restores the original value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Is opt out telemetry | Invoke isOptOutTelemetry on org.rdk.Telemetry<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.isOptOutTelemetry"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `Opt-Out` matches the expected value |
| 2 | Set opt out telemetry | Invoke setOptOutTelemetry on org.rdk.Telemetry with Opt-Out: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.setOptOutTelemetry", "params": {"Opt-Out": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 3 | Is opt out telemetry | Invoke isOptOutTelemetry on org.rdk.Telemetry<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.isOptOutTelemetry"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="telemetry_uploadreport_onreportupload_event"></a>
### TestCase Name
Telemetry_UploadReport_OnReportUpload_Event

### TestCase ID
TELEM_L2_02

### TestCase Objective
Triggers uploadReport and waits for the onReportUpload event. Needs RBus, a configured T2 report and network; result is device dependent.

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Upload report | Invoke uploadReport on org.rdk.Telemetry<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.uploadReport"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Listen for event telemetry on report upload event | Listen for `Event_Telemetry_On_Report_Upload` event and wait up to 15 second(s) | Ensure the `onReportUpload` event is received with a non-empty `telemetryUploadStatus` |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the onReportUpload event | Unregister the WebSocket event listener for `onReportUpload` to stop receiving `onReportUpload` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Telemetry.1.unregister", "params": {"event": "onReportUpload", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 2 | Unsubscribe from the statechange event | Unregister the WebSocket event listener for `statechange` to stop receiving `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.unregister", "params": {"event": "statechange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
