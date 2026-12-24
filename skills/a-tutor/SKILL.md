---
name: a-tutor
description: Tutor Socratico Ativo, Treinamento de Idiomas, Geracao de Flashcards e Transcricao Local de Reunioes (Whisper Offline) com motor @eco integrado.
---

# 🎓 `/a-tutor` — Tutor Socrático Ativo, Treinamento de Idiomas & Transcrição Offline

O **`/a-tutor`** é a central de aprendizado acelerado, estudo ativo, treino de conversação em novos idiomas e digestão offline de documentos do Ecossistema Montanha.
Funde oficialmente **7 skills satélites**: `deep-tutor`, `criar-tutor-idioma`, `reuniao-local-whisper`, `papermorph`, `anydoc`, `pdfcraft`, `pdf-triagem`.

---

## ⚡ Motor `@eco` & Ingestão Zero-Tokens Offline
- **Triagem Determinística de PDFs em 3 Níveis (`pdf-triagem`, `pdfcraft`)**:
  1. **PDF Digital**: Extração imediata a zero tokens via `anydoc` / `pdfcraft-cli text`.
  2. **PDF Escaneado Impresso / Tabelado**: OCR local em CPU via **LiteParse + OCRia-nano-1** (`lit parse "documento.pdf" --format markdown --ocr-language por -o "saida.md"`), preservando tabelas e títulos sem GPU.
  3. **Manuscritos / Gráficos**: Encaminhado para modelo de visão (VLM).
- **Transcrição 100% Offline e Privada (`reuniao-local-whisper`)**: Transcreve áudios de aulas, palestras e reuniões via `faster-whisper` diretamente na CPU/GPU local, gerando atas com tarefas e decisões tomadas sem enviar dados para a nuvem.

---

## 🧬 Metodologias de Ensino Fundidas

1. **Método Socrático com Flashcards Anki/Obsidian (`deep-tutor`)**:
   - Transforma livros, PDFs e manuais técnicos em sessões interativas de perguntas e respostas com recuperação ativa da memória (*active recall*) e repetição espaçada.
2. **Treinamento Imersivo de Idiomas (`criar-tutor-idioma`)**:
   - Conversação contextualizada simulando situações reais (viagens, conferências internacionais, atendimento a alunos estrangeiros) com correções fonéticas e gramaticais imediatas.
   - *App Tutor 5 Abas (custo zero)*: `CONVERSA` (correção 1 linha), `CENARIO`, `ALFABETO`, `CARTOES` e `DESTRINCHAR` (análise palavra por palavra) usando **Browser Speech API nativa** sem chaves/custos externos.
3. **Documentários Técnicos Interativos (`papermorph`)**:
   - Transforma relatórios e artigos densos em visualizações didáticas no navegador.
4. **Ilustrações Técnicas Isométricas Interativas (`wheresryan22/anatomy`)**:
   - *"The object is the explanation"*: explica sistemas, arquiteturas e algoritmos complexos como objetos físicos isométricos interativos em SVG/WebGL em vez de caixas e setas genéricas.
