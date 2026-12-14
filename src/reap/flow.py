import logging
from patchright.sync_api import Page

logger = logging.getLogger(__name__)


def process_reap_form(page: Page) -> None:
    logger.info("Iniciando fluxo de preenchimento do REAP: clicando no card de Manutenção anual.")
    reap_card = page.locator(".br-card").filter(has_text="Manutenção anual (REAP)")
    reap_card.click()
    logger.info("Card de Manutenção anual (REAP) acionado com sucesso.")
