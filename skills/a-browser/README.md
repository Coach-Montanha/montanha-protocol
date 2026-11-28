# 🌐 `/a-browser` — Navegação Web Autônoma, Scraping Furtivo & Handover

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-browser`

---

## 📋 Visão Geral

Hub central de navegação e extração web furtiva à prova de bloqueios Cloudflare/antibot, utilizando estritamente o Microsoft Edge, conversão zero-tokens para Markdown e devolução suave de controle ao humano quando necessário.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (7 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`agent-browser`**: Navegação autônoma veloz no Microsoft Edge orientada por árvore de acessibilidade.
- **`stealth-browser`**: Camuflagem completa de fingerprints antibot via Playwright stealth.
- **`scrapling`**: Motor de web scraping adaptativo local capaz de ultrapassar desafios complexos.
- **`defuddle`**: Extrator determinístico que converte páginas web inteiras em Markdown limpo sem gastar tokens de visão.
- **`browser-handover`**: Passagem transparente de controle para o usuário humano em telas de 2FA, CAPTCHA ou checkout Pix.
- **`agent-reach`**: Varredura e leitura pública de redes sociais sem chaves de API nem custos de terceiros.
- **`git-url-tricks`**: Inspeção cirúrgica de repositórios remotos sem clonagem via atalhos github.dev e raw.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-browser/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-browser\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-browser
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-browser/SKILL.md -o ~/.gemini/config/skills/a-browser/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-browser
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-browser/SKILL.md -o ~/.claude/skills/a-browser/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-browser` ou pedir a tarefa diretamente:
```text
Acesse a documentação do framework X, extraia as 5 principais APIs de autenticação e devolva em Markdown limpo.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Microsoft Edge instalado, Node.js / Playwright.
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
