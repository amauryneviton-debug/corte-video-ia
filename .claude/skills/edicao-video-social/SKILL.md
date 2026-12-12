---
name: edicao-video-social
description: Edita vídeo bruto vertical (9:16) para TikTok/Instagram Reels/Facebook com cortes, legendas Inter palavra a palavra, cartões explicativos nas margens seguras do Instagram, selos de pessoas (foto + nome), animação de marcações no rosto e exportação 4K com recuperação de qualidade. Use quando pedirem para editar, cortar em partes, legendar, explicar visualmente ou exportar em 4K um vídeo (procedimentos de clínica, entrevistas, bastidores).
---

# Edição de vídeo para redes sociais (fluxo validado: Botox, Dr. Bocalletti)

Responda sempre em português do Brasil. Traga amostras e peça aprovação a cada etapa; dúvidas de fala/nome voltam para o usuário.

## Regras do usuário (não negociáveis)
- Vídeo autoexplicativo: cartões e animações ilustram o que é dito; termos técnicos ganham explicação.
- Manter TODA a fala do paciente e do doutor; cortar só conversa de terceiros irrelevante e assuntos que possam ser mal interpretados (ex.: esposa do paciente).
- Nenhum texto fixo na tela: tudo entra e sai no tempo necessário.
- Linhas/marcações no rosto só quando o rosto do paciente está visível; com rosto em foco, animação em alta qualidade e realismo.
- Legenda com fonte profissional (Inter), nada com cara de IA.
- Margens seguras do Instagram: topo 290 px, legenda acima de y1500, direita 130 px, esquerda 64 px (1080x1920).
- Só usar fatos verificados em apresentações de pessoas; pedir autorização/confirmação de nomes e grafias.

## Pipeline
1. **Baixar o bruto** (Drive: `https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t`; pode exigir liberar hosts do Drive no ambiente). Extrair áudio 16 kHz mono.
2. **Transcrever** com `scripts/transc_fast.py` (faster-whisper large-v3, beam 1, `initial_prompt` com os termos da área). Decodifique o áudio com ffmpeg para numpy float32 (bug do PyAV). large-v3 roda ~5× mais lento que o tempo real em 4 CPUs: transcreva só os trechos mantidos. Compare com um modelo menor nos trechos duvidosos.
3. **Plano de cortes** (EDL) em segundos do bruto; trechos sem fala (aplicação) em 3–4× sem áudio. Dividir em partes que fecham sozinhas.
4. **Revisar o texto**: dicionário `CORR` (chave = início do segmento com 1 casa decimal; `""` = sem legenda), ver `scripts/corr_p1.py`/`corr_p2.py`. Termos da área: full face, prócero, corrugador, ptose, glabela, blefaroplastia, toxina botulínica.
5. **Montar** com `scripts/parte1.py` / `parte2.py` (mesma estrutura): `parte.py bruto.mov transcricao.json saida [rascunho|final]`. Rascunho = `veryfast crf21`; final = `slow crf16`. Gera ASS com destaque dourado palavra a palavra, cartões vetoriais com barra dourada, loudnorm -16 LUFS.
6. **Selos de pessoas** (foto redonda + nome + selo verificado) quando o doutor cita alguém: `scripts/perfis_lib.py` (`faz(foto, nome, saida)`), lista `MEN` em `parte1.py`, pasta via `PERFIS_DIR`. Peça fotos inteiras e enquadre a cabeça completa; só foto e nome (sem @), salvo pedido.
7. **Animação no rosto**: `scripts/anim_rosto.py` — pontos anatômicos marcados à mão num quadro de referência, rastreamento de pele (Lucas-Kanade, transformação de similaridade em cadeia), brilho dourado "screen" aplicado só sobre pixels de pele (luvas e gaze ficam por cima). Detectores automáticos de landmarks falham em perfil/deitado: não usar.
8. **Exportar 4K**: `scripts/export_4k.sh entrada.mp4 saida_4k.mp4 [leve|medio|forte]` (2160x3840, H.264 High, CRF 14, AAC 320k, bt709). Veja abaixo.
9. Conferir quadros-chave (cartões, legenda, selos) antes de enviar; enviar prévia 540p com `SendUserFile`.

## Recuperar qualidade / 4K
- O bruto é 1080x1920 (HEVC). Subir para 4K **não cria detalhe**: o script faz redução de ruído/blocos (`hqdn3d`), upscale Lanczos, nitidez controlada (`unsharp`) e grão leve que evita aspecto plástico. Em 4K o Instagram preserva mais qualidade após o recompress.
- Níveis: `leve` (bruto bom), `medio` (padrão), `forte` (bruto ruidoso/comprimido). Não exagerar na nitidez em pele.
- Custo: ~16× o tempo do vídeo em 4 CPUs com `slow` (6 min ≈ 100 min). Para rascunhos use `PRESET=veryfast`. Rode em segundo plano (`nohup`) e processe cada parte separadamente.
- Para ganho real de detalhe, upscale por IA (Higgsfield `upscale_video`) exige créditos; verificar `balance` antes (a conta testada tinha 0).
- Render 4K a partir do **vídeo já legendado em 1080** deixa o texto levemente suave; para texto mais nítido, renderize o ASS direto em 2160x3840 (PlayRes dobrado) a partir do bruto.
- Instagram: 9:16, 30 fps, até ~60 Mbps é aceito; manter áudio -16 LUFS.

## Armadilhas já resolvidas
- Dois ffmpeg gravando o mesmo arquivo corrompem o MP4: `pkill ffmpeg` (não só o python) antes de re-renderizar.
- Duas legendas simultâneas: limitar o fim de cada bloco ao início do próximo.
- Cartões cobrindo o rosto do doutor: manter estreitos e dentro da margem.
- Em cenas de marcação no rosto, usar estilo de legenda `LegMarcas` (mais alto) para não colidir com rótulos.
