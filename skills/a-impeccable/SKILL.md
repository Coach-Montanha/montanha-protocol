---
name: a-impeccable
description: Hub Mestre de UI/UX, Design Systems, Eliminacao de Slop de IA (Unslop Anything), Fisica de Molas a 60 FPS e Mobile HIG Apple com motor @eco integrado.
---

# ✨ `/a-impeccable` — Hub Mestre de UI/UX Craftsmanship & Anti-Slop de IA

O **`/a-impeccable`** é a autoridade máxima em design de interface, engenharia de microinterações e acabamento refinado de software frontend no Ecossistema Montanha.
Funde oficialmente **23 skills satélites**: `impeccable`, `unslop` (Unslop Anything), `taste-skill`, `stageshow`, `astryx`, `ui-ux-pro-max`, `apple-design`, `apple-bento-grid`, `mobile-app-ui-design`, `mobile-ux-engine`, `emil-design-eng`, `react-bits` (+ `uiverse-io/galaxy`), `daisyui` (`v5.8.3`, MIT — Tailwind puro para painéis internos), `steacode-ui`, `midday-financial-ui`, `ux-laws-design`, `web-design-guidelines`, `front-end-checklist`, `figma-mcp`, `modern-web-guidance`, `visual-style`, `img2threejs`, `openseo-audit`.

---

## ⚡ Motor `@eco` & Diretrizes Mobile Inegociáveis
- **Regra Anti-Zoom do iOS Safari**: Todo `<input>`, `<select>` e `<textarea>` deve ter `font-size: 16px` no mínimo (ou `text-base`), impedindo o zoom injeção indesejado no iPhone.
- **Área Mínima de Toque (Hit Targets)**: Botões e elementos interativos devem ter $\ge 44 \times 44$px no geral, e $\ge 56 \times 56$px em interfaces de treino, cronômetros e contagem de séries para permitir clique fácil com mãos suadas.

---

## 🧬 Protocolos & Padrões Fundidos

### 1. Auditoria Unslop Anything & Hallmark Floor (`unslop`, `hallmark`)
Elimina sumariamente qualquer vestígio de estética "vibecoded" genérica de IA:
1. *Superfície e Cores*: Tokens obrigatórios em `:root`; antes de criar nova tela, varrer o repositório e contar cores existentes para manter identidade única (nunca inventar um cinza novo); aplicar regra 60-30-10 (60% neutro, 30% suporte escuro, 10% cor de destaque reservada exclusivamente ao CTA principal, selo de vagas e elementos que pedem ação).
   - *Data Tables Limpas*: Agrupar ações secundárias em menus contextuais para evitar poluição visual em tabelas densas.
2. *Bordas & Glows*: Substitui brilhos artificiais e card dentro de card por bordas sutis de 1px (`border-white/[0.08]`) e sombras suaves multicamadas.
3. *CSS & Layout Floor (`hallmark`)*:
   - Proibido `transition: all` e animar `width`, `height`, `top` ou `left` (use `transform`/`opacity`).
   - `overflow-x: clip` em `html` e `body` (nunca `hidden` nem `100vw`); `:focus-visible` imediato e `prefers-reduced-motion: reduce` em toda animação.
   - Hero (headline + 1 frase + CTA) visível em `1280×800` sem scroll; container travado em `1920px`; nunca uma palavra em itálico dentro de título romano.
4. *Microcopy Anti-Clichê (`unslop-ui`)*:
   - Elimina eyebrows em caixa alta/small-caps, tags tipo `INTRODUCING...`, numerações falsas `01 //`, métricas/depoimentos inventados e status dots decorativos.
   - Remove "botsplaining" (*"clique no botão acima para..."*) e subtítulos redundantes.
5. *Iconografia Limpa*: Substitui emojis usados como ícones de botões por SVGs consistentes (`lucide-react` ou `@tabler/icons`).
6. *Tipografia Refinada*: Números tabulares monoespaçados (`tabular-nums`) para dados e métricas; Inter/SF Pro para leitura.

### 2. Física de Molas a 60 FPS (`emil-design-eng`, `stageshow`)
- Microinterações baseadas em molas naturais (`damping: 25`, `stiffness: 300`) em vez de transições lineares duras ou curvas cúbicas artificiais.
- Efeito Liquid Glass e Glow Halo dinâmico acelerado por GPU (`will-change: transform`, `backdrop-blur`).

### 3. Apple Bento Grid & HIG Apple (`apple-design`, `apple-bento-grid`)
- Cantos contínuos (squircle) via `rounded-2xl` ou `rounded-3xl`.
- Contenção visual rígida, hierarquia tipográfica precisa e separação clara entre áreas de toque e áreas de leitura.
- **Open Graph Obrigatório (WhatsApp/Social):** Toda página/landing inclui `<meta property="og:title">`, `<meta property="og:description">` e `<meta property="og:image">` (`1200×630 px`) para nunca chegar "vazia" em prévias.

### 4. Plataforma Web Moderna, Figma, 3D & SEO Técnico (`modern-web-guidance`, `figma-mcp`, `visual-style`, `img2threejs`, `openseo-audit`)
- **Modern Web Guidance**: Priorizar APIs nativas modernas (View Transitions, Popover API, CSS Subgrid, Container Queries, CSS Nesting) em vez de polyfills/JS legado.
- **Figma & Design Tokens Portáteis**: Extrair tokens e componentes fiéis via `figma-mcp` e consolidar sistemas visuais portáteis (`visual-style.md`).
- **Assets 3D & Auditoria SEO Local**: Converter logos/imagens em componentes Three.js leves (`img2threejs`) e rodar auditoria local de SEO, Core Web Vitals e OpenGraph via `openseo-audit`.

### 5. Arquitetura de Dois Modos — Vender e Reter (absorvido em 2026-12-21)
Fonte avaliada: demonstração de site de academia gerado por prompt (@sergey_glov). Absorvido só o modelo, adaptado; nome, texto, paleta e sistema do autor fora.
- **Dois modos na mesma tela**: modo que vende (vitrine cinematográfica da oferta) e modo que retém (área do aluno com medidas, registro de treino e gráficos de progresso). Aplicação: pacote 2027 — página de venda do personal/coaching e acompanhamento do aluno na mesma experiência, com a identidade do Coach (dourado como acento, regra 60-30-10), não a paleta da fonte.
- **Camada visual de demonstração**: avatar/animação de movimento e músculo em destaque como recurso da página de venda para mostrar o que se treina — sempre sem números inventados, métricas ou depoimentos de demonstração apresentados como prova (reforça o item 4 da seção 1).
- **Limite declarado — prompt gera a casca, não o produto**: site gerado por prompt entrega direção de arte e componentes; dados reais, login, persistência e segurança de dados de saúde são engenharia à parte, com autenticação, banco e proteção próprios. Demonstração com dados fictícios nunca é vendida como funcionalidade pronta.
- Descartados: prompt como produto, CTA para canal externo como modelo de negócio e dados de demonstração como prova de resultado.

### 6. Fluxo de Referência Primeiro e Fontes de Referência (absorvido em 2026-12-23)
Fonte avaliada: lista de 5 sites de design (SceneAI, land-book, 60fps.design, recent.design, landdding). Absorvido o fluxo e as fontes aprovadas, adaptado; nenhum desenho, texto ou asset de terceiro entra.
- **Referência antes de construir**: nenhuma página, tela ou microinteração nova nasce do zero nem de prompt genérico. Primeiro buscar referência real do padrão pretendido, entregar a referência ao agente junto do pedido e só então construir.
- **Copiar o padrão, nunca o desenho**: o que se transfere é estrutura de layout, hierarquia, gesto e ritmo de movimento — não paleta, tipografia, texto, imagem ou composição reconhecível da fonte. Identidade é sempre a do Coach (tokens, 60-30-10, dourado como acento).
- **Construir, comparar, refinar**: entrega comparada lado a lado com a referência no que importa (estrutura e movimento, não aparência); diferença de padrão se corrige, diferença de identidade se mantém. Liga ao método dele: molde provado, enriquecer dentro dele, nunca mesclar estilos nem apresentar opção nova como mistura de referências.
- **Fonte aprovada — 60fps.design (microinteração de aplicativo)**: gravações de gesto dos melhores aplicativos, filtradas pelo gesto (folha que sobe, cartão que expande, botão que responde). Uso: estudar o gesto, medir tempo e curva e reproduzir com identidade própria no Studio e nos vídeos, respeitando os parâmetros de movimento já registrados. Navegação gratuita basta; parte paga não se usa. Nunca baixar nem reusar gravação alheia como asset.
- **Fonte aprovada — land-book.com (página de venda)**: galeria com filtros por setor, estilo e cor. Uso: referência de estrutura antes de construir página de venda (ex.: Revista Montanha quando chegar a hora) — o que entra acima da dobra, ordem das seções, onde fica a prova. Referência de estrutura, nunca cópia de página.
- **Descartados com motivo**: SceneAI — biblioteca paga de prompt pronto (US$ 49/mês ou US$ 199 vitalício na avaliação); prompt pronto entrega a página genérica igual para todos, e a biblioteca do Coach são as próprias skills. landdding — redundante com o land-book; uma galeria de página de venda basta. recent.design — só referência ocasional de direção visual, sem entrar no fluxo padrão.
