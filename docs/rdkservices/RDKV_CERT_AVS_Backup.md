## TestScript Name
RDKV_CERT_AVS_Backup

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [Backup_Backup_Settings_Valid_Params](#backup_backup_settings_valid_params)
   - [Backup_Backup_Settings_Invalid_Scenario](#backup_backup_settings_invalid_scenario)
   - [Backup_Backup_Settings_Empty_Scenario](#backup_backup_settings_empty_scenario)
   - [Backup_Backup_Settings_Numeric_Scenario](#backup_backup_settings_numeric_scenario)
   - [Backup_Backup_Settings_Special_Chars_Scenario](#backup_backup_settings_special_chars_scenario)
   - [Backup_Backup_Settings_Without_Scenario](#backup_backup_settings_without_scenario)
   - [Backup_Delete_Backup_Valid_Params](#backup_delete_backup_valid_params)
   - [Backup_Delete_Backup_Invalid_Scenario](#backup_delete_backup_invalid_scenario)
   - [Backup_Delete_Backup_Empty_Scenario](#backup_delete_backup_empty_scenario)
   - [Backup_Delete_Backup_Numeric_Scenario](#backup_delete_backup_numeric_scenario)
   - [Backup_Delete_Backup_Special_Chars_Scenario](#backup_delete_backup_special_chars_scenario)
   - [Backup_Delete_Backup_Without_Scenario](#backup_delete_backup_without_scenario)
   - [Backup_Restore_Settings_Valid_Params](#backup_restore_settings_valid_params)
   - [Backup_Restore_Settings_Invalid_Scenario](#backup_restore_settings_invalid_scenario)
   - [Backup_Restore_Settings_Empty_Scenario](#backup_restore_settings_empty_scenario)
   - [Backup_Restore_Settings_Numeric_Scenario](#backup_restore_settings_numeric_scenario)
   - [Backup_Restore_Settings_Special_Chars_Scenario](#backup_restore_settings_special_chars_scenario)
   - [Backup_Restore_Settings_Without_Scenario](#backup_restore_settings_without_scenario)
   - [Backup_Backup_Restore_Delete_Lifecycle](#backup_backup_restore_delete_lifecycle)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **Backup** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.Backup` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of Backup Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Backup"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate Backup Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Backup"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of Backup Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Backup"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

## Test Cases

<a id="backup_backup_settings_valid_params"></a>
### TestCase Name
Backup_Backup_Settings_Valid_Params

### TestCase ID
BAK_01

### TestCase Objective
Backs up settings with the documented context

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Backup settings | Invoke backupSettings on org.rdk.Backup with scenario: "HOSPITALITY_RESET", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.backupSettings", "params": {"context": {"scenario": "HOSPITALITY_RESET", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |

---

<a id="backup_backup_settings_invalid_scenario"></a>
### TestCase Name
Backup_Backup_Settings_Invalid_Scenario

### TestCase ID
BAK_02

### TestCase Objective
Backs up settings with an unrecognized scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Backup settings | Invoke backupSettings on org.rdk.Backup with scenario: "INVALID_SCENARIO", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.backupSettings", "params": {"context": {"scenario": "INVALID_SCENARIO", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_backup_settings_empty_scenario"></a>
### TestCase Name
Backup_Backup_Settings_Empty_Scenario

### TestCase ID
BAK_03

### TestCase Objective
Backs up settings with an empty scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Backup settings | Invoke backupSettings on org.rdk.Backup with scenario: "", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.backupSettings", "params": {"context": {"scenario": "", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_backup_settings_numeric_scenario"></a>
### TestCase Name
Backup_Backup_Settings_Numeric_Scenario

### TestCase ID
BAK_04

### TestCase Objective
Backs up settings with a numeric scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Backup settings | Invoke backupSettings on org.rdk.Backup with scenario: 123, variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.backupSettings", "params": {"context": {"scenario": 123, "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_backup_settings_special_chars_scenario"></a>
### TestCase Name
Backup_Backup_Settings_Special_Chars_Scenario

### TestCase ID
BAK_05

### TestCase Objective
Backs up settings with special characters as scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Backup settings | Invoke backupSettings on org.rdk.Backup with scenario: "()^*!", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.backupSettings", "params": {"context": {"scenario": "()^*!", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_backup_settings_without_scenario"></a>
### TestCase Name
Backup_Backup_Settings_Without_Scenario

### TestCase ID
BAK_06

### TestCase Objective
Backs up settings without the scenario field

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Backup settings | Invoke backupSettings on org.rdk.Backup with variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.backupSettings", "params": {"context": {"variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_delete_backup_valid_params"></a>
### TestCase Name
Backup_Delete_Backup_Valid_Params

### TestCase ID
BAK_07

### TestCase Objective
Deletes the backup with the documented context

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Backup settings | Invoke backupSettings on org.rdk.Backup with scenario: "HOSPITALITY_RESET", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.backupSettings", "params": {"context": {"scenario": "HOSPITALITY_RESET", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |
| 2 | Delete backup | Invoke deleteBackup on org.rdk.Backup with scenario: "HOSPITALITY_RESET", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.deleteBackup", "params": {"context": {"scenario": "HOSPITALITY_RESET", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that the package is uninstalled successfully |

---

<a id="backup_delete_backup_invalid_scenario"></a>
### TestCase Name
Backup_Delete_Backup_Invalid_Scenario

### TestCase ID
BAK_08

### TestCase Objective
Deletes the backup with an unrecognized scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Delete backup | Invoke deleteBackup on org.rdk.Backup with scenario: "INVALID_SCENARIO", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.deleteBackup", "params": {"context": {"scenario": "INVALID_SCENARIO", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_delete_backup_empty_scenario"></a>
### TestCase Name
Backup_Delete_Backup_Empty_Scenario

### TestCase ID
BAK_09

### TestCase Objective
Deletes the backup with an empty scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Delete backup | Invoke deleteBackup on org.rdk.Backup with scenario: "", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.deleteBackup", "params": {"context": {"scenario": "", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_delete_backup_numeric_scenario"></a>
### TestCase Name
Backup_Delete_Backup_Numeric_Scenario

### TestCase ID
BAK_10

### TestCase Objective
Deletes the backup with a numeric scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Delete backup | Invoke deleteBackup on org.rdk.Backup with scenario: 123, variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.deleteBackup", "params": {"context": {"scenario": 123, "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_delete_backup_special_chars_scenario"></a>
### TestCase Name
Backup_Delete_Backup_Special_Chars_Scenario

### TestCase ID
BAK_11

### TestCase Objective
Deletes the backup with special characters as scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Delete backup | Invoke deleteBackup on org.rdk.Backup with scenario: "()^*!", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.deleteBackup", "params": {"context": {"scenario": "()^*!", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_delete_backup_without_scenario"></a>
### TestCase Name
Backup_Delete_Backup_Without_Scenario

### TestCase ID
BAK_12

### TestCase Objective
Deletes the backup without the scenario field

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Delete backup | Invoke deleteBackup on org.rdk.Backup with variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.deleteBackup", "params": {"context": {"variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_restore_settings_valid_params"></a>
### TestCase Name
Backup_Restore_Settings_Valid_Params

### TestCase ID
BAK_13

### TestCase Objective
Restores settings with the documented context

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Backup settings | Invoke backupSettings on org.rdk.Backup with scenario: "HOSPITALITY_RESET", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.backupSettings", "params": {"context": {"scenario": "HOSPITALITY_RESET", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |
| 2 | Restore settings | Invoke restoreSettings on org.rdk.Backup with scenario: "HOSPITALITY_RESET", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.restoreSettings", "params": {"context": {"scenario": "HOSPITALITY_RESET", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |
| 3 | Delete backup | Invoke deleteBackup on org.rdk.Backup with scenario: "HOSPITALITY_RESET", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.deleteBackup", "params": {"context": {"scenario": "HOSPITALITY_RESET", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that the package is uninstalled successfully |

---

<a id="backup_restore_settings_invalid_scenario"></a>
### TestCase Name
Backup_Restore_Settings_Invalid_Scenario

### TestCase ID
BAK_14

### TestCase Objective
Restores settings with an unrecognized scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Restore settings | Invoke restoreSettings on org.rdk.Backup with scenario: "INVALID_SCENARIO", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.restoreSettings", "params": {"context": {"scenario": "INVALID_SCENARIO", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_restore_settings_empty_scenario"></a>
### TestCase Name
Backup_Restore_Settings_Empty_Scenario

### TestCase ID
BAK_15

### TestCase Objective
Restores settings with an empty scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Restore settings | Invoke restoreSettings on org.rdk.Backup with scenario: "", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.restoreSettings", "params": {"context": {"scenario": "", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_restore_settings_numeric_scenario"></a>
### TestCase Name
Backup_Restore_Settings_Numeric_Scenario

### TestCase ID
BAK_16

### TestCase Objective
Restores settings with a numeric scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Restore settings | Invoke restoreSettings on org.rdk.Backup with scenario: 123, variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.restoreSettings", "params": {"context": {"scenario": 123, "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_restore_settings_special_chars_scenario"></a>
### TestCase Name
Backup_Restore_Settings_Special_Chars_Scenario

### TestCase ID
BAK_17

### TestCase Objective
Restores settings with special characters as scenario

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Restore settings | Invoke restoreSettings on org.rdk.Backup with scenario: "()^*!", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.restoreSettings", "params": {"context": {"scenario": "()^*!", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_restore_settings_without_scenario"></a>
### TestCase Name
Backup_Restore_Settings_Without_Scenario

### TestCase ID
BAK_18

### TestCase Objective
Restores settings without the scenario field

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Restore settings | Invoke restoreSettings on org.rdk.Backup with variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.restoreSettings", "params": {"context": {"variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API returns an error response |

---

<a id="backup_backup_restore_delete_lifecycle"></a>
### TestCase Name
Backup_Backup_Restore_Delete_Lifecycle

### TestCase ID
BAK_L2_01

### TestCase Objective
Backs up settings, restores them and deletes the backup

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Backup settings | Invoke backupSettings on org.rdk.Backup with scenario: "HOSPITALITY_RESET", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.backupSettings", "params": {"context": {"scenario": "HOSPITALITY_RESET", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |
| 2 | Restore settings | Invoke restoreSettings on org.rdk.Backup with scenario: "HOSPITALITY_RESET", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.restoreSettings", "params": {"context": {"scenario": "HOSPITALITY_RESET", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` |
| 3 | Delete backup | Invoke deleteBackup on org.rdk.Backup with scenario: "HOSPITALITY_RESET", variant: "generic", persistentPath: "/opt/secure/persistent/settings_backup/"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Backup.1.deleteBackup", "params": {"context": {"scenario": "HOSPITALITY_RESET", "variant": "generic", "persistentPath": "/opt/secure/persistent/settings_backup/"}}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and confirm that the package is uninstalled successfully |

## Plugin Post-conditions

_No plugin-level post-conditions defined_

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~2 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
