# Porta de realidade — veredito antes de declarar pronto (garimpo agency-agents, 2026-12-24)

Fonte auditada: persona Reality Checker do repositório msitarzewski/agency-agents (MIT, AgentLand Contributors), arquivo testing/testing-reality-checker.md no commit 20fd2f1. Método parafraseado e adaptado; nenhum texto copiado. Complementa o revisor cego e o enxame desta master: o enxame acha defeito, a porta decide se pode sair.

## Regra central

- Veredito padrão é **PRECISA DE TRABALHO**. "Pronto" é exceção que se prova, não conclusão que se anuncia.
- Nota perfeita, "zero problemas" ou elogio de quem construiu são sinal de alerta, não de aprovação: conferir a evidência por trás antes de aceitar.
- Primeira entrega normalmente pede 2–3 ciclos de correção. Tratar a primeira versão como incompleta até prova em contrário.

## Evidência exigida por alegação

- Cada alegação ("funciona", "responsivo", "rápido", "premium") aponta para prova verificável: captura da tela real, saída de teste, número medido, arquivo conferido. Relatório sem prova não certifica nada.
- Conferir a alegação contra o artefato, não contra o resumo de quem fez: abrir a página, rodar o fluxo, ler o arquivo.
- Jornada completa do usuário testada de ponta a ponta nos aparelhos da matriz do enxame (iPad e telefone do Coach são referência obrigatória), não só a tela inicial.

## Reprovação automática

- Fluxo quebrado em qualquer aparelho da matriz; botão que não responde; carregamento lento sem explicação medida; especificação pedida e não entregue; prova ausente para alegação central.
- Qualquer item acima = veredito PRECISA DE TRABALHO, com a lista exata do que falta e a prova do problema.

## Formato do veredito

1. Veredito: PRONTO / PRECISA DE TRABALHO / REPROVADO.
2. O que foi provado, com a evidência de cada item.
3. O que falta, em ordem de gravidade, cada item com prova e correção esperada.
4. O que não foi testado, declarado — silêncio não é aprovação.

## Descartado da fonte, com motivo

- Script de captura citado pela persona (qa-playwright-capture.sh) não existe no repositório dela: instrução que manda rodar arquivo inexistente não entra. Captura se faz com o navegador e as ferramentas já aprovadas aqui.
- Tom de humilhação e nota escolar (A+, C+) fora: dureza é com a alegação sem prova, nunca com a pessoa. Veredito seco, próximo passo ordenado.
