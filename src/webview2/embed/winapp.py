"""
WebView2 can be loaded directly into any WinApp window (e.g. a MainWin)
by specifying its HWND, and then be resized whenever the container window
was resized.

Therefor this wrapper here is purely optional, it creates an additional
window into which a webview is loaded, and then automatically resizes
the webview when this window is resized.
"""
from webview2 import *

from winapp.const import WM_SIZE, WM_CLOSE


########################################
#
########################################
class WebView2(WebView2):

    ########################################
    #
    ########################################
    def __init__(self, parent_window, *args, **kwargs):
        super().__init__(parent_hwnd = parent_window.hwnd, *args, **kwargs)

        ########################################
        #
        ########################################
        def _on_WM_SIZE(hwnd, wparam, lparam):
            width, height = lparam & 0xFFFF, (lparam >> 16) & 0xFFFF
            self.put_bounds(RECT(0, 0, width, height))

        parent_window.register_message_callback(WM_SIZE, _on_WM_SIZE)

        parent_window.register_message_callback(WM_CLOSE, lambda *args: self.close())
