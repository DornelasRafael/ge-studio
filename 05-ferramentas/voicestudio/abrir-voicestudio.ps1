# Abre o VoiceStudio do GE Studio: liga o servidor local (se ainda não estiver ligado) e depois abre o app.
$aqui = $PSScriptRoot
$ok = $false
try { $r = Invoke-RestMethod 'http://127.0.0.1:3900/health' -TimeoutSec 3; $ok = $true } catch {}
if (-not $ok) {
  $log = Join-Path $aqui 'logs'; New-Item -ItemType Directory -Force -Path $log | Out-Null
  if (Test-Path "$log\servidor.err") { Move-Item "$log\servidor.err" "$log\servidor-anterior.err" -Force }
  Start-Process powershell -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$aqui\iniciar-servidor.ps1`"" -RedirectStandardOutput "$log\servidor.log" -RedirectStandardError "$log\servidor.err" -WindowStyle Hidden
  for ($i = 0; $i -lt 90; $i++) { Start-Sleep 2; try { $r = Invoke-RestMethod 'http://127.0.0.1:3900/health' -TimeoutSec 3; if ($r.status -eq 'ok') { break } } catch {} }
}
Start-Process "$env:LOCALAPPDATA\Programs\VoiceStudio\VoiceStudio.exe"
