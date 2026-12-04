## TestScript Name
RDKV_CERT_AVS_AppGateway

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [AppGateway_Configure_Valid_Params](#appgateway_configure_valid_params)
   - [AppGateway_Configure_Without_Paths](#appgateway_configure_without_paths)
   - [AppGateway_Configure_Invalid_Path](#appgateway_configure_invalid_path)
   - [AppGateway_Configure_Empty_Path](#appgateway_configure_empty_path)
   - [AppGateway_Configure_Numeric_Path](#appgateway_configure_numeric_path)
   - [AppGateway_Configure_Special_Chars_Path](#appgateway_configure_special_chars_path)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **AppGateway** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.AppGateway` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_AppGateway_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of AppGateway Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppGateway"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate AppGateway Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.AppGateway"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of AppGateway Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.AppGateway"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

## Test Cases

<a id="appgateway_configure_valid_params"></a>
### TestCase Name
AppGateway_Configure_Valid_Params

### TestCase ID
AGW_01

### TestCase Objective
Configures the gateway with a resolution path list; returns null on success. Assumes the path exists on device

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure | Invoke configure on org.rdk.AppGateway with paths: "/etc/app-gateway/resolution.base.json"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppGateway.1.configure", "params": ["/etc/app-gateway/resolution.base.json"]}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="appgateway_configure_without_paths"></a>
### TestCase Name
AppGateway_Configure_Without_Paths

### TestCase ID
AGW_02

### TestCase Objective
Configure called without the paths parameter; implementation returns bad request for empty path list

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure without paths | Invoke configure on org.rdk.AppGateway<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppGateway.1.configure"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_BAD_REQUEST` / `ERROR_GENERAL` |

---

<a id="appgateway_configure_invalid_path"></a>
### TestCase Name
AppGateway_Configure_Invalid_Path

### TestCase ID
AGW_03

### TestCase Objective
Configure with a nonexistent path; no config can be loaded so an error is returned

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure invalid path | Invoke configure on org.rdk.AppGateway with paths: "/invalid/nonexistent/path.json"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppGateway.1.configure", "params": ["/invalid/nonexistent/path.json"]}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="appgateway_configure_empty_path"></a>
### TestCase Name
AppGateway_Configure_Empty_Path

### TestCase ID
AGW_04

### TestCase Objective
Configure with an empty path string; load fails so an error is returned

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure empty path | Invoke configure on org.rdk.AppGateway with paths: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppGateway.1.configure", "params": [""]}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` / `ERROR_BAD_REQUEST` |

---

<a id="appgateway_configure_numeric_path"></a>
### TestCase Name
AppGateway_Configure_Numeric_Path

### TestCase ID
AGW_05

### TestCase Objective
Configure with a numeric path value; no config can be loaded so an error is returned

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure numeric path | Invoke configure on org.rdk.AppGateway with paths: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppGateway.1.configure", "params": ["123"]}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

---

<a id="appgateway_configure_special_chars_path"></a>
### TestCase Name
AppGateway_Configure_Special_Chars_Path

### TestCase ID
AGW_06

### TestCase Objective
Configure with special characters as path; no config can be loaded so an error is returned

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Configure special chars path | Invoke configure on org.rdk.AppGateway with paths: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.AppGateway.1.configure", "params": ["()^*!"]}' http://127.0.0.1:9998/jsonrpc` | API returns expected error: `ERROR_GENERAL` |

## Plugin Post-conditions

_No plugin-level post-conditions defined_

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
