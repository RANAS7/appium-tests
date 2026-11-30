"""Android Settings home screen."""
from appium.webdriver.common.appiumby import AppiumBy

import config
from pages.base_page import BasePage


class SettingsPage(BasePage):
    # The search bar is present on the Settings home screen across recent Android versions
    SEARCH_BAR = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("Search")')

    def is_open(self) -> bool:
        return self.current_package == config.SETTINGS_PACKAGE

    def open_section(self, name: str):
        self.scroll_to_text(name).click()

    def open_about(self):
        from pages.about_page import AboutPage

        # The label differs by device ("About phone", "About emulated device", ...)
        self.open_section("About")
        return AboutPage(self.driver)
