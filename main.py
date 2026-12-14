import argparse
import logging
# Patchwright related imports
from patchright.sync_api import sync_playwright
from src.core.browser import launch_browser
from src.core.session import (
    create_session_context,
    save_dev_session,
    wait_for_login,
)
from src.reap.flow import process_reap_form

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("main")

LOGIN_PORTAL_URL = "https://pesqbrasil-pescadorprofissional.mpa.gov.br/login?redirect=%2F"


def run_reap_session(browser, dev_mode: bool) -> None:
    # set session using the browser.py; send dev session to save
    logger.info("Iniciando nova sessão do REAP.")
    context = create_session_context(browser, dev_mode=dev_mode)

    try:
        page = context.new_page()
        page.goto(LOGIN_PORTAL_URL)

        wait_for_login(page)

        if dev_mode:
            save_dev_session(context)

        process_reap_form(page)
    finally:
        context.close()
        logger.info("Contexto e sessão encerrados com segurança.")
 
def main() -> None:
    # set dev_mode or no interface mode
    parser = argparse.ArgumentParser(description="Orquestrador de automação do REAP")
    parser.add_argument(
        "--dev",
        action="store_true",
        help="Habilita modo dev (reaproveita ou salva sessão localmente para testes)",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Executa o navegador em modo headless (não recomendado)",
    )
    args = parser.parse_args()

# 
    with sync_playwright() as playwright:
        browser = launch_browser(playwright, headless=args.headless)
        try:
            run_reap_session(browser, dev_mode=args.dev)
        finally:
            browser.close()
            logger.info("Instância do navegador encerrada.")


if __name__ == "__main__":
    main()
