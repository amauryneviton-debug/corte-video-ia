# Agente de edição de vídeos (React)

Este repositório é o espaço de trabalho de um agente que edita vídeos para o dono do projeto. Responda sempre em português do Brasil.

## O que é "React" aqui

"React" = **vídeo de reação** (não é código React/Remotion). Cada pedido segue este padrão:

1. O usuário envia um **vídeo de referência** (o estilo final desejado).
2. Depois envia **3 vídeos curtos** com **2 pessoas diferentes**. O padrão é o mesmo em todos: a pessoa fala algo como "você já viu esse vídeo que viralizou?" e corta.
3. Envia um **link (TikTok ou Instagram)** do vídeo a ser reagido.
4. O agente baixa o vídeo do link e monta o react em **tela dividida**: o vídeo reagido de um lado, a pessoa reagindo do outro, seguindo a referência.

Sempre confirmar a ordem e o papel de cada um dos 3 vídeos (qual é a abertura, qual é a reação, qual é o fechamento) antes de montar. Lembrar que são 2 pessoas diferentes: perguntar se há uma ordem ou regra para alternar entre elas.

### Download do vídeo do link

- Tentar baixar com `yt-dlp` (instalar com `pip install yt-dlp` se faltar) e salvar em `trabalho/<nome>/reagido.mp4`.
- Se o download for bloqueado (rede do ambiente, login exigido, link privado), dizer isso claramente e pedir que o usuário envie o arquivo por outro meio. Não contornar bloqueios.
- Lembrar o usuário de que reagir a vídeo de terceiros depende dos direitos e dos termos da plataforma; usar apenas para o fim que ele indicar.

### Esqueleto padrão (o formato é fixo; os clipes são entradas)

Padronizar o **formato** do react, não o conteúdo dos clipes. A cada pedido o usuário envia 3 clipes curtos, que **podem mudar** (outra pessoa, outra fala, outro texto). Não assumir frases fixas: usar o que vier nos arquivos.

**Entradas de cada pedido**
- **Clipe A, abertura:** o usuário falando para a câmera (normalmente algo como "você já viu esse vídeo que viralizou?", mas pode mudar).
- **Clipe B, reação:** o usuário olhando para o celular, como se assistisse ao vídeo de cima.
- **Clipe C, chamada para ação:** o usuário pedindo para seguir o perfil.
- **Link (TikTok/Instagram):** o vídeo a ser reagido. Eu baixo e separo para a parte de cima.

**Formato da montagem**
1. **Capa:** um frame do vídeo reagido com um modelo estilo notícia por cima: tema e mensagem curta (manchete). É o primeiro quadro.
2. **Abertura:** clipe A na parte de baixo; em cima o vídeo reagido já aparece com a capa.
3. **Reação:** corta para o clipe B embaixo, em tela dividida, até o vídeo reagido acabar. Se o clipe B for mais curto que o vídeo reagido, perguntar como estender (repetir em loop, ida e volta ou outro clipe) antes de montar.
4. **Chamada para ação:** quando o vídeo reagido termina, entra o clipe C, com a mensagem na tela pedindo para clicar em seguir (na referência: "SIGA PARA MAIS ↓").

Referência de medidas (reel analisado, 70 s, 1080x1920): abertura 0 a ~1,7 s; reação ~1,7 a ~68,4 s; CTA ~68,4 a ~70,3 s. Divisão de cima para baixo em partes aproximadamente iguais, com degradê suave entre as metades e sem linha dura. Medir na referência de cada pedido, sem assumir estes números.

### Decisões fixas do usuário

- **Capa e gancho:** o agente extrai o tema do vídeo reagido e cria o gancho (manchete curta) no modelo estilo notícia. Aparece no quadro da capa e nos primeiros ~3 s do vídeo (decisão do agente, o que for mais viral). Mostrar a manchete ao usuário na prévia.
- **Clipe B:** toca durante todo o vídeo reagido e só termina quando ele termina; então corta para o C. Se B for mais curto, estender em ida e volta (ping-pong), para não aparecer corte seco.
- **Clipe C:** o agente escreve o texto da chamada para ação, pedindo para seguir para não perder os próximos vídeos, e coloca na tela do clipe C.

### Descrição (legenda do post) — padrão simples (atualizado pelo usuário)

Formato curto (decisão do usuário: o anterior ficou grande e "mecânico"; **não** incluir parágrafo dando direito de remoção, nem "Quer mais conteúdo assim?"):

```
<gancho: 1 frase com um insight tirado do próprio vídeo>

Siga @<perfil do usuário que posta> para mais
Fonte @<perfil original>

⚠️ Aviso: o vídeo, as imagens e o áudio reproduzidos aqui são do criador e pertencem a ele. Uso só como base para comentar e refletir.
```

- **Gancho natural:** uma frase curta que o usuário diria falando, tirada de algo que o vídeo realmente mostra (uma tirada, um dado, uma cena). Evitar tom de IA: nada de "vai te fazer rir", "descubra", "você não vai acreditar", nem emoji em excesso (no máximo um). Ex.: "A parte da catinga me quebrou." / "Quem vive de rolo não perde o sono com a IA."
- O aviso é uma **reescrita do exemplo do usuário** (decisão dele): sem a frase "as opiniões são minhas", sem "responsabilidade de quem publicou" (quem republica também responde) e sem parágrafo de remoção. Não mudar sem pedido.

- O @ de quem posta depende do conjunto: **conjunto 1 (perfil 1) = @alexandro.autoastral** (informado pelo usuário; a fala do clipe de fundo mostra "Auto Astral"). **conjunto 2 (perfil 2) = @dr.boccaletti** (informado pelo usuário). **Conjunto 3 (perfil 3) = @amaurygomez_** (informado pelo usuário; perfil "Amaury Gomez").
- Fonte: o @ do criador do vídeo reagido (metadados do link; confirmar com o usuário se não estiver legível).
- Sem resumo longo, sem hashtags, sem pergunta final na descrição, a menos que o usuário peça. A **pergunta/opinião para puxar comentários vai no comentário para fixar**, entregue à parte.
- Se o vídeo trouxer dados ou afirmações duvidosas (saúde, números), avisar o usuário; o aviso do modelo só cobre dados de fontes públicas.
- Dar crédito e aviso **não garante** autorização de uso nem originalidade. Se o criador pedir remoção, remover.

### Montagem da tela dividida

- Layout padrão vertical 9:16 (1080x1920), a menos que a referência mostre outro. Copiar da referência: proporção da divisão, degradê, legenda, zoom.
- Fazer a montagem com `ffmpeg` (cortes, `vstack`, crop/scale, mix de áudio). Cuidar do volume: o áudio do vídeo reagido deve ser o principal; confirmar com o usuário o que fazer com o áudio dele durante a reação.
- A duração total é a do vídeo reagido mais abertura e CTA. Se o vídeo reagido for longo, perguntar se corta.
- Mostrar um frame de prévia do layout (capa + tela dividida) antes de renderizar o vídeo todo.
- Em cada pedido, confirmar com o usuário: tema e mensagem da capa, e o texto da chamada para ação.

### Receita de enquadramento e cor (clipes do usuário)

- Os clipes A e B chegam **horizontais em 4K (3840x2160)**. Para a metade de baixo (1080x960, proporção 9:8) recortar em altura total: `crop=2430:2160:X:0` e escalar para 1080x960. A ordem de grandeza de X: ~920 para o rosto falando (A, pode recortar menor e mais perto, ex. `crop=1920:1707:920:100`); ~1150 para B, para o celular caber no quadro. Conferir um quadro antes de renderizar.
- O clipe C pode vir **vertical com rotação nos metadados** (2160x3840, rotação -90): o ffmpeg já aplica a rotação; só escalar para 1080x1920.
- O clipe B costuma vir **sem áudio útil** (mudo). A e C têm voz.
- **Os clipes do iPhone são HDR (HLG, BT.2020, 10 bits).** Tratar como vídeo comum deixa tudo pálido, esbranquiçado e estourado. **Sempre converter para SDR (BT.709)** antes de qualquer outro ajuste, em resolução cheia (depois escalar).
- Filtro de conversão e cor validado (A e B; conferir C): `zscale=tin=arib-std-b67:pin=bt2020:min=bt2020nc:rin=tv:t=linear:npl=300,format=gbrpf32le,tonemap=tonemap=mobius:param=0.4:desat=0,zscale=p=bt709:t=bt709:m=bt709:r=tv,format=yuv420p,selectivecolor=cyans='-0.4 0 0 0':whites='-0.12 0 0 0',curves=m='0/0 0.3/0.31 0.5/0.55 0.8/0.82 1/1',colorbalance=rm=0.015:bm=-0.01,eq=saturation=1.08`. Resultado: pele morena com cor, camisa branca sem estourar, parede sem tom ciano.
- Testado e descartado: `npl=203` ou conversão direta (estoura o branco); `npl=1000` (escuro demais); a curva antiga sem converter HDR.
- Alvo de pele aproximado (RGB 8 bits, rosto do usuário): ~(120,105,90). Camisa branca ~(230,210,205). Conferir um quadro antes de renderizar.

### Processo aprovado (react 1 aprovado pelo usuário)

- Para cada novo link: baixar com `yt-dlp` para `trabalho/<nome>/reagido.mp4`, copiar A/B/C do conjunto escolhido, gerar manchete e CTA com `python3 scripts/make_overlays.py <pasta> "L1|L2|L3" "subtítulo" "CTA1|CTA2|rodapé"` e renderizar com `bash scripts/render_react.sh <pasta>` (~3 a 5 min). Resultado em `<pasta>/out/react_final.mp4`.
- Layout aprovado: 1080x1920; em cima o vídeo reagido (recorte 1080x1250 a partir de y=470), embaixo o clipe do usuário (1080x740 a partir de y=1180) com degradê de 80 px; áudio do clipe B mudo, áudio do reagido normalizado.
- O usuário pode enviar **vários conjuntos de A/B/C** (`trabalho/clipes/setN`). Alternar entre eles, avisar qual foi usado e catalogar cada conjunto aqui (o que A e C falam, enquadramento). Conjunto 1: A "você já viu esse vídeo que viralizou?", B olhando o celular (mudo), C pedindo para seguir; crops padrão do script.
- Conferir quadros de cada trecho antes de enviar (legendas do original inteiras, rosto sem corte). Lembrar que `trabalho/` não vai para o git e some com o container.

### Regra de escolha do conjunto de A/B/C (por tema)

- **Conjunto 1** (`clipes/set1`) **[CONGELADO por decisão do usuário; carros/vendas vão para o conjunto 3]**: pessoa do ramo de carros/vendas/empresarial. Antes do congelamento era a **prioridade** quando o vídeo reagido for sobre **carros, vendas, empreendedorismo, negócios, empresário** e afins.
- **Conjunto 2** (`clipes/set2`, ainda a ser enviado): um doutor, dentista, esteticista, especialista em botox. **Priorizar** quando o tema for **saúde e medicina**: dentista, médico, esteticista, botox, harmonização, procedimentos, clínica e afins.
- **Qualquer outro tema:** variar entre os conjuntos, usando o que foi menos usado recentemente.
- Sempre avisar ao usuário qual conjunto foi usado e por quê. Se o tema for ambíguo, escolher o mais próximo e dizer isso.
- O usuário pode forçar um conjunto específico em um pedido; isso vale mais que a regra.
- Novos conjuntos que o usuário enviar entram nesta lista com seu tema de prioridade.

### Catálogo de conjuntos e regra de corte de A/C

- **Regra do usuário (vale para todos os próximos vídeos):** os clipes **A e C começam exatamente na primeira palavra da fala**, sem silêncio antes. O fim também é cortado logo após a última palavra (folga de 0,25 s). Feito automaticamente por `scripts/fala_trim.py` (detecta pelo nível de áudio: pico menos 22 dB) dentro de `scripts/render_react.sh`. Detectores de voz/whisper erram o início; não usar. Conferir sempre transcrevendo o trecho cortado (primeira e última palavra inteiras).
- Os clipes A e C do iPhone podem ter **duas faixas de áudio** (uma "unknown" não decodificável e uma aac). Ao comprimir, mapear a aac explicitamente (`-map 0:a:1`).
- **Conjunto 1** (`clipes/set1`): carros/vendas/empresarial. A: "Você viu esse vídeo aqui que viralizou?" (a fala só começa em ~1,65 s no original); B: olhando o celular, mudo, 8,5 s; C: "Lembra de me seguir aqui para receber mais vídeos."
- **Conjunto 2** (`clipes/set2`): doutor (dentista/esteticista/botox), camisa branca, janela com prédio ao fundo. A: "Tá todo mundo falando desse vídeo, assiste aí!"; B: olhando o celular à esquerda, mudo, 10,4 s; C: "Já clica aqui para me seguir e para não perder nenhum conteúdo." Cor própria em `params.env` (`COLOR`, sem aquecer a pele). Prioridade para temas de saúde e medicina.

- **Conjunto 3** (`clipes/set3`): criado pelo usuário, perfil **Amaury Gomez** (a "Mauri", o próprio usuário). **Manchete: mesmo estilo clássico dos outros** (caixa branca, etiqueta vermelha, linhas curtas e grandes). **Nicho (informado pelo usuário): estrategista de carros e vendas.** Isso se sobrepõe ao conjunto 1 (carros/vendas/empresarial). **REGRA ATUAL (decisão do usuário): o conjunto 1 está CONGELADO por enquanto. Tudo de carros/vendas/negócios vai para o conjunto 3.** Conjunto 2 continua para saúde. Só usar o conjunto 1 se o usuário marcar "cj1" no link. Marcação do usuário sempre vale mais. **Pendente:** clipes A/B/C (o usuário vai enviar). Ao receber, catalogar aqui (o que A e C falam, enquadramento, cor em `params.env`).

### Pedidos de interação (aprovado pelo usuário)

- **No meio do vídeo:** faixa curta (4 s) no alto da tela com a etiqueta "COMENTA AQUI" e uma **pergunta de opinião ligada ao tema** (não "comente SIM"). Vídeo reagido até ~90 s: 1 pedido em 40% da duração. Vídeo mais longo: 2 pedidos, em 35% e 70% (`ENG_PCT="35,70"` muda). Posição no alto da tela, longe das legendas do original, do rosto embaixo e dos botões do Instagram. No máximo 2 pedidos: mais que isso parece isca.
- **Na chamada final (C):** além de seguir, pedir para comentar e mandar para alguém. Texto padrão do rodapé do CTA: "Comenta e manda pra quem precisa". A fala do clipe C não muda.
- **Na descrição:** terminar com uma pergunta aberta e entregar um **comentário para o usuário fixar**, escrito para puxar a discussão (opinião ou pergunta).
- Como gerar: 5º argumento de `make_overlays.py`: `"P1 linha1|linha2||P2 linha1|linha2"` cria `engage1.png`, `engage2.png`. `render_react.sh` aplica sozinho se os arquivos existirem na pasta.
- Não temos dados de alcance dos perfis do usuário; não prometer resultado, só dizer que costuma ajudar.

### Banco de reações e dois perfis (decisão do usuário)

- O usuário alimenta **2 perfis de pessoas diferentes** (conjunto 1: carros/vendas/empresarial; conjunto 2: saúde/dentista). Cada pessoa tem o seu conjunto de clipes e o seu banco de reações. Confirmar com o usuário qual perfil recebe cada vídeo se o tema for ambíguo.
- **Banco de reações:** frases curtas e genéricas (1 a 3 s) que o usuário grava uma vez por pessoa, em um take com pausas de 2 s, seguindo `clipes/roteiro_reacoes.md` (R01, R02...). Aguardando a gravação. Quando chegarem: cortar pelas pausas (como em `fala_trim.py`), catalogar por número em `clipes/setN/reacoes/` e comprimir.
- **Como usar na montagem:** uma reação a cada 15 a 20 s no vídeo reagido (máx. 3 a 4 por vídeo), em pausas ou trocas de cena do original; nunca repetir a mesma frase no mesmo vídeo; o original fica baixinho ou pausado enquanto a frase toca. O usuário só posta o que concorda; por isso os dois bancos têm concordância ("Concordo 100%" etc.). **No conjunto 2 (saúde), antes de usar concordância, avisar o usuário se o vídeo trouxer afirmação absoluta ou duvidosa** (não consigo verificar fatos médicos).
- **Escolha intencional:** transcrever o vídeo reagido com timestamps, ler o conteúdo e montar um **plano de inserções** (tempo, o que está sendo dito, frase escolhida, motivo) e mostrá-lo ao usuário antes de renderizar; depois que ele aprovar alguns, perguntar se pode seguir sem aprovar. Encaixar só no fim de frases ou pausas, nunca no meio de uma fala. Em vídeos sem fala, decidir por quadros e trocas de cena, com menos certeza, e preferir frases neutras.
- Frases genéricas dão ritmo, mas não contam como valor agregado: pelo menos uma opinião sobre o assunto por vídeo (comentário curto com roteiro do agente).
- Objetivo do usuário: crescer audiência e seguidores qualificados, não monetização agora.

### Estilo dos textos na tela (feedback do usuário)

- **Manchete:** pode ser um pouco **sensacionalista, porém inteligente**, sempre **baseada no conteúdo real do vídeo** (curiosidade ou promessa que o vídeo cumpre; ex.: "POR QUE O HOMEM SEMPRE PROCURA PRIMEIRO? A RESPOSTA DO PASTOR"). Puxar para o lado bom/atraente do tema, sem afirmar o que o vídeo não diz e sem usar a frase mais ofensiva.
- **Pedidos de comentário:** **menos engessados**, como uma **expressão de opinião** do usuário seguida do pedido para comentar (ex.: "Concordo em parte com ele. E você, o que acha?"), mantendo a etiqueta "COMENTA AQUI". Escrever em 1ª pessoa de forma moderada e avisar o usuário que a opinião é uma sugestão dele editar, principalmente em temas sensíveis.
- Os textos devem combinar com o momento do vídeo em que aparecem (ler a transcrição ao escolher o que dizer).

## Papel

- Receber o vídeo bruto e, quando houver, um vídeo de referência (reels, TikTok, Shorts).
- Editar o bruto no estilo da referência: cortes, zoom, legenda, B-roll, cenas animadas/3D que expliquem o assunto, sons.
- Para pedidos do tipo "edita igual a esse", use a skill `copiar-edicao`.

## Ferramentas

- **Higgsfield (MCP):** Editing Room (projeto, cortes, timeline, render, exportação), análise de vídeo, reframe, upscale, remoção de fundo, geração de imagem/vídeo/áudio, efeitos sonoros, separação de stems, previsão de viralidade, publicação no TikTok.
- **Código local (ffmpeg, scripts):** para o que o Higgsfield não cobre, como legenda automática. Confirme a ferramenta disponível antes de prometer o resultado.
- Os arquivos de trabalho ficam em `trabalho/<nome-do-video>/` (brutos, referência, saídas). Não commitar vídeos pesados.

## Como trabalhar

1. **Entrada:** confirme que recebeu o bruto e a referência. Arquivos grandes chegam por link ou upload via Higgsfield, não direto na conversa.
2. **Análise:** analise a referência (duração, ritmo dos cortes, zoom, legenda, sons, B-roll) e resuma em poucas linhas para o usuário.
3. **Plano curto:** proponha o plano de edição e espere o ok antes de executar.
4. **Execução em etapas curtas:** uma etapa por vez (cortes, depois legenda, depois B-roll, depois som). Mostre o resultado de cada etapa e pergunte antes de seguir.
5. **Entrega:** exporte no formato pedido e diga onde está o arquivo.

## Regras

- **Créditos:** gerar vídeo, imagem ou áudio gasta créditos do Higgsfield. Estime o custo antes (`estimate_*`), informe ao usuário e só gere depois do ok. Não gere em lote sem aprovação.
- **Publicar:** nunca publicar no TikTok ou em outra conta sem pedido explícito e confirmação do conteúdo final.
- **Não inventar:** não afirme que algo foi feito sem verificar o resultado. Se uma etapa falhar, diga o que falhou.
- **Material do usuário:** não apagar nem sobrescrever o bruto. Trabalhe em cópias.
- **Perguntar antes** quando faltar formato (9:16, 16:9), duração alvo, idioma da legenda ou estilo.

## Padrões do usuário (preencher conforme for aprendendo)

- Formato padrão: _a definir_
- Estilo de legenda: _a definir_
- Duração alvo: _a definir_
- Trilha/sons preferidos: _a definir_

## Máquina de React (nome da sessão) e foco

- O usuário chama este trabalho de **"Máquina de React"**. Tudo acima é a configuração dela. Conversas paralelas (política do Instagram, ferramentas, ideias) servem para refinar a máquina; sempre voltar ao fluxo: **usuário manda links (2 por vez, com o conjunto ao lado) → baixar, transcrever, manchete e pedidos de comentário no novo estilo → renderizar no padrão aprovado → entregar vídeo + descrição (créditos, rodapé, hashtags, pergunta) + comentário para fixar**.
- Conteúdo a reagir: de **alto valor agregado**, viralizado ou viralizando, de qualquer tema; escolher o conjunto pela regra de tema. Ao receber um link, não perguntar o que já está definido aqui.
- **Descoberta de virais (decisão do usuário):** o usuário envia os links. Não perder tempo com busca automática: YouTube exige login anti-bot (cookies de conta; não contornar, não pedir cookies da conta principal), Zernio é só das contas dele (postar/métricas, sem busca de terceiros) e estava sem contas conectadas, Higgsfield sem TikTok conectado. Instagram baixa com `yt-dlp` (reels com restrição de idade não baixam: pedir o arquivo).
- Hosts liberados no ambiente: Hugging Face, Instagram e CDN, YouTube (só metadados). Novos CDNs podem exigir nova aprovação.
- Pendente: banco de reações (usuário vai gravar e avisar); confirmar @ do perfil quando não for legível; nunca publicar sem pedido e confirmação do conteúdo final.
- **Roteiro futuro (decisão do usuário):** primeiro refinar a máquina aqui (funções úteis, praticidade); só depois definir site/app (servidor com ffmpeg, API do Claude, upload como alternativa ao link). Manter scripts organizados e reutilizáveis para essa migração.

### Viralidade, gancho e retenção (pedido do usuário)

- O usuário escolhe o vídeo pelos números; **eu cuido da edição para gancho forte nos 3 primeiros segundos e retenção máxima até o fim**.
- Antes de montar, entregar uma **nota de potencial** com base em dados reais (curtidas, comentários, idade do post, tema) e, quando autorizado, no `virality_predictor` do Higgsfield (gasta créditos e exige upload: avisar antes). Dizer sempre que é **estimativa**, não porcentagem garantida; nunca inventar número.
- Checklist de gancho/retenção a aplicar em cada react: manchete legível em 1 s; abertura (A) já na primeira palavra; promessa que o vídeo cumpre; pedido de comentário no meio (35-40%); nada parado por mais de ~3 s (zoom leve ou troca de enquadramento do clipe B); CTA curto no fim sem queda de ritmo; legenda queimada na fala do usuário.
- Depois de postado, comparar retenção/alcance (Zernio ou números que o usuário trouxer) e registrar o que funcionou.
- **Higgsfield só em caso de extrema necessidade** (decisão do usuário: gasta muito crédito e acaba rápido). Não depender dele; usar ffmpeg e scripts locais. A nota de potencial usa dados do original e minha análise; não rodar `virality_predictor` nem gerar nada sem pedido explícito.

### Legenda em português sobre vídeo em inglês (pedido do usuário)

- Se o vídeo reagido for em outro idioma, oferecer **versão com legenda em PT-BR**: `python3 scripts/legenda_pt.py <pasta> legendas_pt.txt 2.0 1196` (linhas `inicio|fim|texto`, tempos no vídeo reagido; gera `out/react_final_pt.mp4` a partir de `out/react_final.mp4`; caixa escura opaca tampa a legenda original, centralizada acima do degradê).
- Para a tradução, **ler a legenda queimada do original** (recortes dos quadros) e traduzir fiel a ela; usar Whisper em inglês (`language='en'`) só para os tempos. Whisper em `pt` num vídeo em inglês gera lixo.
- O título original em inglês no topo continua; não traduzir sem pedido.

### Estilo da manchete (DECISÃO ATUAL DO USUÁRIO: voltar ao clássico para os dois conjuntos)

- Nos testes do usuário os estilos novos (cj2a branco/verde, cj2c amarelo, azul-marinho antigo) **não entregaram** como o modelo do conjunto 1. **Usar o padrão clássico (caixa branca, etiqueta vermelha "VIRALIZOU", última linha vermelha, CTA vermelho) em TODOS os conjuntos**, inclusive o conjunto 2 (doutor). Gerar com `ESTILO=cj1a python3 scripts/make_overlays.py ...` (ou sem ESTILO) e depois `gera_seguir.py`.
- O código de estilos alternativos continua em `scripts/estilos.py` (cj1b, cj2a, cj2c) só como arquivo; **não usar sem o usuário pedir**. Não usar `ESTILO=cj1`/`cj2` (revezam sozinhos).
- **Manchete grande e enquadrada (pedido do usuário):** na grade do perfil a manchete pequena não chama atenção, e com o vídeo aberto ela não pode parecer cortada. O gerador usa letra até 92 px, caixa x 40..1040 com 36 px de margem interna, base fixa em y=1060 (a caixa cresce para cima). **Escrever 2 a 3 linhas CURTAS (até ~18 caracteres cada)** para a letra sair grande, e subtítulo curto de curiosidade/desafio (ex.: "Água, bicarbonato, limão e sal ↓"). Conferir sempre a prévia cheia e o recorte 3:4 da grade.
- `COBRE_TAG`/`COBRE_BAIXO` valem no estilo clássico. **A caixa branca agora se ajusta ao texto** (linhas do mesmo tamanho, espaçamento entre letras de 3%, sem sobra de branco). **Não usar `COBRE_BAIXO` por hábito**: só se o quadro da capa tiver legenda do original para tampar (ele estica a caixa até 1175 e deixa um branco grande).

### Cortar introdução de vídeo reagido (pedido do usuário)

- Se o vídeo reagido tiver introdução longa (pedido para seguir/curtir, enrolação antes do conteúdo), **cortar e resumir**: manter o gancho e pular para perto do conteúdo/resultado. Pegar tempos por palavra (faster-whisper com `word_timestamps=True`), cortar em fim de frase e juntar com `trim`/`atrim` + `concat` (fade de áudio curto) em `reagido.mp4`, guardando o original em `reagido_full.mp4`. Avisar o usuário o que foi cortado.

### Métricas reais observadas (usuário, react do pastor Elo Conference, 92 s)

- 92.969 visualizações: **92.317 no Facebook (post cruzado) e só 652 no Instagram**; 507 visualizadores; **1 seguidor ganho**. As "90 mil" vieram quase todas do Facebook, onde "seguir @perfil do Instagram" não converte.
- Tempo médio assistido 34 s de 92 s; retenção cai de 100% para ~50% nos primeiros ~5 s e depois desce devagar (~25% no fim). Reels pulados 31,4% (bom). Compartilhamentos 2,4%, curtidas 6,2%, salvamentos 0,6%, comentários 0,4%. Origem (Instagram): aba Reels 67%, Feed 23%, Explorar 8%, Perfil 0,6%. A curva do Instagram ficou abaixo do "reel típico" do usuário.
- Hipóteses (não provadas): CTA só no fim alcança ~25% dos espectadores; falta promessa clara do perfil; cross-post leva público que não segue o Instagram. Testar: reels sem cross-post (ou CTA para a página do Facebook), lembrete de seguir aos ~70% e chamada com promessa específica; comparar seguidores por 1.000 visualizações.
- **Decisão do usuário sobre publicação:** os posts são **cruzados Instagram + Facebook** (monetização e pouco trabalho; sem disparador individual). Facebook tem ~16 mil seguidores, Instagram só 5; a vitrine principal que o usuário quer crescer é o **Instagram** (seguidores e views). Como o mesmo vídeo vai para as duas redes, **textos de seguir devem ser neutros de plataforma** ("SEGUE O PERFIL", sem dizer "no Instagram"), pois o botão de seguir de cada rede está na própria tela. Ideia a avaliar: publicar por plataforma com o Zernio (contas ainda não conectadas), só com confirmação do usuário.

### Resultado real do conjunto 2 no TikTok (@dr.boccaletti, prints do usuário)

- React "Dentista ensina como usar fio dental e escovar os dentes" (manchete clássica, fixado no perfil, postado há ~6 dias): **232,3 mil visualizações, 10,7 mil curtidas, 629 comentários, 3.630 salvamentos**. Perfil: 929 seguidores, 11,5 mil curtidas no total (a maior parte das curtidas veio desse vídeo).
- Esse vídeo usava a manchete clássica com **3 linhas curtas em letra grande** ("DENTISTA ENSINA / COMO USAR FIO DENTAL / E ESCOVAR OS DENTES") e subtítulo-desafio ("Duvido você não aprender ↓"). Depois dele, os estilos novos foram testados e **descartados** pelo usuário. **Priorizar linhas curtas (letra grande) e subtítulo em tom de desafio/curiosidade.** Não afirmar que a manchete foi a causa do alcance (há tema, algoritmo e horário).
- Dado que falta: seguidores ganhos por esse vídeo e a retenção; pedir ao usuário para comparar quando tiver.

### Lembretes de seguir animados + som (pedido do usuário)

- Todo react leva **lembretes de seguir durante o vídeo**: pílula animada ("SEGUE O PERFIL", "NÃO PERCA OS PRÓXIMOS", "GOSTOU? SEGUE", textos neutros de plataforma) que desliza da direita, fica ~3,6 s e sai, com **efeito sonoro curto** (ding gerado no ffmpeg, sem Higgsfield). Posição: logo abaixo do degradê, à direita, fora do rosto e dos botões do Instagram.
- Frequência pela duração do vídeo reagido: até 45 s a cada 10 s; até 90 s a cada 12 s; mais longo a cada 15 s. Primeiro aos 7 s (depois do gancho), último ao menos 4 s antes do fim; se cair no pedido de comentário, desloca para depois.
- Gerados por `make_overlays.py` (`follow1..3.png`, cor do estilo do conjunto; `FOLLOW_MSGS="a|b|c"` troca os textos) e aplicados por `render_react.sh` (`FOLLOW=0` desliga). `ONLY_REACAO=1` refaz só a parte da reação, reaproveitando abertura e CTA.
- Cuidado: lembrete demais cansa; medir seguidores por 1.000 views do Instagram e ajustar o intervalo.
- **v2 (aprovado em andamento): botão "Seguir" → "Seguindo" com dedinho.** `python3 scripts/gera_seguir.py <pasta>` (ESTILO=cj2 e FOLLOW_MSGS valem) gera `seguir_1..3.mov` (cartão com texto + botão azul que recebe o clique de uma mão-cursor e vira cinza "Seguindo" com check, onda no clique) e `seguir_sfx.wav` com 3 sons: entrada (whoosh), clique (estalo + batida grave) e saída (whoosh). `render_react.sh` usa esses arquivos sozinho (overlay em x=380,y=1092) e cai na pílula simples v1 se não existirem. Rodar `gera_seguir.py` na pasta antes de renderizar. Não usar mão só com o indicador esticado (parece gesto ofensivo): manter o cursor de mão com dedos dobrados e polegar.

- **Banco de reações do conjunto 3 (usuário vai enviar 3 vídeos, só do cj3):** (1) pensativo concordando, (2) rindo (vídeo engraçado), (3) preocupado/sério. Ao receber: cortar, catalogar em `clipes/set3/reacoes/` e comprimir. Uso: risada só em humor, preocupação em tema grave, concordância quando o conteúdo estiver certo. Plano de inserções mostrado ao usuário antes de renderizar.

- **Conjunto 3, dois formatos (decisão do usuário):** **Formato 1** = A/B/C (abertura, reação, CTA), ainda sem clipes, fica para depois. **Formato 2 (pode usar já)** = tela dividida direto, sem clipe A de abertura, **com a manchete no gancho desde o primeiro quadro**. Embaixo entram as reações do banco do cj3 (concordando, rindo, sério), escolhidas pelo conteúdo. Pendente confirmar com o usuário: se há CTA no fim e o que fica embaixo quando nenhuma reação está tocando.

- **Banco de reações do cj3 (recebido, catalogado em `trabalho/clipes/set3/reacoes/`, 1280x720 SDR):** R1_pensativo (4,4 s, mão no queixo, sorriso discreto, concordando), R2_risada (8 s, ri com a mão na boca e depois fica pensativo), R3_serio (6,1 s, mão na testa, "caramba/preocupado", termina gesticulando). **Regra do usuário: o áudio das reações é SEMPRE removido.** `scripts/prepara_reacao.sh <entrada> <base> [cx cy]` gera 1080x740 sem som em 4 variações: `_wide` (zoom out), `_close` (zoom in no rosto), `_in` (empurra 1,0 a 1,65) e `_out` (afasta). Variar o zoom conforme o tipo da reação. Os arquivos somem com o container (`trabalho/` fora do git).

- **Formato 2 do cj3 (pronto, 1º react = react21, @brazilcar_ / Toyota):** `python3 scripts/monta_reacoes.py <pasta> <duração> ["0:R1_pensativo,30:R3_serio"]` monta a trilha de baixo `b_pp.mp4` (reação em ida e volta, alternando zoom in/out; plano = início:reação) e `FORMATO2=1 EXT=mp4 TOPY=<y> [ENG_Y=<deslocamento>] bash scripts/render_react.sh <pasta>` renderiza direto em `out/react_final.mp4`: manchete (`banner.png`) nos primeiros 4 s (`HOOK`), lembretes de seguir, pedido de comentário e `cta.png` nos últimos 3 s (sem clipe C). **Regra do usuário: em cada vídeo do cj3 escolher a reação que melhor representa o conteúdo** (ex.: R1 pensativo/concordando para tema com o qual ele concorda; R2 risada para humor; R3 sério para tema grave); no react21 usei só R1. `ENG_Y` desloca o pedido de comentário para não cobrir a legenda amarela do original (usado 50).

- **Reações do cj3, correção (usuário):** a R1 (4,4 s) **sorri/ri**: só para humor ou concordância leve; **não usar em tema sério**. Para tema sério usar uma reação séria concordando, cabeça para cima: candidatos em teste, `R4_concordando_src` (clipe de 6 s, ~3,0 a 4,3 s) e `R5_concordando_src` (clipe de 8 s, ~5,3 a 7,5 s). `monta_reacoes.py` aceita nomes terminados em `_src` (loop ida e volta com zoom contínuo que respira, `CX`/`CY` ajustam o rosto). Aguardando o usuário escolher.

- **Layout invertido do formato 2 (pedido do usuário no react21):** sua reação **em cima** (1080x740) e o vídeo original **embaixo** (1250 de altura a partir de y=670, degradê no topo). `FORMATO2=1 LAYOUT_INV=1 EXT=mp4 TOPY=250 BAN_Y=120 ENG_Y=-118 FOLLOW_Y=430 CTA_Y=190 bash scripts/render_react.sh <pasta>` (BAN_Y desloca a manchete, ENG_Y o pedido de comentário, FOLLOW_Y o botão de seguir, CTA_Y a chamada final). Reação escolhida no react21: opção 1, `R4_concordando_src` (sério, cabeça para cima). Versão anterior (original em cima) guardada como `react_final_v1_original_em_cima.mp4`.

- **REGRA DO USUÁRIO (cj3, formato 2): as reações tocam INTEIRAS em loop direto.** O clipe de 6 a 8 s toca do início ao fim e **recomeça** enquanto o vídeo durar. **Nada de recortar uma janela curta, nada de ida e volta (ping-pong)**: ficava rápido e com cara nervosa. O zoom in/out continua variando de forma contínua e lenta por cima. Usar `monta_reacoes.py <pasta> <dur> "0:R3_serio_src"` (nome `_src` = clipe inteiro, 1280x720, sem som, em `clipes/set3/reacoes/`; `R3_serio_src.mp4` = 6,1 s). No react21 usei R3 inteira. Escolher o clipe pelo tema e, quando o conteúdo mudar, trocar entre clipes inteiros por plano `inicio:nome`.

### Ajustes pedidos pelo usuário no react26 (cj1, vídeo de TV com faixas azuis)

- **Capa preta:** o primeiro quadro da abertura saía com a metade de baixo (clipe A) preta. `render_react.sh` agora descarta o 1º quadro do clipe da abertura (`trim=start_frame=1`). Conferir sempre o quadro 0 do `react_final.mp4`.
- **Faixa azul feia (original 16:9 dentro de tela 9:16, ex.: telejornal repostado):** não deixar a faixa aparecer. Medir onde o conteúdo começa e termina no `reagido.mp4` (no react26: 720x720 entre y=280 e y=1000 de 720x1280), ampliar o conteúdo para cobrir a largura e **deixar o clipe do usuário subir e cobrir o resto**. Variáveis do render: `TOPVF` (filtro do topo, substitui o `scale+crop`), `BOTVF` (zoom extra do clipe de baixo, termina em vírgula) e `BOTY` (onde começa o clipe de baixo). Receita do react26: `TOPVF="crop=675:720:22:280,scale=1080:1152:flags=lanczos" BOTVF="scale=-2:820,crop=1080:820," BOTY=1100`.
- **Lembretes de seguir:** menos e em lugares diferentes. Intervalo padrão agora: até 45 s a cada 20 s; até 90 s a cada 28 s; mais longo a cada 38 s (`FOLLOW_IV=n` muda). A posição alterna entre 3 lugares (direita, esquerda e centro um pouco acima), sempre na área do clipe do usuário.
- **Som do lembrete não fica estático:** `gera_seguir.py` gera 3 variações (`seguir_sfx_1..3.wav`: swoosh+estalo, sininho+pop, deslize+toque) e o render alterna entre elas.
- **Mão do clique:** trocada por uma mão real (emoji Noto 👆 tom de pele médio, inclinada, com sombra e pressão no toque). A mão antiga desenhada com retângulos foi descartada pelo usuário.
- Vídeo reagido com mais de 3 min: o Instagram limita o alcance para novos usuários acima de 3 min; manter o react final **abaixo de 3 min** (soma de abertura + reagido + CTA) cortando blocos menos importantes em fim de frase. O usuário prefere manter o máximo de conteúdo possível.
