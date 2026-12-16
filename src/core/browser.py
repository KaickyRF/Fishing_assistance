import logging

from patchright.sync_api import Browser, Playwright

logger = logging.getLogger(__name__)


def launch_browser(p: Playwright, headless: bool = False) -> Browser:
    return p.chromium.launch(headless=headless)


