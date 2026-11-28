# ⚖️ `/a-legal` — Triagem Jurídica sob Legislação Brasileira, LGPD & Pix

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-legal`

---

## 📋 Visão Geral

Assessoria e triagem jurídica preventiva orientada pelas leis brasileiras (Código Civil, CDC, LGPD), elaboração de termos de serviço seguros e roteamento de pagamentos Pix direto sem intermediários caros.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (3 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`legal-brazil`**: Triagem rápida de contratos, termos comerciais, acordos de sócios e parcerias.
- **`lgpd-web-compliance`**: Checklist de auditoria jurídica de conformidade LGPD, banners de cookies e retenção de dados.
- **`hyperswitch-gateway`**: Roteador de pagamentos open-source (Juspay Hyperswitch) para conexão direta com adquirentes e Pix.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-legal/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-legal\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-legal
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-legal/SKILL.md -o ~/.gemini/config/skills/a-legal/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-legal
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-legal/SKILL.md -o ~/.claude/skills/a-legal/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-legal` ou pedir a tarefa diretamente:
```text
Analise esta cláusula de rescisão de consultoria esportiva e adeque às normas do Código de Defesa do Consumidor brasileiro.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Zero dependências externas.
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
