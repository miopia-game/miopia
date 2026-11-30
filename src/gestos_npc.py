"""Ritmos de atuação dos três moradores do Bosque, em passos de 1/60 s."""
from bisect import bisect_right
from dataclasses import dataclass
from itertools import accumulate

# As pausas longas são as poses de leitura: cheirar a erva, conferir a rota e escutar.
TEMPOS = {
    "Mimo": {
        "rotina": (12,5,4,4,4,5,6,12,8,4,4,4,4,5,6,14),
        "presenca": (3,4,4,4,4,5,5,9,8,4,4,4,4,4,5,6),
        "fala": (4,4,4,4,5,5,5,7,12,8,4,4,4,5,5,7),
    },
    "Nira": {
        "rotina": (8,4,4,4,4,5,6,8,5,4,4,4,4,5,6,10),
        "presenca": (3,3,4,4,4,4,5,8,7,4,4,4,4,4,5,6),
        "fala": (4,4,4,4,4,5,6,5,9,7,4,4,4,4,5,6),
    },
    "Véspera": {
        "rotina": (12,4,4,4,4,4,5,7,12,9,4,4,4,4,6,12),
        "presenca": (3,3,3,3,3,3,4,4,8,7,5,4,4,4,4,6),
        "fala": (4,4,4,4,4,4,6,7,8,12,6,4,4,4,5,8),
    },
}
FINS = {(nome, gesto): tuple(accumulate(tempos))
        for nome, gestos in TEMPOS.items() for gesto, tempos in gestos.items()}


@dataclass
class Visita:
    inicio: float
    gesto: str = "rotina"


def atualizar_presenca(j, sinal_da_vigia):
    j.morador_proximo = None
    if j.etapa != 0 or j.em_vertical or hasattr(j, "sala_id"):
        j.visitas_npc.clear()
        return

    x, pe = j.lume.rect.midbottom
    menor_distancia = float("inf")
    for o in j.objetos:
        if o.tipo != "npc" or o.nome not in TEMPOS:
            continue
        dx, dy = abs(o.x-x), abs(o.y-pe)
        # Sair do alcance da conversa por um passo ainda é a mesma visita.
        if dx > 145 or dy > 95:
            j.visitas_npc.pop(o.nome, None)
            continue
        if dx <= 105 and dy <= 64 and o.nome not in j.visitas_npc:
            j.visitas_npc[o.nome] = Visita(j.tempo)
        if dx <= 55 and dy <= 37 and dx < menor_distancia:
            menor_distancia = dx
            j.morador_proximo = o.nome

    nome = j.morador_proximo
    if sinal_da_vigia:
        j.visitas_npc["Véspera"] = Visita(j.tempo, "presenca")
    if nome and j.visitas_npc[nome].gesto == "rotina":
        if nome != "Véspera":
            j.visitas_npc[nome] = Visita(j.tempo, "presenca")
        elif "raiz" in j.flags:
            j.visitas_npc[nome] = Visita(j.tempo, "fala")


def encerrar_conversa(j):
    if j.dialogo and j.dialogo[0] in TEMPOS:
        nome = j.dialogo[0]
        # O mundo esperou a leitura. O gesto continua do desenho que o jogador viu.
        j.visitas_npc[nome] = Visita(j.tempo - j.tempo_fala_npc, j.gesto_fala_npc)


def pose(j, nome):
    if j.dialogo and j.dialogo[0] == nome:
        gesto, idade = j.gesto_fala_npc, j.tempo_fala_npc
    else:
        visita = j.visitas_npc.get(nome)
        if visita is None:
            return "rotina", 0
        gesto, idade = visita.gesto, j.tempo-visita.inicio
    fins = FINS[nome, gesto]
    indice = bisect_right(fins, idade*60 + 1e-7)
    return gesto, min(indice, len(fins)-1)
