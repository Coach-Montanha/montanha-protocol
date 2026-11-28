# 🌿 Eco Protocol — Motor Universal de Ultra-Eficiência em IA

![Eco Protocol Banner](assets/eco-banner.png)

O **Eco Protocol** (`@eco`) é um framework de engenharia de contexto, economia computacional e foco executivo para assistentes de IA (Claude Code, Cursor, Antigravity, Open WebUI, ChatGPT). 

Ele reduz o consumo de tokens em **70% a 85%** através de roteamento dinâmico de modelos, corte determinístico de logs de terminal, disciplina sênior de engenharia e **princípios cognitivos anti-paralisia (Executive & ADHD Mode)**.

---

## 🏛️ Arquitetura

![Arquitetura Eco Protocol](assets/architecture.svg)

O protocolo opera em três vias coordenadas:

1. **Canal Interno (Local)**:
   - **Flash-Lite**: Inspeções de arquivos, buscas cirúrgicas e leituras (~85% de economia).
   - **Flash**: Refatoração, escrita de código e testes (~65% de economia).
   - **Pro**: Arquitetura crítica multi-arquivos sem desperdício de raciocínio verbal.

2. **Canal Externo (Blindado)**:
   - **Groq (Llama 3.3 70B)**: Digestão ultrarrápida de links e páginas externas (< 1s) sem queimar tokens da janela local.
   - **Fallback Gemini 2.5 Flash**: Janelas extensas de 1M+ tokens para lotes volumosos.

3. **Omni-Trimmer (Next-Action Preservation)**:
   - Script local `scripts/trim_output.py` que intercepta logs de compilação, testes e linters, extraindo apenas status, arquivos afetados e linhas de erro, reduzindo o ruído em até 80%.

---

## 🧠 Pilares Cognitivos Anti-Paralisia (Executive & ADHD Focus)

Inspirado em padrões comprovados de redução de sobrecarga cognitiva (como `ayghri/i-have-adhd`):
- **Ação na 1ª Linha (*Lead with Action*)**: Respostas começam diretamente com o código, comando ou diagnóstico. Zero preâmbulos vazios ("Com certeza!", "Ótima pergunta!").
- **Estimativas Concretas em Minutos**: Informa o tempo exato de execuções ou etapas pendentes (`⏱️ ~2 min`), combatendo a cegueira temporal.
- **Teto Curto de Listas (Cap 3 a 5 passos)**: Divide fluxos complexos em micro-passos digestíveis, eliminando a paralisia decisória.
- **Vitórias Visíveis**: Registro constante do que já foi validado (`✅ Concluído: ... | 👉 Próximo: ...`).
- **Erros Factuais e Neutros**: Zero desculpas pedantes; isolamento imediato da causa-raiz e correção com prova.

---

## 🏛️ Catálogo Oficial das 18 Master Skills (`/a-`)

O Eco Protocol consolida mais de **180+ skills e automações** em **18 grandes hubs operacionais (`/a-`)**, projetados para execução determinística, zero alucinação e economia extrema de tokens:

| Master Skill | Domínio & Objetivo Principal | Satélites Fundidas | Comando / Alias |
|---|---|:---:|---|
| **`/a-agente`** | Orquestração Multiagente, Swarms, Roteamento Multi-Modelo & Free LLMs | 10 | `/a-agente` · `@agente` |
| **`/a-atendimento`** | Máquina de Conversão Comercial, SPIN Selling, Growth & Anti-Churn | 10 | `/a-atendimento` |
| **`/a-browser`** | Navegação Web Furtiva, Scraping Antibot, Playwright & Handover no Edge | 7 | `/a-browser` |
| **`/a-coach-montanha`**| Fisiologia, Treino de Alta Performance, Nutrição PSMF & LPO Everett | 11 | `/a-coach-montanha` · `@coach` |
| **`/a-conteudo`** | Esteira Editorial de 30 Dias, Roteiros, Carrosséis & Jung | 10 | `/a-conteudo` · `@criador` |
| **`/a-desktop`** | Automação Windows via Acessibilidade (Rust) & Emuladores Android ADB | 12 | `/a-desktop` |
| **`/a-gsd`** | Spec-Driven Development (SDD), Memory Bank & Cartografia de Código | 11 | `/a-gsd` |
| **`/a-healing`** | Autocura Autônoma, Diagnóstico Causa-Raiz Stop-the-Line & Imunização | 8 | `/a-healing` · `/healing` |
| **`/a-impeccable`** | UI/UX Craftsmanship, Anti-Slop de IA, Molas a 60 FPS & HIG Apple | 16 | `/a-impeccable` |
| **`/a-infra`** | Infraestrutura Auto-Hospedada Local (PocketBase, Hono), Docker & Anti-SaaS | 14 | `/a-infra` |
| **`/a-legal`** | Triagem Jurídica sob Legislação Brasileira, LGPD & Orquestração Pix | 3 | `/a-legal` |
| **`/a-obsidian`** | Gestão do Cofre Obsidian, Notas Atômicas, Wikilinks & Canvas | 6 | `/a-obsidian` · `@obsidian-flow` |
| **`/a-procedimento`** | Extração e Padronização de SOPs, Atas e Regras Determinísticas | 6 | `/a-procedimento` |
| **`/a-reversa`** | Engenharia Reversa (Deep/Visual/Full) & Réplica Clean-Room em 5 Fases | 22 | `/a-reversa` · `/replica` |
| **`/a-seguranca`** | Portão Mestre Pré-Commit, Auditoria OWASP, Revisão de PRs & RLAUR | 13 | `/a-seguranca` · `@gatekeeper` |
| **`/a-tutor`** | Tutor Socrático Ativo, Idiomas, Flashcards & Whisper Offline | 7 | `/a-tutor` |
| **`/a-understand`** | Cartografia de Codebases, Grafos de Conhecimento AST & Inspeção Remota | 14 | `/a-understand` |
| **`/a-video`** | Renderizador Local 9:16, Legendas Hormozi & Motion Graphics | 20 | `/a-video` · `/insta` · `@insta` |

---

## 📦 Como Instalar e Usar

### Opção 1: Em 1 Linha (Windows PowerShell)
```powershell
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/Coach-Montanha/eco-protocol/main/scripts/install.ps1" -OutFile "$env:TEMP\install.ps1"; & "$env:TEMP\install.ps1"
```

### Opção 2: Em 1 Linha (Linux / macOS)
```bash
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/eco-protocol/main/scripts/install.sh | bash
```

### Opção 3: Cursor / Claude Code / ChatGPT / Custom Instructions
Copie o conteúdo de [`prompts/eco-protocol.me`](prompts/eco-protocol.me) e cole diretamente nas instruções personalizadas do seu agente ou no arquivo de regras do seu projeto (`AGENTS.md` ou `CLAUDE.md`).

---

## ⚡ Pilares Inegociáveis

- **Zero Conversa Fiada**: Respostas diretas ao ponto, sem preâmbulos ou encerramentos vazios.
- **Edições Cirúrgicas**: Alteração pontual de linhas necessárias em vez de reescrever arquivos completos.
- **Loop com Prova (Stop-the-Line)**: Toda conclusão exige o comando executado e a comprovação de saída com código 0.
- **RLAUR (Segurança)**: Proibição absoluta de envio de chaves de API, senhas ou dados confidenciais para servidores externos.

---

## 📊 Telemetria

Toda resposta do protocolo encerra com um bloco padronizado de telemetria:

```markdown
---
🛠️ **Skills Utilizadas**:
- `/<nome-da-skill>`: Resumo do que executou.

---
📊 **Telemetria de Tokens @eco**:
- **Gasto Real**: ~1.200 tokens
- **Sem Automação**: ~6.500 tokens (fluxo convencional não otimizado)
- **Economia Total**: ~5.300 tokens poupados (~81.5%)
```

---

## 📄 Licença
Distribuído sob licença aberta para uso livre em projetos pessoais e comerciais.
