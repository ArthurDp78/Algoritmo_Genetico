# Roteiro do vídeo (≈ 6 min)

Use os slides em `slides/Apresentacao_TP06.pptx` e mostre o código `algoritmo_genetico.py`.

1. **(0:00–0:30) Apresentação** – slide 1–2: disciplina, problema, mínimo analítico x* = 1,5, f = 1,75.
2. **(0:30–2:00) Código** – mostrar no editor: `decodificar` (24 bits → [−10, 20]), `fitness = 1/(1+f)`
   (por que menor f ⇒ maior aptidão), `selecao_torneio`, `cruzamento_ponto_unico`, `mutacao_bit_flip`,
   elitismo e critérios de parada dentro de `executar_ag`.
3. **(2:00–2:45) Parâmetros e execução** – slide 4–5: rodar `python algoritmo_genetico.py`, mostrar a tabela
   por geração e o gráfico de melhor aptidão × aptidão média.
4. **(2:45–4:45) Sensibilidade** – slides 7–9: mutação 1/5/20% (convergência prematura × precisão ×
   aptidão média menor), população 10/50/200 (30% → 100% de convergência), elitismo (efeito pequeno).
5. **(4:45–5:45) Conclusões** – slide 10: precisão final é o desafio; limitação da codificação binária
   (penhascos de Hamming); trabalho futuro (Gray, codificação real, mutação adaptativa).
6. **(5:45–6:00) Encerramento.**
