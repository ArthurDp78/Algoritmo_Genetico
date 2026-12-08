# Roteiro de fala por slide (≈ 6 min)

Slides em `slides/Apresentacao_TP06.pptx`. Fale com calma e do seu jeito, o texto é só um guia.
Sugestão: um de vocês fala do slide 1 ao 5 e o outro do 6 ao 10.

## Slide 1 – Capa
"Olá, professor! Somos o Arthur e o Guilherme. Neste trabalho a gente implementou um algoritmo genético para encontrar o ponto de mínimo de uma função matemática, e depois testou como alguns parâmetros mudam o comportamento dele."

## Slide 2 – O problema
"A função é uma parábola simples, e o nosso objetivo é achar o ponto mais baixo dela dentro de um intervalo. Como é uma função bem simples, dá pra descobrir a resposta certa na mão, usando a derivada: o mínimo fica em x igual a um e meio. Esse é o nosso gabarito. A graça é ver se o algoritmo genético chega nessa mesma resposta sem usar derivada nenhuma, só com seleção, cruzamento e mutação. Pra avaliar, a gente olha o quanto ele erra e em quantas execuções ele realmente consegue chegar lá."

## Slide 3 – Modelagem
*(Se quiser, mostre o código `algoritmo_genetico.py` enquanto fala.)*
"Cada indivíduo é uma sequência de bits, e uma função de decodificação transforma essa sequência em um número real dentro do intervalo. Com bits suficientes, a precisão fica muito melhor do que a gente precisa. A população inicial é sorteada aleatoriamente, espalhada por todo o intervalo.

Pra aptidão, como o problema é de minimização, a gente usa uma fórmula que faz o valor da função virar uma nota: quanto menor a função, maior a nota. Assim, o melhor indivíduo é sempre o que está mais perto do mínimo.

Na seleção usamos torneio: sorteia alguns indivíduos e o melhor deles vira pai. No cruzamento, a gente corta os cromossomos de dois pais num ponto aleatório e troca as pontas. Na mutação, cada bit tem uma pequena chance de virar do avesso. E usamos elitismo, que é guardar o melhor indivíduo de cada geração pra ele nunca se perder. O algoritmo para quando atinge o limite de gerações ou quando fica muito tempo sem melhorar."

## Slide 4 – Parâmetros
"Essa tabela mostra a configuração base que a gente usou, e quais parâmetros foram variados nos testes: a taxa de mutação, o tamanho da população e o elitismo. Pra cada cenário a gente rodou o algoritmo várias vezes, com sementes fixas, pra não depender de sorte e pra qualquer pessoa conseguir reproduzir."

## Slide 5 – Execução de referência
*(Se quiser, rode `python algoritmo_genetico.py` ao vivo.)*
"Aqui está uma execução só. A linha azul é o melhor indivíduo de cada geração e a laranja é a média da população. Dá pra ver que o melhor chega perto do valor ideal quase de imediato, e a média vem logo atrás. O algoritmo parou sozinho por estagnação e terminou muito perto do mínimo verdadeiro, com um erro bem pequeno."

## Slide 6 – Convergência da população
"Esse gráfico mostra a população em cima da curva. No começo os pontos estão espalhados pelo intervalo inteiro. Em poucas gerações eles já se juntam perto do fundo da parábola, e no final estão praticamente todos em volta do mínimo. É a evolução acontecendo na prática."

## Slide 7 – Sensibilidade: mutação
"No primeiro teste a gente variou a taxa de mutação. No começo, os três casos caem de forma parecida, então a velocidade inicial quase não muda. A diferença aparece na precisão final. Com mutação baixa, o algoritmo trava: a população fica toda parecida, perde diversidade, e em algumas execuções ela fica presa num ponto próximo do mínimo, mas não nele. Com mutação alta, todas as execuções chegam, e com muita precisão.

Mas tem um preço: no gráfico da direita dá pra ver que a média da população fica pior, porque a mutação forte fica criando indivíduos ruins o tempo todo. O elitismo protege o melhor, mas o resto da população fica mais bagunçado. Ou seja, é um equilíbrio entre explorar e refinar."

## Slide 8 – Sensibilidade: população
"No segundo teste a gente mudou o tamanho da população, e esse foi o parâmetro que mais fez diferença. Com uma população muito pequena, na maioria das vezes o algoritmo não consegue chegar, porque falta diversidade. Com uma população média ele quase sempre chega, e com uma grande ele chega sempre e bem mais rápido. O ponto negativo é que população maior significa avaliar mais indivíduos a cada geração, então custa mais."

## Slide 9 – Sensibilidade: elitismo
"No terceiro teste a gente comparou com e sem elitismo. Nesse problema, que é simples e tem um único mínimo, a diferença foi pequena e não dá pra tirar uma conclusão forte. Mesmo assim, vale a pena usar, porque garante que a melhor solução encontrada nunca piora e quase não custa nada."

## Slide 10 – Conclusões
"Pra concluir: o algoritmo genético encontrou o mínimo com um erro muito pequeno nas melhores configurações. Chegar perto é rápido, o difícil é a precisão final. Mutação alta e população grande foram as opções mais confiáveis, e mutação baixa com população pequena levaram a travar antes da hora.

Uma limitação é a codificação binária, porque números muito próximos podem ter sequências de bits bem diferentes, o que atrapalha o ajuste fino. Como melhoria, dá pra usar código de Gray, codificação com números reais, ou uma mutação que começa alta e vai diminuindo. Era isso, obrigado!"

---
Lembrete: depois de gravar, coloque o link do vídeo na capa do relatório e no slide 1 (`LINK` em `tools/gerar_slides.py` e `LINK_VIDEO` em `tools/gerar_relatorio.py`) e regenere.
