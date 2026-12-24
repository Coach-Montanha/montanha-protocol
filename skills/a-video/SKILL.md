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

### 9. Cinetic — direção de motion e revisão de ritmo (absorvido 2026-12-17)
- **Fonte e auditoria**: método adaptado de `Leonxlnx/cinetic`, skill `cinetic-studio` (MIT), auditada sem instalar nem rodar scripts (sem chamada de rede; subprocess só ffmpeg/ffprobe com whitelist `file,pipe`; sem eval/pickle). Catálogo de sons do repo **fora** — licença por gravação; trilha/SFX só com licença verificada e registrada (artista, licença, URL).
- **Adaptação ao padrão Coach**: o formato de origem (paisagem 1920×1080, filme de lançamento) vira vertical 9:16 Reels, título Anton, legendas Hormozi, voz padrão, capa de 1s no padrão da grade, mix -14 LUFS / abaixo de -1 dBTP, pessoa fotorrealista quando houver pessoa, texto nunca sobre o rosto.
- **Ensaio das palavras**: roteiro cronometrado (~2,5 palavras/s) lido sozinho, sem imagem, antes de renderizar cena. Se só ouvindo não dá pra explicar o vídeo, o roteiro volta. Linha que só anuncia a próxima cena ou repete o que está na tela sai.
- **Um lugar pra ler**: zona fixa de título/legenda, frase nova herdando a posição da anterior no corte, baseline estável enquanto o fundo se move. Frase curta ganha a cena; não apertar duas linhas.
- **Movimento carrega a ideia**: mudança visível específica nos 2 primeiros segundos; ritmo interno por cena (2–3 desenvolvimentos visuais por linha legível, nada de tela parada por 3s); corte seco ou transferência curta (6–18 frames).
- **Efeito com função**: matte que avança revelando o dado, costura abrindo errado × certo, bandas ordenando leitura, mudança de foco pra prova, luz no contato. Efeito sem função explicativa sai; um efeito por trabalho.
- **Referência frame a frame**: estudar referência boa no ritmo normal e quadro a quadro nos trechos-chave (posição da palavra, espaço vazio, movimento de fundo, batida do som); copiar ritmo/estrutura, nunca conteúdo.
- **Revisão dos segundos fracos + export**: marcar o trecho mais fraco contra o mais forte em velocidade real antes de fechar; espera acidental aperta, respiro intencional fica. Conferir o arquivo exportado decodificado (duração, frames, cor, dimensão, áudio, seek), em volume baixo e mono. Prova curta dos segundos difíceis antes do render longo.

### 10. Sound design procedural sincronizado ao frame (absorvido 2026-12-17)
- **Fonte**: Reel @vedd.ai DgUiUkwi-5U — motion graphics gerado em código com trilha composta pelo próprio modelo: 73 sons sintetizados em código, sem sample nem biblioteca, cada um no frame exato do movimento, com cue sheet nomeando cada som ("baque de bola de borracha", "assobio de ar caindo"). Sinal: 2.095 curtidas, 2.137 comentários (maioria isca "SCORE", descartada).
- **Método**: som nasce do código do movimento, não de catálogo. Como a cena já é programática (documentário em código, motion, Minimalista), cada evento visual tem frame conhecido — o som é sintetizado (oscilador/envelope/ruído filtrado via ffmpeg/Python) e disparado nesse frame, com cue sheet cena a cena antes de renderizar.
- **Licença**: resolve o furo da seção 9 — catálogo de sons com licença por gravação fica fora; som procedural próprio não tem licença de terceiro.
- **Regras**: som só onde há movimento/contato (luz no contato também sonoro); onomatopeia continua efeito, nunca falada; trilha sob narração a -14 LUFS sem competir com a voz padrão; conferir no export decodificado frame a frame nos pontos de impacto.
- **Limite honesto**: qualidade de sound designer profissional não se promete; testar no próximo motion/Minimalista e medir retenção.

## 11. Vídeo em código — mini-cenas de 1s (2026-12-18)

Origem: ideia do Coach a partir de Reels de código/Remotion (@buildwithdarius.ai, itsflxkzy Reel Kit). CTA-isca descartado; método absorvido. Protótipo testado: "fazer menos" 35,5s 1080×1920 renderizado em código, zero cota de geração de vídeo.

1. Roteiro aprovado em texto antes de renderizar (protocolo assertivo).
2. Uma cena por frase; imagem-base única por cena — nunca repetir entre cenas (nem espelhada), pessoa não distante demais, texto nunca sobre rosto.
3. Mini-cenas de 1s: a imagem-base deriva em continuidade a cada segundo (zoom progressivo, pan, crop), interpolado suave. Vídeo de 50s = 50 mini-cenas derivadas, não 50 imagens novas — tira o gargalo de produção e a dependência da cota semanal de vídeo.
4. Headline serifada maiúscula branco/dourado alinhada à esquerda + linha dourada; qualidade mínima = carrossel tendinite (Dg52uTNj5LZ); legível já no card, respiros e margens respeitados.
5. Legenda palavra a palavra sincronizada à narração (palavra atual em dourado), voz padrão.
6. Biblioteca de cenas reutilizáveis (gancho, prova/número, virada, CTA): padrões de gancho, ritmo e legenda cinética decodificados de referência, sempre no preset único do Coach.
7. Modo talking head: vídeo gravado entra, corta pausas e legenda palavra a palavra.
8. QA de movimento antes de mostrar/postar: pontuar o movimento, corrigir segundos fracos (fecha com a seção 9/Cinetic), rosto livre, capa 1s no padrão da grade, verificação com comando (duração/resolução).

Limite honesto: render em código não substitui take realista quando o conteúdo pede movimento corporal real; é frente para ideia/hábito/prova e para quando a cota de vídeo estoura.

## 12. Checklist de motion — tirar a "cara de IA" (absorvido 2026-12-18)

- **Fonte**: Reel @victorbianchini.ia (DggPeBNuHo_) — 12 termos de motion design demonstrados. Método parafraseado; CTA de salvar/comentar descartado.
- **Vocabulário de direção** (nomear o efeito certo no pedido/QA, em vez de "deixa mais dinâmico"): easing (acelera e freia como coisa real, nunca velocidade constante), motion blur (borrão que comunica velocidade), pullback (câmera sai do detalhe e revela o todo), parallax (cada camada no seu ritmo = profundidade), match cut (a forma atravessa o corte), track matte (letra vira janela), wipe (uma cena varre a outra), glitch (imagem quebra — uso raro, só com função), mask reveal (palavra sobe de trás da linha), split text (palavra a palavra no ritmo da fala — já é a legenda Hormozi), grain (tira o plástico do digital), glow (mostra onde olhar) e som assinando cada movimento (fecha com a seção 10, sound procedural).
- **Uso no QA de cena**: antes de fechar cena de motion/vídeo em código, passar o checklist — o movimento tem easing ou está robótico? há profundidade (parallax) ou tudo se move junto? a transição tem função (match cut/wipe) ou é enfeite? o som marca o contato? Efeito sem função continua fora (seção 9); o checklist nomeia, não obriga usar todos.
- **Princípio**: estilo próprio é detalhe somado a detalhe — consistência dos mesmos detalhes no preset do Coach, não efeito novo a cada vídeo.

## 13. Vocabulário de restrições de edição de imagem (absorvido 2026-12-18)

- **Fonte**: carrossel @bruno.ia1 (Dgs2mwTjHfj) — "códigos" de atalho pra edição de foto. Registrado como vocabulário de restrição em prompt, **não** como código oficial nem mágico: funciona porque nomeia a restrição com clareza, e é assim que se escreve o pedido.
- **Restrições nomeadas**: preservar rosto idêntico ao trocar cena/fundo; mudar só a pose (rosto, cabelo e roupa intactos); aumentar resolução/detalhe sem reinterpretar; converter foto casual em retrato de estúdio (luz/fundo, pessoa intacta); remover pessoas/objetos do fundo sem tocar no sujeito; mudar só a expressão, todo o resto idêntico.
- **Regra de uso**: toda edição de imagem declara o que muda e o que **não** muda, item a item — uma restrição por pedido quando a identidade importa (rosto do Coach/aluno com consentimento). Se o resultado quebrou a restrição, regenera-se a partir da referência, não se empilha edição sobre edição. Descartado: guia isca de "20 códigos" e a mística do atalho.

## 14. Biblioteca visual licenciada — variar cada vídeo (absorvido 2026-12-22)

- **Fonte**: catálogo auditado em 2026-12-22 (licenças conferidas nas fontes oficiais/repos; nada instalado no escuro), a partir do modelo visual de Reel blueprint de terceiro (@bohenrique.nutri, DhOtRFFTEg6 — pequenos desenhos, linhas, setas e formatos de gráfico). Regra de origem: aprende-se o **modelo** visual, nunca a arte, o conteúdo ou a identidade de outro criador. Catálogo completo com links e prova visual: `workspace/your_files/biblioteca-visual-videos/CATALOGO.md` (Muse) — esta seção é o resumo operacional.
- **Princípio**: identidade fixa (preset do Coach), elemento variável. Cada vídeo traz alguma novidade visual — ícone, seta, gráfico, anotação ou transição diferentes do vídeo anterior do mesmo formato — sem virar efeito sem função (seções 9 e 12 continuam valendo). Custo de cota zero: tudo renderiza em código (SVG/PIL/HTML/ffmpeg).

| Recurso | Licença | Uso |
|---|---|---|
| Rough.js / Rough Notation / perfect-freehand | MIT | Traço de esboço, anotação animada (sublinhar, circular, riscar), sublinhado com pressão de caneta; seed nova = desenho novo, mesma identidade |
| Lucide | ISC (parte Feather sob MIT; manter aviso) | 2.000+ ícones de contorno em SVG, cor livre — os pequenos desenhos por conceito |
| Tabler Icons / Phosphor / Heroicons | MIT | Cobertura maior, pesos como ênfase (fino = fundo, bold/duotone = destaque), selo sólido |
| Apache ECharts | Apache-2.0 | Maior catálogo de gráficos animados (barras, medidor, funil, linha) |
| Chart.js | MIT | Gráfico padrão rápido em canvas |
| D3 / Observable Plot | ISC | Gráfico sob medida (pirâmide de evidência, curva de progresso) |
| LeaderLine + SVG stroke-dashoffset próprio | MIT / próprio | Seta curva/tracejada ligando causa → efeito, linha que se desenha no ritmo da narração |
| Noto Emoji | SVG Apache-2.0, fonte OFL 1.1 | Emoji colorido/contorno para pop-up de demonstração e Stories, sem crédito visível |
| Fluent Emoji | MIT | Emoji 3D/flat moderno |
| GSAP | Grátis inclusive comercial (licença Webflow); **não é open source** e proíbe embutir em ferramenta visual sem código concorrente | Timeline precisa, SplitText/DrawSVG/MorphSVG, sincronia palavra a palavra; registrar a condição |
| Player Lottie (dotLottie) | MIT | Tocar animação vetorial leve; o **arquivo** Lottie tem licença por item — só com licença conferida e registrada |
| Fontes Caveat, Patrick Hand, Kalam, Architects Daughter, Excalifont, JetBrains/IBM Plex Mono | SIL OFL 1.1 (usar/embutir livre, não vender a fonte sozinha, manter aviso; a antiga Virgil não é OFL) | Anotação manuscrita, letra de quadro branco, cota/coordenada técnica de blueprint |
| Hero Patterns | CC BY 4.0 — crédito obrigatório | Padrão SVG repetível (quadriculado, topografia, pontos) |
| Pattern.css | MIT | Padrão só em CSS |
| ambientCG / Poly Haven | CC0 | Textura de papel/pedra sem crédito |
| Grade blueprint, grão e pop-up próprios | próprio | Grade fina/grossa, marcas de cota, grão de filme/papel via PIL/numpy, pop-up 2–3s — zero licença |

- **Rotação por formato** (escolher variação diferente da do vídeo anterior; detalhe no catálogo): blueprint — grade com cota, ícone circulado à mão, barra hachurada com anotação, pop-up variando o canto, tendência tracejada com selo; whiteboard — sublinhado sincronizado à palavra, caixa desenhada no número-chave, seta de esboço causa → efeito, emoji de contorno ao lado do texto, risco no mito e círculo na verdade; infográfico escuro dourado — ícone duotone dourado, medidor semicircular, linha dourada que se desenha, contador subindo, grão sutil; carrossel — selo sólido na lâmina de prova, mini-gráfico de comparação, seta de arrastar variando estilo, anotação manuscrita (nunca sobre rosto), padrão discreto atrás do texto com crédito quando exigido.
- **Descartados com motivo**: emoji da Apple (proprietário, sem reuso comercial); OpenMoji sem crédito/share-alike (CC BY-SA 4.0 — só com crédito visível e compartilhamento igual; Twemoji idem, CC BY); arquivo Lottie sem licença por arquivo registrada e Lottie premium; bibliotecas da comunidade Excalidraw sem licença por item (o código do Excalidraw é MIT, a biblioteca não necessariamente); Font Awesome Pro e Highcharts comercial (pagos); Subtle Patterns (licença ambígua); arte de criador terceiro, incluindo a do Reel de referência; scraping e download em massa de catálogo.
- **Handcraft descartado pelo Coach em 2026-12-22**: biblioteca de animações de mão (kevintngo/handcraft, MIT) auditada para o whiteboard e reprovada — mão robótica de porcelana, animação de caneta sem escrita de letras e movimento completo fora do arquivo público. Não adotar como solução de mão; o gargalo continua sendo modelo de mão humana com rig.

## 15. Ferramentas de animação em código candidatas e retenção com dado real (absorvido 2026-12-22)

- **Fontes**: Reel @fabianocarvalhojr (lista de ferramentas de animação de código aberto) e Reel @anarocini (skill de terceiro para YouTube). Método parafraseado e adaptado; CTA-isca, curso e instalação no escuro descartados. Licenças conferidas nas fontes oficiais em 2026-12-22. Numeração §15 para não colidir com a §14 da biblioteca visual, que está em PR aberto.
- **Manim — candidato aprovado para teste** (ManimCommunity/manim, **MIT**): anima gráfico, número e curva em Python com precisão de vídeo explicativo. Uso nosso: comparativo com contador subindo, curva de progresso, eixo que se desenha — onde o desenho manual perde precisão. Entra como camada de dado dentro do vídeo em código existente, não como substituto do pipeline. Auditar dependências e testar em cena curta antes de adotar em produção; personagens/ativos de terceiros (ex.: "Pi creatures" do 3Blue1Brown) não são cobertos pela licença do código e ficam fora.
- **Motion Canvas — alternativa a conhecer** (motion-canvas/motion-canvas, **MIT**): linha do tempo de animação por código em TypeScript, com editor de prévia. Concorrente direto do Remotion que já usamos; vantagem potencial é a licença MIT plena. **Não trocar o Remotion sem teste comparativo** na mesma cena (tempo de produção, sincronia palavra a palavra, render headless). Registrar manutenção mais lenta nas releases ao avaliar.
- **FreeMoCap — fluxo ativo candidato, já de agora** (freemocap/freemocap, **AGPL-3.0**; decisão do Coach em 2026-12-22): captura de movimento corporal por webcam/vídeo comum, sem marcador. Fluxo: o Coach envia vídeo dele executando o movimento → captura vira esqueleto animado didático, sem cota de geração — peça que conversa com o movimento articulado em código. Antes do primeiro uso: auditoria de licença/instalação e teste com um vídeo curto dele, conferindo qualidade da captura. Cautela de licença: AGPL é copyleft forte; usar como ferramenta externa gerando dado nosso é o caminho seguro, embutir código dele em produto fechado não é. Nada instalado por esta absorção.
- **Descartado com motivo** para o nosso fluxo: OpenToonz, Synfig e Pencil2D (estúdio de animação quadro a quadro, outro ofício), Natron (composição de efeitos visuais de cinema), Friction (motion vetorial manual, redundante com o vídeo em código), Effekseer (efeitos de jogo prontos) e Theatre.js (animação dentro de site). Pesados ou fora do problema que temos.
- **Princípio: análise de retenção com dado real**. Onde a pessoa para de assistir decide o ajuste de roteiro — gancho, meio e fechamento se corrigem pelo gráfico de retenção, não por chute. Já praticado no Instagram quando os números são trazidos e vale também para o canal de YouTube do Coach, **"Comunidade do Montanha"**; fica registrado como princípio permanente de revisão pós-publicação nos dois canais.
- **Skill de terceiro para YouTube: não instalar sem auditoria**. O Coach tem canal ("Comunidade do Montanha"), mas skill pronta de terceiro só entra após auditoria de código/licença, como qualquer pacote — o princípio de retenção se aplica com os dados do canal dele, sem depender da skill.

## 16. Parâmetros de animação padrão — easing, stagger, blur e som (absorvido 2026-12-23)

- **Fonte**: Reel @gabeberaldo (DhQ-qocAktS), lido em 2026-12-23 — direção criativa com animação em código. Método parafraseado e adaptado ao preset do Coach; texto, arte e identidade do criador não são copiados. Esta seção fixa os **números** do movimento que a §12 só nomeava (easing, motion blur) e fecha com a §9 (Cinetic), a §10 (sound design procedural) e a §14 (biblioteca visual licenciada).
- **Easing padrão de entrada**: `cubic-bezier(0.22, 1, 0.36, 1)` em **0,5s** para todo elemento que entra (título, número, ícone, seta, pop-up). É a curva "sai rápido, pousa macio": velocidade constante continua proibida (§12). Saída usa a mesma curva invertida ou fade curto; nunca entrada e saída com curvas diferentes na mesma cena sem função.
- **Stagger de 0,1s**: elementos da mesma cena entram um a um com **0,1s** entre eles, na ordem da leitura e da narração — nunca todos de uma vez. Em legenda palavra a palavra, o stagger não atrasa a palavra falada: a palavra atual entra no tempo da fala (§11, item 5) e o stagger vale para os elementos visuais ao redor dela.
- **Motion blur só no que passa rápido**: borrão de movimento apenas em elemento veloz (varredura, pop-up que cruza a tela, número que sobe rápido). Elemento parado, lento ou texto de leitura nunca leva blur — blur em texto quebra a legibilidade no card, que é critério de qualidade (§11, item 4).
- **Som só de biblioteca própria licenciada**: efeito sonoro entra apenas de acervo próprio ou com licença registrada que cubra o uso (§14); **sem o som certo, a cena fica sem som** — nunca som de catálogo com licença por gravação, nunca áudio de terceiro sem licença conferida. O sound design procedural da §10 continua sendo a fonte padrão; biblioteca externa só soma com licença registrada, como o arquivo Lottie da §14.
- **Fontes**: preferência por fontes livres do Google Fonts com licença conferida — Bebas Neue, Inter, Space Grotesk, Playfair Display e Montserrat são gratuitas também para uso comercial (conferir a licença de cada uma ao adotar, como na tabela da §14). **Alerta**: fonte paga para uso comercial (ex.: PP Mori) não entra em vídeo, capa ou carrossel do Coach sem licença comprada e registrada — na dúvida, troca-se pela equivalente livre.
- **Aplicação por formato**: blueprint e infográfico em código — gráfico, contador e anotação entram com o easing padrão e stagger de 0,1s, blur só na varredura; whiteboard — sublinhado e círculo seguem o mesmo easing no ritmo da fala, sem blur sobre a escrita; SVideo e motion de texto — palavra e número-chave com a curva padrão, som só do acervo próprio/procedural.
- **QA**: cena fechada confere os quatro números — entrada em 0,5s com a curva padrão, stagger de 0,1s, blur só no rápido, som licenciado ou silêncio. Desvio só com função declarada (ex.: gancho mais rápido que 0,5s para segurar os 3 primeiros segundos), registrado na revisão de ritmo da §9.

## 17. Formatos oficiais de SVideo e referências de animação em código (absorvido 2026-12-23)

Fonte: carrossel @davision.eth (8 skills gratuitas do Claude), auditoria
somente leitura dos repos reais, método parafraseado sem copiar texto, arte,
elenco ou nome de sistema alheio. Ordem do Coach: oficializar apenas 2–4
formatos de produção de SVideo; todo o resto é referência, não formato.
Candidatos a oficializar (escolha final dele, não fechar por ele):

1. **Blueprint com pop-up** (regra aprovada 2026-12-21): grade, linha/seta,
   pop-up de demonstração 2–3 s com borda visível. Mecanismo e comparativo.
2. **Dossiê Montanha** (documentário em código) e **Quadro de Evidências**
   (cinema de evidências): colagem, mapa, foto licenciada, quadro com fios,
   câmera contínua, fato com fonte aprovado antes de desenhar. (Oficiais
   desde 2026-12-23, ver fechamento desta seção.)
3. **Whiteboard pessoa realista**: nunca palitinho, nunca texto sobre rosto,
   só com nota dez dele; gargalo é mão humana com rig.
4. **Movimento articulado/esqueleto (FreeMoCap)**: vídeo dele vira captura
   didática sem cota; técnica de exercício.

Referência apenas (variação ocasional declarada, nunca padrão): pixel art
(xikhar/pixelcore, MIT, luz calculada não pintada), PS2 em código
(artemnovitckii `/ps2`, MIT; a sitcom PS2 do carrossel é sem licença e gasta
crédito de imagem/vídeo — não é cota zero), palitinho (rig/timing; nilbuild/
stick-scene é landing page, não Reel narrado), cinema 3D no navegador
(michaelheina/threejs-cinematic-skill-for-agents, MIT, GPU/render pesado no
Antigravity), templates cinematográficos de site (Motionsites-AI, licença
mista e biblioteca paga — só receitas/QA), explainer histórico em colagem
(case-file-story sem licença: só método geral, nunca copiar kit/cenas).
Descartado: limpador de bloatware Android (fora de escopo, aparelho real).

Repos MIT auditados: artemnovitckii/claude-animation-skills (~15 estilos,
spec JSON → template → HyperFrames), charlie947/motion-graphics-skills
(vox-explainer; fato antes do desenho, gancho em 3 s, QA de frame do meio),
Moh4696/cinematic-skill (Python+Skia, câmera sobre evidências, crédito de
foto registrado; `curl | bash` proibido sem ler). Método comum absorvido:
spec por cena sincronizada à narração, render determinístico, consistência
por ficha, licença registrada por asset, QA com folha de contato e área
segura. Instalador de terceiro nunca no escuro; render pesado/GPU/voz local
no Antigravity com prompt em arquivo. Skill local satélite:
`montanha_estilos_animacao_codigo`.

**Adendo 2026-12-23 (2ª leva, carrossel @gut1n; CTA "T31" por DM é isca,
descartado declarado).** Auditoria somente leitura, nada instalado:
lemomo-ai/lemo-opuscar (99 estilos) — código MIT, guias CC BY-NC 4.0 com
permissão adicional só para fazer o próprio filme (comercial incluído),
sem republicar guias adaptados; referência de catálogo/ficha de estilo,
30–60 min e muitos tokens por filme, 3 estilos gastam gerador de imagem.
ManimCommunity/manim (MIT) — ferramenta candidata do blueprint/
documentário para gráfico/transformação precisa, cota zero.
patch-gg/pixelfx (MIT, fonte da galeria fora do MIT) — referência pixel;
absorve timing antecipação → congelamento no contato → recuperação e
frame determinístico com seed. librosa (ISC) — absorver detecção de
batida/onset para sincronizar corte e entrada à BGM licenciada (conferir
Python ≥3.13 da branch principal). Vincentwei1021/video-shotcraft
(Apache-2.0; Remotion com licença própria, SFX/BGM com licença por
arquivo) — referência de receita por plano e curva de energia, não
formato oficial. ahujasid/mcp-for-blender (GPL-3.0-or-later, Python
arbitrário no Blender vivo, telemetria e integrações pagas) e
pmndrs/react-three-rapier (MIT, física WASM) — só Antigravity/notebook,
cena 3D/física ocasional, nunca formato oficial nem dado de aluno.
Detalhe na skill local `montanha_estilos_animacao_codigo`.

**Formatos oficiais aprovados pelo Coach em 2026-12-23** (viu os exemplos
de 30 s de cada estilo e aprovou dois, "muito bons"; nomes oficiais dele,
sem "Vox" e sem "Ecossistema Montanha"):

1. **Dossiê Montanha** (documentário em código) — porquê: colagem editorial
   com câmera contínua sobre um mundo único carrega fato com fonte sem
   virar slide. Função editorial: estudo, história e autoridade — o que a
   evidência diz e por que importa, com mapa, foto licenciada, cartões e
   contador, fato aprovado antes de desenhar.
2. **Quadro de Evidências** (cinema de evidências) — porquê: quadro com
   fios ligando cartões e dolly/pan com parallax mostra a investigação se
   montando peça a peça. Função editorial: montar o caso diante do aluno —
   evidências que se conectam até a conclusão dele, contador de evidências.

3. **Infográfico dourado** (modelo 1) e **infográfico claro** (modelo 2) —
   efetivados por ele em 2026-12-23 ("ótimos também, efetive eles"): peças/
   barras que se constroem com contador acumulado; dourado × claro é escolha
   de identidade/legibilidade, não de conteúdo.
4. **Artigo em código** — efetivado por ele em 2026-12-23: tudo que é dito
   aparece palavra a palavra em sincronia com a narração, diagrama por ideia,
   referência resumida na tela (autores, título, ano, sem DOI).

**Motor principal de movimento: FreeMoCap (decisão de 2026-12-23).** Pessoa
em treinamento não é renderizada nem gerada; todo movimento humano de
exercício vem da captura do vídeo real do Coach (esqueleto, ângulos e
trajetória didáticos, sem cota). Nenhum formato oficial depende de gerar
pessoa se movimentando. Ângulo 2D é leitura do movimento, não medida clínica.

Blueprint com pop-up e whiteboard pessoa realista estão em **melhoria focada**
por ordem dele em 2026-12-23 ("focar em melhorar ambos para produzir
qualidade"), com provas v2 de 30 s — ainda não efetivados; whiteboard só com
nota dez dele, gargalo segue mão humana realista com rig. Pixel art, PS2,
palitinho e site cinematográfico ficam arquivados como referência para
necessidade futura: referência, não formato oficial; uso só com decisão
declarada do Coach; palitinho nunca no whiteboard.

**Atualização 2026-12-24 — blueprint v2 e whiteboard v2 salvos para uso
futuro** (ordem do Coach: não produzir v3 agora; retomar só quando ele
chamar). Composição mista aprovada em princípio: o blueprint recebe como
camadas sobre a prancha vídeo real, foto, imagem sem fundo, gráfico e
SVideo do FreeMoCap (pop-up pode ser a execução real com cota/seta por
cima; recorte sem fundo pede fundo limpo na gravação); o whiteboard tem a
mão só escrevendo os textos e apresentando/circulando/sublinhando as peças
(imagem sem fundo, gráfico, FreeMoCap), sem desenhar corpo — gargalo
restante é a mão humana com rig, sincronia mão × peça quadro a quadro,
nunca palitinho, só com nota dez dele. Provas v2 de 30 s arquivadas no
Muse em `workspace/your_files/blueprint-whiteboard-v2/`.
**Atualização 2026-12-24 — documentários clay/papercut/vox-suite/docuframe**
(carrossel @gut1n; CTA "S45" descartado). Auditoria somente leitura, todos
MIT, nenhum instalador rodado: clay-doc (massinha em código no Blender,
cota de geração zero, render local pesado e voz opcional paga — referência/
Antigravity); papercut (colagem de papel rasgado com foto de arquivo em
domínio público/CC0 com crédito, recorte + halftone, voz local, cota zero
— absorver o método, reforça o Dossiê Montanha); vox-style-suite (mapa
antigo, mural de jornal, mesa quente em Remotion, mas imagem realista de
gerador — gasta cota, referência de visual reproduzida em código);
docuframe (tudo desenhado por código a partir de dados, estilo como pacote
de dados, manifesto de fontes/licenças, re-render determinístico — absorver
o método). Método que fica: fato com fonte antes do roteiro, foto licenciada
com crédito registrado, manchete em tiras palavra a palavra, estilo como
dado versionado, manifesto por peça. Exemplos de 30 s dos visuais novos
(massinha, papel rasgado, mural de jornal, tipográfico de dados) para
filtragem do Coach; nenhum vira formato oficial sem decisão dele, fusão só
depois da filtragem.
