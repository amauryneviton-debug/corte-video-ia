# Banner Janeiro Profético (post e stories) – versão 2, aprovada para revisão

Arquivos finais em `/banner`:
- `janeiro-profetico-stories.jpg`: 2160×3840 (9:16, stories e status)
- `janeiro-profetico-post.jpg`: 2160×2700 (4:5, feed)

A primeira versão, com cards azuis, está em `v1/` só como histórico.

## Pedidos do usuário que definem esta versão
1. Ordem: pastor presidente em destaque, depois cantores, depois pregadores.
2. Cada pessoa enquadrada **do ombro para cima**, todas no mesmo tamanho e alinhadas, nunca só a cabeça ou o pescoço. Rostos mais próximos.
3. **Sem moldura ou quadrado azul** atrás das pessoas: recorte solto direto no fundo.
4. **Pastor presidente grande**, como no stories da v1.
5. **Data, horário e endereço no rodapé.** Em cima ficam o título e os avisos ("Venha e traga a sua família!").
6. Tratar o brilho do suor e da oleosidade, mas **sem parecer forçado**: sem desfocar, sem mudar a feição e sem aspecto de HDR.

## Como refazer
```bash
cd projetos/janeiro-profetico/banner
export PYTHONPATH=.
python3 -c "import bust; bust.make_pres(); [bust.make(k) for k in bust.F if k!='p0']"
python3 banner2.py story && python3 banner2.py post
node shot.js banner2_story.html 1080 1920 story_2x.png 2
node shot.js banner2_post.html  1080 1350 post_2x.png 2
python3 ba.py s2 p5            # comparação antes e depois do tratamento (ba.jpg)
```
Os caminhos de `F` em `bust.py` apontam para a pasta de trabalho temporária da sessão. Para refazer, troque-os pelos arquivos em `../trabalho/dl/...`.

## bust.py: como cada pessoa é tratada
- `F[id] = (arquivo, topo do cabelo, queixo, centro do rosto)`, em pixels da foto original. Tudo é calculado a partir da altura da cabeça `h`.
- Recorte: largura de 2,7h, começando 0,22h acima do cabelo e terminando um pouco abaixo dos ombros. Saída em 900×770, com fade na base e nas laterais.
- **Limpeza da borda (`fill_bg`)**: troca a cor dos pixels da borda do recorte pela cor do interior. Isso tira a franja escura que sobrava do fundo original.
- **Tratamento (`retouch`), propositalmente leve:**
  - reduz apenas o reflexo, isto é, ponto mais claro que a vizinhança e com pouca cor, dentro da pele do rosto, e devolve a cor típica da pele;
  - **não** suaviza a pele;
  - aplica uma nitidez fina (0,45), sem tocar na borda.
  A primeira tentativa, com suavização forte e cor puxada da vizinhança, criou manchas e aspecto de plástico, e foi descartada.
- `badj.json`: ajustes por pessoa. `z` = zoom, `dx`/`dy` = deslocamento em alturas de cabeça, `wb` = correção de cor. O Pr. Stefani usa `wb` [0.97, 1.03, 0.88] para tirar o roxo da luz do palco.

## banner2.py
- Listas `CANT` e `PREG`: (id, primeiro nome, sobrenome). O nome sai em uma linha, com o sobrenome em azul claro.
- Dicionário `L` por formato: posições, larguras dos bustos (`w`), espaçamento (`step`), colunas e altura de linha.
- Não usar `drop-shadow` junto com `mask-image` no mesmo elemento: a sombra fica cortada e aparece uma linha vertical ao lado do pastor.


## Atualização 30/12: Mariana Melo no lugar da Nycolle Silveira
- Cantores: Morgana Vieira, Gabriel de Jesus, **Mariana Melo** (`CANT` em `banner2.py`).
- Busto da Mariana: `bust.py` id `m3`, a partir de `mariana_recorte.png` (foto enviada pelo usuário, fundo removido no Higgsfield e cortado acima do púlpito). Ajuste em `badj.json`: `"m3": {"dx": 0.32}`.
- `bust_s3.png` (Nycolle) ficou guardado, mas não é mais usado.

## Versão 3 (30/12): fotos tratadas e grade alinhada
Pedido: "a qualidade das fotos… tem que estar tratada com resolução e nitidez… bem ajustadas e alinhadas… alinhamento horizontal e vertical, tamanho da miniatura".
- Todas as 11 fotos (cantores e pregadores) passaram pelo upscale 4K do Higgsfield (`upscale_image`, 2 créditos cada) e depois pela remoção de fundo do Higgsfield. Os recortes ficam em `hd/` (reduzidos para 2200 px).
- `bust2.py` gera os bustos: pega olhos e queixo de cada foto (`hd/landmarks.json`, MediaPipe Face Landmarker; a Mariana, de perfil, foi marcada à mão) e coloca todos com **os olhos na mesma altura (262 px) e o rosto do mesmo tamanho (olhos→queixo 168 px)**, centralizados. Pedaços soltos na borda (mão cortada) são removidos. Pr. Stefani: correção de cor e níveis (foto com luz azul de palco).
- `banner2.py`: todas as miniaturas do mesmo tamanho em cada formato (story 262 px, post 232 px), mesma fonte de nome, colunas com espaçamento igual. No post o pastor presidente ficou menor para os cantores ganharem uma linha própria, sem sobreposição.
- `bust.py` continua com as funções de tratamento (`fill_bg`, `retouch`) usadas pelo `bust2.py`.
