# Créditos e procedência dos recursos de Miopia

Inventário dos recursos da entrega acadêmica. Os créditos dos seis integrantes e suas contribuições estão no [registro de autoria da equipe](AUTORIA.md).

## Fontes tipográficas de terceiros

| Arquivo distribuído | Crédito | Fonte original | Licença distribuída |
|---|---|---|---|
| [`assets/fontes/Nunito-Regular.ttf`](../assets/fontes/Nunito-Regular.ttf) | The Nunito Project Authors, © 2014 | [Projeto Nunito](https://github.com/googlefonts/nunito) | [SIL Open Font License 1.1](../assets/fontes/OFL.txt) |
| [`assets/fontes/Nunito-Bold.ttf`](../assets/fontes/Nunito-Bold.ttf) | The Nunito Project Authors, © 2014 | [Projeto Nunito](https://github.com/googlefonts/nunito) | [SIL Open Font License 1.1](../assets/fontes/OFL.txt) |
| [`assets/fontes/LiberationSerif-Regular.ttf`](../assets/fontes/LiberationSerif-Regular.ttf) | Liberation Fonts, dados digitalizados © 2010 Google Corporation, © 2012 Red Hat, Inc. | [Projeto Liberation Fonts](https://github.com/liberationfonts/liberation-fonts) | [SIL Open Font License 1.1](../assets/fontes/OFL-Liberation.txt) |

As dependências do executável Linux, como Python, Pygame CE e SDL, têm [avisos e fontes próprias](licencas-runtime/FONTES.md).

Quando é preciso preparar um Python separado, os atalhos baixam o [uv 0.13.10 da Astral](https://github.com/astral-sh/uv/releases/tag/0.13.10), sob licença [MIT](https://github.com/astral-sh/uv/blob/0.13.10/LICENSE-MIT) ou [Apache 2.0](https://github.com/astral-sh/uv/blob/0.13.10/LICENSE-APACHE). O uv baixa o CPython compilado pelo projeto [python-build-standalone](https://github.com/astral-sh/python-build-standalone). A distribuição contém [os avisos de licença do Python e dos componentes](https://docs.astral.sh/python-build-standalone/distributions/).

## Arte, áudio e capturas do projeto

| Arquivos | Produção e registro |
|---|---|
| `assets/arte/lume/`, `assets/arte/moradores/`, `assets/arte/inimigos-v2/` e `assets/arte/movimento-v2/` | A equipe produziu e preparou ilustrações e sequências animadas com OpenAI ImageGen a partir do elenco do projeto. [Origem e preparação da arte](arte/ORIGEM.md) · [Sprites de fauna](../assets/arte/inimigos-v2/ORIGEM.md) · [Folhas de animação](../assets/arte/movimento-v2/ORIGEM.md) |
| `assets/arte/panoramas/`, `assets/arte/margens/` e as folhas de cenário, HUD e objetos em `assets/arte/` | A equipe usou OpenAI ImageGen na produção visual. A revisão dos quatro cenários reaproveitou paletas e pinturas do projeto, com vetorização e montagem para a abertura e a câmera. Luzes, rastros e sinais de combate também usam formas desenhadas no código. [Origem da arte visual](arte/ORIGEM.md) · [Efeitos de combate](../src/arte_golpes_fauna.py) |
| `assets/sons/trilha_*.ogg` | Quatorze trilhas instrumentais produzidas para Miopia. O gerador S11 define melodias, ritmos e timbres com síntese local e exporta em Ogg Vorbis. Essas faixas cobrem menu, prólogo, biomas, jardim, retorno e lutas. [Inclusão das faixas no jogo](https://github.com/miopia-game/miopia/commit/96ed0c1b09927cca1a729bdbca8c7be42e50125c) |
| `assets/sons/*.wav` | Noventa e quatro arquivos sintetizados para Miopia com osciladores, envelopes e ruído. Incluem efeitos, avisos de inimigos, camadas de ambiente e trilhas de vitória, derrota e créditos. A síntese gera os sinais a partir de parâmetros definidos no projeto. [Efeitos da revisão inicial](https://github.com/miopia-game/miopia/commit/236741bb1baa40e6d31835523c76caf54dbffb1d) · [Avisos de chefes S05](https://github.com/miopia-game/miopia/commit/34f1a8460c83db06c51282ac209f6644326091d1) · [Avisos S07](https://github.com/miopia-game/miopia/commit/5823b2b3597092d968e9c99e3d8dc1f5dcb8e8a1) · [Efeitos de fagulha](arte/ORIGEM.md) |
| `docs/midia/bosque-poleiro.png`, `corrego-fundo.jpg`, `gameplay-bosque.gif` e `gameplay-coruja.gif` | Capturas e gravações de Miopia, creditadas à equipe. [Galeria da entrega](midia/) · [Inclusão dos GIFs](https://github.com/miopia-game/miopia/commit/96b5d00627a121734f01ffb508d8deeb19cb2152) |

A documentação registra a produção desses recursos para Miopia. Os registros atuais deixam em aberto uma licença pública de reutilização da arte, das trilhas e dos efeitos.

## Materiais herdados da entrega acadêmica

- A premissa de Lume e os registros ecológicos de `src/ambiental.py` vêm da entrega acadêmica inicial. O módulo continua em uso. A ficha histórica localiza título e premissa no documento `TEMAS_A3.pdf`, registra a origem do módulo no MVP e aponta as autorizações em aberto para outros usos. [Módulo ambiental](../src/ambiental.py) · [Registro da base acadêmica](s00-origens.md)
- Oito estudos de direção de arte são referências privadas catalogadas na ficha histórica. Ela registra as famílias de elementos influenciadas pelos estudos. A comparação dos prefixos SHA-256 registrados com os arquivos de `assets/` e `docs/midia/` da revisão encontrou zero coincidências. A procedência e os termos de uso de referências que influenciaram elementos ainda presentes, como o mural do Corte e componentes de terreno, aguardam confirmação da equipe. [Mapa das referências](s00-origens.md#oito-estudos-visuais-a-revisar)
- As quatro folhas antigas em `assets/chefes/` foram retiradas da entrega. [Folhas de chefes no histórico](https://github.com/miopia-game/miopia/tree/6629565cbbaece8e66cde16d4ff8f6744a53f3dd/assets/chefes)
