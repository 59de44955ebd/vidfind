from ctypes import *
from ctypes.wintypes import *

from comtypes_min import GUID, HRESULT, COMMETHOD, IUnknown

gdi32 = windll.gdi32
oleaut32 = windll.OleAut32

gdi32.CreateBitmap.argtypes = (INT, INT, UINT, UINT, LPVOID)
gdi32.CreateBitmap.restype = HBITMAP
gdi32.CreateCompatibleDC.argtypes = (HDC,)
gdi32.CreateCompatibleDC.restype = HDC
gdi32.DeleteDC.argtypes = (HDC,)
gdi32.SelectObject.argtypes = (HDC, HANDLE)
gdi32.SelectObject.restype = HANDLE

REFIID = POINTER(GUID)

class IPicture(IUnknown):
    _case_insensitive_ = True
    _iid_ = GUID('{7BF80980-BF32-101A-8BBB-00AA00300CAB}')
    _idlflags_ = []

IPicture._methods_ = [
    COMMETHOD([], HRESULT, 'get_Handle',
        ( ['out'], POINTER(HANDLE), 'pHandle' )),  # OLE_HANDLE *pHandle

    COMMETHOD([], HRESULT, 'get_hPal',
        ( ['out'], POINTER(HANDLE), 'phPal' )),  # OLE_HANDLE *phPal

    COMMETHOD([], HRESULT, 'get_Type',
        ( ['out'], POINTER(SHORT), 'pType' )),

    COMMETHOD([], HRESULT, 'get_Width',
        ( ['out'], LPLONG, 'pWidth' )),  # OLE_XSIZE_HIMETRIC = LONG

    COMMETHOD([], HRESULT, 'get_Height',
        ( ['out'], LPLONG, 'pHeight' )),  # OLE_YSIZE_HIMETRIC = LONG

    COMMETHOD([], HRESULT, 'Render',
        ( ['in'], HDC, 'hDC' ),
        ( ['in'], LONG, 'x' ),
        ( ['in'], LONG, 'y' ),
        ( ['in'], LONG, 'cx' ),
        ( ['in'], LONG, 'cy' ),
        ( ['in'], LONG, 'xSrc' ),  # OLE_XPOS_HIMETRIC = LONG
        ( ['in'], LONG, 'ySrc' ),  # OLE_YPOS_HIMETRIC = LONG
        ( ['in'], LONG, 'cxSrc' ),  # OLE_XSIZE_HIMETRIC = LONG
        ( ['in'], LONG, 'cySrc' ),  # OLE_YSIZE_HIMETRIC = LONG
        ( ['in'], LPRECT, 'pRcWBounds' )),

    COMMETHOD([], HRESULT, 'set_hPal',
        ( ['in'], HANDLE, 'hPal' )),

    COMMETHOD([], HRESULT, 'get_CurDC',
        ( ['in'], POINTER(HDC), 'phDC' )),

    COMMETHOD([], HRESULT, 'SelectPicture',
        ( ['in'], HDC, 'hDCIn' ),
        ( ['out'], POINTER(HDC), 'phDCOut' ),
        ( ['out'], POINTER(HANDLE), 'phBmpOut' )),  # OLE_HANDLE *phBmpOut

    COMMETHOD([], HRESULT, 'get_KeepOriginalFormat',
        ( ['out'], LPBOOL, 'pKeep' )),

    COMMETHOD([], HRESULT, 'put_KeepOriginalFormat',
        ( ['in'], BOOL, 'keep' )),

    COMMETHOD([], HRESULT, 'PictureChanged'),

    COMMETHOD([], HRESULT, 'SaveAsFile',
        ( ['in'], LPVOID, 'pStream' ),  # LPSTREAM pStream,
        ( ['in'], BOOL, 'fSaveMemCopy' ),
        ( ['out'], LPLONG, 'pCbSize' )),

    COMMETHOD([], HRESULT, 'get_Attributes',
        ( ['out'], LPDWORD, 'pDwAttr' )),
]

oleaut32.OleLoadPicturePath.argtypes = (
    LPWSTR,
    LPVOID,     # LPUNKNOWN punkCaller,
    DWORD,      # dwReserved,
    DWORD,      # OLE_COLOR = DWORD
    REFIID,
    LPVOID,     # *ppvRet
)

########################################
# Supports BMP, GIF, JPG, PNG
########################################
def load_image_file(path: str, dest_w: int = None, dest_h: int = None):
    pic = (POINTER(IPicture))()
    hr = oleaut32.OleLoadPicturePath(
        path,
        None,
        0, 0,
        IPicture._iid_,
        byref(pic)
    )
    if hr < 0:
        return

    src_w, src_h = pic.get_Width(), pic.get_Height()
    if src_w == 0 or src_h == 0:
        return

    dest_w = dest_w or src_w
    dest_h = dest_h or src_h

    if dest_w != src_w or dest_h != src_h:
        # Always keep original aspect ratio, crop if needed
        src_ratio = src_w / src_h
        dest_ratio = dest_w / dest_h
        if src_ratio > dest_w / dest_h:
            w_new = round(src_h * dest_ratio)
            x = (src_w - w_new) // 2
            y = 0
            src_w = round(src_h * dest_ratio)
        else:
            h_new = round(src_w / dest_ratio)
            x = 0
            y = (src_h - h_new) // 2
            src_h = h_new
    else:
        x, y = 0, 0

    h_bitmap = gdi32.CreateBitmap(dest_w, dest_h, 1, 32, None)
    hdc = gdi32.CreateCompatibleDC(None)
    gdi32.SelectObject(hdc, h_bitmap)
    hr = pic.Render(
        hdc,
        0, 0, dest_w, dest_h,
        x, y + src_h, src_w, -src_h,
        None
    )
    gdi32.DeleteDC(hdc)
    return h_bitmap

if __name__ == '__main__':
    print(load_image_file(r'D:\test\test.jpg'))
