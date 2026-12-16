---
name: a-documentario-codigo
description: Documentário e vídeo explicativo em código, sem gerar cada quadro em IA de vídeo. Roteiro vira cenas programáticas (contagem animada, gráficos, linhas do tempo, mapas, comparativos, foto com zoom), narração por TTS, render local/nuvem. Para estudo científico, história, números e comparativos no nicho do Coach.
---

# A-Documentário em Código — vídeo sem crédito de IA

Método aprendido de um Reel de referência enviado pelo Coach em 2026-12-12 (@nikolassasso: "documentário inteiro sem pagar um crédito de vídeo") e validado em teste real em 2026-12-15 (mini-doc de 64s sobre Park et al. 2026, gordura x músculo e fígado: contagem de 64.923 pessoas, gráfico de barras, comparativo mesmo peso/riscos diferentes).

## Princípio

A IA **não gera cada quadro** em vídeo — isso é caro, lento e sai cheio de defeito. Ela escreve o roteiro e transforma cada cena em **código**: mapas, linhas do tempo, gráficos, contagens, comparativos e fotos de arquivo com zoom. A narração sai por TTS. O vídeo é renderizado na máquina (nuvem ou notebook), sem marca d'água e sem custo de crédito de vídeo.

## Quando usar / quando não usar

**Usar:** estudo científico com números, história/linha do tempo, comparativo antes x depois, gráfico de progressão, mapa, ranking, "documentário de 1 minuto" sobre um tema do nicho.

**Não usar como substituto de:** pessoa executando movimento realista (agachamento, kettlebell, Pilates). Código não inventa corpo se mexendo bem — isso continua sendo imagem realista animada (skill a-video). Os dois formatos podem se combinar no mesmo vídeo: cena em código para o dado, clipe realista para o movimento.

**Relação com as master skills:** skill separada, satélite do hub **a-video** (produção de vídeo) e aliada de **a-conteudo** (roteiro/CTA) e **a-coach-montanha** (ciência em linguagem simples). Whiteboard (a-whiteboard) é o formato desenhado à mão; documentário em código é o formato gráfico/dados. Não saturar nenhum dos dois em dias seguidos.

## Anatomia (estrutura)

1. **Gancho com número (0–3 s):** o dado mais forte em contagem animada ou número gigante. Ex.: contador subindo até "64.923 PESSOAS".
2. **Pergunta/tese:** uma pergunta simples que o vídeo responde. Sem marcação de cenas numeradas em tela — a retenção vem do dado e da narração, não de contador de cena.
3. **Blocos de prova em código**, um por cena, cada um com um elemento visual programático:
   - **Contagem animada** (count-up com easing) para tamanho de estudo/população.
   - **Gráfico de barras crescendo** para comparar associações/efeitos — barra do achado principal em cor de destaque, demais em cinza.
   - **Comparativo lado a lado** (dois cartões, mesmo peso/riscos diferentes; antes x depois).
   - **Linha do tempo** com pontos acendendo em sequência.
   - **Mapa** com câmera descendo até a cidade/região (quando o tema pede).
   - **Foto de arquivo com zoom lento** (Ken Burns) atrás de camada cinza translúcida.
4. **Tradução prática:** depois do dado, a frase que um leigo entende ("não é só o peso na balança").
5. **Fechamento + CTA viral:** resumo em uma frase ("perder gordura e construir músculo ao mesmo tempo") + mandar para alguém / pergunta que puxa comentário.

## Linguagem visual

- Vertical 9:16, 1080×1920, 30 fps. Fundo escuro com grade sutil (ar de documentário/dados).
- Título/dado em Anton; frase de impacto pode usar a serifada do perfil (Playfair) para amarrar com o design do feed.
- Dourado do Coach `#C9A86A` para destaque positivo/estrutura; amarelo para número-chave; vermelho para risco/alerta; verde para proteção/ganho; cinza para o que é secundário.
- Legenda inferior estilo Hormozi: linha curta em Anton sobre placa preta, palavra-chave em amarelo, sincronizada com a narração.
- Respeitar margens de segurança do Reels (topo: perfil; base: legenda e botões; direita: curtir/comentar).
- Animação com easing (ease-out cúbico), elemento entra em ~60–70% da cena e **fica** na tela até o fim da cena — dado que some não fixa.

## Produção (passo a passo)

1. **Verificar a fonte antes** (regra do Coach: nada de fake news). Estudo: conferir autores/título/ano no PubMed; referência resumida na legenda, sem DOI; declarar limitação (ex.: transversal = associação, não causa).
2. **Roteiro por cena:** 1 ideia por cena, ~10–13 s de narração por cena (teste validado: 5 cenas, 64s). Linguagem simples, prática, voz do Coach.
3. **Narração:** voz padrão dos Reels, uma chamada de TTS por cena (sincronia por cena, offsets = início da cena + 0,15 s).
4. **Cenas em código:** renderizar frames programaticamente (PIL/ffmpeg na nuvem; Remotion/React no notebook via Antigravity — mesma anatomia, componentes `<Grafico>`, `<LinhaDoTempo>`, `<Contagem>`). Pipe de frames crus para ffmpeg, libx264, crf 19.
5. **Mux e mixagem:** narrações com `adelay` por cena + `amix`, trilha dramática baixa sob a narração (clima de documentário, sem competir com a voz) e mixagem final normalizada a **-14 LUFS** (padrão de loudness de YouTube/Instagram) — medir com `loudnorm` e conferir o resultado antes de entregar.
6. **Capa de 1 s** no design do perfil (serifada branca/dourada, linha dourada) quando for Reels.
7. **Apresentar completo e pedir autorização** antes de postar (regra permanente). Postou no Instagram, alimenta o Threads em conjunto.

## Vídeo longo: estrutura em atos

Acima de ~3 minutos, trocar a sequência plana de cenas por **atos** com título em tela (ex.: "ATO I — A DESCOBERTA", "ATO II — O CONFLITO", "ATO III — A VIRADA"): cada ato abre com cartão de título curto, agrupa 3–6 cenas programáticas e fecha com uma pergunta que puxa o ato seguinte. É a estrutura que segura retenção em documentário de 10+ minutos; em vídeo curto (até ~90 s), atos não cabem — fica a anatomia de cenas acima, sem numeração em tela.

## Limites honestos

- Gráfico, contagem, linha do tempo, mapa e texto animado saem perfeitos em código; movimento corporal realista, não.
- Render programático é determinístico: mesmo roteiro, mesmo vídeo. Correção é editar a cena e re-renderizar — sem refazer o vídeo inteiro.
- Número em tela tem que ser o número da fonte. Barra proporcional ao dado real ou rotulada como ilustrativa; nunca inventar precisão que o estudo não tem.
