"""Common helpers every page object inherits."""
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import config


class BasePage:
    def __init__(self, driver, timeout: int = config.DEFAULT_TIMEOUT):
        self.driver = driver
        self.timeout = timeout

    # ---- waiting -------------------------------------------------------------
    def wait_for(self, locator, timeout=None):
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def is_visible(self, locator, timeout=3) -> bool:
        try:
            self.wait_for(locator, timeout)
            return True
        except TimeoutException:
            return False

    # ---- scrolling -----------------------------------------------------------
    def scroll_to_text(self, text: str, exact: bool = False, timeout=None):
        """Scroll the first scrollable list until an element with this text is on screen."""
        selector = f'text("{text}")' if exact else f'textContains("{text}")'
        locator = (
            AppiumBy.ANDROID_UIAUTOMATOR,
            "new UiScrollable(new UiSelector().scrollable(true))"
            f".scrollIntoView(new UiSelector().{selector})",
        )
        return self.wait_for(locator, timeout)

    # ---- pop-ups -------------------------------------------------------------
    def dismiss_popup_if_present(self, expected_locator):
        """If something (bottom sheet, dialog) covers the page, press Back once."""
        if not self.is_visible(expected_locator, timeout=2):
            self.driver.back()

    # ---- app state -----------------------------------------------------------
    @property
    def current_package(self) -> str:
        return self.driver.current_package
