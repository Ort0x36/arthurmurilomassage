# Arthur Murilo Massage · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `robots.txt` e `sitemap.xml`.
  - Em `build.py`: `SITE`, `OG_VER` e `PREVIEW` (noindex ligado na prévia).
  - Logo em vetor: `assets-src/logo-simbolo.path` (figura do selo) e `assets-src/logo-nome.path` (nome). Foram traçados com potrace a partir do logo do Goldie (`docs/logo_tracar.py`). O `build.py` também grava `logo-selo.svg` e `logo-nome.svg`.
- `python3 assets-src/make_og.py`: gera `og-image.jpg`.
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Está vazio na prévia; o Google mostra +353 83 114 8152 (vira `353831148152`).
- **Horário e cardápio:**
  - `HORARIO` e `MENU` no script vêm do JSON público do Goldie (`docs/goldie/goldie-data.json`). A massagem tântrica e os itens de €0 do Groupon ficaram fora.
  - Teste de horário: `index.html?hora=19:30&dia=6` (0 = domingo). Idioma: `?lang=pt`.
- **Recomendação:** `pontua()` soma pontos por objetivo, áreas, pressão e tempo, e mostra a primeira e mais duas.
- **Fotos (`img/`):** ensaio profissional do estúdio publicado no Goldie dele (portfólio e serviços). Nenhuma criança, nenhum banco de imagem.
