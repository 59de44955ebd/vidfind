from webview2 import *
from PySide6.QtWidgets import QWidget


########################################
#
########################################
class WebViewWidget(QWidget):

    ########################################
    #
    ########################################
    def __init__(self, webview):
        super().__init__()
        self._webview = webview
        self.setWindowTitle('WebView2')

	########################################
	#
	########################################
    def resizeEvent(self, event):
        size = self.size()
        self._webview.put_bounds(RECT(0, 0, size.width(), size.height()))

	########################################
	# Only triggered if it's a top-level widget
	########################################
    def closeEvent(self, event):
        self._webview.close()


########################################
#
########################################
class WebView2(WebView2):

    ########################################
    #
    ########################################
    def __init__(self, *args, **kwargs):
        self.widget = WebViewWidget(self)
        super().__init__(int(self.widget.winId()), *args, **kwargs)
