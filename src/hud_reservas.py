"""Vida, brilho e progresso da raiz, com os mesmos sinais em cada bioma."""
from functools import lru_cache
from math import pi

from . import pygame_hd as pygame

from .ilustracao import AMBAR, OSSO, PALIDO, alto_contraste, imagem, numeros_hud, sprite, texto

ORVALHO = (160, 218, 204)
RECARGA = (255, 160, 164)
VIDA_X, BRILHO_X, ORVALHO_X = 44, 111, 187


@lru_cache(maxsize=2)
def _fundo(contraste):
    s = pygame.Surface((228, 72), pygame.SRCALPHA)
    for x in range(s.get_width()):
        opacidade = round((235 if contraste else 167)*(1-(x/s.get_width())**3))
        pygame.draw.line(s, (9, 13, 26, opacidade), (x,0), (x,71))
    return s


@lru_cache(maxsize=4)
def _gota(cheia, contraste):
    s = pygame.Surface((32, 38), pygame.SRCALPHA)
    pontos = [(16, 2), (23, 13), (28, 22), (28, 27), (24, 33),
              (16, 36), (8, 33), (4, 27), (4, 22), (9, 13)]
    borda = ORVALHO if cheia or contraste else (112, 151, 142)
    pygame.draw.polygon(s, (49, 114, 105) if cheia else (17, 25, 23), pontos)
    pygame.draw.polygon(s, borda, pontos, 3)
    if cheia:
        pygame.draw.ellipse(s, (219, 251, 235), (9, 20, 6, 10))
    return pygame.transform.smoothscale(s, (11, 13))


@lru_cache(maxsize=1)
def _abdomen():
    aceso = imagem("hud_abdomen.png",22,35).copy()
    escuro = aceso.copy()
    escuro.fill((122,116,146),special_flags=pygame.BLEND_RGB_MULT)
    luz = aceso.copy()
    luz.fill((144,84,12),special_flags=pygame.BLEND_RGB_ADD)
    apagado = luz.copy()
    apagado.fill((112,34,44),special_flags=pygame.BLEND_RGB_MULT)
    vermelho = luz.copy()
    vermelho.fill((255,65,90),special_flags=pygame.BLEND_RGB_MULT)
    return (escuro, luz), (apagado, vermelho)


def desenhar(s, j):
    s = pygame.destino(s)
    contraste = alto_contraste()
    s.blit(_fundo(contraste),(17,13))
    vida = j.lume.vida
    asa = "hud_asa" if vida > 64 else "hud_asa_ferida" if vida > 30 else "hud_asa_critica"
    sprite(s,asa,VIDA_X,50,35,29)
    normal, recarga = _abdomen()
    recuperando = j.lume.recuperando_brilho
    escuro, luz = recarga if recuperando else normal
    abdomen_x = BRILHO_X - 11
    s.blit(escuro,(abdomen_x,15))
    fracao = 28*j.lume.progresso_brilho/100
    cheio = int(fracao) if recuperando else round(fracao)
    if cheio:
        y = 33-cheio
        s.blit(luz,(abdomen_x,15+y),(0,y,22,cheio))

    if j.fagulha_ativa:
        r = j.fagulha_ativa.restante(j.tempo)
        sprite(s,"hud_fagulha",BRILHO_X+25,35,12,13)
        pygame.draw.arc(s,AMBAR,(BRILHO_X+14,18,22,22),pi/2,pi/2+2*pi*r,2)

    sprite(s,"hud_folha",ORVALHO_X,50,47,30)
    gotas = min(j.orvalhos,3)
    for i in range(3):
        s.blit(_gota(i < gotas, contraste),(ORVALHO_X-17+i*12,30))
    precisao = numeros_hud()
    for nome, valor, x in (("Vida", round(vida), VIDA_X),
                          ("Orvalho", f"{gotas}/3", ORVALHO_X)):
        rotulo = f"{nome} {valor}" if precisao else nome
        texto(s,rotulo,x,52,11,OSSO,alinhar="centerx")
    if recuperando:
        texto(s,"Recarga",BRILHO_X,52,11,RECARGA,alinhar="centerx")
        if precisao:
            texto(s,f"{int(j.lume.progresso_brilho)}%",BRILHO_X,69,10,RECARGA,alinhar="centerx")
    else:
        brilho = f"Brilho {round(j.lume.energia)}" if precisao else "Brilho"
        texto(s,brilho,BRILHO_X,52,11,OSSO,alinhar="centerx")
    texto(s,f"Tentativas {j.lume.vidas}",24,69,10,PALIDO)
