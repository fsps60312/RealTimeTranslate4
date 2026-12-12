import wx
import wx.html2
from UI.MyBoxSizer import MyBoxSizer

class BrowserPanel(wx.Panel):
    '''https://wxpython.org/Phoenix/docs/html/wx.html2.WebView.html#wx-html2-webview'''

    def __init__(self, *args, **kwargs):
        wx.Panel.__init__(self, *args, **kwargs)
        self.__init_UI()

    def __init_UI(self):
        startup_url = 'http://codingsimplifylife.blogspot.tw/'

        backend = wx.html2.WebViewBackendDefault
        if hasattr(wx.html2, 'WebViewBackendEdge') and wx.html2.WebView.IsBackendAvailable(wx.html2.WebViewBackendEdge):
            backend = wx.html2.WebViewBackendEdge

        webview = wx.html2.WebView.New(self, backend=backend, url=startup_url)
        if webview is None and backend != wx.html2.WebViewBackendDefault:
            webview = wx.html2.WebView.New(self, backend=wx.html2.WebViewBackendDefault, url=startup_url)

        self.webview: wx.html2.WebView = webview
        self.sizer = MyBoxSizer(self, orient=wx.VERTICAL, addmany_list=[
            (self.webview, wx.SizerFlags(1).Expand())
        ])
    
    def LoadURL(self, url: str):
        self.webview.LoadURL(url)
