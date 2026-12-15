# Recriar os ambientes numa máquina nova (ou depois de formatar)

O Git leva o projeto, as skills e as regras. **Não leva** os itens abaixo, que são recriados a partir deste guia:
- ambientes Python (venv);
- node_modules;
- modelos de IA;
- o app e o runtime do VoiceStudio;
- vídeos renderizados, gravações brutas e segredos.

O script `preparar-maquina.ps1` (nesta pasta) faz quase tudo sozinho. Este guia explica cada parte e serve para fazer à mão ou
conferir.

**Regra de ouro: antes de instalar qualquer coisa, confira se a máquina já tem.** Cada parte abaixo começa por "Conferir".
Se já tiver, pule.

> Narração: desde 01/12/2026 o estúdio usa **só o VoxCPM2 (VoiceStudio)**. edge-tts e Kokoro foram aposentados e não são
> reinstalados.

---

## 0. Ordem
1. Programas básicos (parte 1)
2. `git clone` deste repositório em `C:\GE_Studio` (parte 2)
3. `preparar-maquina.ps1 -Simular`, depois de verdade (partes 3 e 4)
4. VoiceStudio + VoxCPM2 (parte 5)
5. Conferência final (parte 6)

## 1. Programas básicos
**Conferir** (PowerShell):
```
foreach ($p in 'python','ffmpeg','node','uv','git','gh') { $c = Get-Command $p -ErrorAction SilentlyContinue; if ($c) { "ok    $p  $($c.Source)" } else { "FALTA $p" } }
python --version; node --version; ffmpeg -version | Select-Object -First 1
```
**Instalar só o que faltar** (winget; pode pedir confirmação do Windows):
| Programa | Comando | Versão usada em 01/12/2026 |
| --- | --- | --- |
| Python | `winget install --id Python.Python.3.12 -e` | 3.12.10 |
| FFmpeg | `winget install --id Gyan.FFmpeg -e` | 9.1 |
| Node.js | `winget install --id OpenJS.NodeJS.LTS -e` | LTS |
| uv | `winget install --id astral-sh.uv -e` | — |
| Git | `winget install --id Git.Git -e` | 2.56 |
| GitHub CLI | `winget install --id GitHub.cli -e` | — |

Depois de instalar, **feche e abra o PowerShell**: o PATH só atualiza assim.

**Placa de vídeo:** o VoxCPM2 precisa de placa NVIDIA com driver atualizado. Conferir com `nvidia-smi`, que mostra o modelo, a
memória e a versão do CUDA.
**Placa AMD** (sem CUDA): não há CUDA nem ROCm, então **pule a parte 5.2** (os ~10 GB do runtime com
CUDA não servem). Use o app do VoiceStudio instalado, que roda o VoxCPM2 no processador, e o
`05-ferramentas\voicestudio\narrar_voicestudio.py` (detalhes na parte 5). Ou seja: rode o
`preparar-maquina.ps1` **sem** `-VoiceStudio`.

## 2. Repositório
**Conferir:** existe `C:\GE_Studio\.git`?

Se não existir:
1. `gh auth login --hostname github.com --git-protocol https --web`. Mostra um código: cole no navegador e autorize.
2. `git clone <endereço do repositório> "C:\GE_Studio"`.
3. `git -C "C:\GE_Studio" config core.longpaths true`.

O caminho precisa ser `C:\GE_Studio`: os scripts das skills esperam esse caminho.

## 3. Skills
Elas moram em `C:\GE_Studio\06-skills\`. A pasta `%USERPROFILE%\.claude\skills\<skill>` é um **atalho (junção)** para lá, e por
isso um `git pull` atualiza as skills na hora.
- **Conferir:**
  ```
  Get-ChildItem "$env:USERPROFILE\.claude\skills" | Select-Object Name, LinkType
  ```
  Todas devem aparecer como `Junction`.
- **Criar:** `preparar-maquina.ps1` (parte 2 do script). Se já existir uma cópia solta da skill, ela é guardada em
  `.claude\skills-backup-<data>` e substituída pelo atalho.
- À mão:
  ```
  New-Item -ItemType Junction -Path "$env:USERPROFILE\.claude\skills\<skill>" -Target "C:\GE_Studio\06-skills\<skill>"
  ```

## 4. Ambientes Python e Node das skills
| Ambiente | Conferir | Recriar |
| --- | --- | --- |
| motion-edit-yt (WhisperX, OpenCV e o HyperFrames fixado) | existe `%USERPROFILE%\.motion-edit-yt\venv\Scripts\python.exe`? | `powershell -ExecutionPolicy Bypass -File 06-skills\motion-edit-yt\scripts\instalar-windows.ps1`. Ele também instala a CLI da Higgsfield, que fica **sem uso** (política LOCAL_GPT) |
| HyperFrames (Node) | `node "$env:USERPROFILE\.claude\skills\hyperframes\scripts\plugin-cli.mjs" check --json` | o próprio comando baixa o que falta na 1ª vez; nos projetos, `npx hyperframes` usa a versão que o projeto fixar |
| node_modules dos projetos | existe `01-projetos\<projeto>\node_modules`? | só se for mexer no projeto: `npm install` dentro dele |

## 5. VoiceStudio + VoxCPM2 (narração de todos os vídeos)
Versão testada: **VoiceStudio 0.5.9-beta.11** (versão de teste; a primeira que instalou o VoxCPM2 direito no Windows).

### 5.1 App
- **Conferir:** existe `%LOCALAPPDATA%\Programs\VoiceStudio\VoiceStudio.exe`?
- **Instalar:** `preparar-maquina.ps1 -VoiceStudio`. Ele baixa `VoiceStudio-0.5.9-beta.11-win-x64.exe` das versões oficiais do
  GitHub `debpalash/VoiceStudio` e **confere o SHA256** `67e24e4213975b6ba0d336a1ff836fa1fcce314aded1b8e3064de6aba42b50c7`.
  A instalação é só para o seu usuário, sem administrador.
- **Não clique em "Install local runtime"** no app: isso baixaria outros ~8 GB numa segunda pasta. O runtime é a parte 5.2.

### 5.2 Runtime Python (servidor do VoiceStudio)
- **Conferir:** existe `C:\GE_Studio\05-ferramentas\voicestudio\runtime\project\.venv\Scripts\python.exe`?
- **Criar:** `preparar-maquina.ps1 -VoiceStudio`, que faz:
  1. copia `backend`, `config`, `omnivoice`, `vendor`, `pyproject.toml`, `uv.lock`, `LICENSE` e `README.md` de
     `%LOCALAPPDATA%\Programs\VoiceStudio\resources\` para `05-ferramentas\voicestudio\runtime\project\`;
  2. roda o `uv` que vem com o app, com as versões **travadas** no `uv.lock`:
     ```
     $env:UV_CACHE_DIR="...\runtime\.uv-cache"; $env:UV_PYTHON_INSTALL_DIR="...\runtime\.python"; $env:UV_HTTP_TIMEOUT='900'; $env:UV_HTTP_RETRIES='5'; $env:UV_LINK_MODE='copy'
     & "$env:LOCALAPPDATA\Programs\VoiceStudio\resources\tools\uv.exe" sync --frozen --no-dev --managed-python --python 3.11
     ```
     Baixa cerca de 10 GB: Python 3.11, PyTorch 2.10 com CUDA 12.8 e o resto.
- **Ligar o servidor:** `05-ferramentas\voicestudio\abrir-voicestudio.ps1`. Ele liga o servidor na porta 3900 (só neste
  computador, sem estatísticas) e abre o app, que se conecta sozinho a esse servidor.
  - Vale a pena criar um atalho na área de trabalho chamado "VoiceStudio (GE Studio)" apontando para
    `powershell -ExecutionPolicy Bypass -File "C:\GE_Studio\05-ferramentas\voicestudio\abrir-voicestudio.ps1"`.
  - **Conferir:**
    ```
    Invoke-RestMethod http://127.0.0.1:3900/health
    ```
    Deve responder `status = ok`.

### 5.3 Motor VoxCPM2 e modelos
CLI: `$vs = "$env:LOCALAPPDATA\Programs\VoiceStudio\resources\cli\voicestudio.exe"`, com `$env:VOICESTUDIO_URL = 'http://127.0.0.1:3900'`.
- **Conferir:** `& $vs engines list --type tts`. O VoxCPM2 aparece instalado e selecionado?
- **Instalar** (só o que faltar):
  1. `& $vs engines install --type tts voxcpm2`
  2. `& $vs engines progress`, até terminar
  3. `& $vs engines select --type tts voxcpm2`
  - Os modelos são baixados do Hugging Face para `05-ferramentas\voicestudio\modelos-hf`, porque o `iniciar-servidor.ps1` define
    o `HF_HOME` nessa pasta. São vários GB.
- **Privacidade:** nas configurações do app, deixe **desligados** as estatísticas e o envio de erros.
- **Teste:**
  ```
  & $vs speak --voice "<voz>" --engine voxcpm2 --language pt-BR --seed 42 --text "Teste de voz." -o teste.wav
  ```
  Meça o tempo. Num notebook com RTX 4050 levou cerca de 10x a duração do áudio.
- **Vozes:** a voz da GE é a do Antonio: VoxCPM2 + a referência `05-ferramentas\voicestudio\referencias\limpas\ref-antonio-edge.wav`
  (ver `CLAUDE.md`, parte Narração). Vozes salvas dentro do app não vão pelo Git.
- **Cuidados (dos testes de 01/12/2026):**
  - gere **frase por frase**: texto longo com instrução de estilo travou;
  - feche jogos e outros programas de IA, porque o VoxCPM2 usa quase toda a memória da placa;

## 6. Conferência final
```
cd "C:\GE_Studio"; git status; git log --oneline -3
Get-ChildItem "$env:USERPROFILE\.claude\skills" | Select-Object Name, LinkType
Invoke-RestMethod http://127.0.0.1:3900/health
```
Tudo ok? Então o dia a dia é **`git pull` ao começar** e **commit + push ao terminar**. Na dúvida, peça ao Claude para conferir a máquina com este guia.
