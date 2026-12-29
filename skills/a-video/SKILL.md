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

### 11. Modelos oficiais de produção (definidos pelo Coach em 2026-12-26)
Hierarquia vigente a partir de 2026-12-26, após aprovação dos exemplos produzidos. Detalhe e especificação de cada modelo em `references/modelos-oficiais.md`.

- **Modelo 1 — Motion de interface (motor principal):** apresentação padrão dos conteúdos. Motion de interface 100% em código, zero cota: fundo claro pontilhado, cartões numerados que entram/empilham/deslizam, palavra-chave emoldurada como seleção de editor, contador e gráfico se desenhando, legenda palavra a palavra sincronizada, narração padrão. Roteiro na fórmula resultado → pessoa → caminho, com teste de leitura em voz alta (a-conteudo §29). Referência aprovada: exemplo de 31s produzido em 2026-12-26 ("perfeito o vídeo... exatamente desse jeito"). Poucos cortes secos; uma ideia visual a cada ~4s.
- **Modelo 2 — Blueprint em lâminas animadas:** produção dos blueprints em Stories que viram Reels e em carrosséis, principalmente artigos científicos descritivos. Lâminas animadas em código (1080×1350, loop curto): nome de arquivo digitando letra a letra, clipe/elemento embutido se movendo, texto parado legível no fim, frame inicial como capa. Produção orquestrada pelo dossiê de 4 arquivos (§10). Referência científica resumida por cena/lâmina, sem DOI.
- **Modelo 3 — Dossiê palco contínuo (Cinematic Film):** histórias mais longas. Um único palco (mapa, corpo, linha do tempo, chão da academia) e câmera virtual que viaja seguindo a palavra destacada do roteiro; elementos pregados no palco acendem quando citados; rota/tracejado se desenhando, foto polaroid no ponto certo, número grande onde a fala pede. Sem troca de quadro por cena: continuidade espacial para o dado grudar. Evolução do Dossiê Montanha/documentário em código, em código e sem cota.
- **Ainda não é modelo oficial:** anatômica luminosa (personagem écorché em poses-chave com morph/destaques). Exemplo de 2026-12-26 aprovado como direção, mas posições, cinemática e cinética precisam melhorar antes de oficializar; tratar em conversa própria. Não usar como padrão até o Coach oficializar.

**Relação com os cinco formatos oficiais de 2026-12-24** (Dossiê Montanha, Quadro de Evidências, infográfico dourado, infográfico claro, artigo em código): eles **não foram revogados** — seguem registrados e utilizáveis. A hierarquia de 2026-12-26 coloca o Modelo 1 como motor principal de apresentação, o Modelo 2 como via dos blueprints/artigos descritivos e o Modelo 3 como via das histórias longas/dossiê. Conflitos a decidir pelo Coach: (a) infográfico dourado/claro e artigo em código vs. Modelo 1 como apresentação padrão — viram variantes ocasionais ou saem da rotação?; (b) Quadro de Evidências vs. Modelo 2 em artigo científico descritivo — qual manda quando a pauta é ciência densa?; (c) Dossiê Montanha (24/12) vs. Modelo 3 palco contínuo — o Modelo 3 substitui o Dossiê ou é uma evolução dentro dele? Até ele decidir, em dúvida de formato: Modelo 1 para apresentar, Modelo 2 para blueprint/artigo, Modelo 3 para história longa, e os cinco de 24/12 como repertório aprovado.
- **Três formatos por modelo (ordem do Coach, 2026-12-26):** cada modelo deve ser apresentável em Reels, Stories e carrosséis, sem perder a identidade. Especificação completa em `references/modelos-oficiais.md`: Reels 1080×1920 com capa no padrão da grade; Stories 1080×1920 com área segura (conteúdo afastado do topo nome/progresso e da base resposta/link); carrossel em lâminas 1080×1350 (ou 1:1 quando o padrão pedir), frame inicial de cada lâmina legível como capa.
- **Duas camadas de evolução (ordem do Coach, 2026-12-26):** (1) **imagem do artigo/tabela surgindo na tela** sincronizada com a fala, para autoridade — trecho/tabela específica da pesquisa, referência visível, sem texto sobre texto, legível no card; (2) **movimento construído com FMC (FreeMoCap)** — captura real comandando cena/métrica, não esqueleto como enfeite. Especificação por modelo e formato em `references/modelos-oficiais.md`.

## Workflow anatomia — padrão oficial (aprovado pelo Coach em 2026-12-29)

Referência aprovada: teste de ruptura do tendão de Aquiles com 600 micro-imagens (`workflow-anatomia-aquiles-micro600.mp4`), eleito pelo Coach como a melhor versão entre os testes de 18/36/72/144/288/600 micro-imagens e estabelecido como padrão "Workflow anatomia".

**Estrutura narrativa:** cena cotidiana/movimento → acidente/estalo → anatomia rotulada da lesão → intervenção quando houver → processo celular/tecido em fases com calendário → retorno. Uma coisa acontecendo por vez; fases não se misturam.

**Parâmetros padrão:**
- **600 micro-imagens** no total, distribuídas com ênfase na regeneração: referência movimento 150, ruptura 150, regeneração 300.
- **Poses geradas + intermediárias em código:** folhas de storyboard ilustradas (grade) geram as poses-chave — na referência, 132 poses geradas — e o intervalo entre poses é preenchido em código por **interpolação por fluxo óptico** (deformação pura, sem mistura, para não duplicar corpo), com subdivisão extra nos intervalos de maior deslocamento. Zero cota de vídeo; cota de imagem só as folhas.
- **Duração de referência: 14s** a 60 fps (840 quadros, para caber as 600 micro-imagens), 720×1280. **Regeneração ocupa metade do tempo** (~6,9s), com **selos de calendário** por fase (ex.: SEM 1 · limpeza, SEM 3 · colágeno novo, SEM 8 · fibras alinhando, tendão reconstruído) e pausa de leitura nas fronteiras de fase.
- **Recorte pelas costuras reais** de cada folha (detecção de costuras), nunca grade assumida — grade assumida em folha irregular gera morph lateral, defeito já corrigido e proibido.
- **Câmera travada na anatomia** (ruptura e regeneração): mesmo enquadramento, tamanho e posição; movimento só do tecido. Translação global removida; deslocamento horizontal limitado na ruptura. **Sem morph lateral.**
- Um empurrão de câmera por ação cotidiana, não por pose; transição entre ações em crossfade; legenda por etapa e barra de progresso segmentada.
- QA obrigatório nos meios dos intervalos críticos (maior deslocamento) e ao longo das fases, antes de apresentar; decode completo conferido.

**Limites honestos do padrão:** é fluidez de amostragem sobre poses geradas, não animação desenhada quadro a quadro; o teto de qualidade são as poses geradas. Mais intermediárias além de 600 rende cada vez menos — o próximo salto é mais poses geradas nos trechos críticos, não mais interpolação. Narração no padrão da casa e referência curta visível entram na versão de produção, não no teste de estrutura.
