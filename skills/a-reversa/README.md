# 🧬 `/a-reversa` — Engenharia Reversa Clean-Room em 5 Fases & Descompilação

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-reversa` `/replica` `@replica`

---

## 📋 Visão Geral

Central de engenharia reversa avançada para descompilação de binários e APKs Android, engenharia reversa de APIs de rede não documentadas e reconstrução limpa e independente (clean-room) com paridade de design e funcionalidade.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (10 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`replica`**: Framework clean-room em 5 fases: Recon ➔ Modelagem ➔ Tokens ➔ Build ➔ Diff.
- **`replica-*`**: Sub-skills modulares para cada fase do ciclo de réplica limpa independente.
- **`engenhariareversa`**: Roteador mestre de engenharia reversa (modos deep, visual e full).
- **`apktool-modifier`**: Descompilação, modificação de manifest/smali e reassinatura de APKs Android.
- **`projetor-hy320-otimizador`**: Engenharia reversa de firmwares e otimização de baixo nível para Androids modestos.
- **`reverse-api-recorder`**: Capturador de tráfego de rede gerando código automático Python/TS para APIs legadas.
- **`rea`**: Inspeção e auditoria de binários, executáveis e drivers de dispositivos.
- **`clonar-interface-mimic`**: Extração de árvores de layout de aplicativos mobile via inspeção visual.
- **`screenshot-to-code`**: Conversão direta de screenshots e mockups em código Tailwind/React fiel.
- **`craft-anything`**: Motor de engenharia reversa e reconstrução limpa em Rust com mais de 300 ferramentas.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-reversa/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-reversa\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-reversa
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-reversa/SKILL.md -o ~/.gemini/config/skills/a-reversa/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-reversa
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-reversa/SKILL.md -o ~/.claude/skills/a-reversa/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-reversa` ou pedir a tarefa diretamente:
```text
Inspecione esta chamada de API não documentada de um site legado e gere um cliente TypeScript tipado para consumi-la.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: apktool, Java JRE, Playwright (para extração visual).
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
