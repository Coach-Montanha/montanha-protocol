# 🛡️ `/a-seguranca` — Portão Mestre de Segurança Pré-Commit, OWASP & RLAUR

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-seguranca` `@gatekeeper`

---

## 📋 Visão Geral

Muralha de segurança mandatória pré-commit e pré-deploy, executando auditoria estrita contra vazamento de credenciais (Regra RLAUR), vulnerabilidades OWASP Top 10, revisão de pull requests sem falsos positivos e higienização determinística de código.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (13 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`gatekeeper`**: Portão central que bloqueia commits ou pushes que contenham segredos ou falhas críticas.
- **`Claude-BugHunter`**: Varredura baseada em relatórios reais do HackerOne para encontrar falhas de lógica em endpoints.
- **`security-audit`**: Auditoria de segurança para detecção de vulnerabilidades comuns da web.
- **`coderabbit`**: Revisão automatizada de código com foco em arquitetura limpa e testes de borda.
- **`review`**: Inspeção de pull requests locais, complexidade ciclomática e aderência a padrões sênior.
- **`open-kritt`**: Detecção precisa de vulnerabilidades em código-fonte eliminando falsos positivos.
- **`skillspector`**: Scanner de segurança da NVIDIA para auditoria de skills, regras e ferramentas MCP.
- **`ghostaction-defense`**: Proteção contra supply-chain attacks e injeções em workflows do GitHub Actions.
- **`seguranca-api-keys`**: Regra RLAUR inegociável: proibição de credenciais em texto puro e proxies inseguros.
- **`turnitout`**: Remoção de caracteres Unicode invisíveis (zero-width spaces), metadados C2PA e rastreadores.
- **`osint-footprint`**: Auditoria passiva de pegada digital e exposição pública de nomes de usuário e e-mails.
- **`deepeval`**: Avaliação formal de respostas de LLMs contra alucinações e vazamentos em pipelines RAG.
- **`sugestao-ativa`**: Protocolo mandatório de sinalização de riscos ocultos e otimizações em toda resposta de código.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-seguranca/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-seguranca\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-seguranca
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-seguranca/SKILL.md -o ~/.gemini/config/skills/a-seguranca/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-seguranca
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-seguranca/SKILL.md -o ~/.claude/skills/a-seguranca/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-seguranca` ou pedir a tarefa diretamente:
```text
Audite meu repositório antes de eu subir para produção, checando se há chaves expostas no histórico ou brechas de injeção SQL.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Git.
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
