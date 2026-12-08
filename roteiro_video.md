# Roteiro de fala por slide (≈ 6 min)

Slides em `slides/Apresentacao_TP06.pptx`. Dica: fale com calma, ~130 palavras por minuto. Os tempos são aproximados.
Sugestão: um de vocês fala os slides 1–5 e o outro os slides 6–10 (ou como preferirem).

## Slide 1 – Capa (0:00–0:20)
"Olá, professor. Somos o Arthur Soares Marques e o Guilherme Lirio Miranda. Este é o Trabalho Prático 6 de Inteligência Artificial, em que implementamos um Algoritmo Genético para minimizar uma função matemática."

## Slide 2 – O problema (0:20–0:50)
"A função é f(x) = x² − 3x + 4, no intervalo de −10 a 20. Pela derivada, 2x − 3 = 0, o mínimo está em x = 1,5, onde f vale 1,75. Esse é o nosso gabarito. A ideia é ver se o algoritmo genético chega nesse ponto sem usar derivada, só com seleção, cruzamento e mutação. Vamos medir o erro em x, o erro em f e quantas execuções convergem, em 30 repetições."

## Slide 3 – Modelagem (0:50–2:10)
*(Aqui, se quiser, alterne para o código `algoritmo_genetico.py`.)*
"Cada indivíduo é um cromossomo binário de 24 bits, que a função `decodificar` converte linearmente para o intervalo de −10 a 20, com resolução de cerca de 2 milionésimos. A população inicial é sorteada bit a bit, o que é uniforme no espaço de busca.
A aptidão é 1 dividido por 1 mais f(x). Como f é sempre maior que zero, a aptidão fica entre 0 e 1, e quanto menor o f, maior a aptidão — isso é o que garante a coerência com um problema de minimização.
Na seleção usamos torneio de tamanho 3: sorteamos 3 indivíduos e o melhor vence. O cruzamento é de ponto único com taxa de 80%: sorteamos um ponto de corte e trocamos as caudas dos pais. A mutação é bit-flip: cada bit é invertido com uma probabilidade pm. E usamos elitismo: o melhor indivíduo passa direto para a próxima geração.
A parada é pelo número máximo de gerações ou quando passam 30 gerações sem melhora."

## Slide 4 – Parâmetros (2:10–2:30)
"Esta tabela resume os parâmetros: população de 50, 100 gerações, cruzamento 0,8, mutação 1% por bit, torneio 3 e elitismo de 1 indivíduo. Nos testes de sensibilidade variamos a mutação, o tamanho da população e o elitismo, com 30 sementes fixas por cenário, para o resultado ser reproduzível."

## Slide 5 – Execução de referência (2:30–3:00)
*(Se quiser, rode `python algoritmo_genetico.py` ao vivo.)*
"Aqui está uma execução com a semente 42. A curva azul é a melhor aptidão e a laranja é a média da população. A melhor sobe quase imediatamente perto do valor ótimo, tracejado, e a média vai atrás. O algoritmo parou na geração 65 por estagnação, com x = 1,4844 e f = 1,75024: erro de cerca de 0,016 em x."

## Slide 6 – Convergência da população (3:00–3:20)
"Esta figura mostra a população sobre a curva de f. Na geração 0 os pontos estão espalhados pelo intervalo; já na geração 3 estão concentrados perto do mínimo, e na 20 praticamente todos estão em volta de x = 1,5."

## Slide 7 – Sensibilidade: mutação (3:20–4:20)
"Primeiro cenário: taxa de mutação de 1%, 5% e 20%. No gráfico da esquerda, em escala logarítmica, vemos o erro do melhor f. Nas primeiras gerações os três caem juntos, ou seja, a velocidade inicial é parecida. A diferença é a precisão final: com 1% e 5% a curva trava em torno de 10⁻², porque a população perde diversidade e, em parte das execuções, fica presa perto de x = 1,25 ou 1,75; só 87% e 90% das execuções convergem. Com 20%, todas convergem e o erro em f chega a cerca de 10⁻⁷. O preço, no gráfico da direita, é que a aptidão média da população fica bem mais baixa, porque a mutação alta gera muitos indivíduos ruins — o elitismo protege só o melhor. É o equilíbrio entre explorar e refinar."

## Slide 8 – Sensibilidade: população (4:20–4:55)
"Segundo cenário: população de 10, 50 e 200. Esse foi o parâmetro de maior impacto. Com 10 indivíduos só 30% das execuções convergem, por falta de diversidade. Com 50, 87%; com 200, 100%, em cerca de uma geração. O custo é avaliar mais indivíduos por geração."

## Slide 9 – Sensibilidade: elitismo (4:55–5:15)
"Terceiro cenário: com e sem elitismo. Neste problema simples, com um único mínimo, a diferença é pequena e, com 30 execuções, não é conclusiva. Mesmo assim, o elitismo garante que a melhor aptidão nunca piora, então é uma proteção barata."

## Slide 10 – Conclusões (5:15–6:00)
"Em resumo: o AG encontrou o mínimo x = 1,5 com erro de 10⁻⁴ a 10⁻⁷ nas melhores configurações. A convergência inicial é rápida; o difícil é a precisão final. Mutação alta e população grande foram as configurações mais robustas, enquanto mutação baixa e população pequena levam à convergência prematura. Uma limitação é a codificação binária, em que valores próximos de x podem ter cromossomos muito diferentes; código de Gray ou codificação real ajudariam. Como trabalho futuro, uma mutação adaptativa, alta no início e menor depois. Obrigado!"

---
Lembrete: depois de gravar, coloque o link do vídeo na capa do relatório e no slide 1 (`LINK` em `tools/gerar_slides.py` e `LINK_VIDEO` em `tools/gerar_relatorio.py`) e regenere.
