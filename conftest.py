"""Shared pytest fixtures: Appium driver per test, screenshot on failure."""
import os
import subprocess
from datetime import datetime

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

import config


def pytest_addoption(parser):
    parser.addoption("--appium-url", default=config.APPIUM_URL, help="Appium server URL")
    parser.addoption("--udid", default=config.DEVICE_UDID, help="Device/emulator ID (see `adb devices`)")


@pytest.fixture(scope="session")
def udid(request):
    return request.config.getoption("--udid")


def _adb(udid, *args):
    subprocess.run([config.adb_path(), "-s", udid, *args], check=False,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


@pytest.fixture
def settings_driver(request, udid):
    """Appium session with Android Settings launched fresh."""
    # Close the notification shade so it can't cover the app under test
    _adb(udid, "shell", "cmd", "statusbar", "collapse")

    opts = UiAutomator2Options()
    opts.udid = udid
    opts.app_package = config.SETTINGS_PACKAGE
    opts.app_activity = config.SETTINGS_ACTIVITY
    opts.no_reset = True
    opts.force_app_launch = True  # always start from the Settings home screen
    opts.new_command_timeout = 120

    driver = webdriver.Remote(request.config.getoption("--appium-url"), options=opts)
    driver.implicitly_wait(0)  # page objects use explicit waits
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot when a test fails, and attach it to the HTML report."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    driver = item.funcargs.get("settings_driver")
    if driver is None:
        return
    os.makedirs("screenshots", exist_ok=True)
    path = os.path.join("screenshots", f"{item.name}_{datetime.now():%Y%m%d_%H%M%S}.png")
    try:
        driver.save_screenshot(path)
    except Exception:
        return
    html = item.config.pluginmanager.getplugin("html")
    if html:
        extras = getattr(report, "extras", [])
        extras.append(html.extras.png(driver.get_screenshot_as_base64()))
        report.extras = extras
