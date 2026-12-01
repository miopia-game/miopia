# Miopia — A última luz da mata

**Metroidvania 2D de exploração e combate numa floresta em seca.**

Lume enxerga bem o galho em que pisa. Para descobrir o que o espera do outro lado, pode lançar a própria luz. A fagulha revela onde pousar e também pode atrair predadores. Atravesse quatro biomas, reúna orvalho e devolva a água às raízes da floresta.

![Lume e Véspera no Bosque das Samambaias. Uma fagulha ilumina o poleiro do morcego no próximo galho.](docs/midia/bosque-poleiro.png)

[Jogar](#como-jogar) · [Controles](#controles) · [Ajustes e acessibilidade](#ajustes-e-acessibilidade) · [Progresso salvo](#progresso-salvo) · [Créditos](#créditos)

## Como jogar

1. Instale **Python 3.10 a 3.14**.
2. [Baixe o jogo em ZIP](https://github.com/miopia-game/miopia/archive/refs/heads/main.zip) e extraia a pasta inteira, ou clone o repositório.
3. Abra o atalho do seu sistema na pasta extraída.

| Sistema | Como abrir |
| --- | --- |
| Windows | Dê dois cliques em `rodar.bat`. |
| macOS | Abra `Jogar Miopia.command`. No Terminal, você também pode usar `./rodar.sh`. Cada entrada tem uma pasta de save padrão diferente. |
| Linux | Execute `./rodar.sh` no terminal. |

Na primeira abertura, o atalho prepara o ambiente Python local e instala **Pygame CE 2.5.8** se necessário. Essa instalação pode precisar de internet. Se o ZIP tiver perdido a permissão de execução no macOS ou Linux, abra o terminal na pasta do jogo e rode `chmod +x rodar.sh "Jogar Miopia.command"`.

<details>
<summary>Instalar e iniciar manualmente pelo terminal</summary>

Execute os comandos na pasta que contém `requirements.txt`.

**macOS e Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m src.main
```

**Windows** com Python 3.12 como exemplo

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.main
```

</details>

## Primeiros passos

- **Jogar história** começa no Bosque das Samambaias. Siga pelo Córrego Fundo, Taquaral e Gruta da Figueira. Converse com os moradores, reúna orvalho e procure as raízes de cada região.
- **Campo de testes** abre trechos isolados de salto, travessia e combate, incluindo arenas de chefes. Você pode repetir um ensaio sem alterar o progresso da História.
- **Como jogar** reúne os comandos no próprio jogo. Durante a partida, abra o **mapa e diário** para consultar regiões visitadas, objetivos e pedidos.

**Vida e brilho são reservas separadas.** O clarão e os cortes carregados usam brilho e podem consumir vida quando ele falta. A fagulha precisa de brilho suficiente e de um apoio válido à frente. Depois do pouso, ela ilumina o local por sete segundos. No galho de Véspera, observe o lampejo da vigia e vire Lume na direção do pouso.

## Controles

### Teclado

| Ação | Tecla padrão |
| --- | --- |
| Andar, agachar e descer por apoios que permitem passagem | `A` / `D` ou `←` / `→` para andar. `S` ou `↓` para agachar. Segure `S` ou `↓` e aperte `Espaço` para descer. |
| Saltar, bater as asas e planar | `Espaço` para saltar. Solte e aperte novamente no ar para bater as asas. Segure na queda para planar. |
| Deslizar no chão | `Shift` |
| Corte rápido, pesado e descendente | `J` para corte rápido, `L` para pesado e `S` + `J` no ar para o descendente. |
| Carregar um ataque de luz | `Ctrl` + `J` ou `L` |
| Clarear os arredores ou lançar uma fagulha | `K` para o clarão. `G` para a fagulha quando disponível. |
| Conversar, ler e operar mecanismos | `E` |
| Escolher ou usar um item da bolsa | `Q` para escolher. `F` para usar. |
| Alternar entre Espinho e Agulha | `V`, depois de liberar a Agulha. |
| Abrir o mapa e o diário ou consultar o caderno | `M` ou `Tab` para mapa e diário. `C` para o caderno da História, que ganha a primeira página ao restaurar uma raiz. |
| Pausar ou retomar | `Esc` ou `P` |
| Silenciar ou alternar tela cheia | `F10` para silenciar. `F11` para tela cheia. |

### Controle

Controles reconhecidos pelo jogo usam o **analógico esquerdo ou direcional** para mover Lume. Nos menus, **A** confirma e **B** volta. Durante a partida, **A** salta, **B** desliza, **X** e **Y** atacam, **RB** aciona o clarão. Para lançar a fagulha, segure **LB** e aperte **RB**. Abra **Ajustes → Controles** para ver o restante do mapeamento.

### Mapa

No painel do mapa, use a roda do mouse ou `+` e `-` para ajustar o zoom. Arraste com o mouse ou use `W`, `A`, `S` e `D` para mover a vista. `C` recentraliza o mapa. O botão direito coloca ou retira uma marca, e `V` troca o tipo de marca.

## Ajustes e acessibilidade

- **Controles** permite remapear as teclas ou restaurar os padrões.
- **Acessibilidade** oferece tamanho de texto de 100%, 115% ou 125%, alto contraste, clarões suaves e valores numéricos no HUD.
- **Áudio e visibilidade** têm ajustes de ambiência, efeitos, silenciamento e brilho da mata.
- **Dificuldade** tem os níveis Fácil, Normal e Difícil. Quando alterada no menu de pausa da História, passa a valer no próximo marco.

O jogo, os menus e o mapa são renderizados em **1920 × 1080** e se ajustam à área disponível da tela. Use `F11` para alternar entre janela e tela cheia.

## Progresso salvo

O progresso da História e as preferências ficam no banco local `miopia.sqlite3`. Para guardar o andamento antes de sair, use **Salvar e voltar ao menu** na pausa. Quando existe um save, o menu oferece **Continuar história**.

| Como o jogo foi aberto | Pasta padrão do save |
| --- | --- |
| Windows | `%LOCALAPPDATA%\Miopia` |
| macOS com `Jogar Miopia.command` | `.perfil-revisao/` dentro da pasta do jogo |
| macOS pelo terminal | `~/Library/Application Support/Miopia/` |
| Linux | `${XDG_DATA_HOME}/miopia/` ou `~/.local/share/miopia/` quando essa variável não está definida |

Se a variável `MIOPIA_DADOS` estiver definida, o jogo usa a pasta indicada por ela.

## Créditos

**Miopia** é um projeto A3 da Universidade São Judas Tadeu. A equipe é formada por Otávio Araújo Aredes Guedes, Thierry Henry Rocha da Silva, Tiago Ribeiro Gomes, Victor Bersane Jasaitis, Caio Vidotte Vrech Sousa e Iago Robert da Silva Andrade. [Contribuições da equipe](docs/AUTORIA.md)

[Origem da arte](docs/arte/ORIGEM.md) · [Materiais da base acadêmica](docs/s00-origens.md) · [Licenças das fontes](assets/fontes/) · [Licenças do runtime](docs/licencas-runtime/FONTES.md)
