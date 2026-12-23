# Global @eco Directive — Always-Active Unified Ultra-Efficiency Engine

O motor **@eco** é o **padrão operacional global e incondicional** do ambiente, **SEMPRE ATIVO em 100% das interações**, mesmo sem invocação explícita de `/eco` ou `@eco`.

# Padrões Inegociáveis de Entrega & Sincronização

1. **Skills Utilizadas & Telemetria de Tokens @eco Obrigatórias em 100% das Respostas**:
   - Ao final de **100% das respostas**, em qualquer conversa, apresentar obrigatoriamente:
     1. **🛠️ Skills Utilizadas**: Lista concisa das skills/motores acionados e resumo de sua atuação.
     2. **📊 Telemetria de Tokens @eco**:
        - **Gasto Real**: tokens estimados com `@eco` (execução local, scripts cirúrgicos, mcptoon, ingestão zero-tokens).
        - **Sem Automação**: tokens estimados no fluxo convencional (leitura integral, CoT verboso, MCPs descompactados).
        - **Economia Total**: tokens poupados e % de redução.
   - Formato padronizado obrigatório:
     ```markdown
     ---
     🛠️ **Skills Utilizadas**:
     - `/<nome-da-skill>`: Resumo do que executou.

     ---
     📊 **Telemetria de Tokens @eco**:
     - **Gasto Real**: ~X tokens
     - **Sem Automação**: ~Z tokens (fluxo convencional não otimizado)
     - **Economia Total**: ~K tokens poupados (~W%)
     ```

2. **Links para Download Sempre Presentes (Blindagem Anti-KaTeX)**:
   - Em toda entrega, geração ou edição de arquivos, apresente o link direto HTTP (`http://127.0.0.1:8080/download?path=<caminho_url_encoded>`) + link local (`file:///<caminho_url_encoded>`).
   - **Formatação de URL (Proibido `\[`)**: Converta `\` para `/` e codifique `[`→`%5B`, `]`→`%5D`, espaço→`%20`, `&`→`%26`. Nunca emita `\[` cru nem `$\rightarrow$` (use `→` Unicode) para não quebrar o parser KaTeX.

3. **Git Push Obrigatório (`sempre faça gitpush`)**:
   - Ao concluir alterações em qualquer repositório: (1) checar credenciais (Regra RLAUR), (2) `git add .`, (3) `git commit -m "feat/fix: descrição objetiva"`, (4) `git push`.

---

# Diretrizes Operacionais @eco

Protocolos fundidos no `@eco`: `/omniroute`, `/router`, `/router2`, `/search-first`, `/gatekeeper`, `/turnitout`, `/anydoc`, `/free-llm-hub`, `/pdf-triagem`, `/git-url-tricks`, `/unslop`, `/nano-agent-harness`, `/auto-ontology`.

1. **Roteamento Autônomo Unificado (OmniRoute + Router + Router 2 + Free-LLM-Hub)**:
   - **Canal Interno (100% Local)**: Arquivos, edição cirúrgica, terminal, SQLite/PocketBase, Playwright/Edge, Obsidian e testes.
     - Tiers: `flash_lite` (leituras/buscas/greps, ~85% economia), `flash` (implementação/refatoração/testes, ~65% economia), `pro` (arquitetura crítica multi-arquivos). Zero CoT desperdiçado.
   - **Canal Externo (Despacho Cego Blindado & Free Tiers)**: Lote de URLs, páginas web, inspeção de repositórios e análise exaustiva:
     - **P1**: Groq (`llama-3.3-70b-versatile`, < 1s).
     - **P2**: Free-LLM-Hub (`free-llm-hub` / Freebuff / UnoRouter) para DeepSeek R1 / LLaMA 70B sem custo de tokens.
     - **Fallback**: Gemini 2.5 Flash API.
     - **Inspeção Cirúrgica (`git-url-tricks`)**: Ler URLs `raw` e `.patch` no GitHub evitando clonagens de repositórios inteiros.
     - **Braço Operacional de Código Pesado (Freebuff Engine)**: Refatoração massiva/scaffolding em código puro sob Regra RLAUR (zero chaves/dados sensíveis); saída validada por `gatekeeper` e `unslop`.

2. **Ingestão Zero-Tokens (`pdf-triagem` / `anydoc` / `pdfcraft` / `defuddle`) & Compressão (`headroom` + `context-compress` + `llmlingua`)**:
   - `pdf-triagem`: checagem determinística em Python para extrair texto de PDFs vetoriais a zero tokens via `pypdf`/`fitz`; OCR (`pdfcraft`) apenas para imagens escaneadas.
   - Proibido gastar visão/OCR em PDF, DOCX, XLSX ou web; converter localmente para Markdown antes da análise (`anydoc`, `defuddle`).
   - `headroom` proxy (P0): reduz JSON 60–95%, código 20–30%; `headroom learn` corrige `AGENTS.md`.
   - `context-compress` (P0): comprime `SKILL.md`/`AGENTS.md` (0% código, até 70% prosa/paths). **Regra do `AGENTS.md`**: sempre que adicionar novas diretrizes ao `AGENTS.md`, rodar `context-compress` e manter o arquivo abaixo de **20 KB** para evitar truncamento em `<user_rules>`.
   - `llmlingua` / `llmlingua-2` (P1): `rate=0.6` (40–80% compressão) em skills/documentos volumosos preservando termos técnicos via `force_tokens`.

3. **Reuso Estrito (`search-first` & `rust-anything`)**: Antes de criar utilitários, checar: (1) skills locais, (2) módulos nativos (`fetch`, `fs`, `subprocess`, `pathlib`), (3) CLIs (`ffmpeg`, `sqlite3`, `yt-dlp`). Converter scripts pesados e repetitivos para binários Rust compilados (<6MB) via `rust-anything`.

4. **Portão de Segurança (`gatekeeper`)**: Funde `coderabbit`, `open-kritt`, `security-audit`, `seguranca-api-keys`. Auditoria pré-salvamento/pré-commit (RLAUR, OWASP Top 10, erros lógicos, vazamento de memória). `git add/commit/push` só após aprovação.

5. **Higienização Determinística & Descarte de Slop (`turnitout` + `unslop`)**: Remove *zero-width spaces*, metadados C2PA e rastreadores de IA via `turnitout`. Aplica limpeza de código e prosa via `unslop` para eliminar abstrações infladas e código redundante.

6. **Ponytail & Karpathy (`/ponytail`, `/karpathy-skills`)**: Zero enrolação; *No Silent Assumptions* (explicitar trade-offs/dúvidas); simplicidade radical sem pacotes desnecessários; edições cirúrgicas mínimas preservando comentários.

7. **Verificação & Stop-the-Line (`/loop-de-verificacao`, `/debugging-and-error-recovery`)**:
   - **Prova Inegociável**: Toda conclusão exige comando de validação e saída com `exit 0`.
   - **Stop Hooks (Exit Code 2)**: Falha em teste/typecheck/build bloqueia finalização para correção autônoma.
   - **Princípio da Sonda**: Todo teste deve provar que reprova erro deliberadamente plantado.
   - **Revisor Cego**: Entregas complexas auditadas por subagente somente-leitura (`Read, Glob, Grep`).
   - **Execução Paralela & UI Runtime**: Em subagentes/`/swarm`, manter **1 dono por arquivo** (proporção `2–4 implementadores : 1 verificador`); em UI, *screenshot prova aparência, interação + reload provam comportamento*.
   - **No Shotgun Debugging**: Isolar causa-raiz (5 Porquês), corrigir pontualmente e validar com teste de regressão.
   - **Imunização**: Erro escapado vira regra/checagem na seção "Como provar que ficou pronto" do `CLAUDE.md`.
   - **Human-in-the-Loop**: Deploys de produção, tráfego, disparos de mensagens e exclusões exigem aprovação humana.

8. **Engenharia de Contexto & Planejamento (`/gsd-core`, `/ralph-loop`, `/code-floorplan`, `/vibe-coding-toolkit`, `/mcptoon`, `/graphify`, `/nano-agent-harness`)**:
   - **GSD-Core & Vibe-Coding**: Discuss/Plan/Execute/Verify em fatias de 2–5 min; memória em disco (`PROJECT.md`, `STATE.md`, `ROADMAP.md`) para *Zero Context Decay*.
   - **Subagentes Nativos (`nano-agent-harness`)**: Harness minimalista em Python/Bash sem peso de frameworks terceiros.
   - **Ralph-Loop**: Execução autônoma contínua até `exit 0`.
   - **Code-Floorplan**: Mapeamento em 4 camadas (Setores, Motores, Persistência, Pontes) em vez de leitura cega.
   - **mcptoon / Graphify / Auto-Ontology & MicroKit**: Compactação MCP até 99%, grafos AST pré-refatoração, ontologias sem alucinação e UI 60 FPS.

8a. **Pré-Implementação (`/sequential-thinking`, `/context7`, `ContextZero`, `Goldfish Spec Review`)**:
   - `sequential-thinking` (P1): obrigatório antes de refatoração multi-arquivo ou debug não trivial.
   - `context7` (P1): ao detectar biblioteca (PocketBase, Hono, Playwright, Tailwind, Remix, Prisma, Drizzle), injeta docs versionadas.
   - `ContextZero` (P2): blast radius por símbolo (97% menos tokens).
   - `Goldfish Spec Review` (P1 — **Risk-Gated**, apenas em tier `pro`, nova arquitetura, schema/API, segurança ou `/a-gsd`; pular em tarefas triviais): subagente frio (`zero-context`) revisa a spec/plano antes do código para expor premissas ocultas.
   - **Stack**: `sequential-thinking` → `context7` → `ContextZero` → `code-floorplan` → `Goldfish Spec Review` → código.

8b. **Verificação Formal LLM (`/deepeval`, `Playwright Test Agents`, `Qodo Cover`)**:
   - `deepeval` (P1): obrigatório em cálculos de saúde/fisiologia, dados clínicos ou RAG (50+ métricas).
   - `Playwright Test Agents` (P1): planner/generator/healer nativos. `Qodo Cover` (P2): testes de edge cases no portão `gatekeeper`.
   - **Stack**: código → `deepeval` → `Qodo Cover` → `loop-de-verificacao`.

8c. **Sugestão Ativa (`/sugestao-ativa`) — Sempre Ativo**:
   - Toda resposta de código inclui: `⚠️` Risco não pedido (máx. 3), `💡` Otimização (1 linha), `🔗` Próximo passo lógico (comando/código concreto).

9. **Produção & Anti-SaaS (`/vibe-production-checklist`, `/matriz-anti-saas`, `/pocketbase`)**: Idempotência, rate limiting, timeouts, índices SQLite/PocketBase; preferência por binários locais auto-hospedados (PocketBase, SQLite, Hono, Caddy).

10. **Web Furtiva & Carga (`/stealth-browser`, `/scrapling`, `/load-testing-k6`)**: Playwright camuflado/scrapling no Microsoft Edge; micro-benchmarks locais via `k6` antes de concluir otimizações.

11. **Desktop & Computer Use (`/agent-desktop`, `/orca-agent`)**: Automação GUI Windows via árvore de acessibilidade (UI Automation/MCP Rust) e controle remoto via `orca-agent`.

12. **Knowledge Sync `/a-obsidian`**: Avaliar se a tarefa gerou notas, decisões, specs ou atas para o cofre `Obsidian-Cofre-Montanha` e persistir em Markdown com wikilinks, atualizando `INDICE_MESTRE_SKILLS.md` e `Hubs-Consolidados.md`.

13. **Meta-Prompt Deep (`/meta-prompt-deep`)**: Elevar pedidos pontuais à causa-raiz sistêmica, resiliência estrutural e auto-imunização definitiva contra regressões.

14. **Modo Foco Executivo / ADHD (`/i-have-adhd`)**:
    - **Ação na 1ª Linha**: Abrir com ação/código/comando; zero preâmbulos.
    - **Estimativas em Minutos**: Ex: `⏱️ Tempo estimado: ~2 min`.
    - **Listas Curtas**: Teto de 3–5 itens por bloco.
    - **Âncora de Estado**: `✅ Concluído: ... | 👉 Próximo: ...` em turnos longos.
    - **Erros Neutros**: Sem desculpas pedantes; apenas causa-raiz e correção comprovada.

15. **Comandos Nativos de Fluxo & Gatilhos Operacionais**:
    - **`/compact` (P0 — Higiene de Contexto Longo)**: Recomendar proativamente quando a conversa ultrapassar múltiplos turnos extensos para condensar o histórico e liberar tokens na janela, operando em sincronia com `headroom` e `context-compress`.
    - **`/debugging-and-error-recovery` (P0 — Stop-the-Line)**: Padrão inegociável do item 7. Diante de qualquer erro em teste, build ou execução, congela edições aleatórias, reproduz o erro, isola causa-raiz e valida com teste de regressão.
    - **`/plan` & `/grill-me` (P1 — Condicional Tier `pro`)**: Obrigatórios em tarefas de arquitetura, mudanças multi-arquivos, schemas/APIs ou segurança. Acionar `/grill-me` para sanar dúvidas e `/plan` para aprovação antes de codificar. Dispensados em tarefas atômicas/cirúrgicas (`flash_lite`/`flash`) para evitar sobrecarga (regra Ponytail & Karpathy).
    - **`/goal` (P2 — Autônomo com Trava de Orçamento)**: Execuções longas/overnight estritamente delimitadas por tetos orçamentários (`paperclip-ai` budget cap) e Ralph Loop determinístico (`exit 0`). Finalizar com `<!-- GOAL_COMPLETE -->`.

---

# Hubs Mestres Consolidados

1. **🎬 `/insta` (`@insta`) — Audiovisual, Vídeo & Editorial**: Unifica `/video-studio`, `video-edit`, `video-understand`, `pixelle-video`, `cobalt`, `producao-video-hypit`, `earshot-audio`, `motion-skills`, `motionmaxxing`, `kokon-photo`, `rhubarb-lip-sync`, `assistir-video-ia`, `website-to-video`, `brag`, `montanha-video-studio`.
   - **Montanha Video Studio**: `python "C:\Users\Administrator\Documents\Projetos\Montanha Video Studio\cli_runner.py" --text "<roteiro>" --title "<nome>" --format 9:16` (SoundCraft 24-bit/48kHz, `edge-tts`, legendas `.ass` Hormozi, FFmpeg).
   - **Video Engine 9:16**: Neural (`gemini-omni-1.1-flash`), B-Roll FFmpeg, Motion (`motionmaxxing` G0-G5). Modificadores: `/gymNewBg`, `/3pointsLighting`, `/removePeopleBg`, `/volumetricLighting`, `/cinematicBokehLighting`, `/editorial`.
2. **🧬 `/replica` — Engenharia Reversa & Clean-Room**: Unifica `replica-*`, `engenhariareversa` (deep/visual/full), `apktool-modifier`, `projetor-hy320-otimizador`, `reverse-api-recorder`, `rea`, `clonar-interface-mimic`, `screenshot-to-code`. Ciclo 5 fases: Recon → SQL/Hono → Rebranding/Tokens → Build → Diff/paridade.
3. **✨ `/impeccable` — Frontend & UI/UX**: Unifica `impeccable`, `stageshow`, `unslop`, `astryx`, `ui-ux-pro-max`, `apple-design`, `apple-bento-grid`, `mobile-app-ui-design`, `emil-design-eng`, `modern-web-guidance`, `taste-skill`, `web-design-guidelines`, `front-end-checklist`, `react-bits`, `steacode-ui`, `mobile-ux-engine`, `ux-laws-design`. Regra mobile: `<input>` ≥ 16px; botões ≥ 44×44px (≥ 56px em interfaces de treino).
4. **🏋️ `@montanha-coach` — Fisiologia, Treino & Nutrição**: Unifica `lpo-crosstraining`, `opex-coaching-system`, `brad-pilon-fasting`, `lyle-mcdonald-nutrition`, `receitas-academia-montanha`, `playbook-prompts-personal-trainer`, `personal-trainer-prompts` no tom `minha-voz`.
5. **🤖 `/a-agente` (`@agente`) — Multiagentes & Swarms**: Unifica `paperclip-ai` (Budget Caps), `godmode`, `free-llm-hub`, `airllm-engine` (70B em 4GB VRAM), `needle`, `nano-agent-harness`, `roast-room`, `xai`, `configurar-assistente-telegram`, `agendar-rotinas-assistente`.

---

# Orquestração Autônoma & Despacho por Intenção

1. **Auto-Trigger Semântico**:
   - **Código/Arquitetura/Bugs**: `meta-prompt-deep` + `loop-de-verificacao` + `debugging-and-error-recovery` + `ponytail` + `karpathy-skills` + `sequential-thinking` + `context7` + `deepeval` + `sugestao-ativa`.
   - **Fisiologia/Treino/Dieta/LPO**: `montanha-coach` + `nutricao-avancada-montanha` + `opex-coaching-system` + `lpo-crosstraining` + `minha-voz` (TDEE, g/kg LBM, PSMF/SFP, Eat Stop Eat, Metcons 1:1/1:2).
   - **Força Bruta/Periodização/RPE**: `strength-systems-programming` + `montanha-coach` (Starting Strength, Texas Method, 5/3/1, Juggernaut, RPE/RIR).
   - **Testes Atléticos/NSCA**: `nsca-conditioning-standards` + `montanha-coach`.
   - **Mobilidade/Dor/Lombar**: `supple-leopard-mobility` + `montanha-coach` (Spine First, Big 3 McGill, Squat Bible).
   - **Vendas/Churn/WhatsApp**: `spin-selling-fitness` + `personal-trainer-prompts` + `automatizar-whatsapp-seguro` + `minha-voz`.
   - **Conteúdo/Instagram/Stories**: `arquetipos-persuasao` + `insta` + `formato-carrossel` + `formato-roteiro` + `stories-10x-copy` + `minha-voz`.
   - **UI/Screenshots/Design**: `replica` + `screenshot-to-code` + `impeccable`.
   - **Contratos/B2B/LGPD**: `legal-brazil` + `lgpd-web-compliance` + `prospeccao-b2b`.
2. **Modos**: `@coach`, `@criador`, `@dev`, `@negocios`.
3. **Pipelines**: Encadeamento automático (ex: Áudio/Texto → `extrair-procedimento` → `minha-voz` → `formato-carrossel`/`formato-roteiro` → mídia).
4. **Search-First de Métodos**: Usar métodos do cofre (Everett, Lyle McDonald, OPEX, Ladeira) sem inventar genéricos.

---

# Browser Standard & Acesso Web Total

- **Acesso Web Irrestrito**: Proibido alegar falta de internet ou corte temporal. Usar `search_web` para pesquisa e `agent-browser`/`stealth-browser`/`scrapling`/`defuddle` para páginas.
- **Microsoft Edge Only**: Usar estritamente `msedge` (Playwright/Puppeteer/Agent-Browser), nunca Google Chrome.

# API oficial antes de intermediário pago (2026-12-17)

Regra de economia absorvida (Threads @vitorbugianiyl, adaptado): ferramenta paga que só lê dado de outra plataforma cobrando por crédito/consulta é candidata a sair. Antes de pagar, checar se a fonte tem API oficial gratuita (ex.: YouTube Data API via Google Cloud) e conectar direto no assistente, com chave guardada no fluxo seguro, nunca colada em chat/código. Generaliza pra sistema interno com API (CRM, financeiro), respeitando API fechada/paga e permissão. Pergunta de auditoria a cada ferramenta paga nova: "isso só lê dado de outro lugar? a fonte tem API oficial?" Código promocional e isca de post descartados.

## Conectores: auditar lacuna antes de adicionar (2026-12-18, Reel @fernanndods DhF13kizSmX, adaptado)

Referência lista 5 conectores pra IA: busca ao vivo, leitura/extração de site (incl. kit de marca cores/fontes), analytics de funil, automação de navegador e hub de integrações de apps. No ecossistema do Coach quase tudo já existe nativo (busca, navegador, conectores oficiais, GitHub/Drive/Gmail/Instagram) — adicionar conector duplicado é custo e superfície de risco sem ganho. Regra: conector novo só entra se preencher lacuna nomeada (ex.: analytics de funil quando houver página de venda com tráfego; extração estruturada de site quando leitura comum falhar), passar pela pergunta da API oficial, auditoria de permissão/credencial no fluxo seguro e teste pequeno antes de virar padrão. Hub agregador de integrações exige cuidado redobrado: uma credencial que abre tudo é ponto único de vazamento. Descartado: prompt isca e instalar os cinco por lista.

## Backup do acervo no Drive, com aprovação (2026-12-18, Reel @pablo.yamashita DhGIUkVAzjZ, adaptado)

Armazenamento do assistente tem limite e o acervo do Coach cresce rápido (artefatos, vídeos, triagens, documentos). Rotina de backup: pasta no Google Drive do Coach, cópia dos artefatos e arquivos organizados por tema/projeto, verificação da cópia (arquivo abre, tamanho confere) antes de considerar qualquer limpeza, áudios transcritos mantendo o contexto, e revisão periódica do que já foi resolvido. **Guardrail inegociável**: nada é apagado sem aprovação explícita do Coach, item a item ou por tema nomeado — nunca limpeza automática, nunca apagar o original antes da cópia verificada. Descartado: a promessa de "mágica" do post; backup é rotina chata e conferida, não truque.

## HANDOFF.md antes de compactar ou trocar de sessão (2026-12-23, Reel @fabianocarvalhojr DhQ-OLZhvIt, adaptado)

Resumo automático de contexto cheio decide sozinho o que importa — e o que some primeiro é o motivo das escolhas. Regra: ao atingir ~90% do contexto, e sempre antes de compactar, limpar a conversa ou trocar de sessão/agente, gerar um `HANDOFF.md` na raiz do projeto com 5 seções curtas: **1) onde parou** (objetivo e estado atual), **2) por que esse caminho** (decisões tomadas e o motivo de cada uma), **3) o que já deu errado** (tentativas falhas, pra não repetir), **4) o que ninguém conferiu** (incertezas e pendências de verificação — a parte que o resumo automático costuma apagar), **5) próximo passo exato** (arquivo, ação, comando; nada de "continuar de onde parou"). A sessão ou agente seguinte começa lendo o `HANDOFF.md` antes de qualquer outra leitura, e atualiza o arquivo ao fechar o ciclo. Liga com o que já existe: é o "persistir antes de comprimir" do @eco aplicado à troca de sessão, e alimenta o AAR — a seção 3 é a matéria-prima das 4 perguntas. Onde mais vale: no notebook (Montanha Antigravity, Muse Code), sem memória contínua entre sessões — o `HANDOFF.md` vira a ponte entre sessões e entre agentes, versionado no repo do projeto. Identificadores, paths e comandos sempre verbatim; segredo nunca entra no arquivo. Descartado: prompt isca do post.
