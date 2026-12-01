$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$env:PYGAME_HIDE_SUPPORT_PROMPT = '1'
$preparar = Join-Path $PSScriptRoot 'src/preparar.py'
$venv = Join-Path $PSScriptRoot '.venv/Scripts/python.exe'
$runtime = Join-Path $PSScriptRoot '.miopia-runtime'
$ambienteGerenciado = Join-Path $runtime '.venv'
$pythonGerenciado = Join-Path $ambienteGerenciado 'Scripts/python.exe'

function Testar-Python {
    param($executavel, $opcoes, $modo)
    $ErrorActionPreference = 'SilentlyContinue'
    & $executavel @opcoes -E $preparar $modo *> $null
    return ($? -and $LASTEXITCODE -eq 0)
}

function Testar-Ambiente($executavel) {
    return ((Test-Path -LiteralPath $executavel -PathType Leaf) -and
        (Testar-Python $executavel @() '--ambiente-pronto'))
}

function Preparar-AmbienteExistente {
    if ((Test-Path -LiteralPath $venv -PathType Leaf) -and
        (Testar-Python $venv @() '--python-suportado')) {
        & $venv -E $preparar --preparar-ambiente
        return
    }
    # Impede que o gerenciador do Windows instale um Python fora da pasta do jogo.
    $env:PYTHON_MANAGER_AUTOMATIC_INSTALL = 'false'
    $env:PYLAUNCHER_ALLOW_INSTALL = $null
    $py = Get-Command py.exe -CommandType Application -ErrorAction SilentlyContinue
    if ($py) {
        foreach ($versao in '3.15', '3.14', '3.13', '3.12', '3.11', '3.10') {
            if (Testar-Python $py.Source @("-$versao") '--python-suportado') {
                & $py.Source "-$versao" -E $preparar --preparar-ambiente
                return
            }
        }
    }
    foreach ($python in (Get-Command python.exe -All -CommandType Application -ErrorAction SilentlyContinue)) {
        # Evita abrir a Microsoft Store quando python.exe e apenas um atalho.
        if ($python.Source -like "$env:LOCALAPPDATA\Microsoft\WindowsApps\python.exe") { continue }
        if (Testar-Python $python.Source @() '--python-suportado') {
            & $python.Source -E $preparar --preparar-ambiente
            return
        }
    }
}

function Instalar-Uv($uv) {
    $versaoUv = '0.13.10'
    $padraoVersao = '^uv ' + [regex]::Escape($versaoUv) + '(?:\s|$)'
    $ErrorActionPreference = 'SilentlyContinue'
    if ((Test-Path -LiteralPath $uv -PathType Leaf) -and
        ((& $uv --version 2>$null) -match $padraoVersao)) { return }
    $ErrorActionPreference = 'Stop'

    $arquitetura = $env:PROCESSOR_ARCHITEW6432
    if (!$arquitetura) { $arquitetura = $env:PROCESSOR_ARCHITECTURE }
    # SHA-256 publicados na release oficial da Astral.
    switch ($arquitetura) {
        'AMD64' {
            $alvo = 'x86_64'
            $sha = '297b3881fe1adfb922becc2c1613202abb41dc83ea5ff43d472aa087ca1f8683'
        }
        'ARM64' {
            $alvo = 'aarch64'
            $sha = 'f223bcd3fa010174ffeeb885cc1d5334bb81388640c65baa5b8b42b47017337e'
        }
        'x86' {
            $alvo = 'i686'
            $sha = 'ea400c4d77a201e300b986387d83a65b26080bd5154b90e339de73395b08ce84'
        }
        default { throw "Arquitetura do Windows sem instalacao automatica: $arquitetura" }
    }

    $temporario = Join-Path $runtime ('uv-' + [guid]::NewGuid())
    [void][IO.Directory]::CreateDirectory($temporario)
    try {
        $zip = Join-Path $temporario 'uv.zip'
        $url = "https://releases.astral.sh/github/uv/releases/download/$versaoUv/uv-$alvo-pc-windows-msvc.zip"
        [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
        Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile $zip -TimeoutSec 180
        $dados = [IO.File]::OpenRead($zip)
        $algoritmo = [Security.Cryptography.SHA256]::Create()
        try {
            $hash = [BitConverter]::ToString($algoritmo.ComputeHash($dados)).Replace('-', '')
        } finally {
            $algoritmo.Dispose()
            $dados.Dispose()
        }
        if ($hash -ne $sha) {
            throw 'O download do uv nao corresponde ao checksum publicado.'
        }
        Add-Type -AssemblyName System.IO.Compression.FileSystem
        $arquivo = [IO.Compression.ZipFile]::OpenRead($zip)
        $binario = Join-Path $temporario 'uv.exe'
        try {
            $entrada = $arquivo.GetEntry('uv.exe')
            if (!$entrada) { throw 'O arquivo oficial do uv nao contem uv.exe.' }
            [IO.Compression.ZipFileExtensions]::ExtractToFile($entrada, $binario)
        } finally {
            $arquivo.Dispose()
        }
        Move-Item -LiteralPath $binario -Destination $uv -Force
    } finally {
        Remove-Item -LiteralPath $temporario -Recurse -Force -ErrorAction SilentlyContinue
    }
}

function Preparar-AmbienteGerenciado {
    Write-Host 'Preparando Python 3.13 e Pygame na pasta do Miopia...'
    $uv = Join-Path $runtime 'uv.exe'
    Instalar-Uv $uv
    $env:UV_PYTHON_INSTALL_DIR = Join-Path $runtime 'python'
    $env:UV_CACHE_DIR = Join-Path $runtime 'cache'
    $env:UV_PYTHON_CACHE_DIR = Join-Path $env:UV_CACHE_DIR 'python'
    $env:UV_PYTHON_BIN_DIR = Join-Path $runtime 'bin'
    $env:UV_PYTHON_INSTALL_BIN = '0'
    $env:UV_PYTHON_INSTALL_REGISTRY = '0'
    $env:UV_PYTHON_NO_REGISTRY = '1'
    $env:UV_PYTHON_DOWNLOADS = 'automatic'
    & $uv --no-config venv --clear --managed-python --python 3.13 $ambienteGerenciado
    if ($LASTEXITCODE -ne 0) { throw 'O uv nao conseguiu preparar o Python local.' }
    & $uv --no-config pip install --python $pythonGerenciado --only-binary ':all:' -r (Join-Path $PSScriptRoot 'requirements.txt')
    if ($LASTEXITCODE -ne 0 -or !(Testar-Ambiente $pythonGerenciado)) {
        throw 'O Pygame nao ficou disponivel no ambiente local.'
    }
}

try {
    if (Testar-Ambiente $venv) {
        $python = $venv
    } elseif (Testar-Ambiente $pythonGerenciado) {
        $python = $pythonGerenciado
    } else {
        [void][IO.Directory]::CreateDirectory($runtime)
        try {
            $trava = [IO.File]::Open((Join-Path $runtime 'instalacao.lock'), 'OpenOrCreate', 'ReadWrite', 'None')
        } catch [IO.IOException] {
            throw 'Outra janela do Miopia esta preparando o ambiente. Aguarde e tente novamente.'
        }
        try {
            if (!(Testar-Ambiente $venv) -and !(Testar-Ambiente $pythonGerenciado)) {
                try {
                    Preparar-AmbienteExistente
                } catch {
                    Write-Warning "O Python existente nao preparou o jogo. Tentando o ambiente privado."
                }
            }
            if (Testar-Ambiente $venv) {
                $python = $venv
            } else {
                if (!(Testar-Ambiente $pythonGerenciado)) { Preparar-AmbienteGerenciado }
                $python = $pythonGerenciado
            }
        } finally {
            $trava.Dispose()
        }
    }
} catch {
    [Console]::Error.WriteLine("Nao foi possivel preparar o Miopia. Verifique a conexao com a internet e extraia o jogo para uma pasta na qual possa gravar.")
    [Console]::Error.WriteLine($_.Exception.Message)
    exit 1
}

& $python -E -m src.main @args
exit $LASTEXITCODE
