<#
  Copia para o HD externo o que o Git NÃO leva e não dá para baixar de novo. A lista é calculada na hora (arquivos ignorados pelo
  Git, menos o que o preparar-maquina.ps1 recria), então vale também para o que for criado depois.
  Uso:  powershell -ExecutionPolicy Bypass -File 05-ferramentas\maquina\backup-hd.ps1 -Destino E:\Backup-GEStudio [-Simular]
  Numa máquina nova, depois do git clone: copie o conteúdo de <Destino>\GEStudio por cima de C:\GE_Studio.
  Não copia segredos (.env, tokens, chaves). Não apaga nada.
#>
param([Parameter(Mandatory)][string]$Destino, [switch]$Simular)
$ErrorActionPreference = 'Stop'
$Studio = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$recriavel = '(^|/)(venv|\.venv|node_modules|__pycache__|\.hyperframes|work|renders)/|^05-ferramentas/(voicestudio/(runtime|modelos-hf|repo|instalador|logs)|edge-tts|kokoro)/|kokoro|(^|/)(\.env|token[^/]*\.json|client_secret[^/]*\.json|credentials[^/]*\.json)|\.(key|pem|pyc)$|(^|/)\.tmp-'
$arquivos = git -C $Studio -c core.quotepath=off ls-files --others --exclude-standard
$arquivos += git -C $Studio -c core.quotepath=off ls-files --others --ignored --exclude-standard
$arquivos = $arquivos | Where-Object { $_ -notmatch $recriavel } | Sort-Object -Unique
$total = 0
foreach ($rel in $arquivos) {
  $origem = Join-Path $Studio $rel
  if (-not (Test-Path -LiteralPath $origem -PathType Leaf)) { continue }
  $total += (Get-Item -LiteralPath $origem -Force).Length
  if (-not $Simular) {
    $alvo = Join-Path $Destino (Join-Path 'GEStudio' $rel)
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $alvo) | Out-Null
    Copy-Item -LiteralPath $origem -Destination $alvo -Force
  }
}
'{0} arquivos do estúdio, {1:N2} GB' -f $arquivos.Count, ($total / 1GB)
# fora da pasta do estúdio: materiais de estudo
$estudos = Join-Path $env:USERPROFILE 'Downloads\estudos'
if (Test-Path $estudos) {
  "materiais de estudo: $estudos"
  if (-not $Simular) { Copy-Item $estudos (Join-Path $Destino 'Downloads-estudos') -Recurse -Force }
}
if ($Simular) { 'Simulação: nada foi copiado.' } else { "Copiado para $Destino" }
