# 🏋️ `/a-coach-montanha` — Hub Mestre de Fisiologia, Treino & Nutrição

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-coach-montanha` `@coach`

---

## 📋 Visão Geral

A autoridade científica máxima em fisiologia do exercício, treinamento de força bruta, Levantamento de Peso Olímpico (LPO Everett), cálculo exato de TDEE e protocolos avançados de recomposição corporal (Lyle McDonald).

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (10 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`lpo-crosstraining`**: Biomecânica e prescrição técnica de Snatch, Clean & Jerk e complexos de puxada (Greg Everett).
- **`opex-coaching-system`**: Cálculo individualizado de BMR, TDEE (BMR+TEF+EEE+NEAT) e densidade de trabalho em Metcons.
- **`lyle-mcdonald-nutrition`**: Protocolo PSMF (Protein Sparing Modified Fast) e mobilização de gordura teimosa (SFP).
- **`brad-pilon-fasting`**: Metodologia flexível de jejum intermitente Eat Stop Eat preservando massa magra.
- **`nsca-conditioning-standards`**: Baterias de testes atléticos, taxa de desenvolvimento de força (RFD) e prontidão tática.
- **`strength-systems-programming`**: Sistemas Starting Strength, Texas Method, Wendler 5/3/1 e autorregulação por RPE/RIR.
- **`supple-leopard-mobility`**: Biomecânica articular, princípio de torque de Kelly Starrett e protocolo Big 3 de Stuart McGill.
- **`nutricao-avancada-montanha`**: Tratado consolidado de macronutrientes, timing de nutrientes e hidratação intra-treino.
- **`receitas-academia-montanha`**: Modelos de diversificação de receitas fitness e recuperação para negócios esportivos.
- **`minha-voz`**: Tom de voz direto, sem rodeios e embasado cientificamente do Coach Montanha.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-coach-montanha/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-coach-montanha\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-coach-montanha
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-coach-montanha/SKILL.md -o ~/.gemini/config/skills/a-coach-montanha/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-coach-montanha
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-coach-montanha/SKILL.md -o ~/.claude/skills/a-coach-montanha/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-coach-montanha` ou pedir a tarefa diretamente:
```text
Calcule os macros para um atleta de 88kg com 16% de BF que precisa entrar em PSMF por 12 dias para bater peso mantendo a carga no snatch.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Zero dependências externas.
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
