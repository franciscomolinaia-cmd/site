"""Gera as imagens do site a partir de materiais/fotos-originais.

Só recorta, redimensiona e converte; não altera o conteúdo das fotos.
Uso: python ferramentas/gerar-imagens.py   (requer Pillow com suporte a AVIF)
"""
from pathlib import Path
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
ORIGEM = RAIZ / "materiais" / "fotos-originais"
DESTINO = RAIZ / "assets" / "images"

# nome final: (foto, recorte esquerda/topo/direita/base ou None)
IMAGENS = {
    "recepcao-logo": ("17", (75, 185, 900, 725)),       # exclui os QR codes
    "espera-poltronas": ("03", None),
    "recepcao-espelho": ("18", None),
    "consultorio-amplo": ("02", None),
    "consultorio-mesa": ("04", None),
    "consultorio-bancada": ("19", None),
    "sala-atendimento": ("06", None),
    "parede-pedra": ("12", (350, 185, 1200, 790)),      # exclui a marca de terceiro
    "deck-madeira": ("05", None),
    "cafe-detalhe": ("13", (255, 880, 930, 1386)),      # exclui os certificados
    "cafe-ambiente": ("01", None),
    "porta-1617": ("07", None),
}
LARGURAS = (480, 800, 1200)

DESTINO.mkdir(parents=True, exist_ok=True)
for nome, (foto, recorte) in IMAGENS.items():
    img = Image.open(ORIGEM / f"{foto}.jpg").convert("RGB")
    if recorte:
        img = img.crop(recorte)
    larguras = sorted({min(l, img.width) for l in LARGURAS})
    for l in larguras:
        r = img.resize((l, round(img.height * l / img.width)), Image.LANCZOS)
        r.save(DESTINO / f"{nome}-{l}.avif", quality=58)
        r.save(DESTINO / f"{nome}-{l}.webp", quality=76, method=6)
    reserva = 800 if 800 in larguras else larguras[-1]
    r = img.resize((reserva, round(img.height * reserva / img.width)), Image.LANCZOS)
    r.save(DESTINO / f"{nome}-{reserva}.jpg", quality=78, optimize=True, progressive=True)
    print(nome, img.size, larguras)
