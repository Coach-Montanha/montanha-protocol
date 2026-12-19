# 📝 Changelog Oficial — Protocolo Montanha

Todas as atualizações notáveis deste framework estão documentadas neste arquivo.

---

## [v3.0.0] — 2026-12-19

Consolidação de dezembro/2026 (PRs #1–#21, todos mergeados). Versão maior porque o protocolo mudou de escala: de 18 para 23 master skills, com método de conteúdo e vídeo substancialmente expandido por absorções avaliadas uma a uma.

### ✨ Novas master skills
- `/a-whiteboard` — vídeo desenhado à mão (PR #2).
- `/a-matriz-confianca` — matriz de conteúdo que constrói confiança (PR #3).
- `/a-documentario-codigo` — documentário em código, sem crédito de vídeo de IA (PR #4).
- `/a-voz-base` — voz base: diferencial é ler a pessoa e decidir, não tutorial (PR #5).
- `/a-editorial` — produção editorial (revista/ebook para alunos) (PR #5).

### 🎬 a-video — seções novas
- §9 Método Cinetic adaptado a 9:16 (PR #6); §10 sound design procedural sincronizado ao frame (PR #13); §11 vídeo em código, mini-cenas de 1s (PR #18); §12 checklist de motion para tirar a "cara de IA"; §13 vocabulário de restrições de edição de imagem (PR #19).

### ✍️ a-conteudo — seções novas (§§10–22)
- Dez levas de referências absorvidas e avaliadas (PRs #7–#12, #15, #16, #19–#21): ciclo da história, ideação em 4 partes, gancho triplo, estrutura em 8 blocos, álbum de ideias/pirâmide/conceito emprestado, tese-assinatura repetida, 5 moldes de conteúdo de especialista, contraste numérico exato no gancho, nicho por momento de vida e pautas científicas candidatas com verificação obrigatória de fonte.

### 🛡️ Regras novas (rules/AGENTS.md)
- API oficial gratuita da fonte antes de intermediário pago (PR #14).
- Conector novo só com lacuna nomeada, API oficial, permissão e teste (PR #17).
- Backup do acervo no Drive com cópia verificada; nada apagado sem aprovação explícita (PR #19).

### 📚 Documentação
- AGENTS.md na raiz como porta de entrada, onboarding e correção da URL de clone (PR #1).
- Changelog consolidado nesta versão; limpeza de branches mergeadas aprovada pelo dono.

---

## [v2.0.0] — 2026-11-28

### 🚀 Lançamento da Suíte Master Skills do Protocolo Montanha

Esta versão consolida mais de 180 microsserviços e automações em um ecossistema unificado com 18 grandes áreas de especialização, todas operando com foco executivo e o motor de economia `@eco`.

#### ✨ Novidades
- **18 Master Skills Especializadas (`/a-`)**:
  - `/a-agente`: Orquestração de equipes autônomas (Swarms), Godmode, AirLLM 70B e agregação de cotas gratuitas.
  - `/a-atendimento`: Vendas consultivas SPIN Selling, growth marketing (CRO), links UTM rastreáveis e recuperação anti-churn.
  - `/a-browser`: Navegação furtiva no Microsoft Edge, Playwright antibot e extração Markdown zero-token.
  - `/a-coach-montanha`: Fisiologia de alto nível, treinamento de força, LPO Everett e dietas PSMF/SFP.
  - `/a-conteudo`: Esteira editorial de 30 dias, carrosséis 1:1, roteiros dinâmicos e arquétipos de autoridade.
  - `/a-desktop`: Automação do Windows via acessibilidade (Rust), debloat e depuração ADB para Android.
  - `/a-gsd`: Metodologia Spec-Driven Development, Memory Bank contra esquecimento e cartografia arquitetural.
  - `/a-healing`: Diagnóstico cirúrgico de causa-raiz Stop-the-Line e autocura contínua com prova determinística.
  - `/a-impeccable`: Design de interface craftsmanship, física de molas a 60 FPS, mobile HIG e eliminação de slop.
  - `/a-infra`: Microsserviços rápidos em binário único (PocketBase, Hono), Docker e matriz anti-SaaS.
  - `/a-legal`: Triagem jurídica preventiva sob legislação brasileira, termos de uso, LGPD e orquestração Pix.
  - `/a-obsidian`: Gestão contínua do cofre Obsidian com notas atômicas, wikilinks, tabelas .base e canvas.
  - `/a-procedimento`: Extração e transformação de reuniões e áudios caóticos em SOPs e atas estruturadas.
  - `/a-reversa`: Engenharia reversa em 5 fases (clean-room), descompilação de APKs e análise de rede.
  - `/a-seguranca`: Portão pré-commit com bloqueio RLAUR, OWASP Top 10 e higienização Unicode invisível.
  - `/a-tutor`: Estudo ativo socrático, simulação de conversação em idiomas e transcrição local Whisper.
  - `/a-understand`: Mapeamento de bases de código em grafos AST, blast radius e inspeção remota no GitHub.
  - `/a-video`: Renderização local de vídeos 9:16 com narração neural pt-BR e legendas dinâmicas animadas.

#### 🛡️ Segurança e Governança
- Implementação da política **RLAUR**: zero credenciais, tokens ou dados pessoais expostos no repositório.
- Auditoria automatizada via `scripts/audit_secrets.py`.
- Criação dos arquivos formais de comunidade: `SECURITY.md`, `CONTRIBUTING.md`, `.gitignore` e `LICENSE`.

#### 📦 Infraestrutura de Distribuição
- Scripts modulares de instalação remota para Windows (`install.ps1`) e Linux/macOS (`install.sh`), com suporte à instalação completa ou de skills isoladas.
