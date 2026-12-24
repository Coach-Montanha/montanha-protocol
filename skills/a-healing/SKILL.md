---
name: a-healing
description: Motor autonomo de autocura, diagnostico cirurgico de causa-raiz, correcao definitiva e imunizacao contra regressoes com motor @eco integrado.
---

# 🩺 `/a-healing` (ou `/healing`) — Sistema Autônomo de Autocura & Resolução Definitiva

O **`/a-healing`** é o comando mestre unificado de resolução de quebras de build, bugs, falhas em testes e exceções do Ecossistema Montanha.
Funde oficialmente **13 skills satélites**: `healing`, `debugging-and-error-recovery`, `systematic-debugging`, `loop-de-verificacao`, `ralph-loop`, `ralpho`, `karpathy-skills`, `ponytail`, `meta-prompt-deep`, `superpowers`, `sequential-thinking`, `deepeval`, `headroom`.

---

## ⚡ Motor `@eco` & Tolerância Zero a Chutes (*No Shotgun Debugging*)
- **Inspeção Cirúrgica**: Proibido alterar múltiplos arquivos aleatoriamente esperando que compile.
- **Raciocínio Estruturado Pré-Patch (`sequential-thinking`)**: Decomposição em hipóteses isoladas e teste determinístico antes de tocar em qualquer linha de código.
- **Compressão e Reversão Lossless (`headroom`)**: Compressão CCR de traces pesados e logs JSON, mantendo hashes locais para inspeção detalhada reversível sob demanda.
- **Menor Diff Possível**: Correções pontuais no padrão Karpathy/Ponytail, preservando comentários e contexto adjacente.
- **Auto-Elevação por Objetivo Profundo (`meta-prompt-deep`)**: Toda correção ataca a causa-raiz arquitetural e não apenas o sintoma estético.

---

## 🧬 O Pipeline de Autocura Stop-the-Line em 5 Fases

1. **Stop-the-Line & Isolamento (5 Porquês + `sequential-thinking` + `systematic-debugging`)**:
   - Diante de qualquer bug ou falha inesperada, congele edições e **não proponha fixes antes de investigar**: reproduza deterministicamente, decomponha hipóteses com `sequential-thinking`, isole o log exato e valide a causa-raiz primária.
2. **Princípio da Sonda (Anti-Cegueira / Erro Plantado)**:
   - "Conferência que nunca reprova não está conferindo nada". Escreva um teste ou sonda que comprove a falha antes da correção.
3. **Correção Cirúrgica & Imunização**:
   - Aplique o ajuste cirúrgico mínimo. Proibido blocos try/catch vazios que mascaram exceções.
4. **Ralph-Loop Persistente (Iteração Autônoma até Exit 0 & `deepeval`)**:
   - Reexecução contínua dos testes orientada pelo sistema de arquivos até que todos os testes passem com código 0.
   - Stop Hooks interceptam falhas com código 2 e devolvem para autocorreção.
   - Aplica `deepeval` para validar ausência de regressões semânticas ou alucinações de modelo.
5. **Revisor Cego Independente**:
   - Subagente somente-leitura audita o diff final para garantir que nenhum efeito colateral foi introduzido.
6. **A.A.R. (*After-Action Review* — Imunização Pós-Sessão Longa)**:
   - Ao concluir sessões complexas/longas, responder objetivamente: *(1) O que aconteceu? (2) O que deveria ter acontecido? (3) Onde esteve a diferença? (4) O que fazer melhor na próxima missão?* e registrar a regra definitiva em `AGENTS.md` / `CLAUDE.md` (via `/learn` / `headroom learn`).
---

## Enxame de agentes testadores (absorvido 2026-12-23, avaliado)

Método de teste exploratório por enxame, adaptado por engenharia reversa do método do mobile-agent-testers (pierridotite/mobile-agent-testers, MIT — método, não código nem texto) ao que já existe no ecossistema: subagentes, navegador, Antigravity, conectores. Agnóstico de modelo: qualquer IA que orquestre agentes e subagentes executa com os mesmos papéis e relatório. Satélite local no Muse: `montanha_enxame_testes`. Não substitui teste escrito de pagamento, login e integridade de dado.

**Papéis:** orquestrador (monta matriz, distribui, controla teto, entrega relatório; não testa a própria fatia); exploradores por persona com brief próprio; verificador cego (reproduz achado grave sem o raciocínio de quem achou); relator (deduplica, classifica, declara não coberto).

**Personas padrão:** Coach no iPad (uma mão, pressa); aluno no telefone (tela pequena, primeira vez); fonte grande no máximo; tela pequena/aparelho antigo; usuário novo (cadastro, tela vazia); administrador — incluindo o caminho proibido: aluno tentando área do Coach tem de ser barrado.

**Matriz de cobertura:** rotas/telas × botões e ações × estados (vazio, carregando, erro, sem permissão, dado cheio) × personas. Inventário de botões sai do código ou da tela real. Célula sem dono é buraco declarado. Todo botão da fatia é apertado ao menos uma vez, incluindo cancelar e voltar; o que não se pode apertar com segurança entra nos não testados com motivo.

**Exploração:** roteiro dirigido primeiro (objetivo pelo caminho esperado, anotando fricção), depois exploração livre (voltar no meio, clique duplo, campo vazio, valor absurdo, girar tela, sessão expirada).

**Evidência obrigatória:** captura ou registro salvo, passos exatos, persona e tela, esperado × obtido, rota e botão. Achado sem evidência não entra.

**Severidade:** crítica (quebra fluxo, perde ou vaza dado, acesso indevido, cobra errado); alta (funcionalidade importante inacessível para uma persona); média (fricção com contorno); baixa (cosmético).

**Deduplicação e verificação:** mesmo defeito de várias personas é um achado com todas as evidências; verificador cego reproduz crítica e alta; divergência vira reteste dirigido.

**Teto e parada:** declarar antes agentes em paralelo (padrão econômico 4–6), tempo por explorador e teto de custo. Para quando a matriz fechar ou dois exploradores seguidos não acharem nada novo na fatia. Crítico de segurança ou perda de dado para a rodada e sobe para Coach.

**Segurança inegociável:** nunca dado real de aluno, nunca conta de administrador em rodada pública — conta de demonstração e massa falsa. Ambiente de teste antes de produção; produção só leitura salvo ordem explícita. Nenhuma ação destrutiva, pagamento, envio ou exclusão sem aprovação nomeada. Credencial de teste fora de relatório e captura.

**Relatório:** críticas/altas verificadas com evidência; médias/baixas por tela; cobertura com o não testado e o motivo; custo, tempo, agentes e regra de parada; próximo passo por achado grave.

**Matriz de aparelhos:** cada explorador com perfil definido (resolução, orientação, fonte do sistema, toque × mouse): Android pequeno ~360×640; Android grande ~412×915; iPhone pequeno ~375×667; iPhone grande ~430×932; iPad ~820×1180/1180×820 (referência obrigatória, aparelho de trabalho do Coach); tablet Android ~800×1280; desktop 1366×768 e 1920×1080 com mouse/teclado; telefone Android real do Coach como referência obrigatória. Paisagem obrigatória em tablet e num telefone; fonte grande roda no perfil mais estreito. Emulação com o que já existe: viewport emulado no navegador para resolução/orientação/toque simulado, com captura por perfil; aparelho real (iPad/telefone) via navegador do dispositivo para a passagem final. Limite honesto: emulação prova layout, quebra, botão cortado e rolagem; não prova desempenho, gesto real, teclado do sistema, área segura, fonte real nem rede móvel — achado de toque/teclado/desempenho só fecha no aparelho físico, e o relatório declara qual prova sustenta cada achado.

**Perfis com valores reais (CSS px):** Android pequeno 360×640; Pixel 412×915; Android grande 384×854–412×915; iPhone SE 375×667 sem notch; iPhone padrão 390×844–393×852 com Dynamic Island; Pro Max 430×932; iPad 820×1180; iPad Pro 1024×1366; tablet Android 800×1280; desktop 1366×768/1920×1080. Densidade, área segura e orientação declaradas por perfil; aparelho real do Coach manda sobre a tabela. **Acessibilidade:** fonte do sistema 100/150/200% no perfil estreito e no iPad; alvo de toque mínimo 44pt iOS/48dp Android; contraste medido ≥4,5:1 (grande ≥3:1); movimento reduzido sem quebrar fluxo; leitor de tela quando aplicável, senão declarar não testado. **Funções por aparelho:** toque longo/arrastar, câmera/geolocalização/notificação com permissão negada como estado obrigatório, PWA instalado × navegador, teclado virtual cobrindo campo/botão, rede lenta/offline, sessão expirada. Emulação fiel: viewport e densidade emulados, fonte ampliada via zoom/fonte do navegador como aproximação declarada, captura por perfil; não reproduz desempenho real, gesto físico, biometria, teclado do sistema nem área segura física — nesses casos exigir iPad/telefone reais do Coach e declarar a prova no relatório.

**Disparo:** "Enxame de testes no projeto X: todas as funcionalidades e botões, personas padrão, conta de demonstração, relatório priorizado com cobertura declarada."
