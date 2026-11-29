# TP06 – Algoritmo Genético (GCC 128 – Inteligência Artificial)

Minimização de `f(x) = x² − 3x + 4` em `x ∈ [−10, 20]` com um Algoritmo Genético
(mínimo analítico: `x* = 1,5`, `f(x*) = 1,75`).

## Conteúdo

| Item | Arquivo |
|---|---|
| Código-fonte do AG (comentado) | [`algoritmo_genetico.py`](algoritmo_genetico.py) |
| Experimentos / análise de sensibilidade | [`experimentos.py`](experimentos.py) |
| Relatório técnico (PDF) | [`relatorio/Relatorio_TP06.pdf`](relatorio/Relatorio_TP06.pdf) |
| Slides da apresentação | [`slides/Apresentacao_TP06.pptx`](slides/Apresentacao_TP06.pptx) |
| Roteiro do vídeo (5–7 min) | [`roteiro_video.md`](roteiro_video.md) |
| Gráficos e resultados | `figuras/`, `resultados/resultados.json` |
| Geradores do relatório e dos slides | `tools/` |

## Como executar

```bash
pip install numpy matplotlib
python algoritmo_genetico.py   # execução única + gráfico (figuras/execucao_unica.png)
python experimentos.py         # 30 execuções por cenário; gera figuras e resultados.json
```

Para regenerar relatório e slides: `pip install reportlab python-pptx pillow` e
`python tools/gerar_relatorio.py`, `python tools/gerar_slides.py`.

## Modelagem (resumo)

- **Codificação:** binária, 24 bits, decodificada linearmente para [−10, 20].
- **Aptidão:** `1 / (1 + f(x))` (menor f ⇒ maior aptidão).
- **Operadores:** torneio (k=3), cruzamento de ponto único (pc=0,8), mutação bit-flip, elitismo (1).
- **Parada:** máximo de gerações e/ou 30 gerações sem melhora.

## Pendências antes da entrega

- Preencher o nome do(a) segundo(a) integrante em `tools/gerar_relatorio.py` e `tools/gerar_slides.py` e regenerar.
- Gravar o vídeo (ver `roteiro_video.md`), hospedar (YouTube Não Listado / Drive) e colocar o link na capa do relatório e no slide inicial.
- Compactar tudo como `nome1_nome2.zip`.
