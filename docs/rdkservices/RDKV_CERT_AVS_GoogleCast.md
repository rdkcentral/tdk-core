## TestScript Name
RDKV_CERT_AVS_GoogleCast

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [GoogleCast_Get_Cast_Status](#googlecast_get_cast_status)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **GoogleCast** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.GoogleCast` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of GoogleCast Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.GoogleCast"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate GoogleCast Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.GoogleCast"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of GoogleCast Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.GoogleCast"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

## Test Cases

<a id="googlecast_get_cast_status"></a>
### TestCase Name
GoogleCast_Get_Cast_Status

### TestCase ID
GC_01

### TestCase Objective
Gets the cast shell status and verifies castState is a documented value and castBuildNumber is a string

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get cast status | Invoke getCastStatus on org.rdk.GoogleCast<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.GoogleCast.1.getCastStatus"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `castBuildNumber` is returned with `castState` one of `UNKNOWN` / `STARTING` / `NOT_SETUP` / `OFFLINE` / `FORCED_UPDATE` / `SUSPENDED` / `READY_TO_CAST` |

## Plugin Post-conditions

_No plugin-level post-conditions defined_

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
