# 🧱 `/a-infra` — Infraestrutura Auto-Hospedada Local, Anti-SaaS & Docker

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-infra`

---

## 📋 Visão Geral

Engenharia de microsserviços ultrarrápidos em binários únicos locais (PocketBase, SQLite, Hono), containerização Docker, matriz de substituição anti-SaaS e deploy gratuito 24/7 em instâncias Cloud Always-Free.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (14 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`pocketbase`**: Backend completo em 1 único arquivo binário (SQLite, autenticação e realtime).
- **`hono`**: Framework web ultrarrápido baseado em Web Standards para rotas e webhooks.
- **`matriz-anti-saas`**: Matriz prática de alternativas open-source para poupar mais de R$ 500/mês em assinaturas.
- **`oracle-cloud-vps`**: Arquitetura e deploy 24/7 em instâncias gratuitas da Oracle Cloud (4 OCPUs, 24GB RAM).
- **`docker-app-runner`**: Containerização isolada de aplicações com persistência montada em volumes locais.
- **`load-testing-k6`**: Testes de carga, estresse e benchmark de alta performance para APIs locais.
- **`pake-desktop`**: Empacotador de aplicações web em binários desktop ultra-leves (<10MB) via Tauri/Rust.
- **`litpage`**: Workspace self-hosted ultra-leve com banco de dados SQLite em um único processo.
- **`ghost-cms`**: Portal open-source para newsletters e comunidade sem taxas percentuais abusivas.
- **`open-webui`**: Interface de chat e orquestração local para múltiplos modelos sem vazamento de dados.
- **`omniroute-gateway`**: Gateway gratuito com compressão de tokens e fallback automático de requisições.
- **`opentune-music`**: Player de música open-source sem anúncios como substituto do Spotify Premium.
- **`canary-deploy`**: Estratégia de deploy canário com feature flags e rollback instantâneo.
- **`vibe-production-checklist`**: Checklist de produção: idempotência, rate limits, índices SQL e resiliência.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-infra/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-infra\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-infra
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-infra/SKILL.md -o ~/.gemini/config/skills/a-infra/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-infra
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-infra/SKILL.md -o ~/.claude/skills/a-infra/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-infra` ou pedir a tarefa diretamente:
```text
Configure uma API em Hono com banco SQLite local usando índices obrigatórios para cadastrar alunos e receber webhooks do Pix.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: PocketBase CLI, Node.js / Bun, Docker Desktop (opcional).
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
