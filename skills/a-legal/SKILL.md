---
name: a-legal
description: Triagem Juridica sob a Legislacao Brasileira, Conformidade LGPD para Web Apps e Orquestracao de Pagamentos Pix com motor @eco integrado.
---

# ⚖️ `/a-legal` — Triagem Jurídica sob a Legislação Brasileira & Conformidade LGPD

O **`/a-legal`** é a central de segurança jurídica, elaboração de termos de serviço, triagem de contratos comerciais e adequação à Lei Geral de Proteção de Dados (LGPD) no Brasil.
Funde oficialmente **4 skills satélites**: `legal-brazil`, `lgpd-web-compliance`, `hyperswitch-gateway`, `leis-brasil` (`ctresb/leis`).

---

## ⚡ Motor `@eco` & Conformidade Local
- **Consulta Fiel à Legislação (`leis-brasil` / `ctresb/leis`)**:
  - Consulta direta a artigos exatos da Constituição, Código Civil, CDC, CLT e LGPD via `raw.githubusercontent.com/ctresb/leis/main/...` ou GitHub API (com link de fonte oficial no cabeçalho).
  - **Regra Anti-Bloat:** Proibido clonar o repositório completo (~133,8 GB); usar estritamente leitura cirúrgica por URL/API.
- **Código Civil, CDC e CLT / LC 150/2015 (Trabalho Doméstico & Escala 5x2 — EC 141/2026)**:
  - **EC 141/2026 & Decreto nº 13.173/2026 (Escala 5x2 obrigatória)**: 2 dias de repouso semanal remunerado (máx. 6 dias consecutivos) sem redução salarial.
    - **Fase 1 (16/12/2026 a 15/12/2027)**: teto de **42h/semana** (ex.: 5×8h = 40h/sem; até 8h24/dia apenas com acordo de compensação; teto mensal 12x36 = 180h).
    - **Fase 2 (a partir de 16/12/2027)**: teto definitivo de **40h/semana** (5×8h).
  - **LC 150/2015 (Empregados Domésticos)**: limite diário padrão de 8h (máx. +2h extras/dia, art. 2º); escala 12x36 mediante acordo escrito (art. 10); intervalo intrajornada obrigatório (`0 min` até 4h; `15 min` de 4h a 6h; `1h a 2h` acima de 6h ou `30 min` com acordo escrito, art. 13); registro de ponto obrigatório (art. 12).
  - Análise de contratos de prestação de serviços de consultoria esportiva, termos de personal trainer e parcerias comerciais.
- **Checklist LGPD para Web Apps (`lgpd-web-compliance`)**:
  - Banner de consentimento de cookies não obstrutivo.
  - Termos de Uso e Política de Privacidade claros com indicação de base legal (Consentimento / Execução de Contrato).
  - Canal direto do titular de dados para exclusão de conta e dados pessoais.
- **Pagamentos Pix Diretos (`hyperswitch-gateway`)**:
  - Orquestração de recebimentos sem intermediação de gateways que cobram taxas percentuais abusivas sobre assinaturas.
- **Calculadoras Oficiais da Reforma Tributária (Receita Federal — GitHub Open-Source)**:
  - Consultar/rodar os 3 repositórios abertos da Receita Federal (Regime Regular CBS/IBS/IS, Simples Nacional e DANFSe) para simular cenários e comparar com o sistema atual **sempre validando a classificação fiscal com contador**.
