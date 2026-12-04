## TestScript Name
RDKV_CERT_AVS_UserSettings

## Table of Contents

1. [Objective](#objective)
2. [Plugin Pre-conditions](#plugin-pre-conditions)
3. [Test Cases](#test-cases)
   - [UserSettings_Audio_Description_Enable_Disable](#usersettings_audio_description_enable_disable)
   - [UserSettings_Check_On_AudioDescriptionChanged_Event](#usersettings_check_on_audiodescriptionchanged_event)
   - [UserSettings_Caption_Enable_Disable](#usersettings_caption_enable_disable)
   - [UserSettings_Check_On_CaptionsChanged_Event](#usersettings_check_on_captionschanged_event)
   - [UserSettings_PinControl_Enable_Disable](#usersettings_pincontrol_enable_disable)
   - [UserSettings_Check_On_PinControlChanged_Event](#usersettings_check_on_pincontrolchanged_event)
   - [UserSettings_LiveWatershed_Enable_Disable](#usersettings_livewatershed_enable_disable)
   - [UserSettings_Check_On_LiveWatershedChanged_Event](#usersettings_check_on_livewatershedchanged_event)
   - [UserSettings_PlaybackWatershed_Enable_Disable](#usersettings_playbackwatershed_enable_disable)
   - [UserSettings_Check_On_PlaybackWatershedChanged_Event](#usersettings_check_on_playbackwatershedchanged_event)
   - [UserSettings_BlockNotRatedContent_Enable_Disable](#usersettings_blocknotratedcontent_enable_disable)
   - [UserSettings_Check_On_BlockNotRatedContent_Event](#usersettings_check_on_blocknotratedcontent_event)
   - [UserSettings_PinOnPurchase_Enable_Disable](#usersettings_pinonpurchase_enable_disable)
   - [UserSettings_Check_On_PinOnPurchaseChanged_Event](#usersettings_check_on_pinonpurchasechanged_event)
   - [UserSettings_HighContrast_Enable_Disable](#usersettings_highcontrast_enable_disable)
   - [UserSettings_Check_On_HighContrastChanged_Event](#usersettings_check_on_highcontrastchanged_event)
   - [UserSettings_VoiceGuidance_Enable_Disable](#usersettings_voiceguidance_enable_disable)
   - [UserSettings_Check_On_VoiceGuidanceChanged_Event](#usersettings_check_on_voiceguidancechanged_event)
   - [UserSettings_VoiceGuidanceHints_Enable_Disable](#usersettings_voiceguidancehints_enable_disable)
   - [UserSettings_Check_On_VoiceGuidanceHintsChanged_Event](#usersettings_check_on_voiceguidancehintschanged_event)
   - [UserSettings_Set_Get_ContentPin](#usersettings_set_get_contentpin)
   - [UserSettings_Check_On_ContentPinChanged_Event](#usersettings_check_on_contentpinchanged_event)
   - [UserSettings_Set_Get_PrivacyMode](#usersettings_set_get_privacymode)
   - [UserSettings_Check_On_PrivacyModeChanged_Event](#usersettings_check_on_privacymodechanged_event)
   - [UserSettings_Set_Get_PreferredAudioLanguages](#usersettings_set_get_preferredaudiolanguages)
   - [UserSettings_Check_On_PreferredAudioLanguagesChanged_Event](#usersettings_check_on_preferredaudiolanguageschanged_event)
   - [UserSettings_Set_Get_PresentationLanguage](#usersettings_set_get_presentationlanguage)
   - [UserSettings_Check_On_PresentationLanguageChanged_Event](#usersettings_check_on_presentationlanguagechanged_event)
   - [UserSettings_Audio_Description_With_Empty_String](#usersettings_audio_description_with_empty_string)
   - [UserSettings_Audio_Description_With_Specialchars](#usersettings_audio_description_with_specialchars)
   - [UserSettings_Audio_Description_With_NumericValue](#usersettings_audio_description_with_numericvalue)
   - [UserSettings_Audio_Description_Without_Params](#usersettings_audio_description_without_params)
   - [UserSettings_Caption_With_Empty_String](#usersettings_caption_with_empty_string)
   - [UserSettings_Caption_With_Specialchars](#usersettings_caption_with_specialchars)
   - [UserSettings_Caption_With_NumericValue](#usersettings_caption_with_numericvalue)
   - [UserSettings_Caption_Without_Params](#usersettings_caption_without_params)
   - [UserSettings_PinControl_With_Empty_String](#usersettings_pincontrol_with_empty_string)
   - [UserSettings_PinControl_With_Specialchars](#usersettings_pincontrol_with_specialchars)
   - [UserSettings_PinControl_With_NumericValue](#usersettings_pincontrol_with_numericvalue)
   - [UserSettings_PinControl_Without_Params](#usersettings_pincontrol_without_params)
   - [UserSettings_LiveWatershed_With_Empty_String](#usersettings_livewatershed_with_empty_string)
   - [UserSettings_LiveWatershed_With_Specialchars](#usersettings_livewatershed_with_specialchars)
   - [UserSettings_LiveWatershed_With_NumericValue](#usersettings_livewatershed_with_numericvalue)
   - [UserSettings_LiveWatershed_Without_Params](#usersettings_livewatershed_without_params)
   - [UserSettings_PlaybackWatershed_With_Empty_String](#usersettings_playbackwatershed_with_empty_string)
   - [UserSettings_PlaybackWatershed_With_Specialchars](#usersettings_playbackwatershed_with_specialchars)
   - [UserSettings_PlaybackWatershed_With_NumericValue](#usersettings_playbackwatershed_with_numericvalue)
   - [UserSettings_PlaybackWatershed_Without_Params](#usersettings_playbackwatershed_without_params)
   - [UserSettings_BlockNotRatedContent_With_Empty_String](#usersettings_blocknotratedcontent_with_empty_string)
   - [UserSettings_BlockNotRatedContent_With_Specialchars](#usersettings_blocknotratedcontent_with_specialchars)
   - [UserSettings_BlockNotRatedContent_With_NumericValue](#usersettings_blocknotratedcontent_with_numericvalue)
   - [UserSettings_BlockNotRatedContent_Without_Params](#usersettings_blocknotratedcontent_without_params)
   - [UserSettings_PinOnPurchase_With_Empty_String](#usersettings_pinonpurchase_with_empty_string)
   - [UserSettings_PinOnPurchase_With_Specialchars](#usersettings_pinonpurchase_with_specialchars)
   - [UserSettings_PinOnPurchase_With_NumericValue](#usersettings_pinonpurchase_with_numericvalue)
   - [UserSettings_PinOnPurchase_Without_Params](#usersettings_pinonpurchase_without_params)
   - [UserSettings_HighContrast_With_Empty_String](#usersettings_highcontrast_with_empty_string)
   - [UserSettings_HighContrast_With_Specialchars](#usersettings_highcontrast_with_specialchars)
   - [UserSettings_GetMigrationState_Valid_Key](#usersettings_getmigrationstate_valid_key)
   - [UserSettings_GetMigrationStates](#usersettings_getmigrationstates)
   - [UserSettings_GetPreferredCaptionsLanguages](#usersettings_getpreferredcaptionslanguages)
   - [UserSettings_GetPreferredClosedCaptionService](#usersettings_getpreferredclosedcaptionservice)
   - [UserSettings_GetViewingRestrictions](#usersettings_getviewingrestrictions)
   - [UserSettings_GetViewingRestrictionsWindow](#usersettings_getviewingrestrictionswindow)
   - [UserSettings_GetVoiceGuidanceRate](#usersettings_getvoiceguidancerate)
   - [UserSettings_GetMigrationState_Invalid_Key](#usersettings_getmigrationstate_invalid_key)
   - [UserSettings_GetMigrationState_Empty_Key](#usersettings_getmigrationstate_empty_key)
   - [UserSettings_GetMigrationState_Numeric_Key](#usersettings_getmigrationstate_numeric_key)
   - [UserSettings_GetMigrationState_Specialchars_Key](#usersettings_getmigrationstate_specialchars_key)
   - [UserSettings_GetMigrationState_Without_Params](#usersettings_getmigrationstate_without_params)
   - [UserSettings_SetVoiceGuidanceRate_Above_Max](#usersettings_setvoiceguidancerate_above_max)
   - [UserSettings_SetVoiceGuidanceRate_Below_Min](#usersettings_setvoiceguidancerate_below_min)
   - [UserSettings_SetVoiceGuidanceRate_Without_Params](#usersettings_setvoiceguidancerate_without_params)
   - [UserSettings_SetPreferredCaptionsLanguages_Without_Params](#usersettings_setpreferredcaptionslanguages_without_params)
   - [UserSettings_SetPreferredClosedCaptionService_Without_Params](#usersettings_setpreferredclosedcaptionservice_without_params)
   - [UserSettings_SetViewingRestrictions_Without_Params](#usersettings_setviewingrestrictions_without_params)
   - [UserSettings_SetViewingRestrictionsWindow_Without_Params](#usersettings_setviewingrestrictionswindow_without_params)
   - [UserSettings_PreferredCaptionsLanguages_Set_And_Get_With_Event](#usersettings_preferredcaptionslanguages_set_and_get_with_event)
   - [UserSettings_PreferredClosedCaptionService_Set_And_Get_With_Event](#usersettings_preferredclosedcaptionservice_set_and_get_with_event)
   - [UserSettings_ViewingRestrictionsWindow_Set_And_Get_With_Event](#usersettings_viewingrestrictionswindow_set_and_get_with_event)
   - [UserSettings_VoiceGuidanceRate_Set_And_Get_With_Event](#usersettings_voiceguidancerate_set_and_get_with_event)
   - [UserSettings_ViewingRestrictions_Set_And_Get](#usersettings_viewingrestrictions_set_and_get)
   - [UserSettings_ViewingRestrictions_Set_And_Get_With_Event](#usersettings_viewingrestrictions_set_and_get_with_event)
4. [Plugin Post-conditions](#plugin-post-conditions)
5. [Test Attributes](#test-attributes)

## Objective

The **UserSettings** plugin is a Thunder (WPEFramework) component
accessible via JSON-RPC under the callsign `org.rdk.UserSettings` (version 1)

## Plugin Pre-conditions

### Plugin Pre-condition 1: Activate_Plugin

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Check Plugin Active Status | Check Active Status of UserSettings Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.UserSettings"}' http://127.0.0.1:9998/jsonrpc` | Verify that the plugin state is returned successfully |
| 2 | Activate Plugin | *(Conditional statement executed only if plugin is currently deactivated)*<br>Activate UserSettings Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.activate", "params": {"callsign": "org.rdk.UserSettings"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that the plugin is activated successfully |
| 3 | Check Plugin Active Status | *(Conditional statement executed only if plugin is activated in step 2)*<br>Check Active Status of UserSettings Plugin<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "Controller.1.status@org.rdk.UserSettings"}' http://127.0.0.1:9998/jsonrpc` | Verify plugin state is activated |

### Plugin Pre-condition 2: Register_And_Listen_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Subscribe to the onAudioDescriptionChanged event | Register a WebSocket event listener for `onAudioDescriptionChanged` to receive `onAudioDescriptionChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onAudioDescriptionChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 2 | Subscribe to the onCaptionsChanged event | Register a WebSocket event listener for `onCaptionsChanged` to receive `onCaptionsChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onCaptionsChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 3 | Subscribe to the onPinControlChanged event | Register a WebSocket event listener for `onPinControlChanged` to receive `onPinControlChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onPinControlChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 4 | Subscribe to the onLiveWatershedChanged event | Register a WebSocket event listener for `onLiveWatershedChanged` to receive `onLiveWatershedChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onLiveWatershedChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 5 | Subscribe to the onPlaybackWatershedChanged event | Register a WebSocket event listener for `onPlaybackWatershedChanged` to receive `onPlaybackWatershedChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onPlaybackWatershedChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 6 | Subscribe to the onPinOnPurchaseChanged event | Register a WebSocket event listener for `onPinOnPurchaseChanged` to receive `onPinOnPurchaseChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onPinOnPurchaseChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 7 | Subscribe to the onBlockNotRatedContentChanged event | Register a WebSocket event listener for `onBlockNotRatedContentChanged` to receive `onBlockNotRatedContentChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onBlockNotRatedContentChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 8 | Subscribe to the onHighContrastChanged event | Register a WebSocket event listener for `onHighContrastChanged` to receive `onHighContrastChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onHighContrastChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 9 | Subscribe to the onVoiceGuidanceChanged event | Register a WebSocket event listener for `onVoiceGuidanceChanged` to receive `onVoiceGuidanceChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onVoiceGuidanceChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 10 | Subscribe to the onVoiceGuidanceHintsChanged event | Register a WebSocket event listener for `onVoiceGuidanceHintsChanged` to receive `onVoiceGuidanceHintsChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onVoiceGuidanceHintsChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 11 | Subscribe to the onContentPinChanged event | Register a WebSocket event listener for `onContentPinChanged` to receive `onContentPinChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onContentPinChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 12 | Subscribe to the onPrivacyModeChanged event | Register a WebSocket event listener for `onPrivacyModeChanged` to receive `onPrivacyModeChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onPrivacyModeChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 13 | Subscribe to the onPreferredAudioLanguagesChanged event | Register a WebSocket event listener for `onPreferredAudioLanguagesChanged` to receive `onPreferredAudioLanguagesChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onPreferredAudioLanguagesChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 14 | Subscribe to the onPresentationLanguageChanged event | Register a WebSocket event listener for `onPresentationLanguageChanged` to receive `onPresentationLanguageChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onPresentationLanguageChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 15 | Subscribe to the onPreferredCaptionsLanguagesChanged event | Register a WebSocket event listener for `onPreferredCaptionsLanguagesChanged` to receive `onPreferredCaptionsLanguagesChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onPreferredCaptionsLanguagesChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 16 | Subscribe to the onPreferredClosedCaptionServiceChanged event | Register a WebSocket event listener for `onPreferredClosedCaptionServiceChanged` to receive `onPreferredClosedCaptionServiceChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onPreferredClosedCaptionServiceChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 17 | Subscribe to the onViewingRestrictionsChanged event | Register a WebSocket event listener for `onViewingRestrictionsChanged` to receive `onViewingRestrictionsChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onViewingRestrictionsChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 18 | Subscribe to the onViewingRestrictionsWindowChanged event | Register a WebSocket event listener for `onViewingRestrictionsWindowChanged` to receive `onViewingRestrictionsWindowChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onViewingRestrictionsWindowChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |
| 19 | Subscribe to the onVoiceGuidanceRateChanged event | Register a WebSocket event listener for `onVoiceGuidanceRateChanged` to receive `onVoiceGuidanceRateChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.register", "params": {"event": "onVoiceGuidanceRateChanged", "id": "client.events.1"}}` | Event registration should be established successfully and the event listener should be active |

## Test Cases

<a id="usersettings_audio_description_enable_disable"></a>
### TestCase Name
UserSettings_Audio_Description_Enable_Disable

### TestCase ID
US_01

### TestCase Objective
Verifying the enable/disable functionality of the audio description setting

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set audio description | Invoke setAudioDescription on org.rdk.UserSettings with enabled: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setAudioDescription", "params": {"enabled": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that audio description is set successfully |
| 3 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_check_on_audiodescriptionchanged_event"></a>
### TestCase Name
UserSettings_Check_On_AudioDescriptionChanged_Event

### TestCase ID
US_02

### TestCase Objective
Check if the event is triggered when the audio description enabled status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set audio description | Invoke setAudioDescription on org.rdk.UserSettings with enabled: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setAudioDescription", "params": {"enabled": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that audio description is set successfully |
| 3 | Listen for audio description changed event | Listen for `Event_On_AudioDescriptionChanged` event and wait up to 3 second(s) | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |
| 4 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_caption_enable_disable"></a>
### TestCase Name
UserSettings_Caption_Enable_Disable

### TestCase ID
US_03

### TestCase Objective
Verifying the enable/disable functionality of the caption setting

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set captions | Invoke setCaptions on org.rdk.UserSettings with enabled: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setCaptions", "params": {"enabled": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that captions is set successfully |
| 3 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_check_on_captionschanged_event"></a>
### TestCase Name
UserSettings_Check_On_CaptionsChanged_Event

### TestCase ID
US_04

### TestCase Objective
Check if the event is triggered when the caption enabled status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set captions | Invoke setCaptions on org.rdk.UserSettings with enabled: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setCaptions", "params": {"enabled": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that captions is set successfully |
| 3 | Listen for captions changed event | Listen for `Event_On_CaptionsChanged` event and wait up to 3 second(s) | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |
| 4 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_pincontrol_enable_disable"></a>
### TestCase Name
UserSettings_PinControl_Enable_Disable

### TestCase ID
US_05

### TestCase Objective
Verifying the enable/disable functionality of the pincontrol setting

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin control is returned successfully |
| 2 | Set pin control | Invoke setPinControl on org.rdk.UserSettings with pinControl: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinControl", "params": {"pinControl": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin control is set successfully |
| 3 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_check_on_pincontrolchanged_event"></a>
### TestCase Name
UserSettings_Check_On_PinControlChanged_Event

### TestCase ID
US_06

### TestCase Objective
Check if the event is triggered when the pincontrol enabled status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin control is returned successfully |
| 2 | Set pin control | Invoke setPinControl on org.rdk.UserSettings with pinControl: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinControl", "params": {"pinControl": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin control is set successfully |
| 3 | Listen for pin control changed event | Listen for `Event_On_PinControlChanged` event and wait up to 3 second(s) | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |
| 4 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_livewatershed_enable_disable"></a>
### TestCase Name
UserSettings_LiveWatershed_Enable_Disable

### TestCase ID
US_07

### TestCase Objective
Verifying the enable/disable functionality of the LiveWatershed setting

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the live watershed is returned successfully |
| 2 | Set live watershed | Invoke setLiveWatershed on org.rdk.UserSettings with liveWatershed: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setLiveWatershed", "params": {"liveWatershed": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that live watershed is set successfully |
| 3 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_check_on_livewatershedchanged_event"></a>
### TestCase Name
UserSettings_Check_On_LiveWatershedChanged_Event

### TestCase ID
US_08

### TestCase Objective
Check if the event is triggered when the livewatershed enabled status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the live watershed is returned successfully |
| 2 | Set live watershed | Invoke setLiveWatershed on org.rdk.UserSettings with liveWatershed: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setLiveWatershed", "params": {"liveWatershed": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that live watershed is set successfully |
| 3 | Listen for live watershed changed event | Listen for `Event_On_LiveWatershedChanged` event and wait up to 3 second(s) | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |
| 4 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_playbackwatershed_enable_disable"></a>
### TestCase Name
UserSettings_PlaybackWatershed_Enable_Disable

### TestCase ID
US_09

### TestCase Objective
Verifying the enable/disable functionality of the PlaybackWatershed setting

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the playback watershed is returned successfully |
| 2 | Set playback watershed | Invoke setPlaybackWatershed on org.rdk.UserSettings with playbackWatershed: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPlaybackWatershed", "params": {"playbackWatershed": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that playback watershed is set successfully |
| 3 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_check_on_playbackwatershedchanged_event"></a>
### TestCase Name
UserSettings_Check_On_PlaybackWatershedChanged_Event

### TestCase ID
US_10

### TestCase Objective
Check if the event is triggered when the playbackwatershed enabled status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the playback watershed is returned successfully |
| 2 | Set playback watershed | Invoke setPlaybackWatershed on org.rdk.UserSettings with playbackWatershed: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPlaybackWatershed", "params": {"playbackWatershed": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that playback watershed is set successfully |
| 3 | Listen for playback watershed changed event | Listen for `Event_On_PlaybackWatershedChanged` event and wait up to 3 second(s) | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |
| 4 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_blocknotratedcontent_enable_disable"></a>
### TestCase Name
UserSettings_BlockNotRatedContent_Enable_Disable

### TestCase ID
US_11

### TestCase Objective
Verifying the enable/disable functionality of the BlockNotRatedContent setting

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | Verify that the block not rated content is returned successfully |
| 2 | Set block not rated content | Invoke setBlockNotRatedContent on org.rdk.UserSettings with blockNotRatedContent: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setBlockNotRatedContent", "params": {"blockNotRatedContent": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that block not rated content is set successfully |
| 3 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_check_on_blocknotratedcontent_event"></a>
### TestCase Name
UserSettings_Check_On_BlockNotRatedContent_Event

### TestCase ID
US_12

### TestCase Objective
Check if the event is triggered when the BlockNotRatedContent enabled status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | Verify that the block not rated content is returned successfully |
| 2 | Set block not rated content | Invoke setBlockNotRatedContent on org.rdk.UserSettings with blockNotRatedContent: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setBlockNotRatedContent", "params": {"blockNotRatedContent": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that block not rated content is set successfully |
| 3 | Listen for block not rated content changed event | Listen for `Event_On_BlockNotRatedContentChanged` event and wait up to 3 second(s) | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |
| 4 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_pinonpurchase_enable_disable"></a>
### TestCase Name
UserSettings_PinOnPurchase_Enable_Disable

### TestCase ID
US_13

### TestCase Objective
Verifying the enable/disable functionality of the PinOnPurchase setting

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin on purchase is returned successfully |
| 2 | Set pin on purchase | Invoke setPinOnPurchase on org.rdk.UserSettings with pinOnPurchase: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinOnPurchase", "params": {"pinOnPurchase": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin on purchase is set successfully |
| 3 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_check_on_pinonpurchasechanged_event"></a>
### TestCase Name
UserSettings_Check_On_PinOnPurchaseChanged_Event

### TestCase ID
US_14

### TestCase Objective
Check if the event is triggered when the pinOnPurchase enabled status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin on purchase is returned successfully |
| 2 | Set pin on purchase | Invoke setPinOnPurchase on org.rdk.UserSettings with pinOnPurchase: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinOnPurchase", "params": {"pinOnPurchase": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin on purchase is set successfully |
| 3 | Listen for pin on purchase changed event | Listen for `Event_On_PinOnPurchaseChanged` event and wait up to 3 second(s) | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |
| 4 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_highcontrast_enable_disable"></a>
### TestCase Name
UserSettings_HighContrast_Enable_Disable

### TestCase ID
US_15

### TestCase Objective
Verifying the enable/disable functionality of the HighContrast setting

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get high contrast | Invoke getHighContrast on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getHighContrast"}' http://127.0.0.1:9998/jsonrpc` | Verify that the high contrast is returned successfully |
| 2 | Set high contrast | Invoke setHighContrast on org.rdk.UserSettings with enabled: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setHighContrast", "params": {"enabled": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that high contrast is set successfully |
| 3 | Get high contrast | Invoke getHighContrast on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getHighContrast"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_check_on_highcontrastchanged_event"></a>
### TestCase Name
UserSettings_Check_On_HighContrastChanged_Event

### TestCase ID
US_16

### TestCase Objective
Check if the event is triggered when the HighContrastChanged enabled status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get high contrast | Invoke getHighContrast on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getHighContrast"}' http://127.0.0.1:9998/jsonrpc` | Verify that the high contrast is returned successfully |
| 2 | Set high contrast | Invoke setHighContrast on org.rdk.UserSettings with enabled: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setHighContrast", "params": {"enabled": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that high contrast is set successfully |
| 3 | Listen for high contrast changed event | Listen for `Event_On_HighContrastChanged` event and wait up to 3 second(s) | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |
| 4 | Get high contrast | Invoke getHighContrast on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getHighContrast"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_voiceguidance_enable_disable"></a>
### TestCase Name
UserSettings_VoiceGuidance_Enable_Disable

### TestCase ID
US_17

### TestCase Objective
Verifying the enable/disable functionality of the VoiceGuidance setting

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get voice guidance | Invoke getVoiceGuidance on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getVoiceGuidance"}' http://127.0.0.1:9998/jsonrpc` | Verify that the voice guidance is returned successfully |
| 2 | Set voice guidance | Invoke setVoiceGuidance on org.rdk.UserSettings with enabled: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setVoiceGuidance", "params": {"enabled": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that voice guidance is set successfully |
| 3 | Get voice guidance | Invoke getVoiceGuidance on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getVoiceGuidance"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_check_on_voiceguidancechanged_event"></a>
### TestCase Name
UserSettings_Check_On_VoiceGuidanceChanged_Event

### TestCase ID
US_18

### TestCase Objective
Check if the event is triggered when the VoiceGuidanceChanged enabled status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get voice guidance | Invoke getVoiceGuidance on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getVoiceGuidance"}' http://127.0.0.1:9998/jsonrpc` | Verify that the voice guidance is returned successfully |
| 2 | Set voice guidance | Invoke setVoiceGuidance on org.rdk.UserSettings with enabled: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setVoiceGuidance", "params": {"enabled": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that voice guidance is set successfully |
| 3 | Listen for voice guidance changed event | Listen for `Event_On_VoiceGuidanceChanged` event and wait up to 3 second(s) | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |
| 4 | Get voice guidance | Invoke getVoiceGuidance on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getVoiceGuidance"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_voiceguidancehints_enable_disable"></a>
### TestCase Name
UserSettings_VoiceGuidanceHints_Enable_Disable

### TestCase ID
US_19

### TestCase Objective
Verifying the enable/disable functionality of the VoiceGuidanceHints setting

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get voice guidance hints | Invoke getVoiceGuidanceHints on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getVoiceGuidanceHints"}' http://127.0.0.1:9998/jsonrpc` | Verify that the voice guidance hints is returned successfully |
| 2 | Set voice guidance hints | Invoke setVoiceGuidanceHints on org.rdk.UserSettings with hints: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setVoiceGuidanceHints", "params": {"hints": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that voice guidance hints is set successfully |
| 3 | Get voice guidance hints | Invoke getVoiceGuidanceHints on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getVoiceGuidanceHints"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_check_on_voiceguidancehintschanged_event"></a>
### TestCase Name
UserSettings_Check_On_VoiceGuidanceHintsChanged_Event

### TestCase ID
US_20

### TestCase Objective
Check if the event is triggered when the VoiceGuidanceHintsChanged enabled status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get voice guidance hints | Invoke getVoiceGuidanceHints on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getVoiceGuidanceHints"}' http://127.0.0.1:9998/jsonrpc` | Verify that the voice guidance hints is returned successfully |
| 2 | Set voice guidance hints | Invoke setVoiceGuidanceHints on org.rdk.UserSettings with hints: "<result_step_1>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setVoiceGuidanceHints", "params": {"hints": "<result_step_1>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that voice guidance hints is set successfully |
| 3 | Listen for voice guidance hints changed event | Listen for `Event_On_VoiceGuidanceHintsChanged` event and wait up to 3 second(s) | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |
| 4 | Get voice guidance hints | Invoke getVoiceGuidanceHints on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getVoiceGuidanceHints"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state matches toggled value from step 1 |

---

<a id="usersettings_set_get_contentpin"></a>
### TestCase Name
UserSettings_Set_Get_ContentPin

### TestCase ID
US_21

### TestCase Objective
Check whether the contentpin can be successfully set and retrieved

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get content pin | Invoke getContentPin on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getContentPin"}' http://127.0.0.1:9998/jsonrpc` | Verify that the content pin is returned successfully |
| 2 | Set content pin | Invoke setContentPin on org.rdk.UserSettings with contentPin: "<USERSETTINGS_CONTENT_PIN>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setContentPin", "params": {"contentPin": "<USERSETTINGS_CONTENT_PIN>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that content pin is set successfully |
| 3 | Get content pin | Invoke getContentPin on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getContentPin"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `<USERSETTINGS_CONTENT_PIN>` |

---

<a id="usersettings_check_on_contentpinchanged_event"></a>
### TestCase Name
UserSettings_Check_On_ContentPinChanged_Event

### TestCase ID
US_22

### TestCase Objective
Check if the event is triggered when the content pin status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get content pin | Invoke getContentPin on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getContentPin"}' http://127.0.0.1:9998/jsonrpc` | Verify that the content pin is returned successfully |
| 2 | Set content pin | Invoke setContentPin on org.rdk.UserSettings with contentPin: "<USERSETTINGS_CONTENT_PIN>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setContentPin", "params": {"contentPin": "<USERSETTINGS_CONTENT_PIN>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that content pin is set successfully |
| 3 | Listen for content pin changed event | Listen for `Event_On_ContentPinChanged` event and wait up to 3 second(s) | Verify that the event is received and validated successfully |
| 4 | Get content pin | Invoke getContentPin on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getContentPin"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `<USERSETTINGS_CONTENT_PIN>` |

---

<a id="usersettings_set_get_privacymode"></a>
### TestCase Name
UserSettings_Set_Get_PrivacyMode

### TestCase ID
US_23

### TestCase Objective
Check whether the privacymode can be successfully set and retrieved

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get privacy mode | Invoke getPrivacyMode on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPrivacyMode"}' http://127.0.0.1:9998/jsonrpc` | Verify that the privacy mode is returned successfully |
| 2 | Set privacy mode | Invoke setPrivacyMode on org.rdk.UserSettings with privacyMode: "<USERSETTINGS_PRIVACY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPrivacyMode", "params": {"privacyMode": "<USERSETTINGS_PRIVACY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that privacy mode is set successfully |
| 3 | Get privacy mode | Invoke getPrivacyMode on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPrivacyMode"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and returned value matches the iterated value set in the previous step |

---

<a id="usersettings_check_on_privacymodechanged_event"></a>
### TestCase Name
UserSettings_Check_On_PrivacyModeChanged_Event

### TestCase ID
US_24

### TestCase Objective
Check if the event is triggered when the privacy mode status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get privacy mode | Invoke getPrivacyMode on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPrivacyMode"}' http://127.0.0.1:9998/jsonrpc` | Verify that the privacy mode is returned successfully |
| 2 | Set privacy mode | Invoke setPrivacyMode on org.rdk.UserSettings with privacyMode: "<USERSETTINGS_PRIVACY_MODE>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPrivacyMode", "params": {"privacyMode": "<USERSETTINGS_PRIVACY_MODE>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that privacy mode is set successfully |
| 3 | Listen for privacy mode changed event | Listen for `Event_On_PrivacyModeChanged` event and wait up to 3 second(s) | API should return `success`: `true` and returned value matches the iterated value set in the previous step |
| 4 | Get privacy mode | Invoke getPrivacyMode on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPrivacyMode"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and returned value matches the iterated value set in the previous step |

---

<a id="usersettings_set_get_preferredaudiolanguages"></a>
### TestCase Name
UserSettings_Set_Get_PreferredAudioLanguages

### TestCase ID
US_25

### TestCase Objective
Check whether the preferred audio languages can be successfully set and retrieved

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get preferred audio languages | Invoke getPreferredAudioLanguages on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPreferredAudioLanguages"}' http://127.0.0.1:9998/jsonrpc` | Verify that the preferred audio languages is returned successfully |
| 2 | Set preferred audio languages | Invoke setPreferredAudioLanguages on org.rdk.UserSettings with preferredLanguages: "<USERSETTINGS_PREFERRED_AUDIOLANGUAGES>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPreferredAudioLanguages", "params": {"preferredLanguages": "<USERSETTINGS_PREFERRED_AUDIOLANGUAGES>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that preferred audio languages is set successfully |
| 3 | Get preferred audio languages | Invoke getPreferredAudioLanguages on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPreferredAudioLanguages"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and returned value matches the iterated value set in the previous step |

---

<a id="usersettings_check_on_preferredaudiolanguageschanged_event"></a>
### TestCase Name
UserSettings_Check_On_PreferredAudioLanguagesChanged_Event

### TestCase ID
US_26

### TestCase Objective
Check if the event is triggered when the preferred audio languages status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get preferred audio languages | Invoke getPreferredAudioLanguages on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPreferredAudioLanguages"}' http://127.0.0.1:9998/jsonrpc` | Verify that the preferred audio languages is returned successfully |
| 2 | Set preferred audio languages | Invoke setPreferredAudioLanguages on org.rdk.UserSettings with preferredLanguages: "<USERSETTINGS_PREFERRED_AUDIOLANGUAGES>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPreferredAudioLanguages", "params": {"preferredLanguages": "<USERSETTINGS_PREFERRED_AUDIOLANGUAGES>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that preferred audio languages is set successfully |
| 3 | Listen for preferred audio languages changed event | Listen for `Event_On_PreferredAudioLanguagesChanged` event and wait up to 3 second(s) | API should return `success`: `true` and returned value matches the iterated value set in the previous step |
| 4 | Get preferred audio languages | Invoke getPreferredAudioLanguages on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPreferredAudioLanguages"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and returned value matches the iterated value set in the previous step |

---

<a id="usersettings_set_get_presentationlanguage"></a>
### TestCase Name
UserSettings_Set_Get_PresentationLanguage

### TestCase ID
US_27

### TestCase Objective
Check whether the presentation language can be successfully set and retrieved

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get presentation language | Invoke getPresentationLanguage on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPresentationLanguage"}' http://127.0.0.1:9998/jsonrpc` | Verify that the presentation language is returned successfully |
| 2 | Set presentation language | Invoke setPresentationLanguage on org.rdk.UserSettings with presentationLanguage: "<USERSETTINGS_PRESENTATION_LANGUAGES>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPresentationLanguage", "params": {"presentationLanguage": "<USERSETTINGS_PRESENTATION_LANGUAGES>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that presentation language is set successfully |
| 3 | Get presentation language | Invoke getPresentationLanguage on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPresentationLanguage"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and returned value matches the iterated value set in the previous step |

---

<a id="usersettings_check_on_presentationlanguagechanged_event"></a>
### TestCase Name
UserSettings_Check_On_PresentationLanguageChanged_Event

### TestCase ID
US_28

### TestCase Objective
Check if the event is triggered when the presentation language status changes

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get presentation language | Invoke getPresentationLanguage on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPresentationLanguage"}' http://127.0.0.1:9998/jsonrpc` | Verify that the presentation language is returned successfully |
| 2 | Set presentation language | Invoke setPresentationLanguage on org.rdk.UserSettings with presentationLanguage: "<USERSETTINGS_PRESENTATION_LANGUAGES>"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPresentationLanguage", "params": {"presentationLanguage": "<USERSETTINGS_PRESENTATION_LANGUAGES>"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that presentation language is set successfully |
| 3 | Listen for presentation language changed event | Listen for `Event_On_PresentationLanguageChanged` event and wait up to 3 second(s) | API should return `success`: `true` and returned value matches the iterated value set in the previous step |
| 4 | Get presentation language | Invoke getPresentationLanguage on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPresentationLanguage"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and returned value matches the iterated value set in the previous step |

---

<a id="usersettings_audio_description_with_empty_string"></a>
### TestCase Name
UserSettings_Audio_Description_With_Empty_String

### TestCase ID
US_29

### TestCase Objective
Verify setAudioDescription with enabled set to an empty string to ensure the API handles empty values appropriately

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set audio description | Invoke setAudioDescription on org.rdk.UserSettings with enabled: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setAudioDescription", "params": {"enabled": ""}}' http://127.0.0.1:9998/jsonrpc` | Confirm that audio description is set successfully |
| 3 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |

---

<a id="usersettings_audio_description_with_specialchars"></a>
### TestCase Name
UserSettings_Audio_Description_With_Specialchars

### TestCase ID
US_30

### TestCase Objective
Verify setAudioDescription with enabled set to a special character to ensure the API rejects special character input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set audio description | Invoke setAudioDescription on org.rdk.UserSettings with enabled: "@#$%^*()"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setAudioDescription", "params": {"enabled": "@#$%^*()"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that audio description is set successfully |
| 3 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |

---

<a id="usersettings_audio_description_with_numericvalue"></a>
### TestCase Name
UserSettings_Audio_Description_With_NumericValue

### TestCase ID
US_31

### TestCase Objective
Verify setAudioDescription with enabled set to a numeric value to ensure the API rejects non-boolean input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set audio description | Invoke setAudioDescription on org.rdk.UserSettings with enabled: 1234<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setAudioDescription", "params": {"enabled": 1234}}' http://127.0.0.1:9998/jsonrpc` | Confirm that audio description is set successfully |
| 3 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |

---

<a id="usersettings_audio_description_without_params"></a>
### TestCase Name
UserSettings_Audio_Description_Without_Params

### TestCase ID
US_32

### TestCase Objective
Verify the setAudioDescription API behavior when the enabled parameter is omitted, to ensure it handles the scenario correctly

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set audio description | Invoke setAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | Confirm that audio description is set successfully |
| 3 | Get audio description | Invoke getAudioDescription on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getAudioDescription"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |

---

<a id="usersettings_caption_with_empty_string"></a>
### TestCase Name
UserSettings_Caption_With_Empty_String

### TestCase ID
US_33

### TestCase Objective
Verify setCaptions with enabled set to an empty string to ensure the API handles empty values appropriately

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set captions | Invoke setCaptions on org.rdk.UserSettings with enabled: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setCaptions", "params": {"enabled": ""}}' http://127.0.0.1:9998/jsonrpc` | Confirm that captions is set successfully |
| 3 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |

---

<a id="usersettings_caption_with_specialchars"></a>
### TestCase Name
UserSettings_Caption_With_Specialchars

### TestCase ID
US_34

### TestCase Objective
Verify setCaptions with enabled set to a special character to ensure the API rejects special character input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set captions | Invoke setCaptions on org.rdk.UserSettings with enabled: "@#$%^*()"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setCaptions", "params": {"enabled": "@#$%^*()"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that captions is set successfully |
| 3 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |

---

<a id="usersettings_caption_with_numericvalue"></a>
### TestCase Name
UserSettings_Caption_With_NumericValue

### TestCase ID
US_35

### TestCase Objective
Verify setCaptions with enabled set to a numeric value to ensure the API rejects non-boolean input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set captions | Invoke setCaptions on org.rdk.UserSettings with enabled: 1234<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setCaptions", "params": {"enabled": 1234}}' http://127.0.0.1:9998/jsonrpc` | Confirm that captions is set successfully |
| 3 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |

---

<a id="usersettings_caption_without_params"></a>
### TestCase Name
UserSettings_Caption_Without_Params

### TestCase ID
US_36

### TestCase Objective
Verify the setCaptions API behavior when the enabled parameter is omitted, to ensure it handles the scenario correctly

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |
| 2 | Set captions | Invoke setCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setCaptions"}' http://127.0.0.1:9998/jsonrpc` | Confirm that captions is set successfully |
| 3 | Get captions | Invoke getCaptions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getCaptions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `true` and `enabled` state returned |

---

<a id="usersettings_pincontrol_with_empty_string"></a>
### TestCase Name
UserSettings_PinControl_With_Empty_String

### TestCase ID
US_37

### TestCase Objective
Verify setPinControl with pinControl set to an empty string to ensure the API handles empty values appropriately

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin control is returned successfully |
| 2 | Set pin control | Invoke setPinControl on org.rdk.UserSettings with pinControl: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinControl", "params": {"pinControl": ""}}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin control is set successfully |
| 3 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_pincontrol_with_specialchars"></a>
### TestCase Name
UserSettings_PinControl_With_Specialchars

### TestCase ID
US_38

### TestCase Objective
Verify setPinControl with pinControl set to a special character to ensure the API rejects special character input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin control is returned successfully |
| 2 | Set pin control | Invoke setPinControl on org.rdk.UserSettings with pinControl: "@#$%^*()"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinControl", "params": {"pinControl": "@#$%^*()"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin control is set successfully |
| 3 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_pincontrol_with_numericvalue"></a>
### TestCase Name
UserSettings_PinControl_With_NumericValue

### TestCase ID
US_39

### TestCase Objective
Verify setPinControl with pinControl set to a numeric value to ensure the API rejects non-boolean input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin control is returned successfully |
| 2 | Set pin control | Invoke setPinControl on org.rdk.UserSettings with pinControl: 1234<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinControl", "params": {"pinControl": 1234}}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin control is set successfully |
| 3 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_pincontrol_without_params"></a>
### TestCase Name
UserSettings_PinControl_Without_Params

### TestCase ID
US_40

### TestCase Objective
Verify setPinControl API behavior when the pinControl parameter is omitted, to ensure it handles the scenario correctly

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin control is returned successfully |
| 2 | Set pin control | Invoke setPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinControl"}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin control is set successfully |
| 3 | Get pin control | Invoke getPinControl on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinControl"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_livewatershed_with_empty_string"></a>
### TestCase Name
UserSettings_LiveWatershed_With_Empty_String

### TestCase ID
US_41

### TestCase Objective
Verify setLiveWatershed with liveWatershed set to an empty string to ensure the API handles empty values appropriately

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the live watershed is returned successfully |
| 2 | Set live watershed | Invoke setLiveWatershed on org.rdk.UserSettings with liveWatershed: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setLiveWatershed", "params": {"liveWatershed": ""}}' http://127.0.0.1:9998/jsonrpc` | Confirm that live watershed is set successfully |
| 3 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_livewatershed_with_specialchars"></a>
### TestCase Name
UserSettings_LiveWatershed_With_Specialchars

### TestCase ID
US_42

### TestCase Objective
Verify setLiveWatershed with liveWatershed set to a special character to ensure the API rejects special character input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the live watershed is returned successfully |
| 2 | Set live watershed | Invoke setLiveWatershed on org.rdk.UserSettings with liveWatershed: "@#$%^*()"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setLiveWatershed", "params": {"liveWatershed": "@#$%^*()"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that live watershed is set successfully |
| 3 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_livewatershed_with_numericvalue"></a>
### TestCase Name
UserSettings_LiveWatershed_With_NumericValue

### TestCase ID
US_43

### TestCase Objective
Verify setLiveWatershed with liveWatershed set to a numeric value to ensure the API rejects non-boolean input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the live watershed is returned successfully |
| 2 | Set live watershed | Invoke setLiveWatershed on org.rdk.UserSettings with liveWatershed: 1234<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setLiveWatershed", "params": {"liveWatershed": 1234}}' http://127.0.0.1:9998/jsonrpc` | Confirm that live watershed is set successfully |
| 3 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_livewatershed_without_params"></a>
### TestCase Name
UserSettings_LiveWatershed_Without_Params

### TestCase ID
US_44

### TestCase Objective
Verify setLiveWatershed API behavior when the liveWatershed parameter is omitted, to ensure it handles the scenario correctly

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the live watershed is returned successfully |
| 2 | Set live watershed | Invoke setLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | Confirm that live watershed is set successfully |
| 3 | Get live watershed | Invoke getLiveWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getLiveWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_playbackwatershed_with_empty_string"></a>
### TestCase Name
UserSettings_PlaybackWatershed_With_Empty_String

### TestCase ID
US_45

### TestCase Objective
Verify setPlaybackWatershed with playbackWatershed set to an empty string to ensure the API handles empty values appropriately

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the playback watershed is returned successfully |
| 2 | Set playback watershed | Invoke setPlaybackWatershed on org.rdk.UserSettings with playbackWatershed: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPlaybackWatershed", "params": {"playbackWatershed": ""}}' http://127.0.0.1:9998/jsonrpc` | Confirm that playback watershed is set successfully |
| 3 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_playbackwatershed_with_specialchars"></a>
### TestCase Name
UserSettings_PlaybackWatershed_With_Specialchars

### TestCase ID
US_46

### TestCase Objective
Verify setPlaybackWatershed with playbackWatershed set to a special character to ensure the API rejects special character input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the playback watershed is returned successfully |
| 2 | Set playback watershed | Invoke setPlaybackWatershed on org.rdk.UserSettings with playbackWatershed: "@#$%^*()"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPlaybackWatershed", "params": {"playbackWatershed": "@#$%^*()"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that playback watershed is set successfully |
| 3 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_playbackwatershed_with_numericvalue"></a>
### TestCase Name
UserSettings_PlaybackWatershed_With_NumericValue

### TestCase ID
US_47

### TestCase Objective
Verify setPlaybackWatershed with playbackWatershed set to a numeric value to ensure the API rejects non-boolean input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the playback watershed is returned successfully |
| 2 | Set playback watershed | Invoke setPlaybackWatershed on org.rdk.UserSettings with playbackWatershed: 1234<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPlaybackWatershed", "params": {"playbackWatershed": 1234}}' http://127.0.0.1:9998/jsonrpc` | Confirm that playback watershed is set successfully |
| 3 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_playbackwatershed_without_params"></a>
### TestCase Name
UserSettings_PlaybackWatershed_Without_Params

### TestCase ID
US_48

### TestCase Objective
Verify setPlaybackWatershed API behavior when the playbackWatershed parameter is omitted, to ensure it handles the scenario correctly

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the playback watershed is returned successfully |
| 2 | Set playback watershed | Invoke setPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | Confirm that playback watershed is set successfully |
| 3 | Get playback watershed | Invoke getPlaybackWatershed on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPlaybackWatershed"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_blocknotratedcontent_with_empty_string"></a>
### TestCase Name
UserSettings_BlockNotRatedContent_With_Empty_String

### TestCase ID
US_49

### TestCase Objective
Verify setBlockNotRatedContent with blockNotRatedContent set to an empty string to ensure the API handles empty values appropriately

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | Verify that the block not rated content is returned successfully |
| 2 | Set block not rated content | Invoke setBlockNotRatedContent on org.rdk.UserSettings with blockNotRatedContent: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setBlockNotRatedContent", "params": {"blockNotRatedContent": ""}}' http://127.0.0.1:9998/jsonrpc` | Confirm that block not rated content is set successfully |
| 3 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_blocknotratedcontent_with_specialchars"></a>
### TestCase Name
UserSettings_BlockNotRatedContent_With_Specialchars

### TestCase ID
US_50

### TestCase Objective
Verify setBlockNotRatedContent with blockNotRatedContent set to a special character to ensure the API rejects special character input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | Verify that the block not rated content is returned successfully |
| 2 | Set block not rated content | Invoke setBlockNotRatedContent on org.rdk.UserSettings with blockNotRatedContent: "@#$%^*()"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setBlockNotRatedContent", "params": {"blockNotRatedContent": "@#$%^*()"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that block not rated content is set successfully |
| 3 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_blocknotratedcontent_with_numericvalue"></a>
### TestCase Name
UserSettings_BlockNotRatedContent_With_NumericValue

### TestCase ID
US_51

### TestCase Objective
Verify setBlockNotRatedContent with blockNotRatedContent set to a numeric value to ensure the API rejects non-boolean input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | Verify that the block not rated content is returned successfully |
| 2 | Set block not rated content | Invoke setBlockNotRatedContent on org.rdk.UserSettings with blockNotRatedContent: 1234<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setBlockNotRatedContent", "params": {"blockNotRatedContent": 1234}}' http://127.0.0.1:9998/jsonrpc` | Confirm that block not rated content is set successfully |
| 3 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_blocknotratedcontent_without_params"></a>
### TestCase Name
UserSettings_BlockNotRatedContent_Without_Params

### TestCase ID
US_52

### TestCase Objective
Verify setBlockNotRatedContent API behavior when the blockNotRatedContent parameter is omitted, to ensure it handles the scenario correctly

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | Verify that the block not rated content is returned successfully |
| 2 | Set block not rated content | Invoke setBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | Confirm that block not rated content is set successfully |
| 3 | Get block not rated content | Invoke getBlockNotRatedContent on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getBlockNotRatedContent"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_pinonpurchase_with_empty_string"></a>
### TestCase Name
UserSettings_PinOnPurchase_With_Empty_String

### TestCase ID
US_53

### TestCase Objective
Verify setPinOnPurchase with pinOnPurchase set to an empty string to ensure the API handles empty values appropriately

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin on purchase is returned successfully |
| 2 | Set pin on purchase | Invoke setPinOnPurchase on org.rdk.UserSettings with pinOnPurchase: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinOnPurchase", "params": {"pinOnPurchase": ""}}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin on purchase is set successfully |
| 3 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_pinonpurchase_with_specialchars"></a>
### TestCase Name
UserSettings_PinOnPurchase_With_Specialchars

### TestCase ID
US_54

### TestCase Objective
Verify setPinOnPurchase with pinOnPurchase set to a special character to ensure the API rejects special character input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin on purchase is returned successfully |
| 2 | Set pin on purchase | Invoke setPinOnPurchase on org.rdk.UserSettings with pinOnPurchase: "@#$%^*()"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinOnPurchase", "params": {"pinOnPurchase": "@#$%^*()"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin on purchase is set successfully |
| 3 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_pinonpurchase_with_numericvalue"></a>
### TestCase Name
UserSettings_PinOnPurchase_With_NumericValue

### TestCase ID
US_55

### TestCase Objective
Verify setPinOnPurchase with pinOnPurchase set to a numeric value to ensure the API rejects non-boolean input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin on purchase is returned successfully |
| 2 | Set pin on purchase | Invoke setPinOnPurchase on org.rdk.UserSettings with pinOnPurchase: 1234<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinOnPurchase", "params": {"pinOnPurchase": 1234}}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin on purchase is set successfully |
| 3 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_pinonpurchase_without_params"></a>
### TestCase Name
UserSettings_PinOnPurchase_Without_Params

### TestCase ID
US_56

### TestCase Objective
Verify setPinOnPurchase API behavior when the pinOnPurchase parameter is omitted, to ensure it handles the scenario correctly

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | Verify that the pin on purchase is returned successfully |
| 2 | Set pin on purchase | Invoke setPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | Confirm that pin on purchase is set successfully |
| 3 | Get pin on purchase | Invoke getPinOnPurchase on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPinOnPurchase"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_highcontrast_with_empty_string"></a>
### TestCase Name
UserSettings_HighContrast_With_Empty_String

### TestCase ID
US_57

### TestCase Objective
Verify setHighContrast with enabled set to an empty string to ensure the API handles empty values appropriately

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get high contrast | Invoke getHighContrast on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getHighContrast"}' http://127.0.0.1:9998/jsonrpc` | Verify that the high contrast is returned successfully |
| 2 | Set high contrast | Invoke setHighContrast on org.rdk.UserSettings with enabled: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setHighContrast", "params": {"enabled": ""}}' http://127.0.0.1:9998/jsonrpc` | Confirm that high contrast is set successfully |
| 3 | Get high contrast | Invoke getHighContrast on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getHighContrast"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_highcontrast_with_specialchars"></a>
### TestCase Name
UserSettings_HighContrast_With_Specialchars

### TestCase ID
US_58

### TestCase Objective
Verify setHighContrast with enabled set to a special character to ensure the API rejects special character input

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get high contrast | Invoke getHighContrast on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getHighContrast"}' http://127.0.0.1:9998/jsonrpc` | Verify that the high contrast is returned successfully |
| 2 | Set high contrast | Invoke setHighContrast on org.rdk.UserSettings with enabled: "false"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setHighContrast", "params": {"enabled": false}}' http://127.0.0.1:9998/jsonrpc` | Confirm that high contrast is set successfully |
| 3 | Set high contrast | Invoke setHighContrast on org.rdk.UserSettings with enabled: "@#$%^*()"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setHighContrast", "params": {"enabled": "@#$%^*()"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that high contrast is set successfully |
| 4 | Get high contrast | Invoke getHighContrast on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getHighContrast"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `false` |

---

<a id="usersettings_getmigrationstate_valid_key"></a>
### TestCase Name
UserSettings_GetMigrationState_Valid_Key

### TestCase ID
US_59

### TestCase Objective
Verify getMigrationState returns a boolean requiresMigration for a documented key

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get migration state | Invoke getMigrationState on org.rdk.UserSettings with key: "PRIVACY_MODE"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getMigrationState", "params": {"key": "PRIVACY_MODE"}}' http://127.0.0.1:9998/jsonrpc` | Verify that the migration state is returned successfully |

---

<a id="usersettings_getmigrationstates"></a>
### TestCase Name
UserSettings_GetMigrationStates

### TestCase ID
US_60

### TestCase Objective
Verify getMigrationStates returns the migration state of all keys

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get migration states | Invoke getMigrationStates on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getMigrationStates"}' http://127.0.0.1:9998/jsonrpc` | Verify that the migration states is returned successfully |

---

<a id="usersettings_getpreferredcaptionslanguages"></a>
### TestCase Name
UserSettings_GetPreferredCaptionsLanguages

### TestCase ID
US_61

### TestCase Objective
Verify getPreferredCaptionsLanguages returns successfully

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get preferred captions languages | Invoke getPreferredCaptionsLanguages on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPreferredCaptionsLanguages"}' http://127.0.0.1:9998/jsonrpc` | Verify that the preferred captions languages is returned successfully |

---

<a id="usersettings_getpreferredclosedcaptionservice"></a>
### TestCase Name
UserSettings_GetPreferredClosedCaptionService

### TestCase ID
US_62

### TestCase Objective
Verify getPreferredClosedCaptionService returns successfully

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get preferred closed caption service | Invoke getPreferredClosedCaptionService on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPreferredClosedCaptionService"}' http://127.0.0.1:9998/jsonrpc` | Verify that the preferred closed caption service is returned successfully |

---

<a id="usersettings_getviewingrestrictions"></a>
### TestCase Name
UserSettings_GetViewingRestrictions

### TestCase ID
US_63

### TestCase Objective
Verify getViewingRestrictions returns successfully

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get viewing restrictions | Invoke getViewingRestrictions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getViewingRestrictions"}' http://127.0.0.1:9998/jsonrpc` | Verify that the viewing restrictions is returned successfully |

---

<a id="usersettings_getviewingrestrictionswindow"></a>
### TestCase Name
UserSettings_GetViewingRestrictionsWindow

### TestCase ID
US_64

### TestCase Objective
Verify getViewingRestrictionsWindow returns successfully

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get viewing restrictions window | Invoke getViewingRestrictionsWindow on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getViewingRestrictionsWindow"}' http://127.0.0.1:9998/jsonrpc` | Verify that the viewing restrictions window is returned successfully |

---

<a id="usersettings_getvoiceguidancerate"></a>
### TestCase Name
UserSettings_GetVoiceGuidanceRate

### TestCase ID
US_65

### TestCase Objective
Verify getVoiceGuidanceRate returns successfully

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get voice guidance rate | Invoke getVoiceGuidanceRate on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getVoiceGuidanceRate"}' http://127.0.0.1:9998/jsonrpc` | Verify that the voice guidance rate is returned successfully |

---

<a id="usersettings_getmigrationstate_invalid_key"></a>
### TestCase Name
UserSettings_GetMigrationState_Invalid_Key

### TestCase ID
US_66

### TestCase Objective
Verify getMigrationState with an unrecognized key is rejected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get migration state | Invoke getMigrationState on org.rdk.UserSettings with key: "INVALID_KEY"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getMigrationState", "params": {"key": "INVALID_KEY"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_getmigrationstate_empty_key"></a>
### TestCase Name
UserSettings_GetMigrationState_Empty_Key

### TestCase ID
US_67

### TestCase Objective
Verify getMigrationState with an empty key is rejected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get migration state | Invoke getMigrationState on org.rdk.UserSettings with key: ""<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getMigrationState", "params": {"key": ""}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_getmigrationstate_numeric_key"></a>
### TestCase Name
UserSettings_GetMigrationState_Numeric_Key

### TestCase ID
US_68

### TestCase Objective
Verify getMigrationState with a numeric key is rejected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get migration state | Invoke getMigrationState on org.rdk.UserSettings with key: 123<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getMigrationState", "params": {"key": 123}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_getmigrationstate_specialchars_key"></a>
### TestCase Name
UserSettings_GetMigrationState_Specialchars_Key

### TestCase ID
US_69

### TestCase Objective
Verify getMigrationState with special characters in key is rejected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get migration state | Invoke getMigrationState on org.rdk.UserSettings with key: "()^*!"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getMigrationState", "params": {"key": "()^*!"}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_getmigrationstate_without_params"></a>
### TestCase Name
UserSettings_GetMigrationState_Without_Params

### TestCase ID
US_70

### TestCase Objective
Verify getMigrationState without the key parameter is rejected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get migration state | Invoke getMigrationState on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getMigrationState"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_setvoiceguidancerate_above_max"></a>
### TestCase Name
UserSettings_SetVoiceGuidanceRate_Above_Max

### TestCase ID
US_71

### TestCase Objective
Verify setVoiceGuidanceRate above the supported maximum is rejected (ERROR_INVALID_PARAMETER)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set voice guidance rate | Invoke setVoiceGuidanceRate on org.rdk.UserSettings with rate: 1000.0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setVoiceGuidanceRate", "params": {"rate": 1000.0}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_setvoiceguidancerate_below_min"></a>
### TestCase Name
UserSettings_SetVoiceGuidanceRate_Below_Min

### TestCase ID
US_72

### TestCase Objective
Verify setVoiceGuidanceRate below the supported minimum is rejected (ERROR_INVALID_PARAMETER)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set voice guidance rate | Invoke setVoiceGuidanceRate on org.rdk.UserSettings with rate: -1000.0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setVoiceGuidanceRate", "params": {"rate": -1000.0}}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_setvoiceguidancerate_without_params"></a>
### TestCase Name
UserSettings_SetVoiceGuidanceRate_Without_Params

### TestCase ID
US_73

### TestCase Objective
Verify setVoiceGuidanceRate without the rate parameter is rejected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set voice guidance rate | Invoke setVoiceGuidanceRate on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setVoiceGuidanceRate"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_setpreferredcaptionslanguages_without_params"></a>
### TestCase Name
UserSettings_SetPreferredCaptionsLanguages_Without_Params

### TestCase ID
US_74

### TestCase Objective
Verify setPreferredCaptionsLanguages without preferredLanguages is rejected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set preferred captions languages | Invoke setPreferredCaptionsLanguages on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPreferredCaptionsLanguages"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_setpreferredclosedcaptionservice_without_params"></a>
### TestCase Name
UserSettings_SetPreferredClosedCaptionService_Without_Params

### TestCase ID
US_75

### TestCase Objective
Verify setPreferredClosedCaptionService without service is rejected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set preferred closed caption service | Invoke setPreferredClosedCaptionService on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPreferredClosedCaptionService"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_setviewingrestrictions_without_params"></a>
### TestCase Name
UserSettings_SetViewingRestrictions_Without_Params

### TestCase ID
US_76

### TestCase Objective
Verify setViewingRestrictions without viewingRestrictions is rejected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set viewing restrictions | Invoke setViewingRestrictions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setViewingRestrictions"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_setviewingrestrictionswindow_without_params"></a>
### TestCase Name
UserSettings_SetViewingRestrictionsWindow_Without_Params

### TestCase ID
US_77

### TestCase Objective
Verify setViewingRestrictionsWindow without viewingRestrictionsWindow is rejected

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Set viewing restrictions window | Invoke setViewingRestrictionsWindow on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setViewingRestrictionsWindow"}' http://127.0.0.1:9998/jsonrpc` | API should return `success`: `false` (expected error response) |

---

<a id="usersettings_preferredcaptionslanguages_set_and_get_with_event"></a>
### TestCase Name
UserSettings_PreferredCaptionsLanguages_Set_And_Get_With_Event

### TestCase ID
US_78

### TestCase Objective
Set preferredLanguages, verify getter and onPreferredCaptionsLanguagesChanged event, then revert

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get preferred captions languages | Invoke getPreferredCaptionsLanguages on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPreferredCaptionsLanguages"}' http://127.0.0.1:9998/jsonrpc` | Verify that the preferred captions languages is returned successfully |
| 2 | Set preferred captions languages | Invoke setPreferredCaptionsLanguages on org.rdk.UserSettings with preferredLanguages: "eng"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPreferredCaptionsLanguages", "params": {"preferredLanguages": "eng"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that preferred captions languages is set successfully |
| 3 | Listen for preferred captions languages changed event | Listen for `Event_On_PreferredCaptionsLanguagesChanged` event and wait up to 3 second(s) | Verify that the event is received and validated successfully |
| 4 | Get preferred captions languages | Invoke getPreferredCaptionsLanguages on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPreferredCaptionsLanguages"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `eng` |

---

<a id="usersettings_preferredclosedcaptionservice_set_and_get_with_event"></a>
### TestCase Name
UserSettings_PreferredClosedCaptionService_Set_And_Get_With_Event

### TestCase ID
US_79

### TestCase Objective
Set service, verify getter and onPreferredClosedCaptionServiceChanged event, then revert

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get preferred closed caption service | Invoke getPreferredClosedCaptionService on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPreferredClosedCaptionService"}' http://127.0.0.1:9998/jsonrpc` | Verify that the preferred closed caption service is returned successfully |
| 2 | Set preferred closed caption service | Invoke setPreferredClosedCaptionService on org.rdk.UserSettings with service: "CC3"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setPreferredClosedCaptionService", "params": {"service": "CC3"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that preferred closed caption service is set successfully |
| 3 | Listen for preferred closed caption service changed event | Listen for `Event_On_PreferredClosedCaptionServiceChanged` event and wait up to 3 second(s) | Verify that the event is received and validated successfully |
| 4 | Get preferred closed caption service | Invoke getPreferredClosedCaptionService on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getPreferredClosedCaptionService"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `CC3` |

---

<a id="usersettings_viewingrestrictionswindow_set_and_get_with_event"></a>
### TestCase Name
UserSettings_ViewingRestrictionsWindow_Set_And_Get_With_Event

### TestCase ID
US_80

### TestCase Objective
Set viewingRestrictionsWindow, verify getter and onViewingRestrictionsWindowChanged event, then revert

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get viewing restrictions window | Invoke getViewingRestrictionsWindow on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getViewingRestrictionsWindow"}' http://127.0.0.1:9998/jsonrpc` | Verify that the viewing restrictions window is returned successfully |
| 2 | Set viewing restrictions window | Invoke setViewingRestrictionsWindow on org.rdk.UserSettings with viewingRestrictionsWindow: "ALWAYS"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setViewingRestrictionsWindow", "params": {"viewingRestrictionsWindow": "ALWAYS"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that viewing restrictions window is set successfully |
| 3 | Listen for viewing restrictions window changed event | Listen for `Event_On_ViewingRestrictionsWindowChanged` event and wait up to 3 second(s) | Verify that the event is received and validated successfully |
| 4 | Get viewing restrictions window | Invoke getViewingRestrictionsWindow on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getViewingRestrictionsWindow"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `ALWAYS` |

---

<a id="usersettings_voiceguidancerate_set_and_get_with_event"></a>
### TestCase Name
UserSettings_VoiceGuidanceRate_Set_And_Get_With_Event

### TestCase ID
US_81

### TestCase Objective
Set rate, verify getter and onVoiceGuidanceRateChanged event, then revert

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get voice guidance rate | Invoke getVoiceGuidanceRate on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getVoiceGuidanceRate"}' http://127.0.0.1:9998/jsonrpc` | Verify that the voice guidance rate is returned successfully |
| 2 | Set voice guidance rate | Invoke setVoiceGuidanceRate on org.rdk.UserSettings with rate: 1.0<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setVoiceGuidanceRate", "params": {"rate": 1.0}}' http://127.0.0.1:9998/jsonrpc` | Confirm that voice guidance rate is set successfully |
| 3 | Listen for voice guidance rate changed event | Listen for `Event_On_VoiceGuidanceRateChanged` event and wait up to 3 second(s) | Verify that the event is received and validated successfully |
| 4 | Get voice guidance rate | Invoke getVoiceGuidanceRate on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getVoiceGuidanceRate"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `1.0` |

---

<a id="usersettings_viewingrestrictions_set_and_get"></a>
### TestCase Name
UserSettings_ViewingRestrictions_Set_And_Get

### TestCase ID
US_82

### TestCase Objective
Set viewingRestrictions JSON string, verify getter succeeds, then revert. Event onViewingRestrictionsChanged is manual-only (object payload)

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get viewing restrictions | Invoke getViewingRestrictions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getViewingRestrictions"}' http://127.0.0.1:9998/jsonrpc` | Verify that the viewing restrictions is returned successfully |
| 2 | Set viewing restrictions | Invoke setViewingRestrictions on org.rdk.UserSettings with viewingRestrictions: "MPAA"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setViewingRestrictions", "params": {"viewingRestrictions": "MPAA"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that viewing restrictions is set successfully |
| 3 | Get viewing restrictions | Invoke getViewingRestrictions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getViewingRestrictions"}' http://127.0.0.1:9998/jsonrpc` | Verify that the returned value matches the expected value `MPAA` |

---

<a id="usersettings_viewingrestrictions_set_and_get_with_event"></a>
### TestCase Name
UserSettings_ViewingRestrictions_Set_And_Get_With_Event

### TestCase ID
US_83

### TestCase Objective
Set viewingRestrictions, verify getter and onViewingRestrictionsChanged event, then revert

### Test Steps

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Get viewing restrictions | Invoke getViewingRestrictions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getViewingRestrictions"}' http://127.0.0.1:9998/jsonrpc` | Verify that the viewing restrictions is returned successfully |
| 2 | Set viewing restrictions | Invoke setViewingRestrictions on org.rdk.UserSettings with viewingRestrictions: "MPAA"<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.setViewingRestrictions", "params": {"viewingRestrictions": "MPAA"}}' http://127.0.0.1:9998/jsonrpc` | Confirm that viewing restrictions is set successfully |
| 3 | Listen for viewing restrictions changed event | Listen for `Event_On_ViewingRestrictionsChanged` event and wait up to 3 second(s) | Ensure the `viewingrestrictions_event` change event is received and validated |
| 4 | Get viewing restrictions | Invoke getViewingRestrictions on org.rdk.UserSettings<br>`curl -d '{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.getViewingRestrictions"}' http://127.0.0.1:9998/jsonrpc` | Ensure the `viewingrestrictions` value is returned successfully |

## Plugin Post-conditions

### Plugin Post-condition 1: Unregister_Events

| # | Step Name | Step Description | Expected Result |
| --- | --- | --- | --- |
| 1 | Unsubscribe from the onAudioDescriptionChanged event | Unregister the WebSocket event listener for `onAudioDescriptionChanged` to stop receiving `onAudioDescriptionChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onAudioDescriptionChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 2 | Unsubscribe from the onCaptionsChanged event | Unregister the WebSocket event listener for `onCaptionsChanged` to stop receiving `onCaptionsChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onCaptionsChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 3 | Unsubscribe from the onPinControlChanged event | Unregister the WebSocket event listener for `onPinControlChanged` to stop receiving `onPinControlChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onPinControlChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 4 | Unsubscribe from the onLiveWatershedChanged event | Unregister the WebSocket event listener for `onLiveWatershedChanged` to stop receiving `onLiveWatershedChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onLiveWatershedChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 5 | Unsubscribe from the onPlaybackWatershedChanged event | Unregister the WebSocket event listener for `onPlaybackWatershedChanged` to stop receiving `onPlaybackWatershedChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onPlaybackWatershedChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 6 | Unsubscribe from the onPinOnPurchaseChanged event | Unregister the WebSocket event listener for `onPinOnPurchaseChanged` to stop receiving `onPinOnPurchaseChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onPinOnPurchaseChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 7 | Unsubscribe from the onBlockNotRatedContentChanged event | Unregister the WebSocket event listener for `onBlockNotRatedContentChanged` to stop receiving `onBlockNotRatedContentChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onBlockNotRatedContentChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 8 | Unsubscribe from the onHighContrastChanged event | Unregister the WebSocket event listener for `onHighContrastChanged` to stop receiving `onHighContrastChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onHighContrastChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 9 | Unsubscribe from the onVoiceGuidanceChanged event | Unregister the WebSocket event listener for `onVoiceGuidanceChanged` to stop receiving `onVoiceGuidanceChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onVoiceGuidanceChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 10 | Unsubscribe from the onVoiceGuidanceHintsChanged event | Unregister the WebSocket event listener for `onVoiceGuidanceHintsChanged` to stop receiving `onVoiceGuidanceHintsChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onVoiceGuidanceHintsChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 11 | Unsubscribe from the onContentPinChanged event | Unregister the WebSocket event listener for `onContentPinChanged` to stop receiving `onContentPinChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onContentPinChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 12 | Unsubscribe from the onPrivacyModeChanged event | Unregister the WebSocket event listener for `onPrivacyModeChanged` to stop receiving `onPrivacyModeChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onPrivacyModeChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 13 | Unsubscribe from the onPreferredAudioLanguagesChanged event | Unregister the WebSocket event listener for `onPreferredAudioLanguagesChanged` to stop receiving `onPreferredAudioLanguagesChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onPreferredAudioLanguagesChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 14 | Unsubscribe from the onPresentationLanguageChanged event | Unregister the WebSocket event listener for `onPresentationLanguageChanged` to stop receiving `onPresentationLanguageChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onPresentationLanguageChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 15 | Unsubscribe from the onPreferredCaptionsLanguagesChanged event | Unregister the WebSocket event listener for `onPreferredCaptionsLanguagesChanged` to stop receiving `onPreferredCaptionsLanguagesChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onPreferredCaptionsLanguagesChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 16 | Unsubscribe from the onPreferredClosedCaptionServiceChanged event | Unregister the WebSocket event listener for `onPreferredClosedCaptionServiceChanged` to stop receiving `onPreferredClosedCaptionServiceChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onPreferredClosedCaptionServiceChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 17 | Unsubscribe from the onViewingRestrictionsChanged event | Unregister the WebSocket event listener for `onViewingRestrictionsChanged` to stop receiving `onViewingRestrictionsChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onViewingRestrictionsChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 18 | Unsubscribe from the onViewingRestrictionsWindowChanged event | Unregister the WebSocket event listener for `onViewingRestrictionsWindowChanged` to stop receiving `onViewingRestrictionsWindowChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onViewingRestrictionsWindowChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |
| 19 | Unsubscribe from the onVoiceGuidanceRateChanged event | Unregister the WebSocket event listener for `onVoiceGuidanceRateChanged` to stop receiving `onVoiceGuidanceRateChanged` event notifications<br>`{"jsonrpc": "2.0", "id": 3, "method": "org.rdk.UserSettings.1.unregister", "params": {"event": "onVoiceGuidanceRateChanged", "id": "client.events.1"}}` | Event unregistration should be completed successfully and the event listener should be inactive |

## Test Attributes

**Supported Models** : Video_Accelerator, RPI-Client

**Estimated duration** : ~7 mins

**Priority** : High

**Release Version** : 1.0

<div align="right"><a href="#testscript-name">Go to Top</a></div>
