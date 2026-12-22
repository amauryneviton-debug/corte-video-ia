---
name: edicao-video-social
description: Processo padrao, do inicio ao fim, para editar videos de Botox (e similares) gravados em clinica para Instagram/TikTok/Facebook em 9:16: baixa do Drive, transcreve, corta, legenda em Inter, cartoes explicativos, selos de pessoas, animacao de marcacoes no rosto, divide em partes, passa pela skill insta-4k, entrega e escreve a descricao. Use sempre que o usuario enviar um video bruto (Drive ou upload) para editar.
---

# Edicao de video de Botox: processo padrao (so o que funcionou)

Responder SEMPRE em portugues. O usuario grava em 4K, sobe no Drive e espera qualidade maxima com textura. Ao receber um bruto, siga este processo sem pedir que ele o repita.

**Antes de tudo:** as travas de `estudio` (agulha, sangue, consentimento, regra do conselho) valem acima deste arquivo.

## Gatilho: "edita pra mim"
Quando o usuario disser so "edita pra mim" (com o video no Drive ou em upload), execute TUDO sozinho, sem ele lembrar de nada: este processo, a adaptacao para fonte 4K (item abaixo), `insta-4k`, a entrega em 1080x1920 e as descricoes. Pare apenas nos pontos de aprovacao (plano de cortes, amostra, duvidas de grafia/nomes) e na entrega.

### Checagem obrigatoria no inicio de todo video
1. `ffprobe` do bruto: se for 4K (2160x3840), ajustar ANTES de editar: `W,H = 2160,3840`; `SAFE_*` e tamanhos de fonte/cartoes x2; `PlayResX/Y` do ASS igual a `W,H`; selos e animacao do rosto em escala x2 (coordenadas de referencia x2). Se for 1080x1920, usar os valores padrao.
2. Testar o ajuste numa amostra de ~10 s (legenda, cartao, selo) e conferir um quadro, so entao renderizar tudo.
3. Entrega para Instagram: montar a partir do bruto 4K e sair em 1080x1920, `insta-4k` sem `--4k` (o Instagram publica em 1080; o usuario aceitou entregar assim para testar). 4K so se ele pedir.

## 0. Regras fixas do usuario
- Autoexplicativo: cartoes e animacoes ilustram o que e dito; termo tecnico ganha explicacao (full face, protero = "prócero", corrugador, glabela, ptose, blefaroplastia, toxina botulinica).
- Video ENXUTO: so o melhor da fala, priorizando o que o doutor explica do procedimento. Tirar respiracao, tempo ocioso, repeticao e fala fora da narracao do procedimento. Sempre mandar amostra antes do render final.
- Cortar: conversa de terceiros irrelevante, assuntos que possam ser mal interpretados (ex.: familiares do paciente), e **perguntas sem resposta** (cortar a pergunta e o silencio apos ela).
- Nada de texto fixo na tela: tudo entra e sai no tempo necessario.
- Linhas/marcacoes no rosto so com o rosto do paciente visivel; com rosto em foco, animacao realista e de alta qualidade. Se o rosto estiver pequeno/de costas, usar so cartoes.
- Legenda Inter (SemiBold), destaque dourado palavra a palavra. Nada com cara de IA.
- Margens seguras Instagram (1080x1920): topo 290, legenda acima de y1500, direita 130, esquerda 64. Cartoes estreitos, sem cobrir o rosto do doutor.
- Pessoas citadas pelo doutor: selo com foto redonda + nome + selo verificado (sem @, salvo pedido). Pedir fotos inteiras e enquadrar a cabeca completa. So fatos verificados em apresentacao do paciente; pedir autorizacao de nome/imagem.
- Perguntar ao usuario so o que nao da para decidir sozinho (grafia de nomes, termos ouvidos duvidosos). Mostrar amostras e esperar aprovacao antes do render final.

## Aplicacao: seringa e sangue
- Aplicacao visivel: desfoque rastreado SO na seringa/agulha e no ponto de aplicacao, justo; nao desfocar o resto (livro, lapis de marcacao).
- Sangue: cortar; se o corte quebrar a fala, so aquele trecho em preto e branco ou com desfoque sutil.

## Prova na tela e apresentacao da pessoa
- Foco principal: o procedimento. O resto apoia e nao compete.
- Fala que der para comprovar ganha prova discreta no momento em que e dita: imagem, ilustracao, dado ou selo. Poucas por vez, sem cobrir rosto nem procedimento.
- So use prova conferida em fonte confiavel (anote a fonte na entrega) e imagem propria, licenciada ou autorizada. Ilustracao nao pode parecer exame, foto ou resultado real. Sem como comprovar, nao mostre; fala clinica que pareca errada, avise o usuario.
- Apresentacao da pessoa (cargo, empresa): a partir do que ela diz no video e do perfil que o usuario mandar (Instagram: conector Apify). Mostre em momento propicio, so fato publico e confirmado, com autorizacao.
- Video de referencia nao e necessario: siga este padrao.

## Falas completas, duracao e reflexo (correcoes do usuario)
- Nenhuma palavra ou frase cortada: nao cortar pelo horario do Whisper. Achar a pausa no audio (energia baixa) antes e depois da frase e conferir transcrevendo de novo cada trecho e a previa inteira. Cada trecho precisa fazer sentido com o seguinte.
- Duracao: pode ir ate 2:59 (menos de 3 min) quando houver conteudo bom: paciente falando da empresa, doutor explicando o procedimento (os dois sao os principais) e a chamada final completa.
- Selo de pessoa: foto de perfil do Instagram dela, nao recorte do video.
- Quem grava aparece no espelho: borrar em TODOS os quadros. Detectar rostos pequenos em cada quadro (OpenCV YuNet), separar o de quem grava por reconhecimento (SFace), preencher falhas pelo movimento da camera, nao borrar o rosto de quem esta na frente e conferir folhas de close.
- Antes do 4K, mandar previa leve do corte inteiro para aprovacao.

## 1. Obter o bruto
Drive: `https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t` (hosts `drive.google.com` e `drive.usercontent.google.com` precisam estar liberados no ambiente; se bloqueados, pedir aprovacao de `update_environment`). Baixar para pasta nova; extrair audio 16 kHz mono.

## 2. Transcrever
`scripts/transc_fast.py` (faster-whisper large-v3, beam 1, `initial_prompt` com os termos). Decodificar o audio com ffmpeg para numpy float32. large-v3 e ~5x mais lento que o tempo real em 4 CPUs: transcreva so os trechos mantidos; use modelo menor so para comparar trechos duvidosos. Medir RMS do audio para achar silencios (aplicacao sem fala).

## 3. Plano de cortes e divisao em partes
- EDL em segundos do bruto; trechos sem fala em 3-4x e sem audio (so os que nao tem pergunta/resposta).
- Dividir o conteudo em partes que fecham sozinhas; dividir cada parte em duas (~2:30-3:15) no ponto em que o assunto muda, abrindo em frase completa. Ordem de postagem: 1A, 1B, 2A, 2B.
- Mostrar o plano ao usuario e esperar aprovacao.

## 4. Montar
Modelos de montagem na branch `claude/zen-cray-cr3vxs` (`git show origin/claude/zen-cray-cr3vxs:.claude/skills/edicao-video-social/scripts/parte1.py`; tambem `anim_rosto.py`). Sao especificos de um video: copie para o scratchpad e adapte. `parte.py bruto.mov transcricao.json saida [rascunho|final]`. Dicionario `CORR` (chave = inicio do segmento com 1 casa decimal) corrige o texto; `""` = sem legenda. Rascunho `veryfast crf21`, final `slow crf16`. Selos: `perfis_lib.py` + lista `MEN` (variavel `PERFIS_DIR`). Animacao do rosto: `anim_rosto.py` (variavel `ANIM_ROSTO`), com pontos anatomicos marcados a mao num quadro de referencia + rastreamento de pele Lucas-Kanade + brilho dourado so sobre pixels de pele; cena de marcacao usa legenda `LegMarcas` (mais alta).
- **Fonte 4K (quando pedirem saida em 4K):** montar e legendar direto em 2160x3840 a partir do bruto 4K (dobrar PlayRes do ASS, margens seguras e tamanhos x2; ajustar `W,H` e `SAFE_*`). Nao reduzir para 1080 para depois subir. Testar com uma amostra curta antes do render completo.

## 5. Qualidade/textura (obrigatorio, automatico)
Passar CADA parte final, separadamente, pela skill `insta-4k` (`.claude/skills/insta-4k/scripts/insta4k.sh arquivo.mp4 saida_insta4k.mp4 [--4k]`), modo automatico. Para o Instagram usar sem `--4k`; `--4k` so quando o usuario pedir arquivo em 4K.
- Custo: ~15x o tempo do video em 4 CPUs. Rodar em segundo plano com `setsid nohup ... &` (nohup sozinho morre).
- **Renders longos em pedacos retomaveis**: dividir o arquivo em ~60 s (`-f segment -c copy`), converter cada pedaco e pular os ja prontos (arquivo `.ok`), juntar com `concat -c copy`.
- Nunca deixar dois ffmpeg gravando o mesmo arquivo; `pkill ffmpeg` (nao so o python) antes de refazer.

## 6. Entrega
- Antes de entregar, conferir o reflexo de quem grava quadro a quadro nos trechos com espelho, sobretudo com a camera em movimento e nas bordas de cada intervalo borrado.
- O chat aceita arquivo de ate 400 MiB. Para caber: comprimir o `_insta4k` a ~12 Mbps (`-b:v 12M -maxrate 16M -bufsize 24M`, `-c:a copy`) e enviar com `SendUserFile` (cada arquivo individual).
- Para ser rapido: enviar primeiro o 1080p final e depois o tratado, deixando claro qual e qual. Conferir duracao e um quadro antes de enviar. Se precisar de link, Zernio (`media_get_media_presigned_url`) gera link publico (avisar que qualquer um com o link baixa). Drive nao aceita upload de video grande por aqui.
- Orientar postagem: usar o arquivo `_insta4k`, passar sem WhatsApp, nao reeditar no app, "Enviar na mais alta qualidade", Wi-Fi. Postar so com confirmacao do usuario (Zernio).

## 7. Descricao (legenda do post)
Curta e resumida. Comeca apresentando o paciente do zero (nome e cargo, so com autorizacao por escrito) e acompanha o que e dito na parte (1-2 frases) + 3-4 hashtags. So fatos ditos no video ou verificados; nunca inventar @, preco ou promessa.

## 8. O que NAO funciona (descartar)
- Landmarks automaticos (MediaPipe) no rosto: falham com paciente deitado/de perfil/touca.
- Higgsfield para animar anatomia (sem creditos); "Edit IA Pro"/"Motion Pro" nao existem aqui.
- Pausar render com SIGSTOP: o ambiente mata os processos.
- Subir um 1080p para 4K: nao cria detalhe.
- Enviar arquivo > 400 MiB no chat; subir video no Drive pelo conector.
- Agrupar legendas sobrepostas, cartoes largos que cobrem o doutor, legendas baixas sobre rotulos de marcacao.
