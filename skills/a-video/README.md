# 🎬 `/a-video` — Estúdio Audiovisual Completo 9:16, Legendas & Motion

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-video` `/insta` `@insta`

---

## 📋 Visão Geral

Estúdio local automatizado para produção de vídeos verticais para Reels, Shorts e TikTok, com locução neural em português brasileiro (Antônio/Francisca), legendas dinâmicas animadas estilo Hormozi, sound design e motion graphics determinístico.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (20 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`montanha-video-studio`**: Renderizador headless local acionado via CLI para produzir vídeos 9:16 em poucos segundos.
- **`claude-animated-shorts`**: Geração de animações e layouts dinâmicos em código para vídeos curtos.
- **`cobalt`**: Download limpo de vídeos e áudios de referência sem anúncios ou marcas d'água.
- **`video-edit`**: Corte, junção e manipulação de vídeo via FFmpeg em linha de comando.
- **`video-toolkit`**: Pipeline com vozes neurais, geração visual e renderização local.
- **`video-understand`**: Análise e transcrição local de vídeos via extração de frames FFmpeg e Whisper.
- **`pixelle-video`**: Pipeline autônomo local para produção de vídeos verticais com legendas .ass estilizadas.
- **`producao-video-hypit`**: Produção automatizada orientada a agentes usando Hypit e FFmpeg.
- **`motionmaxxing`**: Motor determinístico de motion graphics (GSAP/CSS/Three.js) com quality gates G0-G5.
- **`motion-skills`**: Padrões matemáticos de animação e tipografia cinética.
- **`earshot-audio`**: Design acústico, análise espectral e masterização de SFX para vídeos.
- **`rhubarb-lip-sync`**: Sincronização labial precisa a partir de áudios para animações 2D/3D.
- **`cine`**: Diretor de fotografia e prompts cinematográficos com 34 comandos especializados.
- **`cinema-prompt-studio`**: Estilos de estúdio, movimentos de câmera e esquemas de iluminação.
- **`higgsfield-effects`**: Efeitos visuais e movimentos de câmera cinematográficos.
- **`assistir-video-ia`**: Análise de vídeos com deduplicação de frames para economia de contexto.
- **`onetake`**: Geração de demos de produtos e vídeos cinéticos em HTML puro sem dependências pesadas.
- **`ltx-video`**: Motor local open-source para geração de vídeo por difusão em tempo real.
- **`kokon-photo`**: Editor de fotos 100% local com linguagem natural sem envio para nuvem.
- **`prompt-brand-reveal-916`**: Template de revelação de marca a 60 FPS com física elástica e som sincronizado.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-video/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-video\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-video
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-video/SKILL.md -o ~/.gemini/config/skills/a-video/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-video
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-video/SKILL.md -o ~/.claude/skills/a-video/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-video` ou pedir a tarefa diretamente:
```text
Pegue este roteiro de 45 segundos sobre 'Mito do Joelho no Agachamento', gere a narração neural, aplique legendas estilo Hormozi e renderize em 9:16.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: FFmpeg instalado no PATH do sistema, Python com pacote edge-tts.
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
