## TestScript Name
RDKV_CERT_AVS_Analytics

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [Analytics_Send_Event_Valid_Params](#analytics_send_event_valid_params)
   - [Analytics_Send_Event_Empty_EventName](#analytics_send_event_empty_eventname)
   - [Analytics_Send_Event_Without_EventName](#analytics_send_event_without_eventname)
   - [Analytics_Send_Event_Empty_EventSource](#analytics_send_event_empty_eventsource)
   - [Analytics_Send_Event_Without_EventSource](#analytics_send_event_without_eventsource)
   - [Analytics_Send_Event_Empty_EventSourceVersion](#analytics_send_event_empty_eventsourceversion)
   - [Analytics_Send_Event_Without_EventSourceVersion](#analytics_send_event_without_eventsourceversion)
   - [Analytics_Send_Event_Empty_EventPayload](#analytics_send_event_empty_eventpayload)
   - [Analytics_Send_Event_Without_EventPayload](#analytics_send_event_without_eventpayload)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **Analytics** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.Analytics` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Analytics_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of Analytics Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Analytics"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate Analytics Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Analytics"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of Analytics Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Analytics"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

## Test Cases

<a id="analytics_send_event_valid_params"></a>
### TestCase Name
Analytics_Send_Event_Valid_Params

### TestCase ID
ANA_01

### TestCase Objective
Sends an analytics event with all documented parameters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send event | Invoke sendEvent on org.rdk.Analytics with eventName: "playback_started", eventVersion: "1.0.0", eventSource: "player_component", eventSourceVersion: "2.1.0", cetList: "CET_01,CET_02", epochTimestamp: 1719824400, uptimeTimestamp: 3600, appId: "com.comcast.xr11", eventPayload: "{"bitrate":5000,"codec":"h264"}", additionalContext: "networkType=ethernet"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Analytics.1.sendEvent", "params": {"eventName": "playback_started", "eventVersion": "1.0.0", "eventSource": "player_component", "eventSourceVersion": "2.1.0", "cetList": ["CET_01", "CET_02"], "epochTimestamp": 1719824400, "uptimeTimestamp": 3600, "appId": "com.comcast.xr11", "eventPayload": "{\"bitrate\":5000,\"codec\":\"h264\"}", "additionalContext": "networkType=ethernet"}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="analytics_send_event_empty_eventname"></a>
### TestCase Name
Analytics_Send_Event_Empty_EventName

### TestCase ID
ANA_02

### TestCase Objective
Sends an event with empty eventName; implementation returns ERROR_GENERAL

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send event | Invoke sendEvent on org.rdk.Analytics with eventName: "", eventVersion: "1.0.0", eventSource: "player_component", eventSourceVersion: "2.1.0", cetList: "CET_01", epochTimestamp: 1719824400, uptimeTimestamp: 3600, appId: "com.comcast.xr11", eventPayload: "payload", additionalContext: "ctx"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Analytics.1.sendEvent", "params": {"eventName": "", "eventVersion": "1.0.0", "eventSource": "player_component", "eventSourceVersion": "2.1.0", "cetList": ["CET_01"], "epochTimestamp": 1719824400, "uptimeTimestamp": 3600, "appId": "com.comcast.xr11", "eventPayload": "payload", "additionalContext": "ctx"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="analytics_send_event_without_eventname"></a>
### TestCase Name
Analytics_Send_Event_Without_EventName

### TestCase ID
ANA_03

### TestCase Objective
Sends an event without eventName

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send event | Invoke sendEvent on org.rdk.Analytics with eventVersion: "1.0.0", eventSource: "player_component", eventSourceVersion: "2.1.0", cetList: "CET_01", epochTimestamp: 1719824400, uptimeTimestamp: 3600, appId: "com.comcast.xr11", eventPayload: "payload", additionalContext: "ctx"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Analytics.1.sendEvent", "params": {"eventVersion": "1.0.0", "eventSource": "player_component", "eventSourceVersion": "2.1.0", "cetList": ["CET_01"], "epochTimestamp": 1719824400, "uptimeTimestamp": 3600, "appId": "com.comcast.xr11", "eventPayload": "payload", "additionalContext": "ctx"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="analytics_send_event_empty_eventsource"></a>
### TestCase Name
Analytics_Send_Event_Empty_EventSource

### TestCase ID
ANA_04

### TestCase Objective
Sends an event with empty eventSource

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send event | Invoke sendEvent on org.rdk.Analytics with eventName: "playback_started", eventVersion: "1.0.0", eventSource: "", eventSourceVersion: "2.1.0", cetList: "CET_01", epochTimestamp: 1719824400, uptimeTimestamp: 3600, appId: "com.comcast.xr11", eventPayload: "payload", additionalContext: "ctx"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Analytics.1.sendEvent", "params": {"eventName": "playback_started", "eventVersion": "1.0.0", "eventSource": "", "eventSourceVersion": "2.1.0", "cetList": ["CET_01"], "epochTimestamp": 1719824400, "uptimeTimestamp": 3600, "appId": "com.comcast.xr11", "eventPayload": "payload", "additionalContext": "ctx"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="analytics_send_event_without_eventsource"></a>
### TestCase Name
Analytics_Send_Event_Without_EventSource

### TestCase ID
ANA_05

### TestCase Objective
Sends an event without eventSource

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send event | Invoke sendEvent on org.rdk.Analytics with eventName: "playback_started", eventVersion: "1.0.0", eventSourceVersion: "2.1.0", cetList: "CET_01", epochTimestamp: 1719824400, uptimeTimestamp: 3600, appId: "com.comcast.xr11", eventPayload: "payload", additionalContext: "ctx"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Analytics.1.sendEvent", "params": {"eventName": "playback_started", "eventVersion": "1.0.0", "eventSourceVersion": "2.1.0", "cetList": ["CET_01"], "epochTimestamp": 1719824400, "uptimeTimestamp": 3600, "appId": "com.comcast.xr11", "eventPayload": "payload", "additionalContext": "ctx"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="analytics_send_event_empty_eventsourceversion"></a>
### TestCase Name
Analytics_Send_Event_Empty_EventSourceVersion

### TestCase ID
ANA_06

### TestCase Objective
Sends an event with empty eventSourceVersion

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send event | Invoke sendEvent on org.rdk.Analytics with eventName: "playback_started", eventVersion: "1.0.0", eventSource: "player_component", eventSourceVersion: "", cetList: "CET_01", epochTimestamp: 1719824400, uptimeTimestamp: 3600, appId: "com.comcast.xr11", eventPayload: "payload", additionalContext: "ctx"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Analytics.1.sendEvent", "params": {"eventName": "playback_started", "eventVersion": "1.0.0", "eventSource": "player_component", "eventSourceVersion": "", "cetList": ["CET_01"], "epochTimestamp": 1719824400, "uptimeTimestamp": 3600, "appId": "com.comcast.xr11", "eventPayload": "payload", "additionalContext": "ctx"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="analytics_send_event_without_eventsourceversion"></a>
### TestCase Name
Analytics_Send_Event_Without_EventSourceVersion

### TestCase ID
ANA_07

### TestCase Objective
Sends an event without eventSourceVersion

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send event | Invoke sendEvent on org.rdk.Analytics with eventName: "playback_started", eventVersion: "1.0.0", eventSource: "player_component", cetList: "CET_01", epochTimestamp: 1719824400, uptimeTimestamp: 3600, appId: "com.comcast.xr11", eventPayload: "payload", additionalContext: "ctx"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Analytics.1.sendEvent", "params": {"eventName": "playback_started", "eventVersion": "1.0.0", "eventSource": "player_component", "cetList": ["CET_01"], "epochTimestamp": 1719824400, "uptimeTimestamp": 3600, "appId": "com.comcast.xr11", "eventPayload": "payload", "additionalContext": "ctx"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="analytics_send_event_empty_eventpayload"></a>
### TestCase Name
Analytics_Send_Event_Empty_EventPayload

### TestCase ID
ANA_08

### TestCase Objective
Sends an event with empty eventPayload

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send event | Invoke sendEvent on org.rdk.Analytics with eventName: "playback_started", eventVersion: "1.0.0", eventSource: "player_component", eventSourceVersion: "2.1.0", cetList: "CET_01", epochTimestamp: 1719824400, uptimeTimestamp: 3600, appId: "com.comcast.xr11", eventPayload: "", additionalContext: "ctx"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Analytics.1.sendEvent", "params": {"eventName": "playback_started", "eventVersion": "1.0.0", "eventSource": "player_component", "eventSourceVersion": "2.1.0", "cetList": ["CET_01"], "epochTimestamp": 1719824400, "uptimeTimestamp": 3600, "appId": "com.comcast.xr11", "eventPayload": "", "additionalContext": "ctx"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="analytics_send_event_without_eventpayload"></a>
### TestCase Name
Analytics_Send_Event_Without_EventPayload

### TestCase ID
ANA_09

### TestCase Objective
Sends an event without eventPayload

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Send event | Invoke sendEvent on org.rdk.Analytics with eventName: "playback_started", eventVersion: "1.0.0", eventSource: "player_component", eventSourceVersion: "2.1.0", cetList: "CET_01", epochTimestamp: 1719824400, uptimeTimestamp: 3600, appId: "com.comcast.xr11", additionalContext: "ctx"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Analytics.1.sendEvent", "params": {"eventName": "playback_started", "eventVersion": "1.0.0", "eventSource": "player_component", "eventSourceVersion": "2.1.0", "cetList": ["CET_01"], "epochTimestamp": 1719824400, "uptimeTimestamp": 3600, "appId": "com.comcast.xr11", "additionalContext": "ctx"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

## Plugin Post-conditions

_No plugin-level post-conditions defined_

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
