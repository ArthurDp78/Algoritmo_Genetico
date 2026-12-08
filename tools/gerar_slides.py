"""Gera slides/Apresentacao_TP06.pptx a partir de resultados/resultados.json e figuras/."""
import json, os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from PIL import Image

R = json.load(open("resultados/resultados.json", encoding="utf-8"))
AZUL, CINZA = RGBColor(0x1F, 0x3A, 0x5F), RGBColor(0x40, 0x40, 0x40)
NOMES = "Arthur Soares Marques e Guilherme Lirio Miranda"
LINK = "[INSERIR LINK DO VÍDEO]"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
vazio = prs.slide_layouts[6]


def texto(sl, txt, x, y, w, h, tam=20, negrito=False, cor=CINZA, alinha=None):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    linhas = txt if isinstance(txt, list) else [txt]
    for i, l in enumerate(linhas):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = l
        p.font.size, p.font.bold, p.font.color.rgb = Pt(tam), negrito, cor
        p.space_after = Pt(8)
        if alinha:
            p.alignment = alinha
    return tb


def slide(titulo):
    sl = prs.slides.add_slide(vazio)
    barra = sl.shapes.add_shape(1, 0, 0, prs.slide_width, Inches(1.1))
    barra.fill.solid()
    barra.fill.fore_color.rgb = AZUL
    barra.line.fill.background()
    texto(sl, titulo, 0.5, 0.2, 12.3, 0.8, 30, True, RGBColor(255, 255, 255))
    return sl


def imagem(sl, path, x, y, w=None, h=None):
    iw, ih = Image.open(path).size
    if w and not h:
        h = w * ih / iw
    if h and not w:
        w = h * iw / ih
    sl.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))


def tabela(sl, dados, x, y, w, tam=14):
    lin, col = len(dados), len(dados[0])
    t = sl.shapes.add_table(lin, col, Inches(x), Inches(y), Inches(w), Inches(0.45 * lin)).table
    for i, row in enumerate(dados):
        for j, v in enumerate(row):
            c = t.cell(i, j)
            c.text = str(v)
            for p in c.text_frame.paragraphs:
                p.font.size = Pt(tam)
    return t


def sci(v):
    return f"{v:.1e}".replace(".", ",")


# 1 Capa
sl = prs.slides.add_slide(vazio)
fundo = sl.shapes.add_shape(1, 0, 0, prs.slide_width, prs.slide_height)
fundo.fill.solid(); fundo.fill.fore_color.rgb = AZUL; fundo.line.fill.background()
B = RGBColor(255, 255, 255)
texto(sl, "Algoritmo Genético", 0.8, 2.0, 11.5, 1.2, 54, True, B)
texto(sl, "Minimização de f(x) = x² - 3x + 4 em [-10, 20]", 0.8, 3.4, 11.5, 0.8, 28, False, B)
texto(sl, ["GCC 128 - Inteligência Artificial · TP06", NOMES, f"Vídeo: {LINK}"], 0.8, 5.0, 11.5, 1.8, 18, False, B)

# 2 Problema
sl = slide("O problema")
texto(sl, ["• Encontrar o mínimo global de f(x) = x² - 3x + 4",
           "• Espaço de busca: x ∈ [-10, 20]",
           "• Gabarito analítico: f'(x) = 2x - 3 = 0  →  x* = 1,5 ; f(x*) = 1,75",
           "• Objetivo: mostrar que um AG, sem usar derivadas, chega a esse ponto",
           "• Avaliação: erro em x, erro em f(x) e taxa de convergência em 30 execuções"],
      0.6, 1.5, 6.3, 5, 20)
imagem(sl, "figuras/funcao.png", 7.2, 1.7, w=5.6)

# 3 Modelagem
sl = slide("Modelagem do AG")
texto(sl, ["• Codificação: binária, 24 bits → x = -10 + inteiro/(2²⁴-1)·30 (resolução ≈ 1,8e-6)",
           "• População inicial: bits aleatórios (uniforme no espaço de busca)",
           "• Aptidão: fitness(x) = 1/(1 + f(x))  — menor f ⇒ maior aptidão; máximo em x* (≈ 0,3636)",
           "• Seleção: torneio (k = 3)",
           "• Cruzamento: ponto único, p_c = 0,8",
           "• Mutação: bit-flip por bit, p_m (variável nos testes)",
           "• Elitismo: 1 indivíduo",
           "• Parada: máx. de gerações e/ou 30 gerações sem melhora"],
      0.6, 1.4, 12.2, 5.8, 22)

# 4 Parâmetros
sl = slide("Parâmetros")
tabela(sl, [["Parâmetro", "Valor base", "Variações"],
            ["População", "50", "10 / 50 / 200"],
            ["Gerações", "100", "-"],
            ["p_c (cruzamento)", "0,8", "-"],
            ["p_m (mutação, por bit)", "0,01", "0,01 / 0,05 / 0,20"],
            ["Torneio", "k = 3", "-"],
            ["Elitismo", "1", "com / sem"],
            ["Execuções por cenário", "30 sementes fixas", "-"]],
       1.5, 1.7, 10.3, 20)

# 5 Execução única
sl = slide("Execução de referência (seed 42)")
imagem(sl, "figuras/execucao_unica.png", 0.4, 1.5, h=4.5)
texto(sl, ["Parou na geração 65 (estagnação)", "x = 1,4844  (real 1,5)", "f(x) = 1,75024  (real 1,75)",
           "Erro em x ≈ 1,6e-2"], 8.7, 2.0, 4.4, 3.5, 20)

# 6 Convergência
sl = slide("Convergência da população")
imagem(sl, "figuras/populacao.png", 0.4, 1.8, w=12.5)
texto(sl, "A nuvem inicial espalhada em [-10, 20] se concentra em torno de x = 1,5 em poucas gerações.",
      0.6, 5.2, 12, 1, 20)

mu, po, el = R["grupos"]["mutacao"], R["grupos"]["populacao"], R["grupos"]["elitismo"]


def linhas(g):
    out = [["Cenário", "Erro médio x", "Erro médio f", "Convergiu"]]
    for rot, s in g.items():
        out.append([rot, sci(s["erro_x_medio"]), sci(s["erro_f_medio"]), f'{s["taxa_convergencia"] * 100:.0f}%'])
    return out


# 7 Mutação
sl = slide("Sensibilidade: taxa de mutação")
imagem(sl, "figuras/sens_mutacao.png", 0.4, 1.3, w=8.4)
tabela(sl, linhas(mu), 0.4, 4.7, 8.4, 13)
texto(sl, ["• pm baixa (1-5%): converge rápido, mas estagna (convergência prematura)",
           "• pm = 20%: 100% de convergência, erro em f ≈ 1e-7",
           "• Preço: aptidão média da população bem menor"], 9.0, 1.5, 4.1, 5.5, 17)

# 8 População
sl = slide("Sensibilidade: tamanho da população")
imagem(sl, "figuras/sens_populacao.png", 0.4, 1.3, w=8.4)
tabela(sl, linhas(po), 0.4, 4.7, 8.4, 13)
texto(sl, ["• N = 10: só 30% convergem (pouca diversidade)",
           "• N = 200: 100% e ≈ 1 geração",
           "• Mais indivíduos = mais avaliações por geração"], 9.0, 1.5, 4.1, 5.5, 17)

# 9 Elitismo
sl = slide("Sensibilidade: elitismo")
imagem(sl, "figuras/sens_elitismo.png", 0.4, 1.3, w=8.4)
tabela(sl, linhas(el), 0.4, 4.7, 8.4, 13)
texto(sl, ["• Efeito pequeno neste problema simples (unimodal)",
           "• Garante que a melhor aptidão nunca piora",
           "• Diferença não conclusiva com 30 execuções"], 9.0, 1.5, 4.1, 5.5, 17)

# 10 Conclusões
sl = slide("Conclusões")
texto(sl, ["• O AG encontrou x* = 1,5 e f = 1,75 com erro da ordem de 1e-4 a 1e-7 nas melhores configurações",
           "• A convergência inicial é rápida; o desafio é a precisão final",
           "• Mutação alta (20%) e população grande (200) foram as configurações mais robustas",
           "• Mutação baixa e população pequena: convergência prematura (presos perto de x = 1,25 / 1,75)",
           "• Limitação: codificação binária tem 'penhascos de Hamming' → código de Gray ou codificação real",
           "• Futuro: mutação adaptativa (alta no início, decrescente depois)"],
      0.6, 1.5, 12.2, 5.5, 22)

os.makedirs("slides", exist_ok=True)
prs.save("slides/Apresentacao_TP06.pptx")
print("slides/Apresentacao_TP06.pptx gerado")
