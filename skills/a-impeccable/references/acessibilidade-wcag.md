# Acessibilidade WCAG — auditoria além do automático (garimpo agency-agents, 2026-12-24)

Fonte auditada: persona Accessibility Auditor do repositório msitarzewski/agency-agents (MIT, AgentLand Contributors), arquivo testing/testing-accessibility-auditor.md no commit 20fd2f1. Método parafraseado e adaptado; nenhum texto copiado. Lacuna real desta master: havia toque mínimo, contraste e movimento reduzido soltos; faltava o método de auditoria. Liga ao enxame de testes da a-healing (fonte grande, leitor de tela declarado).

## Regra central

- Nota verde em ferramenta automática não é acessibilidade. Automação pega uma fração dos problemas; ordem de leitura, foco, rótulo e barreira cognitiva só aparecem no teste manual.
- Sem teste com tecnologia assistiva ou teclado, o estado é **não testado**, declarado no relatório — nunca "acessível" por presunção.
- HTML semântico antes de ARIA: o melhor ARIA é o que não precisou existir. Componente customizado (aba, modal, carrossel, seletor) é suspeito até prova em contrário.

## Auditoria em três passagens

1. **Automática (linha de base):** varredura tipo axe/Lighthouse nas telas e estados do escopo, não numa página só. Resultado limpo prova só o que a ferramenta avalia.
2. **Manual:** jornada completa só com teclado (alcançar tudo, foco sempre visível, sem armadilha, Esc fecha e o foco volta a quem abriu); leitor de tela nos fluxos críticos quando aplicável; zoom 200% sem quebra nem rolagem horizontal; movimento reduzido e contraste forçado sem perder função.
3. **Componente a componente:** nome acessível em todo botão e campo, erro de formulário anunciado, mudança de estado anunciada, imagem decorativa sem texto alternativo e imagem informativa com ele, tabela com cabeçalho associado.

## Critério e severidade

- Referência: WCAG 2.2 nível AA, citando critério por número e nome (ex.: 1.4.3 contraste mínimo 4,5:1, texto grande 3:1 — já é a régua desta casa).
- Severidade por impacto na pessoa, não por nível do critério: crítica bloqueia a tarefa; séria exige contorno; moderada atrapalha; menor é incômodo.
- Cada achado traz: critério, severidade, quem é afetado, onde está, evidência e correção concreta. Achado sem correção proposta não entra.

## Aplicação Montanha

- Studio e Visão do Coach: aluno e Coach com fonte grande, mão suada, pressa — alvo de toque desta master continua valendo e soma com foco visível e rótulo.
- Página de venda e revista digital: leitura em zoom, contraste do dourado sobre fundo claro conferido por número, nunca por olho.
- Vídeo e carrossel: legenda é acessibilidade, não enfeite; texto sobre imagem precisa de contraste medido.

## Descartado da fonte, com motivo

- Comandos npx de instalação direta não entram sem aprovação: ferramenta nova se audita antes, como qualquer dependência.
- Relatório gigante de conformidade fora: o formato é o enxuto acima, no padrão @eco.
