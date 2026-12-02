import wx
from webview2 import *


########################################
#
########################################
class WebView2(WebView2):

    ########################################
    #
    ########################################
    def __init__(self, parent_frame, *args, **kwargs):
        super().__init__(parent_hwnd = parent_frame.GetHandle(), *args, **kwargs)
        parent_frame.Bind(wx.EVT_SIZE, lambda evt:
                self.put_bounds(RECT(0, 0, parent_frame.ClientRect.width, parent_frame.ClientRect.height)))
