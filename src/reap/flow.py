import logging

from patchright.sync_api import Page

from src.reap.pages.form_wizard_page import FormWizardPage
from src.reap.pages.reports_list_page import ReportsListPage

logger = logging.getLogger(__name__)


def process_reap_form(page: Page) -> None:
    """Orchestrates the filling process of the REAP report form.

    Args:
        page (Page): Patchright active page instance.
    """
    logger.info("Iniciando orquestração do fluxo REAP.")

    # 1. Enter REAP forms page and Select elegibles reports.
    reports_page = ReportsListPage(page)
    reports_page.click_annual_maintenance_card()
    reports_page.select_and_edit_oldest_eligible_report()

    # 2. Validates the step 1 and advance.
    wizard_page = FormWizardPage(page)
    wizard_page.validate_active_step(step_number=1)
    wizard_page.click_next_step()

    logger.info("Fluxo inicial do REAP concluído com sucesso.")
