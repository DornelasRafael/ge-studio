# Liga o servidor local do VoiceStudio (porta 3900, só neste computador). Usa o runtime montado em .\runtime\project.
$aqui = $PSScriptRoot
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')
$env:OMNIVOICE_ANALYTICS_DISABLED = '1'
$env:OMNIVOICE_FRONTEND_DIST = "$env:LOCALAPPDATA\Programs\VoiceStudio\resources\frontend\dist"
$env:OMNIVOICE_BUNDLED_UV = "$env:LOCALAPPDATA\Programs\VoiceStudio\resources\tools\uv.exe"
$env:OMNIVOICE_PORT = '3900'
$env:HF_HOME = Join-Path $aqui 'modelos-hf'
$env:PYTHONUTF8 = '1'
$proj = Join-Path $aqui 'runtime\project'
if (-not (Test-Path "$proj\.venv\Scripts\python.exe")) { throw "Runtime não montado em $proj (veja o LEIA-PRIMEIRO.md da migração)." }
Set-Location $proj
& "$proj\.venv\Scripts\python.exe" -m uvicorn main:app --app-dir backend --host 127.0.0.1 --port 3900
