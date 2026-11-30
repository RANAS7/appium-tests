"""Settings > About (phone / emulated device)."""
from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


class AboutPage(BasePage):
    ANDROID_VERSION_LABEL = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Android version")')

    def wait_until_loaded(self):
        # A loading bottom sheet sometimes covers this screen; close it if so
        self.dismiss_popup_if_present(self.ANDROID_VERSION_LABEL)
        self.scroll_to_text("Android version", exact=True)
        return self

    def android_version(self) -> str:
        """Return the value shown under the 'Android version' row, e.g. '17'."""
        label = self.scroll_to_text("Android version", exact=True)
        value = self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().text("Android version").fromParent(new UiSelector().index(1))',
        )
        return value.text.strip() if value.text else label.text
