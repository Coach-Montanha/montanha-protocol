# Dossiê de produção por peça — modelo enxuto em 4 arquivos

Aprovado pelo Coach em 2026-12-26. Origem: referência externa de cadeia de
agentes em que cada etapa entrega um arquivo `.md` nomeado. Triagem: a isca
de comentário e as ferramentas de geração pagas por crédito da referência
foram descartadas; os 8 agentes genéricos também, porque duplicariam o
sistema já existente (master skills, subagentes, HANDOFF, enxame de testes,
QA visual). O que ficou é só a ideia útil: **cada peça tem um dossiê próprio,
em 4 arquivos, que qualquer executor lê e continua sem depender da conversa**.

## Estrutura de pasta por produção

Cada peça (Reels, SVideo, carrossel com geração, whiteboard) ganha uma pasta
própria, nomeada por data e pauta curta:

```text
producoes/AAAA-MM-DD-pauta-curta/
  01-plano.md          # o que é a peça e o roteiro aprovado
  02-biblia-visual.md  # personagem, cena, rosto, estilo — a fonte de consistência
  03-planos-assets.md  # lista de planos, assets e prompts de imagem/vídeo
  04-takes-qa.md       # takes gerados, aprovados/reprovados com motivo, QA final
  assets/              # imagens, clipes, áudio e renders da peça
  takes/               # takes brutos gerados, nomeados por plano e versão
```

Copie os 4 modelos desta pasta para a pasta da produção e preencha. Peça
simples sem geração (só edição em código) pode usar só `01` e `04`.

## Quem preenche

- **Muse coordena**: abre a pasta, preenche o `01-plano.md`, aprova o roteiro
  com o Coach, distribui os papéis, confere o QA e fecha a peça.
- **Subagentes executam papel por papel**: cada subagente recebe um arquivo
  do dossiê como tarefa e devolve o mesmo arquivo preenchido/atualizado —
  bíblia visual, planos+assets ou takes+QA. Ninguém trabalha "de memória":
  o que não está no dossiê, não existe para o próximo papel.
- **No Montanha Antigravity** (notebook do Coach): os mesmos papéis são
  exercidos pelas master skills deste repositório — `a-video` dirige,
  `a-conteudo` escreve, `a-impeccable` audita o visual, `a-healing` verifica.
  O dossiê é o artefato compartilhado entre Muse e Antigravity: quem retoma a
  peça lê os 4 arquivos e sabe exatamente onde ela parou.

## Regras que valem para os 4 arquivos

1. **Roteiro aprovado antes de gerar** (protocolo assertivo): nenhum take é
   gerado com o `01-plano.md` sem a marca de aprovação do Coach. Cota de
   geração é finita; gastar take em roteiro não aprovado é proibido.
2. **Um movimento simples por clipe**, prompt padrão fixo da casa, salvar o
   take antes de regenerar.
3. **Consistência vem da bíblia** (`02`): personagem, rosto, roupa, cena e
   luz são descritos uma vez e copiados verbatim para cada prompt no `03`.
   Mudou a bíblia, registra a mudança e a data — nunca muda em silêncio.
4. **Todo take é registrado** no `04`, aprovado ou reprovado, com o motivo em
   uma linha. Take reprovado não se apaga do registro: é ele que impede
   repetir o mesmo erro e gastar cota de novo.
5. **Prompt usado fica escrito** no `03`/`04` exatamente como foi enviado.
   Sem prompt registrado, o take aprovado não é reproduzível.
6. **Previz só quando o plano é difícil**: pré-visualização (quadro parado,
   esboço ou render barato em código) entra apenas para plano com movimento
   complexo, sincronia fina ou risco alto de reprovação. Plano simples vai
   direto ao take — previz em tudo é custo sem retorno.
7. **Geração é interna**: ferramentas da casa (mídia do Muse, código,
   FreeMoCap para movimento real). Ferramenta externa paga por crédito só
   com autorização explícita do Coach para aquela peça, registrada no `01`.
8. **QA antes de apresentar**: o `04` fecha com a conferência visual da peça
   pronta (arquivo abre, duração, sincronia legenda×narração, texto fora do
   rosto, capa no padrão da grade). Sem QA marcado, a peça não é apresentada
   como pronta nem postada.
