PROLOGO = (
    ("Os turnos da figueira",
     "Quando o sino tocava, Tila cuidava dos casulos, Bento levava orvalho e Aru regava as sementes. Uma noite, três dos quatro canais pararam de correr, mas o sino continuou a tocar.", 3),
    ("A noite do raio",
     "O raio fundiu a passagem da colônia à raiz. O Breu tomou a figueira e os vaga-lumes ficaram presos do outro lado. A luz pequena de Lume passou despercebida.", 0),
    ("A lanterna de Lume",
     "Mimo amparou Lume no berçário vazio. “O brilho que você lança volta com o tempo. A lanterna no seu abdômen faz esse brilho. Ela também sustenta a sua vida.”", 0),
    ("Água para a volta",
     "Três gotas acordam cada raiz. Comece pela roda acima de Nira. Se ouvir Tila, Bento ou Aru, responda. “Eu guardo lugar aqui”, disse Mimo. Por que o berçário já estava vazio antes do raio?", 0),
)
ENTRADAS = (
    "Nira guarda o mapa. As marcas nos casulos podem contar quem tirou os pequenos de lá antes do raio e por que as bordas já secavam.",
    "A água voltou ao Bosque. No Córrego, um dos braços está seco. Casca guarda a roda que mandou a água para o tronco. Fio viu o que aconteceu do outro lado.",
    "Depois da ponte, a água já alcança as taquaras da borda. Dois lampejos respondem da outra margem. Uma luz pequena também pode indicar o caminho de volta.",
    "A brasa e a vagem levam à ferida do raio. Sob a figueira, um sino com marcas de garra guarda a história da seca. O eco aponta para três ninhos.",
)
EFEITOS_RAIZ = (
    "O orvalho voltou e Véspera firmou a ponte dos casulos.",
    "A água voltou aos dois braços. Na volta, use a ponte acima do ralo.",
    "A borda do Taquaral voltou a receber água. Eco pode cruzar.",
    "As quatro correntes chegam à passagem. A última raiz reconheceu a lanterna de Lume.",
)
DESCOBERTAS = (
    "As marcas na cunha mostram por onde Véspera retirou os casulos antes do raio.",
    "Casca desviou a água para o tronco a pedido de Brasa. Fio viu a margem secar do outro lado.",
    "A brasa e a vagem revelaram por onde a borda podia voltar à figueira.",
    "O sino já vibrava antes do raio. As respostas de Lume nos três ninhos ligaram sua lanterna à última raiz.",
)


def texto_travessia(j):
    if "raiz" in j.flags:
        efeito = EFEITOS_RAIZ[j.etapa]
        return efeito if j.etapa == 3 else efeito + " Lume reconhece o caminho que reabriu."
    return ENTRADAS[j.etapa]


def linha_da_viagem(j):
    """Quatro fatos derivados dos marcos da campanha, inclusive em saves antigos."""
    from .fases import FASES

    for i, fase in enumerate(FASES):
        flags = j.historico.get((j.volta, i), ())
        if "raiz" in flags:
            yield fase.name, "Raiz restaurada", DESCOBERTAS[i] + " " + EFEITOS_RAIZ[i]
        elif fase.preparo in flags:
            yield fase.name, "Passagem aberta", DESCOBERTAS[i]
        elif i <= j.etapa or flags:
            yield fase.name, "Em curso", ENTRADAS[i]
        else:
            yield f"Travessia {i+1}", "Por descobrir", "Um caminho que Lume ainda vai conhecer."


ESCOLHAS_FINAIS = (
    ('sacrificio', 'Sacrificar-me pela floresta', 'Entregar a lanterna de Lume?',
     'Lume morrerá ao entregar a própria lanterna. A passagem vai se abrir e os vaga-lumes poderão voltar à mata.', 'Entregar a lanterna'),
    ('sombrio', 'EU DESEJO VIVER', 'Puxar a luz da colônia?',
     'Lume vai sobreviver. Os vaga-lumes presos vão morrer, a passagem ficará fechada e a floresta voltará a secar.', 'Puxar a luz da colônia'),
)
FINAIS_TERMINAIS = tuple(escolha[0] for escolha in ESCOLHAS_FINAIS)


FINAL = {
    "vitoria": ("O turno da borda",
        "Ao amanhecer, Brasa leva a primeira gota para fora do tronco. Casca abre os dois canais. A Coruja ouve a água chegar onde antes só havia silêncio."),
    "derrota": ("Quando a raiz silencia",
        "A última fagulha de Lume se apaga. O orvalho para de correr e, no abrigo, Mimo deixa uma luz acesa à espera de quem saiu. O último marco guarda o caminho para uma nova tentativa."),
    'sacrificio': ('Você salvou a floresta',
        'Lume entregou a lanterna que o mantinha vivo. A colônia atravessou a raiz e levou água e luz de volta às bordas.'),
    "sombrio": ("A floresta sem luz",
        "Lume viveu com a luz que tirou da colônia. Os vaga-lumes presos morreram. Fora do alcance da sua lanterna, o Breu tomou a mata."),
}


def cenas_do_desfecho(jogo, desfecho):
    if desfecho == 'sombrio':
        return (
            ('Eu desejo viver', 'Lume inverte a corrente. A luz dos vaga-lumes presos começa a correr para o seu abdômen. Pela primeira vez, ele enxerga a gruta inteira.', 3),
            ('Do outro lado da raiz', 'Os vaga-lumes batem contra a passagem fechada. Um a um, os clarões param. Lume sai vivo. Nenhum dos vaga-lumes presos sobrevive.', 3),
            ('A água volta para dentro', 'Casca gira a roda. Fio espera no segundo leito, mas a água parou na figueira. Brasa reconhece na margem seca a escolha que fez antes do raio.', 1),
            ('O chamado sem resposta', 'Eco repete os dois lampejos. De longe, vê uma luz no vão e pensa que há mais alguém voltando. É só Lume, com a lanterna cheia.', 2),
            ('O lugar que Mimo guardou', 'No berçário, Mimo guardou folhas novas para os que voltassem. Lume chega sozinho. Quando Mimo pergunta pelos outros, Lume baixa a cabeça.', 0),
            ('A floresta sem luz', 'O sino toca ao cair da noite. Nenhuma luz responde da figueira. A lanterna de Lume continua acesa. Longe dele, a mata seca e o Breu toma as trilhas.', 0),
        )
    from .resgates import mensagem_final

    detalhe = epilogo(jogo) or (mensagem_final(jogo) if jogo.sobreviventes else
                               'Mimo mantém três lugares no abrigo. Os vaga-lumes que saíram da raiz iluminam as trilhas à procura de Tila, Bento e Aru.')
    return (
        ('O último clarão', 'Lume retira do abdômen a lanterna que o mantém vivo e a entrega à raiz. O brilho atravessa a madeira. Lume morre junto ao sino.', 3),
        ('A passagem se abre', 'Os vaga-lumes veem luz do lado de fora e atravessam a raiz. A Coruja toca o sino. A cada batida, mais luzes descem para a margem.', 3),
        ('As duas margens', 'Casca gira a roda e deixa a chave com Fio. Desta vez o orvalho corre para os dois lados. Brasa leva a primeira gota ao berçário da borda.', 1),
        ('Quem ouviu o chamado', detalhe, 2),
        ('Um lugar junto ao sino', 'Mimo planta uma semente no lugar onde Lume morreu. Na noite em que brotam as primeiras folhas, os vaga-lumes voltam para iluminar a trilha.', 0),
        ('Você salvou a floresta', 'Os ninhos receberam água, os brotos romperam a terra e a mata voltou a crescer. Toda noite, a colônia percorre o caminho que Lume abriu.', 0),
    )


def epilogo(jogo):
    entregues = [i for i in range(4) if "pedido_entregue" in jogo.historico.get((0, i), ())]
    cenas = (
        "Mimo deixa Véspera ler, ao lado dos casulos, os nomes que Nira conseguiu salvar.",
        "Casca segura a roda enquanto Fio faz na madeira uma marca nova para a água desta manhã.",
        "Risca abre a trilha antes de Eco piscar duas vezes. Agora conhece o chamado.",
        "Pingo volta com Brasa. Os dois escutam juntos a última vibração do sino.",
    )
    if len(entregues) == 4:
        return "Véspera traz o mapa. Fio anota a cheia. Risca deixa a trilha aberta para Eco. E Pingo espera Brasa na ponta da fila."
    if "casca_fio_reencontro" in jogo.historico.get((0, 1), ()):
        return "Casca segura a corda e espera Fio terminar o nó. A água passa por baixo dos berços."
    return cenas[entregues[-1]] if entregues else ""


CONTROLES = (
    ("A / D   ou   setas", "Andar. Encoste numa parede e salte para a oposta."),
    ("Espaço", "Saltar. No ar, solte e aperte de novo. Segure na queda para planar."),
    ("S   /   S + Espaço", "Agachar / descer de uma plataforma vazada."),
    ("Shift + direção", "Deslizar. A corrente do córrego exige impulso."),
    ("E", "Conversar, operar mecanismos e abrir bolsas de trilha."),
    ("J / L / S+J", "Corte rápido / pesado / golpe descendente. Alterne J, L, J e K, L."),
    ("Ctrl + J / L", "Ataques de luz: mais dano; gastam brilho e depois vida se faltar."),
    ("K", "Clarão de até 520 px por 10,5 s. Custa 22 de brilho. Com pavio, dura 14 s."),
    ("Q   /   F", "Escolher item na bolsa / usar o item escolhido."),
    ("V", "Alterna Espinho e Agulha após a entrega do âmbar a Mimo."),
    ("Tab / M / C", "Mapa e pedidos / mapa / caderno opcional. No mapa, C centraliza."),
    ("Mapa: + / - / WASD", "Zoom e movimento. Arraste com o mouse. Botão direito marca. V troca o tipo."),
    ("Esc   ou   P", "Pausar. Na pausa, R retorna ao marco."),
    ("F10 / F11", "Silenciar / alternar tela cheia."),
)
