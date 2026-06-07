import logging
import os
from typing import Optional

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.remote.webdriver import WebDriver

from config.config import EnvironmentConfig

logger = logging.getLogger(__name__)


class DriverFactory:

    _driver: Optional[WebDriver] = None

    @classmethod
    def create_driver(cls, config: EnvironmentConfig) -> WebDriver:
        browser = config.browser.lower()
        headless = config.headless
        remote_url = os.getenv("SELENIUM_REMOTE_URL")

        logger.info(
            "Creating '%s' driver | headless=%s | remote=%s",
            browser, headless, "yes" if remote_url else "no"
        )

        if browser == "chrome":
            driver = cls._create_chrome(headless, remote_url)
        elif browser == "firefox":
            driver = cls._create_firefox(headless, remote_url)
        elif browser == "edge":
            driver = cls._create_edge(headless, remote_url)
        else:
            raise ValueError(
                "Unsupported browser: '%s'. Choose from: chrome, firefox, edge" % browser
            )

        driver.implicitly_wait(config.implicit_wait)
        driver.maximize_window()
        cls._driver = driver
        return driver

    @classmethod
    def _create_chrome(cls, headless, remote_url):
        options = ChromeOptions()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-extensions")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        if headless:
            options.add_argument("--headless=new")
        if remote_url:
            return webdriver.Remote(command_executor=remote_url, options=options)
        return webdriver.Chrome(service=ChromeService(), options=options)

    @classmethod
    def _create_firefox(cls, headless, remote_url):
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        if remote_url:
            return webdriver.Remote(command_executor=remote_url, options=options)
        return webdriver.Firefox(service=FirefoxService(), options=options)

    @classmethod
    def _create_edge(cls, headless, remote_url):
        options = EdgeOptions()
        options.add_argument("--no-sandbox")
        if headless:
            options.add_argument("--headless=new")
        if remote_url:
            return webdriver.Remote(command_executor=remote_url, options=options)
        return webdriver.Edge(service=EdgeService(), options=options)

    @classmethod
    def quit_driver(cls, driver=None):
        target = driver or cls._driver
        if target:
            try:
                target.quit()
                logger.info("WebDriver session closed.")
            except Exception as e:
                logger.warning("Error closing driver: %s", e)
            finally:
                cls._driver = None
