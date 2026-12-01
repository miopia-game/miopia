"""Pressão vertical, mira fixa e janelas de resposta da Coruja."""
import pytest

from src import arte_arena, coruja, pygame_hd, ultimo_chamado
from src.chefes import FERRUGEM, Encontro
from src.fases import CHAO
from tests.test_s05_guardioes import corpo
from tests.test_s20_raiz import passo
from tests.test_s34_coruja import iniciar_chamado


def avancar(encontro, jogador, estado, limite=600):
    eventos = []
    for _ in range(limite):
        if encontro.estado == estado:
            return eventos
        eventos.extend(encontro.update(1 / 120, jogador))
    pytest.fail(f"{encontro.estado} não chegou a {estado}")


@pytest.mark.parametrize("esquivou", [False, True])
def test_coruja_mira_rasante_na_altura_ouvida_e_mantem_a_trajetoria(esquivou):
    e = Encontro(3, 0, CHAO)
    e.rng_coruja.seed(1)
    alvo = corpo(260, CHAO - 158)
    e.update(1 / 120, alvo, ruido=.08)
    avancar(e, alvo, "aviso")
    assert e.tecnica == "rasante" and e.alvo_y == alvo.centery
    plano = e.destino, e.alvo_y
    jogador = corpo(260) if esquivou else alvo
    avancar(e, jogador, "investida")
    eventos = avancar(e, jogador, "recolhe_coruja")
    assert (e.destino, e.alvo_y) == plano
    assert eventos.count("dano_jogador") == int(not esquivou)


def test_penas_distantes_cobrem_o_centro_da_mira():
    e = Encontro(3, 0, CHAO)
    e.rng_coruja.seed(0)
    alvo = corpo(210, CHAO - 120)
    e.x, e.y = 610, alvo.centery
    coruja.preparar(e, alvo, [])
    assert e.tecnica == "penas"
    eventos = avancar(e, alvo, "recolhe_coruja")
    for _ in range(180):
        eventos.extend(e.update(1 / 120, alvo))
    assert "dano_jogador" in eventos


def test_as_bordas_das_penas_finais_ficam_visiveis_antes_da_queda():
    e = Encontro(3, 0, CHAO, despertar=True)
    ultimo_chamado.iniciar(e, [])
    ultimo_chamado.avisar(e, corpo(242, CHAO-120), [])
    centro, = e.coro_faixas
    tela = pygame_hd.Surface((960, 540), pygame_hd.SRCALPHA)
    arte_arena.sinais_encontro(tela, e, 0)
    for x in (centro - ultimo_chamado.MEIA_FAIXA, centro + ultimo_chamado.MEIA_FAIXA):
        assert tela.get_at((x, CHAO-234))[:3] == FERRUGEM


@pytest.mark.parametrize("dificuldade", ["normal", "difícil"])
def test_ultimo_chamado_ameaca_apoio_alto_antes_do_primeiro_sinal(app, dificuldade):
    jogo, e = iniciar_chamado(app, dificuldade=dificuldade)
    apoio = e.apoios()[2]
    jogo.recolocar((apoio.centerx, apoio.top))
    for _ in range(240):
        passo(app)
        if jogo.lume.vida < 100:
            break
    assert e.coro_sinais == 0 and jogo.lume.vida < 100
    assert jogo.lume.chao and jogo.lume.rect.bottom == apoio.top


def test_ninho_aceita_clarao_depois_do_ataque_e_repõe_reserva_se_perder_janela():
    e = Encontro(3, 0, CHAO, despertar=True)
    ultimo_chamado.iniciar(e, [])
    jogador = corpo(ultimo_chamado.alvo(e)[0])
    eventos = e.update(1 / 120, jogador, clarao=True, interagir=True)
    assert "gota_final" in eventos and "harmonia" not in eventos
    avancar(e, jogador, "coro_brecha")
    assert "gota_final" not in e.update(1 / 120, jogador, interagir=True)
    avancar(e, jogador, "coro_busca")
    avancar(e, jogador, "coro_brecha")
    assert "gota_final" in e.update(1 / 120, jogador, interagir=True)
    assert "harmonia" in e.update(1 / 120, jogador, clarao=True)
    assert e.coro_sinais == 1
