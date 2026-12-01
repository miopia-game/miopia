import pytest

from src.chefes import Encontro
from src.fases import CHAO
from tests.test_s05_guardioes import corpo
from tests.test_s47_coruja import avancar


@pytest.mark.parametrize("dificuldade,escala", [
    ("fácil", .80), ("normal", .65), ("difícil", .60),
])
def test_dano_comum_perde_forca_sem_reduzir_corte_de_luz(dificuldade, escala):
    e = Encontro(0, 0, CHAO, dificuldade=dificuldade)
    jogador = corpo(220)
    golpe = corpo(e.x, e.y + 18)
    e.update(1/120, jogador, golpe=golpe, serie=1, dano_corte=4.)
    assert 100 - e.vida == pytest.approx(4. * e.ritmo.dano_comum * escala)
    e.update(1/120, jogador, golpe=golpe, serie=2, dano_corte=8., corte_carregado=True)
    assert 100 - e.vida == pytest.approx((4. * escala + 8.) * e.ritmo.dano_comum)


@pytest.mark.parametrize("indice", [0, 1])
def test_fase_dois_responde_a_vida_sem_exigir_critico(indice):
    e = Encontro(indice, 0, CHAO)
    e.vida = 66
    e.update(1/120, corpo(260))
    assert e.progresso == 0 and e.fase == 2


def test_asa_tem_voo_diagonal_com_mira_fixa_no_centro():
    e = Encontro(0, 0, CHAO)
    e.turno = 1
    jogador = corpo(305, CHAO - 140)
    avancar(e, jogador, "aviso")
    assert e.asa_diagonal
    alvo = e.destino, e.alvo_y
    avancar(e, jogador, "investida")
    y = e.y
    e.update(.08, jogador.move(75, -50))
    assert (e.destino, e.alvo_y) == alvo
    assert y < e.y < e.alvo_y


@pytest.mark.parametrize("altura", [115, 310])
def test_tecela_dispara_da_vertical_conforme_anunciado(altura):
    e = Encontro(1, 0, CHAO)
    e.turno = 1
    jogador = corpo(210, CHAO - altura)
    avancar(e, jogador, "aviso")
    assert e.fio_origem[0] == jogador.centerx
    assert e.fio_origem[1] < jogador.centery
    avancar(e, jogador, "busca")
    assert len(e.fios) == 1 and e.fios[0].vx == 0 and e.fios[0].vy > 0
    for _ in range(150):
        if "dano_jogador" in e.update(1/120, jogador):
            return
    pytest.fail("O fio não atingiu a altura anunciada")


def test_casco_muda_a_resposta_ao_permanecer_no_alto():
    e = Encontro(2, 0, CHAO)
    e.ultimo_casco = "salto"
    jogador = corpo(260, CHAO - 155)
    avancar(e, jogador, "aviso")
    assert e.tecnica == "chifre_alto"
    assert (e.destino, e.alvo_y) == jogador.center
    avancar(e, jogador, "salto_casco")
    assert "dano_jogador" in avancar(e, jogador, "freio_casco")
    assert not e.ondas
