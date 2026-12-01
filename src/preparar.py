"""Prepara ou repara o ambiente Python para abrir o jogo."""
import os
from importlib.metadata import version
from pathlib import Path
import shutil
import subprocess
import sys
import time

RAIZ = Path(__file__).resolve().parents[1]
VENV = RAIZ / ".venv"
BIN = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def python_suportado():
    return (3, 10) <= sys.version_info[:2] <= (3, 15)


def ambiente_pronto():
    if not python_suportado() or sys.prefix == sys.base_prefix:
        return False
    try:
        import pygame
        from pygame import display, event, font, mixer, image, draw, transform

        return pygame.IS_CE and version("pygame-ce") == "2.5.8" and all(
            hasattr(modulo, nome)
            for modulo, nome in ((display, "set_mode"), (event, "get"), (font, "Font"),
                                 (mixer, "Sound"), (image, "load"), (draw, "circle"),
                                 (transform, "smoothscale"))
        )
    except (ImportError, AttributeError, OSError):
        return False


def executar(args, verificar=False):
    return subprocess.run(args, cwd=RAIZ, check=verificar, stdout=subprocess.DEVNULL if not verificar else None,
                          stderr=subprocess.DEVNULL if not verificar else None).returncode


def preparar_com_trava(preparar):
    if os.name == "nt":
        preparar()
        return
    import fcntl

    with (RAIZ / ".miopia-preparar.lock").open("a") as trava:
        fcntl.flock(trava, fcntl.LOCK_EX)
        preparar()


def preparar_ambiente():
    if not python_suportado():
        raise RuntimeError("O ambiente deste Python não é compatível com o jogo.")
    os.environ.setdefault("PIP_DISABLE_PIP_VERSION_CHECK", "1")
    os.environ.setdefault("PIP_NO_INPUT", "1")
    teste_python = ("import sys; sys.exit(not (sys.prefix != sys.base_prefix and "
                    "(3, 10) <= sys.version_info[:2] <= (3, 15)))")
    try:
        valido = BIN.is_file() and executar([BIN, "-E", "-c", teste_python]) == 0
    except OSError:
        valido = False
    if not valido:
        if VENV.exists() or VENV.is_symlink():
            copia = RAIZ / f".venv-incompleta-{time.time_ns()}"
            VENV.rename(copia)
            print(f"Ambiente anterior guardado em {copia.name}.", flush=True)
        executar([sys.executable, "-E", "-m", "venv", VENV], verificar=True)
    teste_ambiente = [BIN, "-E", __file__, "--ambiente-pronto"]
    if executar(teste_ambiente) != 0:
        if executar([BIN, "-E", "-m", "pip", "--version"]) != 0:
            executar([BIN, "-E", "-m", "ensurepip", "--upgrade"], verificar=True)
        print("Preparando pygame-ce para o jogo…", flush=True)
        executar([BIN, "-E", "-m", "pip", "install", "--only-binary=:all:", "--force-reinstall",
                  "-r", RAIZ / "requirements.txt"], verificar=True)
        executar(teste_ambiente, verificar=True)


def preparar_dependencias_gerenciadas():
    teste_ambiente = [sys.executable, "-E", __file__, "--ambiente-pronto"]
    if executar(teste_ambiente) == 0:
        return
    uv = RAIZ / ".miopia-runtime" / "uv"
    executar([uv, "--no-config", "pip", "install", "--python", sys.executable,
              "--only-binary", ":all:", "--reinstall", "-r", RAIZ / "requirements.txt"], verificar=True)
    executar(teste_ambiente, verificar=True)


def main():
    os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
    if sys.argv[1:] == ["--python-suportado"]:
        return int(not python_suportado())
    if sys.argv[1:] == ["--ambiente-pronto"]:
        return int(not ambiente_pronto())
    if sys.argv[1:] == ["--preparar-gerenciado"]:
        preparar_com_trava(preparar_dependencias_gerenciadas)
        return 0
    preparar_com_trava(preparar_ambiente)
    if sys.argv[1:] == ["--preparar-ambiente"]:
        return 0
    # O PID da partida substitui o do lançador em Linux; no Windows manter
    # o processo pai permite que a janela do terminal aguarde o jogo.
    os.chdir(RAIZ)
    args = [str(BIN), "-E", "-m", "src.main", *sys.argv[1:]]
    if os.name == "nt":
        return subprocess.call(args)
    os.execv(str(BIN), args)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError, subprocess.CalledProcessError) as erro:
        if sys.argv[1:] in (["--preparar-ambiente"], ["--preparar-gerenciado"]):
            print(f"Falha ao preparar o ambiente Python: {erro}", file=sys.stderr)
            sys.exit(1)
        msg = ("Não foi possível preparar o ambiente do jogo. Verifique a conexão e o suporte "
               "a venv/pip do seu Python. No Fedora x86_64, o pacote Miopia-Linux abre offline.\n\n" + str(erro))
        print(msg, file=sys.stderr)
        if os.name != "nt" and (os.getenv("DISPLAY") or os.getenv("WAYLAND_DISPLAY")) and shutil.which("zenity"):
            subprocess.run(["zenity", "--error", "--title=Miopia", "--text=" + msg])
        sys.exit(1)
