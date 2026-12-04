## TestScript Name
RDKV_CERT_AVS_MotionDetection

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [MotionDetection_Arm_Mode_Loop](#motiondetection_arm_mode_loop)
   - [MotionDetection_Disarm_Valid_Params](#motiondetection_disarm_valid_params)
   - [MotionDetection_Get_Last_Motion_Event_Elapsed_Time_Valid_Params](#motiondetection_get_last_motion_event_elapsed_time_valid_params)
   - [MotionDetection_Get_Motion_Detectors](#motiondetection_get_motion_detectors)
   - [MotionDetection_Get_Motion_Events_Active_Period](#motiondetection_get_motion_events_active_period)
   - [MotionDetection_Get_No_Motion_Period_Valid_Params](#motiondetection_get_no_motion_period_valid_params)
   - [MotionDetection_Get_Sensitivity_Valid_Params](#motiondetection_get_sensitivity_valid_params)
   - [MotionDetection_Is_Armed_Valid_Params](#motiondetection_is_armed_valid_params)
   - [MotionDetection_Set_Motion_Events_Active_Period_Valid_Params](#motiondetection_set_motion_events_active_period_valid_params)
   - [MotionDetection_Set_No_Motion_Period_Valid_Params](#motiondetection_set_no_motion_period_valid_params)
   - [MotionDetection_Set_Sensitivity_Valid_Params](#motiondetection_set_sensitivity_valid_params)
   - [MotionDetection_Arm_Invalid_Mode](#motiondetection_arm_invalid_mode)
   - [MotionDetection_Arm_Empty_Mode](#motiondetection_arm_empty_mode)
   - [MotionDetection_Arm_Numeric_Mode](#motiondetection_arm_numeric_mode)
   - [MotionDetection_Arm_Special_Chars_Mode](#motiondetection_arm_special_chars_mode)
   - [MotionDetection_Arm_Without_Mode](#motiondetection_arm_without_mode)
   - [MotionDetection_Arm_Invalid_Index](#motiondetection_arm_invalid_index)
   - [MotionDetection_Arm_Empty_Index](#motiondetection_arm_empty_index)
   - [MotionDetection_Arm_Without_Index](#motiondetection_arm_without_index)
   - [MotionDetection_Disarm_Invalid_Index](#motiondetection_disarm_invalid_index)
   - [MotionDetection_Disarm_Empty_Index](#motiondetection_disarm_empty_index)
   - [MotionDetection_Disarm_Without_Index](#motiondetection_disarm_without_index)
   - [MotionDetection_Get_Last_Motion_Event_Elapsed_Time_Invalid_Index](#motiondetection_get_last_motion_event_elapsed_time_invalid_index)
   - [MotionDetection_Get_Last_Motion_Event_Elapsed_Time_Without_Index](#motiondetection_get_last_motion_event_elapsed_time_without_index)
   - [MotionDetection_Get_No_Motion_Period_Invalid_Index](#motiondetection_get_no_motion_period_invalid_index)
   - [MotionDetection_Get_No_Motion_Period_Without_Index](#motiondetection_get_no_motion_period_without_index)
   - [MotionDetection_Get_Sensitivity_Invalid_Index](#motiondetection_get_sensitivity_invalid_index)
   - [MotionDetection_Get_Sensitivity_Without_Index](#motiondetection_get_sensitivity_without_index)
   - [MotionDetection_Is_Armed_Invalid_Index](#motiondetection_is_armed_invalid_index)
   - [MotionDetection_Is_Armed_Without_Index](#motiondetection_is_armed_without_index)
   - [MotionDetection_Set_No_Motion_Period_Zero_Period](#motiondetection_set_no_motion_period_zero_period)
   - [MotionDetection_Set_No_Motion_Period_Empty_Period](#motiondetection_set_no_motion_period_empty_period)
   - [MotionDetection_Set_No_Motion_Period_Special_Chars_Period](#motiondetection_set_no_motion_period_special_chars_period)
   - [MotionDetection_Set_No_Motion_Period_Without_Period](#motiondetection_set_no_motion_period_without_period)
   - [MotionDetection_Set_No_Motion_Period_Invalid_Index](#motiondetection_set_no_motion_period_invalid_index)
   - [MotionDetection_Set_No_Motion_Period_Without_Index](#motiondetection_set_no_motion_period_without_index)
   - [MotionDetection_Set_Sensitivity_Invalid_Name](#motiondetection_set_sensitivity_invalid_name)
   - [MotionDetection_Set_Sensitivity_Empty_Name](#motiondetection_set_sensitivity_empty_name)
   - [MotionDetection_Set_Sensitivity_Invalid_Index](#motiondetection_set_sensitivity_invalid_index)
   - [MotionDetection_Set_Sensitivity_Without_Index](#motiondetection_set_sensitivity_without_index)
   - [MotionDetection_Set_Motion_Events_Active_Period_Invalid_Index](#motiondetection_set_motion_events_active_period_invalid_index)
   - [MotionDetection_Set_Motion_Events_Active_Period_Without_Index](#motiondetection_set_motion_events_active_period_without_index)
   - [MotionDetection_Set_Motion_Events_Active_Period_Out_Of_Range_NowTime](#motiondetection_set_motion_events_active_period_out_of_range_nowtime)
   - [MotionDetection_No_Motion_Period_Set_And_Get](#motiondetection_no_motion_period_set_and_get)
   - [MotionDetection_Arm_Is_Armed_Disarm_Lifecycle](#motiondetection_arm_is_armed_disarm_lifecycle)
   - [MotionDetection_Set_Active_Period_Get_Active_Period](#motiondetection_set_active_period_get_active_period)
   - [MotionDetection_Disarm_Then_Is_Armed_False](#motiondetection_disarm_then_is_armed_false)
   - [MotionDetection_On_Motion_Event_Armed_Mode_Motion](#motiondetection_on_motion_event_armed_mode_motion)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **MotionDetection** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.MotionDetection` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_MotionDetection_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of MotionDetection Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.MotionDetection"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate MotionDetection Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.MotionDetection"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of MotionDetection Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.MotionDetection"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the onMotionEvent event | Register a WebSocket event listener for `onMotionEvent` to receive `onMotionEvent` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.register", "params": {"event": "onMotionEvent", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="motiondetection_arm_mode_loop"></a>
### TestCase Name
MotionDetection_Arm_Mode_Loop

### TestCase ID
MD_01

### TestCase Objective
Arms the motion detector FP_MD for each documented mode (0, 1)

### Test Steps

> **Value Loop (Step 1):** Step 1 repeats **2 times**, once for each value of `mode`: `0`, `1`.

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Arm | *(Value loop: iterates for each `mode` value: `0`, `1`)*<br>Invoke arm on org.rdk.MotionDetection with index: "FP_MD", mode: each of 0, 1<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.arm", "params": {"index": "FP_MD", "mode": "<MODE_VALUE>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="motiondetection_disarm_valid_params"></a>
### TestCase Name
MotionDetection_Disarm_Valid_Params

### TestCase ID
MD_02

### TestCase Objective
Disarms the motion detector FP_MD

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Disarm | Invoke disarm on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.disarm", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="motiondetection_get_last_motion_event_elapsed_time_valid_params"></a>
### TestCase Name
MotionDetection_Get_Last_Motion_Event_Elapsed_Time_Valid_Params

### TestCase ID
MD_03

### TestCase Objective
Gets the elapsed time since the last motion event for FP_MD

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get last motion event elapsed time | Invoke getLastMotionEventElapsedTime on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getLastMotionEventElapsedTime", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `time` is an integer |

---

<a id="motiondetection_get_motion_detectors"></a>
### TestCase Name
MotionDetection_Get_Motion_Detectors

### TestCase ID
MD_04

### TestCase Objective
Gets the list of available motion detectors

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get motion detectors | Invoke getMotionDetectors on org.rdk.MotionDetection<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getMotionDetectors"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `supportedMotionDetectors` is a non-empty list |

---

<a id="motiondetection_get_motion_events_active_period"></a>
### TestCase Name
MotionDetection_Get_Motion_Events_Active_Period

### TestCase ID
MD_05

### TestCase Objective
Gets the configured motion events active period

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get motion events active period | Invoke getMotionEventsActivePeriod on org.rdk.MotionDetection<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getMotionEventsActivePeriod"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and each range returned (if any) has integer `startTime` and `endTime` |

---

<a id="motiondetection_get_no_motion_period_valid_params"></a>
### TestCase Name
MotionDetection_Get_No_Motion_Period_Valid_Params

### TestCase ID
MD_06

### TestCase Objective
Gets the no-motion period for FP_MD

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get no motion period | Invoke getNoMotionPeriod on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getNoMotionPeriod", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `period` is a number of seconds greater than 0 |

---

<a id="motiondetection_get_sensitivity_valid_params"></a>
### TestCase Name
MotionDetection_Get_Sensitivity_Valid_Params

### TestCase ID
MD_07

### TestCase Objective
Gets the sensitivity configuration for FP_MD

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get sensitivity | Invoke getSensitivity on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getSensitivity", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and a sensitivity `name` (or `value`) is returned |

---

<a id="motiondetection_is_armed_valid_params"></a>
### TestCase Name
MotionDetection_Is_Armed_Valid_Params

### TestCase ID
MD_08

### TestCase Objective
Checks whether FP_MD is armed

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Is armed | Invoke isarmed on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.isarmed", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `state` is returned |

---

<a id="motiondetection_set_motion_events_active_period_valid_params"></a>
### TestCase Name
MotionDetection_Set_Motion_Events_Active_Period_Valid_Params

### TestCase ID
MD_09

### TestCase Objective
Sets the active period for FP_MD using documented example values

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set motion events active period | Invoke setMotionEventsActivePeriod on org.rdk.MotionDetection with index: "FP_MD", nowTime: 1234, startTime: 21600, endTime: 71000<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setMotionEventsActivePeriod", "params": {"index": "FP_MD", "nowTime": 1234, "ranges": [{"startTime": 21600, "endTime": 71000}]}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="motiondetection_set_no_motion_period_valid_params"></a>
### TestCase Name
MotionDetection_Set_No_Motion_Period_Valid_Params

### TestCase ID
MD_10

### TestCase Objective
Sets the no-motion period for FP_MD to 1800 seconds

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get no motion period | Invoke getNoMotionPeriod on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getNoMotionPeriod", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `period` is a number of seconds greater than 0 |
| 2 | Set no motion period | Invoke setNoMotionPeriod on org.rdk.MotionDetection with index: "FP_MD", period: 1800<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setNoMotionPeriod", "params": {"index": "FP_MD", "period": 1800}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 3 | Get no motion period | Invoke getNoMotionPeriod on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getNoMotionPeriod", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `period` is `1800` |

---

<a id="motiondetection_set_sensitivity_valid_params"></a>
### TestCase Name
MotionDetection_Set_Sensitivity_Valid_Params

### TestCase ID
MD_11

### TestCase Objective
Sets the sensitivity name of FP_MD to the documented example value low

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get sensitivity | Invoke getSensitivity on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getSensitivity", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and a sensitivity `name` (or `value`) is returned |
| 2 | Set sensitivity | Invoke setSensitivity on org.rdk.MotionDetection with index: "FP_MD", name: "low"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setSensitivity", "params": {"index": "FP_MD", "name": "low"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 3 | Get sensitivity | Invoke getSensitivity on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getSensitivity", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `name` is `low` |

---

<a id="motiondetection_arm_invalid_mode"></a>
### TestCase Name
MotionDetection_Arm_Invalid_Mode

### TestCase ID
MD_12

### TestCase Objective
Arms with an unsupported mode value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Arm invalid mode | Invoke arm on org.rdk.MotionDetection with index: "FP_MD", mode: "INVALID_VALUE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.arm", "params": {"index": "FP_MD", "mode": "INVALID_VALUE"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_arm_empty_mode"></a>
### TestCase Name
MotionDetection_Arm_Empty_Mode

### TestCase ID
MD_13

### TestCase Objective
Arms with an empty mode value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Arm empty mode | Invoke arm on org.rdk.MotionDetection with index: "FP_MD", mode: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.arm", "params": {"index": "FP_MD", "mode": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_arm_numeric_mode"></a>
### TestCase Name
MotionDetection_Arm_Numeric_Mode

### TestCase ID
MD_14

### TestCase Objective
Arms with an out-of-range numeric mode value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Arm numeric mode | Invoke arm on org.rdk.MotionDetection with index: "FP_MD", mode: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.arm", "params": {"index": "FP_MD", "mode": 123}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_arm_special_chars_mode"></a>
### TestCase Name
MotionDetection_Arm_Special_Chars_Mode

### TestCase ID
MD_15

### TestCase Objective
Arms with special characters as mode

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Arm special chars mode | Invoke arm on org.rdk.MotionDetection with index: "FP_MD", mode: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.arm", "params": {"index": "FP_MD", "mode": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_arm_without_mode"></a>
### TestCase Name
MotionDetection_Arm_Without_Mode

### TestCase ID
MD_16

### TestCase Objective
Arms without the mode parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Arm without mode | Invoke arm on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.arm", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_arm_invalid_index"></a>
### TestCase Name
MotionDetection_Arm_Invalid_Index

### TestCase ID
MD_17

### TestCase Objective
Arms with an unknown motion detector index

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Arm invalid index | Invoke arm on org.rdk.MotionDetection with index: "INVALID_VALUE", mode: 1<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.arm", "params": {"index": "INVALID_VALUE", "mode": 1}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_arm_empty_index"></a>
### TestCase Name
MotionDetection_Arm_Empty_Index

### TestCase ID
MD_18

### TestCase Objective
Arms with an empty motion detector index

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Arm empty index | Invoke arm on org.rdk.MotionDetection with index: "", mode: 1<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.arm", "params": {"index": "", "mode": 1}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_arm_without_index"></a>
### TestCase Name
MotionDetection_Arm_Without_Index

### TestCase ID
MD_19

### TestCase Objective
Arms without the index parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Arm without index | Invoke arm on org.rdk.MotionDetection with mode: 1<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.arm", "params": {"mode": 1}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_disarm_invalid_index"></a>
### TestCase Name
MotionDetection_Disarm_Invalid_Index

### TestCase ID
MD_20

### TestCase Objective
Disarms with an unknown motion detector index

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Disarm invalid index | Invoke disarm on org.rdk.MotionDetection with index: "INVALID_VALUE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.disarm", "params": {"index": "INVALID_VALUE"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_disarm_empty_index"></a>
### TestCase Name
MotionDetection_Disarm_Empty_Index

### TestCase ID
MD_21

### TestCase Objective
Disarms with an empty index

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Disarm empty index | Invoke disarm on org.rdk.MotionDetection with index: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.disarm", "params": {"index": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_disarm_without_index"></a>
### TestCase Name
MotionDetection_Disarm_Without_Index

### TestCase ID
MD_22

### TestCase Objective
Disarms without the index parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Disarm without index | Invoke disarm on org.rdk.MotionDetection<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.disarm"}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_get_last_motion_event_elapsed_time_invalid_index"></a>
### TestCase Name
MotionDetection_Get_Last_Motion_Event_Elapsed_Time_Invalid_Index

### TestCase ID
MD_23

### TestCase Objective
Gets the elapsed time with an unknown index

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get last motion event elapsed time | Invoke getLastMotionEventElapsedTime on org.rdk.MotionDetection with index: "INVALID_VALUE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getLastMotionEventElapsedTime", "params": {"index": "INVALID_VALUE"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_get_last_motion_event_elapsed_time_without_index"></a>
### TestCase Name
MotionDetection_Get_Last_Motion_Event_Elapsed_Time_Without_Index

### TestCase ID
MD_24

### TestCase Objective
Gets the elapsed time without the index parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get last motion event elapsed time | Invoke getLastMotionEventElapsedTime on org.rdk.MotionDetection<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getLastMotionEventElapsedTime"}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_get_no_motion_period_invalid_index"></a>
### TestCase Name
MotionDetection_Get_No_Motion_Period_Invalid_Index

### TestCase ID
MD_25

### TestCase Objective
Gets the no-motion period with an unknown index

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get no motion period | Invoke getNoMotionPeriod on org.rdk.MotionDetection with index: "INVALID_VALUE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getNoMotionPeriod", "params": {"index": "INVALID_VALUE"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_get_no_motion_period_without_index"></a>
### TestCase Name
MotionDetection_Get_No_Motion_Period_Without_Index

### TestCase ID
MD_26

### TestCase Objective
Gets the no-motion period without the index parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get no motion period | Invoke getNoMotionPeriod on org.rdk.MotionDetection<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getNoMotionPeriod"}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_get_sensitivity_invalid_index"></a>
### TestCase Name
MotionDetection_Get_Sensitivity_Invalid_Index

### TestCase ID
MD_27

### TestCase Objective
Gets the sensitivity with an unknown index

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get sensitivity | Invoke getSensitivity on org.rdk.MotionDetection with index: "INVALID_VALUE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getSensitivity", "params": {"index": "INVALID_VALUE"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_get_sensitivity_without_index"></a>
### TestCase Name
MotionDetection_Get_Sensitivity_Without_Index

### TestCase ID
MD_28

### TestCase Objective
Gets the sensitivity without the index parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get sensitivity | Invoke getSensitivity on org.rdk.MotionDetection<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getSensitivity"}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_is_armed_invalid_index"></a>
### TestCase Name
MotionDetection_Is_Armed_Invalid_Index

### TestCase ID
MD_29

### TestCase Objective
Queries armed state with an unknown index

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Is armed invalid index | Invoke isarmed on org.rdk.MotionDetection with index: "INVALID_VALUE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.isarmed", "params": {"index": "INVALID_VALUE"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_is_armed_without_index"></a>
### TestCase Name
MotionDetection_Is_Armed_Without_Index

### TestCase ID
MD_30

### TestCase Objective
Queries armed state without the index parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Is armed without index | Invoke isarmed on org.rdk.MotionDetection<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.isarmed"}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_no_motion_period_zero_period"></a>
### TestCase Name
MotionDetection_Set_No_Motion_Period_Zero_Period

### TestCase ID
MD_31

### TestCase Objective
Sets the no-motion period to 0, below the documented minimum (must be greater than 0)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set no motion period | Invoke setNoMotionPeriod on org.rdk.MotionDetection with index: "FP_MD", period: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setNoMotionPeriod", "params": {"index": "FP_MD", "period": 0}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_no_motion_period_empty_period"></a>
### TestCase Name
MotionDetection_Set_No_Motion_Period_Empty_Period

### TestCase ID
MD_32

### TestCase Objective
Sets the no-motion period with an empty value

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set no motion period | Invoke setNoMotionPeriod on org.rdk.MotionDetection with index: "FP_MD", period: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setNoMotionPeriod", "params": {"index": "FP_MD", "period": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_no_motion_period_special_chars_period"></a>
### TestCase Name
MotionDetection_Set_No_Motion_Period_Special_Chars_Period

### TestCase ID
MD_33

### TestCase Objective
Sets the no-motion period with special characters

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set no motion period | Invoke setNoMotionPeriod on org.rdk.MotionDetection with index: "FP_MD", period: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setNoMotionPeriod", "params": {"index": "FP_MD", "period": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_no_motion_period_without_period"></a>
### TestCase Name
MotionDetection_Set_No_Motion_Period_Without_Period

### TestCase ID
MD_34

### TestCase Objective
Sets the no-motion period without the period parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set no motion period | Invoke setNoMotionPeriod on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setNoMotionPeriod", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_no_motion_period_invalid_index"></a>
### TestCase Name
MotionDetection_Set_No_Motion_Period_Invalid_Index

### TestCase ID
MD_35

### TestCase Objective
Sets the no-motion period with an unknown index

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set no motion period | Invoke setNoMotionPeriod on org.rdk.MotionDetection with index: "INVALID_VALUE", period: 1800<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setNoMotionPeriod", "params": {"index": "INVALID_VALUE", "period": 1800}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_no_motion_period_without_index"></a>
### TestCase Name
MotionDetection_Set_No_Motion_Period_Without_Index

### TestCase ID
MD_36

### TestCase Objective
Sets the no-motion period without the index parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set no motion period | Invoke setNoMotionPeriod on org.rdk.MotionDetection with period: 1800<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setNoMotionPeriod", "params": {"period": 1800}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_sensitivity_invalid_name"></a>
### TestCase Name
MotionDetection_Set_Sensitivity_Invalid_Name

### TestCase ID
MD_37

### TestCase Objective
Sets the sensitivity with an unsupported name

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set sensitivity | Invoke setSensitivity on org.rdk.MotionDetection with index: "FP_MD", name: "INVALID_VALUE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setSensitivity", "params": {"index": "FP_MD", "name": "INVALID_VALUE"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_sensitivity_empty_name"></a>
### TestCase Name
MotionDetection_Set_Sensitivity_Empty_Name

### TestCase ID
MD_38

### TestCase Objective
Sets the sensitivity with an empty name

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set sensitivity | Invoke setSensitivity on org.rdk.MotionDetection with index: "FP_MD", name: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setSensitivity", "params": {"index": "FP_MD", "name": ""}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_sensitivity_invalid_index"></a>
### TestCase Name
MotionDetection_Set_Sensitivity_Invalid_Index

### TestCase ID
MD_39

### TestCase Objective
Sets the sensitivity with an unknown index

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set sensitivity | Invoke setSensitivity on org.rdk.MotionDetection with index: "INVALID_VALUE", name: "low"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setSensitivity", "params": {"index": "INVALID_VALUE", "name": "low"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_sensitivity_without_index"></a>
### TestCase Name
MotionDetection_Set_Sensitivity_Without_Index

### TestCase ID
MD_40

### TestCase Objective
Sets the sensitivity without the index parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set sensitivity | Invoke setSensitivity on org.rdk.MotionDetection with name: "low"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setSensitivity", "params": {"name": "low"}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_motion_events_active_period_invalid_index"></a>
### TestCase Name
MotionDetection_Set_Motion_Events_Active_Period_Invalid_Index

### TestCase ID
MD_41

### TestCase Objective
Sets the active period with an unknown index

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set motion events active period | Invoke setMotionEventsActivePeriod on org.rdk.MotionDetection with index: "INVALID_VALUE", nowTime: 1234, startTime: 21600, endTime: 71000<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setMotionEventsActivePeriod", "params": {"index": "INVALID_VALUE", "nowTime": 1234, "ranges": [{"startTime": 21600, "endTime": 71000}]}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_motion_events_active_period_without_index"></a>
### TestCase Name
MotionDetection_Set_Motion_Events_Active_Period_Without_Index

### TestCase ID
MD_42

### TestCase Objective
Sets the active period without the index parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set motion events active period | Invoke setMotionEventsActivePeriod on org.rdk.MotionDetection with nowTime: 1234, startTime: 21600, endTime: 71000<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setMotionEventsActivePeriod", "params": {"nowTime": 1234, "ranges": [{"startTime": 21600, "endTime": 71000}]}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_set_motion_events_active_period_out_of_range_nowtime"></a>
### TestCase Name
MotionDetection_Set_Motion_Events_Active_Period_Out_Of_Range_NowTime

### TestCase ID
MD_43

### TestCase Objective
Sets the active period with nowTime above the seconds in a day

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set motion events active period | Invoke setMotionEventsActivePeriod on org.rdk.MotionDetection with index: "FP_MD", nowTime: 999999, startTime: 21600, endTime: 71000<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setMotionEventsActivePeriod", "params": {"index": "FP_MD", "nowTime": 999999, "ranges": [{"startTime": 21600, "endTime": 71000}]}}' http://127.0.0.1:9998/jsonrpc` | API returns an error or `success`: `false` (expected error response for invalid input) |

---

<a id="motiondetection_no_motion_period_set_and_get"></a>
### TestCase Name
MotionDetection_No_Motion_Period_Set_And_Get

### TestCase ID
MD_L2_01

### TestCase Objective
Gets the original no-motion period, sets 1800, verifies with get and reverts

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get no motion period | Invoke getNoMotionPeriod on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getNoMotionPeriod", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `period` is a number of seconds greater than 0 |
| 2 | Set no motion period | Invoke setNoMotionPeriod on org.rdk.MotionDetection with index: "FP_MD", period: 1800<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setNoMotionPeriod", "params": {"index": "FP_MD", "period": 1800}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 3 | Get no motion period | Invoke getNoMotionPeriod on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getNoMotionPeriod", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `period` is `1800` |

---

<a id="motiondetection_arm_is_armed_disarm_lifecycle"></a>
### TestCase Name
MotionDetection_Arm_Is_Armed_Disarm_Lifecycle

### TestCase ID
MD_L2_02

### TestCase Objective
Arms FP_MD, verifies armed state true, disarms and verifies armed state false

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Arm | Invoke arm on org.rdk.MotionDetection with index: "FP_MD", mode: 1<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.arm", "params": {"index": "FP_MD", "mode": 1}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 2 | Is armed after arm | Invoke isarmed on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.isarmed", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `state` is `true` |
| 3 | Disarm | Invoke disarm on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.disarm", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 4 | Is armed after disarm | Invoke isarmed on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.isarmed", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `state` is `false` |

---

<a id="motiondetection_set_active_period_get_active_period"></a>
### TestCase Name
MotionDetection_Set_Active_Period_Get_Active_Period

### TestCase ID
MD_L2_03

### TestCase Objective
Sets an active period, verifies it with get and disables the active period afterwards

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set motion events active period | Invoke setMotionEventsActivePeriod on org.rdk.MotionDetection with index: "FP_MD", nowTime: 1234, startTime: 21600, endTime: 71000<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setMotionEventsActivePeriod", "params": {"index": "FP_MD", "nowTime": 1234, "ranges": [{"startTime": 21600, "endTime": 71000}]}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 2 | Get motion events active period | Invoke getMotionEventsActivePeriod on org.rdk.MotionDetection<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.getMotionEventsActivePeriod"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and each range returned (if any) has integer `startTime` and `endTime` |
| 3 | Set motion events active period | Invoke setMotionEventsActivePeriod on org.rdk.MotionDetection with index: "FP_MD", nowTime: 0, startTime: 0, endTime: 0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.setMotionEventsActivePeriod", "params": {"index": "FP_MD", "nowTime": 0, "ranges": [{"startTime": 0, "endTime": 0}]}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="motiondetection_disarm_then_is_armed_false"></a>
### TestCase Name
MotionDetection_Disarm_Then_Is_Armed_False

### TestCase ID
MD_L2_04

### TestCase Objective
Disarms FP_MD and verifies the detector reports not armed

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Disarm | Invoke disarm on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.disarm", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 2 | Is armed | Invoke isarmed on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.isarmed", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and `state` is `false` |

---

<a id="motiondetection_on_motion_event_armed_mode_motion"></a>
### TestCase Name
MotionDetection_On_Motion_Event_Armed_Mode_Motion

### TestCase ID
MD_L2_05

### TestCase Objective
Arms FP_MD in mode 1 (detect motion), waits for onMotionEvent (requires physical motion in front of the sensor) and validates mode=1, then disarms

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Arm | Invoke arm on org.rdk.MotionDetection with index: "FP_MD", mode: 1<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.arm", "params": {"index": "FP_MD", "mode": 1}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 2 | Listen for motion event event | Listen for `Event_On_Motion_Event` event and wait up to 30 second(s) | Verify that the `ondetectionCheckMotionEventEvent` event is received and validated |
| 3 | Disarm | Invoke disarm on org.rdk.MotionDetection with index: "FP_MD"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.disarm", "params": {"index": "FP_MD"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the onMotionEvent event | Unregister the WebSocket event listener for `onMotionEvent` to stop receiving `onMotionEvent` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.MotionDetection.1.unregister", "params": {"event": "onMotionEvent", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~4 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
