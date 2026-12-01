import pytest

from src import arte_arena, arte_bosque, arte_ilustrada, paisagem
from src import pygame_hd as pygame
from src.abertura_bosque import BROTO
from src.fases import FASES, Terreno


def raiz():
    x, y, largura = FASES[0].plataformas[0]
    return Terreno(pygame.Rect(x, y, largura, 18), "plataforma")


@pytest.mark.parametrize("tipo,bioma", [
    ("raiz pintada", 0), ("raiz alternativa", 0), ("broto", 0),
    ("borda", 0), ("borda", 1), ("borda", 2), ("borda", 3),
    ("arena", 0), ("arena", 1), ("arena", 2), ("arena", 3),
])
def test_topo_visivel_de_ponta_a_ponta_na_altura_da_colisao(tipo, bioma):
    tela = pygame.Surface((960, 540), pygame.SRCALPHA)
    apoio = BROTO if tipo == "broto" else raiz()
    r = apoio.rect
    if tipo in ("raiz pintada", "broto"):
        arte_ilustrada.terreno(tela, apoio, 0)
    elif tipo == "raiz alternativa":
        arte_bosque.galho(tela, r, bioma, False, raiz=True)
    elif tipo == "arena":
        arte_arena._apoio(tela, r, bioma)
    else:
        paisagem.terreno(tela, apoio, 0, bioma)
    invisiveis = [x - r.left for x in range(r.left, r.right)
                 if tela.get_at((x, r.top)).a < 180]
    assert not invisiveis, (tipo, bioma, invisiveis)
