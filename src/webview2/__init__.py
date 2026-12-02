import json
import os
import time

from .interfaces import *
from .handlers import *

LOADER_PATH = None
LOADER = None

# Interface versions we (currently) use
ICONTROLLER   = ICoreWebView2Controller2
ICONTROLLEROPTIONS = ICoreWebView2ControllerOptions4
IENVIRONMENT  = ICoreWebView2Environment15
IFRAME        = ICoreWebView2Frame7
IPROFILE      = ICoreWebView2Profile8
ISETTINGS     = ICoreWebView2Settings6
IWEBVIEW      = ICoreWebView2_28

class ControllerOptions:
    def __init__(self, **kwargs):
        self.ALLOW_HOST_INPUT_PROCESSING = True
        self.DEFAULT_BACKGROUND_COLOR = None
        self.PRIVATE_MODE_ENABLED = None
        self.PROFILE_NAME = None
        self.SCRIPT_LOCALE = None
        for k, v in kwargs.items():
            setattr(self, k, v)

class EnvironmentOptions:
    def __init__(self, **kwargs):
        self.ADDITIONAL_BROWSER_ARGUMENTS = None
        self.BROWSER_EXECUTABLE_FOLDER = None
        self.BROWSER_EXTENSIONS_ENABLED = False
        self.CUSTOM_SCHEME = None
        self.LANGUAGE = None
        self.USER_DATA_FOLDER = None
        for k, v in kwargs.items():
            setattr(self, k, v)

class WebviewSettings:
    def __init__(self, **kwargs):
        self.BROWSER_ACCELERATOR_KEYS_ENABLED = None
        self.BUILT_IN_ERROR_PAGE_ENABLED = None
        self.DEFAULT_CONTEXT_MENUS_ENABLED = None
        self.DEFAULT_SCRIPT_DIALOGS_ENABLED = None
        self.DEV_TOOLS_ENABLED = None
        self.GENERAL_AUTOFILL_ENABLED = None
        self.PASSWORD_AUTOSAVE_ENABLED = None
        self.PINCH_ZOOM_ENABLED = None
        self.SCRIPT_ENABLED = True
        self.STATUS_BAR_ENABLED = None
        self.SWIPE_NAVIGATION_ENABLED = None
        self.USER_AGENT = None
        self.WEB_MESSAGE_ENABLED = True
        self.ZOOM_CONTROL_ENABLED = None
        for k, v in kwargs.items():
            setattr(self, k, v)

# Event order when navigating to URL:
# NavigationStarting
# ContentLoading -> Earliest moment when JS can be injected. Not raised if a same page navigation occurs.
# DOMContentLoaded
# NavigationCompleted

class EVENT:
    ACCELERATOR_KEY_PRESSED = 101
    BASIC_AUTHENTICATION_REQUESTED = 102
    BROWSER_PROCESS_EXITED = 103
    CLIENT_CERTIFICATE_REQUESTED = 104
    CONTAINS_FULLSCREEN_ELEMENT_CHANGED = 105
    CONTENT_LOADING = 106
    CONTEXT_MENU_REQUESTED = 107
    DOCUMENT_TITLE_CHANGED = 108
    DOM_CONTENT_LOADED = 109
    DOWNLOAD_STARTING = 110
    FAVICON_CHANGED = 111
    FOCUS_LOST = 112
    FRAME_CREATED = 113
    FRAME_DESTROYED = 114
    FRAME_PERMISSION_REQUESTED = 115
    HISTORY_CHANGED = 116
    IS_DEFAULT_DOWNLOAD_DIALOG_OPEN_CHANGED = 117
    IS_DOCUMENT_PLAYING_AUDIO_CHANGED = 118
    IS_MUTED_CHANGED = 119
    LAUNCHING_EXTERNAL_URI_SCHEME = 120
    MENU_COMMAND = 121
    MOVE_FOCUS_REQUESTED = 122
    NAVIGATION_COMPLETED = 123
    NAVIGATION_STARTING = 124
    NEW_BROWSER_VERSION_AVAILABLE = 125
    NEW_WINDOW_REQUESTED = 126
    NOTIFICATION_RECEIVED = 127
    PERMISSION_REQUESTED = 128
    PROCESS_FAILED = 129
    PROFILE_DELETED = 130
    SAVE_AS_UI_SHOWING = 131
    SAVE_FILE_SECURITY_CHECK_STARTING = 132
    SCREEN_CAPTURE_STARTING = 133
    SCRIPT_DIALOG_OPENING = 134
    SERVER_CERTIFICATE_ERROR_DETECTED = 135
    SOURCE_CHANGED = 136
    STATUS_BAR_TEXT_CHANGED = 137
    WEBVIEW_READY = 138
    WEB_MESSAGE_RECEIVED = 139
    WEB_RESOURCE_REQUESTED = 140
    WEB_RESOURCE_RESPONSE_RECEIVED = 141
    ZOOM_FACTOR_CHANGED = 142

# COREWEBVIEW2_BROWSING_DATA_KINDS
class BROWSING_DATA_KINDS:
    FILE_SYSTEMS = 0x1
    INDEXED_DB = 0x2
    LOCAL_STORAGE = 0x4
    WEB_SQL = 0x8
    CACHE_STORAGE = 0x10
    ALL_DOM_STORAGE = 0x20
    COOKIES = 0x40
    ALL_SITE = 0x80
    DISK_CACHE = 0x100
    DOWNLOAD_HISTORY = 0x200
    GENERAL_AUTOFILL = 0x400
    PASSWORD_AUTOSAVE = 0x800
    BROWSING_HISTORY = 0x1000
    SETTINGS = 0x2000
    ALL_PROFILE = 0x4000
    SERVICE_WORKERS = 0x8000

# COREWEBVIEW2_CONTEXT_MENU_ITEM_KIND
class CONTEXT_MENU_ITEM_KIND:
    COMMAND = 0
    CHECK_BOX = 1
    RADIO = 2
    SEPARATOR = 3
    SUBMENU = 4

# COREWEBVIEW2_CONTEXT_MENU_TARGET_KIND
class CONTEXT_MENU_TARGET_KIND:
    PAGE = 0
    IMAGE = 1
    SELECTED_TEXT = 2
    AUDIO = 3
    VIDEO = 4

# COREWEBVIEW2_COOKIE_SAME_SITE_KIND
class COOKIE_SAME_SITE_KIND:
    NONE = 0
    LAX = 1
    STRICT = 2

# COREWEBVIEW2_DOWNLOAD_STATE
class DOWNLOAD_STATE:
    IN_PROGRESS = 0
    INTERRUPTED = 1
    COMPLETED = 2

# COREWEBVIEW2_HOST_RESOURCE_ACCESS_KIND
class HOST_RESOURCE_ACCESS_KIND:
    DENY = 0
    ALLOW = 1
    DENY_CORS = 2

# COREWEBVIEW2_CAPTURE_PREVIEW_IMAGE_FORMAT
# COREWEBVIEW2_FAVICON_IMAGE_FORMAT
class IMAGE_FORMAT:
    PNG = 0
    JPEG = 1

# COREWEBVIEW2_KEY_EVENT_KIND
class KEY_EVENT_KIND:
    KEY_DOWN = 0
    KEY_UP = 1
    SYSTEM_KEY_DOWN = 2
    SYSTEM_KEY_UP = 3

# COREWEBVIEW2_PERMISSION_KIND
class PERMISSION_KIND:
    UNKNOWN_PERMISSION = 0
    MICROPHONE = 1
    CAMERA = 2
    GEOLOCATION = 3
    NOTIFICATIONS = 4
    OTHER_SENSORS = 5
    CLIPBOARD_READ = 6
    MULTIPLE_AUTOMATIC_DOWNLOADS = 7
    FILE_READ_WRITE = 8
    AUTOPLAY = 9
    LOCAL_FONTS = 10
    MIDI_SYSTEM_EXCLUSIVE_MESSAGES = 11
    WINDOW_MANAGEMENT = 12
    PERSISTENT_STORAGE = 13

# COREWEBVIEW2_PERMISSION_STATE
class PERMISSION_STATE:
    DEFAULT = 0
    ALLOW = 1
    DENY = 2

# COREWEBVIEW2_PREFERRED_COLOR_SCHEME
class PREFERRED_COLOR_SCHEME:
    AUTO = 0
    LIGHT = 1
    DARK = 2

# COREWEBVIEW2_PRINT_DIALOG_KIND
class PRINT_DIALOG_KIND:
    BROWSER = 0
    SYSTEM = 1

# COREWEBVIEW2_PRINT_ORIENTATION
class PRINT_ORIENTATION:
    PORTRAIT = 0
    LANDSCAPE = 1

# COREWEBVIEW2_WEB_RESOURCE_CONTEXT
class WEB_RESOURCE_CONTEXT:
    ALL = 0
    DOCUMENT = 1
    STYLESHEET = 2
    IMAGE = 3
    MEDIA = 4
    FONT = 5
    SCRIPT = 6
    XML_HTTP_REQUEST = 7
    FETCH = 8
    TEXT_TRACK = 9
    EVENT_SOURCE = 10
    WEBSOCKET = 11
    MANIFEST = 12
    SIGNED_EXCHANGE = 13
    PING = 14
    CSP_VIOLATION_REPORT = 15
    OTHER = 16

# COREWEBVIEW2_WEB_RESOURCE_REQUEST_SOURCE_KINDS
class WEB_RESOURCE_REQUEST_SOURCE_KINDS:
    NONE = 0
    DOCUMENT = 0x1
    SHARED_WORKER = 0x2
    SERVICE_WORKER = 0x4
    ALL = 0xffffffff

class WebviewNotReadyException(Exception):
    pass

DEFAULT_HTML = """
<!DOCTYPE html>
<html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1.0, user-scalable=0">
        <meta name="color-scheme" content="light dark">
        <title>about:blank</title>
    </head>
    <body></body>
</html>
"""

# Injects a global 'python' object that provides exposed functions
API_JS = """
if (!window.python){
    Object.defineProperty(window, 'python', {value: {}});
    Object.defineProperty(python, '__results', {value: {}});
    Object.defineProperty(python, '__js_return', {value: (uid, timeout_ms) => {
        return new Promise(async (resolve) => {
            for (let i = 0; i < timeout_ms; i+=10){
                if (uid in python.__results)
                    break;
                await new Promise(r => setTimeout(r, 10));
            }
            const res = python.__results[uid];
            delete python.__results[uid];
            resolve(res);
        });
    }});
    Object.defineProperty(python, '__expose', {value: (func_name, path, timeout_ms, return_result) => {
        let obj = python;
        for (let p of path){
            if (!(p in obj))
                obj[p] = {};
            obj = obj[p];
        }
        obj[func_name] = function(){
            const uid = return_result ? 'id' + (new Date()).getTime() : -1;
            chrome.webview.postMessage([uid, func_name, Array.from(arguments)]);
            if (return_result)
                return python.__js_return(uid, timeout_ms);
        };
    }});
    Object.defineProperty(python, '__resolve', {value: (func_name, func) => {
        func().then(res => chrome.webview.postMessage([-1, func_name, [res]]));
    }});
    chrome.webview.addEventListener('message', (msg) => {python.__results[msg.data[0]] = msg.data[1]});
    console.log('API_JS loaded');
};
"""


########################################
#
########################################
class _Emitter:

    ########################################
    #
    ########################################
    def __init__(self):
        self._listeners = {}
        self._handlers = {}  # evt => handler
        self._tokens = {}  # evt => token

    ########################################
    #
    ########################################
    def connect(self, evt, func):
        if evt not in self._listeners:
            self._listeners[evt] = []
        elif func in self._listeners[evt]:
            return
        init_event = not self._listeners[evt]
        self._listeners[evt].append(func)
        if init_event:
            self._register_event(evt)

    ########################################
    #
    ########################################
    def disconnect(self, evt, func = None):
        if evt not in self._listeners:
            return
        if func is None:
            self._listeners[evt] = []
        elif func in self._listeners[evt]:
            self._listeners[evt].remove(func)
        else:
            return
        if not self._listeners[evt]:
            self._unregister_event(evt)

    ########################################
    #
    ########################################
    def emit(self, evt, *args):
        if evt not in self._listeners:
            return
        res = None
        # We use a copy, in case the callback alters the list by removing itself from it(single-shot)
        listeners = list(self._listeners[evt])
        for func in listeners:
            r = func(self, *args)
            res = res or r
        return res


########################################
#
########################################
class Environment:

    ########################################
    #
    ########################################
    def __init__(self, ienvironment):
        self._ienvironment = ienvironment

    ########################################
    #
    ########################################
    def get_browser_version_string(self):
        return self._ienvironment.get_BrowserVersionString()

    ########################################
    # ICoreWebView2Environment13
    ########################################
    def get_process_extended_infos(self, callback):
        self._ienvironment.GetProcessExtendedInfos(
            GetProcessExtendedInfosCompletedHandler(callback).interface()
        )

    ########################################
    #    COMMETHOD([], HRESULT, 'CreateWebResourceRequest',
    #        ( ['in'], LPCWSTR, 'uri' ),
    #        ( ['in'], LPCWSTR, 'Method' ),
    #        ( ['in'], POINTER(IStream), 'postData' ),
    #        ( ['in'], LPCWSTR, 'Headers' ),
    #        ( ['retval', 'out'], POINTER(POINTER(ICoreWebView2WebResourceRequest)), 'value' )),
    ########################################
    def create_web_resource_request(self, uri: str, method: str = 'GET', post_data = None, headers: str = None):
        return self._ienvironment.CreateWebResourceRequest(uri, method, post_data, headers)

    ########################################
    #    COMMETHOD([], HRESULT, 'CreateWebResourceResponse',
    #        ( ['in'], POINTER(IStream), 'content' ),
    #        ( ['in'], INT, 'statusCode' ),
    #        ( ['in'], LPCWSTR, 'reasonPhrase' ),
    #        ( ['in'], LPCWSTR, 'headers' ),
    #        ( ['retval', 'out'], POINTER(POINTER(ICoreWebView2WebResourceResponse)), 'response' )),
    ########################################
    def create_web_resource_response(self, content, status_code: int, reason_phrase: str = None, headers: str = None):
        return self._ienvironment.CreateWebResourceResponse(content, status_code, reason_phrase, headers)

    ########################################
    #
    ########################################
    def create_find_options(self):
        return self._ienvironment.CreateFindOptions()

    ########################################
    #
    ########################################
    def create_print_settings(self):
        return self._ienvironment.CreatePrintSettings().QueryInterface(ICoreWebView2PrintSettings2)


########################################
#
########################################
class Profile:

    ########################################
    #
    ########################################
    def __init__(self, profile):
        super().__init__()
        self._profile = profile

    ########################################
    #
    ########################################
    def add_browser_extension(self, extension_folder, callback = None):
        self._profile.AddBrowserExtension(
            extension_folder,
            AddBrowserExtensionCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def apply_theme(self, preferred_color_scheme):
        self._profile.put_PreferredColorScheme(preferred_color_scheme)

    ########################################
    #
    ########################################
    def clear_browsing_data(self, kinds, callback = None):
        self._profile.ClearBrowsingData(
            kinds,
            ClearBrowsingDataCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def set_permission_state(self, kind, origin, state = PERMISSION_STATE.ALLOW, callback = None):
        self._profile.SetPermissionState(kind, origin, state,
            SetPermissionStateCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def clear_browsing_data_all(self, callback = None):
        self._profile.ClearBrowsingDataAll(
            ClearBrowsingDataCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def get_browser_extensions(self, callback):
        self._profile.GetBrowserExtensions(
            GetBrowserExtensionsCompletedHandler(callback).interface()
        )

    ########################################
    # Helper method for enabling/disabling an extension by id
    ########################################
    def enable_browser_extension(self, extension_id, is_enabled, callback = None):
        ########################################
        #
        ########################################
        def _on_browser_extensions_received(error_code, args):
            found = False
            if error_code == 0:
                for i in range(args.get_Count()):
                    ex = args.GetValueAtIndex(i)
                    if ex.get_Id() == extension_id:
                        ex.Enable(int(is_enabled), BrowserExtensionEnableCompletedHandler(callback).interface() if callback else None)
                        found = True
                        break
            if callback and not found:
                callback(-1)

        self._profile.GetBrowserExtensions(
            GetBrowserExtensionsCompletedHandler(_on_browser_extensions_received).interface()
        )

    ########################################
    # Helper method for removing an extension by id
    ########################################
    def remove_browser_extension(self, extension_id, callback = None):
        ########################################
        #
        ########################################
        def _on_browser_extensions_received(error_code, args):
            found = False
            if error_code == 0:
                for i in range(args.get_Count()):
                    ex = args.GetValueAtIndex(i)
                    if ex.get_Id() == extension_id:
                        ex.Remove(BrowserExtensionRemoveCompletedHandler(callback).interface() if callback else None)
                        found = True
                        break

            if callback and not found:
                callback(-1)

        self._profile.GetBrowserExtensions(
             GetBrowserExtensionsCompletedHandler(_on_browser_extensions_received).interface()
        )


########################################
#
########################################
class Frame(_Emitter):

    ########################################
    #
    ########################################
    def __init__(self, frame, load_api = True):
        super().__init__()
        self._frame = frame
        self._expose_callbacks = {}  # evt => [callbacks...]
        if load_api:
            frame.add_WebMessageReceived(
                FrameWebMessageReceivedEventHandler(self._on_web_message_received_internal).interface()
            )

    ########################################
    #
    ########################################
    def expose(self, function_name, callback, timeout_ms = 0xFFFFFFFF, return_result = True):
        self._expose_callbacks[function_name] = callback
        js = f'python.__expose("{function_name}", [], {timeout_ms}, {int(return_result)});'
        self._frame.ExecuteScript(js, None)

    ########################################
    #
    ########################################
    def execute_js(self, js, callback = None):
        self._frame.ExecuteScript(
            js,
            ExecuteScriptCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def _register_event(self, evt):
        if evt in self._handlers:
            return

        if evt == EVENT.CONTENT_LOADING:
            self._handlers[evt] = FrameContentLoadingEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._frame.add_NavigationCompleted(self._handlers[evt].interface())

        elif evt == EVENT.DOCUMENT_TITLE_CHANGED:
            self._handlers[evt] = FrameNameChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._frame.add_NameChanged(self._handlers[evt].interface())

        elif evt == EVENT.DOM_CONTENT_LOADED:
            self._handlers[evt] = FrameDOMContentLoadedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._frame.add_DOMContentLoaded(self._handlers[evt].interface())

        elif evt == EVENT.FRAME_CREATED:
            self._handlers[evt] = FrameChildFrameCreatedEventHandler(lambda sender, args, evt=evt:
                    self.emit(evt, sender, Frame(args.get_Frame().QueryInterface(IFRAME))))
            self._tokens[evt] = self._frame.add_FrameCreated(self._handlers[evt].interface())

        elif evt == EVENT.FRAME_DESTROYED:
            self._handlers[evt] = FrameDestroyedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._frame.add_Destroyed(self._handlers[evt].interface())

        elif evt == EVENT.FRAME_PERMISSION_REQUESTED:
            self._handlers[evt] = FramePermissionRequestedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._frame.add_PermissionRequested(self._handlers[evt].interface())

        elif evt == EVENT.NAVIGATION_COMPLETED:
            self._handlers[evt] = FrameNavigationCompletedHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._frame.add_NavigationCompleted(self._handlers[evt].interface())

        elif evt == EVENT.NAVIGATION_STARTING:
            self._handlers[evt] = FrameNavigationStartingHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._frame.add_NavigationStarting(self._handlers[evt].interface())

        elif evt == EVENT.SCREEN_CAPTURE_STARTING:
            self._handlers[evt] = FrameScreenCaptureStartingEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._frame.add_ScreenCaptureStarting(self._handlers[evt].interface())

        elif evt == EVENT.WEB_MESSAGE_RECEIVED:
            self._handlers[evt] = FrameWebMessageReceivedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._frame.add_WebMessageReceived(self._handlers[evt].interface())

    ########################################
    #
    ########################################
    def _unregister_event(self, evt):

        if evt not in self._tokens:
            return

        if evt == EVENT.CONTENT_LOADING:
            self._frame.remove_ContentLoading(self._tokens[evt])

        elif evt == EVENT.DOCUMENT_TITLE_CHANGED:
            self._frame.remove_NameChanged(self._tokens[evt])

        elif evt == EVENT.DOM_CONTENT_LOADED:
            self._frame.remove_DOMContentLoaded(self._tokens[evt])

        elif evt == EVENT.FRAME_CREATED:
            self._frame.remove_FrameCreated(self._tokens[evt])

        elif evt == EVENT.FRAME_DESTROYED:
            self._frame.remove_Destroyed(self._tokens[evt])

        elif evt == EVENT.FRAME_PERMISSION_REQUESTED:
            self._frame.remove_PermissionRequested(self._tokens[evt])

        elif evt == EVENT.NAVIGATION_COMPLETED:
            self._frame.remove_NavigationCompleted(self._tokens[evt])

        elif evt == EVENT.NAVIGATION_STARTING:
            self._frame.remove_NavigationStarting(self._tokens[evt])

        elif evt == EVENT.SCREEN_CAPTURE_STARTING:
            self._frame.remove_ScreenCaptureStarting(self._tokens[evt])

        elif evt == EVENT.WEB_MESSAGE_RECEIVED:
            self._frame.remove_WebMessageReceived(self._tokens[evt])

        del self._tokens[evt]
        del self._handlers[evt]

    ########################################
    # ICoreWebView2WebMessageReceivedEventArgs2
    ########################################
    def _on_web_message_received_internal(self, sender, args):
        data = json.loads(args.get_WebMessageAsJson())
        uid, func, args = data
        if func in self._expose_callbacks:
            res = self._expose_callbacks[func](*args)
            if res is not None:
                self._frame.PostWebMessageAsJson(json.dumps([id, res]))


########################################
#
########################################
class WebView2(_Emitter):

    _environment = None
    _profile = None

    ########################################
    #
    ########################################
    def __init__(
        self,
        parent_hwnd,
        url = None,
        html = None,
        rect = None,
        is_hidden = False,
        local_webroot = None,
        load_api = True,
        new_environment = False,
        controller_options = ControllerOptions(),
        environment_options = EnvironmentOptions(),
        webview_settings = WebviewSettings(),
    ):
        super().__init__()

        # public
        self.webview_ready = False

        self._closing = False

        self._controller = None
        self._webview = None
        self._settings = None
        self._environment = None
        self._profile = None

        self._url = url
        self._html = html
        self._parent_hwnd = parent_hwnd

        self._expose_callbacks = {}  # evt => [callbacks...]

        self._init_rect = rect
        self._init_hidden = is_hidden
        self._init_suspended = False
        self._init_scripts = [API_JS] if load_api else []
        self._init_events = []
        self._init_vhosts = []
        self._init_web_resource_filters = []
        self._init_focus = False
        self._init_muted = False
        self._init_devtools = False

        if local_webroot:
            self._init_vhosts.append(('local', local_webroot, HOST_RESOURCE_ACCESS_KIND.ALLOW))

        ########################################
        #
        ########################################
        def _on_webview_ready(sender, args):
            if self._closing:
                return

            self._controller = args.QueryInterface(ICONTROLLER)

            webview = self._controller.get_CoreWebView2().QueryInterface(IWEBVIEW)
            self._webview = webview

            if self._init_hidden:
                self._controller.put_IsVisible(0)

            if self._init_rect:
                self._controller.put_Bounds(self._init_rect)

            if WebView2._profile is None:
                WebView2._profile = Profile(self._webview.get_Profile().QueryInterface(IPROFILE))
                self._profile = WebView2._profile
            elif new_environment:
                self._profile = Profile(self._webview.get_Profile().QueryInterface(IPROFILE))
            else:
                self._profile = WebView2._profile

            settings = webview.get_Settings().QueryInterface(ISETTINGS)

            if webview_settings.SCRIPT_ENABLED is not None:
                settings.put_IsScriptEnabled(int(webview_settings.SCRIPT_ENABLED))  # TRUE
            if webview_settings.WEB_MESSAGE_ENABLED is not None:
                settings.put_IsWebMessageEnabled(int(webview_settings.WEB_MESSAGE_ENABLED))  # TRUE
            if webview_settings.BUILT_IN_ERROR_PAGE_ENABLED is not None:
                settings.put_IsBuiltInErrorPageEnabled(int(webview_settings.BUILT_IN_ERROR_PAGE_ENABLED))
            if webview_settings.DEFAULT_CONTEXT_MENUS_ENABLED is not None:
                settings.put_AreDefaultContextMenusEnabled(int(webview_settings.DEFAULT_CONTEXT_MENUS_ENABLED))
            if webview_settings.DEFAULT_SCRIPT_DIALOGS_ENABLED is not None:
                settings.put_AreDefaultScriptDialogsEnabled(int(webview_settings.DEFAULT_SCRIPT_DIALOGS_ENABLED))
            if webview_settings.DEV_TOOLS_ENABLED is not None:
                settings.put_AreDevToolsEnabled(int(webview_settings.DEV_TOOLS_ENABLED))
            if webview_settings.STATUS_BAR_ENABLED is not None:
                settings.put_IsStatusBarEnabled(int(webview_settings.STATUS_BAR_ENABLED))
            if webview_settings.ZOOM_CONTROL_ENABLED is not None:
                settings.put_IsZoomControlEnabled(int(webview_settings.ZOOM_CONTROL_ENABLED))
            if webview_settings.USER_AGENT is not None:
                settings.put_UserAgent(webview_settings.USER_AGENT)
            if webview_settings.BROWSER_ACCELERATOR_KEYS_ENABLED is not None:
                settings.put_AreBrowserAcceleratorKeysEnabled(int(webview_settings.BROWSER_ACCELERATOR_KEYS_ENABLED))
            if webview_settings.PASSWORD_AUTOSAVE_ENABLED is not None:
                settings.put_IsPasswordAutosaveEnabled(int(webview_settings.PASSWORD_AUTOSAVE_ENABLED))
            if webview_settings.GENERAL_AUTOFILL_ENABLED is not None:
                settings.put_IsGeneralAutofillEnabled(int(webview_settings.GENERAL_AUTOFILL_ENABLED))
            if webview_settings.PINCH_ZOOM_ENABLED is not None:
                settings.put_IsPinchZoomEnabled(int(webview_settings.PINCH_ZOOM_ENABLED))
            if webview_settings.SWIPE_NAVIGATION_ENABLED is not None:
                settings.put_IsSwipeNavigationEnabled(int(webview_settings.SWIPE_NAVIGATION_ENABLED))

            self._settings = settings

            if load_api:
                webview.add_WebMessageReceived(
                    WebMessageReceivedEventHandler(self._on_web_message_received_internal).interface()
                )

            if self._init_scripts:
                # The script will be executed after the global object has been created but
                # before the HTML has been parsed and scripts included from the HTML will run.
                # THIS IS EXECUTED ALSO IN EVERY (I)FRAME
                webview.AddScriptToExecuteOnDocumentCreated(';'.join(self._init_scripts), None)

            for evt in self._init_events:
                self._register_event(evt)

            for vhost in self._init_vhosts:
                self._webview.SetVirtualHostNameToFolderMapping(*vhost)

            for filt in self._init_web_resource_filters:
                self._webview.AddWebResourceRequestedFilterWithRequestSourceKinds(*filt)

            if self._init_muted:
                self._webview.put_IsMuted(TRUE)

            if self._init_focus:
                self._controller.MoveFocus(0)

            self.webview_ready = True
            self.emit(EVENT.WEBVIEW_READY)

            # If both URL and HTML are specified, HTML takes precedence
            if self._html:
                webview.NavigateToString(self._html)
            elif self._url:
                webview.Navigate(self._url)
            else:
                webview.NavigateToString(DEFAULT_HTML)

            if self._init_suspended:
                self._webview.TrySuspend(None)

            if self._init_devtools:
                self._webview.OpenDevToolsWindow()

        ########################################
        #
        ########################################
        def _create_controller():
            ienv = self._environment._ienvironment
            options = ienv.CreateCoreWebView2ControllerOptions().QueryInterface(ICONTROLLEROPTIONS)

            if controller_options:
                if controller_options.ALLOW_HOST_INPUT_PROCESSING is not None:
                    options.put_AllowHostInputProcessing(int(controller_options.ALLOW_HOST_INPUT_PROCESSING))
                if controller_options.DEFAULT_BACKGROUND_COLOR is not None:
                    options.put_DefaultBackgroundColor(controller_options.DEFAULT_BACKGROUND_COLOR)
                if controller_options.PRIVATE_MODE_ENABLED is not None:
                    options.put_IsInPrivateModeEnabled(int(controller_options.PRIVATE_MODE_ENABLED))
                if controller_options.PROFILE_NAME is not None:
                    options.put_ProfileName(controller_options.PROFILE_NAME)
                if controller_options.SCRIPT_LOCALE is not None:
                    options.put_ScriptLocale(controller_options.SCRIPT_LOCALE)

            ienv.CreateCoreWebView2ControllerWithOptions(
                self._parent_hwnd,
                options,
                CreateCoreWebView2ControllerCompletedHandler(_on_webview_ready).interface()
            )

        if new_environment or WebView2._environment is None:
            global LOADER, LOADER_PATH
            if LOADER is None:
                if LOADER_PATH is None:
                    import sys
                    from sysconfig import get_platform
                    if getattr(sys, 'frozen', False):
                        LOADER_PATH = os.path.join(os.path.dirname(__file__), 'webview2_loader.dll')
                    else:
                        LOADER_PATH = os.path.join(os.path.dirname(__file__), 'native', get_platform(), 'webview2_loader.dll')
#                webview2_init(LOADER_PATH)

                LOADER = CDLL(LOADER_PATH)
                LOADER.CreateEnvironmentWithOptions.argtypes = (LPCWSTR, LPCWSTR, LPCWSTR, LPCWSTR, BOOL, LPCWSTR, POINTER(ICoreWebView2CreateCoreWebView2EnvironmentCompletedHandler))

            ########################################
            #
            ########################################
            def _on_environment_created(error_code, environment):
                self._environment = Environment(environment.QueryInterface(IENVIRONMENT))
                if WebView2._environment is None:
                    WebView2._environment = self._environment
                _create_controller()

            if environment_options.USER_DATA_FOLDER:
                os.environ['WEBVIEW2_USER_DATA_FOLDER'] = ''

            LOADER.CreateEnvironmentWithOptions(
                environment_options.BROWSER_EXECUTABLE_FOLDER,
                environment_options.USER_DATA_FOLDER,
                environment_options.ADDITIONAL_BROWSER_ARGUMENTS,
                environment_options.LANGUAGE,
                environment_options.BROWSER_EXTENSIONS_ENABLED,
                environment_options.CUSTOM_SCHEME,
                CreateCoreWebView2EnvironmentCompletedHandler(_on_environment_created).interface()
            )
        else:
            self._environment = WebView2._environment
            _create_controller()

    ########################################
    #
    ########################################
    def close(self):
        self._closing = True
        events = list(self._handlers.keys())
        for evt in events:
            self.disconnect(evt)
        if self._controller:
            self._controller.Close()
            self._controller = None

    @property
    def controller(self):
        if self._controller is None:
            raise WebviewNotReadyException()
        return self._controller

    @property
    def environment(self):
        if self._environment is None:
            raise WebviewNotReadyException()
        return self._environment

    @property
    def profile(self):
        if self._profile is None:
            raise WebviewNotReadyException()
        return self._profile

    @property
    def settings(self):
        if self._settings is None:
            raise WebviewNotReadyException()
        return self._settings

    @property
    def webview(self):
        if self._webview is None:
            raise WebviewNotReadyException()
        return self._webview

    ########################################
    #
    ########################################
    def _register_event(self, evt):
        if self._webview is None:
            self._init_events.append(evt)
            return

        if evt in self._handlers:
            return

        if evt == EVENT.ACCELERATOR_KEY_PRESSED:
            self._handlers[evt] = AcceleratorKeyPressedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._controller.add_AcceleratorKeyPressed(self._handlers[evt].interface())

        elif evt == EVENT.BASIC_AUTHENTICATION_REQUESTED:
            self._handlers[evt] = BasicAuthenticationRequestedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_BasicAuthenticationRequested(self._handlers[evt].interface())

        elif evt == EVENT.BROWSER_PROCESS_EXITED:
            self._handlers[evt] = BrowserProcessExitedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self.environment.add_BrowserProcessExited(self._handlers[evt].interface())

        elif evt == EVENT.CLIENT_CERTIFICATE_REQUESTED:
            self._handlers[evt] = ClientCertificateRequestedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_ClientCertificateRequested(self._handlers[evt].interface())

        elif evt == EVENT.CONTAINS_FULLSCREEN_ELEMENT_CHANGED:
            self._handlers[evt] = ContainsFullScreenElementChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_ContainsFullScreenElementChanged(self._handlers[evt].interface())

        elif evt == EVENT.CONTENT_LOADING:
            self._handlers[evt] = ContentLoadingEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_ContentLoading(self._handlers[evt].interface())

        elif evt == EVENT.CONTEXT_MENU_REQUESTED:
            self._handlers[evt] = ContextMenuRequestedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_ContextMenuRequested(self._handlers[evt].interface())

        elif evt == EVENT.DOCUMENT_TITLE_CHANGED:
            self._handlers[evt] = DocumentTitleChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_DocumentTitleChanged(self._handlers[evt].interface())

        elif evt == EVENT.DOM_CONTENT_LOADED:
            self._handlers[evt] = DOMContentLoadedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_DOMContentLoaded(self._handlers[evt].interface())

        elif evt == EVENT.DOWNLOAD_STARTING:
            self._handlers[evt] = DownloadStartingEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_DownloadStarting(self._handlers[evt].interface())

        elif evt == EVENT.FAVICON_CHANGED:
            self._handlers[evt] = FaviconChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_FaviconChanged(self._handlers[evt].interface())

        elif evt == EVENT.FOCUS_LOST:
            self._handlers[evt] = FocusChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._controller.add_LostFocus(self._handlers[evt].interface())

        elif evt == EVENT.FRAME_CREATED:
            self._handlers[evt] = FrameCreatedEventHandler(lambda sender, args, evt=evt:
                    self.emit(evt, sender, Frame(args.get_Frame().QueryInterface(ICoreWebView2Frame7))))
            self._tokens[evt] = self._webview.add_FrameCreated(self._handlers[evt].interface())

        elif evt == EVENT.HISTORY_CHANGED:
            self._handlers[evt] = HistoryChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_HistoryChanged(self._handlers[evt].interface())

        elif evt == EVENT.IS_DEFAULT_DOWNLOAD_DIALOG_OPEN_CHANGED:
            self._handlers[evt] = IsDefaultDownloadDialogOpenChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_IsDefaultDownloadDialogOpenChanged(self._handlers[evt].interface())

        elif evt == EVENT.IS_DOCUMENT_PLAYING_AUDIO_CHANGED:
            self._handlers[evt] = IsDocumentPlayingAudioChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_IsDocumentPlayingAudioChanged(self._handlers[evt].interface())

        elif evt == EVENT.IS_MUTED_CHANGED:
            self._handlers[evt] = IsMutedChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_IsMutedChanged(self._handlers[evt].interface())

        elif evt == EVENT.LAUNCHING_EXTERNAL_URI_SCHEME:
            self._handlers[evt] = LaunchingExternalUriSchemeEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_LaunchingExternalUriScheme(self._handlers[evt].interface())

        elif evt == EVENT.MOVE_FOCUS_REQUESTED:
            self._handlers[evt] = MoveFocusRequestedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._controller.add_MoveFocusRequested(self._handlers[evt].interface())

        elif evt == EVENT.NAVIGATION_COMPLETED:
            self._handlers[evt] = NavigationCompletedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_NavigationCompleted(self._handlers[evt].interface())

        elif evt == EVENT.NAVIGATION_STARTING:
            self._handlers[evt] = NavigationStartingEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_NavigationStarting(self._handlers[evt].interface())

        elif evt == EVENT.NEW_BROWSER_VERSION_AVAILABLE:
            self._handlers[evt] = NewBrowserVersionAvailableEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self.environment.add_NewBrowserVersionAvailable(self._handlers[evt].interface())

        elif evt == EVENT.NEW_WINDOW_REQUESTED:
            self._handlers[evt] = NewWindowRequestedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_NewWindowRequested(self._handlers[evt].interface())

        elif evt == EVENT.NOTIFICATION_RECEIVED:
            self._handlers[evt] = NotificationReceivedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_NotificationReceived(self._handlers[evt].interface())

        elif evt == EVENT.PERMISSION_REQUESTED:
            self._handlers[evt] = PermissionRequestedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_PermissionRequested(self._handlers[evt].interface())

        elif evt == EVENT.PROCESS_FAILED:
            self._handlers[evt] = ProcessFailedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_ProcessFailed(self._handlers[evt].interface())

        elif evt == EVENT.PROFILE_DELETED:
            self._handlers[evt] = ProfileDeletedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self.profile.add_Deleted(self._handlers[evt].interface())

        elif evt == EVENT.SAVE_AS_UI_SHOWING:
            self._handlers[evt] = SaveAsUIShowingEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_SaveAsUIShowing(self._handlers[evt].interface())

        elif evt == EVENT.SAVE_FILE_SECURITY_CHECK_STARTING:
            self._handlers[evt] = SaveFileSecurityCheckStartingEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_SaveFileSecurityCheckStarting(self._handlers[evt].interface())

        elif evt == EVENT.SCREEN_CAPTURE_STARTING:
            self._handlers[evt] = ScreenCaptureStartingEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_ScreenCaptureStarting(self._handlers[evt].interface())

        elif evt == EVENT.SCRIPT_DIALOG_OPENING:
            self._handlers[evt] = ScriptDialogOpeningEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_ScriptDialogOpening(self._handlers[evt].interface())

        elif evt == EVENT.SERVER_CERTIFICATE_ERROR_DETECTED:
            self._handlers[evt] = ServerCertificateErrorDetectedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_ServerCertificateErrorDetected(self._handlers[evt].interface())

        elif evt == EVENT.SOURCE_CHANGED:
            self._handlers[evt] = SourceChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_SourceChanged(self._handlers[evt].interface())

        elif evt == EVENT.STATUS_BAR_TEXT_CHANGED:
            self._handlers[evt] = StatusBarTextChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_StatusBarTextChanged(self._handlers[evt].interface())

        elif evt == EVENT.WEB_MESSAGE_RECEIVED:
            self._handlers[evt] = WebMessageReceivedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_WebMessageReceived(self._handlers[evt].interface())

        elif evt == EVENT.WEB_RESOURCE_REQUESTED:
            self._handlers[evt] = WebResourceRequestedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_WebResourceRequested(self._handlers[evt].interface())

        elif evt == EVENT.WEB_RESOURCE_RESPONSE_RECEIVED:
            self._handlers[evt] = WebResourceResponseReceivedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._webview.add_WebResourceResponseReceived(self._handlers[evt].interface())

        elif evt == EVENT.ZOOM_FACTOR_CHANGED:
            self._handlers[evt] = ZoomFactorChangedEventHandler(lambda sender, args, evt=evt: self.emit(evt, sender, args))
            self._tokens[evt] = self._controller.add_ZoomFactorChanged(self._handlers[evt].interface())

    ########################################
    #
    ########################################
    def _unregister_event(self, evt):
        if evt not in self._tokens:
            return

        if evt == EVENT.ACCELERATOR_KEY_PRESSED:
             self._controller.remove_AcceleratorKeyPressed(self._tokens[evt])

        elif evt == EVENT.BASIC_AUTHENTICATION_REQUESTED:
           self._webview.remove_BasicAuthenticationRequested(self._tokens[evt])

        elif evt == EVENT.BROWSER_PROCESS_EXITED:
           self.environment.remove_BrowserProcessExited(self._tokens[evt])

        elif evt == EVENT.CLIENT_CERTIFICATE_REQUESTED:
           self._webview.remove_ClientCertificateRequested(self._tokens[evt])

        elif evt == EVENT.CONTAINS_FULLSCREEN_ELEMENT_CHANGED:
           self._webview.remove_ContainsFullScreenElementChanged(self._tokens[evt])

        elif evt == EVENT.CONTENT_LOADING:
            self._webview.remove_ContentLoading(self._tokens[evt])

        elif evt == EVENT.CONTEXT_MENU_REQUESTED:
            self._webview.remove_ContextMenuRequested(self._tokens[evt])

        elif evt == EVENT.DOCUMENT_TITLE_CHANGED:
            self._webview.remove_DocumentTitleChanged(self._tokens[evt])

        elif evt == EVENT.DOM_CONTENT_LOADED:
            self._webview.remove_DOMContentLoaded(self._tokens[evt])

        elif evt == EVENT.DOWNLOAD_STARTING:
            self._webview.remove_DownloadStarting(self._tokens[evt])

        elif evt == EVENT.FAVICON_CHANGED:
            self._webview.remove_FaviconChanged(self._tokens[evt])

        elif evt == EVENT.FOCUS_LOST:
            self._controller.remove_LostFocus(self._tokens[evt])

        elif evt == EVENT.FRAME_CREATED:
            self._webview.remove_FrameCreated(self._tokens[evt])

        elif evt == EVENT.HISTORY_CHANGED:
            self._webview.remove_HistoryChanged(self._tokens[evt])

        elif evt == EVENT.IS_DEFAULT_DOWNLOAD_DIALOG_OPEN_CHANGED:
            self._webview.remove_IsDefaultDownloadDialogOpenChanged(self._tokens[evt])

        elif evt == EVENT.IS_DOCUMENT_PLAYING_AUDIO_CHANGED:
            self._webview.remove_IsDocumentPlayingAudioChanged(self._tokens[evt])

        elif evt == EVENT.IS_MUTED_CHANGED:
            self._webview.remove_IsMutedChanged(self._tokens[evt])

        elif evt == EVENT.LAUNCHING_EXTERNAL_URI_SCHEME:
            self._webview.remove_LaunchingExternalUriScheme(self._tokens[evt])

        elif evt == EVENT.MOVE_FOCUS_REQUESTED:
            self._controller.remove_MoveFocusRequested(self._tokens[evt])

        elif evt == EVENT.NAVIGATION_COMPLETED:
            self._webview.remove_NavigationCompleted(self._tokens[evt])

        elif evt == EVENT.NAVIGATION_STARTING:
            self._webview.remove_FrameNavigationStarting(self._tokens[evt])

        elif evt == EVENT.NEW_BROWSER_VERSION_AVAILABLE:
            self.environment.remove_NewBrowserVersionAvailable(self._tokens[evt])

        elif evt == EVENT.NEW_WINDOW_REQUESTED:
            self._webview.remove_NewWindowRequested(self._tokens[evt])

        elif evt == EVENT.NOTIFICATION_RECEIVED:
            self._webview.remove_NotificationReceived(self._tokens[evt])

        elif evt == EVENT.PERMISSION_REQUESTED:
            self._webview.remove_PermissionRequested(self._tokens[evt])

        elif evt == EVENT.PROCESS_FAILED:
            self._webview.remove_ProcessFailed(self._tokens[evt])

        elif evt == EVENT.PROFILE_DELETED:
            self.profile.remove_Deleted(self._tokens[evt])

        elif evt == EVENT.SAVE_AS_UI_SHOWING:
            self._webview.remove_SaveAsUIShowing(self._tokens[evt])

        elif evt == EVENT.SAVE_FILE_SECURITY_CHECK_STARTING:
            self._webview.remove_SaveFileSecurityCheckStarting(self._tokens[evt])

        elif evt == EVENT.SERVER_CERTIFICATE_ERROR_DETECTED:
            self._webview.remove_ServerCertificateErrorDetected(self._tokens[evt])

        elif evt == EVENT.SCREEN_CAPTURE_STARTING:
            self._webview.remove_ScreenCaptureStarting(self._tokens[evt])

        elif evt == EVENT.SCRIPT_DIALOG_OPENING:
            self._webview.remove_ScriptDialogOpening(self._tokens[evt])

        elif evt == EVENT.SOURCE_CHANGED:
            self._webview.remove_SourceChanged(self._tokens[evt])

        elif evt == EVENT.STATUS_BAR_TEXT_CHANGED:
            self._webview.remove_StatusBarTextChanged(self._tokens[evt])

        elif evt == EVENT.WEB_MESSAGE_RECEIVED:
            self._webview.remove_WebMessageReceived(self._tokens[evt])

        elif evt == EVENT.WEB_RESOURCE_REQUESTED:
            self._webview.remove_WebResourceRequested(self._tokens[evt])

        elif evt == EVENT.WEB_RESOURCE_RESPONSE_RECEIVED:
            self._webview.remove_WebResourceResponseReceived(self._tokens[evt])

        elif evt == EVENT.ZOOM_FACTOR_CHANGED:
            self._controller.remove_ZoomFactorChanged(self._tokens[evt])

        del self._tokens[evt]
        del self._handlers[evt]

    ########################################
    # ICoreWebView2WebMessageReceivedEventArgs2
    ########################################
    def _on_web_message_received_internal(self, sender, args):
        data = json.loads(args.get_WebMessageAsJson())
        try:
            uid, func, args = data
            if func in self._expose_callbacks:
                res = self._expose_callbacks[func](*args)
                if res is not None:
                    self._webview.PostWebMessageAsJson(json.dumps([uid, res]))
        except:
            pass

    ########################################
    #
    ########################################
    def add_web_resource_requested_filter(self,
        uri: str,
        context: int = WEB_RESOURCE_CONTEXT.ALL,
        kinds: int = WEB_RESOURCE_REQUEST_SOURCE_KINDS.DOCUMENT
    ):
        if self._webview:
            self._webview.AddWebResourceRequestedFilterWithRequestSourceKinds(uri, context, kinds)
        else:
            self._init_web_resource_filters.append((uri, context, kinds))

    ########################################
    #
    ########################################
    def remove_web_resource_requested_filter(self, uri: str, context: int, kinds: int):
        self.webview.RemoveWebResourceRequestedFilterWithRequestSourceKinds(uri, context, kinds)

    ########################################
    #
    ########################################
    def add_script_to_execute_on_document_created(self, js, callback = None):
        if self._webview:
            self._webview.AddScriptToExecuteOnDocumentCreated(
                js,
                AddScriptToExecuteOnDocumentCreatedCompletedHandler(callback).interface() if callback else None
            )
        else:
            self._init_scripts.append(js)

    ########################################
    #
    ########################################
    def remove_script_to_execute_on_document_created(self, script_id):
        if self._webview:
            self._webview.RemoveScriptToExecuteOnDocumentCreated(script_id)

    ########################################
    # was: capture
    ########################################
    def capture_preview(self, image_format, istream, callback = None):
        self.webview.CapturePreview(
            image_format,
            istream,
            CapturePreviewCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def clear_server_certificate_error_actions(self, callback = None):
        self.webview.ClearServerCertificateErrorActions(
            ClearServerCertificateErrorActionsCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def execute_js(self, js, callback = None):
        self.webview.ExecuteScript(
            js,
            ExecuteScriptCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def execute_js_with_result(self, js, callback):
        self.webview.ExecuteScriptWithResult(
            js,
            ExecuteScriptWithResultCompletedHandler(callback).interface()
        )

    ########################################
    #
    ########################################
    def resolve_js(self, js, callback):
        if self._webview is None:
            raise WebviewNotReadyException()

        func_name = f'cb{time.time_ns()}'

        ########################################
        #
        ########################################
        def _on_resolve(res):
            callback(res)
            del self._expose_callbacks[func_name]

        self._expose_callbacks[func_name] = _on_resolve
        self._webview.ExecuteScript(f'python.__resolve("{func_name}", function(){{return {js}}});', None)

    ########################################
    #
    ########################################
    def expose(self, function_name, callback, timeout_ms = 0xFFFFFFFF, return_result = True):
        self._expose_callbacks[function_name] = callback
        js = f'python.__expose("{function_name}", [], {timeout_ms}, {int(return_result)});'
        if self._webview:
            self._webview.ExecuteScript(js, None)
        else:
            self._init_scripts.append(js)

    ########################################
    #
    ########################################
    def unexpose(self, function_name):
        del self._expose_callbacks[function_name]
        self._webview.ExecuteScript(f'delete python.{function_name}', None)

    ########################################
    #
    ########################################
    def delete_all_cookies(self):
        self.webview.get_CookieManager().DeleteAllCookies()

    ########################################
    #
    ########################################
    def get_can_go_back(self):
        return bool(self._webview.get_CanGoBack()) if self._webview else False

    ########################################
    #
    ########################################
    def get_can_go_forward(self):
        return bool(self._webview.get_CanGoForward()) if self._webview else False

    ########################################
    # Return a list of all the cookies set for the current website
    ########################################
    def get_cookies(self, callback):
        self.webview.get_CookieManager().GetCookies(
            self._webview.get_Source(),
            GetCookiesCompletedHandler(callback).interface()
        )

    ########################################
    #
    ########################################
    def get_document_title(self):
        return self.webview.get_DocumentTitle()

    ########################################
    # was: get_favicon_stream
    ########################################
    def get_favicon(self, image_format, callback):
        self.webview.GetFavicon(
            image_format,
            GetFaviconCompletedHandler(callback).interface()
        )

    ########################################
    # was: get_favicon_url
    ########################################
    def get_favicon_uri(self):
        return self.webview.get_FaviconUri()

    ########################################
    #
    ########################################
    def get_find(self):
        return self.webview.get_Find()

    ########################################
    #
    ########################################
    def get_status_bar_text(self):
        return self.webview.get_StatusBarText()

    ########################################
    # was: get_url
    ########################################
    def get_source(self):
        if self._webview:
            return self._webview.get_Source()
        else:
            return self._url

    ########################################
    # was: get_is_playing_audio
    ########################################
    def get_is_document_playing_audio(self):
        return bool(self.webview.get_IsDocumentPlayingAudio())

    ########################################
    #
    ########################################
    def get_is_muted(self):
        if self._webview:
            return bool(self._webview.get_IsMuted())
        else:
            return self._init_muted

    ########################################
    #
    ########################################
    def put_is_muted(self, value):
        if self._webview:
            self._webview.put_IsMuted(int(value))
        else:
            self._init_muted = value

    ########################################
    #
    ########################################
    def get_is_suspended(self):
        return bool(self.webview.get_IsSuspended())

    ########################################
    #
    ########################################
    def go_back(self, num_pages = 1):
        for i in range(num_pages):
            self.webview.GoBack()

    ########################################
    #
    ########################################
    def go_forward(self, num_pages = 1):
        for i in range(num_pages):
            self.webview.GoForward()

    ########################################
    # was: load_html
    ########################################
    def navigate_to_string(self, html):
        self.webview.NavigateToString(html)

    ########################################
    # was: load_url
    ########################################
    def navigate(self, url):
        if self._webview is None:
            self._url = url
            return

        self._webview.Navigate(url)

    ########################################
    # was: open_dev_tools
    ########################################
    def open_dev_tools_window(self):
        if self._webview is None:
            self._init_devtools = True
        else:
            self._webview.OpenDevToolsWindow()

    ########################################
    # was: open_task_manager
    ########################################
    def open_task_manager_window(self):
        self.webview.OpenTaskManagerWindow()

    ########################################
    #
    ########################################
    def print(self, printSettings = None, callback = None):
        self.webview.Print(
            printSettings,
            PrintCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def print_to_pdf(self, pdf_file: str, printSettings = None, callback = None):
        self.webview.PrintToPdf(
            pdf_file,
            printSettings,
            PrintToPdfCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def print_to_pdf_stream(self, printSettings = None, callback = None):
        self.webview.PrintToPdfStream(
            printSettings,
            PrintToPdfStreamCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def show_print_ui(self, dialog_kind = PRINT_DIALOG_KIND.BROWSER):
        self.webview.ShowPrintUI(dialog_kind)

    ########################################
    #
    ########################################
    def reload(self):
        self.webview.Reload()

    ########################################
    # was: set_focus
    ########################################
    def move_focus(self, reason = 0):
        if self._controller:
            self._controller.MoveFocus(reason)
        else:
            self._init_focus = True

    ########################################
    #
    ########################################
    def set_virtual_host_name_to_folder_mapping(self, host_name, folder_path, access_kind = HOST_RESOURCE_ACCESS_KIND.ALLOW):
        if self._webview:
            self._webview.SetVirtualHostNameToFolderMapping(host_name, folder_path, access_kind)
        else:
            self._init_vhosts.append((host_name, folder_path, access_kind))

    ########################################
    # was: set_visible
    ########################################
    def put_is_visible(self, is_visible, suspend = False):
        if self._controller:
            self._controller.put_IsVisible(int(is_visible))
            if not is_visible and suspend:
                self._webview.TrySuspend(None)
        else:
            self._init_hidden = not is_visible
            if not is_visible and suspend:
                self._init_suspended = True

    ########################################
    # was: set_visible
    ########################################
    def try_suspend(self, callback = None):
        self.webview.TrySuspend(
            TrySuspendCompletedHandler(callback).interface() if callback else None
        )

    ########################################
    #
    ########################################
    def put_bounds(self, rc):
        if self._controller:
            self._controller.put_Bounds(rc)
        else:
            self._init_rect = rc

    ########################################
    #
    ########################################
    def get_bounds(self):
        if self._controller:
            return self._controller.get_Bounds()
        else:
            return self._init_rect

    ########################################
    #
    ########################################
    def put_zoom_factor(self, zoom):
        if self._controller:
            self._controller.put_ZoomFactor(zoom)

    ########################################
    #
    ########################################
    def show_save_as_ui(self, callback = None):
        self.webview.ShowSaveAsUI(
            ShowSaveAsUICompletedHandler(callback).interface() if callback else None
        )
