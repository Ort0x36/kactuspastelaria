"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande, frase do que é, foto do pastel (do Instagram da loja), selos verdadeiros (Google 4,9, horário)."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE))
from logo import LOGO
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Lilita+One&family=Rubik:wght@500;600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;font-family:Rubik,sans-serif;color:#3B1603;
 background:linear-gradient(180deg,#FFC277 0%,#FFA54F 55%,#F5852A 100%);position:relative}}
.sol{{position:absolute;left:70px;top:-50px;width:190px;height:190px;border-radius:50%;background:#FFD23F;box-shadow:0 0 0 26px rgba(255,210,63,.25)}}
.duna{{position:absolute;left:0;right:0;bottom:0;height:140px;background:#D9661A;clip-path:path("M0 50 C240 10 480 60 720 30 C960 0 1080 40 1200 20 V140 H0Z")}}
.chao{{position:absolute;left:0;right:0;bottom:0;height:34px;background:#6A2C0C}}
.logo{{position:absolute;left:54px;top:70px;width:560px}}
.logo svg{{width:100%;height:auto;display:block}}
h1{{position:absolute;left:62px;top:290px;width:560px;font-family:'Lilita One';font-weight:400;font-size:58px;line-height:1.05;color:#6A2C0C}}
.selos{{position:absolute;left:62px;top:440px;display:flex;gap:14px}}
.selo{{background:#FFF4E2;border:3px solid #6A2C0C;border-radius:999px;padding:10px 20px;font-weight:600;font-size:24px;box-shadow:0 5px 0 #6A2C0C}}
.selo b{{font-family:'Lilita One';font-weight:400;font-size:28px;color:#6A2C0C}}
.foto{{position:absolute;right:40px;top:96px;width:520px;transform:rotate(-5deg);filter:drop-shadow(0 18px 20px rgba(59,22,3,.4))}}
.foto img{{width:100%;display:block;border-radius:46px;border:6px solid #FFF4E2}}
.end{{position:absolute;right:56px;bottom:52px;font-weight:600;font-size:24px;color:#FFF4E2;background:#6A2C0C;padding:8px 18px;border-radius:14px}}
</style></head><body>
<div class="duna"></div><div class="chao"></div>
<div class="logo">{LOGO}</div>
<h1>Brazilian pastel, coxinha and açaí</h1>
<div class="selos"><span class="selo"><b>4.9</b> on Google</span><span class="selo">Every day 2pm to 10pm</span></div>
<div class="foto"><img src="{IMG}/pastel-queijo.jpg"></div>
<div class="end">5 Ormond Quay Upper, Dublin 7</div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
