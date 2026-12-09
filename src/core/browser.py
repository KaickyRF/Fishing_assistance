import logging
from playwright.sync_api import Browser, Playwright, Error

logger = logging.getLogger(__name__)

DEFAULT_ARGS = [
    "--disable-blink-features=AutomationControlled",
]


def launch_browser(
    p: Playwright,
    headless: bool = False,
    prefer_chrome: bool = True,
) -> Browser:
    if prefer_chrome:
        try:
            return p.chromium.launch(
                channel="chrome",
                headless=headless,
                args=DEFAULT_ARGS,
            )
        except Error as err:
            logger.warning(
                "Failed to init Google Chrome (%s); opening Chromium instead",
                err,
            )

    return p.chromium.launch(
        headless=headless,
        args=DEFAULT_ARGS,
    )
