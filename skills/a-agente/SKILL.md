---
name: a-agente
description: Hub Mestre de Orquestracao Multiagente, Swarms Autonomos, Roteamento Multi-Modelo e Motores de IA Locais e Gratuitos com motor @eco integrado.
---

# 🤖 `/a-agente` (ou `@agente`) — Hub Mestre de Multiagentes, Swarms & Motores de IA

O **`/a-agente`** é a central de comando para governança e orquestração de enxames de agentes autônomos (Swarms), hierarquias organizacionais de IA, roteamento concorrente de múltiplos LLMs, motores neurais locais e cotas gratuitas.

Funde oficialmente **11 skills satélites**: `paperclip-ai`, `godmode`, `free-llm-hub`, `airllm-engine`, `needle`, `nano-agent-harness`, `hermes-agent`, `roast-room`, `xai`, `configurar-assistente-telegram`, `agendar-rotinas-assistente`.

---

## ⚡ Motor `@eco` & Eficiência de Inferência
- **Roteamento Híbrido Concorrente**: Despacha tarefas para os modelos com melhor custo-benefício (OpenRouter Free, UnoRouter, Freebuff, Groq Llama 3.3 70B e Gemini Flash) sem consumir cotas pagas desnecessariamente.
- **Inferência Local com Baixa VRAM (`airllm-engine`)**: Permite rodar modelos massivos de 70B parâmetros em laptops comuns (4GB de VRAM) lendo pesos camada por camada direto do SSD.
- **Roteamento Neural Instantâneo (`needle`)**: Classificação determinística de intenções e chamadas de ferramentas a zero latência sem chamadas caras a LLMs externos.

---

## 🧬 Metodologias & Módulos Fundidos

### 1. Hierarquia Organizacional de Agentes (`paperclip-ai`)
- Estruturação de papéis autônomos: **CEO** (visão estratégica), **CTO** (arquitetura e qualidade), **Dev** (implementação cirúrgica), **Copywriter** (editorial e conversão) e **Reviewer** (auditoria cega).
- Teto de gastos (*Budget Caps*) rígido por agente para evitar loops infinitos e vazamento de tokens.
- **Execução Paralela Segura (Agnóstica de Modelo / Hydrogen-Ready)**:
  - *Ownership Único por Arquivo*: Em `/swarm` ou subagentes paralelos, cada arquivo editado tem **1 único dono** (ou usa `workspace: "share"` com merge antes de encerrar).
  - *Proporção `2–4 : 1`*: 1 Verificador frio (somente-leitura/testes) auditando a entrega de 2 a 4 workers implementadores.
  - *Contrato de Build (5 linhas em `BUILD.md`)* apenas em tarefas grandes: Resultado, Entradas, Restrições, Dono por arquivo e Prova (comandos + aceite).

### 2. Multi-Modelo Concorrente no Estilo Godmode (`godmode`)
- Disparo paralelo da mesma solicitação para múltiplos modelos de ponta simultaneamente (Gemini, DeepSeek R1, GPT-4o, LLaMA 3.3 via UnoRouter/OpenRouter).
- Comparação de divergências, síntese automática do melhor resultado e eliminação de alucinações individuais por consenso.

### 3. Harness Minimalista sem Frameworks Pesados (`nano-agent-harness` + `learn-claude-code`)
- Implementação em Python/Bash puro (referência `shareAI-lab/learn-claude-code`, MIT) sem dependências pesadas de LangChain ou CrewAI.
- Controle total de estado, histórico de chat, loop mínimo de tool-calling e execução assíncrona orientada por arquivos.

### 4. Conselho Consultivo & Clientes Sintéticos (`roast-room`, `Founder Skill`)
- Submissão de propostas, produtos e decisões arquiteturais a uma banca de 7 personas críticas — ou **100 clientes sintéticos** com perfis e orçamentos distintos (`Founder Skill`) — para identificar pontos cegos antes do lançamento.
- **Higiene de Prompt & Spec-First (`Spec Kit`, `Will Steuk`)**: Nunca acumular regras contraditórias em prompts longos (cada regra conflitante derruba precisão lógica); especificar requisitos antes de codar e testar a cada mudança.
- **Loop Auto-Corretivo (Karpathy / `Our Free Model`)**: Entregar objetivo fechado para que o agente revise as próprias saídas e corrija falhas em rodadas iterativas; usar agregadores open-source (`Our Free Model`) para alternância automática entre provedores gratuitos sem interromper o loop.
- **Revisão Cega (*Blind Review*) & Catálogo `agency-agents` (`msitarzewski/agency-agents`, MIT)**:
  - O revisor somente-leitura **nunca** vê o raciocínio do produtor (evita viés de confirmação); retorna apenas *aprovado / reprovado com motivo / escalar para humano*.
  - Ao usar `agency-agents` (283 agentes MIT), travar o `Agents Orchestrator` em máx. **3 tentativas** por tarefa e instruir o `Reality Checker` a capturar `npx playwright screenshot` em `390px` e `1440px` (nunca `./qa-playwright-capture.sh`).
- **Modo Professor (`/output-style learning`)**: Quando o objetivo for aprender, o agente faz o boilerplate e delega o núcleo lógico ao usuário para revisão ativa.

### 5. Explicabilidade Profunda / Caixa de Vidro (`xai`)
- Força a exposição minuciosa e auditável da cadeia de raciocínio lógico (CoT estruturado), justificando cada escolha técnica e decisão sem opacidade.

### 6. Agentes Proativos & Gateway Multi-Canal (`hermes-agent` `v1.0.4`, `configurar-assistente-telegram`, `agendar-rotinas-assistente`)
- Criação de assistentes conectados ao WhatsApp, Telegram, Google Calendar e e-mail com loop fechado de aprendizado, memória curada pelo agente e rotinas agendadas proativas.
- **Limites Reais (`Hermes` + `Ollama` + `Composio`)**: Tool-calling local confiável exige ~32 GB RAM (8 GB falha em ferramentas); preferir **Telegram** (oficial, zero banimento) ou **API Oficial Meta** em vez de emulação não oficial de WhatsApp Web.

---

## 🎯 Quando Acionar
- Sempre que precisar orquestrar uma equipe de agentes para resolver problemas multidisciplinares.
- Para rodar benchmarks multi-modelo simultâneos ou buscar consenso entre LLMs.
- Para configurar assistentes de IA autônomos em mensageiros (Telegram/WhatsApp) ou rotinas agendadas.
- Para rodar inferência de modelos 70B localmente sem GPUs de datacenter.
