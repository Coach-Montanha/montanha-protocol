# Onboarding — Protocolo Montanha

Guia curto para quem chegou agora no repo. A referência completa é o
[`README.md`](../README.md); a diretriz operacional é [`rules/AGENTS.md`](../rules/AGENTS.md).

## Instalação

### Suíte completa (todas as 18 Master Skills)

Windows (PowerShell, 1 linha):

```powershell
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/scripts/install.ps1" -OutFile "$env:TEMP\install.ps1"; & "$env:TEMP\install.ps1"
```

Linux / macOS:

```bash
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/scripts/install.sh | bash
```

### Uma Master Skill só

```powershell
# Windows, exemplo: só a-video
& "$env:TEMP\install.ps1" -Skill a-video

# Windows, para Claude Code:
& "$env:TEMP\install.ps1" -Skill a-video -Platform claude
```

```bash
# Linux / macOS, exemplo: só a-agente
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/scripts/install.sh | bash -s a-agente
```

### Claude Code / Cursor / Windsurf / ChatGPT

- **Claude Code:** as skills ficam em `~/.claude/skills/<nome-da-skill>/SKILL.md`.
- **Cursor / Windsurf:** adicione o manifesto em `.cursor/skills/` ou referencie em `.cursorrules`.
- **ChatGPT / Claude Web:** copie [`prompts/eco-protocol.me`](../prompts/eco-protocol.me)
  nas instruções personalizadas.

## Estrutura de uma skill

```
skills/<nome-da-skill>/
├── SKILL.md    # manifesto executável (obrigatório em todas as 60 skills)
└── README.md   # documentação da skill (nas Master Skills: visão geral, satélites, instalação, exemplos)
```

O `SKILL.md` começa com frontmatter:

```markdown
---
name: <nome-da-skill>
description: <o que a skill faz, em uma frase>
---
```

## Como criar ou editar uma skill

1. Clone o repo e crie uma branch:
   ```bash
   git clone https://github.com/Coach-Montanha/montanha-protocol.git
   cd montanha-protocol
   git checkout -b feature/minha-melhoria
   ```
2. Crie `skills/<nome-da-skill>/SKILL.md` seguindo o frontmatter acima e a
   estrutura das skills existentes (veja `skills/eco/SKILL.md` como referência
   do motor mestre). Para Master Skills, crie também o `README.md` da skill e
   atualize a tabela do catálogo no [`README.md`](../README.md).
3. Siga os pilares do [`CONTRIBUTING.md`](../CONTRIBUTING.md): simplicidade
   radical, edições cirúrgicas, prova com teste (exit 0) e regra RLAUR
   (zero segredos).
4. Valide (abaixo) e abra o PR descrevendo objetivo, problema resolvido e
   economia de tokens estimada — só afirme economia medida, não inventada.

## Como validar

```bash
# Auditoria de segredos (obrigatória antes do PR)
python scripts/audit_secrets.py

# Toda skill precisa ter SKILL.md (hoje são 60/60)
ls skills/*/SKILL.md | wc -l
```

Não há CI neste repo (pendência conhecida): rode os dois comandos acima
manualmente antes de cada PR.
