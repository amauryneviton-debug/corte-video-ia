# Janeiro Profético – vídeo de apresentação dos convidados
Pedidos do Amaury (anotados):
- Imagem de todos os trechos: tratar, alta resolução (upscale + nitidez + cor).
- Som de todos os trechos: voz limpa em destaque, "como se estivesse microfonada";
  instrumentos podem ficar ao fundo, mais baixos.
- Montagem final: apresentação de vários pregadores e cantores, com transições e efeitos profissionais.
- Locução profissional apresentando o Janeiro Profético e anunciando cada convidado.
- Esperar o Amaury avisar o fim do envio dos links antes de montar o vídeo final.
- Vertical 9:16, identidade visual azul-marinho e dourado da ADMAA.
- Não mostrar o dia de cada convidado no vídeo (confirmado para o Gabriel de Jesus; vale para todos?).

## Evento
- Janeiro Profético: de 24 a 31 de janeiro.

## Referência dos CANTORES (TikTok @jeovaanissi, "Pâmela Oliveira confirmada", 41s, 720x1280)
- Vídeo do louvor da cantora ao fundo, com tratamento de cor quente (âmbar/laranja) e grão.
- Light leaks / queimados de luz passando por cima, a cada ~5s, também usados como transição (entrada e saída).
- Faixa no topo: letreiro correndo com o nome do evento repetido ("UM NOVO TEMPO").
- Abertura: 0-1s vídeo com luz; ~1.3-3s entra uma FOTO recortada da cantora (sorrindo), surgindo do desfoque, e depois some para o vídeo voltar.
- Nome grande no centro-baixo, fonte display condensada cor creme (PÂMELA / OLIVEIRA em 2 linhas), fixo durante o vídeo.
- "CONFIRMADA!" com círculo desenhado à mão em volta, abaixo do nome.
- Ilustração em traço (ampulheta) à esquerda e texto pequeno vertical repetido no canto inferior direito ("JUB 21 K 24").
- Áudio: o louvor da própria cantora.
- Referência dos PREGADORES: o Amaury vai mandar outra.
- CORES: usar as cores da igreja (azul-marinho e dourado da ADMAA), não o âmbar da referência. Luzes/clarões em tom dourado e azul.
- PALETA (aprox., tirada do logo nas fotos): Azul ADMAA #1F3A93 | Azul-marinho #0A1633 | Branco #FFFFFF | Preto #0A0A0A. Sem dourado.

## Amostra 1 (28/12) — trechos escolhidos (ápice)
- Cantora 1 Morgana Vieira (CONFIRMADO): 13.8–25.8s
- Gabriel de Jesus: 35.0–47.0s
- Nycolle Silveira?: 3.0–15.0s
- Pr. Marcelo Ribeiro?: 36.8–50.6s ("...aqui é casa de crente")
- Áudio: voz separada (Higgsfield separate_stems/htdemucs), voz tratada (EQ presença, compressão, de-esser, leve ambiência), instrumentos -9 dB (pregação -13 dB), -14 LUFS.
- Estrutura: abertura 4s → 3 cantores 12s → pregador 13.8s → encerramento 5s. Sem locução ainda.

## Ordem (28/12)
- Cantores: Morgana Vieira, Gabriel de Jesus, Nycolle Silveira
- Pastores: 1º Pr. Marcos Vinicio (PASTOR PRESIDENTE, não é preletor; esconder legenda/marca OpusClip do vídeo dele), depois preletores: 1º Pr. Marcelo Ribeiro, 2º Luciel (link DgzzablxRmh), mais por vir.
- (28/12) Pedido: mais zoom no rosto (feito: zoom 1.25–1.5x acompanhando o rosto) e voz mais alta (instrumentos -14 dB cantores / -17/-18 dB pregadores, -13 LUFS).
- (28/12) v6: locução ElevenLabs (voz Daniel Mercer, flow AKuUfG39BkNAQ43PbM9e), segmentos 5–10 s, ordem: intro, Morgana, Gabriel, Nycolle, Pr. Marcos (presidente), Pr. Marcelo, Pr. Luciel, Pr. Stefani (foto), Pr. Robson Maldonado (foto), Ev. Milmer Araújo (vídeo), Ev. Isaías Silva (foto recortada, fundo igreja), Ev. Paulo Júnior (vídeo), Pr. R. V. Silva (foto), final.
- Música: base "tema de batalha" (TikTok ZStjMRWTu) sob os pregadores, alta fora da fala e baixa na fala. Intro+cantores com pad provisório até chegar a música geral.
- Scripts: build/plan6.py, photos6.py, audio6.py, run6.sh; mix em build/mix6.wav.
- (28/12) v7: nomes padronizados (Anton 150px nas duas linhas). Nos trechos de vídeo, foto recortada do convidado no canto direito, atrás do nome (build/pc/*.png, seg.html #pcw). Fotos: dl/fotos/. Recortes: build/cut7.py. Script: build/run7.sh.
- Dúvida: usuário escreveu "Gabriel Silva" para o cantor Gabriel de Jesus; mantido "GABRIEL DE JESUS" até confirmar.
- (28/12) v10: recortes de Morgana, Gabriel e Nycolle refeitos com matting (PyMatting) + correções manuais (dl/fotos/*_f.png; build/matte.py, matte3.py, fix_qa.py, s1head.py). Foto do canto agora opaca, escurecendo para navy embaixo (sem transparência sobre o vídeo); bordas laterais cortadas da foto original com fade. Música de abertura = áudio do TikTok ZStjyvfBU (build/musica_abertura.wav). Tema de batalha segue durante as pregações a -12 dB (antes -23).
- (28/12) Confirmado pelo usuário: nome do cantor é GABRIEL DE JESUS (não Gabriel Silva).
- (28/12) v11: Morgana: refeita a borda esquerda das tranças, que estava cortada reta pela letra "E" da parede; Robson: removido o xadrez do PNG que aparecia no topo da cabeça (recorte_orig.png fica como backup); locução: "Pastor Stêfani Santos" regravada (vo/stefani3.mp3), pronúncia "Stêfani" e não "Stephanie".
- (28/12) v12: cortes da locução refeitos pelas pausas reais (envelope de energia). Antes sobravam pedaços da palavra seguinte ("pa" de "pastor", "ja" de "janeiro", "Ni" de "Nicole", "e") e alguns começos vinham cortados ("stor", "Tor" no R. V. Silva). Pr. Marcos agora tem a frase inteira: "com a presença do nosso pastor presidente". Backup: build/audio6_v11.py.
- (28/12) v13: Stefani regravado com tônica no FA (vo/stefani8.mp3, texto 'Estefâni'); medido: sílaba fa mais longa/forte/aguda.
- (28/12) v14: horário 'A PARTIR DAS 19H' no cartão final (card.html .t5; backup card_v12.html) e locução final regravada inteira com 'a partir das 19 horas' (vo/outro19.mp3). Outro 11.2→14.0 s (v8_outro.mkv, list8.txt). Total 114 s.
