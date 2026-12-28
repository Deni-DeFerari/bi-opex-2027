"""Fondo de la página oculta «Guía de presentación» (fondo_09.png), a partir de fondo_08.png.

Uso: python "04. Formato/gen_fondo_guia.py"
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

D = Path(__file__).resolve().parent.parent / "BI OPEX 2027.Report/StaticResources/RegisteredResources"
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NAVY, YEL, WHITE, GREY = (29, 41, 53), (255, 184, 0), (255, 255, 255), (70, 84, 98)
CREMA, AMAR, ORO = (246, 243, 236), (242, 179, 0), (122, 90, 0)
F = ImageFont.truetype

im = Image.open(D / "fondo_08.png").convert("RGB")
d = ImageDraw.Draw(im)
d.rectangle((527, 18, 1084, 71), fill=NAVY)
d.text((805.5, 45), "Guía de presentación", font=F(B, 24), fill=WHITE, anchor="mm")
d.rectangle((230, 101, 1895, 130), fill=NAVY)
f = F(B, 13)
d.text((270, 106), "Sección", font=f, fill=YEL)
d.rectangle((270, 123, 270 + f.getlength("Sección"), 124), fill=YEL)
d.rectangle((188, 193, 1919, 1079), fill=CREMA)
d.rectangle((206, 211, 222, 227), fill=AMAR)
d.text((234, 210), "USO INTERNO · PÁGINA OCULTA PARA LOS LECTORES", font=F(B, 15), fill=ORO)
d.rectangle((20, 1000, 182, 1076), fill=NAVY)
d.text((26, 1020), "09", font=F(B, 34), fill=GREY)
im.save(D / "fondo_09.png")
