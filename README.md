## REAPFLOW - FISHING ACTIVITY FORMS RPA

Automated RPA pipeline built in Python Patchright to streamline the submission of the REAP (Relatório de Exercício da Atividade Pesqueira), eliminating redundant manual data entry across government web portals.

## PROBLEM & MOTIVATION

**Submitting the annual fishing activity reports involves filling out a lot of redundant data with strict validation rules.**
**Doing this manually is error-prone and consumes much time. This project automates the end-to-end process workflow, ensuring data consistency and resilience.**

## 📝 ARCHITECTURE

The project is structured aiming maintainability and safe execution, adopting good code patterns:

- **Browser Automation**: Built with Patchright, Playwright stealth fork, providing persistence and dealing with dynamic sensitive navigation.
- **Page Object Model (POM)**: Separates core Browser and session custom settings (`src/core`) from the portal DOM selectors navigation (`src/reap/pages/`) and page interaction (`src/reap/flow.py`).
	- POM uses Object-Oriented Programming to create clean, secure, and modular code in RPA automation.
- **Technical Decisions log (DECISIONS.md)**: Details key decisions, trade-offs, edge cases, and constraints over development time.
- **AI-Assisted Workflow (.clinerules)**: Uses the Visual Studio Code plugin Cline, integrating AI agents into development, with stated rules in `.clinerules` file.

## 🛠️ STACK

- LANGUAGE: PYTHON 3.X
- AUTOMATION: PATCHRIGHT (Page Object Model)

📈 ROADMAP

- [x] Initial project file architecture setup
- [x] Core browser and session configuration
- [ ] Map DOM selectors and complete interaction flow
- [ ] Add secure support for external data inputs (spreadsheets / tabular data)
- [ ] Write automated tests

📄 License

This project is licensed under the MIT License - see the LICENSE file for details.