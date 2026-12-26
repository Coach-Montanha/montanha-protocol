---
name: a-video
description: Estudio Audiovisual Completo, Renderizador Local 9:16, FFmpeg, Legendas Hormozi, Motion Graphics e Direcao de Cena com motor @eco integrado.
---

# 🎬 `/a-video` (ou `/insta`, `@insta`) — Estúdio Audiovisual Completo & Renderizador 9:16

O **`/a-video`** é a central audiovisual automatizada e local do ecossistema, combinando narração neural, sound design, legendas dinâmicas, animação 3D/2D local e renderização frame a frame.
Funde oficialmente **35 skills satélites**: `montanha-video-studio`, `claude-animated-shorts`, `cobalt`, `video-edit`, `video-toolkit`, `video-understand`, `pixelle-video`, `producao-video-hypit`, `motionmaxxing`, `motion-skills`, `earshot-audio`, `rhubarb-lip-sync`, `cine`, `cinema-prompt-studio`, `higgsfield-effects`, `assistir-video-ia`, `onetake`, `ltx-video`, `kokon-photo`, `prompt-brand-reveal-916`, `hyperframes` (+ `animation`, `audio`, `cli`, `core`, `creative`, `keyframes`, `registry`), `media-use`, `bang-motion`, `artcraft`, `brag`, `gemini-omni-flash-api`, `website-to-video`, `youtube-agent-skills`.

---

## ⚡ Motor `@eco` & Renderizador Portátil Headless
- **Montanha Video Studio CLI Runner (`cli_runner.py`)**:
  - Geração local de vídeos 9:16 em 1 comando:
    `python "C:\Users\Administrator\Documents\Projetos\Montanha Video Studio\cli_runner.py" --text "<roteiro>" --title "<nome>" --format 9:16`
  - Narração neural pt-BR (`edge-tts`), masterização SoundCraft (24-bit 48kHz), legendas dinâmicas `.ass` no padrão Alex Hormozi e montagem FFmpeg.
- **Download Limpo sem Marcas d'Água (`cobalt`)**: Extração de clipes reais de alta resolução para B-Roll.

---

## 🧬 Motores de Renderização Integrados

### 1. Claude Animated Shorts (`claude-animated-shorts` / Three.js + Remotion)
- Renderização local de vídeos 9:16 (55 a 70s) com mundos 3D e personagens 2D billboard no Three.js renderizados quadro a quadro no Remotion/React.
- Legendas animadas palavra por palavra e sound effects sincronizados ao movimento.

### 2. Motion Graphics Determinístico (`motionmaxxing`)
- Pipeline de animação matemática via GSAP, Three.js, CSS e Canvas sem templates genéricos de IA.
- Validação estrita por Quality Gates G0 a G5 (Frame accuracy, timing síncrono e fluidez a 60 FPS).

### 3. Vídeo Neural DiT Local (`ltx-video`)
- Geração de vídeo e áudio sincronizado via Diffusion Transformer (Lightricks LTX-2.5) rodando diretamente na GPU do usuário.

### 4. Master Prompt Brand Reveal 9:16 (`prompt-brand-reveal-916`)
- Vinhetas de revelação de marca em 5s vertical 4K, com física de molas elásticas, glow halo e sound design síncrono.

### 5. Padrões de Edição Viral 9:16 (Bônus *Código Viral*)
- **Captura 4K Nativa**: Gravar sempre na câmera nativa em 4K antes de importar/cortar para manter nitidez.
- **Split-Screen & Fundo Verde**: Dividir tela (principal + B-roll/reação) e sobrepor prints/posts para comentários visuais rápidos.
- **Legendas Limpas**: Tipografia de alta legibilidade (ex.: Montserrat), sombra de contraste e **sem efeitos/transições piscantes** que cansam a leitura.

### 6. Pipeline 100% Gratuito de Cortes & Voz (`Kokoro`, `AutoClip`, `herk-edit-kit`, `UVR`, `LosslessCut`)
- **Voz + B-Roll Zero Custo**: Síntese local com **Kokoro** / **Chatterbox** (clonagem) + junção **FFmpeg** + cortes/transcrição **Whisper** / **Buzz** + B-rolls gratuitos (Pexels, Pixabay, Unsplash).
- **Garimpo de Lives & Corte de Silêncio**: **`AutoClip`** (MIT) para extrair os melhores cortes de gravações longas, **`LosslessCut`** para corte sem re-encode e **`nateherkai/herk-edit-kit`** para remover silêncios/erros e sobrepor motion em fluxos HyperFrames.
- **Separação de Voz/Música & Gravação de Tela**: **`Ultimate Vocal Remover (UVR)`** (MIT, offline) para isolar voz de instrumental e **`Recordly`** / **`Clipy`** para gravação de tela com zoom automático e transcrição para o agente.
- **Motion & 3D Web**: **`ScrollCraft`**, **`Dioramas`** (3D Three.js), **`reanimate`** e **`Lemo-Opuscar`** (estilos visuais de animação).

### 7. Documentário em Código (`a-documentario-codigo` — satélite fundido)
- **Princípio**: Nunca gerar cada quadro em vídeo de IA para dados/estudos; transformar roteiro em cenas programáticas (contagem animada, gráfico de barras, comparativo, linha do tempo, mapa, foto Ken Burns) + TTS por cena + render `1080×1920` 30 fps (`libx264` crf 19) e mixagem normalizada a **-14 LUFS**.
- **Estrutura & Regras**: Gancho numérico (0–3s), sem numeração de cena em tela, dados ficam na tela até o fim da cena, atos para vídeo longo (>3 min). Detalhes completos em `skills/a-documentario-codigo/SKILL.md`.

### 7. Ecossistema HyperFrames, Media-Use & Suíte Craft (`hyperframes-*`, `media-use`, `bang-motion`, `artcraft`)
- **HyperFrames HTML-to-Video**: Composição HTML determinística (`data-*`, `class="clip"`, timeline única seek-safe) com adaptadores GSAP, Lottie, Three.js, Anime.js, WAAPI e TypeGPU; mixagem/ducking via `<hf-audio-group>` e catálogo de blocos (`hyperframes add`).
- **Media-Use (Agent Media OS)**: Resolução unificada (`resolve`) de BGM, SFX, imagens, logos, TTS, transcrição, legendas e remoção de fundo com ledger local reutilizável.
- **Bang-Motion & ArtCraft**: Motion graphics 100% em código (GSAP, Three.js, Canvas, SVG) sem custo de nuvem + suíte criativa Craft headless (Photo, Vector, Fig, Sound, Pdf, Deck).

### 8. Vídeo Generativo, Demos & YouTube (`gemini-omni-flash-api`, `brag`, `website-to-video`, `youtube-agent-skills`)
- **Gemini Omni 1.2 Flash**: Text-to-video, transição primeiro/último frame, extensão e edição turn-by-turn com pré-processamento FFmpeg.
- **Demos & YouTube**: Conversão de páginas/URLs em vídeos (`website-to-video`), roteiros/storyboards de lançamento (`brag`) e validação de título, miniatura e retenção (`youtube-agent-skills`).

### 9. Direção de Motion, Áudio Procedural & Código (§9–§18 — resumo operacional)
- **Ritmo & Motion (`Cinetic`, Checklist anti-IA):** Ensaio cronometrado (~2,5 palavras/s), zona fixa de leitura, mudança visível nos 2s iniciais, easing real (nunca linear), parallax, match cut/wipe com função e parâmetros padrão de stagger/blur.
- **Sound Design Procedural (-14 LUFS):** Sintetizar efeitos no frame exato de movimento/contato (`cue sheet` + `ffmpeg`/Python), trilha abaixo da voz e mixagem final normalizada a `-14 LUFS`.
- **Vídeo em Código & Mini-Cenas 1s:** Imagem-base única por frase derivando em continuidade (zoom/pan/crop) a cada 1s, legenda palavra a palavra sincronizada e QA decodificado.
- **Restrições de Edição de Imagem & Biblioteca Visual:** Declarar item a item o que muda e o que fica intacto (nunca empilhar edição sobre erro); variar estilo visual entre vídeos.
- **Histórico completo (§9–§18, auditorias e referências):** `references/historico-absorcoes.md`.

### 10. Dossiê de produção por peça (4 arquivos, aprovado pelo Coach em 2026-12-26)
- **Modelo enxuto** em `templates/dossie-producao/`: cada peça ganha pasta própria (`producoes/AAAA-MM-DD-pauta-curta/`) com `01-plano.md` (pauta, formato, roteiro, aprovação), `02-biblia-visual.md` (personagem/cena/rosto — fonte única de consistência, copiada verbatim para cada prompt), `03-planos-assets.md` (planos, assets, prompts exatos; previz só em plano difícil) e `04-takes-qa.md` (todo take registrado, aprovado ou reprovado com motivo; QA antes de apresentar).
- **Quem preenche:** Muse coordena e aprova o roteiro com o Coach; subagentes executam papel por papel, cada um recebendo e devolvendo um arquivo do dossiê. No Montanha Antigravity, os papéis são as master skills (`a-video` dirige, `a-conteudo` escreve, `a-impeccable` audita, `a-healing` verifica). O dossiê é o artefato compartilhado: quem retoma lê os 4 arquivos, sem depender da conversa.
- **Regras:** roteiro aprovado antes de gerar (protocolo assertivo, cota finita); um movimento simples por clipe; geração interna (mídia da casa, código, FreeMoCap) — ferramenta externa paga por crédito só com autorização explícita registrada no plano; prompt usado fica escrito; take reprovado não sai do registro.
- **Origem e triagem:** referência externa de cadeia de agentes com um `.md` por etapa; isca de comentário, geração paga e os 8 agentes genéricos foram descartados por duplicarem o sistema existente. Ficou só o dossiê por peça, parafraseado.
