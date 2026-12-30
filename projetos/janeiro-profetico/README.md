# Vídeo "Janeiro Profético" (ADMAA): guia completo para refazer, ajustar ou criar outro evento

Este é o manual do projeto. Ele explica **como o vídeo foi feito, onde está cada arquivo, como incluir, remover ou trocar uma pessoa e como fazer um vídeo igual para outro evento** (festividade, congresso, campanha).

> **Para usar numa conversa nova com o Claude**, cole algo como:
> *"Abra `projetos/janeiro-profetico/README.md` e o `HISTORICO.md` no repositório corte-video-ia. Quero [incluir o pregador X / remover a cantora Y / fazer o mesmo vídeo para o Congresso Z]."*
> O Claude lê estes arquivos e retoma de onde paramos, seguindo as mesmas regras que você aprovou.

---

## 1. O que é o vídeo

- Vertical 9:16 (1080×1920, 30 fps), **1:54**, para Stories, Reels, WhatsApp e telão.
- **Abertura**: cartão "Janeiro Profético · 24 a 31 de Janeiro · ADMAA" com locução.
- **Cantores** (louvor): trecho de vídeo no **ápice** do louvor, voz limpa e mais alta, instrumentos baixos. Nome padrão + "CONFIRMADA/O!", e a **foto recortada** da pessoa no canto direito, sem cobrir o vídeo.
- **Pastor presidente** (Pr. Marcos Vinicio): vem antes dos pregadores, com "PASTOR PRESIDENTE" no lugar de "CONFIRMADO!", sem a legenda que vinha queimada no vídeo dele.
- **Pregadores** (palavra): trecho de vídeo no ápice da pregação, ou **foto tratada** sobre o fundo da igreja, quando só há foto.
- **Encerramento**: cartão com data, **"A PARTIR DAS 19H"**, endereço e logo, mais a locução final.
- A **locução** (ElevenLabs, voz *Daniel Mercer*) apresenta o evento e chama cada convidado pelo nome.
- **Música**:
  - De fundo na abertura e nos cantores fica o áudio do TikTok `vt.tiktok.com/ZStjyvfBU`. Ela **abaixa** quando o cantor canta e **sobe** nos intervalos.
  - A partir dos pregadores entra o tema "batalha" (TikTok `vt.tiktok.com/ZStjMRWTu`), que **toca direto**, um pouco mais baixo, por baixo das pregações.
- Paleta: **azul, branco e preto** (#1F3A93, #0A1633, #FFFFFF, #0A0A0A, e o azul claro #9fb4ff nos destaques).

### Ordem final (o "id" é o nome interno de cada parte)

| ordem | id | pessoa | tipo | fonte | duração |
|---|---|---|---|---|---|
| 1 | intro | abertura | cartão | `build/card.html` (mode intro) | 9,4 s |
| 2 | s1 | **Morgana Vieira** (louvor) | vídeo + foto no canto | `dl/01/alt3.mp4` · foto `dl/fotos/s1_f.png` | 7,8 s |
| 3 | s2 | **Gabriel de Jesus** (louvor) | vídeo + foto | `dl/02/video.mp4` · `dl/fotos/s2_f.png` | 7,3 s |
| 4 | s3 | **Mariana Melo** (louvor), no lugar da Nycolle Silveira desde 30/12 | vídeo + foto | `dl/13/video_mariana.mov` (14,5 a 21,8 s) · foto `dl/fotos/m4_f.png` · canto `pc/m4.png` · segmento `segmentos/v7_s3m.mkv` | 7,3 s |
| 5 | p0 | **Pr. Marcos Vinicio** (PASTOR PRESIDENTE) | vídeo + foto | `dl/05/src.mov` · foto do flyer | 8,4 s |
| 6 | s4 | **Pr. Marcelo Ribeiro** (palavra) | vídeo + foto | `dl/04/full.mp4` · `dl/fotos/s4.png` | 9,4 s |
| 7 | p2 | **Pr. Luciel Portela** | vídeo + foto | `dl/06/video.mp4` · `dl/fotos/p2.png` | 9,7 s |
| 8 | p3 | **Pr. Stefani Santos** | foto (flyer dele) | `dl/07/foto.jpg` | 5 s |
| 9 | p4 | **Pr. Robson Maldonado** | foto recortada sobre o fundo da igreja | `dl/08/recorte.png` | 5 s |
| 10 | p5 | **Ev. Milmer Araújo** | vídeo + foto | `dl/09/full.mp4` · `dl/fotos/p5.png` | 10,1 s |
| 11 | p6 | **Ev. Isaías Silva** | foto (fundo da igreja) | `dl/10/foto.jpg` | 5 s |
| 12 | p7 | **Ev. Paulo Júnior** | vídeo + foto | `dl/11/full.mp4` · `dl/fotos/p7_e.png` | 10,6 s |
| 13 | p8 | **Pr. R. V. Silva** | foto | `dl/12/` | 5 s |
| 14 | outro | encerramento | cartão | `build/card.html` (mode outro) | 14 s |

(O id `s4` é do Pr. Marcelo por razão histórica: ele entrou no começo, junto com os cantores.)

---

## 2. Onde está cada coisa

```
projetos/janeiro-profetico/
├── README.md                ← este guia
├── HISTORICO.md             ← cada pedido, cada ajuste, versões v1 a v14 e o porquê de cada decisão
├── registro/
│   ├── conversa-completa.md ← a conversa inteira (pedidos + respostas), em ordem
│   └── comandos.md          ← todos os 337 comandos executados, em ordem
├── segmentos/               ← as 14 partes JÁ PRONTAS do vídeo final + o áudio final
│   ├── v7_intro.mkv … v7_p8.mkv, v8_outro.mkv
│   ├── list9.txt            ← ordem de montagem atual (com a Mariana; list8.txt era a versão com a Nycolle)
│   └── mix_final.wav        ← áudio final (114 s)
└── trabalho/                ← pasta de produção completa (scripts + fontes + recortes)
    ├── OBSERVACOES.md       ← regras e decisões do usuário, anotadas durante o projeto
    ├── convidados.json      ← links originais de cada convidado e trechos escolhidos
    ├── dl/                  ← vídeos e fotos originais baixados (01…12), músicas, recortes (dl/fotos)
    ├── vo/                  ← locuções (locucao.mp3 principal + falas avulsas)
    ├── stems_dl/ stems05/ stems06/ stems/starts.json ← voz e instrumental separados (para limpar o som)
    ├── fonts/               ← fontes Anton, Bebas Neue, Oswald
    ├── ref/                 ← referências visuais enviadas pelo usuário
    └── build/               ← scripts, modelos HTML, fotos do canto (pc/), fundo, logo, músicas
```

O vídeo final está em `video/janeiro-profetico-admaa-whatsapp.mp4`, na raiz do repositório. A versão de 295 MB, em qualidade máxima, não cabe no GitHub e fica só com você.

### Scripts principais (`trabalho/build/`)

| arquivo | o que faz |
|---|---|
| `seg.html` | modelo visual de cada convidado: faixa "JANEIRO PROFÉTICO" no topo, kicker (LOUVOR/PALAVRA), nome em 2 linhas, selo "CONFIRMADO!", foto no canto, granulado |
| `card.html` | cartões de abertura (`mode:intro`) e encerramento (`mode:outro`) |
| `render.js` | gera os quadros: `node render.js seg.html '<config>' <pasta_de_fundo> <nº quadros> <saída>` |
| `snap.js` / `snapcard.js` | tira 1 quadro para conferir: `node snap.js seg.html '<config>' <imagem_fundo> <segundo> <saída.jpg>` |
| `zoom.py` | zoom no rosto, acompanhando a pessoa (quadros-chave por segmento) |
| `plan6.py` | escolhe o trecho de maior energia da voz (o "ápice") e fatia os quadros |
| `photos6.py` | segmentos de foto: movimento lento (Ken Burns) e composição do recorte sobre o fundo da igreja |
| `cut7.py`, `matte.py`, `matte3.py`, `fix_qa.py`, `s1head.py` | recorte das fotos (GrabCut + PyMatting + correções manuais) |
| `pcmake.py` | gera a foto do canto: `python3 pcmake.py <recorte.png> pc/<id>.png [l][r]` |
| `audio6.py` | **monta todo o áudio**: locução, voz dos convidados tratada, músicas com sobe/desce e whoosh nas transições. Gera `build/mix6.wav` |
| `run11.sh` | exemplo de renderização de segmentos + montagem final |

Os scripts acham a pasta sozinhos: ela é a pasta acima de `build/`, ou a variável `JP`, se você definir.

### Dependências

`ffmpeg`, Python 3 com `numpy pillow opencv-python-headless pymatting faster-whisper`, Node com `playwright` (Chromium) e `yt-dlp`. Para a locução, o conector ElevenLabs; para baixar do Instagram, o conector Apify (instagram-reel-scraper), quando o yt-dlp é bloqueado.

---

## 3. Receitas

### 3.1 Só remontar o vídeo (sem mudar nada)
```bash
cd projetos/janeiro-profetico/segmentos
ffmpeg -f concat -safe 0 -i list9.txt -c copy v8.mkv
ffmpeg -i v8.mkv -i mix_final.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -profile:v high \
  -pix_fmt yuv420p -c:a aac -b:a 320k -shortest -movflags +faststart final.mp4
```

### 3.2 REMOVER uma pessoa
1. `segmentos/list8.txt`: apague a linha da pessoa, por exemplo `v7_p6.mkv`.
2. `trabalho/build/audio6.py`, lista `SEG`: apague a linha com o mesmo id.
3. Rode `python3 trabalho/build/audio6.py`. O áudio novo sai em `trabalho/build/mix6.wav`.
4. Junte de novo, como em 3.1, usando o `mix6.wav` novo. Depois aplique `alimiter=limit=0.83` para deixar o pico em −1 dB.
5. **Locução:** se a pessoa sai e a fala dela era um trecho da `vo/locucao.mp3`, o trecho sai junto. Confira o encaixe. A abertura e o encerramento não citam nomes.

### 3.3 INCLUIR uma pessoa nova
1. **Baixar.** Instagram: tente `yt-dlp`; se for bloqueado, use o conector Apify `instagram-reel-scraper` e baixe o `videoUrl`. TikTok: `yt-dlp` funciona. Salve em `trabalho/dl/13/`.
2. **Achar o ápice.** Escute o trecho mais forte: cantor no auge do louvor, pregador no auge da palavra. Para cantor, separe voz e instrumental (stems) e use `plan6.py` para achar a janela de maior energia vocal.
3. **Tratar a imagem.** O filtro padrão usado em todos é:
   `fps=30,scale=1080:1920:flags=lanczos,hqdn3d=1.5:1.5:4:4,unsharp=5:5:0.75:5:5:0,eq=contrast=1.10:saturation=0.85:brightness=-0.02,colorbalance=rs=-0.05:gs=-0.02:bs=0.09:rm=-0.04:bm=0.06:rh=-0.03:bh=0.03`
   Os quadros vão para `build/<id>/base/%04d.jpg`. Depois faça o zoom no rosto (`zoom.py`, ou como o Milmer em `photos6.py`) para `build/<id>/bz6`. Se houver legenda queimada, cubra com `delogo` ou com uma faixa desfocada; veja o Pr. Marcos em `registro/comandos.md`.
4. **Foto do canto.** Recorte a foto da pessoa (`cut7.py`, `matte.py`, `fix_qa.py`). **Confira o recorte com zoom, comparando com a original**: cabelo, gola, braços, fundo vazando. Depois rode `python3 pcmake.py dl/fotos/<id>_f.png pc/<id>.png`.
5. **Renderizar.** Exemplo:
   ```bash
   cd trabalho/build
   node render.js seg.html '{"d":10.1,"kick":"PALAVRA","a":"PR. FULANO","b":"DE TAL","fa":150,"fb":150,"cf":"CONFIRMADO!","pc":"pc/p9.png","pw":580,"pt":840}' p9/bz6 303 p9/o7
   ffmpeg -framerate 30 -i p9/o7/%04d.jpg -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 30 v7_p9.mkv
   ```
   Opções da config:
   - `d`: duração em segundos.
   - `kick`: LOUVOR, PALAVRA ou ADMAA.
   - `a` e `b`: linhas do nome, **sempre tamanho 150** (`fa`, `fb`).
   - `bm:14`: use quando a 2ª linha tem acento, como ARAÚJO ou JÚNIOR.
   - `cf`: texto do selo; `cs`, `ct`, `cw` ajustam o selo quando o texto é longo.
   - `pc`, `pw`, `pt`: foto do canto, sua largura e sua altura.

   Para foto sem vídeo, use `photos6.py`. São 5 s com movimento lento, e o recorte vai sobre `igreja_bg.jpg`.
6. **Locução.** Gere a fala no ElevenLabs com voz `uMk2ijhneJaRm2sKMgdi` (Daniel Mercer), modelo `eleven_v4` e texto `[animado, voz de locutor de evento] Pastor Fulano de Tal!`. Salve em `vo/`. **Confira a pronúncia** e escreva o nome do jeito que se fala. Exemplo: "Estefâni" para a tônica no FA.
7. **Áudio.** Acrescente a linha em `SEG` no `audio6.py`, na posição certa: `('p9',10.1,('vo/fulano.mp3',0.0,<fim>),('dl/13/full.mp4',None,<início_do_trecho>,0))`. Para foto, o último campo é `None`. Rode o `audio6.py`.
8. **Montar.** Inclua `v7_p9.mkv` no `list8.txt`, na ordem, e junte como em 3.1.

### 3.4 TROCAR o nome, o selo ou a foto de alguém
Ajuste a config da pessoa (seção 3.3, passo 5), renderize só aquele segmento e remonte. O áudio só muda se a locução mudar.

### 3.5 Fazer o MESMO VÍDEO para OUTRO EVENTO (congresso, festividade…)
1. Copie a pasta `trabalho/` para um novo projeto, por exemplo `projetos/congresso-xxxx/trabalho`.
2. Troque os textos fixos:
   - `seg.html`, linhas ~50 a 53: faixa do topo e lateral ("JANEIRO PROFÉTICO", "24 A 31 DE JANEIRO", "24–31 JAN").
   - `card.html`: abertura (linhas ~57 a 61) e encerramento (~64 a 71), com título, data, **horário**, endereço e logo.
   - Cores: `#0A1633`, `#1F3A93`, `#9fb4ff` no começo dos dois HTML.
3. Troque o logo (`build/logo.png`) e, se quiser, o fundo da igreja (`build/igreja_bg.jpg`).
4. Gere a locução nova inteira com o roteiro: abertura com nome do evento, data e igreja, os nomes de cada convidado, e o encerramento com data, **horário**, endereço e "Venha e traga a sua família!".
5. Siga a seção 3.3 para cada convidado e monte.

---

## 4. Regras de qualidade aprendidas (o que o usuário pediu e aprovou)

1. **Ápice** de cada um: o ponto mais forte do louvor ou da pregação.
2. **Imagem tratada**: alta resolução, zoom próximo ao rosto, cores na identidade azul.
3. **Som tratado**: voz limpa, nítida e mais alta, "como se estivesse microfonada"; instrumentos baixos ao fundo.
4. **Transições e efeitos profissionais**: flash, desfoque de entrada, whoosh nas trocas.
5. **Apresentações curtas**, para o vídeo não ficar longo: 5 a 10 s por pessoa.
6. **Sem data por convidado**: só o nome.
7. **Nomes num tamanho padrão** (150) para todos.
8. **Título certo** de cada um: Pr. (pastor) ou Ev. (evangelista). Exemplo: o Milmer é **Ev.**, não pastor.
9. **Pastor presidente** separado dos pregadores, sem legenda queimada no vídeo dele.
10. **Foto no canto** dos segmentos de vídeo: **opaca**, sem máscara transparente sobre o vídeo, num canto, atrás do nome.
11. **Fotos de convidados sem vídeo** vão no **mesmo fundo de igreja** dos demais.
12. **Recortes conferidos minuciosamente** contra a foto original, com zoom em cabelo, tranças, gola, braços, topo da cabeça e fundo de PNG vazando.
13. **Locução**:
    - pronúncia certa dos nomes, conferindo a sílaba tônica;
    - **nenhum pedaço de palavra** no começo ou no fim de cada corte. Corte só nas **pausas reais**, medidas pelo volume.
14. **Música**:
    - abertura e cantores: desce quando cantam, sobe nos intervalos;
    - pregadores: o tema "batalha" toca direto, mais baixo, por baixo das falas.
15. **Volume final**: cerca de −12 LUFS, com pico em −1 dB, para não distorcer no WhatsApp ou Instagram.
16. **Montagem final só depois** que o usuário avisa que a lista de convidados terminou.

## 5. Problemas conhecidos e soluções
- **Recorte de cabelo cacheado e roupa estampada**: o recorte local (GrabCut + PyMatting) comeu cachos e deformou o braço do casaco da Mariana. O usuário reprovou. A solução aprovada foi o `remove_background` do Higgsfield (`dl/fotos/m4_recorte_higgsfield.png`). Quando houver créditos, use ele primeiro para foto com cabelo cacheado ou fundo parecido com a pessoa; confira sempre lado a lado com a original.
- **Legenda queimada no vídeo do convidado** (ex.: "Levita / Mariana Melo"): `build/s3m_legenda.py` acha os pixels parados e claros da legenda e preenche por inpaint.
- **Instagram bloqueia o yt-dlp**: use o conector Apify (instagram-reel-scraper). Pode ser preciso liberar o host da CDN (`scontent-*.cdninstagram.com`) na rede do ambiente.
- **Remoção de fundo paga**: Higgsfield ficou sem créditos e Canva pede plano pago. O recorte local (GrabCut + PyMatting) resolveu.
- **Letras da parede atrás da cantora** "comiam" as tranças no recorte: máscara manual da letra e reconstrução da borda pela escuridão das tranças (`s1head.py` + ajustes no `HISTORICO.md`).
- **Foto com fundo xadrez "falso"**, um PNG salvo como JPG: remover os pixels cinza e brancos da borda (caso do Pr. Robson).
- **Cortes da locução gravada de uma vez**: usar a energia do áudio para achar as pausas, nunca as marcações aproximadas da transcrição.
