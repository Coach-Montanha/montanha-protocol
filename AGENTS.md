# AGENTS.md — Protocolo Montanha (guia de entrada)

> Este arquivo é só a porta de entrada. A diretriz operacional completa vive em
> [`rules/AGENTS.md`](rules/AGENTS.md) — leia aquele arquivo antes de trabalhar
> no repo. Não duplique as regras aqui: se houver divergência, vale `rules/AGENTS.md`.

## O que é este repo

Framework de ultra-eficiência (`@eco` / `@montanha`) para assistentes de IA
(Antigravity, Claude Code, Cursor, Windsurf, ChatGPT): 18 Master Skills (`/a-*`)
e 60 skills no total em `skills/`, cada uma com `SKILL.md`. Licença MIT.

## Onde está cada coisa

| Caminho | O que é |
|---|---|
| [`README.md`](README.md) | Visão geral, catálogo das 18 Master Skills, instalação |
| [`rules/AGENTS.md`](rules/AGENTS.md) | Diretriz global `@eco`: roteamento, padrões de entrega, hubs mestres |
| [`docs/onboarding.md`](docs/onboarding.md) | Instalação, como criar/editar uma skill, como validar |
| [`skills/`](skills/) | As 60 skills — cada pasta tem `SKILL.md` (manifesto) e, nas Master Skills, `README.md` |
| [`SKILL.md`](SKILL.md) | Manifesto da skill `eco` (o motor mestre) |
| [`scripts/`](scripts/) | `install.sh`, `install.ps1`, `audit_secrets.py`, `generate_master_readmes.py`, `trim_output.py` |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Pilares, estrutura de skill, fluxo de PR |
| [`SECURITY.md`](SECURITY.md) | Regra RLAUR (zero segredos versionados) |
| [`plugin.json`](plugin.json) | Manifesto do plugin — **incompleto (só `name`); ver pendência no PR** |
| [`prompts/eco-protocol.me`](prompts/eco-protocol.me) | Instruções personalizadas para ChatGPT/Claude Web |

## Regras mínimas (o detalhe está em `rules/AGENTS.md`)

- **Segurança (RLAUR):** nunca commitar chave de API, senha ou dado pessoal.
  Rode `python scripts/audit_secrets.py` antes de abrir PR.
- **Edições cirúrgicas:** altere só as linhas necessárias; preserve o contexto.
- **Prova (stop-the-line):** todo PR acompanha evidência de teste com exit 0.
- **Não inventar telemetria:** números de economia de tokens só com medição real.

## Validação rápida

```bash
python scripts/audit_secrets.py
ls skills/*/SKILL.md | wc -l   # deve ser 60
```

Não há CI neste repo (pendência conhecida): a validação acima é manual, antes de cada PR.
