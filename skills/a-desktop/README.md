# 🖥️ `/a-desktop` — Automação Nativa Windows, Emuladores Android & Remote

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-desktop`

---

## 📋 Visão Geral

Controle cirúrgico do Windows através de árvore de acessibilidade nativa (sem sobrecarga de tokens de visão), depuração e debloat de Android via ADB (projetores, TVs, Xiaomi/Poco) e relay móvel pelo celular.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (12 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`agent-desktop`**: Motor em Rust da Vercel Labs para interação com janelas e botões via UI Automation nativa.
- **`cli-anything`**: Transformador automático de programas de interface gráfica (GUI) em ferramentas CLI estruturadas.
- **`orca-agent`**: Relay de terminal seguro para aprovar compilações e despachar comandos pelo smartphone.
- **`t3code`**: Interface remota leve para conexão com agentes de código a partir de qualquer dispositivo móvel.
- **`android-cli`**: CLI oficial do Android para gerenciar AVDs, compilar APKs e inspecionar layout.
- **`android-device-hub`**: Sidecar de espelhamento, depuração e injeção de eventos via ADB para emuladores e celulares.
- **`android-optimizer`**: Diagnóstico e otimização de performance Android: debloat de pacotes, zram e compilação AOT.
- **`xiaomi-poco-otimizador`**: Pipeline específico para debloat de MIUI/HyperOS, desativação de suspensão agressiva e controle térmico.
- **`simlock`**: Gerenciador de locação de simuladores e emuladores para testes E2E sem colisão de portas.
- **`resgatar-atalhos`**: Varredura e reparo de atalhos quebrados na Área de Trabalho e Menu Iniciar.
- **`openscreen`**: Gravador de tela local com efeito de auto-zoom dinâmico no cursor para tutoriais.
- **`filee`**: Conversor offline desktop com suporte a mais de 180 extensões de arquivo.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-desktop/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-desktop\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-desktop
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-desktop/SKILL.md -o ~/.gemini/config/skills/a-desktop/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-desktop
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-desktop/SKILL.md -o ~/.claude/skills/a-desktop/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-desktop` ou pedir a tarefa diretamente:
```text
Conecte no meu aparelho Android via ADB, faça o debloat dos aplicativos inúteis de operadora e compile os apps pesados com AOT.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Windows 10/11, ADB (Android SDK Platform-Tools).
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
