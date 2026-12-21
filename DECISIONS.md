# Technical Decisions (DECISIONS.md)

## DEC-001: Human-in-the-Loop (HitL) Authentication for gov.br
- **Date:** 2026-12-04
- **Applies to:** `src/core/session.py`, `main.py`
- **Problem:** The gov.br portal enforces multi-factor authentication (2FA, facial biometrics, SMS) and anti-bot verification, making automated login credential storage insecure and fragile.
- **Decision:** Implement a Human-in-the-Loop (HitL) pattern where Playwright launches a visual browser (`headless=False`), navigates to login, and suspends execution until the operator completes authentication.
- **Why:** Maintains security compliance (no sensitive credentials or CPFs stored in code) and overcomes dynamic verification layers without risk of account lockouts.
- **Cautions:** Requires an operator to be present during session initialization.
- **Supersedes:** None

## DEC-002: Per-Session Context Isolation via BrowserContext
- **Date:** 2026-12-04
- **Applies to:** `src/core/session.py`, `main.py`
- **Problem:** Each user has an individual gov.br account. Reusing session state or browser profiles across executions causes credential cross-contamination and permission errors.
- **Decision:** Run each session in a dedicated `BrowserContext` created via `browser.new_context()`, destroyed in a `try...finally` block upon completion. Allow optional `storage_state` injection strictly when `dev_mode=True`.
- **Why:** `BrowserContext` provides complete isolation of cookies, local storage, and cache without the computational overhead of restarting the browser executable per run.
- **Cautions:** `context.close()` must be called in `finally` to prevent session leakage.
- **Supersedes:** None

## DEC-003: Anti-Detection Obfuscation via Chrome Channel and Blink Flags
- **Date:** 2026-12-04
- **Applies to:** `src/core/browser.py`
- **Problem:** Stock Playwright Chromium exposes `navigator.webdriver = true` and CDP signatures that trigger infinite Captcha loops on gov.br.
- **Decision:** Launch browser using `channel="chrome"` (with fallback to default Chromium) and `--disable-blink-features=AutomationControlled` argument.
- **Why:** Obfuscates `navigator.webdriver` flag and leverages host Google Chrome signatures.
- **Cautions:** Relies on host system Google Chrome installation.
- **Supersedes:** None

## DEC-004: Hybrid Post-Login Detection via Negative URL Match and DOM Element
- **Date:** 2026-12-05
- **Applies to:** `src/core/session.py`, `main.py`
- **Problem:** PesqBrasil uses `/login?redirect=%2F` for login and root `/` post-login, making simple substring URL matching trigger false positives since the base URL is a substring of the login URL.
- **Decision:** Implement a hybrid post-login check in `wait_for_login`: first validate URL via predicate (`TARGET_DOMAIN in url and "/login" not in url`), then wait for the `.br-card` DOM element ("Manutenção anual (REAP)") to reach `visible` state.
- **Why:** Eliminates false positive URL matches and guarantees the DOM is fully rendered before automation takes control.
- **Cautions:** Relies on the stability of the `.br-card` element text within the GovBR Design System.
- **Supersedes:** None

## DEC-005: Migration from Playwright to Patchright
- **Date:** 2026-12-11
- **Applies to:** `src/core/browser.py`, `src/core/session.py`, `src/reap/flow.py`, `main.py`, `requirements.txt`
- **Problem:** Stock Playwright leaks CDP protocol signatures and V8 internal variables, triggering anti-bot protections and infinite Captcha loops on gov.br/PesqBrasil.
- **Decision:** Replace `playwright` package entirely with `patchright`, removing redundant manual flags (`--disable-blink-features=AutomationControlled` and `channel="chrome"`).
- **Why:** Patchright modifies the underlying C++ Chromium driver to eliminate automation signatures at the binary level while maintaining 100% compatibility with Playwright's sync API.
- **Cautions:** Requires downloading Patchright's patched Chromium binary via `patchright install chromium`.
- **Supersedes:** DEC-003

---
# ^ REGISTERS ABOVE WERE MADE BY AI - A STRANGE INITIAL DECISION. BUT I THOUGHT THAT WOULD BE RIGHT IF I MADE THEM, FOR NOW ON, USING AGENT AI JUST TO GRAMATICAL CORRECTIONS (JUST BEING TRANSPARENT)
---

## DEC-006: Adopt entirely Playwright Page Object Model (POM) 
- **Date:** 2026-12-20
- **Applies to:** `src/reap/flow.py`, `src/reap/pages/`
- **Problem:** Playwright recommends using POM when structuring automation projects. Initially, this project did not use POM properly, consolidating all interaction logic into a single file (`src/reap/flow.py`).
- **Decision:** Adopt POM by creating `src/reap/pages/` to separate each web form page or step into different classes and files, orchestrated by `src/reap/flow.py`.
- **Why:** Since REAP is a multi-step form, it is better to split each step's logic into its own file to avoid monolithic code, keeping `src/reap/flow.py` focused exclusively on workflow orchestration.
- **Cautions:** Increases the number of files to maintain.
- **Supersedes:** None