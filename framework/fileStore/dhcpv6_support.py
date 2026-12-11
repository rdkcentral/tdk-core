#########################################################################
# If not stated otherwise in this file or this component's Licenses.txt
# file the following copyright and licenses apply:
#
# Copyright 2026 RDK Management
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
##########################################################################

import configparser
from decimal import Decimal, InvalidOperation
import ipaddress
import json
import os
import posixpath
import re
import shlex
import uuid


DHCPV6_INTEGER_FIELDS = {
    "SIMULATOR_SSH_PORT": (1, 65535),
    "PACKET_ANALYZER_SSH_PORT": (1, 65535),
    "DUT_SSH_PORT": (1, 65535),
    "SIMULATOR_RA_ROUTER_LIFETIME": (1, 65535),
    "DHCPV6_OUTAGE_OBSERVE_SEC": (1, None),
    "DHCPV6_RECOVERY_OBSERVE_SEC": (1, None),
    "SLAAC_WAIT_SEC": (1, None),
    "DHCPV6_SERVER_POOL_INSTANCE": (1, None),
    "DHCPV6_CLIENT_INSTANCE": (1, None),
}
DHCPV6_NETWORK_FIELDS = (
    "SIMULATOR_IA_NA_POOL", "SIMULATOR_PD_POOL", "SIMULATOR_RA_PREFIX",
)
DHCPV6_PATH_FIELDS = (
    "SIMULATOR_SCRIPT_LOCATION", "SIMULATOR_DIB_CONF", "SIMULATOR_RADVD_CONF",
    "SIMULATOR_PCAP_PATH", "PCAP_DIR", "PACKET_ANALYZER_TOOL_LOCATION",
    "PACKET_ANALYZER_PCAP_DIR", "DUT_PCAP_PATH", "ETHLAN_PCAP_PATH",
    "WLAN_PCAP_PATH", "DHCP_CLIENT_DIR",
)
DHCPV6_CONFIG_ATTRIBUTES = (
    "simulator_username", "simulator_password", "simulator_ip",
    "simulator_ssh_port", "simulator_script_location", "simulator_dib_conf",
    "simulator_ia_na_pool", "simulator_pd_pool", "simulator_radvd_conf",
    "simulator_ra_prefix", "simulator_ra_router_lifetime",
    "simulator_pcap_path", "simulator_lan_interface",
    "packet_analyzer_username", "packet_analyzer_password",
    "packet_analyzer_ip", "packet_analyzer_ssh_port", "pcap_dir",
    "packet_analyzer_tool_location", "packet_analyzer_pcap_dir",
    "dut_ip", "dut_username", "dut_password", "dut_ssh_port",
    "dut_pcap_path", "dut_wan_interface", "dut_lan_interface",
    "lan_ip", "lan_username", "lan_password", "lan_ssh_port",
    "lan_script", "lan_interface", "wlan_ip", "wlan_username",
    "wlan_password", "wlan_ssh_port", "wlan_script", "wlan_interface",
    "mlo_enable", "mlo_ssid", "mlo_password",
    "dhcpv6_pd_prefix_param", "dhcpv6_pd_preferred_lifetime_param",
    "dhcpv6_pd_valid_lifetime_param", "dhcpv6_active_prefix_param",
    "dhcpv6_server_pool_instance", "dhcpv6_client_instance",
    "dhcp_client_dir", "dhcpv6_lan_ra_max_interval_param",
    "dhcpv6_lan_ra_default_lifetime_param", "dhcpv6_outage_observe_sec",
    "dhcpv6_recovery_observe_sec", "wan_ipv6_target", "lan_ipv6_target",
    "ethlan_pcap_path", "wlan_pcap_path", "slaac_wait_sec",
)
device_config = {}
active_device_name = None


def log_action(text):
    # Function Name: Log Action
    # Syntax      : log_action(text)
    # Description : Print an action log immediately without buffering it across test steps.
    # Parameters  : text
    # Return Value: Function result
    print(text, flush=True)


def script_output_text(output):
    # Function Name: Script Output Text
    # Syntax      : script_output_text(output)
    # Description : Strip OUTPUT:/DETAIL: protocol markers from testbed script output for display.
    # Parameters  : output
    # Return Value: (text, marker_failed); the status is shown once in the OUTPUT header
    lines = []
    marker_failed = False
    for line in output.splitlines():
        stripped = line.strip()
        if stripped in ("OUTPUT:SUCCESS", "OUTPUT:FAILURE"):
            marker_failed = stripped == "OUTPUT:FAILURE"
            continue
        lines.append(stripped[len("DETAIL:"):] if stripped.startswith("DETAIL:") else line)
    return "\n".join(lines), marker_failed


def parse_dhcpv6_config(section):
    # Function Name: Parse Dhcpv6 Config
    # Syntax      : parse_dhcpv6_config(section)
    # Description : Parse DHCPv6 settings and assign each supported setting to a module global.
    # Parameters  : section
    # Return Value: Function result
    global device_config, active_device_name
    global simulator_username
    global simulator_password
    global simulator_ip
    global simulator_ssh_port
    global simulator_script_location
    global simulator_dib_conf
    global simulator_ia_na_pool
    global simulator_pd_pool
    global simulator_radvd_conf
    global simulator_ra_prefix
    global simulator_ra_router_lifetime
    global simulator_pcap_path
    global simulator_lan_interface
    global packet_analyzer_username
    global packet_analyzer_password
    global packet_analyzer_ip
    global packet_analyzer_ssh_port
    global pcap_dir
    global packet_analyzer_tool_location
    global packet_analyzer_pcap_dir
    global dut_ip
    global dut_username
    global dut_password
    global dut_ssh_port
    global dut_pcap_path
    global dut_wan_interface
    global dut_lan_interface
    global lan_ip
    global lan_username
    global lan_password
    global lan_ssh_port
    global lan_script
    global lan_interface
    global wlan_ip
    global wlan_username
    global wlan_password
    global wlan_ssh_port
    global wlan_script
    global wlan_interface
    global mlo_enable
    global mlo_ssid
    global mlo_password
    global dhcpv6_pd_prefix_param
    global dhcpv6_pd_preferred_lifetime_param
    global dhcpv6_pd_valid_lifetime_param
    global dhcpv6_active_prefix_param
    global dhcpv6_server_pool_instance
    global dhcpv6_client_instance
    global dhcp_client_dir
    global dhcpv6_lan_ra_max_interval_param
    global dhcpv6_lan_ra_default_lifetime_param
    global dhcpv6_outage_observe_sec
    global dhcpv6_recovery_observe_sec
    global wan_ipv6_target
    global lan_ipv6_target
    global ethlan_pcap_path
    global wlan_pcap_path
    global slaac_wait_sec

    # Keep these bindings explicit for migration into tdkbE2EUtility.parseDeviceConfig.
    _clear_active_device_config()
    values = {key.upper(): value.strip() for key, value in section.items()}
    for key, (minimum, maximum) in DHCPV6_INTEGER_FIELDS.items():
        if values.get(key):
            values[key] = str(configured_integer(values, key, minimum=minimum, maximum=maximum))
    for key in DHCPV6_NETWORK_FIELDS:
        if values.get(key):
            configured_network(values, key)
    for key in DHCPV6_PATH_FIELDS:
        if values.get(key):
            values[key] = configured_path(values, key)
    for key in ("SIMULATOR_LAN_INTERFACE", "DUT_WAN_INTERFACE", "DUT_LAN_INTERFACE"):
        if values.get(key):
            value = values[key].strip('"')
            if not re.fullmatch(r"[A-Za-z0-9_.:-]+", value):
                raise ValueError(f"Invalid {key}: expected a Linux interface name")
            values[key] = value
    for key in ("WAN_IPV6_TARGET", "LAN_IPV6_TARGET"):
        if values.get(key):
            try:
                ipaddress.IPv6Address(values[key])
            except ValueError as error:
                raise ValueError(f"Invalid {key}: expected an IPv6 address") from error
    for key in (
        "DHCPV6_PD_PREFIX_PARAM", "DHCPV6_PD_PREFERRED_LIFETIME_PARAM",
        "DHCPV6_PD_VALID_LIFETIME_PARAM", "DHCPV6_ACTIVE_PREFIX_PARAM",
        "DHCPV6_LAN_RA_MAX_INTERVAL_PARAM", "DHCPV6_LAN_RA_DEFAULT_LIFETIME_PARAM",
    ):
        if values.get(key) and not re.fullmatch(r"Device\.[A-Za-z0-9_.-]+", values[key]):
            raise ValueError(f"Invalid {key}: expected a TR-181 Device parameter")

    simulator_username = values.get("SIMULATOR_USERNAME", "")
    simulator_password = values.get("SIMULATOR_PASSWORD", "")
    simulator_ip = values.get("SIMULATOR_IP", "")
    simulator_ssh_port = values.get("SIMULATOR_SSH_PORT", "")
    simulator_script_location = values.get("SIMULATOR_SCRIPT_LOCATION", "")
    simulator_dib_conf = values.get("SIMULATOR_DIB_CONF", "")
    simulator_ia_na_pool = values.get("SIMULATOR_IA_NA_POOL", "")
    simulator_pd_pool = values.get("SIMULATOR_PD_POOL", "")
    simulator_radvd_conf = values.get("SIMULATOR_RADVD_CONF", "")
    simulator_ra_prefix = values.get("SIMULATOR_RA_PREFIX", "")
    simulator_ra_router_lifetime = values.get("SIMULATOR_RA_ROUTER_LIFETIME", "")
    simulator_pcap_path = values.get("SIMULATOR_PCAP_PATH", "")
    simulator_lan_interface = values.get("SIMULATOR_LAN_INTERFACE", "")
    packet_analyzer_username = values.get("PACKET_ANALYZER_USERNAME", "")
    packet_analyzer_password = values.get("PACKET_ANALYZER_PASSWORD", "")
    packet_analyzer_ip = values.get("PACKET_ANALYZER_IP", "")
    packet_analyzer_ssh_port = values.get("PACKET_ANALYZER_SSH_PORT", "")
    pcap_dir = values.get("PCAP_DIR", "")
    packet_analyzer_tool_location = values.get("PACKET_ANALYZER_TOOL_LOCATION", "")
    packet_analyzer_pcap_dir = values.get("PACKET_ANALYZER_PCAP_DIR", "")
    dut_ip = values.get("DUT_IP", "")
    dut_username = values.get("DUT_USERNAME", "")
    dut_password = values.get("DUT_PASSWORD", "")
    dut_ssh_port = values.get("DUT_SSH_PORT", "")
    dut_pcap_path = values.get("DUT_PCAP_PATH", "")
    dut_wan_interface = values.get("DUT_WAN_INTERFACE", "")
    dut_lan_interface = values.get("DUT_LAN_INTERFACE", "")
    lan_ip = values.get("LAN_IP", "")
    lan_username = values.get("LAN_USERNAME", "")
    lan_password = values.get("LAN_PASSWORD", "")
    lan_ssh_port = values.get("LAN_SSH_PORT", "")
    lan_script = values.get("LAN_SCRIPT", "")
    lan_interface = values.get("LAN_INTERFACE", "")
    wlan_ip = values.get("WLAN_IP", "")
    wlan_username = values.get("WLAN_USERNAME", "")
    wlan_password = values.get("WLAN_PASSWORD", "")
    wlan_ssh_port = values.get("WLAN_SSH_PORT", "")
    wlan_script = values.get("WLAN_SCRIPT", "")
    wlan_interface = values.get("WLAN_INTERFACE", "")
    mlo_enable = values.get("MLO_ENABLE", "")
    mlo_ssid = values.get("MLO_SSID", "")
    mlo_password = values.get("MLO_PASSWORD", "")
    dhcpv6_pd_prefix_param = values.get("DHCPV6_PD_PREFIX_PARAM", "")
    dhcpv6_pd_preferred_lifetime_param = values.get("DHCPV6_PD_PREFERRED_LIFETIME_PARAM", "")
    dhcpv6_pd_valid_lifetime_param = values.get("DHCPV6_PD_VALID_LIFETIME_PARAM", "")
    dhcpv6_active_prefix_param = values.get("DHCPV6_ACTIVE_PREFIX_PARAM", "")
    dhcpv6_server_pool_instance = values.get("DHCPV6_SERVER_POOL_INSTANCE", "")
    dhcpv6_client_instance = values.get("DHCPV6_CLIENT_INSTANCE", "")
    dhcp_client_dir = values.get("DHCP_CLIENT_DIR", "")
    dhcpv6_lan_ra_max_interval_param = values.get("DHCPV6_LAN_RA_MAX_INTERVAL_PARAM", "")
    dhcpv6_lan_ra_default_lifetime_param = values.get("DHCPV6_LAN_RA_DEFAULT_LIFETIME_PARAM", "")
    dhcpv6_outage_observe_sec = values.get("DHCPV6_OUTAGE_OBSERVE_SEC", "")
    dhcpv6_recovery_observe_sec = values.get("DHCPV6_RECOVERY_OBSERVE_SEC", "")
    wan_ipv6_target = values.get("WAN_IPV6_TARGET", "")
    lan_ipv6_target = values.get("LAN_IPV6_TARGET", "")
    ethlan_pcap_path = values.get("ETHLAN_PCAP_PATH", "")
    wlan_pcap_path = values.get("WLAN_PCAP_PATH", "")
    slaac_wait_sec = values.get("SLAAC_WAIT_SEC") or "30"
    device_config = values
    return values


def parse_device_config_file(config_path, device_name):
    # Function Name: Parse Device Config File
    # Syntax      : parse_device_config_file(config_path, device_name)
    # Description : Parse one named config section without depending on TDK framework objects.
    # Parameters  : config_path, device_name
    # Return Value: Function result
    global active_device_name
    config_path = os.fspath(config_path)
    config = configparser.ConfigParser()
    if not config.read(config_path):
        raise ValueError("Unable to read active device configuration: " + config_path)
    section_name = device_name + ".config"
    if not config.has_section(section_name):
        raise ValueError("Active device configuration section is missing")
    values = parse_dhcpv6_config(config[section_name])
    active_device_name = device_name
    return values


def _clear_active_device_config():
    # Function Name: Clear Active Device Config
    # Syntax      : _clear_active_device_config()
    # Description : Performs clear active device config.
    # Parameters  : None
    # Return Value: Function result
    global active_device_name, device_config
    for attribute in DHCPV6_CONFIG_ATTRIBUTES:
        globals().pop(attribute, None)
    active_device_name = None
    device_config = {}


def configured_integer(section, key, default=None, minimum=1, maximum=None):
    # Function Name: Configured Integer
    # Syntax      : configured_integer(section, key, default=None, minimum=1, maximum=None)
    # Description : Read a bounded integer without test-script configuration parsing.
    # Parameters  : section, key, default, minimum, maximum
    # Return Value: Function result
    value = section.get(key, str(default) if default is not None else "").strip()
    if not value:
        raise ValueError("Configure " + key + " in the active TDK device config")
    try:
        number = int(value)
    except ValueError as error:
        raise ValueError(f"Invalid {key}: expected an integer") from error
    if number < minimum or (maximum is not None and number > maximum):
        raise ValueError(f"Invalid {key}: value is outside the permitted range")
    return number


def configured_network(section, key):
    # Function Name: Configured Network
    # Syntax      : configured_network(section, key)
    # Description : Return a validated IPv6 pool/prefix for the current device.
    # Parameters  : section, key
    # Return Value: a validated IPv6 pool/prefix for the current device
    try:
        return ipaddress.IPv6Network(configured(section, key), strict=False)
    except ValueError as error:
        raise ValueError(f"Invalid IPv6 network configuration for {key}: {error}") from error


def configured_path(section, key, required=True):
    # Function Name: Configured Path
    # Syntax      : configured_path(section, key, required=True)
    # Description : Normalize a remote POSIX path, including the optional client workdir.
    # Parameters  : section, key, required
    # Return Value: Function result
    value = section.get(key, "").strip()
    if not value and not required:
        return ""
    if not value:
        raise ValueError("Configure " + key + " in the active TDK device config")
    if not value.startswith("/") or any(char in value for char in ("\0", "\r", "\n")):
        raise ValueError(f"Invalid {key}: expected an absolute remote POSIX path")
    return posixpath.normpath(value)


def execute_dut_step(step_obj, command):
    # Function Name: Execute Dut Step
    # Syntax      : execute_dut_step(step_obj, command)
    # Description : Reuse the existing sysutil utility without importing it in test scripts.
    # Parameters  : step_obj, command
    # Return Value: Function result
    from tdkutility import doSysutilExecuteCommand

    return doSysutilExecuteCommand(step_obj, command)


def run_dut_command(library, command, description=None):
    # Function Name: Run Dut Command
    # Syntax      : run_dut_command(library, command, description=None)
    # Description : Execute a DUT sysutil primitive, retaining its step for result reporting.
    # Parameters  : library, command, description
    # Return Value: Function result
    log_action(f"COMMAND [DUT]: {command}")
    if description is None:
        step_obj = library.createTestStep("ExecuteCmd")
    else:
        step_obj = library.createTestStep("ExecuteCmd", description)
    result, details = execute_dut_step(step_obj, command)
    log_action(f"OUTPUT [{result}]: {details}")
    return step_obj, result, details


def create_result_step(library, description):
    # Function Name: Create Result Step
    # Syntax      : create_result_step(library, description)
    # Description : Initialize an executed primitive before saving a client-side result.
    # Parameters  : library, description
    # Return Value: Function result
    step_obj, result, details = run_dut_command(library, "true", description)
    if result != "SUCCESS":
        raise RuntimeError("Unable to initialize TDK result step: " + details)
    return step_obj


def get_tr181_value(step_obj, parameter):
    # Function Name: Get Tr181 Value
    # Syntax      : get_tr181_value(step_obj, parameter)
    # Description : Read a TR-181 value using the framework utility and log its result.
    # Parameters  : step_obj, parameter
    # Return Value: Function result
    from tdkutility import getTR181Value

    log_action(f"TR181 GET: {parameter}")
    result, value = getTR181Value(step_obj, parameter)
    log_action(f"TR181 GET OUTPUT [{result}]: {value}")
    return result, value


def set_tr181_value(step_obj, parameter, value, value_type):
    # Function Name: Set Tr181 Value
    # Syntax      : set_tr181_value(step_obj, parameter, value, value_type)
    # Description : Set a TR-181 value using the framework utility and log its result.
    # Parameters  : step_obj, parameter, value, value_type
    # Return Value: Function result
    from tdkutility import setTR181Value

    log_action(f"TR181 SET: {parameter} = {value} ({value_type})")
    result, details = setTR181Value(step_obj, parameter, value, value_type)
    log_action(f"TR181 SET OUTPUT [{result}]: {details}")
    return result, details


def read_tr181_parameter(library, parameter, mark_result=True, coerce_value=True):
    # Function Name: Read Tr181 Parameter
    # Syntax      : read_tr181_parameter(library, parameter, mark_result=True, coerce_value=True)
    # Description : Create a TR-181 read step, retaining each test's reporting convention.
    # Parameters  : library, parameter, mark_result, coerce_value
    # Return Value: Function result
    step_obj = library.createTestStep("TDKB_TR181Stub_Get")
    result, value = get_tr181_value(step_obj, parameter)
    value = str(value).strip() if coerce_value else value.strip()
    if mark_result:
        step_obj.setResultStatus("SUCCESS" if result == "SUCCESS" else "FAILURE")
    return step_obj, result, value


def status_text(ok):
    # Function Name: Status Text
    # Syntax      : status_text(ok)
    # Description : Translate a utility check to the framework result status.
    # Parameters  : ok
    # Return Value: Function result
    return "SUCCESS" if ok else "FAILURE"


def in_network(prefix, network):
    # Function Name: In Network
    # Syntax      : in_network(prefix, network)
    # Description : Check a runtime delegated prefix against the configured IPv6 pool.
    # Parameters  : prefix, network
    # Return Value: Function result
    try:
        return ipaddress.IPv6Network(prefix.strip(), strict=False).subnet_of(network)
    except (ValueError, TypeError) as error:
        print(f"Invalid delegated prefix: {error}")
        return False


def read_prefix_metrics(library, section, when, step=1):
    # Function Name: Read Prefix Metrics
    # Syntax      : read_prefix_metrics(library, section, when, step=1)
    # Description : Read and report delegated prefix metrics, returning the next step number.
    # Parameters  : library, section, when, step
    # Return Value: ing the next step number
    parameters = (
        ("prefix", configured(section, "DHCPV6_PD_PREFIX_PARAM")),
        ("preferred lifetime", configured(section, "DHCPV6_PD_PREFERRED_LIFETIME_PARAM")),
        ("valid lifetime", configured(section, "DHCPV6_PD_VALID_LIFETIME_PARAM")),
    )
    values = {}
    all_reads_ok = True
    for label, parameter in parameters:
        print(f"\nTEST STEP {step}: Read delegated {label} {when}.")
        print(f"EXPECTED RESULT {step}: {label.capitalize()} is available through TR-181.")
        step_obj = library.createTestStep("TDKB_TR181Stub_Get")
        result, value = get_tr181_value(step_obj, parameter)
        read_ok = result == "SUCCESS" and bool(value.strip())
        print(f"ACTUAL RESULT {step}: {result} ({value})")
        print(f"[TEST EXECUTION RESULT] : {status_text(read_ok)}\n")
        step_obj.setResultStatus(status_text(read_ok))
        step += 1
        all_reads_ok = all_reads_ok and read_ok
        values[label] = value.strip()
    if not all_reads_ok:
        return False, values, step
    try:
        values["network"] = ipaddress.IPv6Network(values["prefix"], strict=False)
        values["preferred lifetime"] = int(values["preferred lifetime"])
        values["valid lifetime"] = int(values["valid lifetime"])
    except ValueError as error:
        print(f"Invalid delegated prefix metrics: {error}")
        return False, values, step
    values["valid"] = values["preferred lifetime"] > 0 and values["valid lifetime"] > 0
    return values["valid"], values, step


def initialize_client_config(library):
    # Function Name: Initialize Client Config
    # Syntax      : initialize_client_config(library)
    # Description : Initialize framework clients, failing before opening a misconfigured session.
    # Parameters  : library
    # Return Value: Function result
    _clear_active_device_config()
    import tdkbE2EUtility

    if tdkbE2EUtility.parseDeviceConfig(library) != "SUCCESS":
        raise RuntimeError("Unable to initialize the TDK E2E client configuration")
    return load_device_config(library)


def load_device_config(library):
    # Function Name: Load Device Configuration
    # Syntax      : load_device_config(library)
    # Description : Loads the active TDK device configuration for DHCPv6 tests.
    # Parameters  : library - configured TDK scripting library object
    # Return Value: normalized per-device configuration mapping
    _clear_active_device_config()
    import tdkbE2EUtility
    details = library.getDeviceDetails()
    device_name = details.get("devicename")
    if not device_name:
        raise ValueError("TDK device name is unavailable")
    config_path = os.path.join(
        os.path.dirname(os.path.realpath(tdkbE2EUtility.__file__)),
        "tdkbDeviceConfig",
        device_name + ".config",
    )
    return parse_device_config_file(config_path, device_name)


def connect_client(source="LAN"):
    # Function Name: Connect Client
    # Syntax      : connect_client(source='LAN')
    # Description : Open the existing framework client session without changing E2EUtility.
    # Parameters  : source
    # Return Value: Function result
    import tdkbE2EUtility

    if source not in ("LAN", "WLAN", "WAN"):
        raise ValueError("Unsupported framework client: " + source)
    return tdkbE2EUtility.clientConnect(source)


def disconnect_client():
    # Function Name: Disconnect Client
    # Syntax      : disconnect_client()
    # Description : Close the framework session, leaving Wi-Fi association unchanged.
    # Parameters  : None
    # Return Value: Function result
    import tdkbE2EUtility

    return tdkbE2EUtility.clientDisconnect()


def connect_wifi_client(ssid, password, interface):
    # Function Name: Connect Wifi Client
    # Syntax      : connect_wifi_client(ssid, password, interface)
    # Description : Associate Wi-Fi and open its framework session using existing helpers.
    # Parameters  : ssid, password, interface
    # Return Value: Function result
    import tdkbE2EUtility

    return tdkbE2EUtility.wlanConnectWifiSsid(ssid, password, interface)


def disconnect_wifi_client(interface):
    # Function Name: Disconnect Wifi Client
    # Syntax      : disconnect_wifi_client(interface)
    # Description : Disconnect Wi-Fi through the existing framework utility.
    # Parameters  : interface
    # Return Value: Function result
    import tdkbE2EUtility

    return tdkbE2EUtility.wlanDisconnectWifiSsid(interface)


def client_session_active():
    # Function Name: Client Session Active
    # Syntax      : client_session_active()
    # Description : Report session activity without exposing framework globals to tests.
    # Parameters  : None
    # Return Value: Function result
    import tdkbE2EUtility

    return bool(tdkbE2EUtility.isSessionActive)


def configured(section, key):
    # Function Name: Read Required Configuration
    # Syntax      : configured(section, key)
    # Description : Returns a populated configuration value.
    # Parameters  : section - active device configuration; key - option name
    # Return Value: configured value or raises ValueError
    value = section.get(key, "").strip()
    if not value:
        raise ValueError("Configure " + key + " in the active TDK device config")
    return value


def capture_paths(section, test_name, *sources):
    # Function Name: Build Runtime Capture Paths
    # Syntax      : capture_paths(section, test_name, *sources)
    # Description : Derives unique capture, PID, log, and Packet Analyzer paths from device config.
    # Parameters  : Active device config and current test-case name
    # Return Value: Mapping of capture source to its runtime paths
    test_id = re.sub(r"[^A-Za-z0-9_-]", "_", test_name).strip("_")
    if not test_id:
        raise ValueError("A valid test name is required to build capture paths")
    run_id = uuid.uuid4().hex
    analyzer_dir = configured(section, "PACKET_ANALYZER_PCAP_DIR")
    source_configs = {
        "SIMULATOR": "SIMULATOR_PCAP_PATH",
        "DUT": "DUT_PCAP_PATH",
        "LAN": "ETHLAN_PCAP_PATH",
        "WLAN": "WLAN_PCAP_PATH",
    }
    if not sources:
        raise ValueError("At least one capture source is required")
    paths = {}
    for source in sources:
        if source not in source_configs:
            raise ValueError("Unsupported capture source: " + source)
        config_key = source_configs[source]
        configured_path = configured(section, config_key)
        base, extension = posixpath.splitext(configured_path)
        if extension.lower() != ".pcap":
            raise ValueError(config_key + " must specify a .pcap file")
        short_id = run_id[:8]
        filename = posixpath.basename(base) + "_" + test_id + "_" + short_id + extension
        pcap = base + "_" + short_id + extension
        paths[source] = {
            "pcap": pcap,
            "pid": pcap + ".pid",
            "log": pcap + ".log",
            "analyzer": posixpath.join(analyzer_dir, filename),
        }
    return paths


def clean_ssh_output(text):
    # Function Name: Clean SSH Output
    # Syntax      : clean_ssh_output(text)
    # Description : Removes the echoed command, host-key warnings, password prompts and scp progress lines.
    # Parameters  : Raw terminal output
    # Return Value: cleaned output string
    text = text.replace("\r", "")
    parts = re.split(r"__TDK_DHCPV6_RC__=%s\\n' \$\?", text, maxsplit=1)
    if len(parts) == 2:
        text = parts[1]
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if (
            not stripped
            or stripped.startswith("Warning: Permanently added")
            or re.search(r"\s\d+%\s", stripped)
            or re.fullmatch(r"\S+@\S+'s", stripped)
            or stripped.lower().endswith("password:")
        ):
            continue
        lines.append(stripped)
    return "\n".join(lines)


def ssh_device_name(host):
    # Function Name: Ssh Device Name
    # Syntax      : ssh_device_name(host)
    # Description : Identify the configured device receiving an SSH command.
    # Parameters  : host
    # Return Value: Function result
    names = [
        name for key, name in (
            ("SIMULATOR_IP", "SIMULATOR"),
            ("PACKET_ANALYZER_IP", "PCAP ANALYZER"),
        ) if device_config.get(key) == host
    ]
    return " / ".join(names) or "SSH"


def run_ssh_command(host, username, password, port, command, inner_password=None, script_output=False):
    # Function Name: Run SSH Command
    # Syntax      : run_ssh_command(host, username, password, port, command, inner_password=None)
    # Description : Runs a command over SSH, printing the command and its cleaned output.
    #               inner_password answers prompts raised by a nested ssh/scp in the command.
    #               script_output hides the testbed script's OUTPUT:/DETAIL: markers when printing.
    # Parameters  : Connection values, remote shell command, optional nested password
    # Return Value: (success, output)
    log_action(f"COMMAND [{ssh_device_name(host)} {username}@{host}:{port}]: {command}")
    ok, output = _ssh_exec(host, username, password, port, command, inner_password)
    output = clean_ssh_output(output)
    shown, shown_ok = output, ok
    if script_output:
        shown, marker_failed = script_output_text(output)
        shown_ok = ok and not marker_failed
    label = "SUCCESS" if shown_ok else "FAILURE"
    log_action(f"OUTPUT [{label}]:\n{shown}" if shown else f"OUTPUT [{label}]: (no output)")
    return (shown_ok, shown) if script_output else (ok, output)


def connect_ssh_device(host, username, password, port):
    # Function Name: Connect Ssh Device
    # Syntax      : connect_ssh_device(host, username, password, port)
    # Description : Open a managed non-client SSH connection; callers must disconnect it.
    # Parameters  : host, username, password, port
    # Return Value: Function result
    import pexpect
    from pexpect import pxssh

    device_names = [
        name for key, name in (
            ("SIMULATOR_IP", "Simulator"),
            ("PACKET_ANALYZER_IP", "PCAP Analyzer"),
        ) if device_config.get(key) == host
    ]
    device_name = " / ".join(device_names) or "SSH device"
    destination = f"{device_name} [{username}@{host}:{port}]"
    session = pxssh.pxssh(options={
        "StrictHostKeyChecking": "no",
        "UserKnownHostsFile": "/dev/null",
        "PubkeyAuthentication": "no",
    })
    try:
        if not session.login(host, username, password or None, port=int(port), login_timeout=30):
            raise pxssh.ExceptionPxssh("SSH login did not establish a session")
    except (pxssh.ExceptionPxssh, pexpect.TIMEOUT, pexpect.EOF, ValueError) as error:
        log_action(f"SSH: Connection failed to {destination}: {error}")
        session.close()
        raise
    log_action(f"SSH: Connected to {destination}")
    return session


def connect_simulator(section):
    # Function Name: Connect Simulator
    # Syntax      : connect_simulator(section)
    # Description : Connect with the locally parsed Simulator credentials and SSH port.
    # Parameters  : section
    # Return Value: Function result
    return connect_ssh_device(
        configured(section, "SIMULATOR_IP"),
        configured(section, "SIMULATOR_USERNAME"),
        section.get("SIMULATOR_PASSWORD", ""),
        configured_integer(section, "SIMULATOR_SSH_PORT", maximum=65535),
    )


def disconnect_device(session):
    # Function Name: Disconnect Device
    # Syntax      : disconnect_device(session)
    # Description : Release a Simulator/Analyzer SSH session owned by the support utility.
    # Parameters  : session
    # Return Value: Function result
    if session.closed is False:
        try:
            session.logout()
        finally:
            session.close()


def _ssh_exec(host, username, password, port, command, inner_password=None):
    # Function Name: Ssh Exec
    # Syntax      : _ssh_exec(host, username, password, port, command, inner_password=None)
    # Description : Performs ssh exec.
    # Parameters  : host, username, password, port, command, inner_password
    # Return Value: Function result
    import pexpect
    from pexpect import pxssh

    session = None
    try:
        session = connect_ssh_device(host, username, password, port)
        session.sendline(command + "; printf '\\n__TDK_DHCPV6_RC__=%s\\n' $?")
        if inner_password is None:
            session.prompt(timeout=120)
            output = session.before.decode("utf-8", "replace")
        else:
            output = ""
            password_prompts = 0
            while True:
                outcome = session.expect([
                    r"(?i)are you sure you want to continue connecting",
                    r"(?i)password:",
                    session.PROMPT,
                ], timeout=120)
                output += session.before.decode("utf-8", "replace")
                if outcome == 0:
                    session.sendline("yes")
                elif outcome == 1:
                    password_prompts += 1
                    if password_prompts > 1:
                        session.sendcontrol("c")
                        session.prompt(timeout=30)
                        return False, "Nested SSH authentication failed: " + output.strip()
                    session.sendline(inner_password)
                else:
                    break
    except (pxssh.ExceptionPxssh, pexpect.TIMEOUT, pexpect.EOF) as error:
        return False, str(error)
    finally:
        if session is not None:
            disconnect_device(session)
    marker = "__TDK_DHCPV6_RC__="
    if marker not in output:
        return False, output.strip()
    body, result = output.rsplit(marker, 1)
    try:
        status = int(result.strip().splitlines()[0])
    except (ValueError, IndexError):
        return False, output.strip()
    return status == 0, body.strip()


def client_sysctl_get(interface, key, source="LAN"):
    # Function Name: Get Client IPv6 Sysctl
    # Syntax      : client_sysctl_get(interface, key, source="LAN")
    # Description : Reads net.ipv6.conf.<interface>.<key> through the client testbed script.
    # Parameters  : interface, IPv6 sysctl key, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    return run_client_operation("ipv6_sysctl_get", interface, key, source=source, sudo=False)


def client_sysctl_set(interface, settings, source="LAN"):
    # Function Name: Set Client IPv6 Sysctl
    # Syntax      : client_sysctl_set(interface, settings, source="LAN")
    # Description : Writes up to two net.ipv6.conf.<interface> settings in one call.
    # Parameters  : interface, settings - ((key, value), ...), source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    if not 0 < len(settings) <= 2:
        raise ValueError("One or two sysctl settings are required")
    flattened = [str(item) for pair in settings for item in pair]
    return run_client_operation(
        "ipv6_sysctl_set", interface, *flattened, source=source, sudo=False,
    )


def client_ipv6_settings(interface, source="LAN"):
    # Function Name: Get Client IPv6 Settings
    # Syntax      : client_ipv6_settings(interface, source="LAN")
    # Description : Reads accept_dad, accept_ra and autoconf for the interface.
    # Parameters  : interface, source - LAN or WLAN
    # Return Value: (success, "accept_dad,accept_ra,autoconf", exit_status)
    return run_client_operation("ipv6_settings", interface, source=source, sudo=False)


def client_global_addresses(interface, oneline=False, source="LAN"):
    # Function Name: Get Client Global Addresses
    # Syntax      : client_global_addresses(interface, oneline=False, source="LAN")
    # Description : Lists global-scope IPv6 addresses on the client interface.
    # Parameters  : interface, oneline - use ip -o output, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    arguments = (interface, "oneline") if oneline else (interface,)
    return run_client_operation(
        "ipv6_global_addresses", *arguments, source=source, sudo=False,
    )


def client_default_route(interface, source="LAN"):
    # Function Name: Get Client Default Route
    # Syntax      : client_default_route(interface, source="LAN")
    # Description : Lists the IPv6 default route on the client interface.
    # Parameters  : interface, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    return run_client_operation("ipv6_default_route", interface, source=source, sudo=False)


def client_route_get(target, source_address, interface, source="LAN"):
    # Function Name: Get Route To IPv6 Target
    # Syntax      : client_route_get(target, source_address, interface, source="LAN")
    # Description : Resolves the selected IPv6 route for a target and source address.
    # Parameters  : Target, source address, interface, and client source
    # Return Value: (success, output, exit_status)
    return run_client_operation(
        "ipv6_route_get", target, source_address, interface,
        source=source, sudo=False,
    )


def client_flush_global_addresses(interface, source="LAN"):
    # Function Name: Flush Client Global Addresses
    # Syntax      : client_flush_global_addresses(interface, source="LAN")
    # Description : Removes global-scope IPv6 addresses from the client interface.
    # Parameters  : interface, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    return run_client_operation(
        "ipv6_flush_global_addresses", interface, source=source, sudo=False,
    )


def client_refresh_network(interface, source="LAN"):
    # Function Name: Refresh Client Network
    # Syntax      : client_refresh_network(interface, source='LAN')
    # Description : Refreshes the LAN or WLAN network through the configured testbed shell script.
    # Parameters  : interface, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    operation = "refresh_lan_network" if source == "LAN" else "refresh_wifi_network"
    return run_client_operation(
        operation, interface, source=source, sudo=True,
    )


def client_router_solicit(interface, source="LAN", retries=1):
    # Function Name: Send Client Router Solicitation
    # Syntax      : client_router_solicit(interface, source="LAN", retries=1)
    # Description : Runs rdisc6; a timeout (output starting with TIMEOUT) is retried.
    # Parameters  : interface, source - LAN or WLAN, retries after a timeout
    # Return Value: (success, output, exit_status)
    result = run_client_operation("ipv6_router_solicit", interface, source=source, sudo=False)
    for _ in range(retries):
        if result[0] or not result[1].startswith("TIMEOUT"):
            break
        log_action(f"Router Solicitation on {interface} timed out; retrying")
        result = run_client_operation("ipv6_router_solicit", interface, source=source, sudo=False)
    return result


def client_wait_global_address(interface, seconds, source="LAN"):
    # Function Name: Wait for Client Global Address
    # Syntax      : client_wait_global_address(interface, seconds, source="LAN")
    # Description : Waits up to the given seconds for a usable global IPv6 address, in
    #               chunks of at most 10 seconds so each call stays under the SSH prompt timeout.
    # Parameters  : interface, seconds, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    remaining = int(seconds)
    while True:
        chunk = max(1, min(10, remaining))
        result = run_client_operation(
            "ipv6_wait_global_address", interface, chunk, source=source, sudo=False,
        )
        if result[0]:
            return result
        remaining -= chunk
        if remaining <= 0:
            return False, f"No global IPv6 address on {interface} after {int(seconds)} seconds", 1


def ping_loss_ok(text):
    # Function Name: Check Ping Loss
    # Syntax      : ping_loss_ok(text)
    # Description : True only when the ping summary reports 0% packet loss with every packet received.
    # Parameters  : ping summary text
    # Return Value: boolean
    import re

    text = str(text or "")
    loss = re.search(r"(\d+(?:\.\d+)?)% packet loss", text)
    counts = re.search(r"(\d+) packets transmitted, (\d+) (?:packets )?received", text)
    if not loss or float(loss.group(1)) != 0:
        return False
    return not counts or counts.group(1) == counts.group(2)


def client_ping_loss(target, source="LAN", count=3, ping_source=""):
    # Function Name: Ping From Client
    # Syntax      : client_ping_loss(target, source="LAN", count=3, ping_source="")
    # Description : Sends IPv6 pings and returns the packet-loss summary line.
    # Parameters  : target, source - LAN or WLAN; count and optional source/interface
    # Return Value: (success, output, exit_status)
    if not isinstance(count, int) or not 1 <= count <= 20:
        raise ValueError("Ping count must be an integer from 1 to 20")
    arguments = (target, str(count))
    if ping_source:
        arguments += (ping_source,)
    return run_client_operation(
        "ipv6_ping_loss", *arguments, source=source, sudo=False,
    )


def client_tool_available(tool, source="LAN"):
    # Function Name: Check Client Tool
    # Syntax      : client_tool_available(tool, source="LAN")
    # Description : Reports the path of a tool installed on the client.
    # Parameters  : tool, source - LAN or WLAN
    # Return Value: (success, output, exit_status)
    return run_client_operation("tool_available", tool, source=source, sudo=False)


def wifi_link_status(interface):
    # Function Name: Get Wi-Fi Link Status
    # Syntax      : wifi_link_status(interface)
    # Description : Returns iw link output from the WLAN client.
    # Parameters  : interface
    # Return Value: (success, output, exit_status)
    return run_client_operation("wifi_link_status", interface, source="WLAN", sudo=False)


def wifi_profile_uuid(interface):
    # Function Name: Get Wi-Fi Profile UUID
    # Syntax      : wifi_profile_uuid(interface)
    # Description : Returns the active NetworkManager profile UUID of the WLAN client interface.
    # Parameters  : interface
    # Return Value: (success, output, exit_status)
    return run_client_operation("wifi_profile_uuid", interface, source="WLAN", sudo=False)


def wifi_profile_ipv6_method(profile_uuid):
    # Function Name: Get Wi-Fi Profile IPv6 Method
    # Syntax      : wifi_profile_ipv6_method(profile_uuid)
    # Description : Returns ipv6.method of a NetworkManager profile on the WLAN client.
    # Parameters  : profile_uuid
    # Return Value: (success, output, exit_status)
    return run_client_operation(
        "wifi_profile_ipv6_method", profile_uuid, source="WLAN", sudo=False,
    )


def start_client_capture(interface, paths, capture_filter="icmp6", source="LAN"):
    # Function Name: Start Client Capture
    # Syntax      : start_client_capture(interface, paths, capture_filter="icmp6")
    # Description : Starts tcpdump on an E2E client and records its PID.
    # Parameters  : Client interface, capture_paths entry, and tcpdump filter
    # Return Value: (success, output, exit_status)
    pcap = paths.get("pcap")
    pid_file = paths.get("pid")
    if not interface or not pcap or not pid_file or not capture_filter:
        return False, "Interface, PCAP, PID path, and filter are required", 255
    log_file = paths.get("log") or pcap + ".log"
    return run_client_operation(
        "capture_start", interface, pcap, pid_file, log_file, capture_filter,
        source=source, sudo=False,
    )


def stop_client_capture(paths, source="LAN"):
    # Function Name: Stop Client Capture
    # Syntax      : stop_client_capture(paths)
    # Description : Verifies the PID/PCAP identity, sends SIGINT, and waits for exit
    #               with a bounded SIGKILL fallback.
    # Parameters  : Capture paths returned by capture_paths
    # Return Value: (success, output, exit_status)
    pid_file = paths.get("pid")
    if not pid_file:
        return False, "Capture PID path is required", 255
    if not paths.get("pcap"):
        return False, "Capture PCAP path is required", 255
    return run_client_operation(
        "capture_stop", pid_file, paths["pcap"], source=source, sudo=False,
    )


def cleanup_client_capture(paths, source="LAN"):
    # Function Name: Remove Client Capture Files
    # Syntax      : cleanup_client_capture(paths)
    # Description : Removes client PCAP, PID, and log files from one capture_paths entry.
    # Parameters  : Capture paths returned by capture_paths
    # Return Value: (success, output, exit_status)
    pcap = paths.get("pcap")
    pid_file = paths.get("pid")
    if not pcap or not pid_file:
        return False, "Capture PCAP and PID paths are required", 255
    log_file = paths.get("log") or (pcap + ".log")
    return run_client_operation(
        "capture_cleanup", pcap, pid_file, log_file, source=source, sudo=False,
    )


def analyzer_connection(section):
    # Function Name: Packet Analyzer Connection
    # Syntax      : analyzer_connection(section)
    # Description : Returns the configured Packet Analyzer SSH connection values.
    # Parameters  : Active config section
    # Return Value: (host, username, password, port)
    return (
        configured(section, "PACKET_ANALYZER_IP"),
        configured(section, "PACKET_ANALYZER_USERNAME"),
        section.get("PACKET_ANALYZER_PASSWORD", ""),
        configured(section, "PACKET_ANALYZER_SSH_PORT"),
    )


def fetch_to_analyzer(section, source, remote_path, analyzer_path, source_ip=""):
    # Function Name: Fetch Capture to Packet Analyzer
    # Syntax      : fetch_to_analyzer(section, source, remote_path, analyzer_path, source_ip="")
    # Description : Logs in to the Packet Analyzer and pulls one pcap from the capture source with scp.
    # Parameters  : Active config, source (SIMULATOR/DUT/LAN/WLAN), source pcap path,
    #               destination path on the Analyzer, optional runtime source IP
    # Return Value: (success, details)
    if source not in ("SIMULATOR", "DUT", "LAN", "WLAN"):
        return False, "Unsupported PCAP source: " + source
    if source == "DUT" and not source_ip:
        return False, "DUT PCAP retrieval requires the runtime LAN gateway IP"
    host = source_ip or configured(section, source + "_IP")
    username = configured(section, source + "_USERNAME")
    password = section.get(source + "_PASSWORD", "")
    port = section.get(source + "_SSH_PORT", "22").strip() or "22"
    command = (
        f"scp -P {port} -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null"
        f" -o PubkeyAuthentication=no {username}@{host}:{remote_path}"
        f" {shlex.quote(analyzer_path)} && ls -l {shlex.quote(analyzer_path)}"
    )
    ok, output = run_ssh_command(*analyzer_connection(section), command, inner_password=password)
    log_action(f"FETCH {source} -> ANALYZER: {'SUCCESS' if ok else 'FAILURE'} ({output})")
    return ok, output


def analyze_capture(
    section, analyzer_path, mode, expected_prefix="", expected_pool="",
    forbid_release=False, require_rs=False, after_epoch=None,
    expected_router_lifetime=None, options=None, expected_sources=None,
    expected_target="",
):
    # Function Name: Analyze DHCPv6 Capture
    # Syntax      : analyze_capture(section, analyzer_path, mode, expected_prefix="", expected_pool="")
    # Description : Decodes a pcap already on the Packet Analyzer with the installed analyzer tool.
    # Parameters  : Analyzer config, path, mode, expectations, and optional DUT-clock cutoff
    # Return Value: (success, JSON result)
    tool_path = configured(section, "PACKET_ANALYZER_TOOL_LOCATION")
    command = f"python3 {shlex.quote(tool_path)} --pcap {shlex.quote(analyzer_path)} --mode {shlex.quote(mode)}"
    if expected_prefix:
        command += f" --expected-prefix {shlex.quote(expected_prefix)}"
    if expected_pool:
        command += f" --expected-pool {shlex.quote(expected_pool)}"
    if forbid_release:
        command += " --forbid-release"
    if require_rs:
        command += " --require-rs"
    if after_epoch is not None:
        command += f" --after-epoch {shlex.quote(str(after_epoch))}"
    if expected_router_lifetime is not None:
        command += f" --expected-router-lifetime {shlex.quote(str(expected_router_lifetime))}"
    for source in expected_sources or ():
        command += f" --expected-source {shlex.quote(str(source))}"
    if expected_target:
        command += f" --expected-target {shlex.quote(str(expected_target))}"
    option_names = {
        "expected-router-lifetime": "--expected-router-lifetime",
        "max-ra-interval": "--max-ra-interval",
        "ra-router-lifetime": "--ra-router-lifetime",
    }
    for name, value in (options or {}).items():
        if name not in option_names:
            return False, "Unsupported Packet Analyzer option: " + name
        command += f" {option_names[name]} {shlex.quote(str(value))}"
    ok, output = run_ssh_command(*analyzer_connection(section), command)
    # The analyzer exits non-zero when the check fails but still prints its JSON,
    # and the SSH echo of the long command can precede it, so parse the JSON line first.
    result_line = next(
        (line.strip() for line in output.splitlines() if line.strip().startswith("{")),
        "",
    )
    if not result_line:
        return False, output
    try:
        result = parse_analyzer_report(result_line)
    except ValueError as error:
        return False, f"{error}; output={output}"
    # A valid failure report is retained even when the analyzer exits non-zero.
    return ok and result.get("passed") is True, json.dumps(result, sort_keys=True)


def installed_iana_addresses(output, pool):
    # Function Name: Installed Iana Addresses
    # Syntax      : installed_iana_addresses(output, pool)
    # Description : Return installed /128 IPv6 addresses within the configured IA_NA pool.
    # Parameters  : output, pool
    # Return Value: installed /128 IPv6 addresses within the configured IA_NA pool
    addresses = []
    for token in output.split():
        try:
            address = ipaddress.IPv6Interface(token)
        except ValueError:
            continue
        if address.network.prefixlen == 128 and address.ip in pool:
            addresses.append(str(address.ip))
    return addresses


def validate_radvd_profile(profile, interface, expected_prefix, expected_lifetime):
    # Function Name: Validate Radvd Profile
    # Syntax      : validate_radvd_profile(profile, interface, expected_prefix, expected_lifetime)
    # Description : Validate the selected interface and its own PIOs, ignoring comments.
    # Parameters  : profile, interface, expected_prefix, expected_lifetime
    # Return Value: Function result
    profile = re.sub(r"#.*", "", profile)
    interface_match = re.search(
        r"\binterface\s+" + re.escape(interface) + r"\s*\{", profile
    )
    if not interface_match:
        return False, "Configured radvd interface block was not found"
    start = interface_match.end()
    depth = 1
    end = start
    while end < len(profile) and depth:
        depth += (profile[end] == "{") - (profile[end] == "}")
        end += 1
    if depth:
        return False, "Configured radvd interface block is incomplete"
    body = profile[start:end - 1]
    prefixes = re.findall(r"\bprefix\s+(\S+)\s*\{([^{}]*)\}\s*;", body)
    directives = re.sub(r"\b[^{};]+\{[^{}]*\}\s*;", "", body)
    expected_network = ipaddress.IPv6Network(expected_prefix, strict=False)
    try:
        prefix_valid = bool(prefixes) and expected_network.prefixlen == 64 and all(
            ipaddress.IPv6Network(prefix, strict=False) == expected_network
            and re.search(r"\bAdvAutonomous\s+off\s*;", settings) is not None
            for prefix, settings in prefixes
        )
    except ValueError as error:
        return False, f"Invalid radvd PIO: {error}"
    lifetime_settings = dict(re.findall(
        r"\b(AdvDefaultLifetime|MaxRtrAdvInterval)\b\s*([^;]*);", directives
    ))
    lifetime_source = "AdvDefaultLifetime"
    try:
        if "AdvDefaultLifetime" in lifetime_settings:
            effective_lifetime = int(lifetime_settings["AdvDefaultLifetime"].strip())
        else:
            max_interval = Decimal(lifetime_settings.get("MaxRtrAdvInterval", "600").strip())
            if not max_interval.is_finite() or max_interval <= 0:
                return False, "Invalid radvd MaxRtrAdvInterval"
            # radvd defaults to 3 * MaxRtrAdvInterval, with a minimum of 1 second.
            effective_lifetime = max(1, int(3 * max_interval))
            lifetime_source = "radvd default (3 * MaxRtrAdvInterval)"
    except (ValueError, InvalidOperation) as error:
        return False, f"Invalid radvd lifetime configuration: {error}"
    checks = {
        "advertising enabled": re.search(r"\bAdvSendAdvert\s+on\s*;", directives) is not None,
        "M flag": re.search(r"\bAdvManagedFlag\s+on\s*;", directives) is not None,
        "O flag": re.search(r"\bAdvOtherConfigFlag\s+on\s*;", directives) is not None,
        "router lifetime": expected_lifetime > 0 and effective_lifetime == expected_lifetime,
        "PIO prefix and autonomous flag": prefix_valid,
    }
    details = {
        **checks,
        "effective_router_lifetime": effective_lifetime,
        "expected_router_lifetime": expected_lifetime,
        "router_lifetime_source": lifetime_source,
    }
    return all(checks.values()), json.dumps(details, sort_keys=True)


def evaluate_wan_ra_state(address_output, route_output, report, pool, expected_prefix, interface):
    # Function Name: Evaluate Wan Ra State
    # Syntax      : evaluate_wan_ra_state(address_output, route_output, report, pool, expected_prefix, interface)
    # Description : Match usable WAN addresses and an RA route to the captured router.
    # Parameters  : address_output, route_output, report, pool, expected_prefix, interface
    # Return Value: Function result
    try:
        analysis = json.loads(report)
    except (TypeError, ValueError) as error:
        return False, f"Invalid WAN RA Analyzer JSON: {error}; report={report}"
    if not isinstance(analysis, dict) or analysis.get("passed") is not True:
        return False, f"WAN RA Analyzer did not report success: {report}"
    sources = analysis.get("router_sources")
    if not isinstance(sources, list) or not sources:
        return False, f"Analyzer returned no router sources: {report}"
    try:
        routers = {ipaddress.IPv6Address(source) for source in sources}
    except (TypeError, ValueError) as error:
        return False, f"Invalid RA router source: {error}"
    prefix = ipaddress.IPv6Network(expected_prefix, strict=False)
    addresses = []
    for token in address_output.split():
        if "/" not in token:
            continue
        try:
            addresses.append(ipaddress.IPv6Interface(token))
        except ValueError as error:
            return False, f"Invalid WAN address: {error}"
    installed = installed_iana_addresses(address_output, pool)
    no_slaac = bool(addresses) and all(
        address.ip not in prefix or address.network.prefixlen == 128
        for address in addresses
    )
    route_valid = False
    for route in route_output.split(";"):
        fields = route.split()
        if not fields or fields[0] != "default":
            continue
        try:
            gateway = ipaddress.IPv6Address(fields[fields.index("via") + 1].split("%", 1)[0])
            device = fields[fields.index("dev") + 1]
            protocol = fields[fields.index("proto") + 1]
        except (ValueError, IndexError):
            continue
        route_valid = route_valid or (
            gateway.is_link_local and gateway in routers
            and device == interface and protocol == "ra"
        )
    checks = (
        ("Usable pool-matching /128 WAN address is installed", bool(installed)),
        ("No non-/128 address was formed from the A=0 PIO", no_slaac),
        ("WAN default route uses a captured link-local router and proto ra", route_valid),
    )
    return all(ok for _, ok in checks), "\n".join(
        f"{'PASS' if ok else 'FAIL'}: {name}" for name, ok in checks
    )


def evaluate_iana_report(report, installed_addresses):
    # Function Name: Evaluate Iana Report
    # Syntax      : evaluate_iana_report(report, installed_addresses)
    # Description : Validate an IA_NA Analyzer report against the installed WAN addresses.
    # Parameters  : report, installed_addresses
    # Return Value: Function result
    try:
        analysis = parse_analyzer_report(report)
    except ValueError as error:
        return False, str(error)
    addresses = analysis.get("addresses_or_prefixes", [])
    if not isinstance(addresses, list) or not all(
        isinstance(address, str) for address in addresses
    ):
        return False, f"Analyzer returned invalid IA_NA addresses: {addresses}"
    try:
        reply_addresses = [str(ipaddress.IPv6Address(address)) for address in addresses]
    except ValueError:
        return False, f"Analyzer returned invalid IA_NA addresses: {addresses}"
    checks = (
        ("Solicit/Advertise/Request/Reply sequence is present",
         analysis.get("exchange_present") is True),
        ("Client requests IA_NA", analysis.get("request_has_ia") is True),
        ("Reply contains an IA_NA address", bool(reply_addresses)),
        ("Reply addresses match the configured pool",
         analysis.get("expected_network_match") is True),
        ("Preferred and valid lifetimes are positive",
         analysis.get("positive_lifetimes") is True),
        ("A Reply address is installed as /128 on the DUT WAN interface",
         bool(set(reply_addresses).intersection(installed_addresses))),
    )
    return format_capture_checks(analysis, checks, "IA_NA addresses")


def parse_analyzer_report(report):
    # Function Name: Parse Analyzer Report
    # Syntax      : parse_analyzer_report(report)
    # Description : Require an Analyzer JSON object rather than accepting malformed results.
    # Parameters  : report
    # Return Value: Function result
    try:
        analysis = json.loads(report)
    except (TypeError, ValueError) as error:
        raise ValueError(f"Analyzer did not return valid JSON: {report}") from error
    if not isinstance(analysis, dict):
        raise ValueError(f"Analyzer did not return a JSON object: {report}")
    return analysis


def format_capture_checks(analysis, checks, label="Prefixes"):
    # Function Name: Format Capture Checks
    # Syntax      : format_capture_checks(analysis, checks, label='Prefixes')
    # Description : Format shared DHCP exchange diagnostics without changing pass criteria.
    # Parameters  : analysis, checks, label
    # Return Value: Function result
    details = [
        f"Observed message types: {analysis.get('message_types', [])}",
        f"{label}: {analysis.get('addresses_or_prefixes', [])}",
        f"Lifetimes: {analysis.get('lifetimes', [])}",
    ]
    details.extend(f"{'PASS' if passed else 'FAIL'}: {name}" for name, passed in checks)
    return all(passed for _, passed in checks), "\n".join(details)


def evaluate_pd_capture_report(report, source):
    # Function Name: Evaluate Pd Capture Report
    # Syntax      : evaluate_pd_capture_report(report, source)
    # Description : Evaluate the original source-specific prefix acquisition requirements.
    # Parameters  : report, source
    # Return Value: Function result
    try:
        analysis = parse_analyzer_report(report)
    except ValueError as error:
        return False, str(error)
    prefixes = analysis.get("addresses_or_prefixes", [])
    has_prefix = isinstance(prefixes, list) and bool(prefixes)
    if source == "SIMULATOR":
        checks = (
            ("Reply contains an IA_PD prefix", has_prefix),
            ("Prefix matches the configured pool",
             has_prefix and analysis.get("expected_network_match") is True),
            ("Preferred and valid lifetimes are positive",
             analysis.get("positive_lifetimes") is True),
        )
    elif source == "DUT":
        checks = (
            ("Solicit/Advertise/Request/Reply sequence is present",
             analysis.get("exchange_present") is True),
            ("Request contains IA_PD", analysis.get("request_has_ia") is True),
            ("Reply contains an IA_PD prefix", has_prefix),
        )
    else:
        return False, f"Unsupported capture source: {source}"
    return format_capture_checks(analysis, checks)


def evaluate_bounce_report(report, require_no_release=True):
    # Function Name: Evaluate Bounce Report
    # Syntax      : evaluate_bounce_report(report, require_no_release=True)
    # Description : Evaluate prefix recovery, optionally enforcing absence of Release.
    # Parameters  : report, require_no_release
    # Return Value: Function result
    try:
        analysis = parse_analyzer_report(report)
    except ValueError as error:
        return False, str(error)
    checks = (
        ("Solicit/Advertise/Request/Reply sequence is present",
         analysis.get("exchange_present") is True),
        ("Request contains IA_PD", analysis.get("request_has_ia") is True),
        ("Reply contains an IA_PD prefix matching the pre-bounce prefix",
         bool(analysis.get("addresses_or_prefixes")) and analysis.get("expected_network_match") is True),
        ("Preferred and valid lifetimes are positive",
         analysis.get("positive_lifetimes") is True),
    )
    if require_no_release:
        checks += (("No DHCPv6 Release is present", analysis.get("release_absent") is True),)
    return format_capture_checks(analysis, checks)


def evaluate_outage_report(report):
    # Function Name: Evaluate Outage Report
    # Syntax      : evaluate_outage_report(report)
    # Description : Require repeated Solicit messages with no server response.
    # Parameters  : report
    # Return Value: Function result
    try:
        analysis = parse_analyzer_report(report)
        count = int(analysis.get("solicit_count", 0))
    except (ValueError, TypeError) as error:
        return False, f"Invalid outage Analyzer report: {error}"
    checks = (
        ("At least two Solicit messages were sent", count >= 2),
        ("No Advertise or Reply was received", analysis.get("no_advertise_or_reply") is True),
    )
    details = [
        f"Observed message types: {analysis.get('message_types', [])}",
        f"Solicit count: {analysis.get('solicit_count', 0)}",
    ]
    details.extend(f"{'PASS' if passed else 'FAIL'}: {name}" for name, passed in checks)
    return all(passed for _, passed in checks), "\n".join(details)


def cleanup_analyzer_capture(section, analyzer_path):
    # Function Name: Remove Analyzer Capture
    # Syntax      : cleanup_analyzer_capture(section, analyzer_path)
    # Description : Removes one DHCPv6 pcap from the Packet Analyzer.
    # Parameters  : Active config section and pcap path on the Analyzer
    # Return Value: (success, details)
    if not re.fullmatch(r"[A-Za-z0-9_.-]+\.pcap", posixpath.basename(analyzer_path)):
        return False, "Invalid Analyzer cleanup filename"
    return run_ssh_command(*analyzer_connection(section), "rm -f -- " + shlex.quote(analyzer_path))


def cleanup_simulator_capture(section, pid_file, files, stop=False):
    # Function Name: Clean Simulator Capture
    # Syntax      : cleanup_simulator_capture(section, pid_file, files, stop=False)
    # Description : Optionally stops the Simulator capture, then removes its files.
    # Parameters  : Active config section, pid file, files to remove, stop flag
    # Return Value: True when every step succeeded
    all_ok = True
    if stop:
        print("Stopping the simulator packet capture.")
        all_ok = run_simulator_command(section, "capture_stop", pid_file)[0] and all_ok
    print("Cleaning up the packet capture files on the simulator.")
    for remote_path in files:
        all_ok = run_simulator_command(section, "cleanup_file", remote_path)[0] and all_ok
    return all_ok


def cleanup_analyzer_captures(section, *analyzer_paths):
    # Function Name: Clean Analyzer Captures
    # Syntax      : cleanup_analyzer_captures(section, *analyzer_paths)
    # Description : Prints one header and removes each pcap from the Packet Analyzer.
    # Parameters  : Active config section and pcap paths on the Analyzer
    # Return Value: True when every removal succeeded
    print("Cleaning up the packet capture files on the analyzer.")
    all_ok = True
    for path in analyzer_paths:
        all_ok = cleanup_analyzer_capture(section, path)[0] and all_ok
    return all_ok


DUT_TRACE_FILE = "/nvram/dhcpv6_trace.log"


def dut_iana_address_command(interface):
    # Function Name: Dut Iana Address Command
    # Syntax      : dut_iana_address_command(interface)
    # Description : Build the DUT command that lists usable global WAN addresses.
    # Parameters  : interface
    # Return Value: Function result
    # Keep all usable addresses on one line for the sysutil output limit.
    return (
        f"ip -6 -o addr show dev {shlex.quote(interface)} scope global"
        " | awk '!/tentative|dadfailed/{printf \"%s \",$4}'"
    )


def dut_capture_unit(pcap):
    # Function Name: DUT Capture Unit Name
    # Syntax      : dut_capture_unit(pcap)
    # Description : Derives a unique transient systemd unit name from the DUT pcap path.
    # Parameters  : DUT pcap path
    # Return Value: unit name string
    return posixpath.splitext(posixpath.basename(pcap))[0]


def dut_capture_start_command(interface, pcap, capture_filter="udp portrange 546-547 or icmp6"):
    # Function Name: Build DUT Capture Start Command
    # Syntax      : dut_capture_start_command(interface, pcap)
    # Description : Starts tcpdump as a transient systemd unit. A tcpdump backgrounded from
    #               sysutil inherits the TDK agent's sockets and hangs later agent calls.
    #               -U writes each packet immediately so the pcap stays usable after SIGKILL.
    # Parameters  : DUT interface; DUT pcap path; optional tcpdump filter
    # Return Value: shell command string
    return (
        f"systemd-run --unit={dut_capture_unit(pcap)} tcpdump -U -i {interface}"
        f" -w {pcap} {shlex.quote(capture_filter)}"
    )


def dut_link_up_command(interface):
    # Function Name: Build DUT Link-Up Command
    # Syntax      : dut_link_up_command(interface)
    # Description : Brings the WAN link up and prints its DUT-clock epoch boundary.
    # Parameters  : DUT WAN interface
    # Return Value: shell command string
    return (
        "t=$(date +%s.%N);case $t in *N*) t=$(date +%s);;esac;"
        f"ip link set dev {interface} up && echo LINK_UP:$t"
    )


def dut_capture_check_command(pcap):
    # Function Name: Build DUT Capture Check Command
    # Syntax      : dut_capture_check_command(pcap)
    # Description : Prints RUNNING when the capture unit is active.
    # Parameters  : DUT pcap path
    # Return Value: shell command string
    return (
        f"systemctl is-active -q {dut_capture_unit(pcap)} && echo RUNNING || echo NOT_RUNNING"
    )


def dut_trace_command(pcap, tag):
    # Function Name: Build DUT Trace Command
    # Syntax      : dut_trace_command(pcap, tag)
    # Description : Appends a timestamped marker and the unit name to a reboot-persistent file.
    # Parameters  : DUT pcap path; short marker tag
    # Return Value: shell command string
    return (
        f"echo $(date +%F_%T) {tag} {dut_capture_unit(pcap)} >>{DUT_TRACE_FILE} && echo TRACED"
    )


def dut_stop_capture_command(pcap):
    # Function Name: Build DUT Capture Stop Command
    # Syntax      : dut_stop_capture_command(pcap)
    # Description : SIGKILLs the capture unit, clears its failed state, prints STOPPED once inactive.
    # Parameters  : DUT pcap path
    # Return Value: shell command string
    return (
        f"u={dut_capture_unit(pcap)};systemctl kill -s KILL $u;sleep 1;"
        "systemctl reset-failed $u;systemctl is-active -q $u || echo STOPPED"
    )


def dut_capture_cleanup_command(pcap):
    # Function Name: Build DUT Capture Cleanup Command
    # Syntax      : dut_capture_cleanup_command(pcap)
    # Description : Removes the DUT pcap file.
    # Parameters  : DUT pcap path
    # Return Value: shell command string
    return f"rm -f {pcap} && echo CLEANED"


def run_testbed_script(section, source, operation, *arguments):
    # Function Name: Run Testbed Script
    # Syntax      : run_testbed_script(section, source, operation, *arguments)
    # Description : Invoke a script already installed on the selected testbed device.
    # Parameters  : section, source, operation, *arguments
    # Return Value: Function result
    if source in ("LAN", "WLAN"):
        return run_client_operation(operation, *arguments, source=source, sudo=True)
    if source != "SIMULATOR":
        raise ValueError("Unsupported testbed script source: " + source)
    host = configured(section, "SIMULATOR_IP")
    username = configured(section, "SIMULATOR_USERNAME")
    password = section.get("SIMULATOR_PASSWORD", "")
    port = configured_integer(section, "SIMULATOR_SSH_PORT", maximum=65535)
    script_path = configured(section, "SIMULATOR_SCRIPT_LOCATION")
    command = "sh " + shlex.quote(script_path) + " " + shlex.quote(operation)
    command += "".join(" " + shlex.quote(str(value)) for value in arguments)
    return run_ssh_command(host, username, password, port, command, script_output=True)


def run_client_operation(operation, *arguments, source="LAN", sudo=False):
    # Function Name: Run Client Operation
    # Syntax      : run_client_operation(operation, *arguments, source='LAN', sudo=False)
    # Description : Invoke a named operation of the LAN/WLAN testbed script in the active session.
    # Parameters  : operation, *arguments, source, sudo
    # Return Value: Function result
    import tdkbE2EUtility

    if source not in ("LAN", "WLAN"):
        raise ValueError("Unsupported E2E operation source: " + source)
    script = getattr(tdkbE2EUtility, source.lower() + "_script", "")
    if not script or not operation:
        raise ValueError("A configured testbed script and operation are required")
    command = ("sudo " if sudo else "") + "sh " + shlex.quote(script)
    command += " " + shlex.quote(operation)
    command += "".join(" " + shlex.quote(str(value)) for value in arguments)
    raw = tdkbE2EUtility.executeCommand(command)
    if not isinstance(raw, str):
        return False, "Client framework execution failed: " + str(raw), 255
    output = raw.replace("\r\n", "\n").replace("\r", "\n").strip()
    ok = output != "FAILURE" and not output.startswith("FAILURE:")
    if not ok:
        output = output[len("FAILURE:"):].strip() or "FAILURE"
    if operation.startswith("capture_"):
        label = "SUCCESS" if ok else "FAILURE"
        log_action(f"COMMAND [{source}]: {command}")
        log_action(f"OUTPUT [{label}]:\n{output}" if output else f"OUTPUT [{label}]: (no output)")
    return ok, output, 0 if ok else 1


def run_simulator_command(section, operation, *arguments):
    # Function Name: Run Simulator Operation
    # Syntax      : run_simulator_command(section, operation, *arguments)
    # Description : Invokes the pre-installed restricted Simulator wrapper.
    # Parameters  : Active config section, allowed wrapper operation and arguments
    # Return Value: (success, output)
    return run_testbed_script(section, "SIMULATOR", operation, *arguments)


def ipv6_network(value):
    # Function Name: Parse IPv6 Network
    # Syntax      : ipv6_network(value)
    # Description : Parses and normalizes an IPv6 address or prefix.
    # Parameters  : value - IPv6 address or network string
    # Return Value: normalized IPv6 network
    return ipaddress.IPv6Network(value, strict=False)


def validate_slaac_state(address_output, route_output, ra_result, delegated_prefix):
    # Function Name: Validate SLAAC Client State
    # Syntax      : validate_slaac_state(address_output, route_output, ra_result, delegated_prefix)
    # Description : Checks SLAAC address scope, PIO membership, and RA-derived default route.
    # Parameters  : Client address/route output, parsed RA result, delegated prefix
    # Return Value: (success, details)
    if not ra_result.get("passed") or not ra_result.get("router_sources"):
        return False, "Router Advertisement analysis is incomplete"
    router_source = ipaddress.IPv6Address(ra_result["router_sources"][0])
    if not router_source.is_link_local:
        return False, "RA source is not link-local"
    advertised = [
        ipaddress.IPv6Network(item["prefix"], strict=False)
        for item in ra_result.get("prefixes", [])
    ]
    delegated = ipaddress.IPv6Network(delegated_prefix, strict=False)
    address_valid = False
    for line in address_output.splitlines():
        fields = line.split()
        if "inet6" not in fields:
            continue
        index = fields.index("inet6")
        if index + 1 >= len(fields):
            continue
        try:
            interface = ipaddress.IPv6Interface(fields[index + 1])
        except ValueError:
            continue
        if (
            interface.ip in ipaddress.IPv6Network("2000::/3")
            and any(interface.ip in prefix for prefix in advertised)
            and any(prefix.subnet_of(delegated) for prefix in advertised)
            and ("dynamic" in fields or "mngtmpaddr" in fields)
        ):
            address_valid = True
            break
    default_routes = [
        line.split()[2]
        for line in route_output.splitlines()
        if line.startswith("default via ") and len(line.split()) >= 3
    ]
    route_valid = False
    for route in default_routes:
        try:
            if ipaddress.IPv6Address(route.split("%", 1)[0]) == router_source:
                route_valid = True
                break
        except ValueError:
            continue
    return address_valid and route_valid, (
        f"SLAAC address valid={address_valid}; default route matches RA source={route_valid}"
    )


