"""Filma três encontros da História por comandos, em perfil temporário e 1080p60."""
import argparse
from collections import defaultdict
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
import wave

import imageio_ffmpeg
import pygame
from pygame._sdl2.mixer import set_post_mix

from src import gestos_npc, licao_vespera
from src.fases import CHAO
from src.main import App
from tools.gravar_pinturas import encerrar_mix, sincronizar_audio

FPS, QUADROS = 60, 1080
# Partida e ponto de conversa ficam no próprio piso ou galho da campanha.
TRECHOS = (("Mimo", 84, 119, 138, CHAO), ("Nira", 318, 269, 246, CHAO),
           ("Véspera", 682, 705, 745, 248))


def movimento(x, destino):
    if abs(x-destino)<3:
        return None
    return pygame.K_d if x<destino else pygame.K_a


def cena(pasta, trecho, filmar):
    nome, inicio, saudacao, conversa, pe = trecho
    app = App(temporaria=True)
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    gravador = None
    captura_audio = False
    mix, fronteiras, trilha = [], [], []
    vistas = defaultdict(set)
    try:
        app.iniciar("historia")
        app.jogar()
        j = app.jogo
        j.recolocar((inicio,pe))
        anterior = set()
        falou = praticou = False
        morador = next(o for o in j.objetos if o.nome == nome)
        if filmar:
            gravador = subprocess.Popen([ff,"-v","error","-y","-f","rawvideo","-s","1920x1080",
                "-r","60","-pix_fmt","rgb24","-i","-","-an","-c:v","libx264","-threads","3",
                "-preset","veryfast","-crf","16","-pix_fmt","yuv420p",str(pasta/f"{nome}-imagem.mp4")],
                stdin=subprocess.PIPE)
            set_post_mix(lambda _,dados: mix.append((time.perf_counter(),bytes(dados))))
            captura_audio = True
            time.sleep(.08)
        for n in range(QUADROS):
            if filmar:
                if fronteiras:
                    time.sleep(max(0.,fronteiras[-1]+1/FPS-time.perf_counter()))
                fronteiras.append(time.perf_counter())
            teclas = set()
            if 240 <= n < 315 or 465 <= n < 515:
                k = movimento(j.lume.rect.centerx,saudacao if n<315 else conversa)
                if k: teclas.add(k)
            if n == 540:
                alvo = j.proximo()
                assert alvo is not None and alvo.nome == nome, (nome,n,alvo)
                teclas.add(pygame.K_e)
            if j.dialogo and 840 <= n < 875 and n%3 == 0:
                teclas.add(pygame.K_e)
            if nome == "Véspera" and 933 <= n < 978:
                k = movimento(j.lume.rect.centerx,797)
                if k: teclas.add(k)
            if nome == "Véspera" and n == 980:
                teclas.add(pygame.K_g)
            for k in anterior-teclas:
                app.evento(pygame.event.Event(pygame.KEYUP,key=k))
            for k in teclas-anterior:
                app.evento(pygame.event.Event(pygame.KEYDOWN,key=k))
            app.atualizar(1/FPS,presso=defaultdict(bool,{k:True for k in teclas}))
            anterior = teclas
            assert app.estado == "jogo", (nome,n,app.estado)
            dialogo = bool(j.dialogo)
            if dialogo:
                assert j.dialogo[0] == nome
                falou = True
            gesto,indice = gestos_npc.pose(j,nome)
            vistas[gesto].add(indice)
            praticou |= licao_vespera.PRATICADO in j.tutorial
            trilha.append([round(2*(morador.x-j.camera)),round(2*(morador.y-j.camera_y)),dialogo,gesto,indice])
            if filmar:
                app.desenhar()
                tela = app.quadro_renderizado
                assert tela.get_size() == (1920,1080)
                if n in (58,195,273,435,576,770,996):
                    pygame.image.save(tela,pasta/f"{nome}-{n}.jpg")
                gravador.stdin.write(pygame.image.tobytes(tela,"RGB"))
        assert falou and not j.dialogo and set(vistas) == {"rotina","presenca","fala"}, (nome,vistas)
        # Confira a pose sustentada no mesmo percurso entregue em vídeo.
        for de, ate, gesto, dialogo in ((145,235,"rotina",False), (360,462,"presenca",False),
                (645,835,"fala",True), (885,1075,"fala",False)):
            assert all(quadro[2:] == [dialogo,gesto,15] for quadro in trilha[de:ate]), (nome,de,ate)
        assert all(len(indices) == 16 for indices in vistas.values()), (nome,vistas)
        assert nome != "Véspera" or praticou, (j.lume.rect.midbottom,j.lume.face,j.fagulha_ativa)
        print(nome,{k:len(v) for k,v in vistas.items()},'fagulha praticada',praticou,flush=True)
        (pasta/f"{nome}.json").write_text(json.dumps(trilha,ensure_ascii=False))
        if filmar:
            fronteiras.append(fronteiras[-1]+1/FPS)
            time.sleep(.06)
    finally:
        if captura_audio: encerrar_mix()
        if gravador:
            gravador.stdin.close()
            codigo=gravador.wait()
        app.mem.db.close()
        app.janela.fechar()
        pygame.quit()
    if filmar:
        if codigo: raise RuntimeError(f"Falha de vídeo em {nome}")
        audio = pasta/f"{nome}.wav"
        sincronizar_audio(mix,fronteiras,audio)

def montar(pasta):
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    fonte = Path(__file__).resolve().parents[1]/"assets/fontes/Nunito-Bold.ttf"
    pasta = pasta.resolve()
    def executar(*argumentos):
        subprocess.run([ff,"-y","-v","error",*map(str,argumentos)],cwd=pasta,check=True)
    capitulos = pasta/"capitulos.txt"
    meta = [";FFMETADATA1"]
    with wave.open(str(pasta/"mix.wav"),"wb") as saida:
        saida.setparams((2,2,44100,0,"NONE","PCM"))
        for i,(nome,*_) in enumerate(TRECHOS):
            with wave.open(str(pasta/f"{nome}.wav"),"rb") as entrada:
                assert (entrada.getnchannels(),entrada.getsampwidth(),entrada.getframerate()) == (2,2,44100)
                audio = entrada.readframes(QUADROS*44100//FPS)
                assert len(audio)==QUADROS*44100//FPS*4
                saida.writeframesraw(audio)
            meta.extend(("[CHAPTER]",f"TIMEBASE=1/{FPS}",f"START={i*QUADROS}",
                         f"END={(i+1)*QUADROS}",f"title={nome}"))
            trilha = json.loads((pasta/f"{nome}.json").read_text())
            dialogos = [n for n,quadro in enumerate(trilha) if quadro[2]]
            inicio,fim = min(dialogos),max(dialogos)
            comandos = []
            for n,(x,y,*_) in enumerate(trilha):
                esquerda = max(0,min(1120,2*round((x-400)/2)))
                topo = max(0,min(630,2*round((y-285)/2)))
                comandos.append(f"{max(0,n/FPS-.0001):.6f} crop@seguir x {esquerda}, crop@seguir y {topo};")
            camera = pasta/f"camera-{i}.txt"
            camera.write_text("\n".join(comandos))
            # A ampliação usa a própria imagem da App. O diálogo inteiro segue
            # visível sob o detalhe do retrato, incluindo sua tipografia original.
            filtro = (
                "[0:v]split=3[base][corte][rosto];"
                f"[corte]sendcmd=f={camera.name},crop@seguir=800:450,scale=1920:1080:flags=lanczos[perto];"
                f"[base][perto]overlay=0:0:enable='gte(n,40)*not(between(n,{inicio},{fim}))'[mundo];"
                "[rosto]crop=178:182:160:742,scale=320:328:flags=lanczos,"
                "drawbox=x=0:y=0:w=iw:h=ih:color=0x76654a:t=2[retrato];"
                f"[mundo][retrato]overlay=1540:172:enable='between(n,{inicio},{fim})',"
                f"drawtext=fontfile='{fonte}':text='{nome}':fontsize=35:fontcolor=0xf4e4bd:"
                "x=42:y=40:box=1:boxcolor=0x161922@0.85:boxborderw=10:enable='between(n,40,117)'"
            )
            executar("-i",pasta/f"{nome}-imagem.mp4","-filter_complex",filtro,
                     "-threads","4","-c:v","libx264","-crf","16","-preset","veryfast",
                     "-pix_fmt","yuv420p","-an",pasta/f"{nome}-detalhe.mp4")
    capitulos.write_text("\n".join(meta)+"\n")
    for tipo,sufixo in (("imagem",""),("detalhe","-detalhe")):
        lista = pasta/f"lista-{tipo}.ffconcat"
        lista.write_text("ffconcat version 1.0\n"+"".join(
            f"file '{nome}-{tipo}.mp4'\nduration {QUADROS/FPS:.6f}\n" for nome,*_ in TRECHOS))
        executar("-f","concat","-safe","0","-i",lista,"-i",pasta/"mix.wav","-i",capitulos,
                 "-map","0:v:0","-map","1:a:0","-map_chapters","2","-c:v","copy","-c:a","aac",
                 "-b:a","160k","-movflags","+faststart",pasta/f"moradores-quadro-a-quadro{sufixo}-1080p60.mp4")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("pasta",type=Path)
    cli.add_argument("--sondar",action="store_true")
    args = cli.parse_args()
    args.pasta.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory() as perfil:
        os.environ.update(MIOPIA_DADOS=perfil,SDL_VIDEODRIVER="dummy",SDL_AUDIODRIVER="dummy")
        for trecho in TRECHOS:
            cena(args.pasta,trecho,not args.sondar)
        if not args.sondar:
            montar(args.pasta)
