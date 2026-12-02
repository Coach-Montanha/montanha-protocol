param(
    [string]$Skill = "all",
    [string]$Platform = "antigravity"
)

$RepoBase = "https://raw.githubusercontent.com/Coach-Montanha/montanha-protocol/main"
$MasterSkills = @(
    "eco",
    "a-agente", "a-atendimento", "a-browser", "a-coach-montanha", "a-conteudo",
    "a-desktop", "a-gsd", "a-healing", "a-impeccable", "a-infra",
    "a-legal", "a-obsidian", "a-procedimento", "a-reversa", "a-seguranca",
    "a-tutor", "a-understand", "a-video"
)

Write-Host "🌿 Eco Protocol Installer — Suite Master Skills" -ForegroundColor Green

# Determinar diretório de destino (suporta Antigravity, .agents/skills universal, Claude e Cursor)
if ($Platform -eq "claude") {
    $BaseDir = "$HOME\.claude\skills"
} elseif ($Platform -eq "cursor") {
    $BaseDir = "$PWD\.cursor\skills"
} elseif ($Platform -eq "agents") {
    $BaseDir = "$PWD\.agents\skills"
} else {
    $BaseDir = "$HOME\.gemini\config\skills"
}

# Criar diretório base se não existir
New-Item -ItemType Directory -Force -Path $BaseDir | Out-Null

$SkillsToInstall = @()
if ($Skill -eq "all") {
    $SkillsToInstall = $MasterSkills
    Write-Host "📦 Instalando todas as 18 Master Skills para [$Platform] em: $BaseDir" -ForegroundColor Cyan
} else {
    if ($MasterSkills -contains $Skill) {
        $SkillsToInstall = @($Skill)
        Write-Host "🎯 Instalando Master Skill individual [$Skill] para [$Platform] em: $BaseDir" -ForegroundColor Cyan
    } else {
        Write-Host "❌ Skill '$Skill' não reconhecida. Escolha uma das 18 master skills ou use 'all'." -ForegroundColor Red
        exit 1
    }
}

foreach ($s in $SkillsToInstall) {
    $targetFolder = Join-Path $BaseDir $s
    New-Item -ItemType Directory -Force -Path $targetFolder | Out-Null
    
    $skillUrl = "$RepoBase/skills/$s/SKILL.md"
    $skillDest = Join-Path $targetFolder "SKILL.md"
    
    $readmeUrl = "$RepoBase/skills/$s/README.md"
    $readmeDest = Join-Path $targetFolder "README.md"
    
    try {
        Invoke-WebRequest -Uri $skillUrl -OutFile $skillDest -UseBasicParsing -ErrorAction Stop
        Invoke-WebRequest -Uri $readmeUrl -OutFile $readmeDest -UseBasicParsing -ErrorAction SilentlyContinue
        Write-Host "  ✅ [$s] instalada com sucesso." -ForegroundColor Green
    } catch {
        Write-Host "  ⚠️ Erro ao baixar [$s]: $_" -ForegroundColor Yellow
    }
}

# Instalar diretiva global de eficiência AGENTS.md
$rulesDir = "$HOME\.gemini\config\plugins\efficiency-toolkit\rules"
New-Item -ItemType Directory -Force -Path $rulesDir | Out-Null
Invoke-WebRequest -Uri "$RepoBase/rules/AGENTS.md" -OutFile "$rulesDir\AGENTS.md" -UseBasicParsing -ErrorAction SilentlyContinue

Write-Host ""
Write-Host "🎉 Instalação concluída com sucesso!" -ForegroundColor Cyan
Write-Host "🚀 Suas Master Skills já estão ativas com o motor de ultra-eficiência @eco." -ForegroundColor Yellow
