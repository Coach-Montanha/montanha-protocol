# 🤖 `/a-agente` — Hub Mestre de Multiagentes, Swarms & Motores de IA

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-agente` `@agente`

---

## 📋 Visão Geral

Orquestração de enxames de agentes autônomos (Swarms), hierarquias organizacionais de IA (CEO, CTO, Dev, Reviewer), benchmarks concorrentes (Godmode), inferência local de modelos 70B com 4GB VRAM (AirLLM) e agregador de cotas gratuitas.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (10 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`paperclip-ai`**: Hierarquia organizacional de agentes (CEO, CTO, Dev, Copywriter, Reviewer) com teto rígido de gastos (Budget Caps).
- **`godmode`**: Execução concorrente multi-modelo (Gemini, DeepSeek, GPT-4o, LLaMA) para consenso e eliminação de alucinações.
- **`free-llm-hub`**: Agregador de mais de 600 modelos de IA gratuitos via UnoRouter, Freebuff e OpenRouter Free tiers sem custo de token.
- **`airllm-engine`**: Inferência camada por camada para executar LLMs de 70B parâmetros em laptops modestos (4GB VRAM) lendo pesos direto do SSD.
- **`needle`**: Roteador neural local ultrarrápido para classificação determinística de intenções e function calling a zero latência.
- **`nano-agent-harness`**: Harness minimalista Python/Bash puro para execução de agentes sem inchaço de frameworks pesados (LangChain/CrewAI).
- **`roast-room`**: Conselho consultivo de 7 personas de IA para debater, auditar e testar o estresse de decisões e produtos antes do lançamento.
- **`xai`**: Motor de explicabilidade profunda (Caixa de Vidro) forçando a exposição minuciosa e auditável da cadeia de raciocínio lógico.
- **`configurar-assistente-telegram`**: Assistente de IA autônomo conectado ao Telegram, Google Calendar e e-mail com resposta em tempo real.
- **`agendar-rotinas-assistente`**: Agendamento de rotinas proativas em segundo plano para envio de resumos e relatórios periódicos sem intervenção manual.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-agente/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-agente\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-agente
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-agente/SKILL.md -o ~/.gemini/config/skills/a-agente/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-agente
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-agente/SKILL.md -o ~/.claude/skills/a-agente/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-agente` ou pedir a tarefa diretamente:
```text
Preciso orquestrar um time de agentes para auditar meu novo produto SaaS, calcular viabilidade financeira e criar um plano de contingência.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Python 3.10+, conexão de rede para roteamento externo (Groq/OpenRouter).
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
