# 🤝 Guia de Contribuição — Protocolo Montanha

Ficamos honrados com seu interesse em contribuir com o **Protocolo Montanha**!

Nosso objetivo é fornecer à comunidade o mais avançado framework de ultra-eficiência, foco executivo e master skills para assistentes de IA (Google Antigravity, Claude Code, Cursor, Windsurf e ChatGPT).

---

## ⚡ Pilares Inegociáveis de Engenharia

Toda contribuição (Pull Request) deve seguir rigorosamente os princípios do protocolo:

1. **Simplicidade Radical & Ponytail**:
   - "O melhor código é o código não escrito". Priorize módulos nativos e ferramentas consagradas (`ffmpeg`, `sqlite3`, `curl`, `fetch`) antes de propor novas dependências pesadas.
2. **Edições Cirúrgicas**:
   - Altere apenas as linhas estritamente necessárias. Preserve comentários e contexto adjacente.
3. **Loop com Prova (Stop-the-Line)**:
   - Todo PR deve acompanhar a evidência determinística de teste comprovando código de saída 0 (`exit 0`).
4. **Segurança Estrita (Regra RLAUR)**:
   - Zero chaves de API, segredos, senhas ou dados pessoais. Pull Requests com credenciais expostas serão rejeitados sumariamente.
5. **Anti-Slop de IA**:
   - Zero prosa prolixa, adjetivos inflados ou saídas vazias de IA. Toda resposta e ferramenta deve primar por foco executivo e precisão cirúrgica.

---

## 🛠️ Como Propor uma Nova Skill ou Melhoria

1. Faça um Fork do projeto:
   ```bash
   git clone https://github.com/Coach-Montanha/montanha-protocol.git
   cd montanha-protocol
   git checkout -b feature/minha-melhoria
   ```

2. Crie ou edite a skill seguindo a estrutura padrão:
   - `skills/<nome-da-skill>/SKILL.md`: Manifesto executável do agente.
   - `skills/<nome-da-skill>/README.md`: Documentação dedicada da skill com visão geral, satélites, instalação e exemplos de prompt.

3. Teste localmente e execute a verificação de segurança:
   ```bash
   python scripts/audit_secrets.py
   ```

4. Submeta seu Pull Request descrevendo claramente o objetivo, o problema resolvido e a estimativa de economia de tokens proporcionada.
