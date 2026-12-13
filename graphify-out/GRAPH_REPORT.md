# Graphify Knowledge Graph Report

## 📌 Project Architecture Overview
- **Root Directory:** `C:\Users\Administrator\Documents\Projetos\montanha-protocol`
- **Total Indexable Files:** 96
- **Total Relationships:** 21

## 🏛️ Key Modules ("God Nodes")
- **`skills/loop-de-verificacao/scripts/conferir_video.py`** (11.2 KB) — Exporta: `rodar, ff, info, silencios, pretos`
- **`scripts/trim_output.py`** (2.9 KB) — Exporta: `is_critical, is_noise, trim_text, main`
- **`scripts/generate_master_readmes.py`** (38.0 KB) — Exporta: `generate_markdown`
- **`skills/loop-de-verificacao/scripts/testar_sonda.py`** (1.6 KB) — Exporta: `main`
- **`CHANGELOG.md`** (3.0 KB)
- **`CONTRIBUTING.md`** (2.0 KB)
- **`plugin.json`** (0.0 KB)
- **`README.md`** (8.8 KB)
- **`rules/AGENTS.md`** (25.6 KB)
- **`scripts/audit_secrets.py`** (2.0 KB)

## 🔗 Dependency Map
### `scripts/audit_secrets.py`
  Imports: `os`, `re`

### `scripts/generate_assets.py`
  Imports: `os`

### `scripts/generate_master_readmes.py`
  Imports: `os`

### `scripts/trim_output.py`
  Imports: `sys`, `re`, `subprocess`, `argparse`

### `skills/loop-de-verificacao/scripts/conferir_video.py`
  Imports: `argparse`, `difflib`, `json`, `os`, `re`, `shutil`, `subprocess`, `sys`, `tempfile`, `pathlib`

### `skills/loop-de-verificacao/scripts/testar_sonda.py`
  Imports: `subprocess`, `sys`, `pathlib`

## ⚡ Zero-Token Context Usage
Utilize este relatório como referência primária de arquitetura para evitar chamadas de leitura desnecessárias.
