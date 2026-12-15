# instalar-windows.ps1: prepara o Windows para a skill Motion Edit YT (equivale ao instalar.sh do Mac). Rode uma vez:
#   powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\.claude\skills\motion-edit-yt\scripts\instalar-windows.ps1"
# Instala (se faltar): FFmpeg, Node.js e Python 3.12 (winget), o Python da skill em ~/.motion-edit-yt/venv (WhisperX e cia.)
# e a CLI oficial da Higgsfield (release do GitHub higgsfield-ai/cli, com conferencia do checksum) em ~/.local/bin.
# Liga o modo UTF-8 do Python (PYTHONUTF8=1), porque os scripts leem e gravam texto com acento.
$ErrorActionPreference = 'Stop'
function Update-SessionPath { $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User') }
function Install-WingetPackage($id) {
  winget install -e --id $id --accept-source-agreements --accept-package-agreements --disable-interactivity
  Update-SessionPath
}

Write-Host '== Motion Edit YT: preparando o Windows'
Update-SessionPath
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { Install-WingetPackage 'Gyan.FFmpeg' }
if (-not (Get-Command node -ErrorAction SilentlyContinue)) { Install-WingetPackage 'OpenJS.NodeJS.LTS' }
$py312 = "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"
if (-not (Test-Path $py312)) { Install-WingetPackage 'Python.Python.3.12' }
if (-not (Test-Path $py312)) { throw "Python 3.12 nao encontrado em $py312" }

# --- Python da skill
$V = "$env:USERPROFILE\.motion-edit-yt\venv"
$PY = "$V\Scripts\python.exe"
if (-not (Test-Path $PY)) { & $py312 -m venv $V }
& $PY -m pip install --upgrade pip | Out-Null
Write-Host '== instalando o Python da skill (WhisperX baixa uns 2 GB na primeira vez)'
& $PY -m pip install --retries 10 --timeout 60 numpy scipy opencv-python pillow librosa fonttools faster-whisper whisperx
if ($LASTEXITCODE -ne 0) { throw 'pip install falhou' }

# --- detector de rosto do imagens.py no Windows (OpenCV 5 não tem mais o Haar): YuNet do opencv_zoo oficial
$yunet = "$env:USERPROFILE\.motion-edit-yt\modelos\face_detection_yunet_2023mar.onnx"
if (-not (Test-Path $yunet)) {
  New-Item -ItemType Directory -Force (Split-Path $yunet) | Out-Null
  Invoke-WebRequest -UseBasicParsing 'https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx' -OutFile $yunet
}

# --- CLI da Higgsfield (o install.sh oficial so aceita Mac e Linux; aqui o mesmo passo com o pacote windows do release)
$bin = "$env:USERPROFILE\.local\bin"
if (-not (Test-Path "$bin\higgsfield.exe")) {
  Write-Host '== instalando a CLI da Higgsfield (release oficial)'
  $rel = Invoke-RestMethod -UseBasicParsing 'https://api.github.com/repos/higgsfield-ai/cli/releases/latest' -Headers @{ 'User-Agent' = 'motion-edit-yt-installer' }
  $ver = $rel.tag_name.TrimStart('v')
  $arch = if ($env:PROCESSOR_ARCHITECTURE -eq 'ARM64') { 'arm64' } else { 'amd64' }
  $pacote = "hf_${ver}_windows_$arch.tar.gz"
  $tmp = Join-Path $env:TEMP ('hf-cli-' + [guid]::NewGuid())
  New-Item -ItemType Directory $tmp | Out-Null
  $base = "https://github.com/higgsfield-ai/cli/releases/download/$($rel.tag_name)"
  Invoke-WebRequest -UseBasicParsing "$base/$pacote" -OutFile "$tmp\$pacote"
  Invoke-WebRequest -UseBasicParsing "$base/checksums.txt" -OutFile "$tmp\checksums.txt"
  $linha = Get-Content "$tmp\checksums.txt" | Where-Object { $_ -match ([regex]::Escape($pacote) + '$') } | Select-Object -First 1
  if (-not $linha) { throw "sem checksum para $pacote" }
  $esperado = ($linha -split '\s+')[0].ToLower()
  $atual = (Get-FileHash "$tmp\$pacote" -Algorithm SHA256).Hash.ToLower()
  if ($atual -ne $esperado) { throw "checksum nao confere para $pacote" }
  Write-Host 'checksum conferido'
  tar -xzf "$tmp\$pacote" -C $tmp
  $exe = @("$tmp\hf.exe", "$tmp\hf") | Where-Object { Test-Path $_ } | Select-Object -First 1
  if (-not $exe) { throw 'o pacote da Higgsfield nao trouxe o hf.exe' }
  New-Item -ItemType Directory -Force $bin | Out-Null
  Copy-Item $exe "$bin\higgsfield.exe" -Force
  Remove-Item -Recurse -Force $tmp
}
$userPath = [Environment]::GetEnvironmentVariable('Path','User')
if (($userPath -split ';') -notcontains $bin) { [Environment]::SetEnvironmentVariable('Path', ($userPath.TrimEnd(';') + ';' + $bin), 'User') }
[Environment]::SetEnvironmentVariable('PYTHONUTF8', '1', 'User')
Update-SessionPath
$env:PYTHONUTF8 = '1'

Write-Host '== conferindo'
& "$bin\higgsfield.exe" version
& $PY -c "import whisperx, cv2, librosa, numpy; print('Python da skill ok')"
if ($LASTEXITCODE -ne 0) { throw 'o Python da skill nao abriu os pacotes' }
npx --yes hyperframes@0.9.27 --version
Write-Host ''
Write-Host 'Pronto. Falta entrar na sua conta da Higgsfield (uma vez), num terminal novo:'
Write-Host '    higgsfield auth login'
Write-Host 'Depois feche e abra o app do Claude, para ele enxergar o PATH novo.'
