import logging
import os

import allure
from allure_commons.types import AttachmentType

logger = logging.getLogger(__name__)


class AllureHelper:

    @staticmethod
    def attach_screenshot(driver, name="Screenshot"):
        try:
            screenshot = driver.get_screenshot_as_png()
            allure.attach(body=screenshot, name=name, attachment_type=AttachmentType.PNG)
        except Exception as e:
            logger.warning("Could not attach screenshot: %s", e)

    @staticmethod
    def attach_text(name, text):
        allure.attach(body=text, name=name, attachment_type=AttachmentType.TEXT)

    @staticmethod
    def attach_html(name, html):
        allure.attach(body=html, name=name, attachment_type=AttachmentType.HTML)

    @staticmethod
    def attach_page_source(driver, name="Page Source"):
        try:
            AllureHelper.attach_html(name, driver.page_source)
        except Exception as e:
            logger.warning("Could not attach page source: %s", e)

    @staticmethod
    def attach_url(driver, name="Current URL"):
        try:
            AllureHelper.attach_text(name, driver.current_url)
        except Exception as e:
            logger.warning("Could not attach URL: %s", e)

    @staticmethod
    def add_environment_info(config):
        allure_results_dir = os.getenv("ALLURE_RESULTS_DIR", "reports/allure-results")
        os.makedirs(allure_results_dir, exist_ok=True)
        props_file = os.path.join(allure_results_dir, "environment.properties")
        with open(props_file, "w") as f:
            f.write("Environment=%s\n" % config.environment_name)
            f.write("Browser=%s\n" % config.browser)
            f.write("Headless=%s\n" % config.headless)
            f.write("BaseURL=%s\n" % config.base_url)
        logger.info("Allure environment.properties written to: %s", props_file)
