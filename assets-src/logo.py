"""Logo KACTUS em vetor: letras em curvas da Lilita One (OFL, fontes-logo/) + cacto do T, sol, nuvens, cactos e agave desenhados, como no logo do Instagram."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
f=TTFont(str(__import__("pathlib").Path(__file__).resolve().parent/"fontes-logo"/"LilitaOne-Regular.ttf")); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
def word(s, x0, y0, size, track=0):
    sc=size/upm; x=x0; out=[]
    for ch in s:
        g=cmap[ord(ch)]; pen=SVGPathPen(gs)
        tp=TransformPen(pen,(sc,0,0,-sc,x,y0)); gs[g].draw(tp)
        out.append((ch, x, pen.getCommands())); x+=gs[g].width*sc+track
    return out, x

BR="#6A2C0C"; GR="#76AE3E"; GD="#3F6E22"; SUN="#FFD23F"
size=118; base=124
kac, x = word("KAC", 22, base, size, track=-2)
tx=x+2; tw=62
us, x2 = word("US", tx+tw+2, base, size, track=-2)
W=x2+44
def p(d, fill, extra=""): return f'<path d="{d}" fill="{fill}" {extra}/>'
letters="".join(p(d,BR) for _,_,d in kac+us)
# cactus T: arms bar + trunk, rounded, with spines
top=base-84
x0=tx-4; x1=tx+tw+4; cx=tx+tw/2; h=26; r=13; tl=cx-14; tr=cx+14; bot=base+2
Tpath=(f"M{x0+r:.1f} {top-2} H{x1-r:.1f} A{r} {r} 0 0 1 {x1-r:.1f} {top-2+h} H{tr:.1f} V{bot-14} "
       f"A14 14 0 0 1 {tl:.1f} {bot-14} V{top-2+h} H{x0+r:.1f} A{r} {r} 0 0 1 {x0+r:.1f} {top-2}Z")
T=(f'<path d="{Tpath}" fill="{GR}" stroke="{GD}" stroke-width="3" stroke-linejoin="round"/>'
   f'<g stroke="{GD}" stroke-width="2" stroke-linecap="round" fill="none">'
   + "".join(f'<path d="M{cx-6+(i%2)*12:.1f} {top+34+i*13} l{-4 if i%2==0 else 4} -3"/>' for i in range(5))
   + "".join(f'<path d="M{tx+6+i*14:.1f} {top+3} l-2 -4"/>' for i in range(5))
   + "".join(f'<path d="M{x+0:.1f} {top+14} l{d} -2"/>' for x,d in [(x0+6,-4),(x1-6,4)])
   + '</g>'
   f'<path d="M{cx-4:.1f} {top+30} v{base-top-40}" stroke="#5E9530" stroke-width="3" stroke-linecap="round" fill="none" opacity=".7"/>')
sx=us[1][1]  # S x
mini=(f'<g fill="{BR}"><rect x="{sx+30:.1f}" y="{top-30}" width="10" height="30" rx="5"/>'
      f'<path d="M{sx+30:.1f} {top-12} h-6 a4 4 0 0 1 -4 -4 v-8 a3 3 0 0 1 6 0 v6 h4z"/>'
      f'<path d="M{sx+40:.1f} {top-16} h6 v-8 a3 3 0 0 1 6 0 v10 a4 4 0 0 1 -4 4 h-8z"/></g>')
sun=(f'<g><circle cx="74" cy="22" r="13" fill="{SUN}"/><g stroke="{SUN}" stroke-width="3" stroke-linecap="round">'
     + "".join(f'<path d="M{74+19*__import__("math").cos(a):.1f} {22+19*__import__("math").sin(a):.1f} L{74+25*__import__("math").cos(a):.1f} {22+25*__import__("math").sin(a):.1f}"/>' for a in [i*0.785 for i in range(8)])
     + '</g></g>')
cloud=f'<path d="M150 30 a9 9 0 0 1 8 -11 a12 12 0 0 1 22 -2 a8 8 0 0 1 10 9 a6 6 0 0 1 -1 4z" fill="#FFF7EA"/>'
cloud2=f'<path d="M{W-150} 36 a9 9 0 0 1 8 -11 a12 12 0 0 1 22 -2 a8 8 0 0 1 10 9 a6 6 0 0 1 -1 4z" fill="#FFF7EA"/>'
ground=(f'<path d="M8 {base+12} H{W-8}" stroke="{BR}" stroke-width="2.5" stroke-linecap="round" opacity=".55"/>'
        f'<path d="M{W*0.25:.0f} {base+12} q14 -12 28 0z M{W*0.68:.0f} {base+12} q12 -10 24 0z" fill="#A2512A"/>')
lc=(f'<g fill="{GR}" stroke="{GD}" stroke-width="2"><rect x="10" y="{base-26}" width="10" height="38" rx="5"/>'
    f'<path d="M10 {base-6} h-5 a3 3 0 0 1 -3 -3 v-9 a2.5 2.5 0 0 1 5 0 v7 h3z"/><path d="M20 {base-10} h5 v-8 a2.5 2.5 0 0 1 5 0 v10 a3 3 0 0 1 -3 3 h-7z"/></g>')
ag=(f'<g fill="{GR}" stroke="{GD}" stroke-width="1.5" stroke-linejoin="round"><path d="M{W-34} {base+12} l-14 -22 l18 16 l2 -28 l6 28 l14 -18 l-8 24z"/></g>')
svg=f'<svg viewBox="0 0 {W:.0f} 150" xmlns="http://www.w3.org/2000/svg">{sun}{cloud}{cloud2}{ground}{lc}{ag}{letters}{T}{mini}</svg>'
LOGO = svg
