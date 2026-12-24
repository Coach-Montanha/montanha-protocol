---
name: a-gsd
description: Framework Spec-Driven Development (SDD), Memory Bank, Cartografia de Codigo e Planejamento Atomico com motor @eco integrado.
---

# 📋 `/a-gsd` — Spec-Driven Development (SDD), Memory Bank & Cartografia de Código

O **`/a-gsd`** é o hub de governança de projetos, planejamento atômico e cartografia arquitetural de software do Ecossistema Montanha.
Funde oficialmente **14 skills satélites**: `gsd`, `gsd-core`, `superpowers`, `speckit`, `spec-kit-magoo`, `vibe-coding-toolkit`, `writing-plans`, `code-floorplan`, `mcptoon`, `graphify`, `brainstorm`, `roo-code`, `sequential-thinking`, `context7`, `deepeval`.

---

## ⚡ Motor `@eco` & Zero Context Decay
- **Memory Bank Permanente**: Descarrega o contexto volátil do chat para arquivos estruturados no disco (`PROJECT.md`, `STATE.md`, `ROADMAP.md`), permitindo retomar projetos semanas depois com zero perda de alinhamento.
- **mcptoon (Compactação de 99%)**: Minificação dinâmica de schemas de ferramentas MCP para poupar o orçamento de tokens da janela de contexto.
- **context7 (Zero Alucinação de API)**: Consulta e injeção automática de documentação versionada das bibliotecas do projeto antes da escrita da especificação.

---

## 🧬 O Ciclo Spec-Driven Development em 5 Fases

1. **Fase 1 — Discuss & Brainstorm Socrático (`brainstorm`, `superpowers`, `sequential-thinking`)**:
   - Extrai requisitos profundos, identifica trade-offs e decompõe o problema em pensamentos sequenciais estruturados via `sequential-thinking` antes de qualquer código ser escrito.
2. **Fase 2 — Plan & Cartografia Atômica (`writing-plans`, `code-floorplan`, `context7`, `Goldfish Spec Review`)**:
   - Consulta documentação versionada exata (`context7`) para mapear contratos de APIs reais.
   - Mapeia a arquitetura em 4 camadas (Setores, Motores, Persistência, Pontes).
   - Divide a execução em tarefas atômicas de 2 a 5 minutos com critérios de aceitação claros.
   - **Goldfish Spec Review (Padrão `google/elephant-goldfish-model`)**: Subagente sem contexto prévio (*zero-context*) lê a spec/plano "a frio" antes da Fase 3 para expor premissas não declaradas, lacunas e riscos arquiteturais.
3. **Fase 3 — Execute & TDD Estrito (`superpowers`)**:
   - Escreve testes primeiro, implementa o código mínimo necessário (filosofia Ponytail) e avança passo a passo.
4. **Fase 4 — Verify (Validação com Prova & `deepeval`)**:
   - Executa a suíte de testes e typecheck comprovando código de saída 0.
   - Aplica `deepeval` para aferição matemática de fidelidade, relevância e zero alucinação em outputs inteligentes.
5. **Fase 5 — Validate & Sincronização**:
   - Atualiza o Memory Bank, registra decisões no cofre Obsidian e aplica **Corrigir a Página, Não o Caso**: se uma etapa falhou, editar a instrução/SOP (antes/depois) com checagem de regressão em vez de remendar só no chat.

### 🛡️ Travas Anti-Chute & Hard Rules (`Project Blueprint` — absorvido)
- **Marcadores Explícitos Pré-Código**: Lacunas críticas (auth, dados sensíveis, pagamento, compliance, backup) devem ser marcadas com `[NEEDS CLARIFICATION: <pergunta>]` e padrões assumidos com `[ASSUMPTION: <regra>]` antes da Fase 3 — proibido chutar requisito crítico em silêncio.
- **Modo Lean vs. Full**: Usar modo **Lean** (enxuto) por padrão em projetos solo/ágeis e **Full** (especificação formal completa) apenas sob demanda B2B ou sistemas críticos; em projetos existentes (*brownfield*), ler design/código atual antes de propor mudanças.
- **Backup `3-2-1-1-0` & Chaves Separadas**: Em SaaS/apps com banco de dados em produção, exigir 3 cópias, 2 mídias, 1 offsite, 1 imutável/offline, 0 erros de restauração e credenciais de produção separadas das de backup.

---

## 📐 Contrato de escopo enxuto e portões de segurança (Project Blueprint — absorvido enxuto em 2026-12-22)

Método adaptado de `ZeeMaicee/project-blueprint` (licença MIT conferida na fonte), sem copiar texto do autor e sem o volume original de documentos: o que entra é o contrato curto antes do código, não a papelada. Complementa as Travas Anti-Chute acima.

### Quando usar
- Projeto grande ou com risco: integração nova (ex.: Visão do Coach ao Montanha Personal Studio), migração, dado de aluno/saúde, pagamento, autenticação, produção.
- Trabalho delegado ao Antigravity ou a outro agente, em que o contrato é o que segura o escopo longe da conversa.

### Quando não usar
- Tarefa pequena, correção pontual, protótipo descartável: vale o modo economia — agir, verificar, entregar. Contrato para tarefa de minutos é burocracia, não segurança.

### O contrato (uma página, antes da Fase 3)
1. **Escopo fechado**: o que entra, o que fica fora explicitamente e o que é proibido tocar (produção, dado real, credencial).
2. **Fases com portão**: cada fase termina num portão de verificação — teste, leitura de volta, prova executada — e a fase seguinte só começa com o portão verde. Portão vermelho para a fila, não vira "depois a gente vê".
3. **Portões de segurança nomeados**: autenticação, dado sensível, pagamento, backup e segredo entram como itens conferidos antes do código que os toca, com `[NEEDS CLARIFICATION]` onde faltar decisão do Coach.
4. **Critério de pronto**: como se prova que terminou — comando, teste ou tela — declarado antes, não inventado depois.
5. **Saída e retorno**: branch + PR para revisão, merge só com aprovação do Coach para aquele merge, e caminho de volta (reverter) conhecido antes de subir.

### Descartado do original
- O pacote de 14/21 documentos gerados: volume oposto ao modo economia; documento que ninguém lê não protege nada.
- Qualquer texto, nome de sistema ou modelo pronto do autor: entra o método, adaptado, com atribuição.
