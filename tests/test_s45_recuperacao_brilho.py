"""A reserva vermelha guarda progresso sem devolver o halo antes da hora."""
import pygame
import pytest

from src.ensaios import ENSAIOS
from src.hud_reservas import BRILHO_X, desenhar
from src.travessia import Jornada
from tests.test_s20_raiz import passo, tecla
from tests.test_s22_tutorial import iniciar


def esperar(app, segundos):
    for _ in range(round(segundos * 60)):
        passo(app)


def test_zerar_por_clarao_enche_abdomen_vermelho_e_reacende_o_halo(app):
    jogo = iniciar(app)
    lume = jogo.lume
    lume.energia = lume.custo_clarao
    tecla(app, pygame.K_k)
    passo(app)
    assert lume.energia == jogo.raio == 0 and lume.vida == 100
    esperar(app, 15)
    assert lume.energia == jogo.raio == 0 and not jogo.vestigios

    tela = pygame.Surface((960, 540))
    desenhar(tela, jogo)
    vermelho, verde, azul, _ = tela.get_at((BRILHO_X, 34))
    assert vermelho > 140 and vermelho > 2 * max(verde, azul)

    esperar(app, 5)
    assert lume.energia == 100 and jogo.raio > 0 and lume.vida == 100
    desenhar(tela, jogo)
    assert tela.get_at((BRILHO_X, 34)).g > verde


def test_brilho_parcial_so_recupera_depois_da_espera_fora_de_combate(app):
    jogo = iniciar(app)
    lume = jogo.lume
    tecla(app, pygame.K_k)
    passo(app)
    esperado = 100 - lume.custo_clarao
    esperar(app, 1)
    assert lume.energia == esperado
    esperar(app, 3)
    assert lume.energia == pytest.approx(esperado + 5, abs=.1)

    cena = next(i for i, ensaio in enumerate(ENSAIOS) if ensaio.nome == 'Último chamado')
    app.comecar_ensaio(cena)
    jogo = app.jogo
    lume = jogo.lume
    lume.iframes = 10
    lume.energia = 50
    assert jogo.combate
    esperar(app, 3)
    assert lume.energia == 50
    lume.energia = 0
    esperar(app, 2)
    assert jogo.combate and lume.energia == jogo.raio == 0
    assert lume.progresso_brilho == pytest.approx(10.)


def test_recarga_preserva_progresso_no_save_e_reinicia_na_morte(app):
    jogo = iniciar(app)
    jogo.lume.energia = 0
    esperar(app, 3)
    progresso = jogo.lume.progresso_brilho
    assert progresso == pytest.approx(15.)

    dados = app.mem.ler('campanha')
    assert dados['recuperacao_brilho'] > 0
    app.salvar_campanha()
    dados = app.mem.ler('campanha')
    novo = Jornada.carregar(dados)
    assert novo.lume.energia == novo.raio == 0
    assert novo.lume.progresso_brilho == pytest.approx(progresso)
    novo.reiniciar(recuperar=False)
    assert novo.lume.progresso_brilho == pytest.approx(progresso)

    dados.pop('recuperacao_brilho')
    legado = Jornada.carregar(dados)
    assert legado.lume.progresso_brilho == legado.raio == 0
    legado.update(.1)
    assert legado.lume.progresso_brilho == pytest.approx(.5)

    novo.perder_fagulha()
    novo.reiniciar()
    assert novo.lume.energia == novo.lume.progresso_brilho == 100
    assert novo.raio > 0


def test_balsamo_avanca_a_recarga_e_clarao_no_breu_nao_reinicia_barra(app):
    jogo = iniciar(app)
    lume = jogo.lume
    lume.energia = 0
    esperar(app, 2)
    tecla(app, pygame.K_k)
    passo(app)
    assert lume.vida == 100 - lume.custo_clarao
    assert lume.energia == jogo.raio == 0
    assert lume.progresso_brilho == pytest.approx(10 + 5./60)

    progresso = lume.progresso_brilho
    jogo.bolsa.receber("balsamo", 1)
    jogo.bolsa.usar(jogo)
    assert lume.vida == 100 and lume.energia == jogo.raio == 0
    assert lume.progresso_brilho == pytest.approx(progresso + 35)

    esperar(app, 11)
    assert lume.energia == 100 and jogo.raio > 0
