---
name: insta-4k
description: Deixa videos com qualidade "Insta 4K" para Instagram/Reels/Stories (nitidez leve, grao/textura, bitrate alto, HDR->SDR) e recupera qualidade de videos ja editados ou comprimidos (CapCut, WhatsApp, baixados). Use quando pedirem "melhorar qualidade", "insta 4k", "recuperar qualidade", "exportar para Instagram", "deixar nitido", "dar textura/grao no video" ou ao finalizar qualquer edicao de video vertical.
---

# Insta 4K

Pipeline com ffmpeg: [restauracao opcional] -> escala lanczos -> nitidez leve -> grao -> H.264 de bitrate alto.
O script e `scripts/insta4k.sh` (relativo a esta skill).

## Quando usar cada modo
| Situacao | Comando |
|---|---|
| Video bom (gravado no celular, exportado em 4K do CapCut) | `insta4k.sh in.mp4` |
| Quero 4K vertical (2160x3840) | `insta4k.sh in.mp4 out.mp4 --4k` |
| Video ja editado/comprimido, com blocos, borrado ou ruido (baixado, WhatsApp, export fraco) | `insta4k.sh in.mp4 out.mp4 --restore` |
| Gravado em 60 fps | `... --fps 60` |
| Ajuste fino | `--sharp 0.8` (0.5-1.5), `--grain 6` (0-12), `--bitrate 35` (Mbps) |

## Passos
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
