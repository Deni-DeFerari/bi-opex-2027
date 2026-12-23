"""Fondo de la página «Ingresos y egresos» (fondo_08.png) y renumeración de las demás páginas.

Uso: python "04. Formato/gen_fondo_primera_vista.py"   (parte de fondo_07.png)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

D = Path(__file__).resolve().parent.parent / "BI OPEX 2027.Report/StaticResources/RegisteredResources"
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
NAVY, YEL, WHITE, GREY = (29, 41, 53), (255, 184, 0), (255, 255, 255), (70, 84, 98)
CREMA, NEGRO, AMAR, GRIS, ORO, TXT = (246, 243, 236), (27, 26, 23), (242, 179, 0), (154, 147, 136), (122, 90, 0), (107, 102, 94)
F = ImageFont.truetype


def numero(im, n):
    d = ImageDraw.Draw(im)
    d.rectangle((20, 1000, 182, 1076), fill=NAVY)
    d.text((26, 1020), n, font=F(B, 34), fill=GREY)


# orden actual de las páginas y su fondo
for archivo, n in {"fondo_01": "02", "fondo_02": "03", "fondo_03": "04", "fondo_07": "05",
                   "fondo_04": "06", "fondo_05": "07", "fondo_06": "08"}.items():
    im = Image.open(D / f"{archivo}.png").convert("RGB")
    numero(im, n)
    im.save(D / f"{archivo}.png")

im = Image.open(D / "fondo_07.png").convert("RGB")
d = ImageDraw.Draw(im)
d.rectangle((527, 18, 1084, 71), fill=NAVY)
t, f = "Ingresos y egresos", F(B, 24)
d.text((805.5, 45), t, font=f, fill=WHITE, anchor="mm")
d.rectangle((230, 101, 1895, 130), fill=NAVY)
f = F(B, 13)
for x, t in ((270, "Comparar con"), (508, "Abrir ingresos por"), (1106, "Abrir egresos por"),
             (1424, "Vicerrectoría / Dirección"), (1678, "Sede")):
    d.text((x, 106), t, font=f, fill=YEL)
    d.rectangle((x, 123, x + f.getlength(t), 124), fill=YEL)
d.rectangle((188, 193, 1919, 1079), fill=CREMA)
d.rectangle((206, 211, 222, 227), fill=AMAR)
d.text((234, 210), "PRESUPUESTO OPERACIONAL 2027 · INSTITUTO PROFESIONAL · MM$", font=F(B, 15), fill=ORO)
x = 1520
for c, t in ((AMAR, "Aumento"), (GRIS, "Disminución"), (NEGRO, "Total")):
    d.rectangle((x, 212, x + 15, 227), fill=c)
    d.text((x + 22, 211), t, font=F(R, 14), fill=TXT)
    x += 22 + F(R, 14).getlength(t) + 26
d.line((206, 581, 1898, 581), fill=(217, 212, 201), width=1)
d.text((206, 1053), "Egresos en positivo: aumento = mayor gasto. El eje vertical no parte de cero. "
       "Beca Materiales y Plan Estratégico son provisiones centrales.", font=F(R, 13), fill=TXT)
numero(im, "01")
im.save(D / "fondo_08.png")
