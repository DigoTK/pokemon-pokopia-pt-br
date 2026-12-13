# Auditoria do catálogo 3.0.0

## O que foi conferido

A comparação usou o par ativo `LD_C0_R.BIN` e `LI_C0_R.IDX` do Recompia 3.0.0 e o [projeto na tag v2.6.1](https://github.com/LucianoNeo/pokemon-pokopia-pt-br/tree/v2.6.1). A versão nova tem 12.897 registros no índice. Foram examinados 303 bancos de localização na posição do inglês em grupos de nove idiomas e uma tabela antiga de introdução, com 43.897 campos não vazios. A correspondência levou em conta o conteúdo original das frases e a posição relativa, pois os índices mudaram.

| Resultado | Campos |
| --- | ---: |
| Campos com correspondência na base anterior | 37.250 |
| Campos traduzidos nesta beta sem correspondência direta | 3.366 |
| Medidas adicionais com valores métricos do jogo | 14 |
| **Campos verificados por comparação dos arquivos gerados** | **40.630** |

A contagem acima descreve o catálogo padrão. A [opção de golpes em português](golpes-3.0.0.md) altera 220 campos. Desses, 182 já pertenciam à tradução padrão e 38 foram acrescentados. Essa variante totaliza 40.668 campos em 287 bancos.

As alterações padrão estão distribuídas em 286 bancos e incluem variantes, repetições e 794 campos de medidas ao todo. O número de alterações não representa frases inéditas nem uma porcentagem de cobertura.

## O que ainda pode aparecer no idioma original

No levantamento inicial, dos 3.723 campos que exigiram comparação adicional, 3.379 mudaram. Entre os 344 restantes há 119 campos em japonês que já estavam no banco de inglês, 90 vocalizações, 57 nomes de Pokémon, 66 comandos ou símbolos e 12 expressões mantidas para conferência. Entre essas expressões estão *Surf 2*, *Glide 2*, *Rollout 2*, *Magnet Rise 2*, *Breakdance* e *Dolloped-Up*. Alguns nomes próprios, golpes, efeitos sonoros e termos iguais nos dois idiomas também permanecem como estavam no catálogo anterior.

A revisão priorizou trocas e presentes do Delibird, receitas, trenó, árvore, meias de Natal, enfeites, fogos de ano-novo, acessórios, fotografias, missões e menus. Os novos diálogos tiveram tradução automática local com [OPUS-MT inglês–português](https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt) e revisão parcial. Trechos ainda podem soar literais ou apresentar flexões, espaçamento e quebras de linha inadequados.

## Revisão da beta 3

Foram revisados 50 campos de trocas, entrega de flores, acessórios, sessões de fotos e diálogos. A revisão corrigiu duas falas de troca com linguagem inadequada, ajustou instruções e preservou os comandos do jogo. Os nomes e as quantidades são preenchidos durante a partida.

A partir desta versão, a reconstrução dos bancos de texto ocorre localmente. O teste verifica a lista de seis entradas do pacote interno e compara os catálogos com os arquivos do projeto.

## Revisão da beta 4

A beta 4 altera 2.738 identificadores em relação à beta 3. Essa contagem inclui correções de espaçamento, pontuação, comandos de quantidade e quebras de linha. A forma especial de Alcremie passou de *Dolloped-Up* para *Forma de Gala*, uma adaptação deste fork.

A revisão contextual incluiu o encontro com o professor, as falas de Galcremie, fotos, acessórios, trocas de presentes, falas de 19 perfis de Pokémon, tutoriais e textos de diários e revistas. A verificação automática cobre os dois catálogos, mas não substitui a leitura individual de cada diálogo nem o teste dentro do jogo.

## Revisão da beta 5

Em relação à beta 4, mudaram 278 campos distintos. A contagem inclui ajustes de espaçamento, pontuação e quebras de linha.

- As dicas e a ajuda explicam como andar e correr, registrar golpes, usar a câmera e recuperar PP. Restabelecemos instruções omitidas e ajustamos a posição dos ícones de botão.
- Correções de objetivos de missões, incluindo onde instalar equipamentos à beira da água, como construir andares e o que fazer após preparar uma salada.
- Revisão das enquetes do multijogador, de descrições de objetos e de falas com problemas de concordância.
- A dica da festa da chuva agora respeita a escolha entre Rain Dance e Dança da Chuva. A opção de golpes abrange 219 campos.

## Revisão da beta 6

Em relação à beta 5, mudaram 130 campos distintos. A contagem inclui ajustes de espaçamento, pontuação e quebras de linha.

- Reescrita de 117 entradas de apresentação dos Pokémon. Falas recuperaram trechos que tinham sumido, entre eles o agradecimento de quem encontrou uma casa nova e a oferta de proteção a quem acabou de chegar.
- Correções de interjeições em inglês, concordância nas recompensas das brincadeiras e quatro falas que continham insultos indevidos.
- Future Sight passa a respeitar a opção de golpes. O glossário chega a 38 nomes e 220 campos, com a referência de Pokémon UNITE para Visão do Futuro.

## Revisão da beta 7

Em relação à beta 6, mudaram 210 campos distintos. A contagem inclui ajustes de espaçamento, pontuação e quebras de linha.

- Revisão da brincadeira de imitar vozes e das conversas sobre amigos, obras, mudanças de visual e convivência na mesma casa, com variações para 17 perfis de fala.
- Ajustes de concordância nas histórias sobre o Professor Tangrowth. Corrigimos também trechos em inglês, reticências partidas e descrições de objetos.
- Conferência das 45 entradas que usam a especialidade Transformar. As missões de Lapras, Machoke e Dragonite agora explicam em qual Pokémon o jogador deve se transformar.
- Novos testes de leitura com nomes de dois jogadores, referências a Pokémon e o verbo inserido pelo jogo.

## Revisão da beta 8

Em relação à beta 7, mudaram 229 campos distintos. A contagem inclui ajustes de espaçamento, pontuação e quebras de linha.

- Correções de dias e níveis restantes e da pontuação das flores de Snorlax. Os testes simulam singular, plural e as quatro combinações de gênero e número dos comandos que oferecem essas formas.
- Revisão de diálogos sobre preparo de materiais, entregas, visitas, pedidos de ajuda e brincadeiras. Ajustes de pontuação junto a botões, nomes, itens e quebras de fala.
- Reescrita dos registros da Equipe R e do desenvolvimento do Poké Life. A passagem sobre os prêmios do aplicativo volta a fazer sentido na transição entre as páginas.
- O guia do GitHub agora exibe um único link para o histórico das versões.

## Revisão da beta 9

Em relação à beta 8, mudaram 75 campos distintos. A contagem inclui ajustes de espaçamento, pontuação e quebras de linha.

- Revisão das falas de conclusão de obras, com concordância no singular e no plural, e das reações ao receber móveis e presentes.
- Correção de 33 campos com comandos consecutivos de avanço sem texto entre eles. Um novo teste verifica o catálogo inteiro nos dois modos.
- Padronização de “Olha pra lá” nos convites, nas opções e nas instruções da brincadeira. Revisão de diálogos sobre procura de Pokémon e entrega de itens.

## Integridade e limites

- A reconstrução verificou os ponteiros e a descompactação dos bancos alterados. O teste de integração releu as 40.630 mudanças e comparou cada uma com o catálogo.
- Foram reaproveitados 40 recursos gráficos traduzidos da versão anterior após comparação de identificadores e metadados. A tela inicial mostra a autoria da tradução, o fork e a versão gerada na compilação.
- O modo de mod gera uma pasta separada. Em ambiente de teste, a instalação preservou os hashes dos originais, reconheceu a reinstalação e recusou uma pasta conflitante.
- Foram testados a restauração após falha simulada e o conteúdo dos arquivos gerados em pasta, na estrutura LayeredFS e em cópia de NUP. O teste da cópia verificou também os metadados e as entradas não alteradas.
- A auditoria não incluiu OCR amplo de texturas ou vídeos, teste visual dentro do jogo, ativação no launcher nem partidas on-line. Não há garantia de ausência total de inglês.
