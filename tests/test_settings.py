"""Smoke tests for the Android Settings app."""
import subprocess

import pytest

import config
from pages.settings_page import SettingsPage


def device_android_version(udid: str) -> str:
    out = subprocess.run(
        [config.adb_path(), "-s", udid, "shell", "getprop", "ro.build.version.release"],
        capture_output=True, text=True, check=True,
    )
    return out.stdout.strip()


@pytest.mark.smoke
def test_settings_opens(settings_driver):
    assert SettingsPage(settings_driver).is_open()


@pytest.mark.smoke
def test_about_entry_reachable_by_scrolling(settings_driver):
    about = SettingsPage(settings_driver).scroll_to_text("About")
    assert about.is_displayed()


@pytest.mark.smoke
def test_about_shows_android_version(settings_driver, udid):
    about = SettingsPage(settings_driver).open_about().wait_until_loaded()
    assert about.android_version() == device_android_version(udid)


def test_back_returns_to_settings(settings_driver):
    settings = SettingsPage(settings_driver)
    settings.open_about().wait_until_loaded()
    settings_driver.back()
    assert settings.is_open()


@pytest.mark.parametrize("section", ["Network", "Display", "Battery"])
def test_main_sections_present(settings_driver, section):
    assert SettingsPage(settings_driver).scroll_to_text(section).is_displayed()
