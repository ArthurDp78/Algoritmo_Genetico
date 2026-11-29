"""
Analise de sensibilidade do AG (TP06).

Cada cenario e executado N_EXEC vezes com sementes diferentes (30 por padrao),
SEM parada por estagnacao (para comparar curvas ate a geracao final).
Gera figuras/*.png e resultados/resultados.json (usado no relatorio e nos slides).
"""
import json
import os
from dataclasses import replace

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from algoritmo_genetico import Params, executar_ag, f, F_OTIMO, X_OTIMO, X_MIN, X_MAX, fitness

N_EXEC = 30
LIMIAR_CONV = 1e-3        # converge quando f(x) - f* < 1e-3
BASE = Params(pop=50, geracoes=100, pc=0.8, pm=0.01, torneio=3, elite=1,
              paciencia=None)

CENARIOS = {
    "mutacao": {   # varia pm, resto fixo
        "A: pm = 1%": replace(BASE, pm=0.01),
        "B: pm = 5%": replace(BASE, pm=0.05),
        "C: pm = 20%": replace(BASE, pm=0.20),
    },
    "populacao": {  # varia tamanho da populacao
        "D: pop = 10": replace(BASE, pop=10),
        "E: pop = 50": replace(BASE, pop=50),
        "F: pop = 200": replace(BASE, pop=200),
    },
    "elitismo": {   # com e sem elitismo
        "G: com elitismo (1)": replace(BASE, elite=1),
        "H: sem elitismo": replace(BASE, elite=0),
    },
}


def roda_cenario(p):
    runs = [executar_ag(p, seed=1000 + s) for s in range(N_EXEC)]
    err_f = np.array([r["hist_melhor_f"] - F_OTIMO for r in runs])      # (N, G+1)
    media_fit = np.array([r["hist_media_fit"] for r in runs])
    melhor_fit = np.array([r["hist_melhor_fit"] for r in runs])
    final_x = np.array([r["melhor_x"] for r in runs])
    final_ef = err_f.min(axis=1)  # melhor encontrado na execucao
    # geracao em que atingiu o limiar (ou NaN se nunca)
    ger_conv = np.array([np.argmax(e < LIMIAR_CONV) if (e < LIMIAR_CONV).any() else np.nan
                         for e in err_f])
    return {
        "err_f_curva": err_f.mean(axis=0),
        "media_fit_curva": media_fit.mean(axis=0),
        "melhor_fit_curva": melhor_fit.mean(axis=0),
        "resumo": {
            "x_medio": float(final_x.mean()),
            "x_desvio": float(final_x.std()),
            "erro_x_medio": float(np.abs(final_x - X_OTIMO).mean()),
            "erro_x_max": float(np.abs(final_x - X_OTIMO).max()),
            "erro_f_medio": float(final_ef.mean()),
            "erro_f_mediana": float(np.median(final_ef)),
            "taxa_convergencia": float(np.mean(~np.isnan(ger_conv))),
            "ger_conv_media": float(np.nanmean(ger_conv)) if (~np.isnan(ger_conv)).any() else None,
            "fit_media_final": float(media_fit[:, -1].mean()),
        },
    }


def plota_grupo(nome, titulo, cen, res):
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    for rot in cen:
        ax[0].semilogy(np.maximum(res[rot]["err_f_curva"], 1e-12), label=rot)
        ax[1].plot(res[rot]["media_fit_curva"], label=rot)
    ax[0].set_title(f"{titulo}: erro do melhor f(x) (media de {N_EXEC} execucoes)")
    ax[0].set_xlabel("Geracao"); ax[0].set_ylabel("f(x_melhor) - 1,75  (escala log)")
    ax[0].axhline(LIMIAR_CONV, color="gray", ls=":", lw=1)
    ax[1].set_title(f"{titulo}: aptidao media da populacao")
    ax[1].set_xlabel("Geracao"); ax[1].set_ylabel("Aptidao media")
    ax[1].axhline(fitness(X_OTIMO), color="gray", ls="--", lw=1)
    for a in ax:
        a.grid(alpha=.3); a.legend()
    plt.tight_layout()
    plt.savefig(f"figuras/sens_{nome}.png", dpi=160)
    plt.close()


def figura_funcao():
    xs = np.linspace(X_MIN, X_MAX, 600)
    plt.figure(figsize=(7, 4))
    plt.plot(xs, f(xs), label="f(x) = x² − 3x + 4")
    plt.scatter([X_OTIMO], [F_OTIMO], color="red", zorder=5, label="Mínimo (1,5; 1,75)")
    plt.xlabel("x"); plt.ylabel("f(x)"); plt.grid(alpha=.3); plt.legend()
    plt.title("Função objetivo no domínio [−10, 20]")
    plt.tight_layout(); plt.savefig("figuras/funcao.png", dpi=160); plt.close()


def figura_populacao_geracoes():
    """Mostra a populacao sobre a curva em geracoes selecionadas (1 execucao)."""
    from algoritmo_genetico import decodificar, selecao_torneio, cruzamento_ponto_unico, mutacao_bit_flip
    p = replace(BASE, pop=30, geracoes=20)
    rng = np.random.default_rng(7)
    pop = rng.integers(0, 2, size=(p.pop, p.n_bits), dtype=np.int8)
    guarda = {}
    for g in range(p.geracoes + 1):
        x = decodificar(pop, p.n_bits)
        if g in (0, 3, 8, 20):
            guarda[g] = x.copy()
        apt = fitness(x)
        elite = pop[np.argsort(-apt)[:1]].copy()
        idx = selecao_torneio(apt, p.torneio, p.pop - 1, rng)
        fil = mutacao_bit_flip(cruzamento_ponto_unico(pop[idx], p.pc, rng), p.pm, rng)
        pop = np.vstack([elite, fil])
    xs = np.linspace(X_MIN, X_MAX, 600)
    fig, axs = plt.subplots(1, 4, figsize=(14, 3.2), sharey=True)
    for a, (g, x) in zip(axs, guarda.items()):
        a.plot(xs, f(xs), color="0.6")
        a.scatter(x, f(x), s=18, color="tab:blue")
        a.axvline(X_OTIMO, color="red", ls="--", lw=1)
        a.set_title(f"Geração {g}"); a.set_xlabel("x"); a.grid(alpha=.3)
    axs[0].set_ylabel("f(x)")
    plt.tight_layout(); plt.savefig("figuras/populacao.png", dpi=160); plt.close()


def main():
    os.makedirs("figuras", exist_ok=True)
    os.makedirs("resultados", exist_ok=True)
    figura_funcao()
    figura_populacao_geracoes()
    saida = {"n_exec": N_EXEC, "limiar": LIMIAR_CONV, "grupos": {}}
    titulos = {"mutacao": "Taxa de mutação", "populacao": "Tamanho da população",
               "elitismo": "Elitismo"}
    for nome, cen in CENARIOS.items():
        res = {rot: roda_cenario(p) for rot, p in cen.items()}
        plota_grupo(nome, titulos[nome], cen, res)
        saida["grupos"][nome] = {rot: res[rot]["resumo"] for rot in cen}
        print(f"\n== {titulos[nome]} ==")
        for rot, r in res.items():
            s = r["resumo"]
            print(f"{rot:22s} erro_x_medio={s['erro_x_medio']:.2e} erro_f_medio={s['erro_f_medio']:.2e} "
                  f"conv={s['taxa_convergencia']*100:.0f}% ger_conv={s['ger_conv_media']}")
    with open("resultados/resultados.json", "w", encoding="utf-8") as fh:
        json.dump(saida, fh, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
