import logging
import os

import allure
from allure_commons.types import AttachmentType

from config.config import ConfigManager
from utils.driver_factory import DriverFactory
from utils.allure_helper import AllureHelper

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)


def before_all(context):
    context.config_obj = ConfigManager.get_config()
    AllureHelper.add_environment_info(context.config_obj)
    logger.info(
        "=== Test Suite Starting ===\n"
        "  Environment : %s\n"
        "  Browser     : %s\n"
        "  Headless    : %s\n"
        "  Base URL    : %s",
        context.config_obj.environment_name,
        context.config_obj.browser,
        context.config_obj.headless,
        context.config_obj.base_url,
    )


def before_feature(context, feature):
    logger.info("Feature: %s", feature.name)


def before_scenario(context, scenario):
    logger.info("  Scenario: %s", scenario.name)
    context.driver = DriverFactory.create_driver(context.config_obj)


def after_scenario(context, scenario):
    if scenario.status == "failed":
        logger.error("  FAILED: %s", scenario.name)
        if hasattr(context, "driver") and context.driver:
            if context.config_obj.screenshot_on_failure:
                try:
                    allure.attach(
                        body=context.driver.get_screenshot_as_png(),
                        name="FAIL_" + scenario.name,
                        attachment_type=AttachmentType.PNG,
                    )
                    AllureHelper.attach_url(context.driver, "URL at Failure")
                except Exception as e:
                    logger.warning("Could not capture failure artifacts: %s", e)
    else:
        logger.info("  PASSED: %s", scenario.name)

    if hasattr(context, "driver") and context.driver:
        DriverFactory.quit_driver(context.driver)


def after_feature(context, feature):
    passed = sum(1 for s in feature.scenarios if s.status == "passed")
    failed = sum(1 for s in feature.scenarios if s.status == "failed")
    logger.info("  Feature done — Passed: %s | Failed: %s", passed, failed)


def after_all(context):
    logger.info("=== Test Suite Complete ===")
