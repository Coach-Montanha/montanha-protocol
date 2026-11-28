# 🤝 `/a-atendimento` — Máquina de Vendas Consultivas, Growth & Anti-Churn

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: `/a-atendimento`

---

## 📋 Visão Geral

Central de conversão comercial de alta performance no WhatsApp, vendas consultivas de alto valor (high-ticket) com SPIN Selling, growth marketing (CRO), links inteligentes rastreados e retenção ativa anti-churn.

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas (10 Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

- **`spin-selling-fitness`**: Script consultivo estruturado em 4 etapas: Situação, Problema, Implicação e Necessidade de Solução.
- **`personal-trainer-prompts`**: Roteiros dinâmicos de atendimento humanizado e recuperação empática de alunos inativos.
- **`playbook-prompts-personal-trainer`**: Playbook operacional de vendas, onboarding e retenção contínua para consultorias.
- **`automatizar-whatsapp-seguro`**: Protocolo anti-banimento da Meta com intervalos humanizados (2.5s a 7s) e rotação de sinônimos.
- **`prospeccao-b2b`**: Mapeamento e abordagem de parcerias estratégicas locais, clínicas e empresas corporativas.
- **`marketing-growth`**: Revisão de taxa de conversão (CRO), testes A/B de headline e otimização de páginas de captura.
- **`criar-link`**: Geração e encurtamento instantâneo de links com parâmetros UTM de rastreamento de campanhas.
- **`zapfast`**: Cliente nativo de WhatsApp em Rust consumindo apenas ~200MB de RAM.
- **`configurar-httpsms`**: Gateway de SMS local via aparelho Android físico com custo zero de mensalidade.
- **`openreply`**: Automação e qualificação de leads nos comentários e mensagens diretas do Instagram.

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-atendimento/SKILL.md"
$dest = "$HOME\.gemini\config\skills\a-atendimento\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/a-atendimento
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-atendimento/SKILL.md -o ~/.gemini/config/skills/a-atendimento/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/a-atendimento
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/a-atendimento/SKILL.md -o ~/.claude/skills/a-atendimento/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `/a-atendimento` ou pedir a tarefa diretamente:
```text
Monte uma abordagem de recuperação para 15 alunos que não aparecem no box há mais de duas semanas sem parecer cobrança chata.
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: Conta ativa no WhatsApp ou cliente zapfast configurado.
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
