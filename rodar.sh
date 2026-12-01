#!/bin/sh
set -eu
cd -- "$(dirname -- "$0")"
base=$(pwd -P)
preparador="$base/src/preparar.py"
runtime="$base/.miopia-runtime"
python_local="$base/.venv/bin/python"
python_gerenciado="$runtime/.venv/bin/python"

export PYGAME_HIDE_SUPPORT_PROMPT=1

pronto() {
    "$1" -E "$preparador" --ambiente-pronto >/dev/null 2>&1
}

baixar_uv() (
    # Hashes publicados na release oficial do uv 0.13.10.
    case "$(uname -s):$(uname -m)" in
        Linux:x86_64)
            alvo=x86_64-unknown-linux-gnu
            hash=bf65ac1a0af10f92c522d91ac096c7c0a39657647b155577e7836c2cbbb4526c ;;
        Linux:aarch64)
            alvo=aarch64-unknown-linux-gnu
            hash=14590f644805a6234ffe071154340669e38137f38e60aa9629690119704107d2 ;;
        Darwin:x86_64)
            alvo=x86_64-apple-darwin
            hash=153e03197588204c04fc4c81cc4bafbfa4280222a385e4ee36a87aeec0ae63b4 ;;
        Darwin:arm64)
            alvo=aarch64-apple-darwin
            hash=e419bf07533bdbf48795fc793601c834dd79db57a8c49ce8e25cfe3a8639958d ;;
        *) return 1 ;;
    esac
    case "$alvo" in
        *-linux-gnu) getconf GNU_LIBC_VERSION >/dev/null 2>&1 || return 1 ;;
    esac
    temporario=$(mktemp -d "$runtime/download.XXXXXX") || return 1
    trap 'rm -rf -- "$temporario"' 0
    cd -- "$temporario" || return 1
    pacote="uv-$alvo"
    url="https://releases.astral.sh/github/uv/releases/download/0.13.10/$pacote.tar.gz"
    curl -fLSs --retry 2 --connect-timeout 15 --max-time 120 "$url" -o uv.tar.gz || return 1
    if command -v sha256sum >/dev/null 2>&1; then
        soma=$(sha256sum uv.tar.gz) || return 1
    else
        soma=$(shasum -a 256 uv.tar.gz) || return 1
    fi
    if [ "${soma%% *}" != "$hash" ]; then
        printf '%s\n' "O arquivo do gerenciador uv falhou na verificação de integridade." >&2
        return 1
    fi
    tar -xzf uv.tar.gz "$pacote/uv" && mv -f -- "$pacote/uv" "$runtime/uv"
)

preparar_gerenciado() {
    printf '%s\n' "Preparando o Python 3.13 do Miopia. A primeira instalação usa internet."
    mkdir -p -- "$runtime" || return 1
    if [ ! -x "$runtime/uv" ]; then
        baixar_uv || return 1
    fi
    export UV_PYTHON_INSTALL_DIR="$runtime/python"
    export UV_PYTHON_BIN_DIR="$runtime/bin"
    export UV_PYTHON_INSTALL_BIN=0
    export UV_PYTHON_CACHE_DIR="$runtime/cache/python"
    export UV_CACHE_DIR="$runtime/cache"
    "$runtime/uv" --no-config venv --allow-existing --managed-python --python 3.13 "$runtime/.venv" &&
        "$runtime/uv" --no-config pip install --python "$python_gerenciado" --only-binary :all: \
            --reinstall -r "$base/requirements.txt" &&
        pronto "$python_gerenciado"
}

if pronto "$python_local"; then
    exec "$python_local" -E -m src.main "$@"
fi
if pronto "$python_gerenciado"; then
    exec "$python_gerenciado" -E -m src.main "$@"
fi

for candidato in "$python_local" python3 python python3.15 python3.14 python3.13 python3.12 python3.11 python3.10; do
    if "$candidato" -E "$preparador" --python-suportado >/dev/null 2>&1; then
        if "$candidato" -E "$preparador" --preparar-ambiente; then
            exec "$python_local" -E -m src.main "$@"
        fi
        break
    fi
done

if preparar_gerenciado; then
    exec "$python_gerenciado" -E -m src.main "$@"
fi

aviso="Não foi possível preparar o Python do Miopia. Verifique a conexão e se esta pasta permite gravação. Para instalação manual, consulte o README."
printf '%s\n' "$aviso" >&2
if [ -n "${DISPLAY:-${WAYLAND_DISPLAY:-}}" ] && command -v zenity >/dev/null; then
    zenity --error --title=Miopia --text="$aviso" || :
fi
exit 1
