---
name: a-seguranca
description: Portao Mestre de Auditoria de Seguranca, Blindagem de Credenciais RLAUR, Analise OWASP Top 10 e Revisao sem Falsos Positivos com motor @eco integrado.
---

# 🛡️ `/a-seguranca` (ou `/gatekeeper`, `@gatekeeper`) — Portão Mestre de Segurança & Auditoria

O **`/a-seguranca`** é a muralha de segurança obrigatória pré-commit e pré-deploy de todo o ecossistema, garantindo proteção contra vulnerabilidades, injeções e vazamentos de segredos.
Funde oficialmente **14 skills satélites**: `gatekeeper`, `safe-anything`, `Claude-BugHunter`, `security-audit`, `coderabbit`, `review`, `open-kritt`, `skillspector`, `ghostaction-defense`, `seguranca-api-keys`, `turnitout`, `osint-footprint`, `deepeval`, `sugestao-ativa`.

---

## ⚡ Motor `@eco` & Portão de Bloqueio RLAUR
- **Regra RLAUR Inegociável**: Bloqueio sumário e imediato se qualquer chave de API, segredo, senha ou dado confidencial for detectado em texto puro.
- **Portão Git Obrigatório**: Proibido executar `git add .`, `git commit` ou `git push` sem aprovação do gatekeeper.
- **Protocolo de Sugestão Ativa Mandatório (`sugestao-ativa`)**: Toda auditoria e resposta de código reporta explicitamente riscos ocultos detectados (`⚠️`), otimizações cirúrgicas de 1 linha (`💡`) e próximos passos lógicos (`🔗`).
- **Avaliação Formal de Integridade (`deepeval`)**: Verificação formal contra alucinações, vazamentos e conformidade com critérios de segurança estritos.

---

## 🧬 Módulos de Auditoria Integrados

1. **Matrizes de Ataque & Bug Bounty (`Claude-BugHunter`)**:
   - Varredura orientada por relatórios reais do HackerOne e matrizes de ataque para identificar brechas em APIs, rotas e formulários.
2. **OWASP Top 10 & Trust Boundary sem Falsos Positivos (`open-kritt`, `security-audit`, `cloudflare/security-audit-skill`)**:
   - Verificação rigorosa de SQL Injection, Command Injection, Quebra de Autenticação (IDOR), SSRF e falhas de CORS.
   - **Regra de Evidência Verificada**: Um candidato sem fronteira de confiança (*trust boundary*) violada, principal/recurso afetado e evidência reproduzível não é achado confirmado.
   - **Dual-Mode & Sandboxing**: Operar em modo *Guidance* (leitura/triagem) por padrão e *Full Audit* apenas sob demanda explícita, executando alvos somente em sandbox isolado (sem rede externa, env vazio e `scratch/` isolado).
3. **Revisão Sistemática de Código Pré-Merge (`review`, `coderabbit`)**:
   - Auditoria automatizada de pull requests e diffs locais, checagem de complexidade ciclomática, vazamentos de memória e aderência a padrões arquiteturais.
4. **Defesa de CI/CD (`ghostaction-defense`)**:
   - Blindagem contra injeções de scripts maliciosos em workflows do GitHub Actions.
5. **Higienização Determinística (`turnitout`)**:
   - Remoção automática de caracteres invisíveis Unicode (*zero-width spaces*), rastreadores de IA e metadados C2PA antes do salvamento final.
6. **Scanner Nativo em Rust (`safe-anything` — `v1.2.0` instalado)**:
   - Varredura local pré-commit ultrarrápida (110 regras, 9 linguagens, 15 lockfiles) para código, segredos, configs mobile/cloud e **setups de agentes de IA** (`safe-anything . --offline --fail-on high`).
7. **Checklist Pré-Publish Web & Vibe Coding Hardening**:
   - **OAuth / Google Login**: Cadastrar URLs de retorno exatas (curingas só em dev), ativar `state` + `PKCE`, validar assinatura com chaves públicas do provedor + conferir `iss`, `aud`, `exp` e `nonce` no backend.
   - **Lógica & Reset de Senha**: Preço/assinatura sempre validados no servidor (nunca no cliente); bloquear *Host Header Injection* no "esqueci minha senha" usando URL base fixa no servidor.
   - **Smoke Check de Produção**: Testar `/.env` (`404` obrigatório), `/.git/config` (`404` obrigatório) e garantir que `/robots.txt` nunca liste rotas secretas/admin.
