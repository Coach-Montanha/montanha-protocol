# 📑 `/a-procedimento` — Central de Extração de SOPs, Atas & Regras

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-procedimento`

---

## 📋 Visão Geral

Central de transformação de áudios brutos de reuniões, anotações desorganizadas e materiais salvos em Procedimentos Operacionais Padrão (SOPs) determinísticos, atas executivas e diretrizes de execução claras.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (6 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`extrair-procedimento`**: Extração sistemática de regras de negócio e passos acionáveis a partir de atas brutas.
- **`extrair-procedimento-fotos`**: Criação de procedimentos para direcionamento e geração de fotos pelo /photo.
- **`extrair-procedimento-instagram`**: Padronização de workflows para esteira editorial de publicações no Instagram.
- **`extrair-procedimento-xai`**: Documentação estruturada do processo de tomada de decisão com caixa de vidro.
- **`criar-procedimento`**: Manual mestre de design de SOPs com papéis, entradas, saídas e critérios de aceite.
- **`padronizar-arquitetura-agentes`**: Documentação técnica de pipelines multiagente que elimina inconsistências.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-procedimento/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-procedimento\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-procedimento
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-procedimento/SKILL.md -o ~/.gemini/config/skills/a-procedimento/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-procedimento
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-procedimento/SKILL.md -o ~/.claude/skills/a-procedimento/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-procedimento` ou pedir a tarefa diretamente:
```text
Pegue esta transcrição caótica de reunião de 40 minutos e transforme em um SOP passo a passo com papéis, ferramentas e checklist.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Zero dependências externas.
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
