# Appium Android Tests

Pytest + Appium (UiAutomator2) mobile test project using the Page Object Model.
The sample suite tests the built-in Android **Settings** app; copy the pattern for your own app.

## Project layout

```
appium-tests/
├── config.py            # Appium URL, device ID, timeouts (override via env vars)
├── conftest.py          # driver fixture, --udid / --appium-url options, screenshot on failure
├── pytest.ini           # report + marker config
├── pages/               # Page objects: one class per screen
│   ├── base_page.py     # waits, scrolling, pop-up handling
│   ├── settings_page.py
│   └── about_page.py
└── tests/
    └── test_settings.py
```

## Prerequisites

- Node.js + Appium: `npm i -g appium` and `appium driver install uiautomator2`
- Android SDK with `ANDROID_HOME` set, and an emulator (Android Studio > Device Manager)
- Python 3.10+

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
```

## Run

1. Start an emulator: `emulator -avd Medium_Phone_API_37.0`
2. Start Appium in another terminal: `appium`
3. Run tests:

```powershell
.\.venv\Scripts\pytest                 # all tests
.\.venv\Scripts\pytest -m smoke        # smoke tests only
.\.venv\Scripts\pytest --udid emulator-5556   # pick a different device (see `adb devices`)
```

Results: `reports/report.html`. Failed tests save a screenshot to `screenshots/`
and embed it in the report.

## Configuration

| Setting | Env var | pytest option | Default |
|---|---|---|---|
| Appium server | `APPIUM_URL` | `--appium-url` | `http://127.0.0.1:4723` |
| Device | `DEVICE_UDID` | `--udid` | `emulator-5554` |
| Wait timeout (s) | `DEFAULT_TIMEOUT` | | `15` |

The default device is the emulator, so a phone connected over USB is never used by accident.

## Testing your own app

1. Add `app_package` / `app_activity` for your app to `config.py`
   (find them with `adb shell dumpsys window | findstr mCurrentFocus` while the app is open).
2. Add a driver fixture in `conftest.py` like `settings_driver`, or set `opts.app = "path\\to\\app.apk"` to install an APK.
3. Create one page object per screen in `pages/`, and tests in `tests/`.
4. Prefer `accessibility id` or resource `id` locators over text; text changes with language and OS version.
