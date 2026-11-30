"""Central test settings. Override any value with an environment variable or a pytest option."""
import os
import shutil

APPIUM_URL = os.environ.get("APPIUM_URL", "http://127.0.0.1:4723")

# Device to run on. Defaults to the first emulator so a USB phone is never used by accident.
DEVICE_UDID = os.environ.get("DEVICE_UDID", "emulator-5554")

SETTINGS_PACKAGE = "com.android.settings"
SETTINGS_ACTIVITY = ".Settings"

DEFAULT_TIMEOUT = int(os.environ.get("DEFAULT_TIMEOUT", "15"))


def adb_path() -> str:
    """Locate adb: ANDROID_HOME first, then PATH."""
    home = os.environ.get("ANDROID_HOME") or os.path.join(
        os.environ.get("LOCALAPPDATA", ""), "Android", "Sdk"
    )
    candidate = os.path.join(home, "platform-tools", "adb.exe" if os.name == "nt" else "adb")
    return candidate if os.path.exists(candidate) else (shutil.which("adb") or "adb")
