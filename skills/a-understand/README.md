# 🧠 `/a-understand` — Cartografia de Codebases, Grafos AST & Inspeção Remota

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-understand`

---

## 📋 Visão Geral

Hub mestre de compreensão profunda de arquitetura de software, geração de grafos de conhecimento de código (AST), mapeamento de fluxos de domínio e auditoria cirúrgica de repositórios remotos sem necessidade de clone.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (14 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`understand`**: Análise de codebase e geração de grafo interativo de nós e relacionamentos.
- **`understand-chat`**: Interface de perguntas e respostas contextualizada no grafo de conhecimento do projeto.
- **`understand-dashboard`**: Painel web interativo local para navegação visual da arquitetura da aplicação.
- **`understand-diff`**: Análise do blast radius de pull requests, identificando módulos impactados.
- **`understand-domain`**: Extração de jornadas de negócio de ponta a ponta a partir do código.
- **`understand-explain`**: Explicação cirúrgica de funções complexas com mapeamento de dependências.
- **`understand-figma`**: Integração de design tokens e telas do Figma diretamente ao grafo do código.
- **`understand-knowledge`**: Extração de entidades e criação de grafos conceituais a partir de bases Markdown.
- **`understand-onboard`**: Geração de guias acelerados de onboarding para novos engenheiros na codebase.
- **`auto-ontology`**: Framework da NVIDIA para construção de ontologias semânticas determinísticas.
- **`code-floorplan`**: Mapeamento em planta baixa arquitetural (Setores, Motores, Persistência, Pontes).
- **`git-url-tricks`**: Inspeção remota de repositórios no GitHub usando atalhos github.dev, .diff e raw.
- **`sequential-thinking`**: Decomposição sequencial de hipóteses de impacto antes de refatorar código.
- **`context7`**: Injeção automática de documentação precisa e versionada das bibliotecas do projeto.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-understand/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-understand\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-understand
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-understand/SKILL.md -o ~/.gemini/config/skills/a-understand/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-understand
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-understand/SKILL.md -o ~/.claude/skills/a-understand/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-understand` ou pedir a tarefa diretamente:
```text
Mapeie a arquitetura deste projeto, identifique onde a camada de domínio se conecta com o banco e gere o diagrama de fluxo.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Node.js (para o dashboard visual).
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
