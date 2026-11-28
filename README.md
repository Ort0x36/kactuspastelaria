# Kactus pastelaria · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - Em `build.py`: `SITE` (domínio real da Vercel), `OG_VER`, `PREVIEW` (noindex ligado na prévia).
  - Logo "KACTUS" em vetor em `assets-src/logo.py`: letras em curvas da Lilita One (`assets-src/fontes-logo/`, licença OFL) e o T de cacto, sol, nuvens, cactos e agave desenhados como no logo do Instagram.
  - `borda_pastel()` gera o recorte com borda "garfada" de pastel usado nas fotos (`clip-path:url(#borda-pastel)`).
- `python3 assets-src/make_og.py`: gera `og-image.jpg` (imagem do link no WhatsApp).
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Vazio na prévia. O Google mostra +353 83 093 0127, que vira `353830930127`; confirmar com a loja.
- Ideias principais:
  - céu do topo ao vivo: o sol do logo cruza o céu das 14h às 22h (hora de Dublin, `Europe/Dublin`), de noite aparecem lua e estrelas; o status "Open now" segue o mesmo horário (bio do Instagram e Google);
  - "Pastel 101": pastel em SVG que abre com o controle deslizante e puxa o queijo (função `abre()`);
  - "Fill your Kactus bag": itens caem num saco de papel pardo, horário de retirada só dentro do horário de abertura, mensagem sai pronta no WhatsApp (função `mensagem()`), no idioma escolhido;
  - botão EN/PT: inglês por padrão, português se o navegador estiver em português (`localStorage` lembra a escolha).
- Delivery: link do Deliveroo que o Google mostra no "Order online".
- Fotos (`img/`): recortes das artes publicadas pela loja no Instagram @kactuspastelaria, sem o texto das promoções. Nenhuma criança, nenhum banco de imagem.
