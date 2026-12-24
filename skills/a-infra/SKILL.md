---
name: a-infra
description: Infraestrutura Auto-Hospedada Local, Backend Anti-SaaS (PocketBase, Hono), Docker e Deploy Gratuito 24/7 com motor @eco integrado.
---

# 🧱 `/a-infra` — Infraestrutura Auto-Hospedada, Backend Anti-SaaS & Deploy 24/7

O **`/a-infra`** é a central de arquitetura de servidores locais, microsserviços ultrarrápidos e deploy econômico com custos mínimos ou zero do Ecossistema Montanha.
Funde oficialmente **19 skills satélites**: `pocketbase`, `hono`, `matriz-anti-saas`, `minimind`, `oracle-cloud-vps`, `docker-app-runner`, `load-testing-k6`, `pake-desktop`, `litpage`, `ghost-cms`, `open-webui`, `immich`, `free-llm-hub`, `omniroute-gateway`, `opentune-music`, `canary-deploy`, `vibe-production-checklist`, `context7`, `headroom`.

---

## ⚡ Motor `@eco` & Filosofia Anti-SaaS
- **Preferência por Binários Únicos**: Prioridade para soluções auto-hospedadas locais (`PocketBase`, `Hono`, `SQLite`, `Caddy`) que eliminam custos mensais recorrentes de terceiros (Supabase, Firebase, Auth0).
- **Zero Alucinação em Stacks Modernas (`context7`)**: Consulta automática de documentação versionada exata para PocketBase, Hono, Docker e Playwright.
- **Compressão de Tool Outputs e Logs (`headroom`)**: Compressão SmartCrusher de respostas JSON volumosas e logs de containers (60–95% de economia de tokens).
- **Validação Empírica de Performance (`load-testing-k6`)**: Toda nova rota ou API é submetida a micro-benchmarks de carga antes de ser promovida para produção.

---

## 🧬 Componentes de Infraestrutura Fundidos

1. **Backends Ultrarrápidos em Web Standards (`hono`, `pocketbase`)**:
   - Rotas, webhooks de pagamento Pix e APIs com latência sub-milissegundo consumindo menos de 50MB de RAM.
2. **Hospedagem Gratuita 24/7 (`oracle-cloud-vps` & `gcp-always-free`)**:
   - **Oracle Cloud:** Instâncias gratuitas permanentes (até 4 OCPUs ARM e 24GB de RAM).
   - **Google Cloud Always Free (regiões EUA):** 1 VM `e2-micro` + 30 GB disco, Cloud Run (2M req/mês), BigQuery (1 TB/mês) e 5 GB Storage — configurar **alerta de gastos** obrigatório.
3. **Hub Agregador de Cotas de IA Gratuitas (`free-llm-hub`)**:
   - Acesso a mais de 600 modelos de ponta sem custo de tokens para raciocínio contínuo do ecossistema.
4. **Micro-Modelos Locais de Linguagem (`minimind`)**:
   - Treinamento e inferência local de micro-LLMs (26M a 104M) para tarefas de classificação rápida sem depender de internet.
5. **Streaming & Áudio Anti-SaaS (`opentune-music`)**:
   - Player e reprodutor com letras sincronizadas LRCLIB, equalizador AutoEq e normalização de volume EBU R128.
6. **Acervo Audiovisual Self-Hosted (`immich`)**:
   - Gestão privada de fotos e vídeos via Docker Compose para B-rolls e registros de alunos (substituto Anti-SaaS do Google Fotos).
7. **Utilitários Nativos em Rust (`OpenIDEA` & `SectorForge`)**:
   - **`OpenIDEA` (`v0.1.57`):** IDE leve em Rust (~169 MB RAM, abertura < 1s) ideal para notebooks com pouca memória.
   - **`SectorForge`:** Recuperador portátil de arquivos em HDs/HDDs (`SectorForge-windows-x64.exe` / `sf-cli`).
8. **PaaS Self-Hosted & Edge Free Tier (`Coolify` & `Cloudflare Workers + D1`)**:
   - **`Coolify` (Apache-2.0):** Alternativa self-hosted ao Vercel/Heroku com push-to-deploy HTTPS e 1-clique para Postgres, MongoDB e Redis.
   - **`Cloudflare Workers + D1`:** Plano gratuito com 100 mil reqs/dia + banco SQLite D1 (5 GB, 100 mil linhas gravadas/dia) via `wrangler` em 4 comandos.
9. **Automação Desktop, Scripts em UI & LLM Local Híbrida (`Windmill`, `Strata`, `AIO Sandbox`, `Base dos Dados`)**:
   - **`Windmill` (`windmill-labs/windmill`):** Transforma scripts Python/TS/Go/Bash em painéis com formulário, webhook e agendamento via Docker Compose.
   - **`AIO Sandbox`:** Container Docker completo (navegador, terminal, editor, Jupyter) para agentes rodarem em segundo plano.
   - **`Strata` (`Niko1221/Strata`, MIT):** Divide modelos grandes (ex.: 35B/Qwen4) entre GPU (a partir de 6 GB VRAM) e RAM local.
   - **Utilitários Open-Source Zero-Custo:** `LocalSend` (transferência LAN), `RustDesk` (acesso remoto), `KeePassXC` (cofre local), `PowerToys` e **Base dos Dados + BigQuery Free (1 TB/mês)** para dados públicos BR (IBGE/INEP/TSE/SUS).
10. **Auditoria & Otimização Windows Replicável (`pc_audit.ps1` + `WinUtil` + `BCU` + `AtlasOS`)**:
   - **Diagnóstico Rápido Sem Travamento**: Rodar `powershell -ExecutionPolicy Bypass -File skills/a-infra/scripts/pc_audit.ps1` para mapear RAM livre, processos pesados, startup, pagefile, Win32 duplicados/pesados via registro, Appx bloatware e Temp/Downloads/Desktop.
   - **`ChrisTitusTech/winutil` (`winutil.ps1`):** Limpa telemetria, serviços supérfluos e ajusta plano de energia em Windows 10/11 (preferir tweaks *Standard* sem desativar segurança crítica em máquina de trabalho).
   - **`Klocman/Bulk-Crap-Uninstaller` (BCU):** Desinstalação em lote de programas duplicados/pesados e limpeza de sobras de registro (portátil em `Pasta de Programas e Apps\PC-Optimizer\BCU\`).
   - **`Atlas-OS/Atlas` (Playbook AME Wizard):** Reduz consumo de RAM e processos em segundo plano, porém exige backup completo, >15 GB livres em `C:` e aprovação humana explícita (nunca rodar automaticamente em máquina de produção).
11. **OmniRoute Security, Limites Reais & Anti-SaaS Doméstico (`cheaper-inference/OmniRoute`, MIT)**:
   - **Segurança & ToS**: Sempre vincular a `127.0.0.1` (`$env:OMNIROUTE_SERVER_HOST="127.0.0.1"; omniroute`) e trocar senha padrão `CHANGEME`; **nunca** ativar `AgentBridge` (altera `hosts`/CA raiz) nem provedor `agy` fora do runtime oficial.
   - **Limites Reais (~90M tokens/mês contínuos)**: Groq (`30 RPM`, `1.000 RPD`, `8k TPM`, `200k TPD` com tool calling), OpenRouter (`20 RPM`, `50 RPD`, `1.000 RPD` após compra única US$10), Cloudflare (`10k Neurons/dia`), Google AI Studio (zero dados de clientes no free tier). Antigravity Python SDK (`LocalOpenAIAgentConfig`) conecta em `http://127.0.0.1:20128/v1`.
   - **Padrão Dispositivos/Home (`CLAUDE.md + .env + LOG.md`)**: Exigir plano numerado + comando de rollback antes de alterar qualquer aparelho; utilitários anti-SaaS locais: `AdGuard Home`, `Stirling-PDF`, `Actual Budget`, `Umami`.
