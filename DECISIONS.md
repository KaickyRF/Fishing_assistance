# Registro de Decisões Técnicas (DECISIONS.md)

## DEC-001: Autenticação gov.br via Human-in-the-Loop (HitL)
- **Problema:** O portal gov.br implementa verificações de múltiplos fatores (2FA, biometria facial, SMS) e proteção contra automação, inviabilizando preenchimento automatizado seguro e exigindo tratamento de credenciais sensíveis.
- **Solução:** O robô orquestra o ciclo de vida do navegador em modo visual (`headless=False`), navega até a tela de login e delega a autenticação ao operador humano (`page.wait_for_url` / suspensão controlada).
- **Por que funciona:** Mantém conformidade de segurança e privacidade (sem armazenamento de senhas ou CPFs no código) e supera as camadas dinâmicas de verificação sem risco de bloqueio de conta.

## DEC-002: Isolamento de Sessão por Pescador via BrowserContext
- **Problema:** Cada pescador possui uma conta individual no gov.br. Reutilizar uma mesma sessão ou perfil de navegador causa contaminação cruzada de credenciais, dados de formulário e erros de permissão.
- **Solução:** Cada atendimento executa em um `BrowserContext` exclusivo gerado por `browser.new_context()`, fechado e destruído via bloco `try...finally` ao término do preenchimento. Um arquivo de sessão (`storage_state`) pode ser injetado opcionalmente apenas com uma flag explícita de desenvolvimento (`dev_mode=True`).
- **Por que funciona:** O `BrowserContext` garante separação completa de cookies, local storage e cache sem o custo computacional de reiniciar a instância do navegador (`Browser`) do zero a cada execução.

## DEC-003: Mitigação Anti-Detecção com Chrome Nativo e Desativação do AutomationControlled
- **Problema:** O Chromium padrão do Playwright expõe a flag `navigator.webdriver = true` e assinaturas específicas que engatilham loops infinitos de captcha no gov.br.
- **Solução:** Configurar a inicialização do navegador com `channel="chrome"` (com fallback para Chromium padrão caso não instalado) e o argumento de linha de comando `--disable-blink-features=AutomationControlled`.
- **Por que funciona:** O binário comercial do Google Chrome possui assinaturas e certificados reconhecidos por serviços anti-bot (Cloudflare, hCaptcha), enquanto `--disable-blink-features=AutomationControlled` impede que o Blink defina `navigator.webdriver` como verdadeiro.
