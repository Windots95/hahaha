import ctypes
import os
import sys

# Windows Constants
ENUM_CURRENT_SETTINGS = -1
DM_PELSWIDTH = 0x00080000
DM_PELSHEIGHT = 0x00100000

# MessageBox Constants
MB_OK = 0x00000000
MB_YESNO = 0x00000004
MB_ICONWARNING = 0x00000030
MB_ICONERROR = 0x00000010
IDYES = 6

class DEVMODE(ctypes.Structure):
    _fields_ = [
        ("dmDeviceName", ctypes.c_wchar * 32),
        ("unused1", ctypes.c_short * 32),
        ("dmSize", ctypes.c_short),
        ("dmDriverExtra", ctypes.c_short),
        ("dmFields", ctypes.c_int),
        ("dmOrientation", ctypes.c_short),
        ("dmPaperSize", ctypes.c_short),
        ("dmPaperLength", ctypes.c_short),
        ("dmPaperWidth", ctypes.c_short),
        ("dmScale", ctypes.c_short),
        ("dmCopies", ctypes.c_short),
        ("dmDefaultSource", ctypes.c_short),
        ("dmPrintQuality", ctypes.c_short),
        ("dmColor", ctypes.c_short),
        ("dmDuplex", ctypes.c_short),
        ("dmYResolution", ctypes.c_short),
        ("dmTtoOption", ctypes.c_short),
        ("dmCollate", ctypes.c_short),
        ("dmFormName", ctypes.c_wchar * 32),
        ("dmLogPixels", ctypes.c_short),
        ("dmBitsPerPel", ctypes.c_int),
        ("dmPelsWidth", ctypes.c_int),
        ("dmPelsHeight", ctypes.c_int),
        ("dmDisplayFlags", ctypes.c_int),
        ("dmDisplayFrequency", ctypes.c_int),
    ]

def change_res(width, height):
    user32 = ctypes.windll.user32
    devmode = DEVMODE()
    devmode.dmSize = ctypes.sizeof(DEVMODE)
    user32.EnumDisplaySettingsW(None, ENUM_CURRENT_SETTINGS, ctypes.byref(devmode))
    devmode.dmPelsWidth = width
    devmode.dmPelsHeight = height
    devmode.dmFields = DM_PELSWIDTH | DM_PELSHEIGHT
    user32.ChangeDisplaySettingsW(ctypes.byref(devmode), 0)

def main():
    user32 = ctypes.windll.user32
    
    # Get Windows version
    # Version 6.1 = Win 7, 6.2 = Win 8, 6.3 = Win 8.1
    # Version 10.0 = Win 10 or 11
    version = sys.getwindowsversion()
    is_legacy = (version.major == 6 and version.minor in [1, 2, 3])

    if not is_legacy:
        # --- LOGIC FOR WINDOWS 10 / 11 ---
        title1 = "Compatibility Warning"
        msg1 = (
            "This program is only for Windows 7, 8, and 8.1.\n\n"
            "If you don't have those installed, please install them.\n"
            "If you do have them, you can use this on VMs, real PCs, or laptops.\n\n"
            "Windows 10 and 11 may not function correctly with the resolution."
        )
        # First message box (Yes/No)
        response = user32.MessageBoxW(0, msg1, title1, MB_YESNO | MB_ICONWARNING)
        
        if response == IDYES:
            title2 = "Incompatible System"
            msg2 = "Sorry. This program will close. You should have read the first message. closing program now"
            user32.MessageBoxW(0, msg2, title2, MB_OK | MB_ICONERROR)
            sys.exit()
        else:
            sys.exit()

    else:
        # --- LOGIC FOR WINDOWS 7 / 8 / 8.1 ---
        title_leg = "System Confirmed"
        msg_leg = "Windows 7/8/8.1 detected. You may use this program on this PC or VM."
        user32.MessageBoxW(0, msg_leg, title_leg, MB_OK)

        # Save and Shrink
        orig_w = user32.GetSystemMetrics(0)
        orig_h = user32.GetSystemMetrics(1)
        
        print("Desktop Shrinking...")
        change_res(640, 480)
        
        try:
            input("PRANK ACTIVE. Press ENTER to restore resolution.")
        finally:
            change_res(orig_w, orig_h)
            print("Restored.")

if __name__ == "__main__":
    if os.name == 'nt':
        main()