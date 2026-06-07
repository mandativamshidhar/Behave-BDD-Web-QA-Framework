import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class EnvironmentConfig:
    base_url: str
    browser: str
    headless: bool
    implicit_wait: int
    explicit_wait: int
    screenshot_on_failure: bool
    environment_name: str


class ConfigManager:

    ENVIRONMENTS = {
        "local": EnvironmentConfig(
            base_url="https://the-internet.herokuapp.com",
            browser="chrome",
            headless=False,
            implicit_wait=10,
            explicit_wait=20,
            screenshot_on_failure=True,
            environment_name="local",
        ),
        "staging": EnvironmentConfig(
            base_url="https://the-internet.herokuapp.com",
            browser="chrome",
            headless=True,
            implicit_wait=15,
            explicit_wait=30,
            screenshot_on_failure=True,
            environment_name="staging",
        ),
        "ci": EnvironmentConfig(
            base_url="https://the-internet.herokuapp.com",
            browser="chrome",
            headless=True,
            implicit_wait=15,
            explicit_wait=30,
            screenshot_on_failure=True,
            environment_name="ci",
        ),
    }

    @classmethod
    def get_config(cls):
        env = os.getenv("TEST_ENV", "local").lower()
        config = cls.ENVIRONMENTS.get(env)
        if not config:
            raise ValueError(
                "Unknown environment: '%s'. Valid options: %s" % (env, list(cls.ENVIRONMENTS.keys()))
            )
        config.browser = os.getenv("BROWSER", config.browser).lower()
        headless_env = os.getenv("HEADLESS", "").lower()
        if headless_env in ("true", "1"):
            config.headless = True
        elif headless_env in ("false", "0"):
            config.headless = False
        config.base_url = os.getenv("BASE_URL", config.base_url)
        return config
