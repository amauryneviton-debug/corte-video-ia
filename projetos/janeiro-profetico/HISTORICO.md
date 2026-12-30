# Histórico do projeto: cada pedido, cada ajuste e o porquê de cada decisão

Tudo em ordem cronológica. As palavras exatas de cada pedido estão em `registro/conversa-completa.md`, e cada comando executado está em `registro/comandos.md`.

---

## Fase 1: Flyer "Culto da Palavra" (08/12/2026)

| pedido | o que foi feito / entendimento |
|---|---|
| Criar flyer com o **Pr. Marcos Vinicio** (foto 1), usando local, data, horário e logo do flyer 2; tratar qualidade e resolução, mantendo as características | Montagem em HTML renderizada em 3240×4050; foto recortada; texto "CULTO DA Palavra · HOJE \| 19H", endereço e logo |
| "Precisa ter **ambiência de culto**, fundo de igreja… melhora o recorte, está em baixa qualidade" | Fundo com clima de igreja e recorte refeito |
| "Acima da orelha continua mal recortado… mais nitidez" | Borda da têmpora e da orelha limpa; foto 3× mais nítida |
| Envio de foto em PNG de alta qualidade e **foto real da igreja** para o fundo | **v4 final**: PNG do pastor tratado e foto da igreja desfocada em tom azul-marinho |
| "Ok concluímos, ótimo trabalho" | Arquivos em `flyer/` e scripts em `projetos/flyer-culto-da-palavra/scripts/` |

---

## Fase 2: Vídeo "Janeiro Profético" (28/12/2026)

### Ideia (14:57)
> "Vou te mandar links do Instagram ou TikTok com um trecho do louvor de cada cantor e pregação de cada preletor para você montar um vídeo com prévias de cada um… uma locução profissional apresentando Janeiro Profético, anunciando cada convidado."
> "Vou te mandando, você vai dando início, mas **aguarde eu indicar o término** do envio dos links."

**Entendimento:** cada convidado é processado assim que o link chega, mas a montagem final só acontece no fim. Essa regra foi seguida até o "pode fechar".

### Envio dos convidados e regras gerais
| hora | pedido | decisão |
|---|---|---|
| 14:58–15:08 | Links 1, 2 e 3 (cantores). "Tenta baixar." | Instagram bloqueou o yt-dlp. Usamos o conector **Apify** (instagram-reel-scraper) e liberamos o host da CDN na rede do ambiente |
| 15:07 | "**Tratar a imagem**, alta resolução, e **tratar o som**: instrumentos ao fundo, **voz limpa como se estivesse microfonada**; transições e efeitos **profissionais**" | Filtro de imagem padrão (nitidez, redução de ruído, contraste, tom azul); voz separada do instrumental (stems), com EQ, compressor e de-esser; instrumental mais baixo |
| 15:08 | "Gabriel de Jesus: **não precisa pôr quando irá cantar ou pregar**" | Nenhum convidado mostra data; só nome e "CONFIRMADO!" |
| 15:14 | Referência de estilo (TikTok `ZSt2wYDYJ`) para os cantores | Copiamos a estrutura: faixa correndo no topo, nome grande em 2 linhas, selo "CONFIRMADA!" com círculo à mão, luzes, foto que aparece |
| 15:15–15:16 | "**Cores da igreja**: paleta azul, branco e preto, veja na logo" | #1F3A93, #0A1633, #FFFFFF, #0A0A0A. **Sem dourado** e sem o âmbar da referência |
| 15:20 | Link 4, o 1º pregador. "Pegue o **ponto alto, o ápice**" | Escolha do trecho de maior intensidade; o script `plan6.py` mede a energia da voz |
| 15:22 | "Me dê uma amostra" | Primeira amostra |
| 15:29 | "Coloque os **3 cantores**… voz sobressair… ápice de cada parte" | Amostra com Morgana, Gabriel, Nycolle e Pr. Marcelo |
| 16:00 | "A primeira cantora chama-se **Morgana Vieira**" | Nome corrigido |
| 16:06 | Vídeo .mov do **Pr. Marcos Vinicio**: "primeiro na lista de pastores, mas **não como pregador confirmado**, e sim como o **presidente**; no vídeo dele a **legenda não deixe aparecer**" | Selo "PASTOR PRESIDENTE"; legenda queimada coberta com faixa desfocada e escurecida, mais recorte do quadro |
| 16:32 | Link do **Pr. Luciel Portela**. "O primeiro preletor é o Marcelo, agora é o Luciel" | Ordem: Marcos (presidente) → Marcelo → Luciel |
| 16:54 | "Um pouco de **zoom para o rosto**… aumenta um pouco o **volume da voz**" | Zoom de 1,25 a 1,5× acompanhando o rosto (`zoom.py`); instrumental −14 dB nos cantores e −17/−18 dB nos pregadores |
| 17:14 | Foto do **Pr. Stefani Santos** (sem vídeo) | Segmento de 5 s com foto e movimento lento |
| 17:15 | "**Vozes mais nítidas e altas**; vou mandar uma **música de fundo** para todo o vídeo; em cada fala ou canto a música **abaixa** e depois se restabelece; a **locução** apresenta todos" | Mixagem automática (`audio6.py`) com sobe/desce da música |
| 17:16 | "Pode ficar um pouco **menor a apresentação de cada um**, para caberem todos num vídeo curto" | Segmentos de 5 a 10 s |
| 17:19 | Foto do **Pr. Robson Maldonado** | Recorte sobre o fundo da igreja |
| 17:22–17:23 | Link "Pr Milmer Araújo", depois "Milmer **não é pastor, é Evangelista (Ev.)**" | "EV. MILMER ARAÚJO" e locução "Evangelista" |
| 17:25 | Foto do **Ev. Isaías Silva** | Foto |
| 17:28 | Link do **Ev. Paulo Júnior** | Vídeo |
| 17:31 | Foto do **Pr. R. V. Silva** | Foto |
| 17:32 | TikTok `ZStjMRWTu`: "nas falas dos pregadores, de fundo, quero essa **base musical**: alta fora da fala e baixa na hora da fala" | Tema "batalha" a partir do Pr. Marcos |
| 17:49 | "**Altere, é igual o fundo das fotos**" (Isaías) | Isaías recortado e colocado sobre o **mesmo fundo de igreja** dos outros |

### Versão com locução (v6)
Locução ElevenLabs (voz **Daniel Mercer**, modelo eleven_v4) apresentando o evento e cada convidado; ordem completa; segmentos curtos.

### v7: nomes padronizados e fotos no canto (18:31)
> "Estou mandando as fotos dos mesmos preletores e cantores… **diminua o nome**… botar **todos os nomes padrão**. E naqueles que são **vídeo**, colocar essas **fotos tratadas por trás do nome**… estrategicamente num **canto**, para não atrapalhar o vídeo."

- Nomes com tamanho único: Anton 150 px nas duas linhas. Quando a 2ª linha tem acento (ARAÚJO, JÚNIOR), há 14 px a mais de espaço.
- Foto recortada no canto direito, atrás do nome, em todos os segmentos de vídeo.
- O usuário escreveu "Gabriel Silva". Mantivemos "Gabriel de Jesus" e perguntamos; depois veio a confirmação: **"É Gabriel de Jesus mesmo"**.

### v8 e v9: correções de recorte
| pedido | correção |
|---|---|
| "**Gola manchada**" (Gabriel) | Mancha da gola fechada; halo branco no pescoço e entre o braço e o corpo removido |
| "**Falha de recorte na cabeça**" (Morgana) | Cabeça e tranças refeitas. A letra "E" da parede comia as tranças, então foi criada uma máscara da letra |
| Imagem do flyer: "**Presidente Marcos Vinicio**" | Foto do flyer (`flyer/pastor-tratado.png`) usada no canto do segmento do Pr. Marcos |

### v10: música nova, recortes por matting e foto opaca (19:02–19:36)
- TikTok `ZStjyvfBU`: "tira o fundo da abertura e coloca **esse áudio**; nos cantores **abaixa**, deixa eles cantarem, **nos intervalos sobe**, e fica nessa alternância; na pregação **mantém**". O áudio virou `build/musica_abertura.wav`.
- "Essas 3 fotos ficaram com **falha no recorte**, e a **máscara acabou sobrepondo a camada principal**". Recortes de Morgana, Gabriel e Nycolle refeitos com PyMatting e correções manuais. A foto do canto ficou **opaca**, escurecendo para azul-marinho embaixo, porque antes ela era semitransparente sobre o vídeo.
- "A música de fundo do pregador, **deixa ela passar pelas pregações**, volume um pouco mais baixo, **pode deixar rolar direto**". O tema "batalha" toca contínuo a −12 dB por baixo das falas.
- "**Antes de gerar o vídeo final, confira minuciosamente as falhas**, a foto original para o recorte, veja se está tudo 100%". Todos os 8 recortes foram conferidos com zoom contra as originais.

### v11: cabelo, topo da cabeça e pronúncia (20:07)
| pedido | correção | como |
|---|---|---|
| Morgana: "o **cabelo lateral** está um pouquinho cortado" | Borda esquerda das tranças refeita | A borda estava cortada em linha reta na letra "E". Medimos linha a linha onde a trança começa, pelo brilho, e refizemos a borda seguindo a trança |
| Robson: "no **topo da cabeça** ficou aparecendo o **fundo do PNG**" | Xadrez removido | A foto original era um PNG salvo como JPG, com o xadrez "falso" gravado na imagem. Removemos os pixels cinza e brancos da borda do topo |
| "A locução fala **Stephanie**, o certo é **Stefani**" | Fala regravada | Primeira tentativa: "Stêfani" |

### v12: pedaços de palavra na locução (20:38)
> "Quando termina de falar o nome… está ficando um **'pá'**… dependendo do nome fica um **resto de palavra**. Confira minuciosamente."

**Causa:** a locução foi gravada numa faixa só (`vo/locucao.mp3`) e cortada por nome. Os cortes seguiam marcações aproximadas e pegavam o começo da palavra seguinte, como o "pa" de "pastor", o "ja" de "janeiro" ou o "Ni" de "Nicole". Também havia o problema contrário: começos engolidos ("…stor", "Tor" no R. V. Silva).
**Solução:**
- medimos o volume a cada 10 ms;
- achamos as **pausas reais** entre os nomes;
- refizemos os 14 cortes dentro dessas pausas, com fade de 15 ms na entrada e 60 ms na saída.

Cada corte foi conferido por transcrição automática e medição de silêncio no final. O Pr. Marcos ganhou a frase inteira: "com a presença do nosso pastor presidente, pastor Marcos Vinicio".

### v13: tônica do Stefani (21:11)
> "A **tônica tem que ser no FA**. Stefani, não Stephanie."

Texto enviado à voz: **"Estefâni"**. Na medição de altura e duração das sílabas, o "fa" ficou a sílaba mais longa, mais forte e mais aguda; na versão anterior era o "te". Arquivo: `vo/stefani8.mp3`.

### v14: horário (21:12)
> "Coloque na **locução** e na **imagem final** o horário: **a partir das 19 horas**."

- Cartão final: linha **"A PARTIR DAS 19H"** abaixo da data, no azul claro de "PROFÉTICO".
- Locução final **regravada inteira**, para a entonação ficar natural: "Janeiro Profético! De 24 a 31 de janeiro, a partir das 19 horas. Rua Euclides Ramos, Lote 1179, Joaquim de Oliveira. Venha e traga a sua família!" Arquivo: `vo/outro19.mp3`.
- Encerramento passou de 11,2 para 14 s; o vídeo ficou com 1:54.

### Montagem final (21:25)
> "Pode fechar a montagem final, a lista terminou."

- Conferência final com quadros de todos os segmentos: nomes, selos, fotos e cartões.
- Sem quadros pretos.
- −12 LUFS, pico em −1,1 dB.

Exportações:
- `janeiro-profetico-admaa-final.mp4`, com 295 MB, em qualidade máxima. Fica só com o usuário, porque passa do limite do GitHub.
- `video/janeiro-profetico-admaa-whatsapp.mp4`, com 74 MB, no GitHub.

### Guardar tudo (21:53)
> "Esse projeto vai ser repetido… podemos voltar e fazer ajuste, incluir ou remover pessoa, ou fazer outro vídeo para outra festividade ou congresso. Guardar cada passo, cada ajuste, cada comando, cada pedido, cada entendimento."

Tudo foi salvo em `projetos/janeiro-profetico/`:
- guia (`README.md`);
- este histórico;
- conversa completa;
- todos os comandos;
- scripts, já ajustados para rodar de qualquer pasta;
- fontes originais;
- recortes, locuções e músicas;
- as 14 partes prontas do vídeo e o áudio final.

**Teste feito:** a partir da cópia salva, o áudio final foi refeito e saiu **idêntico** ao original. Os modelos visuais também renderizaram corretamente.

---

## Ferramentas e serviços usados
- **ElevenLabs**: locução. Voz Daniel Mercer `uMk2ijhneJaRm2sKMgdi`, modelo `eleven_v4`, flow `AKuUfG39BkNAQ43PbM9e`.
- **Apify**: download de reels do Instagram.
- **yt-dlp**: TikTok e Instagram, quando não bloqueia.
- **Higgsfield separate_stems** (htdemucs): separação de voz e instrumental. Os créditos acabaram depois, e por isso os stems prontos estão guardados.
- **faster-whisper**: transcrição para conferir falas e cortes.
- **ffmpeg**: tratamento de imagem e som, e montagem.
- **Playwright/Chromium**: renderização dos modelos HTML quadro a quadro.
- **OpenCV + PyMatting**: recortes.
- Não funcionaram: remoção de fundo paga (Higgsfield sem créditos, Canva pede plano pago) e download de modelos de recorte (bloqueado).

---

## Fase 3: Banner para post e stories (28/12, depois do vídeo)
> "Agora quero criar um flyer, um banner para post do Instagram e WhatsApp, que sirva até para os stories… com as mesmas informações e pessoas… o **pastor presidente**, aí vem os **cantores** e **pregadores**, tudo estrategicamente organizado."

O áudio transcreveu "presidente do Slack", mas o usuário corrigiu para "pastor presidente".

- Foram feitos dois tamanhos com o mesmo conteúdo: stories 9:16 e post 4:5.
- Hierarquia:
  1. Título "JANEIRO PROFÉTICO", data, "A partir das 19h" e endereço no topo à esquerda.
  2. Pr. Marcos Vinicio grande à direita, com a faixa "PASTOR PRESIDENTE".
  3. Fileira com os 3 cantores, em cards maiores.
  4. Grade 4×2 com os 8 pregadores.
  5. Rodapé "Venha e traga a sua família!".
- Fotos: os mesmos recortes já aprovados no vídeo, padronizados por altura da cabeça, com cards de fundo azul e nome em duas linhas. O Pr. Stefani, que só tinha flyer, foi recortado da foto original.
- Scripts e explicação em `banner/README.md`.

### Revisão do banner (v2)
> "Tem pregadores da fila de baixo que só aparece o pescoço… no mínimo enquadrar do ombro para cima… esse quadrado não precisa… o pastor presidente maior ficou melhor… endereço, data e horário no rodapé… aproximar os rostos… se estiver suado ou brilhoso, dar uma tratada… como se fosse tirado em estúdio."
> E, durante o trabalho: "Revise para não ficar forçado… não ficar embaçado ou mudar a feição… alta resolução, não HDR no máximo… revise minuciosamente o recorte e a pele."

- Medi de novo a cabeça de cada um e padronizei o busto do ombro para cima, todos com a cabeça do mesmo tamanho.
- Tirei os cards: as pessoas ficam recortadas soltas no fundo, com fade suave embaixo.
- Pastor grande nos dois formatos, com a faixa "PASTOR PRESIDENTE" na coluna do título.
- Data, horário e endereço foram para o rodapé. No topo ficaram o título e "Venha e traga a sua família!".
- Tratamento de pele em três tentativas:
  1. Forte: manchas alaranjadas e aspecto de plástico. Descartada.
  2. Média: ainda suavizava. Descartada.
  3. Final: só reduz o reflexo, sem suavizar, com nitidez fina. Conferida pessoa por pessoa, antes e depois.
- Corrigido o contorno escuro do recorte, que era resto do fundo original na borda.
- Corrigida a linha vertical ao lado do pastor, causada pela sombra cortada pela máscara.
- Pr. Stefani: corrigido o tom roxo da luz do palco.
- Limite: as fotos de origem da Nycolle, do Pr. Marcelo e do Pr. Stefani têm pouca resolução. Ficaram nítidas o quanto a foto permite, sem inventar detalhe.


---

## Fase 6 (30/12): troca da cantora Nycolle Silveira pela Mariana Melo (vídeo e banners)

**Pedido:** "A cantora Nicole não vai mais poder participar… substituir a Nicole pela Mariana Mello… pegar o ponto mais alto dela e colocar no lugar da Nicole. E também colocar na arte." Depois: "A foto para você usar é essa que eu tô te mandando agora. Não precisa usar um frame… coloque ela atrás do nome." E, sobre o primeiro recorte: "O braço dela aí do casaco ainda está deformado. Você está entrando muito com o recorte." / "Cabelo também… Precisa ser mais minucioso."

**Grafia:** a legenda do próprio vídeo dela diz **"Mariana Melo"** (a mensagem dizia "Mello"). Usamos MELO; a pronúncia na locução é a mesma.

**Vídeo (segmento s3, 7,3 s, mesma posição e duração da Nycolle):**
- Fonte: `dl/13/video_mariana.mov` (576×1024, 60 s). Voz e instrumental separados no Higgsfield (`stems13/`).
- Ápice: 14,5 s a 21,8 s. Escolhido pela maior energia da voz (janela que pula a locução) e por ter o rosto visível o tempo todo; termina entrando no refrão "Ele sempre resolve". Depois dos 23 s ela fica de costas.
- Legenda queimada "Levita / Mariana Melo" removida em cada quadro (`build/s3m_legenda.py`).
- Mesmo filtro de cor dos outros; zoom 1,1× (o vídeo dela já é fechado no rosto; 1,25× ficou apertado e mole). `zoom.py` id `s3m`.
- Foto atrás do nome: a foto enviada pelo usuário (`dl/fotos/m4_orig.jpg`), recortada pelo Higgsfield e cortada acima do púlpito → `pc/m4.png` (`pcmake.py … l`), config `"pc":"pc/m4.png","pw":720,"pt":840`.
- Locução: ElevenLabs Daniel Mercer, eleven_v4, "[animado, voz de locutor de evento] Mariana Melo!", 3 tomadas; usada a `vo/mar/t2.mp3` (0,00 a 1,60 s; a fala termina em 1,41 s, corte no silêncio). Conferida no Whisper: "Mariana Melo!".
- Áudio: `audio6.py`, linha s3 trocada (a versão antiga ficou em `audio6_v14_nycolle.py`). Voz dela no mesmo nível dos outros cantores (−11 LUFS na janela).
- Montagem: `list9.txt` (v7_s3m.mkv no lugar de v7_s3.mkv). Final: 1:54, −12,1 LUFS, pico −1,1 dB. WhatsApp 2 passes 5 Mbps.

**Recorte, o que deu errado:** primeiro usei um quadro do vídeo (6,37 s); o usuário mandou uma foto melhor. O recorte local da foto (GrabCut + PyMatting, `m3cut.py`/`m4cut.py`) cortou cachos e deformou o braço do casaco. Reprovado. Trocado pelo `remove_background` do Higgsfield (havia 112 créditos), conferido lado a lado com a original: cachos inteiros, os dois braços com o contorno certo.

**Banners:** `bust.py` ganhou o id `m3` (`banner/mariana_recorte.png`, topo 426, queixo 685, rosto x 280, `badj` dx 0,32 para mostrar o ombro); `banner2.py` CANT agora tem `('m3','MARIANA','MELO')`. `make()` passou a usar o centro do rosto original no tratamento de pele mesmo com dx. Stories e post regerados em `banner/` na raiz.

### Correção 30/12: recorte do Pr. Robson Maldonado (vídeo e banners)

**Pedido:** o usuário marcou num print uma falha atrás do pescoço do Pr. Robson ("Houve um erro aí no pastor Robson Maldonado… só consertar essa falha").

**Causa:** a foto dele veio com o fundo xadrez "falso" (PNG salvo como JPG). O recorte antigo deixou a borda de trás do pescoço semitransparente e misturada com o xadrez claro, o que aparecia como uma névoa entre a orelha e a gola. Também sobrou um pedaço de xadrez entre a barba e o microfone, inclusive no busto do banner.

**Correção:** novo recorte pelo `remove_background` do Higgsfield (`dl/08/recorte_higgsfield.png`). A borda foi apertada em 1 px e recebeu a cor do interior (`fill_bg`), para não sobrar linha clara → `dl/08/recorte.png` (o antigo ficou em `recorte_v1_falha_pescoco.png`). Os quadros do segmento foram refeitos com `build/p4frames.py` (mesmo movimento do `photos6.py`), o `v7_p4.mkv` foi renderizado de novo e o vídeo final remontado. `bust_p4.png` e os dois banners também foram refeitos.

### Correção 30/12: banners com fotos tratadas e grade alinhada
**Pedido:** fotos com pouca qualidade (Pr. Stefani Santos, Pr. Marcelo), miniaturas desalinhadas (Mariana "subindo", Gabriel desalinhado) e, no post, o Gabriel em cima da Morgana. "Não pode ficar com cara de amador."

**Feito:** upscale 4K + recorte novo no Higgsfield para as 11 fotos; bustos refeitos por pontos do rosto (olhos na mesma linha, rosto do mesmo tamanho) em `banner/bust2.py`; grade nova no `banner2.py` com miniaturas iguais e espaçamento uniforme; post reorganizado (cantores numa linha própria). Ver `banner/README.md`, versão 3. Créditos Higgsfield usados: 44 (22 upscale + 22 recorte).
