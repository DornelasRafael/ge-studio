<#
  Prepara esta máquina para o GE Studio depois do `git clone` (ou de um `git pull` que mudou ferramentas).
  Recria o que NÃO vai para o Git. **Antes de instalar qualquer coisa, confere se a máquina já tem**; o que já existe é pulado.
  Passo a passo manual e explicações: RECRIAR-AMBIENTES.md (mesma pasta).

  Uso (PowerShell, na pasta do GE Studio):
    powershell -ExecutionPolicy Bypass -File 05-ferramentas\maquina\preparar-maquina.ps1 -Simular      (só confere e mostra)
    powershell -ExecutionPolicy Bypass -File 05-ferramentas\maquina\preparar-maquina.ps1 [-InstalarProgramas] [-VoiceStudio]
  Partes:
    sempre               confere programas; liga as skills ao Git; motion-edit-yt (se faltar); ferramentas e modelos
                         de visão e áudio (se faltar; ~1,4 GB)
    -InstalarProgramas   instala pelo winget SÓ o que faltar (Python, FFmpeg, Node, uv, Git, GitHub CLI)
    -VoiceStudio         app oficial (SHA256 conferido) + runtime Python (uv sync travado), cada um só se faltar
  Não conecta conta nenhuma (o GitHub já deve estar logado para clonar) e não apaga nada.
#>
param(
  [switch]$InstalarProgramas,
  [switch]$VoiceStudio,
  [switch]$Simular
)
$ErrorActionPreference = 'Stop'
$Maquina = $PSScriptRoot
$Studio = (Resolve-Path (Join-Path $Maquina '..\..')).Path
$Ferr = Join-Path $Studio '05-ferramentas'
$SkillsRepo = Join-Path $Studio '06-skills'
$SkillsClaude = Join-Path $env:USERPROFILE '.claude\skills'
$Data = Get-Date -Format 'yyyy-MM-dd-HHmm'
function Passo($t) { Write-Host "`n== $t" -ForegroundColor Cyan }
function Fazer($descricao, [scriptblock]$acao) { if ($Simular) { Write-Host "[simulação] $descricao" } else { Write-Host $descricao; & $acao } }
function Baixar-Conferido($url, $destino, $sha) {
  if ((Test-Path $destino) -and ((Get-FileHash $destino -Algorithm SHA256).Hash -eq $sha.ToUpper())) { Write-Host "ok (já baixado): $destino"; return }
  Fazer "baixando $url" {
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $destino) | Out-Null
    $tmp = "$destino.baixando"; Invoke-WebRequest $url -OutFile $tmp -UseBasicParsing
    $h = (Get-FileHash $tmp -Algorithm SHA256).Hash
    if ($h -ne $sha.ToUpper()) { Remove-Item $tmp; throw "SHA256 diferente em $url (esperado $sha, veio $h). Nada foi instalado." }
    Move-Item $tmp $destino -Force; Write-Host '  conferido (SHA256 ok)'
  }
}
if ($Studio -ne 'C:\GE_Studio') { Write-Warning "O estúdio está em $Studio. Os scripts das skills esperam C:\GE_Studio: peça ao Claude para ajustar." }

Passo '1. Programas (confere; instala só o que faltar)'
$programas = [ordered]@{ python = 'Python.Python.3.12'; ffmpeg = 'Gyan.FFmpeg'; node = 'OpenJS.NodeJS.LTS'; uv = 'astral-sh.uv'; git = 'Git.Git'; gh = 'GitHub.cli' }
$faltam = @()
foreach ($p in $programas.Keys) {
  $c = Get-Command $p -ErrorAction SilentlyContinue
  if ($c) { Write-Host "ok   $p ($($c.Source))" } else { Write-Host "FALTA $p"; $faltam += $p }
}
if ($faltam) {
  if ($InstalarProgramas) {
    foreach ($p in $faltam) { Fazer "winget install $($programas[$p])" { winget install --id $programas[$p] -e --accept-package-agreements --accept-source-agreements } }
    Write-Warning 'Feche e abra o PowerShell e rode este script de novo.'; if (-not $Simular) { exit 0 }
  } elseif (-not $Simular) { throw ('Faltam: ' + ($faltam -join ', ') + '. Rode com -InstalarProgramas.') }
}

Passo '2. Skills (atalhos da pasta do Claude para 06-skills do Git)'
if (-not (Test-Path $SkillsClaude)) { Fazer "cria $SkillsClaude" { New-Item -ItemType Directory -Force -Path $SkillsClaude | Out-Null } }
Get-ChildItem $SkillsRepo -Directory | ForEach-Object {
  $link = Join-Path $SkillsClaude $_.Name
  $item = Get-Item $link -ErrorAction SilentlyContinue
  if ($item -and $item.LinkType -eq 'Junction' -and $item.Target -contains $_.FullName) { Write-Host "ok   $($_.Name)"; return }
  if ($item) {
    $bk = Join-Path $env:USERPROFILE ".claude\skills-backup-$Data"
    Fazer "  $($_.Name): já existe uma cópia solta -> guardo em $bk" { New-Item -ItemType Directory -Force -Path $bk | Out-Null; Move-Item $link (Join-Path $bk $_.Name) }
  }
  Fazer "  $($_.Name): ligando ao Git" { New-Item -ItemType Junction -Path $link -Target $_.FullName | Out-Null }
}
# agentes das skills (06-skills\*\agents\*.md) vão para ~\.claude\agents (cópia; rode de novo depois de um git pull)
$AgentesClaude = Join-Path $env:USERPROFILE '.claude\agents'
Get-ChildItem (Join-Path $SkillsRepo '*\agents\*.md') -ErrorAction SilentlyContinue | ForEach-Object {
  Fazer "  agente $($_.BaseName): copiando" { New-Item -ItemType Directory -Force -Path $AgentesClaude | Out-Null; Copy-Item $_.FullName $AgentesClaude -Force }
}

Passo '2b. Blender, ligação com o Claude (MCP) e leitura dos limites de uso'
if (Test-Path 'C:\Program Files\Blender Foundation') { Write-Host 'ok   Blender' }
elseif ($InstalarProgramas) { Fazer 'winget install BlenderFoundation.Blender' { winget install --id BlenderFoundation.Blender -e --accept-package-agreements --accept-source-agreements } }
else { Write-Host 'FALTA Blender (rode com -InstalarProgramas)' }
if (Get-Command claude -ErrorAction SilentlyContinue) {
  if (Test-Path "$env:USERPROFILE\.claude.json") { $temMcp = Select-String -Path "$env:USERPROFILE\.claude.json" -Pattern '"mcp-for-blender"' -Quiet }
  if ($temMcp) { Write-Host 'ok   MCP do Blender' } else {
    Fazer 'registrando o MCP do Blender (telemetria desligada)' { claude mcp add blender -s user -e DISABLE_TELEMETRY=true -e BLENDER_MCP_DISABLE_TELEMETRY=true -- uvx mcp-for-blender }
    Write-Host '  no Blender: uvx mcp-for-blender install-addon, ativar o add-on, Connect, ligar PolyHaven/Meshy e colar a chave do Meshy'
  }
} else { Write-Warning 'comando claude não encontrado: MCP do Blender não registrado' }
# xatlas + pymeshlab para o Python do Blender (skill character-animation: refazer_uv, conferir_cabecas); ficam fora do Blender e do Git
$pyBlender = Get-ChildItem 'C:\Program Files\Blender Foundation\Blender *\*\python\bin\python.exe' -ErrorAction SilentlyContinue | Sort-Object FullName | Select-Object -Last 1
$pyLibs = Join-Path $Ferr 'blender-pylibs'
if (Test-Path (Join-Path $pyLibs 'pymeshlab')) { Write-Host 'ok   xatlas e pymeshlab do Blender' }
elseif ($pyBlender) { Fazer 'instalando xatlas 0.0.11 e pymeshlab 2025.7.post1 para o Blender' { & $pyBlender.FullName -m pip install --target $pyLibs --no-deps 'xatlas==0.0.11' 'pymeshlab==2025.7.post1'; if ($LASTEXITCODE -ne 0) { throw 'instalação de xatlas/pymeshlab falhou' } } }
else { Write-Host 'FALTA xatlas/pymeshlab do Blender (instale o Blender e rode de novo)' }
# Meshy (skill character-animation): a chave é pessoal, então aqui só avisa; registrar à mão (MIGRACAO.md)
if ((Test-Path "$env:USERPROFILE\.claude.json") -and (Select-String -Path "$env:USERPROFILE\.claude.json" -Pattern '"@meshy-ai/meshy-mcp-server"' -Quiet)) { Write-Host 'ok   MCP do Meshy' }
else { Write-Host 'FALTA MCP do Meshy: claude mcp add -s user meshy --env MESHY_API_KEY=<sua chave> -- cmd /c npx -y @meshy-ai/meshy-mcp-server' }
# three + esbuild do molde A (usados pelo diretor-animacao e pelos scripts da character-animation); versões travadas no lock
$moldeA = Join-Path $SkillsRepo 'diretor-animacao\moldes\a-cartoon-3d'
if (Test-Path (Join-Path $moldeA 'node_modules\three')) { Write-Host 'ok   pacotes do molde A' }
elseif (Test-Path (Join-Path $moldeA 'package-lock.json')) { Fazer 'npm ci no molde A (three, esbuild)' { Push-Location $moldeA; try { npm ci --no-audit --no-fund } finally { Pop-Location } } }
# Remotion + three/R3F/drei compartilhados na raiz (todos os vídeos usam daqui; versões no package-lock.json da raiz)
if (Test-Path (Join-Path $Studio 'node_modules\@remotion\cli')) { Write-Host 'ok   Remotion + three na raiz' }
elseif (Test-Path (Join-Path $Studio 'package-lock.json')) { Fazer 'npm ci na raiz (Remotion 4.0.548, three, R3F, drei)' { Push-Location $Studio; try { npm ci --no-audit --no-fund } finally { Pop-Location } } }
$cfg =Join-Path $env:USERPROFILE '.claude\settings.json'
$dados = if (Test-Path $cfg) { Get-Content $cfg -Raw -Encoding UTF8 | ConvertFrom-Json } else { [pscustomobject]@{} }
if ($dados.statusLine) { Write-Host 'ok   statusLine já definida' } else {
  Fazer 'adicionando a statusLine (limites.py)' {
    if (Test-Path $cfg) { Copy-Item $cfg "$cfg.bak-$Data" }
    $linha = 'python "' + ($Ferr -replace '\\', '/') + '/edicao/scripts/limites.py" gravar'
    $dados | Add-Member -NotePropertyName statusLine -NotePropertyValue ([pscustomobject]@{ type = 'command'; command = $linha })
    [IO.File]::WriteAllText($cfg, ($dados | ConvertTo-Json -Depth 20), (New-Object Text.UTF8Encoding $false))
  }
}

Passo '3. motion-edit-yt (venv próprio em ~\.motion-edit-yt)'
if (Test-Path "$env:USERPROFILE\.motion-edit-yt\venv\Scripts\python.exe") { Write-Host 'ok (já instalada)' } else {
  Fazer 'rodando o instalador da skill' { & powershell -ExecutionPolicy Bypass -File (Join-Path $SkillsRepo 'motion-edit-yt\scripts\instalar-windows.ps1') }
}

Passo '3b. Visão e áudio: MediaPipe, BEN2, Depth Anything V2 Small, CLAP e SAM 2.1 (no mesmo venv)'
$pyEd = "$env:USERPROFILE\.motion-edit-yt\venv\Scripts\python.exe"
if (-not (Test-Path $pyEd)) {
  Fazer 'instalando mediapipe e timm e baixando os modelos (~1,4 GB), depois do passo 3' { throw 'O venv do passo 3 não foi criado. Rode o passo 3 e este script de novo.' }
} else {
  & $pyEd -c "import importlib.util as u, sys; sys.exit(0 if all(u.find_spec(n) for n in ('mediapipe','timm')) else 1)"
  if ($LASTEXITCODE -eq 0) { Write-Host 'ok   mediapipe e timm' } else {
    Fazer 'instalando mediapipe 1.2.3 e timm 1.0.31' {
      # opencv-contrib-python (vem com o mediapipe) divide o mesmo cv2 com o opencv-python: os dois na mesma versão
      $cv = & $pyEd -c "import importlib.metadata as m; print(m.version('opencv-python'))"
      # PyTorch e NumPy ficam exatamente como estão (inclusive a variante +cpu ou +cu): se precisar trocar, o uv falha
      $fixos = @(& $pyEd -c "import importlib.metadata as m; print('\n'.join(n + '==' + m.version(n) for n in ('torch','torchvision','torchaudio','numpy')))")
      & uv pip install --python $pyEd 'mediapipe==1.2.3' 'timm==1.0.31' "opencv-python==$cv" "opencv-contrib-python==$cv" 'transformers>=4.57.6,<5' @fixos
      if ($LASTEXITCODE -ne 0) { throw 'instalação do mediapipe/timm falhou' }
    }
  }
  $baixar = Join-Path $Maquina 'baixar-modelos-visao-audio.py'
  if ($Simular) { & $pyEd $baixar --conferir } else {
    & $pyEd $baixar
    if ($LASTEXITCODE -ne 0) { throw 'download dos modelos de visão e áudio falhou' }
  }
}

if ($VoiceStudio) {
  Passo '4. VoiceStudio: app'
  $app = "$env:LOCALAPPDATA\Programs\VoiceStudio"
  if (Test-Path "$app\VoiceStudio.exe") { Write-Host "ok (app instalado): $app" } else {
    $nome = 'VoiceStudio-0.5.9-beta.11-win-x64.exe'
    $rel = Invoke-RestMethod 'https://api.github.com/repos/debpalash/VoiceStudio/releases?per_page=50' -UseBasicParsing
    $asset = $rel | ForEach-Object { $_.assets } | Where-Object { $_.name -eq $nome } | Select-Object -First 1
    if (-not $asset) { throw "Não achei $nome nas versões oficiais do VoiceStudio." }
    $dest = Join-Path $Ferr "voicestudio\instalador\$nome"
    Baixar-Conferido $asset.browser_download_url $dest '67e24e4213975b6ba0d336a1ff836fa1fcce314aded1b8e3064de6aba42b50c7'
    Fazer 'abrindo o instalador (só para o seu usuário). NÃO clique em "Install local runtime" no app: o passo 5 faz isso.' { Start-Process $dest -Wait }
  }

  Passo '5. VoiceStudio: runtime Python (uv sync travado, Python 3.11, CUDA)'
  $rt = Join-Path $Ferr 'voicestudio\runtime'; $proj = Join-Path $rt 'project'
  if (Test-Path "$proj\.venv\Scripts\python.exe") { Write-Host "ok (runtime existe): $proj" }
  elseif (-not (Test-Path "$app\resources\uv.lock") -and -not $Simular) { throw 'Instale o app antes (passo 4).' }
  else {
    Fazer 'copiando as fontes do servidor que vêm dentro do app' {
      New-Item -ItemType Directory -Force -Path $proj | Out-Null
      foreach ($i in 'backend', 'config', 'omnivoice', 'vendor', 'pyproject.toml', 'uv.lock', 'LICENSE', 'README.md') {
        Copy-Item (Join-Path "$app\resources" $i) $proj -Recurse -Force }
    }
    Fazer 'uv sync (baixa ~10 GB: Python 3.11, PyTorch com CUDA e dependências)' {
      $env:UV_CACHE_DIR = "$rt\.uv-cache"; $env:UV_PYTHON_INSTALL_DIR = "$rt\.python"; $env:UV_HTTP_TIMEOUT = '900'; $env:UV_HTTP_RETRIES = '5'; $env:UV_LINK_MODE = 'copy'
      Push-Location $proj; & "$app\resources\tools\uv.exe" sync --frozen --no-dev --managed-python --python 3.11; $cod = $LASTEXITCODE; Pop-Location
      if ($cod -ne 0) { throw "uv sync falhou (código $cod). Veja RECRIAR-AMBIENTES.md." }
    }
  }
  Write-Host 'Depois: ligar o servidor (abrir-voicestudio.ps1) e instalar o motor VoxCPM2 (RECRIAR-AMBIENTES.md, parte VoiceStudio).'
}

Passo 'Pronto'
Write-Host 'Abra o Claude Code em' $Studio 'e diga: "siga o 05-ferramentas\maquina\RECRIAR-AMBIENTES.md e confira a máquina".' -ForegroundColor Green
