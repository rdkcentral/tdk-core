## TestScript Name
RDKV_CERT_AVS_NativeJS

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [NativeJS_Create_Application_Valid_Params](#nativejs_create_application_valid_params)
   - [NativeJS_Get_Applications](#nativejs_get_applications)
   - [NativeJS_Run_Application_Valid_Params](#nativejs_run_application_valid_params)
   - [NativeJS_Run_JavaScript_Valid_Params](#nativejs_run_javascript_valid_params)
   - [NativeJS_Terminate_Application_Valid_Params](#nativejs_terminate_application_valid_params)
   - [NativeJS_Run_Application_Invalid_Id](#nativejs_run_application_invalid_id)
   - [NativeJS_Run_Application_Without_Id](#nativejs_run_application_without_id)
   - [NativeJS_Run_JavaScript_Invalid_Id](#nativejs_run_javascript_invalid_id)
   - [NativeJS_Terminate_Application_Invalid_Id](#nativejs_terminate_application_invalid_id)
   - [NativeJS_Terminate_Application_Without_Id](#nativejs_terminate_application_without_id)
   - [NativeJS_Application_Lifecycle](#nativejs_application_lifecycle)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **NativeJS** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.NativeJS` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_NativeJS_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of NativeJS Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NativeJS"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate NativeJS Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.NativeJS"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of NativeJS Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.NativeJS"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

## Test Cases

<a id="nativejs_create_application_valid_params"></a>
### TestCase Name
NativeJS_Create_Application_Valid_Params

### TestCase ID
NJS_01

### TestCase Objective
Creates a NativeJS application with empty options and terminates it

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Create application | Invoke createApplication on org.rdk.NativeJS with options: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.createApplication", "params": {"options": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and the application `id` is returned |
| 2 | Terminate application | Invoke terminateApplication on org.rdk.NativeJS with id: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.terminateApplication", "params": {"id": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="nativejs_get_applications"></a>
### TestCase Name
NativeJS_Get_Applications

### TestCase ID
NJS_02

### TestCase Objective
Gets details of existing NativeJS applications

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get applications | Invoke getApplications on org.rdk.NativeJS<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.getApplications"}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="nativejs_run_application_valid_params"></a>
### TestCase Name
NativeJS_Run_Application_Valid_Params

### TestCase ID
NJS_03

### TestCase Objective
Creates an application, runs it with a URL and terminates it

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Create application | Invoke createApplication on org.rdk.NativeJS with options: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.createApplication", "params": {"options": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and the application `id` is returned |
| 2 | Run application | Invoke runApplication on org.rdk.NativeJS with id: "<result_step_1>", url: "about:blank"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.runApplication", "params": {"id": "<result_step_1>", "url": "about:blank"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 3 | Terminate application | Invoke terminateApplication on org.rdk.NativeJS with id: "<result_step_1>" (wait 3 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.terminateApplication", "params": {"id": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="nativejs_run_javascript_valid_params"></a>
### TestCase Name
NativeJS_Run_JavaScript_Valid_Params

### TestCase ID
NJS_04

### TestCase Objective
Creates an application, runs JavaScript code in it and terminates it. Visible UI effect needs manual verification

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Create application | Invoke createApplication on org.rdk.NativeJS with options: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.createApplication", "params": {"options": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and the application `id` is returned |
| 2 | Run application | Invoke runApplication on org.rdk.NativeJS with id: "<result_step_1>", url: "about:blank"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.runApplication", "params": {"id": "<result_step_1>", "url": "about:blank"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 3 | Run java script | Invoke runJavaScript on org.rdk.NativeJS with id: "<result_step_1>", code: "var a = 1;"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.runJavaScript", "params": {"id": "<result_step_1>", "code": "var a = 1;"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 4 | Terminate application | Invoke terminateApplication on org.rdk.NativeJS with id: "<result_step_1>" (wait 3 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.terminateApplication", "params": {"id": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="nativejs_terminate_application_valid_params"></a>
### TestCase Name
NativeJS_Terminate_Application_Valid_Params

### TestCase ID
NJS_05

### TestCase Objective
Creates an application and terminates it

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Create application | Invoke createApplication on org.rdk.NativeJS with options: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.createApplication", "params": {"options": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and the application `id` is returned |
| 2 | Terminate application | Invoke terminateApplication on org.rdk.NativeJS with id: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.terminateApplication", "params": {"id": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |

---

<a id="nativejs_run_application_invalid_id"></a>
### TestCase Name
NativeJS_Run_Application_Invalid_Id

### TestCase ID
NJS_06

### TestCase Objective
Runs an application with a non-existent id

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Run application | Invoke runApplication on org.rdk.NativeJS with id: 99999, url: "about:blank"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.runApplication", "params": {"id": 99999, "url": "about:blank"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="nativejs_run_application_without_id"></a>
### TestCase Name
NativeJS_Run_Application_Without_Id

### TestCase ID
NJS_07

### TestCase Objective
Runs an application without the id parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Run application | Invoke runApplication on org.rdk.NativeJS with url: "about:blank"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.runApplication", "params": {"url": "about:blank"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="nativejs_run_javascript_invalid_id"></a>
### TestCase Name
NativeJS_Run_JavaScript_Invalid_Id

### TestCase ID
NJS_08

### TestCase Objective
Runs JavaScript code with a non-existent application id

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Run java script | Invoke runJavaScript on org.rdk.NativeJS with id: 99999, code: "var a = 1;"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.runJavaScript", "params": {"id": 99999, "code": "var a = 1;"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="nativejs_terminate_application_invalid_id"></a>
### TestCase Name
NativeJS_Terminate_Application_Invalid_Id

### TestCase ID
NJS_09

### TestCase Objective
Terminates an application with a non-existent id

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate application | Invoke terminateApplication on org.rdk.NativeJS with id: 99999<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.terminateApplication", "params": {"id": 99999}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="nativejs_terminate_application_without_id"></a>
### TestCase Name
NativeJS_Terminate_Application_Without_Id

### TestCase ID
NJS_10

### TestCase Objective
Terminates an application without the id parameter

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Terminate application | Invoke terminateApplication on org.rdk.NativeJS<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.terminateApplication"}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

---

<a id="nativejs_application_lifecycle"></a>
### TestCase Name
NativeJS_Application_Lifecycle

### TestCase ID
NJS_L2_01

### TestCase Objective
Create, run, execute JavaScript, then terminate; operating on the terminated id must fail

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Create application | Invoke createApplication on org.rdk.NativeJS with options: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.createApplication", "params": {"options": ""}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` and the application `id` is returned |
| 2 | Run application | Invoke runApplication on org.rdk.NativeJS with id: "<result_step_1>", url: "about:blank"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.runApplication", "params": {"id": "<result_step_1>", "url": "about:blank"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 3 | Run java script | Invoke runJavaScript on org.rdk.NativeJS with id: "<result_step_1>", code: "var a = 1;"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.runJavaScript", "params": {"id": "<result_step_1>", "code": "var a = 1;"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 4 | Terminate application | Invoke terminateApplication on org.rdk.NativeJS with id: "<result_step_1>" (wait 3 second(s) before invoking)<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.terminateApplication", "params": {"id": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure `success` is `true` |
| 5 | Terminate application | Invoke terminateApplication on org.rdk.NativeJS with id: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.NativeJS.1.terminateApplication", "params": {"id": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Ensure the API returns an error whose message matches one of `ERROR_GENERAL` or `success` as `false` |

## Plugin Post-conditions

_No plugin-level post-conditions defined_

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~1 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
