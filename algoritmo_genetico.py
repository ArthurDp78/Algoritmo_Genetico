"""
TP06 - Algoritmo Genetico (GCC 128 - Inteligencia Artificial)

Minimiza f(x) = x^2 - 3x + 4 no dominio x em [-10, 20].
Minimo analitico: x* = 1,5  ->  f(x*) = 1,75.

Modelagem:
  * Codificacao binaria de N_BITS bits, decodificada linearmente para [-10, 20].
  * Populacao inicial aleatoria e uniforme (cada bit ~ Bernoulli(0,5), o que
    gera x uniforme sobre a grade discreta do intervalo).
  * Fitness: fitness(x) = 1 / (1 + f(x))   (f(x) >= 1,75 > 0 em todo o dominio;
    quanto MENOR f(x), MAIOR a aptidao -> coerente com minimizacao).
  * Selecao por torneio (tamanho k).
  * Cruzamento de ponto unico, aplicado com probabilidade pc.
  * Mutacao bit-flip, com probabilidade pm por bit.
  * Elitismo: os n_elite melhores passam intactos para a proxima geracao.
  * Parada: numero maximo de geracoes e/ou estagnacao da melhor aptidao.

Uso:  python algoritmo_genetico.py            (execucao unica com grafico)
"""

from dataclasses import dataclass
import numpy as np

# ----------------------------------------------------------------------------
# Problema
# ----------------------------------------------------------------------------
X_MIN, X_MAX = -10.0, 20.0
X_OTIMO, F_OTIMO = 1.5, 1.75


def f(x):
    """Funcao objetivo a ser MINIMIZADA."""
    return x ** 2 - 3 * x + 4


def fitness(x):
    """Aptidao (maximizar). Transformacao monotonica decrescente de f(x):
    menor f -> maior aptidao. Sempre em (0, 1], pois f(x) >= 1,75."""
    return 1.0 / (1.0 + f(x))


# ----------------------------------------------------------------------------
# Parametros
# ----------------------------------------------------------------------------
@dataclass
class Params:
    n_bits: int = 24          # bits por individuo (resolucao ~ 1,8e-6)
    pop: int = 50             # tamanho da populacao
    geracoes: int = 100       # numero maximo de geracoes
    pc: float = 0.8           # taxa de cruzamento
    pm: float = 0.01          # taxa de mutacao POR BIT
    torneio: int = 3          # tamanho do torneio
    elite: int = 1            # individuos preservados (elitismo)
    paciencia: int | None = 30  # geracoes sem melhora p/ parar (None = desliga)
    tol: float = 1e-9         # melhora minima de f para contar como progresso


# ----------------------------------------------------------------------------
# Codificacao / decodificacao
# ----------------------------------------------------------------------------
def decodificar(pop_bits, n_bits):
    """Matriz (N, n_bits) de 0/1 -> vetor de reais em [X_MIN, X_MAX]."""
    pesos = 2 ** np.arange(n_bits - 1, -1, -1, dtype=np.int64)
    inteiros = pop_bits.astype(np.int64) @ pesos
    return X_MIN + inteiros * (X_MAX - X_MIN) / (2 ** n_bits - 1)


# ----------------------------------------------------------------------------
# Operadores geneticos
# ----------------------------------------------------------------------------
def selecao_torneio(aptidao, k, n, rng):
    """Retorna n indices selecionados: cada um vence um torneio de k sorteados
    (com reposicao) entre a populacao; vence o de maior aptidao."""
    candidatos = rng.integers(0, len(aptidao), size=(n, k))
    vencedor = np.argmax(aptidao[candidatos], axis=1)
    return candidatos[np.arange(n), vencedor]


def cruzamento_ponto_unico(pais, pc, rng):
    """Cruza pares consecutivos de `pais`. Com prob. pc sorteia um ponto de
    corte e troca as caudas; caso contrario os filhos sao copias dos pais."""
    filhos = pais.copy()
    n, n_bits = pais.shape
    for i in range(0, n - 1, 2):
        if rng.random() < pc:
            corte = rng.integers(1, n_bits)       # 1 .. n_bits-1
            filhos[i, corte:] = pais[i + 1, corte:]
            filhos[i + 1, corte:] = pais[i, corte:]
    return filhos


def mutacao_bit_flip(pop_bits, pm, rng):
    """Inverte cada bit independentemente com probabilidade pm."""
    mascara = rng.random(pop_bits.shape) < pm
    return np.where(mascara, 1 - pop_bits, pop_bits).astype(np.int8)


# ----------------------------------------------------------------------------
# Laco evolutivo
# ----------------------------------------------------------------------------
def executar_ag(p: Params, seed=None):
    """Executa o AG e devolve um dicionario com o historico e o melhor
    individuo encontrado."""
    rng = np.random.default_rng(seed)

    # Populacao inicial: aleatoria e uniforme no espaco de busca
    pop_bits = rng.integers(0, 2, size=(p.pop, p.n_bits), dtype=np.int8)

    hist_melhor_fit, hist_media_fit = [], []
    hist_melhor_f, hist_x = [], []
    melhor_f_global, sem_melhora = np.inf, 0
    geracao_parada = p.geracoes

    for g in range(p.geracoes + 1):          # geracao 0 = populacao inicial
        x = decodificar(pop_bits, p.n_bits)
        fx = f(x)
        apt = fitness(x)

        i_best = int(np.argmin(fx))
        hist_melhor_fit.append(apt[i_best])
        hist_media_fit.append(apt.mean())
        hist_melhor_f.append(fx[i_best])
        hist_x.append(x[i_best])

        # --- criterio de parada por estagnacao ---
        if fx[i_best] < melhor_f_global - p.tol:
            melhor_f_global, sem_melhora = fx[i_best], 0
        else:
            sem_melhora += 1
        if p.paciencia is not None and sem_melhora >= p.paciencia:
            geracao_parada = g
            break
        if g == p.geracoes:
            break

        # --- nova geracao ---
        ordem = np.argsort(-apt)
        elite = pop_bits[ordem[:p.elite]].copy()          # elitismo

        n_filhos = p.pop - p.elite
        idx = selecao_torneio(apt, p.torneio, n_filhos, rng)
        filhos = cruzamento_ponto_unico(pop_bits[idx], p.pc, rng)
        filhos = mutacao_bit_flip(filhos, p.pm, rng)

        pop_bits = np.vstack([elite, filhos]) if p.elite else filhos

    k = int(np.argmin(hist_melhor_f))
    return {
        "melhor_x": hist_x[k],
        "melhor_f": hist_melhor_f[k],
        "erro_x": abs(hist_x[k] - X_OTIMO),
        "erro_f": hist_melhor_f[k] - F_OTIMO,
        "geracao_parada": geracao_parada,
        "hist_melhor_fit": np.array(hist_melhor_fit),
        "hist_media_fit": np.array(hist_media_fit),
        "hist_melhor_f": np.array(hist_melhor_f),
        "hist_x": np.array(hist_x),
    }


# ----------------------------------------------------------------------------
# Execucao unica (demonstracao)
# ----------------------------------------------------------------------------
def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    p = Params()
    r = executar_ag(p, seed=42)

    print("=== Algoritmo Genetico - f(x) = x^2 - 3x + 4, x em [-10, 20] ===")
    print(f"Parametros: {p}")
    print(f"{'Ger':>4} {'Melhor fit':>12} {'Fit media':>12} {'Melhor x':>12} {'f(x)':>12}")
    n = len(r["hist_melhor_fit"])
    for g in list(range(0, min(n, 10))) + list(range(10, n, 10)) + [n - 1]:
        print(f"{g:>4} {r['hist_melhor_fit'][g]:>12.6f} {r['hist_media_fit'][g]:>12.6f} "
              f"{r['hist_x'][g]:>12.6f} {r['hist_melhor_f'][g]:>12.6f}")
    print(f"\nParou na geracao {r['geracao_parada']}")
    print(f"Melhor x encontrado : {r['melhor_x']:.6f}  (real: {X_OTIMO})")
    print(f"f(x) encontrado     : {r['melhor_f']:.8f}  (real: {F_OTIMO})")
    print(f"Erro em x           : {r['erro_x']:.2e}")

    plt.figure(figsize=(8, 4.5))
    plt.plot(r["hist_melhor_fit"], label="Melhor aptidao")
    plt.plot(r["hist_media_fit"], label="Aptidao media")
    plt.axhline(fitness(X_OTIMO), color="gray", ls="--", label="Aptidao otima")
    plt.xlabel("Geracao"); plt.ylabel("Aptidao  1/(1+f(x))")
    plt.title("Evolucao da aptidao (execucao unica)")
    plt.legend(); plt.grid(alpha=.3); plt.tight_layout()
    plt.savefig("figuras/execucao_unica.png", dpi=160)
    print("Grafico salvo em figuras/execucao_unica.png")


if __name__ == "__main__":
    import os
    os.makedirs("figuras", exist_ok=True)
    main()
