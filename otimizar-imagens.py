"""Converte os mockups de assets/originais/ em WebP otimizado (640 e 1200 px) em assets/img/.

Nomes esperados em assets/originais/ (png, jpg, jpeg ou webp):
  hero            -> caixa + guia + cartas (topo da página)
  carta           -> mão segurando a carta "OBSERVA."
  caja            -> caixinha (kit)
  guia            -> guia aberto
  lee-primero     -> documento "LEE PRIMERO"
  caja-creadora   -> caixinha (seção "Sobre la creadora")
  consejo         -> (opcional) imagem da seção "Un consejo en el momento justo";
                     se não existir, usa a imagem "hero".

Uso:  python otimizar-imagens.py
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "assets" / "originais"
DST = ROOT / "assets" / "img"
NAMES = ["hero", "carta", "caja", "guia", "lee-primero", "caja-creadora", "consejo"]
FALLBACK = {"consejo": "hero", "caja-creadora": "caja"}
EXTS = [".png", ".jpg", ".jpeg", ".webp"]


def find(name):
    for ext in EXTS:
        p = SRC / f"{name}{ext}"
        if p.exists():
            return p
    return None


DST.mkdir(parents=True, exist_ok=True)
for name in NAMES:
    src = find(name) or (find(FALLBACK[name]) if name in FALLBACK else None)
    if not src:
        print(f"FALTA: {name}")
        continue
    im = Image.open(src).convert("RGB")
    for width in (640, 1200):
        w = min(width, im.width)
        h = round(im.height * w / im.width)
        out = DST / f"{name}-{width}.webp"
        im.resize((w, h), Image.LANCZOS).save(out, "WEBP", quality=80, method=6)
        print(f"ok  {out.relative_to(ROOT)}  {w}x{h}  {out.stat().st_size // 1024} KB")
