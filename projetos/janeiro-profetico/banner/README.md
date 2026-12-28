# Banner Janeiro Profético (post e stories)

Arquivos finais em `/banner`:
- `janeiro-profetico-stories.jpg`: 2160×3840, proporção 9:16 (stories e status do WhatsApp)
- `janeiro-profetico-post.jpg`: 2160×2700, proporção 4:5 (feed do Instagram e WhatsApp)

Ordem pedida pelo usuário: **pastor presidente em destaque**, depois os **cantores**, depois os **pregadores**, tudo organizado.

## Como refazer
```bash
cd projetos/janeiro-profetico/banner
python3 tiles.py            # gera tile_<id>.png (retrato de cabeça e ombros de cada convidado)
python3 banner.py story     # gera banner_story.html
python3 banner.py post      # gera banner_post.html
node shot.js banner_story.html 1080 1920 story_2x.png 2
node shot.js banner_post.html  1080 1350 post_2x.png 2
```

## Onde mexer
- **Nomes e ordem:** listas `CANT` e `PREG` no topo de `banner.py`. Cada item é (id da foto, linha 1, linha 2).
- **Incluir pessoa:** colocar o recorte PNG e adicionar uma linha em `F` no `tiles.py`: (arquivo, topo do cabelo, queixo, centro do rosto), em pixels da foto original. Depois adicionar a pessoa em `CANT` ou `PREG`. Com 9 pregadores fica 4+4+1; o ideal é ajustar para 3×3 ou 5+4.
- **Ajuste fino do enquadramento:** `tadj.json`, com `z` (zoom), `dx` e `dy` medidos em alturas de cabeça. Exemplo: o Stefani usa `z` 0.8.
- **Posições e tamanhos:** dicionário `L` em `banner.py`, com uma versão para story e outra para post.
- **Pastor presidente:** `pres.png`, que é o mesmo recorte do flyer (`flyer/pastor-tratado.png`). Fica alinhado à direita.
- **Pr. Stefani:** recortado da foto dele (`dl/07/foto.jpg`) com `cut_p3.py`, usando GrabCut e PyMatting.

## Decisões
- Mesma identidade do vídeo: fundo da igreja em azul-marinho, fontes Anton e Bebas, branco e azul claro #9fb4ff, sem dourado.
- A pedido, nenhum convidado mostra o dia em que participa.
- No stories, o conteúdo fica entre as faixas de cima e de baixo que o Instagram cobre. O rodapé tem apenas "Venha e traga a sua família!".
- Endereço e horário ficam no topo, junto do título, para tudo caber sem apertar os convidados.
