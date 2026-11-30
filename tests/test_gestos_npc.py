import json
from collections import defaultdict
from pathlib import Path

import pygame
import pytest

from src import arte_moradores, gestos_npc, licao_vespera
from src.fases import CHAO
from src.travessia import Comando, Jornada


def test_144_quadros_inteiros_distintos_e_apoiados(app):
    Image = pytest.importorskip("PIL.Image")
    from PIL import ImageChops, ImageFilter

    fontes = Path(__file__).resolve().parents[1]/"docs/arte/fontes/npcs-quadros"
    registro = json.loads((fontes/"registro.json").read_text())
    w,h = registro["celula"]
    for nome, modelo in arte_moradores.MODELOS.items():
        for gesto in ("rotina","presenca","fala"):
            nome_folha = f"{modelo}-{gesto}"
            dados = registro["folhas"][nome_folha]
            atlas = arte_moradores.folha(nome,gesto)
            desenhos = set()
            with Image.open(fontes/f"{nome_folha}.png") as fonte:
                for i,(x0,y0,x1,y1,x,y) in enumerate(dados["quadros"]):
                    corpo = fonte.crop((x0,y0,x1,y1)).convert("RGBA")
                    alfa = corpo.getchannel("A")
                    tinta = alfa.point(lambda v:255 if v>=145 else 0).filter(ImageFilter.MaxFilter(3))
                    corpo.putalpha(ImageChops.multiply(alfa,tinta))
                    desenho = corpo.resize(tuple(round(v*dados["escala"]) for v in corpo.size),Image.Resampling.LANCZOS)
                    if dados.get("espelhar"):
                        desenho = desenho.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
                        x = w-x-desenho.width
                    esperado = Image.new("RGBA",(w,h))
                    esperado.paste(desenho,(x,y))
                    linha,coluna = divmod(i,4)
                    cel = atlas.subsurface((coluna*w,linha*h,w,h))
                    assert abs(cel.get_bounding_rect(min_alpha=80).bottom-arte_moradores.PE) <= 1
                    pixels = pygame.image.tobytes(cel,"RGBA")
                    assert pixels == esperado.tobytes(), (nome,gesto,i)
                    desenhos.add(pixels)
            assert len(desenhos) == 16


def test_mimo_entrega_o_balsamo_so_na_primeira_conversa_e_o_mundo_espera(app):
    app.iniciar("historia")
    app.jogar()
    j = app.jogo
    j.recolocar((142,CHAO))
    j.update(1/60)
    assert j.morador_proximo == "Mimo"
    assert gestos_npc.pose(j,"Mimo")[0] == "presenca"
    antes = j.bolsa.estoque["balsamo"]
    j.update(1/60,Comando(interagir=True))
    app.nova_fala(j.dialogo[1])
    tempo = j.tempo
    vistos = set()
    for _ in range(100):
        vistos.add(gestos_npc.pose(j,"Mimo"))
        app.atualizar(1/60,presso=defaultdict(bool))
    assert {("fala",i) for i in range(16)} <= vistos
    assert j.tempo == tempo and j.bolsa.estoque["balsamo"] == antes+1
    j.fechar_dialogo()
    j.update(1/60,Comando(interagir=True))
    assert gestos_npc.pose(j,"Mimo") == ("presenca",0)
    assert j.bolsa.estoque["balsamo"] == antes+1


def test_vigia_aponta_no_lampejo_e_muda_de_gesto_com_a_raiz(app):
    j = Jornada()
    j.recolocar((812,248))
    j.update(1/60)
    assert j.vespera_sinal is not None
    for _ in range(17):
        j.update(1/60)
    gesto, indice = gestos_npc.pose(j,"Véspera")
    assert gesto == "presenca" and indice in (5,6)
    cel = arte_moradores.folha("Véspera",gesto)
    linha,coluna = divmod(indice,4)
    x,y = licao_vespera.ORIGEM_SINAL
    u = round(144+(x-755)*160/63)
    v = round(198+(y-248)*160/63)
    # O lampejo parte do dedo, na extremidade direita desse desenho.
    tinta = cel.subsurface((coluna*288,linha*208,288,208)).get_bounding_rect(min_alpha=90)
    assert abs(tinta.right-u) <= 10
    assert any(cel.get_at((coluna*288+u+dx,linha*208+v+dy)).a>90
               for dx in range(-3,4) for dy in range(-3,4))
    j.flags.add("raiz")
    v = next(o for o in j.objetos if o.nome=="Véspera")
    j.recolocar((v.x-20,v.y))
    j.update(1/60)
    assert j.morador_proximo=="Véspera" and gestos_npc.pose(j,"Véspera")==("fala",0)


@pytest.mark.parametrize("nome,x,lado", [("Mimo",163,-1), ("Nira",224,1)])
def test_gesto_espera_e_so_reinicia_com_outra_visita(nome, x, lado):
    j = Jornada()
    j.recolocar((x+90*lado, CHAO))
    j.tempo = 203.
    j.update(1/60)
    assert gestos_npc.pose(j, nome) == ("rotina", 0)
    for _ in range(220):
        j.update(1/60)
    assert gestos_npc.pose(j, nome) == ("rotina", 15)
    j.lume.rect.centerx = x+55*lado
    j.update(1/60)
    assert gestos_npc.pose(j, nome) == ("presenca", 0)
    for _ in range(120):
        j.update(1/60)
    # Cruzar a borda da saudação repetidamente não inicia um novo cumprimento.
    for i in range(360):
        j.lume.rect.centerx = x+(55+i%2)*lado
        j.update(1/60)
        assert gestos_npc.pose(j, nome) == ("presenca", 15)
    j.lume.rect.centerx = x+151*lado
    j.update(1/60)
    j.lume.rect.centerx = x+50*lado
    j.update(1/60)
    assert gestos_npc.pose(j, nome) == ("presenca", 0)


@pytest.mark.parametrize("leitura", [26, 720])
def test_fechar_conversa_preserva_o_gesto_da_tela(app, leitura):
    app.iniciar("historia")
    app.jogar()
    j = app.jogo
    j.recolocar((142, CHAO))
    j.update(1/60, Comando(interagir=True))
    app.nova_fala(j.dialogo[1])
    for _ in range(leitura):
        app.atualizar(1/60, presso=defaultdict(bool))
    antes = gestos_npc.pose(j, "Mimo")
    assert antes[0] == "fala"
    assert (antes[1] == 15) == (leitura == 720)
    j.fechar_dialogo()
    assert gestos_npc.pose(j, "Mimo") == antes
    for _ in range(150):
        j.update(1/60)
    assert gestos_npc.pose(j, "Mimo") == ("fala", 15)


def test_vigia_nao_repete_a_demonstracao_ao_revisitar_o_galho():
    j = Jornada()
    j.recolocar((745, 248))
    j.update(1/60)
    sinal = j.vespera_sinal
    for _ in range(200):
        j.update(1/60)
    assert gestos_npc.pose(j, "Véspera") == ("presenca", 15)
    j.recolocar((682, 248))
    j.update(1/60)
    j.lume.rect.centerx = 745
    for _ in range(200):
        j.update(1/60)
        assert gestos_npc.pose(j, "Véspera")[0] == "rotina"
    assert j.vespera_sinal == sinal
