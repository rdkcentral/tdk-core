## TestScript Name
RDKV_CERT_AVS_Account

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [Account_Get_Last_Checkout_Reset_Time](#account_get_last_checkout_reset_time)
   - [Account_Set_Last_Checkout_Reset_Time_Valid_Param](#account_set_last_checkout_reset_time_valid_param)
   - [Account_Set_Last_Checkout_Reset_Time_Invalid_ResetTime](#account_set_last_checkout_reset_time_invalid_resettime)
   - [Account_Set_Last_Checkout_Reset_Time_Empty_ResetTime](#account_set_last_checkout_reset_time_empty_resettime)
   - [Account_Set_Last_Checkout_Reset_Time_Special_Chars_ResetTime](#account_set_last_checkout_reset_time_special_chars_resettime)
   - [Account_Set_Last_Checkout_Reset_Time_Without_ResetTime](#account_set_last_checkout_reset_time_without_resettime)
   - [Account_Last_Checkout_Reset_Time_Set_And_Get](#account_last_checkout_reset_time_set_and_get)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **Account** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.Account` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Account_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of Account Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Account"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate Account Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.Account"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of Account Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.Account"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

## Test Cases

<a id="account_get_last_checkout_reset_time"></a>
### TestCase Name
Account_Get_Last_Checkout_Reset_Time

### TestCase ID
ACC_01

### TestCase Objective
Gets the last checkout reset time; returns an integer (0 if not available)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get last checkout reset time | Invoke getLastCheckoutResetTime on org.rdk.Account<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Account.1.getLastCheckoutResetTime"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `resetTime` is a non-negative integer (UTC epoch time, `0` if not set) |

---

<a id="account_set_last_checkout_reset_time_valid_param"></a>
### TestCase Name
Account_Set_Last_Checkout_Reset_Time_Valid_Param

### TestCase ID
ACC_02

### TestCase Objective
Sets the last checkout reset time with a valid UTC epoch value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set last checkout reset time | Invoke setLastCheckoutResetTime on org.rdk.Account with resetTime: 1719824400<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Account.1.setLastCheckoutResetTime", "params": {"resetTime": 1719824400}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |

---

<a id="account_set_last_checkout_reset_time_invalid_resettime"></a>
### TestCase Name
Account_Set_Last_Checkout_Reset_Time_Invalid_ResetTime

### TestCase ID
ACC_03

### TestCase Objective
Sets the last checkout reset time with a non-numeric string

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set last checkout reset time | Invoke setLastCheckoutResetTime on org.rdk.Account with resetTime: "INVALID_VALUE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Account.1.setLastCheckoutResetTime", "params": {"resetTime": "INVALID_VALUE"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error response |

---

<a id="account_set_last_checkout_reset_time_empty_resettime"></a>
### TestCase Name
Account_Set_Last_Checkout_Reset_Time_Empty_ResetTime

### TestCase ID
ACC_04

### TestCase Objective
Sets the last checkout reset time with an empty string

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set last checkout reset time | Invoke setLastCheckoutResetTime on org.rdk.Account with resetTime: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Account.1.setLastCheckoutResetTime", "params": {"resetTime": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error response |

---

<a id="account_set_last_checkout_reset_time_special_chars_resettime"></a>
### TestCase Name
Account_Set_Last_Checkout_Reset_Time_Special_Chars_ResetTime

### TestCase ID
ACC_05

### TestCase Objective
Sets the last checkout reset time with special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set last checkout reset time | Invoke setLastCheckoutResetTime on org.rdk.Account with resetTime: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Account.1.setLastCheckoutResetTime", "params": {"resetTime": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns expected error response |

---

<a id="account_set_last_checkout_reset_time_without_resettime"></a>
### TestCase Name
Account_Set_Last_Checkout_Reset_Time_Without_ResetTime

### TestCase ID
ACC_06

### TestCase Objective
Sets the last checkout reset time without the resetTime parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set last checkout reset time | Invoke setLastCheckoutResetTime on org.rdk.Account<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Account.1.setLastCheckoutResetTime"}' http://127.0.0.1:9998/jsonrpc` | API returns expected error response |

---

<a id="account_last_checkout_reset_time_set_and_get"></a>
### TestCase Name
Account_Last_Checkout_Reset_Time_Set_And_Get

### TestCase ID
ACC_L2_01

### TestCase Objective
Gets the original reset time, sets a new value, verifies it with get and reverts

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get last checkout reset time | Invoke getLastCheckoutResetTime on org.rdk.Account<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Account.1.getLastCheckoutResetTime"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `resetTime` is a non-negative integer (UTC epoch time, `0` if not set) |
| 2 | Set last checkout reset time | Invoke setLastCheckoutResetTime on org.rdk.Account with resetTime: 1719824400<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Account.1.setLastCheckoutResetTime", "params": {"resetTime": 1719824400}}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `success` is `true` |
| 3 | Get last checkout reset time | Invoke getLastCheckoutResetTime on org.rdk.Account<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.Account.1.getLastCheckoutResetTime"}' http://127.0.0.1:9998/jsonrpc` | API call succeeds and `resetTime` is `1719824400` |

## Plugin Post-conditions

_No plugin-level post-conditions defined_

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
