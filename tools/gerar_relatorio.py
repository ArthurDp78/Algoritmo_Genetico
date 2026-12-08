"""Gera relatorio/Relatorio_TP06.pdf (1 pagina A4, 2 colunas) a partir de resultados/resultados.json."""
import json, os
from PIL import Image as PI
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, FrameBreak, Paragraph,
                                Spacer, Image, Table, TableStyle)

NOMES = "Arthur Soares Marques e Guilherme Lirio Miranda"
LINK_VIDEO = "[INSERIR LINK DO VÍDEO]"

R = json.load(open("resultados/resultados.json", encoding="utf-8"))
AZ = colors.HexColor("#1f3a5f")
corpo = ParagraphStyle("c", fontName="Helvetica", fontSize=8, leading=9.6, alignment=TA_JUSTIFY, spaceAfter=2)
h = ParagraphStyle("h", parent=corpo, fontName="Helvetica-Bold", fontSize=8.6, leading=10, textColor=AZ,
                   spaceBefore=3, spaceAfter=1.5, alignment=0)
tit = ParagraphStyle("t", parent=corpo, fontName="Helvetica-Bold", fontSize=14, leading=17, alignment=TA_CENTER, textColor=AZ)
sub = ParagraphStyle("s", parent=corpo, fontSize=8, leading=10, alignment=TA_CENTER)
leg = ParagraphStyle("l", parent=corpo, fontSize=6.2, leading=7, alignment=TA_CENTER, textColor=colors.grey, spaceAfter=2)


def P(t, s=corpo): return Paragraph(t, s)


def fig(path, w):
    iw, ih = PI.open(path).size
    return Image(path, width=w * cm, height=w * cm * ih / iw)


def tabela(dados, larg, fs=6.4):
    t = Table(dados, colWidths=[x * cm for x in larg], rowHeights=None)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .4, colors.grey), ("FONTSIZE", (0, 0), (-1, -1), fs),
                           ("ALIGN", (1, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
                           ("BACKGROUND", (0, 0), (-1, 0), AZ), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white)]))
    return t


def sci(v): return f"{v:.1e}".replace(".", ",")
def num(v, d=1): return f"{v:.{d}f}".replace(".", ",")


mu, po, el = R["grupos"]["mutacao"], R["grupos"]["populacao"], R["grupos"]["elitismo"]
linhas = [["Cenário", "Erro x", "Erro f(x)", "Convergiu", "Ger."]]
for g in (mu, po, el):
    for rot, s in g.items():
        linhas.append([rot, sci(s["erro_x_medio"]), sci(s["erro_f_medio"]),
                       f'{s["taxa_convergencia"] * 100:.0f}%', num(s["ger_conv_media"])])
A, B, C = mu["A: pm = 1%"], mu["B: pm = 5%"], mu["C: pm = 20%"]
D, E, F = po["D: pop = 10"], po["E: pop = 50"], po["F: pop = 200"]

CW = 9.0  # largura util da coluna (cm)
S = [P("Algoritmo Genético – Minimização de f(x) = x² - 3x + 4 em [-10, 20]", tit),
     P(f"GCC 128 – Inteligência Artificial · TP06 · <b>{NOMES}</b> · Vídeo: {LINK_VIDEO}", sub),
     FrameBreak(),
     P("1. Problema e modelagem", h),
     P("Mínimo analítico (f'(x) = 2x - 3 = 0): <b>x* = 1,5, f(x*) = 1,75</b>, usado como gabarito. "
       "<b>Codificação:</b> binária, 24 bits, decodificada linearmente para [-10, 20] (resolução ~1,8×10<super>-6</super>); "
       "população inicial com bits sorteados (uniforme no espaço de busca). "
       "<b>Aptidão:</b> fitness(x) = 1/(1 + f(x)); como f(x) >= 1,75 > 0, a aptidão está em (0, 1] e é máxima em x*: "
       "menor f implica maior aptidão (coerente com minimização). "
       "<b>Seleção:</b> torneio (k = 3). <b>Cruzamento:</b> ponto único, p<sub>c</sub> = 0,8. "
       "<b>Mutação:</b> bit-flip com probabilidade p<sub>m</sub> por bit. <b>Elitismo:</b> o melhor indivíduo passa intacto "
       "à geração seguinte. <b>Parada:</b> máximo de gerações e/ou 30 gerações sem melhora do melhor f (estagnação)."),
     P("2. Parâmetros", h),
     tabela([["Parâmetro", "Base", "Variações"],
             ["População (N)", "50", "10 / 50 / 200"],
             ["Gerações", "100", "-"],
             ["pc / torneio k", "0,8 / 3", "-"],
             ["pm (por bit)", "0,01", "0,01 / 0,05 / 0,20"],
             ["Elitismo", "1", "com (1) / sem (0)"],
             ["Execuções por cenário", "30 (sementes fixas)", "-"]], [3.4, 2.8, 2.8]),
     Spacer(1, 2),
     P("3. Execução de referência (seed 42)", h),
     fig("figuras/execucao_unica.png", 6.4),
     P("Fig. 1 – Melhor aptidão e aptidão média por geração.", leg),
     P("A população inicial tem aptidão média ~0,05; poucas gerações bastam para o melhor chegar perto da aptidão "
       "ótima (0,3636). Parou por estagnação na geração 65: <b>x = 1,4844, f(x) = 1,75024</b> (erro de 1,6×10<super>-2</super> "
       "em x e 2,4×10<super>-4</super> em f)."),
     P("4. Análise de sensibilidade", h),
     P("Cada cenário foi executado 30 vezes (100 gerações, sem parada por estagnação). Considera-se que a execução "
       "<i>convergiu</i> se f(x) - 1,75 &lt; 10<super>-3</super>. Colunas: erro médio em x, erro médio em f(x), % de execuções "
       "que convergiram e gerações médias até convergir."),
     tabela(linhas, [3.2, 1.4, 1.5, 1.6, 1.0], 6.2),
     FrameBreak(),
     fig("figuras/sens_mutacao.png", CW),
     P("Fig. 2 – Taxa de mutação (esq.: erro do melhor f, escala log; dir.: aptidão média).", leg),
     P(f"<b>Mutação (A: 1% x B: 5% x C: 20%).</b> A velocidade inicial é parecida nos três casos (~4 gerações para atingir "
       f"10<super>-3</super> quando convergem). A diferença é a <b>precisão final</b>: com 1% e 5% a população perde diversidade "
       f"(convergência prematura) e parte das execuções fica presa perto de x = 1,25 ou 1,75 (erro de 0,0625 em f); só "
       f"{A['taxa_convergencia'] * 100:.0f}% e {B['taxa_convergencia'] * 100:.0f}% convergem (erro médio em x de {sci(A['erro_x_medio'])} "
       f"e {sci(B['erro_x_medio'])}). Com 20%, 100% convergem e o refinamento continua: erro médio em x de "
       f"{sci(C['erro_x_medio'])} e em f de {sci(C['erro_f_medio'])}. O custo é a aptidão média da população (~0,15 contra ~0,35), "
       f"pois a mutação alta gera muitos indivíduos ruins – equilíbrio entre exploração e refinamento."),
     fig("figuras/sens_populacao.png", CW),
     P("Fig. 3 – Tamanho da população.", leg),
     P(f"<b>População (10 x 50 x 200).</b> É o fator de maior impacto na confiabilidade: com N = 10 só "
       f"{D['taxa_convergencia'] * 100:.0f}% convergem (pouca diversidade; erro em x de {sci(D['erro_x_medio'])}); com N = 50, "
       f"{E['taxa_convergencia'] * 100:.0f}%; com N = 200, {F['taxa_convergencia'] * 100:.0f}% em ~{num(F['ger_conv_media'])} geração "
       f"(erro em x de {sci(F['erro_x_medio'])}). Em troca, mais avaliações da função por geração."),
     P("<b>Elitismo.</b> Efeito pequeno neste problema unimodal e de uma variável (ver tabela); com 30 execuções a "
       "diferença não é conclusiva, mas o elitismo garante que a melhor aptidão nunca piora."),
     P("5. Conclusões", h),
     P("O AG encontrou o mínimo x* = 1,5 (f = 1,75) com erro de 10<super>-4</super> a 10<super>-7</super> nas melhores "
       "configurações. A convergência inicial é rápida; o desafio é a <b>precisão final</b>. Mutação alta (20%) e população "
       "grande (200) foram as mais robustas; mutação baixa e população pequena causam convergência prematura. "
       "Limitação: a codificação binária tem 'penhascos de Hamming' (x próximos com cromossomos distantes), o que dificulta "
       "o ajuste fino; código de Gray, codificação real ou mutação adaptativa (alta no início, decrescente depois) são "
       "melhorias naturais."),
     P("Código: <font face='Courier'>algoritmo_genetico.py</font> (AG) e <font face='Courier'>experimentos.py</font> "
       "(sensibilidade). Resultados reprodutíveis (sementes fixas).")]

M, TOPH, GAP = 1.0 * cm, 1.9 * cm, 0.5 * cm
W, H = A4
colw = (W - 2 * M - GAP) / 2
fr = [Frame(M, H - M - TOPH, W - 2 * M, TOPH, id="top", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0),
      Frame(M, M, colw, H - 2 * M - TOPH, id="e", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0),
      Frame(M + colw + GAP, M, colw, H - 2 * M - TOPH, id="d", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)]
os.makedirs("relatorio", exist_ok=True)
doc = BaseDocTemplate("relatorio/Relatorio_TP06.pdf", pagesize=A4, title="TP06 - Algoritmo Genético", author=NOMES)
doc.addPageTemplates([PageTemplate(id="p", frames=fr)])
doc.build(S)
print("relatorio/Relatorio_TP06.pdf gerado; paginas:", doc.page)
