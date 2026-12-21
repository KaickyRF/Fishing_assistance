import logging

from patchright.sync_api import Page

logger = logging.getLogger(__name__)


class FormWizardPage:
    """Page Object for the fillig wizard and the steps based logic (Stepper)"""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.next_button = page.locator("button[data-action='avancar']:visible")

    def validate_active_step(self, step_number: int) -> None:
        """Validates if this step is active using the page stepper.
        Args:
            step_number (int): Expects the step number
        """
        step_locator = self.page.locator(
            f".br-step button.step-progress-btn.active[step-num='{step_number}']"
        )
        step_locator.wait_for(state="visible")
        logger.info("Etapa %d confirmada como ativa no Stepper.", step_number)

    def click_next_step(self) -> None:
        """Clica no botão 'Avançar' para prosseguir para a próxima etapa do formulário."""
        self.next_button.wait_for(state="visible")
        self.next_button.click()
        logger.info("Botão 'Avançar' acionado com sucesso.")
