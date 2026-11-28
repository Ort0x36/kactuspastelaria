"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib, math, sys
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
sys.path.insert(0, str(HERE))
from logo import LOGO
SITE = "https://kactuspastelaria.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Logo redesenhado em vetor (assets-src/logo.py), igual ao do Instagram.
MARCA = LOGO.replace('<svg ', '<svg role="img" aria-label="Kactus" ', 1).replace(' xmlns="http://www.w3.org/2000/svg"', '')

# Ícone: o T de cacto com o sol, no círculo laranja do perfil.
ICONE = ('<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48" fill="#F5852A"/>'
         '<circle cx="26" cy="27" r="9" fill="#FFD23F"/>'
         '<path d="M30 30 H70 A10 10 0 0 1 70 50 H60 V78 A10 10 0 0 1 40 78 V50 H30 A10 10 0 0 1 30 30Z" fill="#76AE3E" stroke="#3F6E22" stroke-width="3.5" stroke-linejoin="round"/>'
         '<path d="M50 52 V74" stroke="#5E9530" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
         '<path d="M14 84 H86" stroke="#6A2C0C" stroke-width="3" stroke-linecap="round" opacity=".6"/></svg>')

def borda_pastel(ondas_x=26, ondas_y=18, amp=0.014, r=0.08, n=900):
    """Contorno de pastel: retângulo arredondado com a borda 'garfada' (ondinhas), em objectBoundingBox."""
    # perímetro de um retângulo arredondado de 0..1, com a onda empurrando para dentro
    pts = []
    def ponto(t):
        # percorre 4 lados + 4 cantos parametrizado por comprimento
        L = [1 - 2*r, math.pi*r/2] * 4
        tot = sum(L); s = t * tot
        segs = [((r, 0), (1 - r, 0)), ('c', (1 - r, r), -math.pi/2), ((1, r), (1, 1 - r)), ('c', (1 - r, 1 - r), 0),
                ((1 - r, 1), (r, 1)), ('c', (r, 1 - r), math.pi/2), ((0, 1 - r), (0, r)), ('c', (r, r), math.pi)]
        for i, seg in enumerate(segs):
            if s <= L[i] or i == 7:
                f = min(s / L[i], 1)
                if seg[0] == 'c':
                    (cx, cy), a0 = seg[1], seg[2]; a = a0 + f*math.pi/2
                    return cx + r*math.cos(a), cy + r*math.sin(a), (math.cos(a), math.sin(a)), i
                (x0, y0), (x1, y1) = seg
                nx, ny = {0: (0, -1), 2: (1, 0), 4: (0, 1), 6: (-1, 0)}[i]
                return x0 + (x1 - x0)*f, y0 + (y1 - y0)*f, (nx, ny), i
            s -= L[i]
    for k in range(n):
        x, y, (nx, ny), lado = ponto(k / n)
        w = (ondas_x if lado in (0, 4) else ondas_y)
        onda = amp * (1 - abs(math.sin(math.pi * w * k / n * 4))) ** 1.5
        x = min(max(x - nx*onda - nx*amp*0.2, 0), 1); y = min(max(y - ny*onda - ny*amp*0.2, 0), 1)
        pts.append(f"{x:.4f} {y:.4f}")
    return "M" + " L".join(pts) + "Z"

I = {
 "MARCA": MARCA,
 "ICONE": ICONE,
 "BORDA": borda_pastel(),
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
 "BAG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M5 8h14l-1.2 12.2a1 1 0 0 1-1 .8H7.2a1 1 0 0 1-1-.8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
 "ROO": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="6" cy="17" r="3"/><circle cx="18" cy="17" r="3"/><path d="M6 17l4-8h5l3 8M9 9H6M14 5h3l1 4"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
svg_arquivo = lambda s: s.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', '')
(SITE_DIR / "favicon.svg").write_text(svg_arquivo(ICONE), encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(LOGO, encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
