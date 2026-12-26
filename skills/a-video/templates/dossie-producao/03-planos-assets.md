# 03 — Planos, assets e prompts

Um plano por linha do roteiro que precisa de imagem ou clipe. Cada plano
carrega o prompt exato que será enviado — montado com os blocos da bíblia
(`02`) copiados verbatim + a ação daquele plano. Um movimento simples por
clipe.

| Plano | Tempo no roteiro | Ação (um movimento) | Tipo | Asset de origem | Previz? |
|---|---|---|---|---|---|
| P01 | 0–3s | <ação> | <gerado / código / FMC / foto> | <arquivo> | <não / sim: motivo> |
| P02 | … | … | … | … | … |

## Prompts (exatamente como enviados)

### P01 — <nome curto>
```text
<prompt completo, com os blocos da bíblia verbatim>
```
- Ferramenta: <mídia interna / código / FreeMoCap / externa autorizada no 01>
- Parâmetros: <formato 9:16, duração, seed/versão se houver>

### P02 — <nome curto>
```text
<prompt completo>
```
- Ferramenta:
- Parâmetros:

## Previz (só plano difícil)

Preenchido apenas quando o plano tem movimento complexo, sincronia fina ou
risco alto de reprovação. Plano simples não ganha previz.

| Plano | Por que é difícil | Previz feito (arquivo) | Decisão |
|---|---|---|---|
| | | | <segue / ajusta prompt / troca o plano> |

## Assets reunidos

| Arquivo em `assets/` | O que é | Origem/licença | Usado em |
|---|---|---|---|
| | | | |

Asset de terceiro só entra com licença registrada; arte de criador terceiro
nunca entra — da referência aproveita-se o modelo, não a arte.
