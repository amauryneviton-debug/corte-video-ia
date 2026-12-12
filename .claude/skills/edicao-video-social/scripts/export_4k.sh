#!/usr/bin/env bash
# Exporta video vertical para Instagram/TikTok/Facebook em 4K (2160x3840), com recuperacao de qualidade.
# Uso: export_4k.sh entrada.mp4 saida_4k.mp4 [leve|medio|forte]
# O upscale NAO cria detalhe novo: lanczos + reducao de ruido/blocos + nitidez controlada + grao leve
# (o grao evita aspecto "plastico" e segura bitrate no re-encode da plataforma).
set -euo pipefail
IN="$1"; OUT="$2"; NIV="${3:-medio}"
case "$NIV" in
  leve)  DN="hqdn3d=1.0:1.0:2:2";  SH="unsharp=5:5:0.5:5:5:0.0"; GR=2 ;;
  medio) DN="hqdn3d=2.0:1.5:3:3";  SH="unsharp=5:5:0.8:5:5:0.0"; GR=3 ;;
  forte) DN="hqdn3d=3.5:2.5:4:4";  SH="unsharp=7:7:1.0:5:5:0.0"; GR=4 ;;
  *) echo "nivel: leve|medio|forte"; exit 1 ;;
esac
ffmpeg -v error -y -i "$IN" \
  -vf "${DN},scale=2160:3840:flags=lanczos+accurate_rnd+full_chroma_int,${SH},noise=alls=${GR}:allf=t,format=yuv420p" \
  -c:v libx264 -preset "${PRESET:-slow}" -crf 14 -maxrate 60M -bufsize 120M -profile:v high -level 5.2 \
  -r 30 -g 60 -bf 2 -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 320k -ar 48000 -movflags +faststart "$OUT"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,bit_rate -of default=nw=1 "$OUT"
