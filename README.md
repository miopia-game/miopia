# Miopia — A última luz da mata

Lume é um vaga-lume míope numa floresta em seca. De perto, ele enxerga o galho em que pisa. Para descobrir o que o espera do outro lado, pode lançar a própria luz. A mesma fagulha que revela um pouso também atrai predadores. Esse é o ponto de partida deste metroidvania 2D feito em Python e Pygame CE.

![Lume e Véspera no Bosque. Uma fagulha ilumina o poleiro do morcego no próximo galho.](docs/midia/bosque-poleiro.png)

## Jogar

A partida, os menus e o mapa são renderizados em **1920 × 1080**. F11 alterna janela e tela cheia. Em telas Retina, a janela pode ocupar 960 × 540 pontos e usar os 1920 × 1080 pixels físicos.

Instale Python 3.10 a 3.14 e baixe ou clone este repositório. Na pasta do jogo, abra **Jogar Miopia.command** no macOS, **rodar.bat** no Windows ou execute **./rodar.sh** no Linux. A primeira abertura pode usar a internet para instalar o Pygame CE. Se preferir usar o terminal, estes comandos funcionam no macOS e no Linux.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m src.main
```

No Windows, use `py -3.12 -m venv .venv` com o Python 3.12 e substitua `.venv/bin/python` por `.venv\Scripts\python.exe`. Escolha **História** para começar no Bosque ou **Campo de testes** para entrar diretamente num encontro. O jogo salva o progresso localmente em SQLite.

## Primeiros comandos

| Ação | Teclado padrão |
|---|---|
| Andar | A / D ou setas |
| Pular, bater as asas no ar e planar na queda | Espaço, segundo toque e manter pressionado |
| Abaixar ou atravessar um apoio que permite descida | S ou S + Espaço |
| Deslizar no chão na direção do olhar | Shift |
| Corte rápido e golpe pesado | J e L |
| Clarear os arredores | K |
| Lançar uma fagulha na direção do olhar | G |
| Conversar, ler ou usar um mecanismo | E |
| Abrir o mapa e o diário | M ou Tab |

Em **Ajustes** você pode remapear os comandos, ampliar o texto e suavizar clarões. Se você já usava G para outra ação na S40, essa ação continua em G. As dicas mostram a tecla livre que o jogo atribuiu à fagulha.

No galho de Véspera, observe o lampejo da vigia e vire Lume para o pouso. A fagulha sai do abdômen de Lume em linha reta. A luz percorre a folhagem e se fixa no galho por sete segundos. O estalo de pouso vem do lado onde ela tocou.

## Créditos

Projeto A3 da Universidade São Judas Tadeu. Equipe de desenvolvimento: Otávio Araújo Aredes Guedes, Caio Vidotte Vrech Sousa, Tiago Ribeiro Gomes, Thierry Henry Rocha da Silva, Victor Bersane Jasaitis e Iago Robert da Silva Andrade, conforme a tela de créditos do jogo. A equipe registra a origem das ilustrações geradas para esta revisão, os materiais herdados e as licenças das fontes nos arquivos de procedência. [Contribuições da equipe](docs/AUTORIA.md) · [Arte desta revisão](docs/arte/ORIGEM.md) · [Materiais da base acadêmica](docs/s00-origens.md) · [Licenças das fontes](assets/fontes) · [Licenças do runtime](docs/licencas-runtime/FONTES.md)
