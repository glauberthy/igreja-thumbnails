#!/usr/bin/env python3
"""
Gera os fundos dos cultos nos formatos do Instagram, com a mesma receita do
gerar_fundos.py (gradiente, brilho, escurecimento à esquerda, vinheta, grão):

  4:5   1080x1350  post do feed
  9:16  1080x1920  story, capa de Reels e Shorts

Só o enquadramento muda em relação à thumbnail: o brilho vai para trás do
rosto do pastor em cada formato, e o lado esquerdo continua mais escuro para
o título. É o que o manual de identidade (identidade/BRIEFING_CLAUDE_DESIGN.md,
seção 5.3) pede: post, story e Reels de cada culto com o mesmo fundo da
thumbnail.

A Ceia não tem fundo pronto: a thumbnail foi montada à mão (gradiente vinho +
fundos/ceia/pao_e_vinho.png). Aqui a foto entra tingida e esmaecida para a
esquerda, e a Ceia sai também em 16:9.

Uso:  python3 gerar_fundos_formatos.py            (todos os cultos)
      python3 gerar_fundos_formatos.py ceia       (só um culto)
Saída: fundos/<culto>/<fundo>_4x5.png e <fundo>_9x16.png
"""

import math
import os
import sys

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter

import gerar_fundos as gf

AQUI = os.path.dirname(os.path.abspath(__file__))

# Fundo em uso por culto, conferido olhando as thumbs_finais/ (seção 5.3).
RECEITAS = {
    "matutino": gf.CULTOS["matutino"][0],   # matutino_01_verde_amarelo
    "noturno": gf.CULTOS["noturno"][0],     # noturno_01_verde_profundo
    "oracao": gf.CULTOS["oracao"][4],       # oracao_05_verde_dourado
    "ceia": gf.CULTOS["ceia"][0],           # ceia_01_vinho (+ foto)
}

# sufixo: (tamanho, onde fica o rosto do pastor em fração da largura/altura).
# As posições batem com o componente Culto.dc.html do canvas do manual.
FORMATOS = {
    "16x9": ((1280, 720), (0.72, 0.38)),
    "4x5": ((1080, 1350), (0.70, 0.50)),
    "9x16": ((1080, 1920), (0.70, 0.58)),
}


def linear(stops, angle, w, h):
    """Igual ao gf.linear_gradient, mas com a grade na proporção do formato
    (a original é fixa em 160x90, o que entorta o ângulo no vertical)."""
    gw = 160
    gh = max(2, round(gw * h / w))
    small = Image.new("RGB", (gw, gh))
    px = small.load()
    ang = math.radians(angle)
    dx, dy = math.cos(ang), math.sin(ang)
    projs = [x * dx + y * dy for x in (0, gw - 1) for y in (0, gh - 1)]
    pmin, pmax = min(projs), max(projs)
    for y in range(gh):
        for x in range(gw):
            t = (x * dx + y * dy - pmin) / (pmax - pmin)
            px[x, y] = gf.grad_color(stops, t)
    return small.resize((w * gf.SS, h * gf.SS), Image.BICUBIC)


def brilho(base, centro, raio, cor, forca):
    """Igual ao gf.radial_glow, com a grade na proporção do formato (senão o
    brilho vira elipse esticada no vertical)."""
    w, h = base.size
    gw = 160
    gh = max(2, round(gw * h / w))
    mask = Image.new("L", (gw, gh))
    px = mask.load()
    cx, cy, r = centro[0] * gw, centro[1] * gh, raio * gw
    for y in range(gh):
        for x in range(gw):
            v = max(0.0, 1.0 - math.hypot(x - cx, y - cy) / r)
            px[x, y] = int(255 * gf.smooth(v) * forca)
    mask = mask.resize(base.size, Image.BICUBIC)
    return Image.composite(Image.new("RGB", base.size, cor), base, mask)


def foto_ceia(base, rosto):
    """Pão e cálice atrás do pastor, escurecidos e sumindo para a esquerda
    (onde fica o texto), com as bordas da foto desfocadas."""
    w, h = base.size
    foto = Image.open(os.path.join(AQUI, "fundos/ceia/pao_e_vinho.png")).convert("RGB")
    alvo_h = int(h * (0.95 if w > h else 0.55))
    foto = foto.resize((int(foto.width * alvo_h / foto.height), alvo_h), Image.LANCZOS)
    foto = ImageEnhance.Brightness(foto).enhance(0.72)
    # o cálice fica à esquerda do rosto, como na thumb pronta
    x0 = int(rosto[0] * w - foto.width * 0.75)
    y0 = int(rosto[1] * h - foto.height * 0.45)
    camada = base.copy()
    camada.paste(foto, (x0, y0))

    faixa = Image.new("L", (256, 1))
    p = faixa.load()
    for x in range(256):
        t = x / 255
        p[x, 0] = int(210 * gf.smooth(max(0.0, min(1.0, (t - 0.35) / 0.35))))
    mascara = faixa.resize((w, h), Image.BICUBIC)

    borda = Image.new("L", (w, h), 0)
    mx, my = foto.width * 0.10, foto.height * 0.12
    ImageDraw.Draw(borda).ellipse((x0 + mx, y0 + my, x0 + foto.width - mx,
                                   y0 + foto.height - my), fill=255)
    borda = borda.filter(ImageFilter.GaussianBlur(foto.width * 0.08))
    return Image.composite(camada, base, ImageChops.multiply(mascara, borda))


def gerar(culto, sufixo):
    (w, h), rosto = FORMATOS[sufixo]
    r = RECEITAS[culto]
    base = linear(r["stops"], r["angle"], w, h)
    nome = r["name"]
    if culto == "ceia":
        base = foto_ceia(base, rosto)
        nome += "_foto"
    if r.get("glow"):
        _, raio, cor, forca = r["glow"]
        base = brilho(base, rosto, raio, cor, forca)
    base = base.convert("RGBA")
    gf.darken_side(base, "left", max_alpha=r.get("text_alpha", 48))
    gf.vignette(base)
    final = base.convert("RGB").resize((w, h), Image.LANCZOS)
    final = gf.add_grain(final)
    out_dir = os.path.join(gf.OUT, culto)
    os.makedirs(out_dir, exist_ok=True)
    caminho = os.path.join(out_dir, f"{nome}_{sufixo}.png")
    final.save(caminho, optimize=True)
    print("ok:", caminho)


if __name__ == "__main__":
    pedidos = [a for a in sys.argv[1:] if a in RECEITAS] or list(RECEITAS)
    for culto in pedidos:
        for sufixo in ("4x5", "9x16"):
            gerar(culto, sufixo)
        if culto == "ceia":
            gerar(culto, "16x9")
