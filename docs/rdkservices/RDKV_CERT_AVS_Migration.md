## TestScript Name
RDKV_CERT_AVS_Migration

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [Migration_Get_Boot_Type_Info](#migration_get_boot_type_info)
   - [Migration_Get_Migration_Status](#migration_get_migration_status)
   - [Migration_Set_Migration_Status_Valid](#migration_set_migration_status_valid)
   - [Migration_Set_Migration_Status_Invalid_Value](#migration_set_migration_status_invalid_value)
   - [Migration_Set_Migration_Status_Empty_Value](#migration_set_migration_status_empty_value)
   - [Migration_Set_Migration_Status_Numeric_Value](#migration_set_migration_status_numeric_value)
   - [Migration_Set_Migration_Status_Special_Characters](#migration_set_migration_status_special_characters)
   - [Migration_Set_Migration_Status_Without_Param](#migration_set_migration_status_without_param)
   - [Migration_Migration_Status_Set_And_Get](#migration_migration_status_set_and_get)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **Migration** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.Migration` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Plugins

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of Migration Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Migration"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate Migration Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Migration"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of Migration Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Migration"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

## Test Cases

<a id="migration_get_boot_type_info"></a>
### TestCase Name
Migration_Get_Boot_Type_Info

### TestCase ID
MIG_01

### TestCase Objective
Retrieves the boot type and verifies it is a documented value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get boot type info | Invoke getBootTypeInfo on org.rdk.Migration<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.getBootTypeInfo"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns `success` as `true` and a `bootType` that is one of the documented values |

---

<a id="migration_get_migration_status"></a>
### TestCase Name
Migration_Get_Migration_Status

### TestCase ID
MIG_02

### TestCase Objective
Retrieves the migration status and verifies it is a documented value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get migration status | Invoke getMigrationStatus on org.rdk.Migration<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.getMigrationStatus"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns `success` as `true` and a `status` that is one of the documented migration status values |

---

<a id="migration_set_migration_status_valid"></a>
### TestCase Name
Migration_Set_Migration_Status_Valid

### TestCase ID
MIG_03

### TestCase Objective
Sets the migration status to each documented value

### Test Steps

> **Value Loop (Step 2):** Step 2 repeats **8 times**, once for each value of `status`: `NOT_STARTED`, `NOT_NEEDED`, `STARTED`, `PRIORITY_SETTINGS_MIGRATED`, `DEVICE_SETTINGS_MIGRATED`, `CLOUD_SETTINGS_MIGRATED`, `APP_DATA_MIGRATED`, `MIGRATION_COMPLETED`.

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get migration status | Invoke getMigrationStatus on org.rdk.Migration<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.getMigrationStatus"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns `success` as `true` and a `status` that is one of the documented migration status values |
| 2 | Set migration status | *(Value loop: iterates for each `status` value: `NOT_STARTED`, `NOT_NEEDED`, `STARTED`, `PRIORITY_SETTINGS_MIGRATED`, `DEVICE_SETTINGS_MIGRATED`, `CLOUD_SETTINGS_MIGRATED`, `APP_DATA_MIGRATED`, `MIGRATION_COMPLETED`)*<br>Invoke setMigrationStatus on org.rdk.Migration with status: each of NOT_STARTED, NOT_NEEDED, STARTED, PRIORITY_SETTINGS_MIGRATED, DEVICE_SETTINGS_MIGRATED, CLOUD_SETTINGS_MIGRATED, APP_DATA_MIGRATED, MIGRATION_COMPLETED<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.setMigrationStatus", "params": {"status": "<STATUS_VALUE>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns `success` as `true` |

---

<a id="migration_set_migration_status_invalid_value"></a>
### TestCase Name
Migration_Set_Migration_Status_Invalid_Value

### TestCase ID
MIG_04

### TestCase Objective
Sets the migration status to an unrecognized value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set migration status | Invoke setMigrationStatus on org.rdk.Migration with status: "INVALID_STATUS"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.setMigrationStatus", "params": {"status": "INVALID_STATUS"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error response for the invalid input |

---

<a id="migration_set_migration_status_empty_value"></a>
### TestCase Name
Migration_Set_Migration_Status_Empty_Value

### TestCase ID
MIG_05

### TestCase Objective
Sets the migration status to an empty string

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set migration status | Invoke setMigrationStatus on org.rdk.Migration with status: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.setMigrationStatus", "params": {"status": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error response for the invalid input |

---

<a id="migration_set_migration_status_numeric_value"></a>
### TestCase Name
Migration_Set_Migration_Status_Numeric_Value

### TestCase ID
MIG_06

### TestCase Objective
Sets the migration status to a numeric value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set migration status | Invoke setMigrationStatus on org.rdk.Migration with status: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.setMigrationStatus", "params": {"status": 123}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error response for the invalid input |

---

<a id="migration_set_migration_status_special_characters"></a>
### TestCase Name
Migration_Set_Migration_Status_Special_Characters

### TestCase ID
MIG_07

### TestCase Objective
Sets the migration status to special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set migration status | Invoke setMigrationStatus on org.rdk.Migration with status: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.setMigrationStatus", "params": {"status": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error response for the invalid input |

---

<a id="migration_set_migration_status_without_param"></a>
### TestCase Name
Migration_Set_Migration_Status_Without_Param

### TestCase ID
MIG_08

### TestCase Objective
Calls setMigrationStatus without the status parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set migration status | Invoke setMigrationStatus on org.rdk.Migration with status: "null"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.setMigrationStatus", "params": {"status": null}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error response for the invalid input |

---

<a id="migration_migration_status_set_and_get"></a>
### TestCase Name
Migration_Migration_Status_Set_And_Get

### TestCase ID
MIG_L2_01

### TestCase Objective
Sets migration status to STARTED and verifies via get

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get migration status | Invoke getMigrationStatus on org.rdk.Migration<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.getMigrationStatus"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns `success` as `true` and a `status` that is one of the documented migration status values |
| 2 | Set migration status | Invoke setMigrationStatus on org.rdk.Migration with status: "STARTED"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.setMigrationStatus", "params": {"status": "STARTED"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns `success` as `true` |
| 3 | Get migration status | Invoke getMigrationStatus on org.rdk.Migration<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Migration.1.getMigrationStatus"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns `success` as `true` and a `status` that is one of the documented migration status values |

## Plugin Post-conditions

_No plugin-level post-conditions defined_

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
