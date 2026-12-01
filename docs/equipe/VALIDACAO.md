## S47 · Guardiões, apoios e luz de Lume

| Cartão | Arquivos principais | Verificação |
|---|---|---|
| S47.1 | `coruja.py`, `ultimo_chamado.py`, `ensaios.py` | Rasante na altura ouvida, penas com contato central e Último Chamado com aviso fixo, dano, esquiva e três respostas por K. |
| S47.2–3 | `chefes.py`, `casco.py`, `travessia.py` | Dano de J por dificuldade, preservação dos críticos e cortes de luz, fase II sem crítico e trajetórias distintas em altura. |
| S47.4 | `arte_margens.py`, `arte_bosque.py`, `arte_ilustrada.py`, `arte_arena.py`, `audio.py`, `main.py` | Opacidade na altura dos apoios nos quatro biomas, faixas de penas em cena e redução da trilha em avisos espaciais e no canal de reserva. |
| S47.5 | `visao.py`, `travessia.py`, `descoberta.py`, `roteiro.py`, `narrativa.py` | Clarão por 10,5 s ou 14 s com Pavio, raio natural de 218 e 256 com 50 e 100 de brilho, pistas de mapa por proximidade, recarga parcial a 5 pontos por segundo após 3 s e retorno do halo ao concluir a barra vermelha. |

As capturas da App conferem o pouso de Lume na primeira raiz e as faixas da Coruja no recorte de 960 × 540. O jogo continua desenhando em 1920 × 1080. Os traços e os avisos usam as pinturas e os sons já creditados. As mudanças de regras geram outra assinatura para replays estritos. Thierry ainda avalia dificuldade, leitura dos apoios em movimento e mixagem no aparelho.

Em cinco cenários pela App no normal, a Asa acertou durante saltos e a Tecelã, o Casco e a Coruja acertaram no apoio de 120 pixels de altura. No Último Chamado, antes do primeiro sinal, o mesmo apoio recebeu o primeiro acerto em 2,07 s. A versão de base ficou 24 s sem contato nesse cenário. O teste `--smoke` abriu o menu e o Bosque em Full HD com perfil temporário.

A regressão geral registrou 586 testes e 176 subtestes aprovados, 3 ignorados e 2 falhas de descoberta no mapa. Com a correção do alcance de cartografia, os dois casos passaram na rechecagem de 110 testes e 36 subtestes. A verificação incluiu entrada pela App, campanha, save legado, morte e retorno. O patch aplicado na base do Iago gerou o mesmo conteúdo no índice Git com as duas configurações de fim de linha.

## S46 · Integração das revisões do Caio e do Iago

Os resultados de S42–S43 e S44.1, S44.2, S44.3 e S44.5 foram comparados com a base `7b693d1` e com o trabalho da S45. A otimização de S42 usa quadrantes simétricos. A textura atual já usa quadrantes indexados de um byte por pixel, portanto segue atendendo à mesma finalidade. O texto LGPL 2.1 veio do patch S43 e foi conferido pelo hash Git do arquivo original.

A melhoria visual de S44.2 usa a geometria existente dos apoios em `src/arte_ilustrada.py`. S44.3 atua em `src/audio.py` por 160 ms no início de cada aviso espacial de ataque. O som da fagulha ao pousar conserva seu comportamento. As formas e a mixagem reutilizam os recursos já creditados. O registro S46 está em `ENTREGA.json`, e a atribuição dos pacotes está em `docs/equipe/AUTORIA.md`.

A verificação automatizada mede a opacidade das pontas dos galhos, o abaixamento e retorno da trilha, a opção de silenciar e a exceção do pouso da fagulha. A regressão, em blocos e reexecução focal, registrou 554 testes e 176 subtestes aprovados, com 3 testes ignorados. A reexecução aprovou os dois testes de mapa que encontraram fontes invalidadas pela ordem dos blocos e o teste que compara a pintura nativa abaixo da nova faixa de casca. A abertura do jogo passou com render de 1920 × 1080. A captura do Bosque confirma a faixa na altura dos apoios. Thierry ainda pode conferir a leitura dos galhos em movimento e a mixagem com áudio real. [Testes de pintura](../../tests/test_pinturas_biomas.py) · [Testes de áudio](../../tests/test_feedback_audio.py)

## S45 · Recuperação de brilho

Com brilho zerado, o halo portátil fica apagado enquanto a barra vermelha avança 5 pontos por segundo. Aos 100 pontos, a barra normal e o halo voltam juntos. O clarão e a fagulha lançada mantêm suas durações. Os ganhos de orvalho, bálsamo, acerto e abate adiantam a recarga. As reservas obrigatórias do ralo e do Último Chamado completam a barra para permitir o clarão do roteiro.

Com brilho restante, a barra normal recupera 2 pontos por segundo após 3 segundos sem combate ou gasto de brilho. A campanha grava a recarga vermelha. Saves anteriores com brilho zero começam com a barra vazia. A volta voluntária preserva o progresso, e o retorno após a morte repõe o brilho como antes. Replays estritos gravados sob as regras anteriores têm outra assinatura.

Os testes da S45 entram em História pela App e enviam o clarão pelo SDL. Conferem a transição do HUD junto com o halo, a espera fora de combate, a recarga de emergência contra uma guardiã, o save antigo, o retorno após a morte e o uso de bálsamo. A verificação pela App também reabriu um save legado em SQLite, confirmou que a pausa congela a barra e retornou ao marco pela tela de morte. A abertura e o desenho passaram no comando `python -m src.main --smoke`. Capturas da App em 960 × 540 mostram os estados de 0%, 75% e brilho cheio com texto a 125%, números e alto contraste. Todos os perfis usados na verificação são temporários.

A suíte registrou 550 testes aprovados, 176 subtestes aprovados e 3 ignorados. As duas falhas ainda esperavam as regras anteriores de orvalho e combo. Os dois arquivos foram reexecutados após o ajuste dessas expectativas, com 33 testes aprovados incluindo os dois casos. A rodada focada na S45, no HUD e nos replays passou em 45 testes e 5 subtestes.

Arquivos de jogo em `src/` envolvidos no cartão incluem `travessia.py`, `hud_reservas.py`, `main.py`, `replay_aranha.py`, `travessia_fagulha.py`, `jardim.py`, `narrativa.py`, `corte_vertical.py` e `recursos.py`. O HUD reaproveita a arte do abdômen.

Thierry ainda pode avaliar a duração do breu e a leitura da barra no ritmo normal de jogo. [Testes da S45](../../tests/test_s45_recuperacao_brilho.py) · [Teste do custo da fagulha](../../tests/test_travessia_fagulha.py)

## SPR-07 · Gestos dos moradores

A gravação usa a App em História com perfil temporário, três pontos de partida preparados no Bosque, movimento pelo teclado e E para abrir as conversas. Cada personagem percorreu os 16 desenhos da rotina, os 16 da aproximação e os 16 da fala. A versão em detalhe aproxima os pixels da própria gravação e amplifica o retrato enquanto o diálogo fica aberto. [Câmera do jogo](../midia/moradores-quadro-a-quadro-1080p60.mp4) · [Câmera aproximada](../midia/moradores-quadro-a-quadro-detalhe-1080p60.mp4)

| Início | Encontro | O que observar |
|---|---|---|
| 0:00 | Mimo | Examina a erva, convida Lume a se aproximar e tira o frasco da bolsa. Quando a conversa não entrega bálsamo, usa a saudação de mão aberta. |
| 0:18 | Nira | Abre o mapa, mede a distância protegendo os olhos com a mão e aponta a rota durante a fala. |
| 0:36 | Véspera | Escuta no galho e estende o braço para o pouso. Lume conversa e lança G da borda até a marca. |

Cada encontro dura 18 segundos. Lume espera, se aproxima, abre a conversa aos nove segundos e fica parado depois de fechar. O roteiro confere a pose final no cumprimento, durante a leitura e após a fala. Os testes também cobrem cruzar a borda de proximidade, voltar para uma nova visita e fechar o diálogo com o gesto em andamento. A vigia aponta no instante do lampejo e escuta Lume no posto restaurado.

A captura usa passo fixo de 1/60 s. Cada filme tem 3.240 quadros e três capítulos em 1920 × 1080, com áudio do jogo. A pose final foi mantida por 3,67 a 3,93 segundos com o diálogo aberto e por 3,85 a 4 segundos após fechá-lo. A suíte passou com 551 testes e 176 subtestes.

Para refazer a filmagem com as ferramentas de arte instaladas, rode `.venv/bin/python -m tools.gravar_moradores work/gestos-npc`. [Roteiro de captura](../../tools/gravar_moradores.py) · [Testes](../../tests/test_gestos_npc.py)

## SPR-06 · Fauna quadro a quadro

A App executou 17 encontros preparados com perfil temporário e a IA do jogo. Em cada capítulo houve deslocamento e ataque visíveis. O observador acompanhou as células escolhidas pelo desenho do próprio ator. A seleção percorreu de 11 a 16 desenhos de locomoção por encontro. Cada clipe tem cinco segundos, gravados com uma atualização de 1/60 s por quadro. Os dois filmes têm 5.100 quadros em 1920 × 1080, 17 capítulos e áudio. A segunda câmera amplia a primeira gravação para acompanhar o animal. [Enquadramento do jogo](../midia/fauna-quadro-a-quadro-1080p60.mp4) · [Detalhe dos movimentos](../midia/fauna-quadro-a-quadro-detalhe-1080p60.mp4)

| Início | Encontro | Golpes observados |
|---|---|---|
| 0:00 | Morcego | rasante, rasante baixo |
| 0:05 | Aranha | mordida, salto |
| 0:10 | Vespa | leque ferrao, mergulho, queda |
| 0:15 | Carabídeo | carga |
| 0:20 | Sombra | fenda dupla, orbe |
| 0:25 | Cobra | mordida, rasteira |
| 0:30 | Caruncho do Viveiro | carga, onda, onda dupla |
| 0:35 | Cobra dos Berços | rasteira, veneno |
| 0:40 | Cria da ninhada | fio, pique |
| 0:45 | Asa Fendida | rasante |
| 0:50 | Tecelã do Vão | fio |
| 0:55 | Casco Oco | carga |
| 1:00 | A Coruja | garra, rasante |
| 1:05 | Morcego do Galho | mergulho, queda, rasante, rasante baixo |
| 1:10 | Vespa da Fenda | ferrao, mergulho |
| 1:15 | Caçada na Ponte | bote caca |
| 1:20 | Último Chamado | coro investida, coro queda |

Regressão com `./qa.sh` em perfil temporário: 543 testes e 176 subtestes passaram. A verificação específica comparou os 592 desenhos empacotados com seus recortes originais, mediu o contato com o chão, a excursão das duas asas em voo e a estabilidade do disco facial da Coruja. O empacotador reproduziu todos os 37 pacotes e o manifesto byte a byte. A equipe pode avaliar a fluidez e a leitura dos ataques em velocidade normal. [Testes de movimento](../../tests/test_movimento_arte.py)

# SPR-05 · Lume quadro a quadro

A retirada da malha de interpolação trocou a animação do protagonista por 16 pinturas distintas em cada uma das 16 ações. O jogo seleciona um desenho pela distância percorrida, pela fase da ação ou pelo tempo. No salto e no planeio as duas asas estão pintadas no corpo. A posição do punho foi registrada nos 48 desenhos dos três cortes. A ponta do abdômen tem uma marca de luz em cada uma das 256 pinturas. [Folhas de produção](../arte/fontes/lume/quadros) · [Preparo dos atlas](../../tools/animar_lume.py)

A conferência percorreu todos os desenhos e os dois sentidos de movimento. Um teste reconstruiu cada célula diretamente do seu recorte de origem com escala uniforme e translação, comparou os pixels com os da App e confirmou 16 desenhos distintos por ação. Os testes de apoio verificaram o contato das botas e os dois momentos de suspensão da corrida. A suíte passou em 540 testes e 176 subcasos.

O playtest por comandos na App percorreu o Bosque até a vitória sobre o primeiro morcego. A sequência de posição, ação, fagulha e impacto coincidiu nos 1.076 quadros com o percurso registrado no SPR-04. Três execuções separadas do jogo com relógio real em saída de software, no Mac, registraram médias de 59,98 a 60,02 fps a 1920 × 1080 em 600 intervalos por tomada. A medição em janela física fica em aberto.

O vídeo tem 2.076 quadros, cinco capítulos e áudio do jogo durante o percurso. Aos 0:18 e 0:22, os mesmos quadros da passada e do combo reaparecem a um quarto da velocidade. A partir de 0:27, a galeria percorre os desenhos a oito por segundo para facilitar a inspeção. [Assistir em 1080p60](../midia/lume-quadro-a-quadro-1080p60.mp4)

# SPR-04 · Abdômen de Lume

A guarda usa o desenho aprovado por Victor. Nas chaves de movimento, a inclinação da placa acompanha a postura de Lume. A capa, as luvas e as pernas passam à frente dela. A luz segue a ponta âmbar em cada quadro e nos dois sentidos de movimento. [Pinturas e preparo](../arte/ORIGEM.md)

A comparação com `9507cf4` cobriu os 740 quadros das 16 animações do corpo. Cada folha manteve sua quantidade de desenhos distintos, inclusive as pausas intencionais. Os arquivos das duas batidas de asa e as posições do punho e do ombro coincidiram byte a byte. O teste dos atlas percorre todos os quadros para conferir a área visível das placas, o ponto luminoso espelhado e o apoio no chão. A regressão passou em 539 testes e 176 subcasos.

Na App do macOS, três execuções antes e três depois usaram os mesmos comandos no Bosque e um perfil temporário por processo. A saída de software desenhou a 1920 × 1080 em segundo plano, com 600 intervalos medidos por tomada após o aquecimento. A versão anterior registrou 60,00 fps nas três tomadas. Com o novo desenho, as médias variaram de 59,67 a 60,00 fps, com mediana de 59,88 fps. O compositor da janela física ficou fora da medição.

O vídeo começa com uma aproximação da partida do Bosque até a vitória sobre o primeiro morcego. Aos 0:18 entram as folhas de movimento e aos 0:22 as poses de combate. Nessas duas páginas as animações percorrem seus quadros em ciclos de um segundo para comparar a silhueta. A partida usa os tempos de cada ação. A decodificação confirmou 1.556 quadros a 60 fps. [Playtest em Full HD](../midia/lume-abdomen-1080p60.mp4)

# S42-VF · Ferrão da Vespa da Fenda

O pico original continua visível por volta de **0:02,6** no primeiro capítulo. Aos 0:06 começa a pior tomada gravada da série anterior ao ajuste. Aos 0:12 aparece uma tomada central da série corrigida, escolhida pela ordem dos picos. Aos 0:18 começa a tomada corrigida com o maior intervalo durante o ferrão. Cada trecho preserva o ritmo do relógio da App, incluindo as imagens repetidas durante uma espera. [Vídeo em 1080p60 com som](../midia/vespa-da-fenda-ferrao-1080p60.mp4) · [Dados por tomada](vespa-ferrao-cadencia.json)

**O registro original.** Dos 120,186 ms do quadro 151, o jogo passou 116,706 ms no desenho, 1,907 ms na atualização, 1,481 ms em espera e entrada e 0,092 ms na apresentação. A medição inclui tempo em que o sistema pode ter suspendido a thread. O log da época só mediu o tempo decorrido nessas etapas.

No horário local de 27/11/2026, o macOS iniciou a transição visual de bloqueio às 10:27:49,358 e a concluiu às 10:27:49,876. O sistema registrou a exibição da janela de bloqueio entre 10:27:49,618 e 10:27:49,636. Estimamos o início do quadro entre 10:27:49.601 e 10:27:49.619, e o fim entre 10:27:49.721 e 10:27:49.739. A estimativa cruza a criação e o fechamento do MP4 original com três tomadas novas que marcaram cada apresentação no relógio do sistema e no relógio monotônico. A coincidência coloca a transição do sistema entre as hipóteses para o pico. A participação exata dela na espera original permanece indeterminada.

**Contraprova no jogo.** Foram 24 execuções de seis segundos na Galeria das Sementes, em processos novos. A ordem com e sem gravador alternou entre os pares. O piloto partiu da mesma posição e usou os mesmos comandos. Cada quadro foi associado à fase real da IA. A tabela usa apenas o ataque visível da Vespa com a técnica `ferrao`. O desenho inclui a cena inteira. A captura usa saída de software em segundo plano no Mac M1 Max.

| Versão | Captura | Tomadas | Quadros do ferrão | P95 do intervalo (ms) | Pior intervalo (ms) | CPU mediana do desenho (ms) |
|---|---|---:|---:|---:|---:|---:|
| Antes | Sem gravação | 6 | 75 | 21,5 | 23,6 | 11,3 |
| Antes | Com gravação | 6 | 70 | 20,4 | 21,8 | 11,8 |
| Depois | Sem gravação | 6 | 78 | 19,1 | 20,4 | 9,4 |
| Depois | Com gravação | 6 | 74 | 21,1 | 22,5 | 9,9 |

**Correção.** A câmera ficou em y = 540 durante todos os quadros do ferrão. Nessa profundidade as raízes cobrem a tela inteira. O jogo ainda pintava o panorama e animava os colmos ao vento atrás das raízes. Em uma tomada gravada houve outro intervalo de 87,6 ms fora do ferrão. Desse intervalo, 32,6 ms decorreram na rotina do panorama, com 2,65 ms de CPU da thread nessa rotina. O ajuste pula a pintura e a animação de fundo quando a camada de raízes atinge opacidade total. O panorama reaparece no primeiro nível de transparência ao subir. O quadro do ataque e os controles são os mesmos. [Renderização do cenário](../../src/paisagem.py)

A comparação determinística conferiu os 360 quadros consecutivos do encontro e 56 quadros de descida e subida distribuídos pelos quatro biomas. Todos coincidiram pixel a pixel entre as versões. A regressão passou em 538 testes e 176 subcasos. O vídeo foi decodificado por inteiro, com 1.440 quadros em 1920 × 1080, 60 fps, quatro capítulos e áudio estéreo.

# S42-FA · Cadência dos encontros em 1080p

O playtest percorreu os 16 encontros além da aranha do Bosque. Quatro capítulos adicionais mostram os guardiões com o combate avançado, incluindo a segunda leva da Tecelã. [Vídeo de dois minutos com áudio e capítulos](../midia/cadencia-encontros-1080p60.mp4)

**Entrada da arena.** O primeiro quadro do Morcego levou 133,2 ms para desenhar na janela visível do MacBook Pro M1 Max. O perfil apontou 81 ms na decodificação de imagens. A abertura já lia os quatro panoramas, mas só dois cabiam no cache. Durante o primeiro desenho do combate, o jogo voltava a ler o panorama e abria os atlas de galhos, objetos e reservas de Lume. Agora mantém os quatro panoramas, prepara a arte comum antes do menu e antecipa os recursos da área ao entrar na partida e no replay. Na rodada a frio, a mediana de desenho do primeiro quadro passou de **88,2 para 26,7 ms**. A preparação desde a criação da App até posicionar os atores passou de 253 para 382 ms de mediana.

**Clarão durante a luta.** Na investigação da Asa Fendida, recriar uma das máscaras conforme o raio mudava ocupou 43,0 ms do quadro, com 8,2 ms de CPU na thread do jogo. A forma é simétrica. A abertura agora prepara um quadrante por raio, com um byte por pixel. Durante o combate, o jogo espelha esse quadrante, aplica a intensidade por paleta e converte apenas a área visível num buffer reutilizável. A maior máscara do clarão passou de 16,50 para 4,13 MiB. Os quadrantes preparados ocupam 22,26 MiB no total. Com a mudança de iluminação, o pico no ensaio avançado da Asa Fendida passou de 85,5 para 32,8 ms. Na Tecelã com duas crias passou de 84,3 para 32,9 ms. O teste percorreu os raios de 520 a 160 três vezes. A mediana de CPU para montar uma máscara passou de 2,62 para 0,49 ms.

**Medição.** Cada encontro partiu de um processo novo, com perfil temporário, controles programados e IA do jogo. O quadro de jogo mede 1920 × 1080, com alvo de 60 Hz no relógio da App. Antes da correção, a medição em primeiro plano com Metal completou Morcego, Vespa, Caruncho, Casco Oco, Coruja, Morcego do Galho, Vespa da Fenda e Caçada na Ponte. As demais tomadas físicas perderam foco ou deixaram de enviar quadros. Com o Mac em uso, a comparação entre as versões e o filme usaram saída SDL de software. Uma nova confirmação do compositor em janela visível continua pendente.

Cada linha mostra o início do capítulo e os ataques enquadrados no vídeo. Os tempos vêm da rodada sem gravador. A entrada mede o desenho do primeiro quadro após preparar o encontro. A média, o percentil 99 e o pico usam os 300 intervalos seguintes ao aquecimento de 60 quadros.

| Início | Encontro | Ataques visíveis no vídeo | Entrada antes → depois (ms) | Média (fps) | P99 (ms) | Pico (ms) |
|---|---|---|---:|---:|---:|---:|
| 0:00 | Morcego | rasante, rasante baixo | 119,3 → 25,3 | 60,04 | 20,7 | 29,7 |
| 0:06 | Vespa | leque ferrao, queda | 74,0 → 29,1 | 60,02 | 20,3 | 20,5 |
| 0:12 | Carabídeo | carga | 104,6 → 26,0 | 60,01 | 19,8 | 21,0 |
| 0:18 | Sombra | fenda dupla, orbe | 69,0 → 26,0 | 60,02 | 19,4 | 20,3 |
| 0:24 | Cobra | mordida, rasteira | 107,6 → 20,0 | 60,02 | 19,3 | 19,8 |
| 0:30 | Caruncho do Viveiro | carga, onda, onda dupla | 118,9 → 27,0 | 60,00 | 18,8 | 25,2 |
| 0:36 | Cobra dos Berços | pique, rasteira, veneno | 76,2 → 31,0 | 60,00 | 23,8 | 29,1 |
| 0:42 | Cria da ninhada | fio, pique | 86,1 → 24,3 | 58,67 | 29,0 | 56,5 |
| 0:48 | Asa Fendida | rasante | 110,0 → 36,9 | 60,02 | 20,8 | 24,3 |
| 0:54 | Tecelã do Vão | fio | 91,3 → 24,5 | 59,84 | 20,6 | 34,2 |
| 1:00 | Casco Oco | carga | 71,6 → 30,1 | 59,68 | 22,1 | 30,0 |
| 1:06 | A Coruja | garra, rasante | 68,8 → 26,4 | 59,81 | 26,0 | 37,0 |
| 1:12 | Morcego do Galho | mergulho, queda, rasante, rasante baixo | 122,9 → 25,5 | 59,99 | 22,2 | 26,0 |
| 1:18 | Vespa da Fenda | ferrao | 71,6 → 44,2 | 59,99 | 22,7 | 26,8 |
| 1:24 | Caçada na Ponte | bote caca | 90,2 → 40,7 | 59,05 | 27,2 | 44,1 |
| 1:30 | Último Chamado | coro investida, coro queda | 70,9 → 28,4 | 59,96 | 21,1 | 26,0 |

As médias por encontro variaram de 58,67 a 60,04 fps. Dos 4.800 intervalos, 99% ficaram em até 22,1 ms. O maior foi 56,5 ms em Cria da ninhada. Na repetição, a Asa Fendida chegou a 41,5 ms e a Cobra a 51,6 ms. Também se repetiram Morcego, Casco Oco, Coruja, Último Chamado, Vespa da Fenda e Caçada na Ponte.

**Rodada avançada.** O piloto começou os quatro confrontos com o chefe a 30% de vida. A Asa já havia sofrido um crítico e a Tecelã já havia gasto a primeira leva. A IA convocou duas crias e os outros dois guardiões entraram na segunda fase pelas regras do jogo. A medição terminou aos 720 quadros ou quando Lume caiu. Os quatro capítulos finais mostram seis segundos de uma segunda execução gravada. No teste longo sem gravador, o maior intervalo após o aquecimento foi 42,3 ms em Casco Oco.

| Início no filme | Guardião | Quadros medidos | Término | Média (fps) | Pico (ms) |
|---|---|---:|---|---:|---:|
| 1:36 | Asa Fendida | 720 | Fim da amostra | 59,89 | 32,8 |
| 1:42 | Tecelã do Vão | 681 | Queda de Lume | 60,01 | 32,9 |
| 1:48 | Casco Oco | 597 | Queda de Lume | 59,52 | 42,3 |
| 1:54 | A Coruja | 720 | Fim da amostra | 59,68 | 31,9 |

**Conferência.** O vídeo tem 7.200 quadros H.264, áudio estéreo do mixer e 20 capítulos. A captura usa o relógio real e conserva a última imagem nos intervalos mais longos. As médias do jogo nos trechos filmados após o aquecimento ficaram entre 53,73 a 60,03 fps. Na gravação do elenco houve um intervalo de 120,2 ms no golpe ferrao de Vespa da Fenda. A repetição comum da Vespa da Fenda sem gravador chegou a 23,2 ms. Três novas tomadas com medição da thread principal tiveram máximos de 21,3 ms com gravação, 21,4 ms sem gravação e 58,3 ms com gravação. Observando só o ferrão, os máximos nas mesmas três rodadas foram 19,2, 21,1 e 31,7 ms. A origem daquele intervalo de 120,2 ms permanece em aberto. O teste com simulação determinística comparou oito quadros de cada encontro, incluindo a iluminação após o clarão. Os 128 quadros ficaram idênticos pixel a pixel. As máscaras também coincidiram com a base para cada um dos 46 raios do clarão a três intensidades, num total de 138 comparações. A suíte passou em 537 testes e 176 subcasos.

O medidor aceita qualquer encontro do elenco. Com as dependências de testes e de arte instaladas, este comando registra os intervalos e o tempo gasto em cada etapa. Cada invocação começa a frio. Repetições adicionais no mesmo processo reutilizam caches de imagem.

```sh
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy .venv/bin/python -m tools.medir_cadencia_aranha --encontro "Asa Fendida" --quadros 360 --repeticoes 1 --saida cadencia-asa.json
```

# S42-AR · Cadência da aranha no Bosque

O registro da SPR-03 mediu 1.062,42 ms entre atualização e apresentação. O Dock do macOS registrou mudanças de Mesa durante aquele encontro. O registro original não guardou a pilha nem separou as etapas do quadro.

Na reprodução controlada em um MacBook Pro M1 Max, com janela Cocoa encoberta, o ensaio reteve as três imagens disponíveis da camada Metal por um segundo. Uma amostra da thread principal identificou a espera em `SDL_RenderPresent → CAMetalLayer.nextDrawable`. Antes da correção, duas repetições gastaram 1.014,94 e 1.014,15 ms na etapa de apresentação. Depois, o quadro equivalente levou 0,040, 0,039 e 0,043 ms nessa etapa com as imagens retidas. A janela consulta o estado de oclusão do AppKit antes do envio. Um teste automatizado cobre janela exposta, oclusão e reexposição com o quadro mais recente. [Apresentação da janela](../../src/janela_hd.py) · [Renderização Metal no SDL 2.32.10](https://github.com/libsdl-org/SDL/blob/release-2.32.10/src/render/metal/SDL_render_metal.m#L435)

A primeira rodada foi feita com a sessão física bloqueada. Seis controles com a indicação de visibilidade fixada em verdadeiro percorreram o renderer nativo, com médias de 59,75 a 60,03 fps e intervalo máximo de 38,27 ms. Em três rodadas normais sob o bloqueio o SDL recebeu zero quadros depois do aquecimento.

**Janela em primeiro plano, Mac desbloqueado.** Seis encontros de 300 quadros usaram o laço da App, o compositor real, áudio dummy e controles programados. Após os 60 quadros de aquecimento de cada encontro, a janela enviou todos os 1.440 quadros. As médias por encontro foram de 60,01 a 60,02 fps. O percentil 95 do intervalo entre apresentações foi 18,11 ms e o máximo foi 20,66 ms. O aquecimento inclui a abertura e o carregamento.

**Troca real de Mesa.** Com a primeira correção, a janela perdeu o foco e a App entrou em pausa. O AppKit continuou indicando visibilidade durante a animação da Mesa. Um envio nessa janela de tempo levou 1.124,11 ms, com intervalo de 1.138,49 ms entre apresentações consecutivas. A correção atual envia a imagem de pausa uma vez ao perder o foco. Depois de uma oclusão completa, a janela pode reapresentar a pausa uma vez. Ao recuperar o foco, ela volta a enviar continuamente.

Em três ciclos completos de saída e retorno, dois sem gravador e um filmado, o primeiro envio após a reexposição levou 3,27, 2,38 e 2,82 ms, respectivamente. A maior duração do laço durante essas trocas foi 32,20 ms. O piloto retomou a partida com o comando de continuar. Uma tentativa adicional interrompida antes do retorno ficou fora dessa contagem. O vídeo mostra a janela do jogo em tempo real, inclusive a pausa que permanece na tela durante a troca. [Ver a luta, a pausa e a retomada em 1080p60](../midia/aranha-retorno-mesa-1080p60.mp4)

A regressão passou em 535 testes e 176 subtestes. A entrada normal abriu o menu e desenhou o Bosque em 1920 × 1080.

A gravação dos três ataques usa o relógio real do jogo, os quadros Full HD da App e o som do mixer. Os três encontros começam no mesmo ponto do Bosque. A primeira técnica é preparada, a IA executa os golpes e o piloto controla Lume. Cada capítulo tem seis segundos. A conversão para o vídeo de 60 fps conserva o tempo transcorrido entre imagens. [Playtest com mordida, fio e leque de seda](../midia/aranha-cadencia-1080p60.mp4)

Com o ambiente de arte e playtest instalado, rode o medidor na Mesa visível, mantendo a janela em primeiro plano. O JSON registra atualização, desenho, apresentação, intervalo e envio real de cada quadro. Os primeiros 60 entram no arquivo e ficam fora da média, para permitir comparação com a SPR-03.

```sh
.venv/bin/python -m tools.medir_cadencia_aranha --repeticoes 6 --saida cadencia-aranha.json
```

# SPR-03 · Fauna em 1080p a 60 fps

O playtest usa a App e um perfil temporário. Cada capítulo dura cinco segundos e registra uma atualização por quadro com o som do mixer. Os patrulheiros comuns começam em confrontos isolados de posição e família de ataque conhecidas. Os minichefes e guardiões usam os ensaios do jogo. A Cobra dos Berços começa com metade da vida e a cria começa na arena da Tecelã. O piloto envia comandos a Lume. A IA decide quando se mover, lançar o projétil, entrar em contato e recuar. A faixa ampliada acompanha um recorte de 960 × 540 dos mesmos quadros e conserva a velocidade. O nome de cada capítulo é uma legenda da gravação. [Câmera do jogo](../midia/fauna-1080p60.mp4) · [Ver os movimentos de perto](../midia/fauna-detalhe-1080p60.mp4)

| Início | Adversário | Ações ativas observadas | Quadros com ataque visível |
|---|---|---|---:|
| 0:00 | Morcego | rasante, rasante baixo | 23 |
| 0:05 | Aranha | mordida, salto | 11 |
| 0:10 | Vespa | leque de ferrões, mergulho, queda | 21 |
| 0:15 | Carabídeo | carga | 27 |
| 0:20 | Sombra | fenda dupla, orbe | 33 |
| 0:25 | Cobra | mordida, rasteira | 33 |
| 0:30 | Caruncho do Viveiro | carga, onda, onda dupla | 43 |
| 0:35 | Cobra dos Berços | rasteira, veneno | 15 |
| 0:40 | Cria da ninhada | fio, pique | 33 |
| 0:45 | Asa Fendida | rasante | 52 |
| 0:50 | Tecelã do Vão | fio | 13 |
| 0:55 | Casco Oco | carga | 85 |
| 1:00 | A Coruja | garra, rasante | 42 |
| 1:05 | Morcego do Galho | mergulho, queda, rasante, rasante baixo | 29 |
| 1:10 | Vespa da Fenda | ferrão, mergulho | 18 |
| 1:15 | Caçada na Ponte | bote de caça | 38 |
| 1:20 | Último Chamado | investida do coro, queda de penas | 74 |

A contagem cruza a fase ativa da IA com a visibilidade e o enquadramento da criatura. A inspeção dos recortes do filme conferiu patas, cabeça, asas, projéteis e o ponto de onde sai o efeito. Os dois MP4 têm 5.100 quadros, 17 capítulos, vídeo H.264 em 1920 × 1080 a 60 fps e áudio AAC estéreo a 44,1 kHz. Para repetir, rode `.venv/bin/python -m tools.gravar_fauna --saida work/fauna` e `.venv/bin/python -m tools.detalhar_fauna work/fauna`.

Na janela SDL nativa deste Mac, o teste marcou o fim de cada apresentação da App, com as mesmas cenas preparadas, áudio dummy e entrada por teclado programada. Cada encontro teve 60 quadros para aquecer e 240 intervalos medidos. Em 16 dos 17 trechos, a média ficou entre 59,42 e 60,03 fps. A primeira passagem da aranha teve um quadro de 1,06 s e média de 39,34 fps. Duas repetições produziram 60,00 e 60,02 fps com máximos de 15,40 e 15,77 ms de trabalho por quadro após o aquecimento. A causa do pico isolado ficou indeterminada. A cadência do vídeo é fixa e o teste em janela mede a execução ao vivo.

O clarão gerava discos de luz que se cobriam mutuamente. Desenhar apenas a borda que permanece visível preservou a máscara pixel a pixel nos raios testados. No ensaio com K, o morcego passou de 54,30 para 60,02 fps e o carabídeo de 54,54 para 60,02 fps. No trecho da Vespa da Fenda, com dois clarões, a média passou de 50,70 para 59,42 fps. O gerador de movimento reproduziu os 35 pacotes e o manifesto byte a byte.

O lançador abriu o menu e o Bosque em Full HD. A regressão passou em 532 testes e 176 subtestes. Os testes percorrem os 60 quadros das duas asas da Coruja, verificam que a máscara facial conserva os mesmos pixels e que os pés e ventres mantêm o piso. Também conferem 13 efeitos em duas direções, a ausência de desenho de efeito no aviso e o avanço da pose no tempo de preparação da técnica escolhida pelo guardião. A avaliação de legibilidade de cada ataque com jogadores continua com a equipe. [Regressão dos ciclos](../../tests/test_movimento_arte.py) · [Regressão dos efeitos](../../tests/test_efeitos_fauna.py)

# SPR-02 · Animação e resposta dos golpes em 60 fps

Na História, um piloto de teclado percorreu a abertura desde o chão, passou por Véspera, usou G para iluminar o pouso e venceu o primeiro morcego com o espinho. O primeiro quadro do lançamento aparece aos 11,28 s. O combo de três cortes começa aos 14,42 s. As quatro marcas de contato na partida coincidem com perda de vida do morcego. Os dois filmes têm 1.076 quadros decodificados, 17,93 s, 1920 × 1080 a 60 fps e áudio estéreo a 44,1 kHz. O segundo amplia um recorte móvel de 800 × 450 do primeiro, na mesma velocidade. Para gravar a rota, use `.venv/bin/python -m tools.gravar_bosque --saida work/previa`. [Partida completa](../midia/lume-combate-60fps.mp4) · [Detalhe](../midia/lume-combate-detalhe-60fps.mp4)

A medição em janela nativa no Mac, com perfil temporário, fez Lume correr, saltar e golpear no Bosque. No laço normal da App, a média de 600 intervalos entre apresentações foi de 60,01 fps e o percentil 95 foi de 18,03 ms. Em uma execução separada, sem espera entre quadros, atualizar, desenhar e apresentar levou 12,86 ms na mediana e 13,98 ms no p95. Dos 480 quadros medidos após aquecimento, 478 ficaram dentro de 16,67 ms. Na base `15253c0`, o mesmo ensaio tinha mediana de 15,16 ms, p95 de 17,68 ms e 419 quadros dentro da meta. A percepção de resposta com teclado físico e o desempenho no notebook da equipe dependem de teste local.

Também foram cronometrados 480 intervalos de apresentação após aquecimento em cada bioma. Os percursos partiram de pontos preparados na História, com releitura do teclado e desenho em janela nativa, contando apenas a tela de jogo.

| Trecho | Média | Intervalo no p95 |
|---|---:|---:|
| Bosque | 60,00 fps | 17,55 ms |
| Córrego | 59,99 fps | 17,82 ms |
| Taquaral | 60,00 fps | 18,49 ms |
| Gruta | 59,99 fps | 17,71 ms |

O lançador do macOS abriu menu e Bosque em Full HD com perfil temporário. A regressão local passou em 514 testes e 176 subtestes. A verificação das pinturas compara todos os pixels da composição HD com as operações de referência. Os testes de Lume conferem o instante do comando, os apoios, as âncoras e as silhuetas de corte e estocada. [Testes do personagem](../../tests/test_lume_ilustrado.py) · [Composição em Full HD](../../tests/test_pinturas_biomas.py)

# S41 · Lume no traço do elenco

O piloto da História saiu da abertura, passou por Véspera, lançou a fagulha, atravessou o vão e venceu o primeiro morcego com o espinho. A captura contém 532 quadros a 30 fps, 1920 × 1080 e áudio do mixer da App. A imagem da dupla vem do quadro 324. [Vídeo](../midia/lume-no-bosque.mp4) · [Lume e Véspera](../midia/lume-com-vespera.png)

Nos quatro percursos preparados de AMB-02, as 480 amostras de posição, câmera, vida e estado de cada bioma coincidiram com a gravação da base 6dbc8ad. A regressão passou em 510 testes e 176 subtestes. O lançador abriu menu e Bosque em Full HD. Os testes da arte percorrem as poses nas duas direções e verificam a luz no pigmento âmbar, os apoios na corrida e o gesto na janela do golpe. A comparação com jogadores continua na fila de S41. [Regressão de Lume](../../tests/test_lume_ilustrado.py)

# AMB-02 · Resposta à passagem e à fagulha

O playtest da História parte de quatro pontos preparados e exercita duas passagens em sentidos opostos ou um lançamento real com G. O filme decodificado contém 1.920 quadros, 32 segundos, 1920 × 1080 a 60 fps e áudio estéreo a 44,1 kHz. O comparativo tem 840 quadros e 14 segundos. Ele usa o mesmo jogo e a mesma iluminação geral nas duas colunas. O controle desliga apenas a resposta à passagem e o reflexo no material. O recorte da gota foi ampliado igualmente nas duas colunas. [Playtest com som](../midia/reacao-ao-lume-em-jogo.mp4) · [Ver a diferença lado a lado](../midia/reacao-ao-lume-detalhes.mp4)

Em cada bioma, os dois percursos coincidiram em posição de Lume, câmera, vida e estado de jogo nos 480 quadros. O quadro de repouso 35 coincidiu pixel a pixel nas saídas diretas da App. Durante a movimentação e os lançamentos houve diferença visível na região de cada material. Os testes exercitam aproximação pelos dois lados, distância, repouso, cadência de atualização, trajetória e extinção da fagulha, limites das margens e mudança de nível do canal. A regressão passou em 507 testes e 176 subtestes. O lançador do macOS abriu menu e Bosque em 1920 × 1080. [Testes das reações](../../tests/test_reacao_ao_lume.py) · [Reproduzir as gravações](../arte/PINTURAS_DOS_BIOMAS.md)

# AMB-01 · Movimento nos quatro cenários

O piloto repetiu os pontos iniciais e os comandos do playtest de `0df105a`. Cada capítulo mostra oito segundos de jogo a 1920 × 1080 e 60 fps, com áudio estéreo do mixer. Outra gravação usa quatro recortes físicos 1:1 do mesmo compositor, por seis segundos, com a câmera parada. Ela mostra a flexão das frondes, os colmos e folhas ao vento, a segunda queda do Córrego e as gotas chegando ao espelho d’água da Gruta. [Playtest](../midia/cenarios-vivos-em-jogo.mp4) · [Quatro recortes](../midia/cenarios-vivos-em-detalhe.mp4)

Nos quatro trajetos completos, a posição de Lume, a câmera, a vida e o estado da partida coincidiram quadro a quadro com o playtest anterior. Os testes locais repetem a mesma pose, deslocam a câmera e verificam o fundo estático entre quadros. Os dois atlas também foram regenerados dos panoramas e conferidos byte a byte. A regressão final passou em 500 testes e 176 subtestes. O lançador do macOS abriu o menu e o Bosque em Full HD. [Regressão das animações](../../tests/test_cenarios_vivos.py) · [Gerador dos atlas](../../tools/animar_folhagem.py)

No ensaio de desenho com SDL dummy neste Mac, foram medidos 214 quadros por bioma após o aquecimento. No Taquaral, o percentil 95 caiu de 18,94 ms com o protótipo em JPEG para 10,83 ms com as poses indexadas. Essa medição cobre o desenho local. A avaliação visual da intensidade do vento e da água continua com a equipe.

# Quatro pinturas em movimento · 26/11

Foram gravados 480 quadros por bioma com o desenho, a entrada e o áudio da App. Os capítulos do MP4 começam aos 0, 8, 16 e 24 segundos. A decodificação confirmou 1.920 quadros, duração de 32 segundos, 1920 × 1080 a 60 fps e áudio estéreo a 44,1 kHz. No quadro 165 de cada capítulo, a posição de câmera e de Lume coincide com a versão anterior. Nos quatro trajetos completos também coincidiram posição, vida e estado de jogo em todos os quadros. Os inícios foram preparados separadamente para avaliar as pinturas laterais. [Filme](../midia/quatro-pinturas-em-jogo.mp4) · [Recortes do mesmo quadro em escala 1:1](../midia/quatro-pinturas-antes-e-depois.png)

As oito imagens foram reproduzidas byte a byte a partir dos quatro mestres. O lançador do macOS abriu o menu e o Bosque em Full HD. A suíte passou em 495 testes e 176 subtestes. Os quatro testes novos conferem a resolução física dos arquivos, os pixels usados pela câmera e o caminho da névoa na renderização. [Mestres e reprodução](../arte/PINTURAS_DOS_BIOMAS.md) · [Testes dos biomas](../../tests/test_pinturas_biomas.py)

# Renderização Full HD · prévia de 26/11

Na tela Retina do Mac, o SDL mediu 960 × 540 pontos de janela, 1920 × 1080 pixels físicos e 1920 × 1080 pixels na saída do renderizador. No menu, os 2.073.600 pixels RGB lidos da apresentação coincidiram com o quadro da aplicação. O mapa, as fontes, o HUD e a pintura dos apoios têm testes de rasterização. A câmera e a simulação conservam as coordenadas da campanha. [Janela e entrada](../../src/janela_hd.py) · [Superfícies e desenho](../../src/pygame_hd.py)

A regressão completa passou em 491 testes e 176 subtestes. O playtest automatizado percorreu a abertura do Bosque, lançou para os dois lados e venceu o primeiro morcego. Os 30 ensaios preparados do Campo de testes também tiveram a tela desenhada em 1920 × 1080. Na revisão 206a09b, as quatro pinturas distantes herdadas mediam 836 × 470 ou 836 × 471. Naquela revisão, o detalhe dos arquivos de origem limitava a nitidez desses fundos. [Vídeo com som](../midia/bosque-em-jogo.mp4) · [Comparação dos detalhes](../midia/bosque-detalhe-1080p.png)

# Nitidez do Bosque e voo da fagulha · prévia de 26/11

A gravação usa os comandos da App pela História. O piloto parte do começo do Bosque, lança da borda de Véspera, cruza até o poleiro, vence o primeiro morcego e lança de volta. Foram 1.231 quadros a 60 fps com áudio estéreo do mixer do jogo. O tiro para a direita passou de 23 para 15 atualizações até o pouso e consumiu 26 de brilho nas duas versões. O morcego caiu no quadro 1.009 nas duas gravações. [Vídeo da partida](../midia/bosque-em-jogo.mp4) · [Comparar o disparo e o pouso nas duas versões](../midia/fagulha-antes-e-depois.mp4)

A suíte completa passou em 479 testes e 176 subtestes. O lançador do macOS abriu menu e Bosque. As regressões cobrem voo em ambos os sentidos, colisão com paredes, área iluminada durante o voo, contraste da pintura, câmera vertical, som localizado de contato e alcance das duas marcas opcionais de todas as posições horizontais de partida. [Testes da trajetória](../../tests/test_voo_fagulha.py) · [Testes da pintura e do rastro](../../tests/test_arte_fagulha.py)

# Verificação do acabamento visual

O playtest em SDL Cocoa, 960 × 540, saiu do menu, pousou no primeiro
galho, abriu o diário, ativou o clarão e girou o carretel. No Campo de
testes, venceu a Asa Fendida em mudo. Posição, vida, brilho e progresso
coincidiram com os da execução de referência. O vídeo, as capturas e o
JSON ficam em `playtest-visual-integrado` ao lado da cópia de trabalho.

A suíte completa registrou 426 testes e 176 subcasos aprovados.
Reproduziu as mesmas três falhas do exportador já presentes na base.

# Verificação da cópia de usabilidade sobre a S40

As seis regressões em `tests/test_usabilidade_s40.py` cobrem a dica que
expirava sem prática, o primeiro apoio no escuro, a previsão de custo
do clarão, os avisos da Asa Fendida em mudo, a instrução de acesso
vertical e a água após a restauração do Córrego e a recarga.

No Mac ARM, SDL Cocoa abriu a janela de 960 × 540 e inicializou o
mixer. O piloto da App venceu a Asa Fendida em mudo e percorreu a
História pelas quatro raízes até recarregar o pós-jogo. Um save escrito
pela S40 original foi reaberto com os mesmos 78 de brilho e a lição
pendente voltou a aparecer. Foram inspecionados mapa e aviso de
custo em escala de texto de 125%, com alto contraste.

As capturas e o log da suíte estão na pasta `evidencias` ao lado
desta cópia. A suíte completa registrou 425 testes e 176 subcasos
aprovados. As três falhas já presentes na S40 são casos do exportador
que montam um `ENTREGA.json` inválido. Ritmo, leitura na primeira
visita e aprovação de arte e combate dependem de avaliação humana.

A assinatura estrita de replay nesta cópia é
`4ca03da2fc8af30e4a66b0c2f7cabf9d41dd4c67c2e95d0d44ca9c0f144f8bad`.
Replays da assinatura anterior continuam vinculados à S40 original.

# Verificação dos controles S40

[S40.md](S40.md) registra a navegação pela App, as opções em 960×540,
a campanha e a retomada de perfis S39. Barras, alcance mecânico e
custo do clarão seguem iguais. Controle físico e Windows precisam
de uma sessão nos respectivos aparelhos.

# Verificação das revisitas S39

[S39.md](S39.md) mostra o Bosque e o Córrego antes e depois
da água, os postos de Tila e Bento, a descida, a subida e a
migração de saves S38 com e sem resgates.

# Verificação do combate e consumíveis S38

[S38.md](S38.md) reúne a esquiva, a brecha, as trajetórias de veneno,
a diferença entre as armas e o uso dos itens. Há medidas do duelo
nas duas versões e verificação de dois saves do S37.

# Verificação da Câmara da Escuta S37

[S37.md](S37.md) registra a descida, os apoios, a passarela, as pisadas
e a volta após morrer. Inclui a campanha completa e a continuação de
dois saves gravados pela versão S36.

# Verificação da continuidade da História S36

[S36.md](S36.md) reúne o teste de falha de gravação da vitória, a
volta ao marco com brilho zerado, a morte, a troca de dificuldade
e a recarga de um save produzido no S35.

# Verificação do Nicho dos Berços S35

[S35.md](S35.md) reúne a abertura da tranca, a ida e volta pelo piso,
os disparos da Cobra, a recompensa única, a luz e a recarga.

# Verificação do Último Chamado S34

[S34.md](S34.md) reúne o contato e a esquiva nas faixas, os quatro
totais de aliados, a morte e a recarga, o mapa e as capturas em mudo.

# Verificação dos trabalhos no Jardim S33

[S33.md](S33.md) reúne o teste das escolhas e seus recibos, os três
postos do Jardim, a travessia de ida e volta, a recarga e a morte.

# Verificação das margens e da ninhada S32

[S32.md](S32.md) documenta a ordem livre das pistas, o reencontro,
a comparação do combate, a evacuação das crias em cada tentativa,
o percurso pela História e as cenas em 960×540.

# Verificação da campanha S31

[S31.md](S31.md) documenta as quatro regiões da História percorridas
do menu até o pós-jogo, os desfechos condicionais, a reprise do sino,
as capturas e a retomada do save.

# Verificação da Galeria das Sementes S30

[S30.md](S30.md) reúne percurso, escolha de ataques, reparo, mapa,
save anterior e evidências a 960×540.

# Verificação do beiral S29

[S29.md](S29.md) registra a leitura das sementes, o percurso com
Espaço, o pavio persistente, a rota principal e as capturas em 960×540.

# Verificação da fauna S28

[S28.md](S28.md) registra o ciclo de caça, o desvio pelo alto, os avisos
corporais e a retomada da rotina depois de morrer ou recarregar.

# Verificação do pedido de Fio S27

[S27.md](S27.md) demonstra o percurso pela App, a ordem alternativa,
o rastreio, a recompensa única e o retorno à passarela após recarga.

# Verificação da comporta S26

[S26.md](S26.md) registra o percurso pelo Estaleiro, a colisão durante a
subida da lâmina, a pausa, a abertura persistente e as três capturas.

# Verificação das patrulhas S25

[S25.md](S25.md) registra a chegada à Vigília, o revezamento dos guardas,
os avisos sob o clarão e a retomada após a morte.

# Verificação do casulo S24

[S24.md](S24.md) registra a chegada ao Poço da Seiva pela História, o
rebote, o uso do pavio, a retomada após morte e as capturas em 960×540.

# Verificação da escuta S23

[S23.md](S23.md) registra a descida e a coleta pela App, a busca por um
pouso, obstáculos, retorno ao marco e as capturas em 960×540.

# Verificação do tutorial S22

[S22.md](S22.md) registra as lições no início da História, a confirmação de
ações pela App, a consulta de controles e as capturas em 960×540.

# Verificação da veneziana S21

[S21.md](S21.md) registra cinco ciclos, a saída com janela fechada, a retomada
após morte, a entrega a Véspera e as capturas da janela aberta e fechada.

# Verificação do atalho do S20

[S20.md](S20.md) registra o percurso aos dois andares, o recarregamento no
marco do poço, o retorno após morte e as capturas em 960×540.

# Verificação do ciclo S15–S19

[S19.md](S19.md) registra os cenários de jogo com E e K, a travessia de volta
no Jardim após carregar, a saturação dos canais de áudio, as armas medidas e
a regressão integrada da campanha. As verificações deste ciclo foram locais,
com perfis descartáveis e sem participação manual de Thierry.

# Verificação da escolha de Tila no S14

[S14.md](S14.md) registra as verificações de narrativa, escolha, save e
recompensa única. Os roteiros humanos abaixo ficam como referência histórica.
Thierry dispensou sua participação e pediu continuidade dos sprints.

# Verificação de repetição dos ensaios S13

Veja [S13.md](S13.md) para os casos de repetição pela pausa e de retorno à
lista após a morte. O roteiro da Vigília abaixo usa os atalhos desta versão.

# Verificação de fluidez do mapa S12

Veja [S12.md](S12.md) para a medição de zoom e arrasto, a comparação pixel a
pixel e o roteiro para verificar o comportamento no notebook de Thierry.

# Verificação da revisão acadêmica S11

Abra [S11.md](S11.md) e compare os temas no Campo de testes. Testes e hashes
estão em qa-S11.json e audio-S11.json. A validação técnica do áudio cobre
transições, carregamento, retomada e loop. A verificação humana cobre
preferência, conforto e audibilidade dos sinais na música.

# Validação e roteiro humano

## R10.5 — Asa Fendida na parte alta da arena

O aviso da primeira fase usava o chão como referência. Na segunda,
a altura só subia quando os pés coincidiam com um patamar. A busca
agora acompanha a altura e o aviso fixa a linha de voo com o patamar
ou a posição de Lume no ar. Na regressão, os quatro apoios podem ser
atingidos nas duas fases. Em um alvo no ar, sair da altura anunciada
evita o contato. A colisão na raiz mantém a janela de 3,8 s, que cai
para 2,1 s depois do primeiro crítico.

- Antes da correção, `./qa.sh tests/test_feedback_chefes.py --tb=short`
  reproduziu uma falha pela App e seis falhas em subcasos.
- Depois, o arquivo passou com 6 testes e 15 subcasos em 0,48 s.
  A seleção com chefes, campanha, morte/retorno, compatibilidade de save
  e replay passou com 30 testes e 20 subcasos em 10,80 s.
- `run_qa.py --repo . --out /tmp/miopia-s10.rc3lGJ/r105-suite --timeout 180`
  passou com 265 testes e 176 subcasos em 87,70 s. A base tinha 262 testes
  e 166 subcasos em 88,61 s. Vídeo e áudio em SDL dummy e perfil temporário.
- No ensaio da Asa Fendida pela App, Lume chegou ao patamar superior por
  eventos reais de teclado. Na primeira fase, com os pés em y=322, a
  guardiã anunciou e percorreu a linha y=291. A vida caiu de 81 para 62.
  Capturas de 960×540 inspecionadas em `work/studio/R10.5/`.

Para revisar jogando, abra **Campo de testes → Asa Fendida**. Suba pelo
patamar da entrada até o patamar seguinte, observe a linha de voo e
mude de altura quando ela avisar. Perto da raiz riscada, atraia a
investida e confira a abertura para J. A leitura, a cadência e a
dificuldade aguardam o parecer de Thierry.

## R10.4 — besouro e abrigo inicial

**Aceite técnico.** O carabídeo anuncia o salto, trava o alvo e acerta Lume
acima se ele permanecer ao alcance. Sólidos bloqueiam o arco e sair da
trajetória evita o dano. Na abertura da História, E junto à cama usa a
reserva quando Lume precisa. E perto de Mimo abre a conversa.

O besouro usava carga, ondas ou o arco curto, que deixavam alvos mais altos
fora de alcance. O salto alto reaproveita o aviso da quinta família e usa
o mesmo arco para validar o espaço e para mover a criatura. Vale para a
IA de patrulha, inclusive o Caruncho, e para o carabídeo do Jardim. A cama
ocupava parte da mesma faixa de Mimo. Seu eixo no Bosque passou de 114
para 70, com Mimo em 163. IDs, campos do save e regras da reserva foram
preservados. A assinatura de replay estrito mudou com os fontes.

### Verificação no Fedora

- Suíte antes da alteração com 256 testes e 166 subcasos em 91,26 s.
- `./qa.sh tests/test_r10_4.py --tb=short` reproduziu seis falhas antes
  da correção. A regressão focada depois da mudança passou com 43 testes
  e 41 subcasos em 19,32 s. Incluiu campanha, combos, geometria de ataque,
  retorno, save antigo, finitude da reserva e replays recém-gravados.
- `./qa.sh --tb=short` passou com 262 testes e 166 subcasos em 91,72 s.
  O SDL dummy emitiu 62 avisos de renderer.
- A App foi aberta pelo menu com eventos pygame, SDL dummy e
  `MIOPIA_DADOS` temporário. Foram inspecionadas capturas de 960×540 em
  `work/studio/R10.4/`. No ensaio de pulo entre paredes, Lume foi
  posicionado na grade real do ramal do Bosque para isolar o ataque.
  Houve aviso no quadro 8 e impacto no quadro 55, com vida de 100 para 81.

Para a revisão humana, comece uma História e confira o aviso de E junto
à cama. Vá à direita e confira a troca para “Ouvir Mimo”. No Campo de
testes, aproxime-se da Sentinela do Taquaral e experimente saltar sobre
ela e sair da mira após o aviso. Clareza do aviso e cadência dependem
de Thierry.

## R10.2 — combate na Clareira da Vigília

**Estado em 16/11/2026.** Preparação técnica concluída. O aceite precisa
de duas tentativas de Thierry antes de decidir valores de J/L/Ctrl e retorno
de brilho. R10.1, R10.3, C05 e A02 mantêm seus próprios pareceres.

### Roteiro para Thierry

1. Em **Ajustes**, use dificuldade **Normal** e mantenha música e efeitos
   iguais nas duas tentativas. Abra **Campo de testes → Clareira da Vigília**.
   **D + Espaço** no começo atravessa a abertura do piso.
2. Na primeira tentativa, alterne **J** e **L**. Na segunda, volte à mesma
   cena e combine os golpes com **Ctrl**. Use movimento e esquiva nas duas.
   Para comparar o custo desses golpes, deixe K e o bálsamo de fora.
3. A partir da entrada, cronometre até derrotar os três guardas ou até a
   primeira morte. Registre os guardas vencidos se encerrar antes. Anote
   o primeiro aviso visual ou sonoro que percebeu e a reação que tentou.
   Se for mais fácil, grave a tela para conferir quedas e recuperações das barras.
4. Entre as tentativas, use **Repetir o ensaio** na tela de morte. Com Lume
   vivo, pressione **Esc → Repetir o ensaio** e confirme. **R** na pausa abre
   a mesma confirmação. A nova tentativa repõe os guardas e os recursos.
5. Registre dano recebido e vida usada pelas habilidades em campos distintos.
   Para o brilho, some as quedas causadas pelos golpes e anote as recuperações
   quando identificáveis. O saldo final também é útil. Marque como estimado
   qualquer valor de que tenha apenas uma leitura aproximada.

| Tentativa | Primeiro aviso (visual/sonoro, origem e reação) | Tempo e resultado | Dano dos guardas | Brilho gasto/recuperado/final | Vida usada por falta de brilho |
|---|---|---|---|---|---|
| J/L | Pendente | Pendente | Pendente | Pendente | Pendente |
| Ctrl+J/L | Pendente | Pendente | Pendente | Pendente | Pendente |

### Evidência técnica no Fedora

As duas sequências automatizadas entraram pelo menu real, dificuldade Normal,
por eventos pygame. A entrada segurou D por 34 quadros e Espaço pelos primeiros
24. A partir do quadro 34, alternou J/L a cada 21 quadros com passo solicitado de
1/60 s. A segunda sequência acrescentou Ctrl a cada toque. O limite foi 480
quadros, com parada antecipada em morte ou vitória sobre os três guardas.
A primeira emissão foi `aviso_morcego_1` aos 0,133 s do relógio da App nas duas
sequências. A captura mostra Lume, o morcego e a mira no quadro da emissão.

| Entradas | Tempo da App (tempo da Jornada) | Resultado | Dano dos guardas | Brilho gasto | Brilho recuperado por acerto/abate | Vida usada por falta de brilho |
|---|---|---|---:|---:|---:|---:|
| J/L | 8,000 s (7,667 s) | Limite, 5 de vida e nenhum guarda abatido | 95 | 0 | 0 / 0 | 0 |
| Ctrl+J/L | 6,233 s (5,933 s) | Morte com um guarda abatido | 74,4 | 101,4 | 1,8375 / 8 | 28,6 |

O gasto é acumulado e pode superar a barra inicial quando há recuperação no
percurso. Os tempos são da simulação e incluem as diferenças causadas pelas
pausas de impacto. São percursos curtos de entradas fixas. A percepção dos
avisos e a decisão de balanceamento seguem pendentes de teste humano.

Comandos executados com CPython 3.14.10, pygame-ce 2.5.8 e, para a suíte,
pytest 9.2.0 instalado em ambiente temporário. Todos os ensaios usaram SDL
dummy, perfil temporário e, na sonda da Vigília, SQLite em memória.

- `python -B .agents/skills/pygame-autonomous-studio-pro/scripts/run_qa.py --repo . --out /tmp/miopia-s10.rc3lGJ/suite --timeout 180` passou com 256 testes e 166 subcasos em 89,47 s, com 60 avisos de renderer do SDL dummy.
- `./qa.sh tests/test_s08.py tests/test_s10.py tests/test_campanha.py` passou com 45 testes em 11,78 s, com 24 avisos do mesmo renderer. Inclui campanha, migração de save, morte/retorno, combos, coordenação da patrulha e mapa/avisos S10.
- `python -B -m unittest discover -s .agents/skills/pygame-autonomous-studio-pro/tests -v` passou com 9 testes. O auditor AST da Pro retornou zero candidatos nas heurísticas verificadas.
- `./Miopia --smoke` abriu menu e Bosque com o runtime incluído. O capturador Pro gerou menu e Vigília, e a medição abaixo gerou os quadros de aviso e desfecho inspecionados em 960×540.
- `PYTHONPATH=. python -B work/studio/R10.2/medir_vigilia.py` reproduziu os resultados e conferiu a reabertura com Lume e guardas restaurados. O roteiro automatizado usa o menu, teclado virtual e os métodos reais do jogo.

Script, resumos, eventos por quadro, capturas e log do executor ficam
localmente em `work/studio/R10.2/`. Os arquivos desta preparação de cartão
são PLANO.md, ESTADO_ATUAL.md, HISTORICO.md e VALIDACAO.md. A verificação
compara `src/`, mídia, runtime, skills, testes e ZIP com a extração original.

## Entrega S10

256 testes/166 subcasos na fonte, incluindo 16 testes novos de avisos/mapa/
grade. Nove testes dos helpers e M nos 26 ensaios. Extração/runtime e hashes
registrados no ENTREGA.json da entrega; os resultados locais estão em
qa-S10.json. Somente perfis temporários e SDL dummy.

1. Campo de testes → Clareira da Vigília: leia a quinta linha, que explica
   acender a clareira. O painel deve caber no canto e evitar Lume.
2. Espere o aviso desaparecer e abra M: cabeçalho identifica o ensaio e a
   pista continua completa. Na História, M continua com sua missão normal.
3. Compare o tutorial antes da primeira grade e S+Espaço para descer. Suba
   pelos galhos; câmera e física não foram rebalanceadas.

Capturas s10_*.png inspecionadas em 960×540. Qualidade da leitura, tempo e
conforto da câmera continuam para avaliação de Thierry. Sem novo aceite de
combate, arte, música ou direitos. Replays S09 não foram invalidados.

## Integração de ferramentas Q10.0

Base atual confirmada: 238 testes. Após integrar a Pro e acrescentar regressões
dos exportadores: 240 testes e 166 subcasos passaram pelo executor novo.
Os 9 testes dos helpers também passaram separadamente. Detalhes e comandos
em Q10.0-studio.md e STUDIO_VALIDACAO.json. A build jogável S09 permanece
inalterada, com seu relatório histórico de 238 testes. Pacotes não foram
regerados neste cartão. Avaliações humanas continuam pendentes.

## Entrega atual S09

238 testes e 166 subcasos na fonte; 26 ensaios mantidos. Relatório em S09.md
e qa-S09.json. `./qa.sh` roda toda a suíte com perfil descartável e SDL dummy,
incluindo `tests/auto_qa`. Instale requirements-dev.txt para desenvolver.
Não escrever no perfil pessoal. Infinito retirado; saves de História antigos
e recordes legados preservados. Replays estritos precisam ser novos (S09).
O resultado da extração com runtime e hashes consta de ENTREGA.json da equipe.

Roteiro de revisão S09:

1. Nova História: tutorial durante a partida, no canto; sem objetivo em faixa
   inferior. Aproxime Lume do canto direito: o cartão deve mudar para a esquerda.
2. M abre mapa: missão centralizada no alto; terreno conhecido abaixo. Feche
   com M e confirme que a partida não ganha uma instrução contínua.
3. Raízes do Bosque/Córrego: aproxime da grade. Folhas e sinais apontam para
   baixo e a câmera mostra mais espaço inferior. Desça e retorne pelos galhos.
   A sala distante não deve aparecer no mapa só por mudar a câmera.
4. Continue um save anterior, morra e retorne. Mobs vivos voltam inteiros;
   derrotados continuam derrotados. A História termina sem iniciar outra volta.

Capturas s09_*.png inspecionadas em 960×540. Bots: 3.000 quadros estáveis,
3 × 1.100 de controles simultâneos, colisão de um pixel, dt até 0,15 s,
cinco ciclos de morte/reinício/troca de bioma. Não medem sensação, dificuldade,
audição ou FPS real. Nenhum desses aceites humanos foi marcado como aprovado.


## Histórico da entrega S08

213 testes da fonte, incluindo 28 novos em test_s08; 26 ensaios abertos e
desenhados pela App. A extração final passa novamente pela suíte, launcher e
replay estrito S08. ENTREGA.json registra o resultado efetivo/hash do pacote.
Todos os perfis de teste são temporários; o perfil real não é escrito.

Testes antigos que esperavam dreno passivo, dano na barra de luz, ausência de
L/Ctrl ou oclusão por paredes foram atualizados pelos pedidos explícitos desta
rodada. Asserções de morte continuam usando vida, inclusive queda, sacrifício,
Game Over e retorno ao checkpoint. O piloto da campanha passa a usar bálsamos
pela vida e as reservas finitas dos abrigos de cada bioma; não recebe cura falsa.

Roteiro curto:

1. Nova História: ande, salte, atravesse o primeiro trecho. Dicas devem aparecer
   durante a partida; não há botão obrigatório para abrir tutorial. Veja se o
   aviso chega antes do obstáculo e se dá tempo de ler. Itens novos têm dicas.
2. K alcança 520 px e passa por paredes/plataformas. Sem K/Ctrl, brilho deve
   permanecer estável. Zere brilho: halo apaga, Lume vive. K agora usa vida;
   usar a última vida mata e a tela explica o sacrifício.
3. Campo de testes → Combos da colônia: J/J/J, J/L/J, K/L e Ctrl+J/L. Compare
   animação, alcance, custo e um acerto por alvo/arco. Acertos devolvem brilho;
   sequência cresce até 8×, dano/queda zera. Abates comuns +3 vida/+8 brilho.
4. Clareira da Vigília: três guardas, flancos e cobertura. Observe avisos
   escalonados. Depois de vencer, E no núcleo e E na tocha. Q/F usa o globo
   em outro local. A região da tocha fica nítida; K nela não cega os mobs.
5. Globos e tochas abre o resultado do mini-chefe no berçário inferior. Coloque
   um globo, morra, volte e confira a luz. Na História, saia/carregue e confira
   novamente. A reserva não depende de inimigos continuarem derrotados.
6. Raízes do Córrego: compare as novas faces verticais com s08_corrego.png e
   s08_corrego_clarao.png. A luz não deve mais recortar as paredes em blocos.
7. M: +/− ou roda amplia; arrasto/WASD move; C centraliza; direito marca/remove;
   V muda tipo. A navegação não revela terreno. Confira a consulta do Corte
   quando Lume está na superfície. Marcações persistem e ensaios não gravam
   na campanha. Vitória/Jardim concluídos aparecem com objetivos coerentes.
8. Machuque/desloque um mob e morra: vivo deve voltar inteiro ao ponto inicial;
   derrotado permanece derrotado. Repita perdendo a última fagulha.

Capturas conferidas em 960×540: s08_tutorial, s08_corrego, s08_corrego_clarao,
s08_mapa, s08_mapa_geral, s08_clareira, s08_globo e s08_golpe_luz (capturas/).
Não se presume aprovação humana de dificuldade, arte, didática ou músicas.

Desempenho local, sem testes simultâneos: desempenho-S08-cenas.json e
desempenho-S08-mapa.json. Jardim: simulação mediana 0,549 ms, desenho 2,473 ms;
clareira: 0,489/2,851 ms. Mesmo mapa parcial: redesenho mediano 18,304 ms;
cache 0,077 ms. No mapa completo, cache mediano 0,506 ms. SDL dummy não mede
FPS real nem latência do monitor/áudio; comparar no notebook antes de aprovar.

## Histórico da entrega S07

185 testes na suíte completa da fonte, incluindo os 14 novos de test_s07;
23 ensaios abertos e desenhados pela App com perfil temporário. As alterações
posteriores de apresentação/fixtures também passam pela verificação específica
e pela suíte completa dentro do pacote final. ENTREGA.json registra o resultado
efetivo, hash e quantidade de testes da instalação conferida.

Capturas de 960×540: capturas/s07_resgate.png, s07_jardim.png,
s07_ultimo_chamado.png, s07_retorno.png e s07_final.png. Conferidas visualmente:
escolhas e textos cabem na janela e os dois botões finais continuam acessíveis.
Perfil real não é usado. Replays estritos anteriores são incompatíveis com as
regras S07; um replay novo deve ser gravado e verificado pela CLI da extração.

Medição local: desempenho-S07.json, 180 quadros/cena após 20 de aquecimento,
SDL dummy, sem testes simultâneos. No Jardim, mediana da simulação 1,529 ms e
desenho 10,226 ms; p95 do desenho 17,012 ms. No retorno, desenho mediano
11,234 ms e máximo 24,189 ms. Não equivalem a FPS real, tempo total de quadro
ou garantia para o notebook; o monitor, áudio e outros processos não estão
cobertos. Criaturas novas distantes dormem; projéteis ativos continuam.

Roteiro humano S07:

1. Resgate no berçário: E conversa; escolha trilha ou mantimento. Esc deve
   adiar, sem escolher. Na História, volte ao Bosque e confira a consequência.
2. Jardim do Último Sinal: suba à copa pelo apoio antes da raiz alta, pegue
   orvalho e mova o contrapeso a leste. Afaste o vigia das sementes. S+Espaço
   na grade da estufa desce às calhas; no vão baixo, agache/deslize à esquerda.
   Solte o tampão, desça e plante. Anote tempo, primeira confusão e retornos.
   Lente e carta são opcionais; os cipós do fundo retornam mesmo sem concluir.
3. Último chamado: recolha uma gota com E e use K junto ao ninho marcado.
   Atravesse a arena para o próximo; pule o rasante. Diga se ouviu e entendeu
   a troca de fase. A sequência pode ser terminada sem resgatados.
4. Floresta reacesa: compare as luzes das trilhas e o mapa por visão; observe
   se perdeu definição demais ou se algo foi revelado sem ver.
5. Escuta dos ataques: J troca família, K espécie, E reproduz. Depois compare
   com Patrulha em dupla. Anote nomes que se confundem, irritação e volume.

Na campanha, restaurar raiz não deve abrir pergunta. C abre o caderno por
escolha e as setas revisitam raízes anteriores. Depois da vitória, escolha
Explorar a floresta, saia e continue o save. Resgates, trabalhos, recompensas
e Jardim devem persistir. Ainda não estão aprovados o tempo de 10–15 min,
ritmo/justiça da Coruja, direção de arte, música ou clareza geral da história.

## Executar sem tocar no perfil real

Na raiz com pygame-ce instalado:

```sh
MIOPIA_DADOS=/tmp/miopia-teste-equipe SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python -B -m unittest discover -s tests -v
```

Use uma pasta temporária nova por sessão e não publique dados do jogador.
Para testar normalmente, execute `python -m src.main` ou o launcher Linux.

## Regressores essenciais

- `test_s03_feedback`: M/F10/R, descoberta e save antigo, queda com custo e
  morte por energia insuficiente, pavio/resina, dano por arco/crítico, avanço.
- `test_campanha`: quatro biomas por comandos normais, incluindo arenas.
- `test_narrativa`: pedidos, entregas, presentes e persistência.
- `test_s02_aranha` e `test_s01_replay`: regras locais determinísticas e replay.
- `test_feedback_mapa_luz`: renderização da superfície e câmera subterrânea.
- `test_corte_vertical` e `test_feedback_s02`: ida, recompensa e volta física.

Testes antigos que exigiam preto absoluto, M para mute, morte imediata por
qualquer queda e ausência de dano comum nos chefes foram atualizados devido
às novas decisões explícitas do jogador. Os novos testes mantêm a morte por
energia esgotada e a vantagem do crítico. Não remover testes para esconder
regressões. Resultados do pacote ficam em `ENTREGA.json` da exportação.

## Sessão humana curta

1. Abra nova História ou continue um save antigo. M abre mapa e M fecha.
   Vá e volte. Só as células percorridas devem aparecer; o terreno distante
   e o marcador exato de um item não descoberto devem continuar ocultos.
2. Compare floresta borrada com a nitidez perto de Lume. K deve esclarecer a
   região de 340 px (ajuste S04). Use pavio antes de K para comparar duração e resina para custo.
3. Converse com Nira ou Casca. Em M, R acompanha o pedido. Recompensa não
   pode duplicar após salvar e carregar. Volte ao rastreio principal.
4. Caia com luz cheia. Volte à borda com menos luz. Caia com 20: deve haver
   morte/retorno ao marco. Tente encontrar uma borda que registre posição ruim.
5. Campo de testes → Asa Fendida/Tecelã: compare dano comum e fraqueza.
   Cada arco deve acertar uma vez; o crítico deve retirar uma parte grande da
   barra. Avalie velocidade e se os avisos continuam justos.
6. Direção + Shift + J no mesmo toque deve executar avanço custando 8 de luz.
   Compare com J/J/J e S+J no ar. Não é uma segunda barra de recurso.
7. Ouça um aviso de cada chefe, sua música e o retorno ao ambiente depois
   da vitória. Julgue volumes em fone e caixas. Audição humana está pendente.

Registre trecho, controle, esperado, observado e aprovar/ajustar. Teste técnico
nunca substitui a avaliação de dificuldade, narrativa, música ou composição.


## Rodada S04

- test_s04_missoes percorre a marca no túnel, a encomenda física e seleção na App.
- test_s04_ferramentas verifica carapaça, pólen, gasto e fraqueza à luz.
- test_s04_visao_taticas verifica teto oculto, ausência de silhueta fora da luz,
  migração, vinte sequências, alvo comprometido, colisão de flancos e cinco famílias.
- Campanha e Infinito continuam exercitados por comandos normais.

Para jogar: Campo de testes → Patrulha em dupla. Q/F escolhe/usa ferramenta.
Na História, Mimo pede o pacote na varanda acima de Nira. Depois de recolher,
volte ao abrigo. No mapa, direita abre pedidos; cima/baixo escolhe e Enter segue.
No Córrego, examine a marca de Casca antes do túnel. Para avaliar a cobra,
ela aparece após a comporta, na margem das raízes inferiores.
O Duelo da aranha mantém o comportamento de referência e seu replay.

Pedir parecer sobre: legibilidade do foco, descoberta sem andares indevidos,
combos, combate em dupla, utilidade das ferramentas, aparência/silvo da cobra
e engasgos no equipamento real. O S04 não fecha automaticamente esses aceites.

## Rodada S05

Suíte atual: 161 testes, incluindo a campanha completa e o Infinito.
test_s05_guardioes cobre mira comprometida, passagem de lado, salto contra
apoios, fuga da queda, ondas, fase II, famílias da Coruja, expiração, crítico
único e recomposição após morte/save. test_s05_comandos cobre fila sem pular
animação, interrupção por dano, armas, custo e menu com rolagem/clique.

Campo de testes → Casco Oco, A Coruja e Oficina dos Espinhos abre os novos
ensaios. Na oficina, V troca arma somente fora do golpe. E no abrigo restaura
luz e alvos. Testes confirmam que a campanha não recebe a arma experimental.
Os 16 ensaios também são abertos e desenhados pela App.

Avaliação humana pendente: ritmo/justiça, aviso sonoro distinguível, prazer de
usar a seiva sob pressão, clareza do sino/crítico, preferência entre armas e
desempenho no notebook real. B06/C06 não estão concluídos.

## Rodada S06

Suíte atual: 171 testes. test_s06_raizes percorre as três salas por controles,
coleta o pino, abre a porta, vence o Caruncho, pega âmbar, estende o cipó,
sobe fisicamente e entrega a Mimo. Também confere volta sem vitória, salto
insuficiente no poço, descoberta bloqueada, save seguro e recomposição.
test_s06_recursos confere marco sem cura, abrigo finito, banco de excedentes,
save sem recarga gratuita, migração, mecanismos antigos e autosave por dano.

Teste humano: Campo de testes → Raízes do Bosque. E lê a placa; S + Espaço
na grade à direita desce. No galho alto da galeria há o pino; siga as duas
setas no chão. A porta fica à esquerda do fundo do poço. O cipó sempre volta
à galeria e, após soltar o nó do viveiro, chega à superfície. O Caruncho tem
ensaio próprio, com entrada pelo poço. São 18 ensaios, sem escrever na campanha.

Na História, compare a falta de cura dos marcos e a reserva única do abrigo.
A bolsa tem dois bálsamos; excedentes ficam no abrigo e não somem dos saves
antigos. Depois de entregar o âmbar a Mimo, a bolsa comporta três. Salvar e
carregar deve preservar energia; morte ainda restaura a luz no marco.

Ainda precisam de parecer: verticalidade/naturalidade, clareza de pistas e
retorno, ritmo do combate opcional, valor da ampola, escassez de provisões,
composição visual e desempenho no notebook. Medições locais não aprovam FPS.
