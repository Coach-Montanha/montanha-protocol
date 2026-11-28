import os

SKILLS_DATA = [
    {
        "id": "a-agente",
        "title": "🤖 `/a-agente` — Hub Mestre de Multiagentes, Swarms & Motores de IA",
        "desc": "Orquestração de enxames de agentes autônomos (Swarms), hierarquias organizacionais de IA (CEO, CTO, Dev, Reviewer), benchmarks concorrentes (Godmode), inferência local de modelos 70B com 4GB VRAM (AirLLM) e agregador de cotas gratuitas.",
        "commands": ["/a-agente", "@agente"],
        "satellites": [
            ("paperclip-ai", "Hierarquia organizacional de agentes (CEO, CTO, Dev, Copywriter, Reviewer) com teto rígido de gastos (Budget Caps)."),
            ("godmode", "Execução concorrente multi-modelo (Gemini, DeepSeek, GPT-4o, LLaMA) para consenso e eliminação de alucinações."),
            ("free-llm-hub", "Agregador de mais de 600 modelos de IA gratuitos via UnoRouter, Freebuff e OpenRouter Free tiers sem custo de token."),
            ("airllm-engine", "Inferência camada por camada para executar LLMs de 70B parâmetros em laptops modestos (4GB VRAM) lendo pesos direto do SSD."),
            ("needle", "Roteador neural local ultrarrápido para classificação determinística de intenções e function calling a zero latência."),
            ("nano-agent-harness", "Harness minimalista Python/Bash puro para execução de agentes sem inchaço de frameworks pesados (LangChain/CrewAI)."),
            ("roast-room", "Conselho consultivo de 7 personas de IA para debater, auditar e testar o estresse de decisões e produtos antes do lançamento."),
            ("xai", "Motor de explicabilidade profunda (Caixa de Vidro) forçando a exposição minuciosa e auditável da cadeia de raciocínio lógico."),
            ("configurar-assistente-telegram", "Assistente de IA autônomo conectado ao Telegram, Google Calendar e e-mail com resposta em tempo real."),
            ("agendar-rotinas-assistente", "Agendamento de rotinas proativas em segundo plano para envio de resumos e relatórios periódicos sem intervenção manual.")
        ],
        "prereqs": "Python 3.10+, conexão de rede para roteamento externo (Groq/OpenRouter).",
        "example_prompt": "Preciso orquestrar um time de agentes para auditar meu novo produto SaaS, calcular viabilidade financeira e criar um plano de contingência."
    },
    {
        "id": "a-atendimento",
        "title": "🤝 `/a-atendimento` — Máquina de Vendas Consultivas, Growth & Anti-Churn",
        "desc": "Central de conversão comercial de alta performance no WhatsApp, vendas consultivas de alto valor (high-ticket) com SPIN Selling, growth marketing (CRO), links inteligentes rastreados e retenção ativa anti-churn.",
        "commands": ["/a-atendimento"],
        "satellites": [
            ("spin-selling-fitness", "Script consultivo estruturado em 4 etapas: Situação, Problema, Implicação e Necessidade de Solução."),
            ("personal-trainer-prompts", "Roteiros dinâmicos de atendimento humanizado e recuperação empática de alunos inativos."),
            ("playbook-prompts-personal-trainer", "Playbook operacional de vendas, onboarding e retenção contínua para consultorias."),
            ("automatizar-whatsapp-seguro", "Protocolo anti-banimento da Meta com intervalos humanizados (2.5s a 7s) e rotação de sinônimos."),
            ("prospeccao-b2b", "Mapeamento e abordagem de parcerias estratégicas locais, clínicas e empresas corporativas."),
            ("marketing-growth", "Revisão de taxa de conversão (CRO), testes A/B de headline e otimização de páginas de captura."),
            ("criar-link", "Geração e encurtamento instantâneo de links com parâmetros UTM de rastreamento de campanhas."),
            ("zapfast", "Cliente nativo de WhatsApp em Rust consumindo apenas ~200MB de RAM."),
            ("configurar-httpsms", "Gateway de SMS local via aparelho Android físico com custo zero de mensalidade."),
            ("openreply", "Automação e qualificação de leads nos comentários e mensagens diretas do Instagram.")
        ],
        "prereqs": "Conta ativa no WhatsApp ou cliente zapfast configurado.",
        "example_prompt": "Monte uma abordagem de recuperação para 15 alunos que não aparecem no box há mais de duas semanas sem parecer cobrança chata."
    },
    {
        "id": "a-browser",
        "title": "🌐 `/a-browser` — Navegação Web Autônoma, Scraping Furtivo & Handover",
        "desc": "Hub central de navegação e extração web furtiva à prova de bloqueios Cloudflare/antibot, utilizando estritamente o Microsoft Edge, conversão zero-tokens para Markdown e devolução suave de controle ao humano quando necessário.",
        "commands": ["/a-browser"],
        "satellites": [
            ("agent-browser", "Navegação autônoma veloz no Microsoft Edge orientada por árvore de acessibilidade."),
            ("stealth-browser", "Camuflagem completa de fingerprints antibot via Playwright stealth."),
            ("scrapling", "Motor de web scraping adaptativo local capaz de ultrapassar desafios complexos."),
            ("defuddle", "Extrator determinístico que converte páginas web inteiras em Markdown limpo sem gastar tokens de visão."),
            ("browser-handover", "Passagem transparente de controle para o usuário humano em telas de 2FA, CAPTCHA ou checkout Pix."),
            ("agent-reach", "Varredura e leitura pública de redes sociais sem chaves de API nem custos de terceiros."),
            ("git-url-tricks", "Inspeção cirúrgica de repositórios remotos sem clonagem via atalhos github.dev e raw.")
        ],
        "prereqs": "Microsoft Edge instalado, Node.js / Playwright.",
        "example_prompt": "Acesse a documentação do framework X, extraia as 5 principais APIs de autenticação e devolva em Markdown limpo."
    },
    {
        "id": "a-coach-montanha",
        "title": "🏋️ `/a-coach-montanha` — Hub Mestre de Fisiologia, Treino & Nutrição",
        "desc": "A autoridade científica máxima em fisiologia do exercício, treinamento de força bruta, Levantamento de Peso Olímpico (LPO Everett), cálculo exato de TDEE e protocolos avançados de recomposição corporal (Lyle McDonald).",
        "commands": ["/a-coach-montanha", "@coach"],
        "satellites": [
            ("lpo-crosstraining", "Biomecânica e prescrição técnica de Snatch, Clean & Jerk e complexos de puxada (Greg Everett)."),
            ("opex-coaching-system", "Cálculo individualizado de BMR, TDEE (BMR+TEF+EEE+NEAT) e densidade de trabalho em Metcons."),
            ("lyle-mcdonald-nutrition", "Protocolo PSMF (Protein Sparing Modified Fast) e mobilização de gordura teimosa (SFP)."),
            ("brad-pilon-fasting", "Metodologia flexível de jejum intermitente Eat Stop Eat preservando massa magra."),
            ("nsca-conditioning-standards", "Baterias de testes atléticos, taxa de desenvolvimento de força (RFD) e prontidão tática."),
            ("strength-systems-programming", "Sistemas Starting Strength, Texas Method, Wendler 5/3/1 e autorregulação por RPE/RIR."),
            ("supple-leopard-mobility", "Biomecânica articular, princípio de torque de Kelly Starrett e protocolo Big 3 de Stuart McGill."),
            ("nutricao-avancada-montanha", "Tratado consolidado de macronutrientes, timing de nutrientes e hidratação intra-treino."),
            ("receitas-academia-montanha", "Modelos de diversificação de receitas fitness e recuperação para negócios esportivos."),
            ("minha-voz", "Tom de voz direto, sem rodeios e embasado cientificamente do Coach Montanha.")
        ],
        "prereqs": "Zero dependências externas.",
        "example_prompt": "Calcule os macros para um atleta de 88kg com 16% de BF que precisa entrar em PSMF por 12 dias para bater peso mantendo a carga no snatch."
    },
    {
        "id": "a-conteudo",
        "title": "✍️ `/a-conteudo` — Esteira Editorial Completa & Copywriting Magnético",
        "desc": "Esteira editorial para planejar, roteirizar e produzir 30 dias de conteúdo de alto engajamento em poucas horas, utilizando arquétipos junguianos, carrosséis de autoridade e retenção máxima em vídeos curtos.",
        "commands": ["/a-conteudo", "@criador"],
        "satellites": [
            ("esteira-30-dias-conteudo", "Framework em 7 fluxos encadeados para fechar o calendário editorial do mês em 2 horas."),
            ("esteira-2-camadas-conteudo", "Método de extração de pilares identitários a partir de áudios brutos de 30 minutos."),
            ("arquetipos-persuasao", "Ganchos viscerais baseados na Sombra junguiana e nas 48 Leis do Poder."),
            ("formato-carrossel", "Estruturação slide a slide para Instagram/LinkedIn calibrada na regra 60-30-10."),
            ("formato-roteiro", "Roteirização precisa de Reels/Shorts com cálculo determinístico de 2,5 palavras por segundo."),
            ("stories-10x-copy", "Sequências de stories magnéticos com retenção progressiva sem parecer panfletagem."),
            ("radar-outliers-virais", "Metodologia de engenharia reversa de vídeos fora da curva de perfis pequenos."),
            ("last30days-skill", "Varredura dos tópicos de maior engajamento do nicho nos últimos 30 dias."),
            ("montar-esteira-conteudo-ia", "Organização do fluxo de trabalho contínuo da equipe editorial autônoma."),
            ("minha-voz", "Diretrizes inegociáveis de autenticidade e narrativa.")
        ],
        "prereqs": "Zero dependências externas.",
        "example_prompt": "Crie um carrossel de 7 slides sobre 'Por que alongar antes de agachar pesado destrói sua força', no tom do Coach Montanha."
    },
    {
        "id": "a-desktop",
        "title": "🖥️ `/a-desktop` — Automação Nativa Windows, Emuladores Android & Remote",
        "desc": "Controle cirúrgico do Windows através de árvore de acessibilidade nativa (sem sobrecarga de tokens de visão), depuração e debloat de Android via ADB (projetores, TVs, Xiaomi/Poco) e relay móvel pelo celular.",
        "commands": ["/a-desktop"],
        "satellites": [
            ("agent-desktop", "Motor em Rust da Vercel Labs para interação com janelas e botões via UI Automation nativa."),
            ("cli-anything", "Transformador automático de programas de interface gráfica (GUI) em ferramentas CLI estruturadas."),
            ("orca-agent", "Relay de terminal seguro para aprovar compilações e despachar comandos pelo smartphone."),
            ("t3code", "Interface remota leve para conexão com agentes de código a partir de qualquer dispositivo móvel."),
            ("android-cli", "CLI oficial do Android para gerenciar AVDs, compilar APKs e inspecionar layout."),
            ("android-device-hub", "Sidecar de espelhamento, depuração e injeção de eventos via ADB para emuladores e celulares."),
            ("android-optimizer", "Diagnóstico e otimização de performance Android: debloat de pacotes, zram e compilação AOT."),
            ("xiaomi-poco-otimizador", "Pipeline específico para debloat de MIUI/HyperOS, desativação de suspensão agressiva e controle térmico."),
            ("simlock", "Gerenciador de locação de simuladores e emuladores para testes E2E sem colisão de portas."),
            ("resgatar-atalhos", "Varredura e reparo de atalhos quebrados na Área de Trabalho e Menu Iniciar."),
            ("openscreen", "Gravador de tela local com efeito de auto-zoom dinâmico no cursor para tutoriais."),
            ("filee", "Conversor offline desktop com suporte a mais de 180 extensões de arquivo.")
        ],
        "prereqs": "Windows 10/11, ADB (Android SDK Platform-Tools).",
        "example_prompt": "Conecte no meu aparelho Android via ADB, faça o debloat dos aplicativos inúteis de operadora e compile os apps pesados com AOT."
    },
    {
        "id": "a-gsd",
        "title": "📋 `/a-gsd` — Spec-Driven Development (SDD), Memory Bank & Cartografia",
        "desc": "Framework rigoroso de governança de projetos de software, planejamento atômico em fatias de 2 a 5 minutos e manutenção de Memory Bank para garantir Zero Context Decay em sessões longas.",
        "commands": ["/a-gsd"],
        "satellites": [
            ("gsd", "Framework Get Shit Done: ciclo de 5 fases (Discuss, Plan, Execute, Verify, Validate)."),
            ("gsd-core", "Motor de especificação técnica atômica com critérios mensuráveis de aceitação."),
            ("superpowers", "Módulo de decomposição de problemas complexos em micro-tarefas independentes."),
            ("speckit", "Conjunto de templates de PRD, arquitetura e planos de teste guiados por spec."),
            ("vibe-coding-toolkit", "Arquitetura de Memory Bank em disco (PROJECT.md, STATE.md, ROADMAP.md)."),
            ("writing-plans", "Criação de planos granulares de implementação passo a passo com testes previstos."),
            ("code-floorplan", "Planta baixa arquitetural em 4 camadas (Setores, Motores, Persistência, Pontes)."),
            ("mcptoon", "Compressão dinâmica de schemas MCP em até 99% para economizar contexto útil."),
            ("graphify", "Inspeção estática de grafos de relacionamento AST antes de refatorações."),
            ("brainstorm", "Processo de ideação socrática interativa para alinhamento inicial de requisitos."),
            ("roo-code", "Modos formais de operação (Architect, Code, Debug, Ask) com limites estritos.")
        ],
        "prereqs": "Zero dependências externas.",
        "example_prompt": "Crie uma especificação atômica e o plano de implementação em 4 passos para adicionar autenticação Pix na minha API."
    },
    {
        "id": "a-healing",
        "title": "🩺 `/a-healing` — Autocura Autônoma, Diagnóstico Causa-Raiz & Imunização",
        "desc": "Sistema cirúrgico de autocura para resolução definitiva de quebras de build, exceções e bugs de runtime, aplicando a disciplina Stop-the-Line (5 Porquês), Ralph Loop contínuo e imunização contra regressões.",
        "commands": ["/a-healing", "/healing"],
        "satellites": [
            ("healing", "Motor autônomo de diagnóstico cirúrgico de causa-raiz e correção pontual."),
            ("debugging-and-error-recovery", "Metodologia Stop-the-Line: proibido chute aleatório (No Shotgun Debugging)."),
            ("loop-de-verificacao", "Validação com prova inegociável de saída (exit code 0) e hooks determinísticos."),
            ("ralph-loop", "Iteração autônoma contínua até que 100% da suíte de testes passe."),
            ("ralpho", "Padrão de execução assíncrona recursiva guiada por PRD no sistema de arquivos."),
            ("karpathy-skills", "Princípios de engenharia de Andrej Karpathy: simplicidade radical e edições mínimas."),
            ("ponytail", "Filosofia do desenvolvedor sênior pragmático: o melhor código é o código não escrito."),
            ("meta-prompt-deep", "Elevação do objetivo superficial para a causa-raiz arquitetural profunda.")
        ],
        "prereqs": "Python 3.8+ (para os scripts do loop de verificação).",
        "example_prompt": "Meu build do Next.js está falhando com erro de módulo ESM. Isole a causa-raiz exata, corrija cirurgicamente e comprove com teste."
    },
    {
        "id": "a-impeccable",
        "title": "✨ `/a-impeccable` — UI/UX Craftsmanship, Anti-Slop & Microinterações 60 FPS",
        "desc": "A mais completa autoridade em design de interfaces modernas, física de molas naturais (spring curves) a 60 FPS, ergonomia mobile no padrão Apple HIG e higienização profunda contra estética genérica de IA (Unslop Anything).",
        "commands": ["/a-impeccable"],
        "satellites": [
            ("impeccable", "Padrões visuais de elite, paletas calibradas (60-30-10) e disciplina de espaçamento."),
            ("unslop", "Motor universal de eliminação de clichês visuais e microcopy genérica gerada por IA."),
            ("stageshow", "100 decisões de interface de Benji Taylor com framing e inspeção visual determinística."),
            ("astryx", "Design system da Meta com mais de 150 componentes React 19 testados."),
            ("ui-ux-pro-max", "Inteligência de design com 80 estilos visuais, 192 paletas e 120 diretrizes de UX."),
            ("apple-design", "Princípios do Apple Human Interface Guidelines (HIG), cantos squircle e materiais Liquid Glass."),
            ("apple-bento-grid", "Dashboards e cartões executivos no padrão Bento Grid da Apple."),
            ("mobile-app-ui-design", "Design mobile ergonômico com grid de 8 pontos e Peak-End Rule."),
            ("mobile-ux-engine", "Regra mobile inegociável: inputs >= 16px (evita auto-zoom no Safari) e botões >= 44x44px."),
            ("emil-design-eng", "Física de microinterações de Emil Kowalski com curvas spring perfeitas."),
            ("react-bits", "Microinterações animadas em Tailwind CSS sem dependências pesadas de npm."),
            ("steacode-ui", "Componentes minimalistas modernos em HTML e Tailwind puro."),
            ("midday-financial-ui", "Padrões de interfaces financeiras, checkout Pix e feedback tátil refinado."),
            ("ux-laws-design", "Aplicação das 7 leis fundamentais da psicologia cognitiva aplicada a produtos."),
            ("web-design-guidelines", "Auditoria de layout, acessibilidade e performance padrão Vercel."),
            ("front-end-checklist", "Checklist pré-lançamento web de semântica, SEO e usabilidade.")
        ],
        "prereqs": "Tailwind CSS / CSS moderno.",
        "example_prompt": "Redesenhe este card de checkout mobile aplicando Bento Grid, curvas spring no hover e botões touch-friendly de 48px."
    },
    {
        "id": "a-infra",
        "title": "🧱 `/a-infra` — Infraestrutura Auto-Hospedada Local, Anti-SaaS & Docker",
        "desc": "Engenharia de microsserviços ultrarrápidos em binários únicos locais (PocketBase, SQLite, Hono), containerização Docker, matriz de substituição anti-SaaS e deploy gratuito 24/7 em instâncias Cloud Always-Free.",
        "commands": ["/a-infra"],
        "satellites": [
            ("pocketbase", "Backend completo em 1 único arquivo binário (SQLite, autenticação e realtime)."),
            ("hono", "Framework web ultrarrápido baseado em Web Standards para rotas e webhooks."),
            ("matriz-anti-saas", "Matriz prática de alternativas open-source para poupar mais de R$ 500/mês em assinaturas."),
            ("oracle-cloud-vps", "Arquitetura e deploy 24/7 em instâncias gratuitas da Oracle Cloud (4 OCPUs, 24GB RAM)."),
            ("docker-app-runner", "Containerização isolada de aplicações com persistência montada em volumes locais."),
            ("load-testing-k6", "Testes de carga, estresse e benchmark de alta performance para APIs locais."),
            ("pake-desktop", "Empacotador de aplicações web em binários desktop ultra-leves (<10MB) via Tauri/Rust."),
            ("litpage", "Workspace self-hosted ultra-leve com banco de dados SQLite em um único processo."),
            ("ghost-cms", "Portal open-source para newsletters e comunidade sem taxas percentuais abusivas."),
            ("open-webui", "Interface de chat e orquestração local para múltiplos modelos sem vazamento de dados."),
            ("omniroute-gateway", "Gateway gratuito com compressão de tokens e fallback automático de requisições."),
            ("opentune-music", "Player de música open-source sem anúncios como substituto do Spotify Premium."),
            ("canary-deploy", "Estratégia de deploy canário com feature flags e rollback instantâneo."),
            ("vibe-production-checklist", "Checklist de produção: idempotência, rate limits, índices SQL e resiliência.")
        ],
        "prereqs": "PocketBase CLI, Node.js / Bun, Docker Desktop (opcional).",
        "example_prompt": "Configure uma API em Hono com banco SQLite local usando índices obrigatórios para cadastrar alunos e receber webhooks do Pix."
    },
    {
        "id": "a-legal",
        "title": "⚖️ `/a-legal` — Triagem Jurídica sob Legislação Brasileira, LGPD & Pix",
        "desc": "Assessoria e triagem jurídica preventiva orientada pelas leis brasileiras (Código Civil, CDC, LGPD), elaboração de termos de serviço seguros e roteamento de pagamentos Pix direto sem intermediários caros.",
        "commands": ["/a-legal"],
        "satellites": [
            ("legal-brazil", "Triagem rápida de contratos, termos comerciais, acordos de sócios e parcerias."),
            ("lgpd-web-compliance", "Checklist de auditoria jurídica de conformidade LGPD, banners de cookies e retenção de dados."),
            ("hyperswitch-gateway", "Roteador de pagamentos open-source (Juspay Hyperswitch) para conexão direta com adquirentes e Pix.")
        ],
        "prereqs": "Zero dependências externas.",
        "example_prompt": "Analise esta cláusula de rescisão de consultoria esportiva e adeque às normas do Código de Defesa do Consumidor brasileiro."
    },
    {
        "id": "a-obsidian",
        "title": "📓 `/a-obsidian` — Gestão do Cofre Obsidian, Notas Atômicas & Canvas",
        "desc": "Hub oficial de gestão de conhecimento pessoal (PKM) e documentação técnica contínua no cofre Obsidian, estruturando notas atômicas em Markdown com wikilinks bidirecionais, bancos estruturados .base e mapas visuais .canvas.",
        "commands": ["/a-obsidian", "@obsidian-flow"],
        "satellites": [
            ("obsidian-flow", "Fluxo unificado de ingestão, organização e manutenção do cofre Obsidian-Cofre-Montanha."),
            ("obsidian-cli", "Comandos de terminal para ler, pesquisar, criar notas e gerenciar plugins no cofre."),
            ("obsidian-markdown", "Criação de notas ricas em Obsidian Flavored Markdown com callouts e frontmatter."),
            ("obsidian-bases", "Gestão de bancos de dados estruturados em arquivos .base locais sem bancos pesados."),
            ("json-canvas", "Criação e edição de arquivos visuais JSON Canvas (.canvas) com nós, grupos e setas."),
            ("knap", "Renderizador de notas estruturadas a partir de dados brutos e templates predefinidos.")
        ],
        "prereqs": "Obsidian instalado.",
        "example_prompt": "Crie uma nota atômica sobre 'Periodização Ondulatória Diária' no cofre, interligando com as notas de Força e Lyle McDonald via wikilinks."
    },
    {
        "id": "a-procedimento",
        "title": "📑 `/a-procedimento` — Central de Extração de SOPs, Atas & Regras",
        "desc": "Central de transformação de áudios brutos de reuniões, anotações desorganizadas e materiais salvos em Procedimentos Operacionais Padrão (SOPs) determinísticos, atas executivas e diretrizes de execução claras.",
        "commands": ["/a-procedimento"],
        "satellites": [
            ("extrair-procedimento", "Extração sistemática de regras de negócio e passos acionáveis a partir de atas brutas."),
            ("extrair-procedimento-fotos", "Criação de procedimentos para direcionamento e geração de fotos pelo /photo."),
            ("extrair-procedimento-instagram", "Padronização de workflows para esteira editorial de publicações no Instagram."),
            ("extrair-procedimento-xai", "Documentação estruturada do processo de tomada de decisão com caixa de vidro."),
            ("criar-procedimento", "Manual mestre de design de SOPs com papéis, entradas, saídas e critérios de aceite."),
            ("padronizar-arquitetura-agentes", "Documentação técnica de pipelines multiagente que elimina inconsistências.")
        ],
        "prereqs": "Zero dependências externas.",
        "example_prompt": "Pegue esta transcrição caótica de reunião de 40 minutos e transforme em um SOP passo a passo com papéis, ferramentas e checklist."
    },
    {
        "id": "a-reversa",
        "title": "🧬 `/a-reversa` — Engenharia Reversa Clean-Room em 5 Fases & Descompilação",
        "desc": "Central de engenharia reversa avançada para descompilação de binários e APKs Android, engenharia reversa de APIs de rede não documentadas e reconstrução limpa e independente (clean-room) com paridade de design e funcionalidade.",
        "commands": ["/a-reversa", "/replica", "@replica"],
        "satellites": [
            ("replica", "Framework clean-room em 5 fases: Recon ➔ Modelagem ➔ Tokens ➔ Build ➔ Diff."),
            ("replica-*", "Sub-skills modulares para cada fase do ciclo de réplica limpa independente."),
            ("engenhariareversa", "Roteador mestre de engenharia reversa (modos deep, visual e full)."),
            ("apktool-modifier", "Descompilação, modificação de manifest/smali e reassinatura de APKs Android."),
            ("projetor-hy320-otimizador", "Engenharia reversa de firmwares e otimização de baixo nível para Androids modestos."),
            ("reverse-api-recorder", "Capturador de tráfego de rede gerando código automático Python/TS para APIs legadas."),
            ("rea", "Inspeção e auditoria de binários, executáveis e drivers de dispositivos."),
            ("clonar-interface-mimic", "Extração de árvores de layout de aplicativos mobile via inspeção visual."),
            ("screenshot-to-code", "Conversão direta de screenshots e mockups em código Tailwind/React fiel."),
            ("craft-anything", "Motor de engenharia reversa e reconstrução limpa em Rust com mais de 300 ferramentas.")
        ],
        "prereqs": "apktool, Java JRE, Playwright (para extração visual).",
        "example_prompt": "Inspecione esta chamada de API não documentada de um site legado e gere um cliente TypeScript tipado para consumi-la."
    },
    {
        "id": "a-seguranca",
        "title": "🛡️ `/a-seguranca` — Portão Mestre de Segurança Pré-Commit, OWASP & RLAUR",
        "desc": "Muralha de segurança mandatória pré-commit e pré-deploy, executando auditoria estrita contra vazamento de credenciais (Regra RLAUR), vulnerabilidades OWASP Top 10, revisão de pull requests sem falsos positivos e higienização determinística de código.",
        "commands": ["/a-seguranca", "@gatekeeper"],
        "satellites": [
            ("gatekeeper", "Portão central que bloqueia commits ou pushes que contenham segredos ou falhas críticas."),
            ("Claude-BugHunter", "Varredura baseada em relatórios reais do HackerOne para encontrar falhas de lógica em endpoints."),
            ("security-audit", "Auditoria de segurança para detecção de vulnerabilidades comuns da web."),
            ("coderabbit", "Revisão automatizada de código com foco em arquitetura limpa e testes de borda."),
            ("review", "Inspeção de pull requests locais, complexidade ciclomática e aderência a padrões sênior."),
            ("open-kritt", "Detecção precisa de vulnerabilidades em código-fonte eliminando falsos positivos."),
            ("skillspector", "Scanner de segurança da NVIDIA para auditoria de skills, regras e ferramentas MCP."),
            ("ghostaction-defense", "Proteção contra supply-chain attacks e injeções em workflows do GitHub Actions."),
            ("seguranca-api-keys", "Regra RLAUR inegociável: proibição de credenciais em texto puro e proxies inseguros."),
            ("turnitout", "Remoção de caracteres Unicode invisíveis (zero-width spaces), metadados C2PA e rastreadores."),
            ("osint-footprint", "Auditoria passiva de pegada digital e exposição pública de nomes de usuário e e-mails."),
            ("deepeval", "Avaliação formal de respostas de LLMs contra alucinações e vazamentos em pipelines RAG."),
            ("sugestao-ativa", "Protocolo mandatório de sinalização de riscos ocultos e otimizações em toda resposta de código.")
        ],
        "prereqs": "Git.",
        "example_prompt": "Audite meu repositório antes de eu subir para produção, checando se há chaves expostas no histórico ou brechas de injeção SQL."
    },
    {
        "id": "a-tutor",
        "title": "🎓 `/a-tutor` — Tutor Socrático Ativo, Treino de Idiomas & Whisper Offline",
        "desc": "Central de aprendizado acelerado e estudo ativo, transformando livros e PDFs densos em questionários socráticos interativos, flashcards para repetição espaçada no Obsidian e transcrição local 100% offline via Whisper.",
        "commands": ["/a-tutor"],
        "satellites": [
            ("deep-tutor", "Transforma PDFs e livros técnicos em questionários socráticos dinâmicos com feedback."),
            ("criar-tutor-idioma", "Simulação de conversação em tempo real para destravar fala em novos idiomas."),
            ("reuniao-local-whisper", "Assistente de reuniões e transcrição local de áudio via Whisper offline com privacidade total."),
            ("papermorph", "Converte livros e manuais em experiências interativas navegáveis."),
            ("anydoc", "Conversor universal de DOCX, XLSX e PDF em Markdown limpo sem gastar tokens de visão."),
            ("pdfcraft", "Processamento local de PDFs para extração de texto, renderização em imagem e compressão."),
            ("pdf-triagem", "Triador determinístico que identifica se o PDF possui texto nativo ou requer OCR.")
        ],
        "prereqs": "Whisper local (faster-whisper ou openai-whisper) para transcrição de áudio.",
        "example_prompt": "Carregue este capítulo sobre biomecânica da coluna e atue como um professor socrático, me fazendo perguntas progressivas."
    },
    {
        "id": "a-understand",
        "title": "🧠 `/a-understand` — Cartografia de Codebases, Grafos AST & Inspeção Remota",
        "desc": "Hub mestre de compreensão profunda de arquitetura de software, geração de grafos de conhecimento de código (AST), mapeamento de fluxos de domínio e auditoria cirúrgica de repositórios remotos sem necessidade de clone.",
        "commands": ["/a-understand"],
        "satellites": [
            ("understand", "Análise de codebase e geração de grafo interativo de nós e relacionamentos."),
            ("understand-chat", "Interface de perguntas e respostas contextualizada no grafo de conhecimento do projeto."),
            ("understand-dashboard", "Painel web interativo local para navegação visual da arquitetura da aplicação."),
            ("understand-diff", "Análise do blast radius de pull requests, identificando módulos impactados."),
            ("understand-domain", "Extração de jornadas de negócio de ponta a ponta a partir do código."),
            ("understand-explain", "Explicação cirúrgica de funções complexas com mapeamento de dependências."),
            ("understand-figma", "Integração de design tokens e telas do Figma diretamente ao grafo do código."),
            ("understand-knowledge", "Extração de entidades e criação de grafos conceituais a partir de bases Markdown."),
            ("understand-onboard", "Geração de guias acelerados de onboarding para novos engenheiros na codebase."),
            ("auto-ontology", "Framework da NVIDIA para construção de ontologias semânticas determinísticas."),
            ("code-floorplan", "Mapeamento em planta baixa arquitetural (Setores, Motores, Persistência, Pontes)."),
            ("git-url-tricks", "Inspeção remota de repositórios no GitHub usando atalhos github.dev, .diff e raw."),
            ("sequential-thinking", "Decomposição sequencial de hipóteses de impacto antes de refatorar código."),
            ("context7", "Injeção automática de documentação precisa e versionada das bibliotecas do projeto.")
        ],
        "prereqs": "Node.js (para o dashboard visual).",
        "example_prompt": "Mapeie a arquitetura deste projeto, identifique onde a camada de domínio se conecta com o banco e gere o diagrama de fluxo."
    },
    {
        "id": "a-video",
        "title": "🎬 `/a-video` — Estúdio Audiovisual Completo 9:16, Legendas & Motion",
        "desc": "Estúdio local automatizado para produção de vídeos verticais para Reels, Shorts e TikTok, com locução neural em português brasileiro (Antônio/Francisca), legendas dinâmicas animadas estilo Hormozi, sound design e motion graphics determinístico.",
        "commands": ["/a-video", "/insta", "@insta"],
        "satellites": [
            ("montanha-video-studio", "Renderizador headless local acionado via CLI para produzir vídeos 9:16 em poucos segundos."),
            ("claude-animated-shorts", "Geração de animações e layouts dinâmicos em código para vídeos curtos."),
            ("cobalt", "Download limpo de vídeos e áudios de referência sem anúncios ou marcas d'água."),
            ("video-edit", "Corte, junção e manipulação de vídeo via FFmpeg em linha de comando."),
            ("video-toolkit", "Pipeline com vozes neurais, geração visual e renderização local."),
            ("video-understand", "Análise e transcrição local de vídeos via extração de frames FFmpeg e Whisper."),
            ("pixelle-video", "Pipeline autônomo local para produção de vídeos verticais com legendas .ass estilizadas."),
            ("producao-video-hypit", "Produção automatizada orientada a agentes usando Hypit e FFmpeg."),
            ("motionmaxxing", "Motor determinístico de motion graphics (GSAP/CSS/Three.js) com quality gates G0-G5."),
            ("motion-skills", "Padrões matemáticos de animação e tipografia cinética."),
            ("earshot-audio", "Design acústico, análise espectral e masterização de SFX para vídeos."),
            ("rhubarb-lip-sync", "Sincronização labial precisa a partir de áudios para animações 2D/3D."),
            ("cine", "Diretor de fotografia e prompts cinematográficos com 34 comandos especializados."),
            ("cinema-prompt-studio", "Estilos de estúdio, movimentos de câmera e esquemas de iluminação."),
            ("higgsfield-effects", "Efeitos visuais e movimentos de câmera cinematográficos."),
            ("assistir-video-ia", "Análise de vídeos com deduplicação de frames para economia de contexto."),
            ("onetake", "Geração de demos de produtos e vídeos cinéticos em HTML puro sem dependências pesadas."),
            ("ltx-video", "Motor local open-source para geração de vídeo por difusão em tempo real."),
            ("kokon-photo", "Editor de fotos 100% local com linguagem natural sem envio para nuvem."),
            ("prompt-brand-reveal-916", "Template de revelação de marca a 60 FPS com física elástica e som sincronizado.")
        ],
        "prereqs": "FFmpeg instalado no PATH do sistema, Python com pacote edge-tts.",
        "example_prompt": "Pegue este roteiro de 45 segundos sobre 'Mito do Joelho no Agachamento', gere a narração neural, aplique legendas estilo Hormozi e renderize em 9:16."
    }
]

def generate_markdown(skill):
    satellites_md = "\n".join([f"- **`{name}`**: {desc}" for name, desc in skill["satellites"]])
    commands_md = " ".join([f"`{c}`" for c in skill["commands"]])
    
    return f"""# {skill["title"]}

> Master Skill oficial do [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
> **Comandos rápidos**: {commands_md}

---

## 📋 Visão Geral

{skill["desc"]}

Esta master skill opera sob a **diretiva incondicional do motor `@eco`**, garantindo:
- **Zero Token Waste**: Roteamento dinâmico entre tiers locais e modelos externos gratuitos.
- **Disciplina Stop-the-Line**: Validação estrita com prova determinística de execução.
- **Foco Cognitivo Executivo**: Sem rodeios, preâmbulos ou preenchimentos vazios — respostas começam diretamente pela ação.

---

## 🧬 Skills Satélites Fundidas ({len(skill["satellites"])} Módulos)

Esta master skill consolida e substitui as seguintes ferramentas especializadas:

{satellites_md}

---

## ⚡ Como Instalar Individualmente

Se você deseja usar apenas esta master skill no seu assistente de IA favorito:

### 1. No Google Antigravity
Execute no terminal do sistema:
```powershell
# Windows PowerShell
$url = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/{skill['id']}/SKILL.md"
$dest = "$HOME\\.gemini\\config\\skills\\{skill['id']}\\SKILL.md"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Invoke-WebRequest -Uri $url -OutFile $dest
```

```bash
# Linux / macOS
mkdir -p ~/.gemini/config/skills/{skill['id']}
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/{skill['id']}/SKILL.md -o ~/.gemini/config/skills/{skill['id']}/SKILL.md
```

### 2. No Claude Code
```bash
mkdir -p ~/.claude/skills/{skill['id']}
curl -fsSL https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main/skills/{skill['id']}/SKILL.md -o ~/.claude/skills/{skill['id']}/SKILL.md
```

### 3. No Cursor / Windsurf / ChatGPT Custom Instructions
Copie o conteúdo de [`SKILL.md`](SKILL.md) e cole diretamente no seu arquivo `.cursorrules` ou nas diretrizes customizadas do assistente.

---

## 🎯 Exemplos de Invocação & Prompts

### Invocação Direta
Basta digitar `{skill['commands'][0]}` ou pedir a tarefa diretamente:
```text
{skill['example_prompt']}
```

---

## ⚙️ Pré-Requisitos do Sistema
- **Ambiente**: {skill["prereqs"]}
- **Protocolo @eco**: Compatível com qualquer LLM moderno (Gemini 2.5 Flash/Pro, Claude 3.5 Sonnet, GPT-4o, DeepSeek R1, LLaMA 3.3).

---

## 📄 Licença
Distribuído sob licença aberta MIT através do ecossistema [Eco Protocol](https://github.com/Coach-Montanha/montanha-protocol).
"""

TARGET_DIRS = [
    r"c:\Users\Administrator\Documents\Projetos\montanha-protocol\skills",
    r"C:\Users\Administrator\.gemini\config\plugins\efficiency-toolkit\skills",
    r"C:\Users\Administrator\.gemini\config\skills"
]

for skill in SKILLS_DATA:
    md_content = generate_markdown(skill)
    for base_dir in TARGET_DIRS:
        skill_dir = os.path.join(base_dir, skill["id"])
        os.makedirs(skill_dir, exist_ok=True)
        readme_path = os.path.join(skill_dir, "README.md")
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(md_content)

print(f"Sucesso! Gerados 18 READMEs dedicados em {len(TARGET_DIRS)} locais.")
