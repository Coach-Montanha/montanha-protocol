# 📓 `/a-obsidian` — Gestão do Cofre Obsidian, Notas Atômicas & Canvas

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-obsidian` `@obsidian-flow`

---

## 📋 Visão Geral

Hub oficial de gestão de conhecimento pessoal (PKM) e documentação técnica contínua no cofre Obsidian, estruturando notas atômicas em Markdown com wikilinks bidirecionais, bancos estruturados .base e mapas visuais .canvas.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (6 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`obsidian-flow`**: Fluxo unificado de ingestão, organização e manutenção do cofre Obsidian-Cofre-Montanha.
- **`obsidian-cli`**: Comandos de terminal para ler, pesquisar, criar notas e gerenciar plugins no cofre.
- **`obsidian-markdown`**: Criação de notas ricas em Obsidian Flavored Markdown com callouts e frontmatter.
- **`obsidian-bases`**: Gestão de bancos de dados estruturados em arquivos .base locais sem bancos pesados.
- **`json-canvas`**: Criação e edição de arquivos visuais JSON Canvas (.canvas) com nós, grupos e setas.
- **`knap`**: Renderizador de notas estruturadas a partir de dados brutos e templates predefinidos.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-obsidian/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-obsidian\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-obsidian
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-obsidian/SKILL.md -o ~/.gemini/config/skills/a-obsidian/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-obsidian
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-obsidian/SKILL.md -o ~/.claude/skills/a-obsidian/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-obsidian` ou pedir a tarefa diretamente:
```text
Crie uma nota atômica sobre 'Periodização Ondulatória Diária' no cofre, interligando com as notas de Força e Lyle McDonald via wikilinks.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Obsidian instalado.
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
