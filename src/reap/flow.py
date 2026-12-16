import logging
from typing import NamedTuple

from patchright.sync_api import Locator, Page

logger = logging.getLogger(__name__)

ELIGIBLE_STATUSES = {"PENDENTE", "RASCUNHO"}


class ReportItem(NamedTuple):
    year: int
    status: str
    row_locator: Locator


class REAPReportsPage:
    """Page Object representando a visualização e interação com os relatórios REAP."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.reap_card = page.locator(".br-card").filter(
            has_text="Manutenção anual (REAP)"
        )
        self.table_rows = page.locator("tbody tr")

    def click_annual_maintenance_card(self) -> None:
        """Clica no card de Manutenção anual (REAP) na página inicial."""
        logger.info(
            "Iniciando fluxo de preenchimento do REAP: clicando no card de Manutenção anual."
        )
        self.reap_card.click()
        logger.info("Card de Manutenção anual (REAP) acionado com sucesso.")

    def select_and_edit_oldest_eligible_report(self) -> None:
        """Identifica os relatórios pendentes ou em rascunho e seleciona o de menor ano de referência."""
        self.table_rows.first.wait_for(state="visible")
        total_reports = self.table_rows.count()
        logger.info("Total de relatórios encontrados na tabela: %d", total_reports)

        eligible_reports: list[ReportItem] = []

        for i in range(total_reports):
            row = self.table_rows.nth(i)
            status_text = row.locator("td.situacao").inner_text().strip().upper()
            year_text = row.locator("td.anoReferencia").inner_text().strip()

            if status_text in ELIGIBLE_STATUSES and year_text.isdigit():
                year = int(year_text)
                eligible_reports.append(
                    ReportItem(year=year, status=status_text, row_locator=row)
                )

        logger.info(
            "Total de relatórios elegíveis ('Pendente' ou 'Rascunho'): %d",
            len(eligible_reports),
        )

        if not eligible_reports:
            logger.error(
                "Nenhum relatório com situação 'Pendente' ou 'Rascunho' foi encontrado na listagem."
            )
            raise RuntimeError(
                "Nenhum relatório 'Pendente' ou 'Rascunho' foi encontrado na listagem para edição."
            )

        selected_report = min(eligible_reports, key=lambda item: item.year)
        logger.info(
            "Relatório selecionado com o menor ano de referência: Ano %d (Situação: %s).",
            selected_report.year,
            selected_report.status,
        )

        edit_button = selected_report.row_locator.locator("button[aria-label='editar']")
        edit_button.click()
        logger.info(
            "Botão de editar o relatório de ano %d acionado com sucesso.",
            selected_report.year,
        )


def process_reap_form(page: Page) -> None:
    """Executa a navegação inicial e a seleção do relatório REAP elegível para preenchimento.

    Args:
        page (Page): Instância da página ativa do Patchright.
    """
    reports_page = REAPReportsPage(page)
    reports_page.click_annual_maintenance_card()
    reports_page.select_and_edit_oldest_eligible_report()
