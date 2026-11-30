"""Desenha a célula inteira de um morador, com o mesmo apoio em todas as poses."""
import json
from functools import lru_cache
from . import pygame_hd as pygame
from .ilustracao import ARTE, original

MODELOS = {"Mimo":"mimo", "Nira":"nira", "Véspera":"vespera"}
ALTURAS = {"Mimo":59, "Nira":73, "Véspera":63}
CELULA = (288,208)
PE = 198
ALTURA_DESENHO = 160


@lru_cache(maxsize=9)
def folha(nome, gesto):
    return original(f"moradores/{MODELOS[nome]}-{gesto}.png")


def preparar():
    for nome in MODELOS:
        for gesto in ("rotina","presenca","fala"):
            folha(nome,gesto)


@lru_cache(maxsize=1)
def _larguras():
    return json.loads((ARTE/"moradores/medidas.json").read_text())


@lru_cache(maxsize=512)
def _imagem(nome, gesto, indice, altura, largura_max, espelho):
    w, h = CELULA
    linha, coluna = divmod(indice,4)
    cel = folha(nome,gesto).subsurface((coluna*w,linha*h,w,h))
    escala = altura/ALTURA_DESENHO
    if largura_max:
        escala = min(escala, largura_max/(2*_larguras()[MODELOS[nome]]))
    imagem = pygame.transform.smoothscale(cel,(round(w*escala),round(h*escala)))
    if espelho:
        imagem = pygame.transform.flip(imagem,True,False)
    return imagem, round(PE*escala)


def desenhar(s, nome, pose, x, y, *, retrato=False, espelho=False):
    gesto, indice = pose
    altura = 82 if retrato else ALTURAS[nome]
    arte, apoio = _imagem(nome,gesto,indice,altura,78 if retrato else None,espelho)
    caixa = arte.get_rect(midtop=(round(x),round(y)-apoio))
    pygame.blit(s,arte,caixa)
