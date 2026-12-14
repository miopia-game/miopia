# Guia de Miopia

[Voltar ao jogo](README.md) · [English](README.en.md)

## Como jogar

1. [Baixe o jogo em ZIP](https://github.com/miopia-game/miopia/archive/refs/heads/main.zip) e extraia a pasta inteira em um local em que você possa gravar arquivos, ou clone o repositório.
2. Abra o atalho do seu sistema na pasta extraída.

| Sistema | Como abrir |
| --- | --- |
| Windows | Dê dois cliques em `rodar.bat`. |
| macOS | Abra `Jogar Miopia.command`. No Terminal, você também pode usar `./rodar.sh`. Cada entrada tem uma pasta de save padrão diferente. |
| Linux | Execute `./rodar.sh` no terminal. |

O atalho prepara um ambiente exclusivo do jogo com **Pygame CE 2.5.8**. Se houver um Python compatível, ele pode ser reaproveitado. Caso contrário, o atalho baixa **Python 3.13** na pasta `.miopia-runtime/` e o usa só para abrir o jogo. Você pode manter qualquer versão de Python instalada no computador.

A primeira preparação precisa de internet. Depois dela, o atalho abre o jogo offline com o ambiente já pronto. O download automático atende Windows x64, x86 e ARM64, macOS Intel e Apple Silicon e Linux x64 ou ARM64 com glibc. Se o ZIP tiver perdido a permissão de execução no macOS ou Linux, abra o terminal na pasta do jogo e rode `chmod +x rodar.sh "Jogar Miopia.command"`.

<details>
<summary>Instalar e iniciar manualmente pelo terminal</summary>

Use Python 3.10 a 3.15 e execute os comandos na pasta que contém `requirements.txt`.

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

## Tecnologia

O jogo usa **Python 3** e [Pygame Community Edition 2.5.8](requirements.txt), a biblioteca usada na disciplina para entrada, desenho 2D e áudio. O laço e os estados da aplicação ficam em [`src/main.py`](src/main.py), e a simulação da campanha fica em [`src/travessia.py`](src/travessia.py). O progresso e as preferências usam SQLite pelo módulo `sqlite3` do Python. Os recursos que acompanham o jogo ficam em [`assets/`](assets/).

## Primeiros passos

- **Jogar história** começa no Bosque das Samambaias. Siga pelo Córrego Fundo, Taquaral e Gruta da Figueira. Converse com os moradores, reúna orvalho e procure as raízes de cada região.
- **Campo de testes** abre trechos isolados de salto, travessia e combate, incluindo arenas de chefes. Você pode repetir um ensaio sem alterar o progresso da História.
- **Como jogar** reúne os comandos no próprio jogo. Durante a partida, abra o **mapa e diário** para consultar regiões visitadas, objetivos e pedidos.

**Vida e brilho são reservas separadas.** O clarão e os cortes carregados usam brilho e podem consumir vida quando ele falta. A fagulha precisa de brilho suficiente e de um apoio válido à frente. Depois do pouso, ela ilumina o local por sete segundos. No galho de Véspera, observe o lampejo da vigia e vire Lume na direção do pouso.

## Regras da campanha

- **Desfechos.** Atravesse os quatro biomas. Em cada um, reúna três gotas de orvalho, supere o guardião e interaja com a raiz. Depois da quarta raiz, use `E` na última saída para decidir o destino de Lume e da colônia. Cada escolha encerra a jornada com seis cenas e os créditos finais. Uma campanha concluída na versão anterior pode assistir aos dois epílogos usando `E` na mesma saída e voltar à exploração.
- **Derrota e retorno.** Ao morrer, Lume perde uma tentativa. Quando elas se esgotam, a jornada registra a derrota. Na tela de morte, você pode voltar ao último marco ou ao menu. Durante a partida, a pausa também permite voltar ao marco.
- **Pontuação.** Coletar orvalho, abrir mecanismos, vencer inimigos e restaurar raízes rende pontos. A tela de vitória mostra pontos e tempo. O menu **Recordes** registra o melhor resultado. Na partida, o HUD mostra vida, brilho, orvalho e tentativas.

## Controles

### Teclado

| Ação | Tecla padrão |
| --- | --- |
| Andar, agachar e descer por apoios que permitem passagem | `A` / `D` ou `←` / `→` para andar. `S` ou `↓` para agachar. Segure `S` ou `↓` e aperte `Espaço` para descer. |
| Saltar, bater as asas e planar | `Espaço` para saltar. Solte e aperte novamente no ar para bater as asas. Segure na queda para planar. |
| Deslizar no chão | `Shift` |
| Corte rápido, pesado e descendente | `J` para corte rápido, `L` para pesado e `S` + `J` no ar para o descendente. |
| Carregar um ataque de luz | `Ctrl` + `J` ou `L` |
| Clarear os arredores ou lançar uma fagulha | `K` para o clarão. `S` + `K` no ar para frear a queda com o clarão. `G` para lançar a fagulha quando disponível. |
| Conversar, ler e operar mecanismos | `E` |
| Escolher ou usar um item da bolsa | `Q` para escolher. `F` para usar. |
| Alternar entre Espinho e Agulha | `V`, depois de liberar a Agulha. |
| Abrir o mapa e o diário ou consultar o caderno | `M` ou `Tab` para mapa e diário. `C` para o caderno da História, que ganha a primeira página ao restaurar uma raiz. |
| Pausar, retomar ou reiniciar | `Esc` ou `P` pausa ou retoma. `R` na pausa abre a confirmação de retorno ao marco ou de repetição do ensaio. |
| Silenciar ou alternar tela cheia | `F10` para silenciar. `F11` para tela cheia. |

### Controle

Controles reconhecidos pelo jogo usam o **analógico esquerdo ou direcional** para mover Lume. Nos menus, **A** confirma e **B** volta. Durante a partida, **A** salta, **B** desliza, **X** e **Y** atacam, **RB** aciona o clarão. Para lançar a fagulha, segure **LB** e aperte **RB**. Abra **Ajustes → Controles** para ver o restante do mapeamento.

### Mapa

No painel do mapa, use a roda do mouse ou `+` e `-` para ajustar o zoom. Arraste com o mouse ou use `W`, `A`, `S` e `D` para mover a vista. `C` recentraliza o mapa. O botão direito coloca ou retira uma marca, e `V` troca o tipo de marca.

## Ajustes e acessibilidade

- **Controles** permite remapear as teclas ou restaurar os padrões.
- **Acessibilidade** oferece tamanho de texto de 100%, 115% ou 125%, alto contraste, clarões suaves e valores numéricos no HUD.
- **Áudio e visibilidade** têm controles separados de ambiência e efeitos, além de brilho da mata. Use `F10` ou a opção **Som** para silenciar. `M` abre o mapa e o diário.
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
