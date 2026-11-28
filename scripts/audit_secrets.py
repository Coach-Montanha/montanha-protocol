import os
import re

repo_path = r'c:\Users\Administrator\Documents\Projetos\montanha-protocol'
sensitive_patterns = [
    (r'(?i)(api[_-]?key|secret|token|password|auth|bearer)[\s:=]+[\'\"][a-zA-Z0-9_\-]{15,}[\'\"]', 'API Key / Secret'),
    (r'(?:\+?55\s?)?(?:\(?\d{2}\)?\s?)?9\d{4}[-\s]?\d{4}', 'Brazilian Phone Number'),
    (r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', 'Email Address'),
    (r'sk-[a-zA-Z0-9]{20,}', 'OpenAI Key'),
    (r'gsk_[a-zA-Z0-9]{20,}', 'Groq Key'),
    (r'AIza[0-9A-Za-z-_]{35}', 'Google API Key'),
    (r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b', 'CPF')
]

findings = []
for root, dirs, files in os.walk(repo_path):
    if '.git' in dirs:
        dirs.remove('.git')
    for f in files:
        if f.endswith(('.png', '.jpg', '.pdf', '.svg', '.bin')):
            continue
        filepath = os.path.join(root, f)
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as fp:
                for idx, line in enumerate(fp, 1):
                    for pat, name in sensitive_patterns:
                        matches = re.findall(pat, line)
                        for m in matches:
                            val = m if isinstance(m, str) else m[0]
                            # Ignorar exemplos inofensivos
                            if any(k in val.lower() for k in ['example', 'placeholder', 'coach-montanha', 'github.com', 'raw.githubusercontent']):
                                continue
                            if any(k in line.lower() for k in ['seu_numero', 'sua_chave', 'token_aqui', 'exemplo']):
                                continue
                            findings.append((filepath, idx, name, val, line.strip()))
        except Exception as e:
            pass

print(f"Total de possíveis dados sensíveis encontrados: {len(findings)}")
for path, line_no, name, match_val, line in findings[:30]:
    rel_path = os.path.relpath(path, repo_path)
    print(f"[{name}] {rel_path}:{line_no} -> '{match_val}' | Linha: {line[:100]}")
