"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
SELO = (HERE / "logo-selo.svg").read_text()
NOME = (HERE / "logo-nome.svg").read_text().replace('fill="#111"', 'fill="#F6F0E8"')
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Literata:ital,opsz,wght@0,7..72,700;1,7..72,500&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:radial-gradient(ellipse 70% 90% at 85% 50%,#1C2440 0%,#0F0D0C 65%);font-family:Inter,sans-serif;color:#F6F0E8;position:relative}}
.txt{{position:absolute;left:64px;top:62px;width:600px}}
.marca{{display:flex;align-items:center;gap:22px}}
.marca .s{{width:118px;height:118px}} .marca .s svg{{width:100%;height:100%}}
.marca .n{{width:400px}} .marca .n svg{{width:100%;height:auto;display:block}}
.marca small{{display:block;margin-top:10px;font-size:17px;letter-spacing:.42em;color:#B9AEA2}}
h1{{font-family:Literata,serif;font-size:58px;line-height:1.08;margin-top:56px;font-weight:700}}
h1 em{{font-style:italic;font-weight:500;color:#F2C9C2}}
.selos{{display:flex;gap:14px;margin-top:34px}}
.selos span{{background:rgba(246,240,232,.08);border:1px solid #3A332E;border-radius:999px;padding:10px 18px;font-size:21px;font-weight:500;white-space:nowrap}}
.selos b{{color:#F0B44C}}
.foto{{position:absolute;right:56px;top:55px;width:520px;height:520px;border-radius:50%;overflow:hidden;border:8px solid #0F0D0C;box-shadow:0 0 0 2px #BC2318}}
.foto img{{width:100%;height:100%;object-fit:cover;object-position:50% 22%}}
.faixa{{position:absolute;left:0;right:0;bottom:0;height:14px;background:#BC2318}}
</style></head><body>
<div class="txt"><div class="marca"><div class="s">{SELO}</div><div><div class="n">{NOME}</div><small>MASSAGE THERAPY</small></div></div>
<h1>Massage on Sackville Place, <em>Dublin 1</em></h1>
<div class="selos"><span><b>&#9733;</b> 4.9 · 252 Google reviews</span><span>133 Goldie reviews</span></div></div>
<div class="foto"><img src="{IMG}/arthur-hands.jpg"></div><div class="faixa"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
