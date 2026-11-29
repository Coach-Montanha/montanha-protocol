# 🎓 `/a-tutor` — Tutor Socrático Ativo, Treino de Idiomas & Whisper Offline

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-tutor`

---

## 📋 Visão Geral

Central de aprendizado acelerado e estudo ativo, transformando livros e PDFs densos em questionários socráticos interativos, flashcards para repetição espaçada no Obsidian e transcrição local 100% offline via Whisper.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (7 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`deep-tutor`**: Transforma PDFs e livros técnicos em questionários socráticos dinâmicos com feedback.
- **`criar-tutor-idioma`**: Simulação de conversação em tempo real para destravar fala em novos idiomas.
- **`reuniao-local-whisper`**: Assistente de reuniões e transcrição local de áudio via Whisper offline com privacidade total.
- **`papermorph`**: Converte livros e manuais em experiências interativas navegáveis.
- **`anydoc`**: Conversor universal de DOCX, XLSX e PDF em Markdown limpo sem gastar tokens de visão.
- **`pdfcraft`**: Processamento local de PDFs para extração de texto, renderização em imagem e compressão.
- **`pdf-triagem`**: Triador determinístico em 3 níveis (PDF digital a zero tokens, escaneado impresso via **LiteParse + OCRia-nano-1** local em CPU, ou VLM para manuscritos).

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-tutor/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-tutor\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-tutor
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-tutor/SKILL.md -o ~/.gemini/config/skills/a-tutor/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-tutor
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-tutor/SKILL.md -o ~/.claude/skills/a-tutor/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-tutor` ou pedir a tarefa diretamente:
```text
Carregue este capítulo sobre biomecânica da coluna e atue como um professor socrático, me fazendo perguntas progressivas.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Whisper local (faster-whisper ou openai-whisper) para transcrição de áudio.
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
