## TestScript Name
RDKV_CERT_AVS_ResourceMonitor

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [ResourceMonitor_Get_Flash_Space](#resourcemonitor_get_flash_space)
   - [ResourceMonitor_Get_Mem_Info](#resourcemonitor_get_mem_info)
   - [ResourceMonitor_Get_Stats](#resourcemonitor_get_stats)
   - [ResourceMonitor_Get_Swap_Used](#resourcemonitor_get_swap_used)
   - [ResourceMonitor_Get_Psi_Metrics_Valid_Params](#resourcemonitor_get_psi_metrics_valid_params)
   - [ResourceMonitor_Get_Psi_Metrics_Invalid_Metric](#resourcemonitor_get_psi_metrics_invalid_metric)
   - [ResourceMonitor_Get_Psi_Metrics_Special_Characters](#resourcemonitor_get_psi_metrics_special_characters)
   - [ResourceMonitor_Reconcile_Valid_Params](#resourcemonitor_reconcile_valid_params)
   - [ResourceMonitor_Reconcile_Without_Params](#resourcemonitor_reconcile_without_params)
   - [ResourceMonitor_Set_Config_Valid_Params](#resourcemonitor_set_config_valid_params)
   - [ResourceMonitor_Set_Config_Invalid_Json](#resourcemonitor_set_config_invalid_json)
   - [ResourceMonitor_Set_Config_Special_Characters](#resourcemonitor_set_config_special_characters)
   - [ResourceMonitor_Set_Config_Without_Params](#resourcemonitor_set_config_without_params)
   - [ResourceMonitor_Reconcile_With_Event](#resourcemonitor_reconcile_with_event)
   - [ResourceMonitor_Stats_Consistency](#resourcemonitor_stats_consistency)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **ResourceMonitor** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.ResourceMonitor` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_ResourceMonitor_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of ResourceMonitor Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.ResourceMonitor"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate ResourceMonitor Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.ResourceMonitor"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of ResourceMonitor Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.ResourceMonitor"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the onReconciliationComplete event | Register a WebSocket event listener for `onReconciliationComplete` to receive `onReconciliationComplete` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.register", "params": {"event": "onReconciliationComplete", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="resourcemonitor_get_flash_space"></a>
### TestCase Name
ResourceMonitor_Get_Flash_Space

### TestCase ID
RMON_01

### TestCase Objective
Verify getFlashSpace returns total, used and available

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get flash space | Invoke getFlashSpace on org.rdk.ResourceMonitor<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.getFlashSpace"}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds and the response contains the fields `total`, `used`, `available` |

---

<a id="resourcemonitor_get_mem_info"></a>
### TestCase Name
ResourceMonitor_Get_Mem_Info

### TestCase ID
RMON_02

### TestCase Objective
Verify getMemInfo returns memAvailable, swapFree and swapTotal

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get mem info | Invoke getMemInfo on org.rdk.ResourceMonitor<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.getMemInfo"}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds and the response contains the fields `memAvailable`, `swapFree`, `swapTotal` |

---

<a id="resourcemonitor_get_stats"></a>
### TestCase Name
ResourceMonitor_Get_Stats

### TestCase ID
RMON_03

### TestCase Objective
Verify getStats returns the resource statistics

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get stats | Invoke getStats on org.rdk.ResourceMonitor<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.getStats"}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds and the response contains the fields `stats` |

---

<a id="resourcemonitor_get_swap_used"></a>
### TestCase Name
ResourceMonitor_Get_Swap_Used

### TestCase ID
RMON_04

### TestCase Objective
Verify getSwapUsed returns swapUsed and memUsedTotal

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get swap used | Invoke getSwapUsed on org.rdk.ResourceMonitor<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.getSwapUsed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds and the response contains the fields `swapUsed`, `memUsedTotal` |

---

<a id="resourcemonitor_get_psi_metrics_valid_params"></a>
### TestCase Name
ResourceMonitor_Get_Psi_Metrics_Valid_Params

### TestCase ID
RMON_05

### TestCase Objective
Verify getPsiMetrics with the documented example metric selector (valid selectors are not enumerated in the documentation)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get psi metrics | Invoke getPsiMetrics on org.rdk.ResourceMonitor with metric: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.getPsiMetrics", "params": {"metric": ""}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds and the response contains the fields `value`, `total` |

---

<a id="resourcemonitor_get_psi_metrics_invalid_metric"></a>
### TestCase Name
ResourceMonitor_Get_Psi_Metrics_Invalid_Metric

### TestCase ID
RMON_06

### TestCase Objective
Verify getPsiMetrics rejects an unrecognised metric selector

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get psi metrics | Invoke getPsiMetrics on org.rdk.ResourceMonitor with metric: "INVALID_METRIC"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.getPsiMetrics", "params": {"metric": "INVALID_METRIC"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message: `Invalid metric selector.` |

---

<a id="resourcemonitor_get_psi_metrics_special_characters"></a>
### TestCase Name
ResourceMonitor_Get_Psi_Metrics_Special_Characters

### TestCase ID
RMON_07

### TestCase Objective
Verify getPsiMetrics rejects a metric selector with special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get psi metrics | Invoke getPsiMetrics on org.rdk.ResourceMonitor with metric: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.getPsiMetrics", "params": {"metric": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message: `Invalid metric selector.` |

---

<a id="resourcemonitor_reconcile_valid_params"></a>
### TestCase Name
ResourceMonitor_Reconcile_Valid_Params

### TestCase ID
RMON_08

### TestCase Objective
Verify reconcile with appId, ramTargetMB and allowTerminate=false (no application is terminated)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Reconcile | Invoke reconcile on org.rdk.ResourceMonitor with appId: "TDKTestApp", ramTargetMB: 1, allowTerminate: "false"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.reconcile", "params": {"appId": "TDKTestApp", "ramTargetMB": 1, "allowTerminate": false}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with `success` as true |

---

<a id="resourcemonitor_reconcile_without_params"></a>
### TestCase Name
ResourceMonitor_Reconcile_Without_Params

### TestCase ID
RMON_09

### TestCase Objective
Verify reconcile fails when no parameters are passed

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Reconcile without params | Invoke reconcile on org.rdk.ResourceMonitor<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.reconcile"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error response |

---

<a id="resourcemonitor_set_config_valid_params"></a>
### TestCase Name
ResourceMonitor_Set_Config_Valid_Params

### TestCase ID
RMON_10

### TestCase Objective
Verify setConfig with an empty JSON object configuration (may be rejected with an illegal-state error when the plugin is already initialised)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set config | Invoke setConfig on org.rdk.ResourceMonitor with config: "{}"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.setConfig", "params": {"config": "{}"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with `success` as true |

---

<a id="resourcemonitor_set_config_invalid_json"></a>
### TestCase Name
ResourceMonitor_Set_Config_Invalid_Json

### TestCase ID
RMON_11

### TestCase Objective
Verify setConfig rejects a configuration string that is not valid JSON

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set config | Invoke setConfig on org.rdk.ResourceMonitor with config: "INVALID_CONFIG"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.setConfig", "params": {"config": "INVALID_CONFIG"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message: `Invalid JSON configuration.,Configuration change attempted after initialization.` |

---

<a id="resourcemonitor_set_config_special_characters"></a>
### TestCase Name
ResourceMonitor_Set_Config_Special_Characters

### TestCase ID
RMON_12

### TestCase Objective
Verify setConfig rejects a configuration made of special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set config | Invoke setConfig on org.rdk.ResourceMonitor with config: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.setConfig", "params": {"config": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error message: `Invalid JSON configuration.,Configuration change attempted after initialization.` |

---

<a id="resourcemonitor_set_config_without_params"></a>
### TestCase Name
ResourceMonitor_Set_Config_Without_Params

### TestCase ID
RMON_13

### TestCase Objective
Verify setConfig fails when the config parameter is omitted

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set config | Invoke setConfig on org.rdk.ResourceMonitor<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.setConfig"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error response |

---

<a id="resourcemonitor_reconcile_with_event"></a>
### TestCase Name
ResourceMonitor_Reconcile_With_Event

### TestCase ID
RMON_L2_01

### TestCase Objective
Verify reconcile completes and onReconciliationComplete is received with the same appId

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Reconcile | Invoke reconcile on org.rdk.ResourceMonitor with appId: "TDKTestApp", ramTargetMB: 1, allowTerminate: "false"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.reconcile", "params": {"appId": "TDKTestApp", "ramTargetMB": 1, "allowTerminate": false}}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds with `success` as true |
| 2 | Listen for reconciliation complete event | Listen for `Event_On_Reconciliation_Complete` event and wait up to 5 second(s) | Ensure the `onReconciliationComplete` event is received with `appId` `TDKTestApp` and a boolean `targetRamAchieved` |

---

<a id="resourcemonitor_stats_consistency"></a>
### TestCase Name
ResourceMonitor_Stats_Consistency

### TestCase ID
RMON_L2_02

### TestCase Objective
Verify getStats and getFlashSpace both succeed back to back

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get stats | Invoke getStats on org.rdk.ResourceMonitor<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.getStats"}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds and the response contains the fields `stats` |
| 2 | Get flash space | Invoke getFlashSpace on org.rdk.ResourceMonitor<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.getFlashSpace"}' http://127.0.0.1:9998/jsonrpc` | Verify that the API call succeeds and the response contains the fields `total`, `used`, `available` |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the onReconciliationComplete event | Unregister the WebSocket event listener for `onReconciliationComplete` to stop receiving `onReconciliationComplete` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.ResourceMonitor.1.unregister", "params": {"event": "onReconciliationComplete", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
