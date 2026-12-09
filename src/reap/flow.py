import logging
from playwright.sync_api import Page

logger = logging.getLogger(__name__)


def process_reap_form(page: Page) -> None:
    logger.info("Iniciando inspeção e preenchimento do formulário REAP a partir da página logada.")
