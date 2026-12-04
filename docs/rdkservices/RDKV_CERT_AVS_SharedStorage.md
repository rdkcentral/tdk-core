## TestScript Name
RDKV_CERT_AVS_SharedStorage

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [SharedStorage_Set_Value_Valid_Params](#sharedstorage_set_value_valid_params)
   - [SharedStorage_Get_Value_Valid_Params](#sharedstorage_get_value_valid_params)
   - [SharedStorage_Delete_Key_Valid_Params](#sharedstorage_delete_key_valid_params)
   - [SharedStorage_Delete_Namespace_Valid_Params](#sharedstorage_delete_namespace_valid_params)
   - [SharedStorage_Flush_Cache](#sharedstorage_flush_cache)
   - [SharedStorage_Get_Keys_Valid_Params](#sharedstorage_get_keys_valid_params)
   - [SharedStorage_Get_Namespaces_Scope_Loop](#sharedstorage_get_namespaces_scope_loop)
   - [SharedStorage_Get_Storage_Sizes_Valid_Params](#sharedstorage_get_storage_sizes_valid_params)
   - [SharedStorage_Get_Namespace_Storage_Limit_Valid_Params](#sharedstorage_get_namespace_storage_limit_valid_params)
   - [SharedStorage_Set_Namespace_Storage_Limit_Valid_Params](#sharedstorage_set_namespace_storage_limit_valid_params)
   - [SharedStorage_Set_Value_Invalid_Scope](#sharedstorage_set_value_invalid_scope)
   - [SharedStorage_Set_Value_Empty_Scope](#sharedstorage_set_value_empty_scope)
   - [SharedStorage_Set_Value_Without_Scope](#sharedstorage_set_value_without_scope)
   - [SharedStorage_Set_Value_Empty_Namespace](#sharedstorage_set_value_empty_namespace)
   - [SharedStorage_Set_Value_Empty_Key](#sharedstorage_set_value_empty_key)
   - [SharedStorage_Set_Value_Without_Key](#sharedstorage_set_value_without_key)
   - [SharedStorage_Set_Value_Without_Value](#sharedstorage_set_value_without_value)
   - [SharedStorage_Get_Value_Invalid_Scope](#sharedstorage_get_value_invalid_scope)
   - [SharedStorage_Get_Value_Numeric_Scope](#sharedstorage_get_value_numeric_scope)
   - [SharedStorage_Get_Value_Without_Key](#sharedstorage_get_value_without_key)
   - [SharedStorage_Get_Value_Nonexistent_Key](#sharedstorage_get_value_nonexistent_key)
   - [SharedStorage_Delete_Key_Invalid_Scope](#sharedstorage_delete_key_invalid_scope)
   - [SharedStorage_Delete_Key_Without_Key](#sharedstorage_delete_key_without_key)
   - [SharedStorage_Delete_Namespace_Invalid_Scope](#sharedstorage_delete_namespace_invalid_scope)
   - [SharedStorage_Delete_Namespace_Without_Namespace](#sharedstorage_delete_namespace_without_namespace)
   - [SharedStorage_Get_Keys_Invalid_Scope](#sharedstorage_get_keys_invalid_scope)
   - [SharedStorage_Get_Keys_Without_Namespace](#sharedstorage_get_keys_without_namespace)
   - [SharedStorage_Get_Namespaces_Invalid_Scope](#sharedstorage_get_namespaces_invalid_scope)
   - [SharedStorage_Get_Storage_Sizes_Invalid_Scope](#sharedstorage_get_storage_sizes_invalid_scope)
   - [SharedStorage_Get_Namespace_Storage_Limit_Invalid_Scope](#sharedstorage_get_namespace_storage_limit_invalid_scope)
   - [SharedStorage_Set_Namespace_Storage_Limit_Invalid_Scope](#sharedstorage_set_namespace_storage_limit_invalid_scope)
   - [SharedStorage_Set_Namespace_Storage_Limit_String_Limit](#sharedstorage_set_namespace_storage_limit_string_limit)
   - [SharedStorage_Set_Namespace_Storage_Limit_Without_Limit](#sharedstorage_set_namespace_storage_limit_without_limit)
   - [SharedStorage_Set_And_Get_Value_Loop_With_Event](#sharedstorage_set_and_get_value_loop_with_event)
   - [SharedStorage_Set_And_Get_Storage_Limit](#sharedstorage_set_and_get_storage_limit)
   - [SharedStorage_Get_Value_After_Delete_Key](#sharedstorage_get_value_after_delete_key)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **SharedStorage** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.SharedStorage` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_SharedStorage_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of SharedStorage Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.SharedStorage"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate SharedStorage Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.SharedStorage"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of SharedStorage Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.SharedStorage"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the onValueChanged event | Register a WebSocket event listener for `onValueChanged` to receive `onValueChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.register", "params": {"event": "onValueChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 2 | Subscribe to the statechange event | Register a WebSocket event listener for `statechange` to receive `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.register", "params": {"event": "statechange", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="sharedstorage_set_value_valid_params"></a>
### TestCase Name
SharedStorage_Set_Value_Valid_Params

### TestCase ID
SHST_01

### TestCase Objective
Sets a value with documented parameters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1", key: "Key_1", value: "Value_1", ttl: 3580<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "Namespace_1", "key": "Key_1", "value": "Value_1", "ttl": 3580}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "device", "namespace": "Namespace_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="sharedstorage_get_value_valid_params"></a>
### TestCase Name
SharedStorage_Get_Value_Valid_Params

### TestCase ID
SHST_02

### TestCase Objective
Gets a stored value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1", key: "Key_2", value: "Value_2"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "Namespace_1", "key": "Key_2", "value": "Value_2"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Get value | Invoke getValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1", key: "Key_2"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getValue", "params": {"scope": "device", "namespace": "Namespace_1", "key": "Key_2"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and the returned `value` is `Value_2` |
| 3 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "device", "namespace": "Namespace_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="sharedstorage_delete_key_valid_params"></a>
### TestCase Name
SharedStorage_Delete_Key_Valid_Params

### TestCase ID
SHST_03

### TestCase Objective
Deletes a stored key and verifies removal

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_2", key: "Key_3", value: "Value_3"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "Namespace_2", "key": "Key_3", "value": "Value_3"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Delete key | Invoke deleteKey on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_2", key: "Key_3"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteKey", "params": {"scope": "device", "namespace": "Namespace_2", "key": "Key_3"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 3 | Get keys | Invoke getKeys on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_2"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getKeys", "params": {"scope": "device", "namespace": "Namespace_2"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `keys` does not contain `Key_3` |
| 4 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_2"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "device", "namespace": "Namespace_2"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="sharedstorage_delete_namespace_valid_params"></a>
### TestCase Name
SharedStorage_Delete_Namespace_Valid_Params

### TestCase ID
SHST_04

### TestCase Objective
Deletes a namespace and verifies removal

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_3", key: "Key_1", value: "Value_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "Namespace_3", "key": "Key_1", "value": "Value_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Get namespaces | Invoke getNamespaces on org.rdk.SharedStorage with scope: "device"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getNamespaces", "params": {"scope": "device"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `namespaces` contains `Namespace_3` |
| 3 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_3"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "device", "namespace": "Namespace_3"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 4 | Get namespaces | Invoke getNamespaces on org.rdk.SharedStorage with scope: "device"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getNamespaces", "params": {"scope": "device"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `namespaces` does not contain `Namespace_3` |

---

<a id="sharedstorage_flush_cache"></a>
### TestCase Name
SharedStorage_Flush_Cache

### TestCase ID
SHST_05

### TestCase Objective
Flushes the shared storage cache

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Flush cache | Invoke flushCache on org.rdk.SharedStorage<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.flushCache"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="sharedstorage_get_keys_valid_params"></a>
### TestCase Name
SharedStorage_Get_Keys_Valid_Params

### TestCase ID
SHST_06

### TestCase Objective
Gets keys of a namespace

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_4", key: "Key_1", value: "Value_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "Namespace_4", "key": "Key_1", "value": "Value_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Get keys | Invoke getKeys on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_4"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getKeys", "params": {"scope": "device", "namespace": "Namespace_4"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `keys` contains `Key_1` |
| 3 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_4"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "device", "namespace": "Namespace_4"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="sharedstorage_get_namespaces_scope_loop"></a>
### TestCase Name
SharedStorage_Get_Namespaces_Scope_Loop

### TestCase ID
SHST_07

### TestCase Objective
Gets namespaces for each documented scope

### Test Steps

> **Value Loop (Step 1):** Step 1 repeats **2 times**, once for each value of `scope`: `device`, `account`.

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get namespaces | *(Value loop: iterates for each `scope` value: `device`, `account`)*<br>Invoke getNamespaces on org.rdk.SharedStorage with scope: each of device, account<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getNamespaces", "params": {"scope": "<SCOPE_VALUE>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="sharedstorage_get_storage_sizes_valid_params"></a>
### TestCase Name
SharedStorage_Get_Storage_Sizes_Valid_Params

### TestCase ID
SHST_08

### TestCase Objective
Gets the storage sizes for the device scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get storage sizes | Invoke getStorageSizes on org.rdk.SharedStorage with scope: "device"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getStorageSizes", "params": {"scope": "device"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `namespaceSizes` is returned |

---

<a id="sharedstorage_get_namespace_storage_limit_valid_params"></a>
### TestCase Name
SharedStorage_Get_Namespace_Storage_Limit_Valid_Params

### TestCase ID
SHST_09

### TestCase Objective
Gets the storage limit of a namespace

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_5", key: "Key_1", value: "Value_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "Namespace_5", "key": "Key_1", "value": "Value_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Get namespace storage limit | Invoke getNamespaceStorageLimit on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_5"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getNamespaceStorageLimit", "params": {"scope": "device", "namespace": "Namespace_5"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `storageLimit` is returned |
| 3 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_5"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "device", "namespace": "Namespace_5"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="sharedstorage_set_namespace_storage_limit_valid_params"></a>
### TestCase Name
SharedStorage_Set_Namespace_Storage_Limit_Valid_Params

### TestCase ID
SHST_10

### TestCase Objective
Sets the storage limit of a namespace

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set namespace storage limit | Invoke setNamespaceStorageLimit on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_6", storageLimit: 1024<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setNamespaceStorageLimit", "params": {"scope": "device", "namespace": "Namespace_6", "storageLimit": 1024}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_6"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "device", "namespace": "Namespace_6"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="sharedstorage_set_value_invalid_scope"></a>
### TestCase Name
SharedStorage_Set_Value_Invalid_Scope

### TestCase ID
SHST_11

### TestCase Objective
setValue with an unrecognised scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "INVALID_SCOPE", namespace: "Namespace_1", key: "Key_1", value: "Value_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "INVALID_SCOPE", "namespace": "Namespace_1", "key": "Key_1", "value": "Value_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_set_value_empty_scope"></a>
### TestCase Name
SharedStorage_Set_Value_Empty_Scope

### TestCase ID
SHST_12

### TestCase Objective
setValue with an empty scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "", namespace: "Namespace_1", key: "Key_1", value: "Value_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "", "namespace": "Namespace_1", "key": "Key_1", "value": "Value_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_set_value_without_scope"></a>
### TestCase Name
SharedStorage_Set_Value_Without_Scope

### TestCase ID
SHST_13

### TestCase Objective
setValue without the scope parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with namespace: "Namespace_1", key: "Key_1", value: "Value_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"namespace": "Namespace_1", "key": "Key_1", "value": "Value_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_set_value_empty_namespace"></a>
### TestCase Name
SharedStorage_Set_Value_Empty_Namespace

### TestCase ID
SHST_14

### TestCase Objective
setValue with an empty namespace

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "", key: "Key_1", value: "Value_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "", "key": "Key_1", "value": "Value_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_set_value_empty_key"></a>
### TestCase Name
SharedStorage_Set_Value_Empty_Key

### TestCase ID
SHST_15

### TestCase Objective
setValue with an empty key

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1", key: "", value: "Value_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "Namespace_1", "key": "", "value": "Value_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_set_value_without_key"></a>
### TestCase Name
SharedStorage_Set_Value_Without_Key

### TestCase ID
SHST_16

### TestCase Objective
setValue without the key parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1", value: "Value_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "Namespace_1", "value": "Value_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_set_value_without_value"></a>
### TestCase Name
SharedStorage_Set_Value_Without_Value

### TestCase ID
SHST_17

### TestCase Objective
setValue without the value parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1", key: "Key_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "Namespace_1", "key": "Key_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_get_value_invalid_scope"></a>
### TestCase Name
SharedStorage_Get_Value_Invalid_Scope

### TestCase ID
SHST_18

### TestCase Objective
getValue with an unrecognised scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get value | Invoke getValue on org.rdk.SharedStorage with scope: "INVALID_SCOPE", namespace: "Namespace_1", key: "Key_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getValue", "params": {"scope": "INVALID_SCOPE", "namespace": "Namespace_1", "key": "Key_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_get_value_numeric_scope"></a>
### TestCase Name
SharedStorage_Get_Value_Numeric_Scope

### TestCase ID
SHST_19

### TestCase Objective
getValue with a numeric scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get value | Invoke getValue on org.rdk.SharedStorage with scope: 123, namespace: "Namespace_1", key: "Key_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getValue", "params": {"scope": 123, "namespace": "Namespace_1", "key": "Key_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_get_value_without_key"></a>
### TestCase Name
SharedStorage_Get_Value_Without_Key

### TestCase ID
SHST_20

### TestCase Objective
getValue without the key parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get value | Invoke getValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getValue", "params": {"scope": "device", "namespace": "Namespace_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_get_value_nonexistent_key"></a>
### TestCase Name
SharedStorage_Get_Value_Nonexistent_Key

### TestCase ID
SHST_21

### TestCase Objective
getValue for a key that does not exist

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get value | Invoke getValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_Missing", key: "Key_Missing"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getValue", "params": {"scope": "device", "namespace": "Namespace_Missing", "key": "Key_Missing"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_delete_key_invalid_scope"></a>
### TestCase Name
SharedStorage_Delete_Key_Invalid_Scope

### TestCase ID
SHST_22

### TestCase Objective
deleteKey with an unrecognised scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Delete key | Invoke deleteKey on org.rdk.SharedStorage with scope: "INVALID_SCOPE", namespace: "Namespace_1", key: "Key_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteKey", "params": {"scope": "INVALID_SCOPE", "namespace": "Namespace_1", "key": "Key_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_delete_key_without_key"></a>
### TestCase Name
SharedStorage_Delete_Key_Without_Key

### TestCase ID
SHST_23

### TestCase Objective
deleteKey without the key parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Delete key | Invoke deleteKey on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteKey", "params": {"scope": "device", "namespace": "Namespace_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_delete_namespace_invalid_scope"></a>
### TestCase Name
SharedStorage_Delete_Namespace_Invalid_Scope

### TestCase ID
SHST_24

### TestCase Objective
deleteNamespace with an unrecognised scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "INVALID_SCOPE", namespace: "Namespace_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "INVALID_SCOPE", "namespace": "Namespace_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_delete_namespace_without_namespace"></a>
### TestCase Name
SharedStorage_Delete_Namespace_Without_Namespace

### TestCase ID
SHST_25

### TestCase Objective
deleteNamespace without the namespace parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "device"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "device"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_get_keys_invalid_scope"></a>
### TestCase Name
SharedStorage_Get_Keys_Invalid_Scope

### TestCase ID
SHST_26

### TestCase Objective
getKeys with an unrecognised scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get keys | Invoke getKeys on org.rdk.SharedStorage with scope: "INVALID_SCOPE", namespace: "Namespace_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getKeys", "params": {"scope": "INVALID_SCOPE", "namespace": "Namespace_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_get_keys_without_namespace"></a>
### TestCase Name
SharedStorage_Get_Keys_Without_Namespace

### TestCase ID
SHST_27

### TestCase Objective
getKeys without the namespace parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get keys | Invoke getKeys on org.rdk.SharedStorage with scope: "device"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getKeys", "params": {"scope": "device"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_get_namespaces_invalid_scope"></a>
### TestCase Name
SharedStorage_Get_Namespaces_Invalid_Scope

### TestCase ID
SHST_28

### TestCase Objective
getNamespaces with an unrecognised scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get namespaces | Invoke getNamespaces on org.rdk.SharedStorage with scope: "INVALID_SCOPE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getNamespaces", "params": {"scope": "INVALID_SCOPE"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_get_storage_sizes_invalid_scope"></a>
### TestCase Name
SharedStorage_Get_Storage_Sizes_Invalid_Scope

### TestCase ID
SHST_29

### TestCase Objective
getStorageSizes with an unrecognised scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get storage sizes | Invoke getStorageSizes on org.rdk.SharedStorage with scope: "INVALID_SCOPE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getStorageSizes", "params": {"scope": "INVALID_SCOPE"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_get_namespace_storage_limit_invalid_scope"></a>
### TestCase Name
SharedStorage_Get_Namespace_Storage_Limit_Invalid_Scope

### TestCase ID
SHST_30

### TestCase Objective
getNamespaceStorageLimit with an unrecognised scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get namespace storage limit | Invoke getNamespaceStorageLimit on org.rdk.SharedStorage with scope: "INVALID_SCOPE", namespace: "Namespace_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getNamespaceStorageLimit", "params": {"scope": "INVALID_SCOPE", "namespace": "Namespace_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_set_namespace_storage_limit_invalid_scope"></a>
### TestCase Name
SharedStorage_Set_Namespace_Storage_Limit_Invalid_Scope

### TestCase ID
SHST_31

### TestCase Objective
setNamespaceStorageLimit with an unrecognised scope

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set namespace storage limit | Invoke setNamespaceStorageLimit on org.rdk.SharedStorage with scope: "INVALID_SCOPE", namespace: "Namespace_1", storageLimit: 1024<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setNamespaceStorageLimit", "params": {"scope": "INVALID_SCOPE", "namespace": "Namespace_1", "storageLimit": 1024}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |

---

<a id="sharedstorage_set_namespace_storage_limit_string_limit"></a>
### TestCase Name
SharedStorage_Set_Namespace_Storage_Limit_String_Limit

### TestCase ID
SHST_32

### TestCase Objective
setNamespaceStorageLimit with a string storageLimit

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set namespace storage limit | Invoke setNamespaceStorageLimit on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1", storageLimit: "INVALID_LIMIT"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setNamespaceStorageLimit", "params": {"scope": "device", "namespace": "Namespace_1", "storageLimit": "INVALID_LIMIT"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `invalid` |

---

<a id="sharedstorage_set_namespace_storage_limit_without_limit"></a>
### TestCase Name
SharedStorage_Set_Namespace_Storage_Limit_Without_Limit

### TestCase ID
SHST_33

### TestCase Objective
setNamespaceStorageLimit without the storageLimit parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set namespace storage limit | Invoke setNamespaceStorageLimit on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setNamespaceStorageLimit", "params": {"scope": "device", "namespace": "Namespace_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` / `invalid` |

---

<a id="sharedstorage_set_and_get_value_loop_with_event"></a>
### TestCase Name
SharedStorage_Set_And_Get_Value_Loop_With_Event

### TestCase ID
SHST_L2_01

### TestCase Objective
Sets values, reads them back and validates the onValueChanged event

### Test Steps

> **Value Loop (Steps 1–3):** Steps 1–3 repeat **3 times**, once for each value of `value`: `Value_1`, `Value_2`, `Value_3`.

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | *(Value loop: iterates for each `value` value: `Value_1`, `Value_2`, `Value_3`)*<br>Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_7", key: "Key_1", value: each of Value_1, Value_2, Value_3<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "Namespace_7", "key": "Key_1", "value": "<VALUE_VALUE>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Get value | *(Value loop: runs once per `value` value iteration)*<br>Invoke getValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_7", key: "Key_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getValue", "params": {"scope": "device", "namespace": "Namespace_7", "key": "Key_1"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and returned value matches the iterated value set in the previous step |
| 3 | Listen for shared value changed event | *(Value loop: runs once per `value` value iteration)*<br>Listen for `Event_On_Shared_Value_Changed` event and wait up to 3 second(s) | API should return `success`: `true` and returned value matches the iterated value set in the previous step |
| 4 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_7"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "device", "namespace": "Namespace_7"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="sharedstorage_set_and_get_storage_limit"></a>
### TestCase Name
SharedStorage_Set_And_Get_Storage_Limit

### TestCase ID
SHST_L2_02

### TestCase Objective
Sets the namespace storage limit and reads it back

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set namespace storage limit | Invoke setNamespaceStorageLimit on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_8", storageLimit: 2048<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setNamespaceStorageLimit", "params": {"scope": "device", "namespace": "Namespace_8", "storageLimit": 2048}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Get namespace storage limit | Invoke getNamespaceStorageLimit on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_8"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getNamespaceStorageLimit", "params": {"scope": "device", "namespace": "Namespace_8"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `storageLimit` is `2048` |
| 3 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_8"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "device", "namespace": "Namespace_8"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

---

<a id="sharedstorage_get_value_after_delete_key"></a>
### TestCase Name
SharedStorage_Get_Value_After_Delete_Key

### TestCase ID
SHST_L2_03

### TestCase Objective
Operating on a deleted key must not return the old value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set value | Invoke setValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_9", key: "Key_1", value: "Value_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.setValue", "params": {"scope": "device", "namespace": "Namespace_9", "key": "Key_1", "value": "Value_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 2 | Delete key | Invoke deleteKey on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_9", key: "Key_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteKey", "params": {"scope": "device", "namespace": "Namespace_9", "key": "Key_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |
| 3 | Get value | Invoke getValue on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_9", key: "Key_1"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.getValue", "params": {"scope": "device", "namespace": "Namespace_9", "key": "Key_1"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` |
| 4 | Delete namespace | Invoke deleteNamespace on org.rdk.SharedStorage with scope: "device", namespace: "Namespace_9"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.deleteNamespace", "params": {"scope": "device", "namespace": "Namespace_9"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API call succeeds with a null result and no error |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the onValueChanged event | Unregister the WebSocket event listener for `onValueChanged` to stop receiving `onValueChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.SharedStorage.1.unregister", "params": {"event": "onValueChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 2 | Unsubscribe from the statechange event | Unregister the WebSocket event listener for `statechange` to stop receiving `statechange` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.unregister", "params": {"event": "statechange", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~3 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
