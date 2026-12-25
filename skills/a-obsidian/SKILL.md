---
name: a-obsidian
description: Hub Central de Gestao do Cofre Obsidian, Criacao de Notas Atomicas, Wikilinks, Bases Estruturadas e Canvas com motor @eco integrado.
---

# 📓 `/a-obsidian` (ou `/obsidian-flow`, `@obsidian-flow`) — Central de Gestão do Cofre Obsidian

O **`/a-obsidian`** é o hub oficial de gestão de conhecimento pessoal, documentação técnica e sincronização contínua do cofre `Obsidian-Cofre-Montanha`.
Funde oficialmente **8 skills satélites**: `obsidian-flow`, `obsidian-cli`, `obsidian-markdown`, `obsidian-bases`, `json-canvas`, `knap`, `os-builder`, `manutencao-os`.

---

## ⚡ Motor `@eco` & Gatilho Automático Permanente
- **Knowledge Sync Silencioso**: Sempre que o motor `@eco` estiver ativo e uma tarefa gerar decisões arquiteturais, especificações, atas de reunião ou novas skills, o `/a-obsidian` é disparado automaticamente para persistir os arquivos no cofre e atualizar os índices (`INDICE_MESTRE_SKILLS.md` e `Hubs-Consolidados.md`) com sincronização Git.
- **Auditoria Determinística (`manutencao-os`)**: Rodar `python "C:\Users\Administrator\.gemini\config\skills_arquivo\manutencao-os\scripts\audit.py" "c:\Users\Administrator\Documents\Projetos\Obsidian-Cofre-Montanha"` mensalmente ou após grandes mudanças para detectar links quebrados, notas órfãs e inconsistências respeitando as convenções do próprio cofre.
- **Estruturação & Rituais (`os-builder`)**: Uso de `brain.py` (índice/busca determinística) e rituais (`/abrir`, `/capturar`, `/decidir`, `/fechar`, `/revisar`) para manter o cofre vivo e barato de ler.

---

## 🧬 Estruturas Suportadas

1. **Obsidian Flavored Markdown (`obsidian-markdown`)**:
   - Wikilinks bidirecionais (`[[...]]`), callouts visuais (`> [!NOTE]`, `> [!TIP]`, `> [!WARNING]`) e frontmatter YAML padronizado.
2. **Bases Estruturadas (`obsidian-bases`)**:
   - Arquivos `.base` com esquemas relacionais leves para tabelas dinâmicas e filtros locais sem plugins pesados.
3. **JSON Canvas (`json-canvas`)**:
   - Diagramas visuais interativos `.canvas` com nós, grupos e conexões para mapeamento mental de projetos.
4. **Ingestão Zero-Tokens (`knap`)**:
   - Conversão e renderização instantânea de templates a partir de dados JSON.
5. **Padrão `Kepano` (CEO Obsidian) & `Obsidian Wiki`**:
   - Estruturas enxutas baseadas no vault oficial `Kepano Obsidian`, `Obsidian Skills` (bases/canvas por agente) e `Obsidian Wiki` (transformar leituras em notas ligadas e atualizadas automaticamente).
