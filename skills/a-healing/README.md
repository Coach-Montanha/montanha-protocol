# 🩺 `/a-healing` — Autocura Autônoma, Diagnóstico Causa-Raiz & Imunização

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-healing` `/healing`

---

## 📋 Visão Geral

Sistema cirúrgico de autocura para resolução definitiva de quebras de build, exceções e bugs de runtime, aplicando a disciplina Stop-the-Line (5 Porquês), Ralph Loop contínuo e imunização contra regressões.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (8 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`healing`**: Motor autônomo de diagnóstico cirúrgico de causa-raiz e correção pontual.
- **`debugging-and-error-recovery`**: Metodologia Stop-the-Line: proibido chute aleatório (No Shotgun Debugging).
- **`loop-de-verificacao`**: Validação com prova inegociável de saída (exit code 0) e hooks determinísticos.
- **`ralph-loop`**: Iteração autônoma contínua até que 100% da suíte de testes passe.
- **`ralpho`**: Padrão de execução assíncrona recursiva guiada por PRD no sistema de arquivos.
- **`karpathy-skills`**: Princípios de engenharia de Andrej Karpathy: simplicidade radical e edições mínimas.
- **`ponytail`**: Filosofia do desenvolvedor sênior pragmático: o melhor código é o código não escrito.
- **`meta-prompt-deep`**: Elevação do objetivo superficial para a causa-raiz arquitetural profunda.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-healing/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-healing\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-healing
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-healing/SKILL.md -o ~/.gemini/config/skills/a-healing/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-healing
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-healing/SKILL.md -o ~/.claude/skills/a-healing/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-healing` ou pedir a tarefa diretamente:
```text
Meu build do Next.js está falhando com erro de módulo ESM. Isole a causa-raiz exata, corrija cirurgicamente e comprove com teste.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Python 3.8+ (para os scripts do loop de verificação).
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
