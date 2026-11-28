# 🛡️ Política de Segurança da Informação — Protocolo Montanha

A segurança e a privacidade da informação são **princípios inegociáveis e incondicionais** do Protocolo Montanha. 

---

## 🔒 Diretriz RLAUR (Restrição Local Absoluta de Usuário e Recursos)

Todo o ecossistema opera sob a regra de blindagem estrita:

1. **Zero Armazenamento de Segredos**:
   - É terminantemente proibido versionar, armazenar ou expor no repositório chaves de API, senhas, tokens de autenticação (`Bearer`, `JWT`), números de telefone pessoais, credenciais bancárias ou CPFs.
   - Qualquer necessidade de configuração deve ser realizada via **variáveis de ambiente locais** (`.env` explicitamente ignorado pelo `.gitignore`) ou entradas de prompt temporárias em runtime.

2. **Sanitização Determinística de Saídas (`/a-seguranca` / `turnitout`)**:
   - Todo arquivo ou código processado pelo ecossistema passa por filtros determinísticos para remoção de metadados invisíveis de IA, caracteres zero-width (`\u200b`), metadados C2PA e dados identificáveis antes de qualquer persistência.

3. **Execução Local & Offline First**:
   - Ferramentas pesadas (FFmpeg, Whisper, PocketBase, SQLite, ADB, Playwright no Edge) rodam prioritariamente na máquina local do usuário, sem transmissão de mídia, áudios ou código proprietário para nuvens de terceiros.

---

## 🚨 Como Reportar Vulnerabilidades ou Vazamentos Acidentais

Se você identificar qualquer vulnerabilidade de segurança, brecha de injeção ou dado sensível que tenha escapado em branches ou pull requests:

1. **NÃO crie uma Issue pública**.
2. Abra um relatório através do [GitHub Security Advisories](https://github.com/Coach-Montanha/montanha-protocol/security/advisories) ou envie um relatório privado para os mantenedores.
3. O time aplicará a correção cirúrgica e o expurgo imediato do histórico via `git-filter-repo` em até 24 horas.

---

## 📜 Versões Suportadas

| Versão | Suportada | Notas |
|:---:|:---:|---|
| **v2.x (Master Skills /a-)** | ✅ Sim | Versão consolidada oficial com 18 master skills |
| **v1.x (Legacy @eco)** | ⚠️ Manutenção | Apenas correções críticas de segurança |
