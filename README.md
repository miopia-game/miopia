# Miopia — A última luz da mata

**Metroidvania 2D de exploração e combate numa floresta em seca.**

Lume enxerga bem o galho em que pisa. Para descobrir o que o espera do outro lado, pode lançar a própria luz. A fagulha revela onde pousar e também pode atrair predadores. Atravesse quatro biomas, reúna orvalho e devolva a água às raízes da floresta.

![Lume e Véspera no Bosque das Samambaias. Uma fagulha ilumina o poleiro do morcego no próximo galho.](docs/midia/bosque-poleiro.png)

[Jogar](#como-jogar) · [Regras](#regras-da-campanha) · [Controles](#controles) · [Gameplay](#capturas-da-partida) · [Equipe](#equipe-e-divisão-de-tarefas) · [Uso de IA](#uso-de-inteligência-artificial) · [Entrega A3](#entrega-a3)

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

## Equipe e divisão de tarefas

**Grupo Miopia** · Universidade São Judas Tadeu · Engenharia de Software

**A3 de Usabilidade, Desenvolvimento Web, Mobile e Jogos**

**Docentes** Patricia Vitorino Gomes e Fabio Tadeu Doro

| Integrante | Contribuições |
| --- | --- |
| Otávio Araújo Aredes Guedes | Desenvolveu o MVP em Pygame com exploração em visão superior, luz, orvalho e quatro biomas. |
| Thierry Henry Rocha da Silva | Conduziu a transição para plataforma lateral. Implementou sistemas de exploração, combate, narrativa, persistência e acessibilidade. |
| Tiago Ribeiro Gomes | Revisou e testou código. Trabalhou no salto alto do carabídeo, na separação entre Mimo e o abrigo e na perseguição vertical da Asa Fendida. |
| Victor Bersane Jasaitis | Contribuiu com recursos visuais e acesso a ferramentas de IA. Integrou a versão jogável e ampliou o desenho para Full HD. |
| Caio Vidotte Vrech Sousa | Ajudou a definir o tema e os ODS. Testou o jogo, apontou bugs e problemas de usabilidade e continuidade, propôs mecânicas e integrou ajustes de chefes, apoios e luz. |
| Iago Robert da Silva Andrade | Ajudou a definir o tema e os ODS. Testou o jogo, propôs mecânicas e apontou problemas de leitura, usabilidade e continuidade. Integrou a recarga de brilho e as revisões do Bosque. |

Os RAs dos integrantes constam no README da cópia acadêmica para os docentes. [Registro de autoria e contribuições](docs/AUTORIA.md)

## Uso de inteligência artificial

A equipe usou IA generativa em todas as etapas do projeto, do planejamento e dos primeiros protótipos à implementação, à arte e à documentação. A equipe definiu as mecânicas e a direção visual, conduziu os prompts, jogou para identificar problemas e revisou as mudanças antes de integrá-las.

| Ferramenta | Uso e arquivos afetados |
| --- | --- |
| ChatGPT | Ajudou a definir requisitos, levantar mecânicas, discutir narrativa, planejar testes e revisar textos. Esse trabalho se reflete, entre outros arquivos, em [`src/roteiro.py`](src/roteiro.py), [`src/narrativa.py`](src/narrativa.py), [`docs/AUTORIA.md`](docs/AUTORIA.md), neste README e no relatório da A3. |
| OpenAI Codex | Ajudou a gerar, integrar, depurar, revisar e testar código Python, preparar a distribuição e documentar a entrega. O uso inclui [`src/main.py`](src/main.py), [`src/travessia.py`](src/travessia.py), [`src/chefes.py`](src/chefes.py), [`src/visao.py`](src/visao.py), [`src/memoria.py`](src/memoria.py), [`src/fases.py`](src/fases.py), [`src/paisagem.py`](src/paisagem.py), [`src/roteiro.py`](src/roteiro.py), [`src/telas.py`](src/telas.py), [`src/orientacao.py`](src/orientacao.py), [`rodar.sh`](rodar.sh), [`rodar.bat`](rodar.bat), este README e os testes da equipe. |
| OpenAI ImageGen | Ajudou a gerar conceitos, cenários, personagens, objetos, interface e quadros de animação. As imagens resultantes ficam em [`assets/arte/`](assets/arte/). O [registro da arte](docs/arte/ORIGEM.md) detalha as famílias de arquivos e a preparação. |

Os inimigos seguem regras de percepção, movimento e ataque implementadas em Python. O jogo pode ser executado sem conexão com ferramentas de IA.

## Capturas da partida

![Lume junto ao abrigo do Córrego Fundo. O HUD mostra as barras, o orvalho e as tentativas.](docs/midia/corrego-fundo.jpg)

### Gameplay em movimento

**Bosque das Samambaias.** Lume lança uma fagulha para iluminar o próximo galho e salta na direção do pouso.

![Animação da fagulha mostrando o galho à frente, seguida pelo salto de Lume no Bosque.](docs/midia/gameplay-bosque.gif)

**Gruta da Figueira.** Lume desce de um patamar da arena, usa o clarão e volta a se mover enquanto a Coruja prepara um ataque.

![Animação de Lume descendo de um patamar e se movimentando na arena da Coruja.](docs/midia/gameplay-coruja.gif)

## Créditos

[Créditos por arquivo ou grupo de recursos e registro de procedência](docs/CREDITOS_RECURSOS.md)

| Arquivos e recursos | Origem e crédito | Licença ou registro |
| --- | --- | --- |
| `Nunito-Regular.ttf`, `Nunito-Bold.ttf` | [The Nunito Project Authors](https://github.com/googlefonts/nunito) | [SIL Open Font License 1.1](assets/fontes/OFL.txt) |
| `LiberationSerif-Regular.ttf` | [Liberation Fonts](https://github.com/liberationfonts/liberation-fonts), com avisos da Google Corporation e da Red Hat | [SIL Open Font License 1.1](assets/fontes/OFL-Liberation.txt) |
| Personagens, cenários, interface e animações em `assets/arte/` | Produção visual da equipe com OpenAI ImageGen e processamento para o jogo | [Origem da arte e arquivos](docs/arte/ORIGEM.md) · [Acervo acadêmico e pendências de procedência](docs/s00-origens.md) |
| Trilhas, avisos e efeitos em `assets/sons/` | Síntese e composição para o projeto. A [revisão das trilhas](https://github.com/miopia-game/miopia/commit/96ed0c1) e a [revisão dos avisos](https://github.com/miopia-game/miopia/commit/5823b2b) registram etapas da produção sonora. | [Arquivos de áudio](assets/sons/) · [Histórico do acervo sonoro](https://github.com/miopia-game/miopia/commits/main/assets/sons) |
| Bibliotecas do runtime | Pygame CE e componentes de terceiros | [Autores, fontes e licenças](docs/licencas-runtime/FONTES.md) |

## Entrega A3

A cópia acadêmica `A3_Jogo_Miopia.zip` reúne código-fonte, recursos, `requirements.txt` e README com os nomes e RAs dos seis integrantes. Compartilhe o pacote com os docentes pelo Drive com acesso restrito. [Roteiro de instalação em outro computador e demonstração ao vivo](docs/VALIDACAO_A3.md)
