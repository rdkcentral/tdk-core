## TestCase ID
RDKV_MEDIA_1183
## TestCase Name
RDKV_CERT_MVS_Video_HTML_AAMP_Seek_Pos_DASH_H264
<a name="head.TOC"></a>
## Table Of Contents
- [Objective](#head.Objective)
- [Precondition](#head.Precondition)
- [Test Steps](#head.TestSteps)
- [Test Attributes](#head.Attributes)

<a name="head.Objective"></a>
## Objective
To launch an HTML video player application via AppManager and perform seek forward and seek backward of an H.264 DASH stream using the HTML-integrated native AAMP player, validating the expected media events and player behaviour. The test confirms that the video seeks correctly to configured absolute positions within the stream, with the resulting video position landing within the acceptable range of the intended target for both forward and backward seek positions.

<a name="head.Precondition"></a>
## Preconditions
|#| Step Name | Step Description | Expected Result |
|-|---------|-----------------|----------------|
| 1 | Verify that the WPEFramework process is running on the device. | Verify that the WPEFramework process is active and running on the device. | WPEFramework should be active and running on the device. |
| 2 | Verify that the BOLT package host path is configured correctly. | Verify that BOLT package host path is configured. MediaValidationVariables.bolt_packages_base_path must be set to the BOLT packages | Ensure that the BOLT package host path is configured and accessible. |
| 3 | Verify that the BOLT app download URL resolves correctly. | Verify that BOLT app download URL resolves correctly. MediaValidationVariables.html_player_app_download_url is derived from the base path and must resolve to the BOLT app package URL. | Ensure that the BOLT app package URL is valid and accessible for download. |
| 4 | Verify that the native AAMP player is accessible on the device. | Verify that the image contains the native AAMP player and that it is accessible for playback. | Ensure that the native AAMP player is present and accessible on the device. |
| 5 | Verify that the seek-forward target position is configured. | Verify that the seek-forward target position is configured. MediaValidationVariables.seekfwd_position must be set to the target forward seek-to position value (in seconds). | Ensure that MediaValidationVariables.seekfwd_position is configured with the required value. |
| 6 | Verify that the seek-backward target position is configured. | Verify that the seek-backward target position is configured. MediaValidationVariables.seekbwd_position must be set to the target backward seek-to position value (in seconds). | Ensure that MediaValidationVariables.seekbwd_position is configured with the required value. |
| 7 | Verify that seek-to-position check interval is configured. | Verify that seek-to-position check interval is configured. MediaValidationVariables.seekpos_check_interval must be set to the seek-to-position check interval value (in seconds). | Ensure that MediaValidationVariables.seekpos_check_interval is configured with the required value. |
| 8 | Verify that close interval is configured. | Verify that close interval is configured. MediaValidationVariables.close_interval must be set to the close interval value (in seconds). | Ensure that MediaValidationVariables.close_interval is configured with the required value. |
| 9 | Verify that the stream variable is configured correctly. | Verify that the CMAF DASH H.264 stream variable (video_src_url_cmaf_dash_h264) is configured in MediaValidationVariables.py and points to "CMAF_H264_AAC/manifest.mpd", resolving to a valid and accessible stream location. | Ensure that MediaValidationVariables.py is configured with the required value. |
| 10 | Check whether the app is already installed on the device. | Query the installed package list using the following request: <br><code>{"jsonrpc": "2.0", "id": 1234567890, "method": "org.rdk.AppPackageManager.1.listPackages"}</code>. | Verify that the app is installed on the device. |
| 11 | Download the app package when it is not already available. | If the app is not installed, then download the package using the following request: <br><code>{"jsonrpc": "2.0", "id": 1234567890, "method": "org.rdk.DownloadManager.1.download", "params": {"url": "<app_download_url>"}}</code>. | Ensure that the app package is downloaded successfully. |
| 12 | Install the downloaded app package through PackageManager. | Install the package using the following request: <br><code>{"jsonrpc": "2.0", "id": 1234567890, "method": "org.rdk.AppPackageManager.install", "params": {"packageId": "com.rdkcentral.unified-html-player", "version": "0.1.0", "additionalMetadata": [{"name": "type", "value": "native/dac-app"}], "fileLocator": "<PACKAGEMANAGER_FILE_LOCATOR>/package<download_id>"}}</code>. | Confirm that the app package is installed successfully on the device. |

<a name="head.TestSteps"></a>
## Test Steps

|#| Step Name | Step Description | Expected Result |
|-|---------|-----------------|----------------|
| 1 | Set playback operations for given stream. | Configure the seekpos(30:120),seekpos(30:80),close(30) operations for stream: The AAMP native player will seek to the configured forward target position after 30 seconds, then seek to the configured backward target position after 30 seconds, then close the player after 30 seconds. | Ensure that the playback operations are set as specified for given stream. |
| 2 | Fetch the AAMP native player application instance ID. | Retrieve the app instance ID for the AAMP native player from the loaded apps response. This instance ID will be used as the instanceid parameter when constructing the launch URL for AppManager. | Ensure that a valid AAMP native player instance ID is successfully retrieved. |
| 3 | Store the launch URL in PersistentStore. | Construct and store the launch URL in PersistentStore for AppManager launch, ensuring the AAMP player instance ID and seek/check interval options are passed as URL parameters. <br>Sample URL: `http://<TM_IP>:<port>/tdkservice/fileStore/lightning-apps/htmlplayer.html?player=aamp&url=<video_src_url_cmaf_dash_h264>&operations=seekpos(30:120),seekpos(30:80),close(30)&options=checkInterval(10)&instanceid=<aamp-instance-id>` | Ensure that launch URL is successfully stored in PersistentStore. |
| 4 | Launch the app through AppManager. | Launch the test app through AppManager using the URL stored in PersistentStore using the following request: <br><code>{"jsonrpc":"2.0", "id":1, "method":"org.rdk.AppManager.1.launchApp", "params":{"appId": "com.rdkcentral.unified-html-player"}}</code>. | Ensure that the app launches successfully via AppManager. |
| 5 | Check loaded apps and verify app presence. | Check whether the app is listed in loaded apps using the following request: <br><code>{"jsonrpc": "2.0", "id": 1234567890, "method": "org.rdk.AppManager.getLoadedApps"}</code>. | Verify that com.rdkcentral.unified-html-player is present in the loaded apps list. |
| 6 | Connect to the AAMP native player and register for events. | The HTML player connects to the AAMP native player over a WebSocket connection, opens a playback session using the native player app's instance ID, configures the session, and registers for playback events. | Ensure that the WebSocket connection to the AAMP native player is established and the playback session is opened successfully. |
| 7 | Execute seek operations and capture media events. | The player seeks the video to configured absolute positions within the stream. For each seek-to-position operation, a **seeking** event fires immediately on the request and a **seeked** event fires once the video repositions to the target. The video position after the seek is validated to be within the acceptable range of the configured target position. | Ensure that the expected seek events are captured for the configured operations. |
| 8 | Validate the captured media playback events and update the test result. | If **seeking** and **seeked** events fire for each seek-to-position operation and the resulting video position matches the configured target within the acceptable range, the application reports SUCCESS; otherwise, it reports FAILURE. The test result is updated as SUCCESS or FAILURE based on event validation and process check status. | Ensure that the test result is updated as SUCCESS or FAILURE based on the seek event validation and proc check status. |
| 9 | Close the AAMP native player session and WebSocket. | Close the playback session with the AAMP native player, then close the WebSocket connection. | Ensure that the AAMP native player session is closed successfully and the WebSocket connection is terminated. |
| 10 | Terminate the app and restore test environment. | Terminate the test app through AppManager using the following request: <br><code>{"jsonrpc":"2.0", "id":1, "method":"org.rdk.AppManager.1.terminateApp", "params":{"appId": "com.rdkcentral.unified-html-player"}}</code> and restore the test environment. | Ensure that the app is terminated and the test environment is restored. |

<a name="head.Attributes"></a>
## Test Attributes

**Supported Models**: RPI, IPSTB

**Estimated duration**: 5 mins

**Priority**: High

**Release Version**: M156<div align="right"><sup>[Go To Top](#head.TOC)</sup></div>