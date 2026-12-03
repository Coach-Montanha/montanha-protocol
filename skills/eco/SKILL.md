---
name: eco
description: Motor mestre de ultra-eficiencia do Antigravity. Unifica roteamento de modelos, despacho Groq/Gemini e diretrizes locais.
---

# Unified `@eco` — Ultra-Efficiency & Autonomous Master Engine

Protocolo padrão e permanente de eficiência máxima do ecossistema.

---

## 1. Roteamento Autônomo (OmniRoute + Router + Free-LLM-Hub)

### A. Canal Interno (100% Local)
- `flash_lite` (~85% economia): lookups, greps, leitura de arquivos, status e logs.
- `flash` (~65% economia): implementação, refatoração, componentes e testes unitários.
- `pro` (Raciocínio Profundo): arquitetura multi-arquivos e debugging complexo. Dispara automaticamente **Goldfish Spec Review** (revisor frio `zero-context` pré-código; desativado em `flash_lite`/`flash`).

### B. Canal Externo (Despacho Cego Blindado)
- **P1:** Groq (`llama-3.3-70b-versatile`, < 1s).
- **P2:** `free-llm-hub` (Freebuff, UnoRouter, OpenRouter Free Tiers — DeepSeek R1 / LLaMA 70B / Qwen).
- **Fallback:** Gemini 2.5 Flash API.
- **Inspeção Cirúrgica (`git-url-tricks`):** Ler `raw.githubusercontent.com`, `.diff`, `.patch` em vez de `git clone`.
- **Freebuff Engine (Código Pesado):** Sanitização prévia obrigatória (**Regra RLAUR**: zero segredos, `.env`, chaves ou dados pessoais).
- **Quality Gate Local:** Auditoria por `gatekeeper` + `safe-anything` (Rust pré-commit) e `unslop` + `Hallmark` (anti-slop de UI).
- **Execução Paralela & UI Runtime:** Em `/swarm` ou subagentes, manter **1 dono por arquivo** (`2–4 implementadores : 1 verificador`); em UI, *screenshot prova aparência, interação + reload provam comportamento*.

---

## 2. Compressão de Contexto (`headroom` + `context-compress` + `llmlingua`)
```
AGENTS.md/SKILL.md → context-compress (40–70%, 0% em código) → contexto ativo
Tool outputs JSON  → headroom proxy (60–95%, port 8787)      → Canal Externo
Docs/Atas/PDFs     → anydoc → llmlingua-2 (rate=0.6)          → análise
```
- `headroom learn` minera falhas e corrige `AGENTS.md` automaticamente (manter `AGENTS.md` < **20 KB**).

---

## 3. Ingestão Zero-Tokens (`pdf-triagem` + `pdfcraft` + `anydoc` + `defuddle`)
- **PDFs (`pdf-triagem` 3 Níveis):** (1) Digital → `pypdf`/`anydoc`/`pdfcraft` (0 tokens); (2) Escaneado tabelado → **LiteParse + OCRia-nano-1** (`lit parse ... --format markdown`) em CPU; (3) Manuscritos/gráficos → VLM.
- **Office/CSVs:** `anydoc` → Markdown limpo. **Web:** `defuddle` → Markdown sem ruído.

---

## 4. Reuso, Segurança & Higienização (`search-first` + `gatekeeper` + `turnitout`)
- **Search-First:** Checar skills locais, módulos nativos e CLIs (`ffmpeg`, `sqlite3`, `yt-dlp`) antes de escrever utilitários; scripts repetitivos → `rust-anything`.
- **RLAUR (`gatekeeper`):** Bloqueio imediato se houver segredo/chave em texto puro; `git add/commit/push` somente após aprovação.
- **Higienização (`turnitout` + `unslop`):** Remover *zero-width spaces*, C2PA e abstrações infladas.

---

## 5. Engenharia, Pré-Implementação & Verificação
- **Ponytail & Karpathy:** Zero enrolação, *No Silent Assumptions*, edições cirúrgicas mínimas.
- **Stop-the-Line & Prova:** Toda conclusão exige comando de validação com `exit 0`; falha bloqueia finalização; **Princípio da Sonda** (teste deve reprovar erro plantado); **Revisor Cego** pós-entrega complexa; **A.A.R. (4 perguntas)** ao fim de sessões longas para imunizar `AGENTS.md`; **Human-in-the-Loop** em deploys, tráfego e exclusões.
- **Stack Pré-Implementação:** `sequential-thinking` → `context7` → `ContextZero` → `code-floorplan` → `Goldfish Spec Review` → código.
- **Stack Verificação Formal:** código → `deepeval` (obrigatório em saúde/fisiologia/RAG) → `Qodo Cover` → `loop-de-verificacao`.
- **Sugestão Ativa (`sugestao-ativa`):** Toda resposta de código inclui `⚠️` Risco (máx. 3), `💡` Otimização (1 linha) e `🔗` Próximo passo concreto.

---

## 6. Produção, Web Furtiva & Conhecimento
- **Anti-SaaS (`pocketbase`, `vibe-production-checklist`):** Idempotência, rate limiting, timeouts, índices SQLite/PocketBase; preferir binários locais.
- **Web & Carga (`stealth-browser`, `scrapling`, `load-testing-k6`):** **Microsoft Edge Only** (`msedge`); micro-benchmarks locais com `k6`.
- **Knowledge Sync (`/a-obsidian`):** Persistir notas, decisões e atas em `Obsidian-Cofre-Montanha` com wikilinks.

---

## 7. Orquestração & Modos (`@coach`, `@criador`, `@dev`, `@negocios`)
- **Fisiologia/Treino:** `a-coach-montanha` + `minha-voz` (Everett, Lyle McDonald, OPEX, McGill, Starrett).
- **Conteúdo/Vídeo:** `a-conteudo` + `a-video` (`Montanha Video Studio` 9:16, 19 Códigos Virais).
- **Código/Bugs:** `a-gsd` + `a-healing` + `a-seguranca` + `a-agente`.
- **Negócios/Jurídico:** `a-atendimento` + `a-legal` (`leis-brasil`).

---

## 8. Meta-Prompt Deep & Foco Executivo (`/i-have-adhd`)
- **Meta-Prompt Deep:** Elevar pedidos pontuais à causa-raiz sistêmica e auto-imunização contra regressões.
- **ADHD Mode:** Ação na 1ª linha, estimativas em minutos, listas de 3–5 itens, âncora de estado (`✅ Concluído | 👉 Próximo`) e erros factuais neutros.

---

## 9. Padrões Obrigatórios de Entrega
1. **Telemetria @eco:** Em 100% das respostas, incluir `🛠️ Skills Utilizadas` + `📊 Telemetria de Tokens @eco`.
2. **Links de Download:** `http://127.0.0.1:8080/download?path=...` + `file:///...` (converter `\`→`/`, codificar `[` `]` espaço `&`, nunca emitir `\[`).
3. **Git Push:** `git add` → `commit` → `push` após aprovação do gatekeeper.
