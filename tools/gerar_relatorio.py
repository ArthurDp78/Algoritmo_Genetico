"""Gera relatorio/Relatorio_TP06.pdf a partir de resultados/resultados.json e figuras/."""
import json, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image, Table,
                                TableStyle, PageBreak, Preformatted)

NOMES = "Arthur Soares Marques e Guilherme Lirio Miranda"
LINK_VIDEO = "[INSERIR LINK DO VÍDEO - YouTube Não Listado ou Google Drive]"

R = json.load(open("resultados/resultados.json", encoding="utf-8"))
ss = getSampleStyleSheet()
corpo = ParagraphStyle("corpo", parent=ss["BodyText"], alignment=TA_JUSTIFY, fontSize=10.5, leading=15)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontSize=15, spaceBefore=12, textColor=colors.HexColor("#1f3a5f"))
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontSize=12, textColor=colors.HexColor("#1f3a5f"))
capa_t = ParagraphStyle("capa_t", parent=ss["Title"], fontSize=24, leading=30)
centro = ParagraphStyle("centro", parent=corpo, alignment=TA_CENTER)
legenda = ParagraphStyle("leg", parent=corpo, fontSize=9, alignment=TA_CENTER, textColor=colors.grey)
codigo = ParagraphStyle("cod", fontName="Courier", fontSize=8.5, leading=11)


def P(t, s=corpo):
    return Paragraph(t, s)


def fig(path, w=16):
    from PIL import Image as PI
    iw, ih = PI.open(path).size
    return Image(path, width=w * cm, height=w * cm * ih / iw)


def tabela(dados, larguras=None):
    t = Table(dados, colWidths=larguras, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), .5, colors.grey), ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f3a5f")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white)]))
    return t


def sci(v):
    return f"{v:.2e}".replace(".", ",")


def num(v, d=4):
    return f"{v:.{d}f}".replace(".", ",")


def tab_grupo(g):
    linhas = [["Cenário", "Erro médio em x", "Erro médio em f(x)", "Mediana erro f(x)",
               "Convergiu*", "Ger. p/ convergir"]]
    for rot, s in R["grupos"][g].items():
        linhas.append([rot, sci(s["erro_x_medio"]), sci(s["erro_f_medio"]), sci(s["erro_f_mediana"]),
                       f'{s["taxa_convergencia"] * 100:.0f}%',
                       "-" if s["ger_conv_media"] is None else num(s["ger_conv_media"], 1)])
    return tabela(linhas, [3.6 * cm, 2.8 * cm, 3 * cm, 3 * cm, 2.2 * cm, 2.6 * cm])


def rodape(c, d):
    c.saveState()
    c.setFont("Helvetica", 8)
    c.setFillColor(colors.grey)
    c.drawCentredString(A4[0] / 2, 1.2 * cm, f"TP06 - Algoritmo Genético - página {d.page}")
    c.restoreState()


os.makedirs("relatorio", exist_ok=True)
doc = SimpleDocTemplate("relatorio/Relatorio_TP06.pdf", pagesize=A4, leftMargin=2.2 * cm,
                        rightMargin=2.2 * cm, topMargin=2 * cm, bottomMargin=2 * cm,
                        title="TP06 - Algoritmo Genético", author=NOMES)
S = []
# ---------------- Capa ----------------
S += [Spacer(1, 3 * cm), P("GCC 128 – Inteligência Artificial", centro),
      P("Prof. Ahmed Ali Abdalla Esmin", centro), Spacer(1, 1.5 * cm),
      P("Trabalho Prático 06<br/>Algoritmo Genético", capa_t),
      P("Minimização de f(x) = x² - 3x + 4 em [-10, 20]", centro), Spacer(1, 2 * cm),
      P(f"<b>Autores:</b> {NOMES}", centro), Spacer(1, 1 * cm),
      P(f"<b>Vídeo de apresentação:</b><br/>{LINK_VIDEO}", centro), PageBreak()]

# ---------------- 1. Introdução ----------------
S += [P("1. Introdução", h1),
      P("Este trabalho implementa um Algoritmo Genético (AG) para encontrar o ponto de mínimo global da função "
        "quadrática f(x) = x² - 3x + 4 no intervalo x ∈ [-10, 20]. Analiticamente, f'(x) = 2x - 3 = 0 leva a "
        "x* = 1,5 e f(x*) = 1,75, valor usado como gabarito para medir a precisão do algoritmo. "
        "Foram implementados codificação binária, seleção por torneio, cruzamento de ponto único, mutação "
        "bit-flip, elitismo e critérios de parada por número de gerações e por estagnação. Em seguida, "
        "realizou-se uma análise de sensibilidade variando taxa de mutação, tamanho da população e elitismo, "
        "com 30 execuções independentes por cenário."),
      fig("figuras/funcao.png", 10), P("Figura 1 – Função objetivo e mínimo global.", legenda)]

# ---------------- 2. Modelagem ----------------
S += [P("2. Modelagem", h1),
      P("2.1 Codificação", h2),
      P("Cada indivíduo é um cromossomo binário de L = 24 bits. A decodificação mapeia linearmente o inteiro "
        "representado para o domínio: x = -10 + (inteiro / (2<super>24</super> - 1)) · 30. A resolução é "
        "30 / (2<super>24</super> - 1) ≈ 1,8 × 10<super>-6</super>, muito menor que a precisão a avaliar. "
        "A população inicial é gerada sorteando cada bit com probabilidade 0,5, o que distribui os indivíduos "
        "uniformemente sobre a grade do espaço de busca."),
      P("2.2 Função de aptidão", h2),
      P("Como o problema é de <b>minimização</b> e o AG maximiza aptidão, usa-se uma transformação "
        "monotonicamente decrescente de f: <b>fitness(x) = 1 / (1 + f(x))</b>. Em todo o domínio f(x) ≥ 1,75 > 0, "
        "logo a aptidão está em (0, 1] e é máxima justamente em x* (fitness* = 1/2,75 ≈ 0,3636). "
        "Menor f(x) implica maior aptidão, como exigido."),
      P("2.3 Operadores genéticos", h2),
      P("<b>Seleção por torneio</b> (k = 3): para cada vaga de pai sorteiam-se 3 indivíduos (com reposição) e vence "
        "o de maior aptidão. A pressão seletiva é controlada por k e não depende da escala da aptidão.<br/>"
        "<b>Cruzamento de ponto único</b>: pares de pais são cruzados com probabilidade p<sub>c</sub>; sorteia-se um ponto "
        "de corte e as caudas são trocadas. Sem cruzamento, os filhos são cópias dos pais.<br/>"
        "<b>Mutação bit-flip</b>: cada bit é invertido independentemente com probabilidade p<sub>m</sub>.<br/>"
        "<b>Elitismo</b>: o melhor indivíduo é copiado intacto para a geração seguinte, garantindo que a melhor "
        "aptidão nunca piore."),
      P("2.4 Critério de parada", h2),
      P("O AG termina ao atingir o número máximo de gerações ou quando o melhor valor de f não melhora (mais que "
        "10<super>-9</super>) por 30 gerações consecutivas (estagnação). Nos experimentos comparativos a estagnação é "
        "desativada para que todas as curvas tenham o mesmo comprimento.")]

# ---------------- 3. Parâmetros ----------------
S += [P("3. Parâmetros utilizados", h1),
      tabela([["Parâmetro", "Valor base", "Variações testadas"],
              ["Tamanho da população (N)", "50", "10, 50, 200"],
              ["Número de gerações", "100", "100"],
              ["Taxa de cruzamento (p_c)", "0,8", "-"],
              ["Taxa de mutação (p_m, por bit)", "0,01", "0,01; 0,05; 0,20"],
              ["Tamanho do torneio (k)", "3", "-"],
              ["Elitismo", "1 indivíduo", "com (1) e sem (0)"],
              ["Bits por indivíduo", "24", "-"],
              ["Paciência (estagnação)", "30 gerações", "desligada nos comparativos"],
              ["Execuções por cenário", "30 (sementes 1000-1029)", "-"]],
             [5.5 * cm, 5.5 * cm, 5 * cm]),
      Spacer(1, .3 * cm),
      P("Todos os resultados são reprodutíveis: o gerador pseudoaleatório usa sementes fixas.")]

# ---------------- 4. Execução única ----------------
S += [P("4. Execução de referência (configuração base)", h1),
      P("A figura 2 mostra a evolução da melhor aptidão e da aptidão média em uma execução com a configuração base "
        "(semente 42, parada por estagnação). A população inicial tem aptidão média de ≈ 0,05; em poucas gerações a "
        "melhor aptidão já se aproxima da ótima (0,3636). A execução parou na geração 65, com x = 1,4844 e "
        "f(x) = 1,75024, isto é, erro de 1,6 × 10<super>-2</super> em x e de 2,4 × 10<super>-4</super> em f(x)."),
      fig("figuras/execucao_unica.png", 13), P("Figura 2 – Evolução da melhor aptidão e da aptidão média.", legenda),
      P("A figura 3 ilustra a convergência da população sobre a curva de f: a nuvem inicial espalhada em "
        "[-10, 20] concentra-se em torno de x = 1,5 em poucas gerações."),
      fig("figuras/populacao.png", 16.5),
      P("Figura 3 – Posição da população (30 indivíduos) em gerações selecionadas.", legenda)]

# ---------------- 5. Sensibilidade ----------------
mu, po, el = R["grupos"]["mutacao"], R["grupos"]["populacao"], R["grupos"]["elitismo"]
A, B, C = mu["A: pm = 1%"], mu["B: pm = 5%"], mu["C: pm = 20%"]
D, E, F = po["D: pop = 10"], po["E: pop = 50"], po["F: pop = 200"]
G, H = el["G: com elitismo (1)"], el["H: sem elitismo"]
S += [P("5. Análise de sensibilidade", h1),
      P(f"Cada cenário foi executado {R['n_exec']} vezes (sementes diferentes), por 100 gerações, sem parada por "
        f"estagnação. Considera-se que uma execução <i>convergiu</i> quando f(x) - 1,75 &lt; 10<super>-3</super>. "
        "As curvas mostram a média das 30 execuções."),
      P("5.1 Taxa de mutação (A: 1% × B: 5% × C: 20%)", h2), tab_grupo("mutacao"),
      P("* percentual das 30 execuções que atingiram f(x) - 1,75 &lt; 10<super>-3</super> em algum momento.", legenda),
      fig("figuras/sens_mutacao.png", 16.5), P("Figura 4 – Sensibilidade à taxa de mutação.", legenda),
      P(f"<b>Discussão.</b> A velocidade inicial é semelhante nos três casos (≈ 4 gerações para chegar a "
        f"10<super>-3</super> nas execuções que convergem), pois nessa fase a seleção e o cruzamento dominam. A diferença "
        f"está na <b>precisão final</b>: com p<sub>m</sub> = 1% e 5% a curva média estagna em ≈ 10<super>-2</super> "
        f"(erro médio em x de {num(A['erro_x_medio'], 3)} e {num(B['erro_x_medio'], 3)}), porque a população perde "
        f"diversidade (convergência prematura) e algumas execuções ficam presas em torno de x = 1,25 ou 1,75 "
        f"(erro de 0,25 em x, 0,0625 em f(x)); somente {A['taxa_convergencia'] * 100:.0f}% e "
        f"{B['taxa_convergencia'] * 100:.0f}% das execuções convergiram. Com p<sub>m</sub> = 20% todas convergiram e o "
        f"refinamento continua ao longo das gerações, chegando a erro médio em x de {sci(C['erro_x_medio'])} e em f(x) "
        f"de {sci(C['erro_f_medio'])}. O custo é a <b>aptidão média</b> da população, que cai para ≈ 0,15 (contra ≈ 0,35 "
        f"em A), pois a mutação alta continuamente gera indivíduos ruins: o elitismo preserva o melhor, mas o restante "
        f"da população fica ruidoso. É o clássico equilíbrio entre exploração e refinamento."),
      P("5.2 Tamanho da população (D: 10 × E: 50 × F: 200)", h2), tab_grupo("populacao"),
      fig("figuras/sens_populacao.png", 16.5), P("Figura 5 – Sensibilidade ao tamanho da população.", legenda),
      P(f"<b>Discussão.</b> A população é o fator de maior impacto na confiabilidade. Com N = 10 apenas "
        f"{D['taxa_convergencia'] * 100:.0f}% das execuções convergiram (erro médio em x {num(D['erro_x_medio'], 3)}): "
        f"há pouca diversidade inicial e a população colapsa para uma região subótima. Com N = 50 chegam a "
        f"{E['taxa_convergencia'] * 100:.0f}% e com N = 200 a {F['taxa_convergencia'] * 100:.0f}%, com erro médio em x "
        f"de {sci(F['erro_x_medio'])} e convergência em ≈ {num(F['ger_conv_media'], 1)} geração. Populações maiores "
        f"convergem em menos gerações e com mais precisão, ao custo de mais avaliações da função (N × gerações)."),
      P("5.3 Elitismo (G: com × H: sem)", h2), tab_grupo("elitismo"),
      fig("figuras/sens_elitismo.png", 16.5), P("Figura 6 – Efeito do elitismo.", legenda),
      P(f"<b>Discussão.</b> Neste problema simples (unimodal, uma variável) a diferença final é pequena "
        f"(erro médio em f(x): {sci(G['erro_f_medio'])} com elitismo contra {sci(H['erro_f_medio'])} sem). Como o "
        f"experimento registra o melhor indivíduo visto em toda a execução, a ausência de elitismo é parcialmente "
        f"mascarada; mesmo assim, o elitismo garante a monotonicidade da curva do melhor indivíduo "
        f"({num(G['ger_conv_media'], 1)} contra {num(H['ger_conv_media'], 1)} gerações para convergir). Com apenas 30 "
        f"execuções a diferença não é conclusiva.")]

# ---------------- 6. Conclusões ----------------
S += [P("6. Resultados e conclusões", h1),
      P("O AG implementado encontrou o mínimo global x* = 1,5 (f = 1,75) com erro muito pequeno nas "
        "configurações adequadas, validando a modelagem (codificação binária de 24 bits, aptidão 1/(1+f), "
        "torneio, ponto único, bit-flip e elitismo). Principais observações:"),
      P("• Na fase inicial a convergência é rápida (poucas gerações) em qualquer configuração razoável; o "
        "gargalo é a <b>precisão final</b>, não a velocidade.<br/>"
        "• <b>Taxa de mutação</b>: valores baixos (1-5% por bit) levaram à convergência prematura em parte das "
        "execuções; 20% por bit deu o melhor resultado (100% de convergência, erro médio em f de ≈ 10<super>-7</super>), "
        "porém com aptidão média da população bem menor.<br/>"
        "• <b>População</b>: é o parâmetro mais determinante; N = 200 foi o mais robusto, N = 10 o menos.<br/>"
        "• <b>Elitismo</b>: efeito pequeno neste problema, mas é uma proteção barata e útil.<br/>"
        "• Limitação: a codificação binária padrão tem penhascos de Hamming (valores próximos em x podem ter "
        "cromossomos muito distantes), o que dificulta o refinamento fino; código de Gray ou codificação real "
        "com mutação gaussiana seriam alternativas naturais.<br/>"
        "• Trabalho futuro: mutação adaptativa (alta no início, decrescente depois) combinaria "
        "exploração e refinamento."),
      P("7. Reprodução", h1),
      P("O código-fonte (<font face='Courier'>algoritmo_genetico.py</font>, "
        "<font face='Courier'>experimentos.py</font>) está no repositório. Para reproduzir:"),
      Preformatted("pip install numpy matplotlib\npython algoritmo_genetico.py   # execucao unica\n"
                   "python experimentos.py         # analise de sensibilidade", codigo)]

doc.build(S, onFirstPage=lambda c, d: None, onLaterPages=rodape)
print("relatorio/Relatorio_TP06.pdf gerado")
