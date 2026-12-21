# Auditoria Rápida e Não-Destrutiva do Windows (Notebook / Desktop)
# Uso: powershell -ExecutionPolicy Bypass -File skills/a-infra/scripts/pc_audit.ps1
$ErrorActionPreference = 'SilentlyContinue'

Write-Host "=== 1. SISTEMA & HARDWARE ==="
$cs = Get-CimInstance Win32_ComputerSystem
$os = Get-CimInstance Win32_OperatingSystem
$cpu = Get-CimInstance Win32_Processor | Select-Object -First 1
Write-Host "Modelo:" $cs.Manufacturer $cs.Model
Write-Host "OS:" $os.Caption $os.Version "(Build" $os.BuildNumber ")"
Write-Host "CPU:" $cpu.Name "Cores:" $cpu.NumberOfCores "Logical:" $cpu.NumberOfLogicalProcessors
Write-Host ("RAM Total: {0:N2} GB | RAM Livre: {1:N0} MB | Virt Livre: {2:N0} MB" -f ($cs.TotalPhysicalMemory/1GB), ($os.FreePhysicalMemory/1024), ($os.FreeVirtualMemory/1024))
Get-PSDrive C | ForEach-Object { Write-Host ("Disco C: Usado {0:N2} GB | Livre {1:N2} GB" -f ($_.Used/1GB), ($_.Free/1GB)) }

Write-Host "`n=== 2. TOP 15 PROCESSOS POR RAM (MB) ==="
Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 15 Name, Id, @{N='RAM_MB';E={[math]::Round($_.WorkingSet64/1MB,1)}}, @{N='CPU_s';E={[math]::Round($_.CPU,1)}} | Format-Table -AutoSize

Write-Host "=== 3. STARTUP (RUN KEYS) ==="
Get-ItemProperty "HKCU:\Software\Microsoft\Windows\CurrentVersion\Run" | Select-Object * -ExcludeProperty PS* | Format-List
Get-ItemProperty "HKLM:\Software\Microsoft\Windows\CurrentVersion\Run" | Select-Object * -ExcludeProperty PS* | Format-List

Write-Host "=== 4. PLANO DE ENERGIA & PAGEFILE ==="
powercfg /getactivescheme
Get-CimInstance Win32_PageFileUsage | Select-Object Name, AllocatedBaseSize, CurrentUsage, PeakUsage | Format-Table -AutoSize

Write-Host "=== 5. TOP 25 PROGRAMAS WIN32 POR TAMANHO ==="
Get-ItemProperty "HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*", "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*", "HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\*" |
  Where-Object { $_.DisplayName } |
  Select-Object DisplayName, @{N='MB';E={[math]::Round($_.EstimatedSize/1024,1)}} |
  Sort-Object MB -Descending | Select-Object -First 25 | Format-Table -AutoSize

Write-Host "=== 6. BLOATWARE APPX COMUNS ==="
$bloat = @('Clipchamp','BingWeather','BingNews','Xbox','Solitaire','Disney','Spotify','TikTok','Teams','OneNote','YourPhone','Copilot','PowerAutomate','CandyCrush','SkypeApp')
Get-AppxPackage | Where-Object { $n = $_.Name; $bloat | Where-Object { $n -match $_ } } | Select-Object Name | Format-Table -AutoSize

Write-Host "=== 7. TEMP & GERENCIADORES DE PACOTES ==="
foreach ($tp in @("$env:TEMP", "C:\Windows\Temp", "$env:USERPROFILE\Downloads", "$env:USERPROFILE\Desktop")) {
  if (Test-Path $tp) {
    $mb = [math]::Round(((Get-ChildItem $tp -Recurse -File | Measure-Object Length -Sum).Sum / 1MB), 1)
    Write-Host "$tp : $mb MB"
  }
}
Get-Command winget, choco, scoop -ErrorAction SilentlyContinue | Select-Object Name, Source
