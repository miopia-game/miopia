# Miopia · Projeto acadêmico

[Jogo](README.md) · [Guia](GUIA.md) · [English](README.en.md)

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
