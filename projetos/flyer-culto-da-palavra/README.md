# Flyer "Culto da Palavra" (08/12/2026)

Arquivos finais (v4) em `/flyer`: `flyer-culto-da-palavra.png` (3240×4050), `.jpg`, `pastor-tratado.png`, `fundo-igreja.png`, `logo-admaa.png`, `paleta-admaa.png`.

Scripts (`scripts/`):
- `prep_pastor.py`: trata e posiciona o recorte do pastor. Valores finais: `700 196 790 925`.
- `prep_bg.py`: fundo da igreja desfocado em azul-marinho.
- `make_html.py`: monta o HTML do flyer.
- `shot.js`: renderiza em 3× com Playwright.

A conversa completa da criação do flyer está no começo de `projetos/janeiro-profetico/registro/conversa-completa.md`.

## Último Culto da Palavra (29/12/2026)
Pedido: "Hoje é o último culto da palavra na ADMAA, crie um flyer para isso apenas com o Pr. Presidente, mesmo endereço, às 19:00."

- Mesma arte aprovada da v4, com o título "**ÚLTIMO** CULTO DA / Palavra / DE 2026" ("de 2026" foi pedido em seguida). "ÚLTIMO" fica em branco e negrito, e o resto da linha em dourado. A linha usa espaçamento .42em para não encostar na manga do pastor.
- Arquivos: `flyer/ultimo-culto-da-palavra-post.jpg` (3240×4050) e `flyer/ultimo-culto-da-palavra-stories.jpg` (2160×3840).
- Script: `ultimo/make_ultimo.py post|story`, seguido de `node ultimo/shot.js ultimo_<fmt>.html 1080 <1350|1920> saida.png <escala>`.
- Para outro culto, troque o texto do `.title`, a data em `HOJE` e o horário.
