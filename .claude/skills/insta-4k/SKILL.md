---
name: insta-4k
description: Deixa videos com qualidade "Insta 4K" para Instagram/Reels/Stories (nitidez leve, grao/textura, bitrate alto, HDR->SDR) e recupera qualidade de videos ja editados ou comprimidos (CapCut, WhatsApp, baixados). Funciona sozinha: decide o modo, aceita video por link ou upload e nao precisa de perguntas. Use quando pedirem "melhorar qualidade", "insta 4k", "recuperar qualidade", "exportar para Instagram", "deixar nitido", "dar textura/grao no video" ou ao finalizar qualquer edicao de video vertical.
---

# Insta 4K

Pipeline com ffmpeg: [restauracao opcional] -> escala lanczos -> nitidez leve -> grao -> H.264 de bitrate alto.
O script e `scripts/insta4k.sh` (relativo a esta skill).

## Modo AUTOMATICO (padrao, nao pergunte ao usuario)
O usuario pode esquecer de pedir ou de escolher o modo. Portanto:
- NUNCA pergunte "restore ou padrao?". O script decide sozinho pelos bits por pixel da fonte (< 0.12 bpp ou largura < 1000 px -> restore). Ele imprime `>> Auto: ... restore=0|1`; informe a escolha ao final.
- So force `--restore` / `--no-restore` se o usuario pedir explicitamente.
- Se o usuario nao disse nada alem de "edita/finaliza o video", aplique a skill mesmo assim ao final.

## De onde vem o video (resolva sozinho)
| Origem | Como obter |
|---|---|
| Upload no chat | arquivo em `/root/.claude/uploads/...` (caminho informado na mensagem) |
| Link direto (.mp4/.mov) | `curl -L -o in.mp4 "<url>"` |
| Link Google Drive | ferramentas Google Drive (`download_file_content`) ou `curl -L` se publico |
| Link Instagram/TikTok/YouTube | `yt-dlp -o in.mp4 "<url>"` (instale com `pip install yt-dlp` se faltar) |
| Arquivo ja no repositorio/pasta | use o caminho |
Baixe em uma pasta nova e vazia, nunca rode o video como codigo. Varios videos: processe CADA um separado (nao una), mantendo a ordem e o nome (`parte1_insta4k.mp4`, ...).

## Entrega
- Entregue cada arquivo individualmente, pronto para baixar e postar (use o envio de arquivos ao usuario; se for grande, suba no Google Drive e passe o link).
- Diga em uma linha por video: modo escolhido (auto) e resolucao final.

## Ajustes manuais (so se pedirem)
`--4k` (2160x3840), `--fps 60`, `--sharp 0.8` (0.5-1.5), `--grain 6` (0-12), `--bitrate 35` (Mbps), `--restore`, `--no-restore`.

## Passos (apos obter o video)
1. Confirme que `ffmpeg` e `ffprobe` existem (`which ffmpeg`). Se faltar: `apt-get install -y ffmpeg` (Linux) ou `brew install ffmpeg` (Mac).
2. Inspecione a entrada: `ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,bit_rate,color_transfer -of default=nw=1 in.mp4`.
   - Bitrate baixo (< ~8 Mbps em 1080p) ou aparencia de blocos -> use `--restore`.
   - `color_transfer` = `arib-std-b67` ou `smpte2084` -> e HDR; o script converte sozinho para SDR.
3. Rode o script. Nunca sobrescreva o original: a saida padrao e `<nome>_insta4k.mp4`.
4. Gere um quadro para conferir antes/depois: `ffmpeg -ss 1 -i out.mp4 -frames:v 1 frame.png` e olhe a imagem. Se o grao ficou visivel demais, reduza `--grain`; se ha halos nas bordas, reduza `--sharp`.
5. Entregue o caminho do arquivo e lembre o usuario: no Instagram ativar "Enviar na mais alta qualidade" (Configuracoes > Sua atividade > Uso do app e mídia), postar no Wi-Fi e nao reeditar no app.

## Regras
- Limite real do `--restore`: ele limpa artefatos e afia, mas nao inventa detalhe que nao existe. Avise o usuario quando a fonte for muito ruim.
- Nao suba o grao acima de ~10 nem a nitidez acima de ~1.5: a compressao do Instagram destroi o excesso.
- Upscale de 720p para 4K nao traz nitidez real; prefira 1080x1920 nesses casos.
- Processar em lote: faca um loop `for f in *.mp4; do insta4k.sh "$f"; done`.

## Referencia dos filtros usados
- `pp=ha/va/dr` deblock (remove blocos de compressao); `hqdn3d=2:1.5:3:3` reducao de ruido leve (so em `--restore`)
- `scale=...:flags=lanczos` escala de alta qualidade
- `unsharp=5:5:<sharp>:5:5:0` nitidez
- `noise=alls=<grain>:allf=t` grao temporal
- `libx264 -preset slow -profile:v high -b:v 35M` + `-movflags +faststart`
