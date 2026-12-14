import logging
from pathlib import Path
from typing import Optional

from patchright.sync_api import Browser, BrowserContext, Page, TimeoutError

logger = logging.getLogger(__name__)

DEFAULT_DEV_STATE_PATH = Path(".auth/state_dev.json")
TARGET_DOMAIN = "pesqbrasil-pescadorprofissional.mpa.gov.br"


def create_session_context(
    browser: Browser,
    dev_mode: bool = False,
    state_path: Optional[Path] = None,
) -> BrowserContext:
    # set session basic configs; also resume previous dev_mode
    target_state = state_path or DEFAULT_DEV_STATE_PATH

    if dev_mode and target_state.exists():
        logger.info("Modo dev ativo: carregando sessão a partir de %s", target_state)
        return browser.new_context(storage_state=str(target_state))

    return browser.new_context()


def wait_for_login(
    page: Page,
    timeout_ms: int = 0,
) -> None:
    #stops on login page; continue based in "/login" and card appear
    logger.info("Aguardando conclusão do login manual (Human-in-the-Loop)...")
    try:
        page.wait_for_url(
            lambda url: TARGET_DOMAIN in url and "/login" not in url,
            timeout=timeout_ms,
            wait_until="domcontentloaded",
        )
        
        reap_card = page.locator(".br-card").filter(has_text="Manutenção anual (REAP)")
        reap_card.wait_for(state="visible", timeout=timeout_ms)

        logger.info("Login detectado com sucesso e elemento REAP visível. Assumindo controle da automação.")
    except TimeoutError:
        logger.error("Tempo limite excedido aguardando o login manual.")
        raise


def save_dev_session(
    context: BrowserContext,
    state_path: Optional[Path] = None,
) -> None:
    target_path = state_path or DEFAULT_DEV_STATE_PATH
    target_path.parent.mkdir(parents=True, exist_ok=True)
    context.storage_state(path=str(target_path))
    logger.info("Estado de autenticação salvo para desenvolvimento em %s", target_path)
