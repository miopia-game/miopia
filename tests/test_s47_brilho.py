import pygame
import pytest

from tests.test_s20_raiz import passo, tecla
from tests.test_s22_tutorial import iniciar
from tests.test_s45_recuperacao_brilho import esperar


@pytest.mark.parametrize("pavio,duracao", [(False, 10.5), (True, 14.)])
def test_k_ilumina_cinco_segundos_a_mais(app, pavio, duracao):
    jogo = iniciar(app)
    if pavio:
        jogo.bolsa.luz_ate = jogo.tempo + 12.
    tecla(app, pygame.K_k)
    passo(app)
    vestigio, = jogo.vestigios
    assert vestigio.duracao == duracao
    esperar(app, duracao - 1.)
    assert vestigio.raio(jogo.tempo) > 0
    esperar(app, 1.1)
    assert not jogo.vestigios


def test_j_sem_custo_nao_interrompe_recarga_fora_de_combate(app):
    jogo = iniciar(app)
    lume = jogo.lume
    lume.energia = 45.
    for _ in range(4):
        assert not jogo.combate
        tecla(app, pygame.K_j)
        esperar(app, 1.)
    assert lume.energia == pytest.approx(50., abs=.4)


def test_clarao_normal_expira_antes_do_anterior_com_pavio(app):
    jogo = iniciar(app)
    jogo.bolsa.luz_ate = jogo.tempo + 1.
    tecla(app, pygame.K_k)
    passo(app)
    com_pavio, = jogo.vestigios
    esperar(app, 2.7)
    tecla(app, pygame.K_k)
    passo(app)
    assert len(jogo.vestigios) == 2
    esperar(app, 10.6)
    assert jogo.vestigios == [com_pavio]


@pytest.mark.parametrize("energia,raio", [(0., 0.), (50., 218.), (100., 256.)])
def test_halo_natural_abrange_mais_area_se_houver_brilho(app, energia, raio):
    jogo = iniciar(app)
    jogo.lume.energia = energia
    assert jogo.raio == raio
