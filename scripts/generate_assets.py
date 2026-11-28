import os

assets_dir = r"c:\Users\Administrator\Documents\Projetos\montanha-protocol\assets"
os.makedirs(assets_dir, exist_ok=True)

# 1. Hero Banner: montanha-banner.svg
hero_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 480" width="1200" height="480" style="background:#06090e; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <linearGradient id="bgGlow" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#064e3b" stop-opacity="0.5"/>
      <stop offset="50%" stop-color="#022c22" stop-opacity="0.1"/>
      <stop offset="100%" stop-color="#0284c7" stop-opacity="0.3"/>
    </linearGradient>
    <linearGradient id="mountainGrad1" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#10b981" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#022c22" stop-opacity="0.05"/>
    </linearGradient>
    <linearGradient id="mountainGrad2" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#0b192c" stop-opacity="0.05"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#34d399"/>
      <stop offset="50%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#a855f7"/>
    </linearGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="8" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <!-- Background -->
  <rect width="1200" height="480" fill="#06090e" />
  <circle cx="600" cy="200" r="400" fill="url(#bgGlow)" filter="url(#glow)" />

  <!-- Mountain Silhouettes -->
  <polygon points="100,480 380,210 660,480" fill="url(#mountainGrad1)" />
  <polygon points="500,480 750,170 1020,480" fill="url(#mountainGrad2)" />
  <polygon points="320,480 540,240 760,480" fill="url(#mountainGrad1)" />

  <!-- Grid overlay in bottom -->
  <path d="M 0 420 L 1200 420 M 0 450 L 1200 450 M 0 475 L 1200 475" stroke="#1e293b" stroke-width="1" stroke-opacity="0.4" />

  <!-- Top Badge -->
  <g transform="translate(600, 65)">
    <rect x="-140" y="0" width="280" height="32" rx="16" fill="#022c22" stroke="#10b981" stroke-width="1.5" />
    <circle cx="-115" cy="16" r="6" fill="#34d399" />
    <text x="5" y="21" fill="#34d399" font-size="12" font-weight="700" letter-spacing="1.5" text-anchor="middle">SUÍTE OFICIAL OPEN-SOURCE</text>
  </g>

  <!-- Main Title -->
  <text x="600" y="165" fill="url(#titleGrad)" font-size="52" font-weight="900" letter-spacing="-1" text-anchor="middle">PROTOCOLO MONTANHA</text>
  
  <!-- Subtitle -->
  <text x="600" y="210" fill="#f8fafc" font-size="22" font-weight="600" text-anchor="middle">18 Master Skills para Assistentes de IA &amp; Motor @eco</text>
  <text x="600" y="240" fill="#94a3b8" font-size="15" text-anchor="middle">Ultra-Eficiência de Tokens (70% a 85% de Economia) · Foco Executivo Anti-Paralisia · Zero AI Slop</text>

  <!-- Metrics Cards Container -->
  <g transform="translate(180, 290)">
    <!-- Card 1 -->
    <rect x="0" y="0" width="190" height="95" rx="14" fill="#0f172a" stroke="#1e293b" stroke-width="1.5" />
    <text x="95" y="42" fill="#34d399" font-size="28" font-weight="800" text-anchor="middle">18</text>
    <text x="95" y="66" fill="#f8fafc" font-size="13" font-weight="600" text-anchor="middle">Master Skills /a-</text>
    <text x="95" y="82" fill="#64748b" font-size="11" text-anchor="middle">180+ Satélites Fundidas</text>

    <!-- Card 2 -->
    <rect x="215" y="0" width="190" height="95" rx="14" fill="#0f172a" stroke="#1e293b" stroke-width="1.5" />
    <text x="310" y="42" fill="#38bdf8" font-size="28" font-weight="800" text-anchor="middle">-85%</text>
    <text x="310" y="66" fill="#f8fafc" font-size="13" font-weight="600" text-anchor="middle">Corte de Tokens</text>
    <text x="310" y="82" fill="#64748b" font-size="11" text-anchor="middle">Roteamento Dinâmico</text>

    <!-- Card 3 -->
    <rect x="430" y="0" width="190" height="95" rx="14" fill="#0f172a" stroke="#1e293b" stroke-width="1.5" />
    <text x="525" y="42" fill="#a855f7" font-size="28" font-weight="800" text-anchor="middle">RLAUR</text>
    <text x="525" y="66" fill="#f8fafc" font-size="13" font-weight="600" text-anchor="middle">Blindagem Estrita</text>
    <text x="525" y="82" fill="#64748b" font-size="11" text-anchor="middle">Zero Vazamento de Chaves</text>

    <!-- Card 4 -->
    <rect x="645" y="0" width="190" height="95" rx="14" fill="#0f172a" stroke="#1e293b" stroke-width="1.5" />
    <text x="740" y="42" fill="#f59e0b" font-size="28" font-weight="800" text-anchor="middle">ADHD</text>
    <text x="740" y="66" fill="#f8fafc" font-size="13" font-weight="600" text-anchor="middle">Foco Executivo</text>
    <text x="740" y="82" fill="#64748b" font-size="11" text-anchor="middle">Ação na Primeira Linha</text>
  </g>
</svg>'''

with open(os.path.join(assets_dir, "montanha-banner.svg"), "w", encoding="utf-8") as f:
    f.write(hero_svg)

# 2. Master Skills Map: master-skills-map.svg
map_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620" width="1000" height="620" style="background:#090d16; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <linearGradient id="hubGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#047857"/>
      <stop offset="100%" stop-color="#0f766e"/>
    </linearGradient>
  </defs>

  <!-- Background -->
  <rect width="1000" height="620" fill="#090d16" />

  <!-- Title -->
  <text x="500" y="45" fill="#f8fafc" font-size="24" font-weight="800" text-anchor="middle">MAPA DE PILARES OPERACIONAIS — PROTOCOLO MONTANHA</text>
  <text x="500" y="70" fill="#94a3b8" font-size="13" text-anchor="middle">18 Master Skills Especializadas Integradas ao Motor @eco</text>

  <!-- Hub Central: @eco -->
  <circle cx="500" cy="325" r="75" fill="url(#hubGrad)" stroke="#34d399" stroke-width="3" />
  <text x="500" y="320" fill="#f8fafc" font-size="20" font-weight="900" text-anchor="middle">MOTOR @ECO</text>
  <text x="500" y="340" fill="#a7f3d0" font-size="12" font-weight="600" text-anchor="middle">Roteamento Central</text>
  <text x="500" y="356" fill="#e2e8f0" font-size="11" text-anchor="middle">-85% Tokens</text>

  <!-- Pillar 1: IA & Multiagentes (Top) -->
  <g transform="translate(400, 110)">
    <rect width="200" height="65" rx="10" fill="#1e1b4b" stroke="#6366f1" stroke-width="1.5" />
    <text x="100" y="26" fill="#a5b4fc" font-size="11" font-weight="700" text-anchor="middle">IA &amp; SWARMS</text>
    <text x="100" y="48" fill="#ffffff" font-size="15" font-weight="700" text-anchor="middle">/a-agente</text>
  </g>
  <line x1="500" y1="175" x2="500" y2="250" stroke="#6366f1" stroke-width="2" stroke-dasharray="3,3" />

  <!-- Pillar 2: Engenharia & Autocura (Top Right) -->
  <g transform="translate(690, 140)">
    <rect width="260" height="110" rx="10" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5" />
    <text x="130" y="24" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">ENGENHARIA &amp; AUTOCURA</text>
    <text x="130" y="50" fill="#f8fafc" font-size="13" font-weight="600" text-anchor="middle">/a-gsd · /a-healing</text>
    <text x="130" y="74" fill="#f8fafc" font-size="13" font-weight="600" text-anchor="middle">/a-understand · /a-infra</text>
    <text x="130" y="96" fill="#f8fafc" font-size="13" font-weight="600" text-anchor="middle">/a-desktop · /a-reversa</text>
  </g>
  <line x1="690" y1="230" x2="570" y2="290" stroke="#38bdf8" stroke-width="2" stroke-dasharray="3,3" />

  <!-- Pillar 3: Segurança & Legal (Right Bottom) -->
  <g transform="translate(690, 370)">
    <rect width="260" height="85" rx="10" fill="#1c1917" stroke="#f59e0b" stroke-width="1.5" />
    <text x="130" y="24" fill="#f59e0b" font-size="11" font-weight="700" text-anchor="middle">SEGURANÇA &amp; COMPLIANCE</text>
    <text x="130" y="52" fill="#f8fafc" font-size="14" font-weight="700" text-anchor="middle">/a-seguranca</text>
    <text x="130" y="74" fill="#f8fafc" font-size="14" font-weight="700" text-anchor="middle">/a-legal</text>
  </g>
  <line x1="690" y1="410" x2="560" y2="360" stroke="#f59e0b" stroke-width="2" stroke-dasharray="3,3" />

  <!-- Pillar 4: Fisiologia & Treino (Bottom Center) -->
  <g transform="translate(380, 490)">
    <rect width="240" height="75" rx="10" fill="#14532d" stroke="#22c55e" stroke-width="1.5" />
    <text x="120" y="26" fill="#86efac" font-size="11" font-weight="700" text-anchor="middle">ALTA PERFORMANCE</text>
    <text x="120" y="54" fill="#f8fafc" font-size="15" font-weight="700" text-anchor="middle">/a-coach-montanha</text>
  </g>
  <line x1="500" y1="490" x2="500" y2="400" stroke="#22c55e" stroke-width="2" stroke-dasharray="3,3" />

  <!-- Pillar 5: Vendas & Atendimento (Bottom Left) -->
  <g transform="translate(50, 370)">
    <rect width="260" height="85" rx="10" fill="#022c22" stroke="#10b981" stroke-width="1.5" />
    <text x="130" y="24" fill="#34d399" font-size="11" font-weight="700" text-anchor="middle">VENDAS &amp; GROWTH</text>
    <text x="130" y="52" fill="#f8fafc" font-size="14" font-weight="700" text-anchor="middle">/a-atendimento</text>
    <text x="130" y="72" fill="#94a3b8" font-size="11" text-anchor="middle">SPIN Selling · Anti-Churn</text>
  </g>
  <line x1="310" y1="410" x2="440" y2="360" stroke="#10b981" stroke-width="2" stroke-dasharray="3,3" />

  <!-- Pillar 6: Audiovisual & Editorial (Top Left) -->
  <g transform="translate(50, 140)">
    <rect width="260" height="110" rx="10" fill="#2e1065" stroke="#a855f7" stroke-width="1.5" />
    <text x="130" y="24" fill="#d8b4fe" font-size="11" font-weight="700" text-anchor="middle">AUDIOVISUAL &amp; EDITORIAL</text>
    <text x="130" y="50" fill="#f8fafc" font-size="13" font-weight="600" text-anchor="middle">/a-video (9:16 Local)</text>
    <text x="130" y="74" fill="#f8fafc" font-size="13" font-weight="600" text-anchor="middle">/a-conteudo (30 Dias)</text>
    <text x="130" y="96" fill="#f8fafc" font-size="13" font-weight="600" text-anchor="middle">/a-browser (Scraping Edge)</text>
  </g>
  <line x1="310" y1="230" x2="430" y2="290" stroke="#a855f7" stroke-width="2" stroke-dasharray="3,3" />

  <!-- Pillar 7: Conhecimento & SOPs (Left Middle) -->
  <g transform="translate(60, 265)">
    <rect width="180" height="85" rx="8" fill="#0f172a" stroke="#cbd5e1" stroke-width="1.2" />
    <text x="90" y="20" fill="#94a3b8" font-size="10" font-weight="700" text-anchor="middle">CONHECIMENTO &amp; SOPS</text>
    <text x="90" y="40" fill="#f8fafc" font-size="12" font-weight="600" text-anchor="middle">/a-obsidian</text>
    <text x="90" y="58" fill="#f8fafc" font-size="12" font-weight="600" text-anchor="middle">/a-procedimento</text>
    <text x="90" y="76" fill="#f8fafc" font-size="12" font-weight="600" text-anchor="middle">/a-tutor</text>
  </g>
  <line x1="240" y1="305" x2="425" y2="320" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="2,2" />

  <!-- Pillar 8: UI/UX Craft (Right Middle) -->
  <g transform="translate(760, 265)">
    <rect width="180" height="85" rx="8" fill="#0f172a" stroke="#f43f5e" stroke-width="1.2" />
    <text x="90" y="20" fill="#fda4af" font-size="10" font-weight="700" text-anchor="middle">DESIGN &amp; CRAFTSMANSHIP</text>
    <text x="90" y="44" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">/a-impeccable</text>
    <text x="90" y="66" fill="#94a3b8" font-size="11" text-anchor="middle">Anti-Slop · 60 FPS</text>
  </g>
  <line x1="760" y1="305" x2="575" y2="320" stroke="#f43f5e" stroke-width="1.5" stroke-dasharray="2,2" />
</svg>'''

with open(os.path.join(assets_dir, "master-skills-map.svg"), "w", encoding="utf-8") as f:
    f.write(map_svg)

print("Gráficos SVGs gerados com sucesso em assets/")
