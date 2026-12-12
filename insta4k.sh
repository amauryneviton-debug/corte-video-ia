#!/usr/bin/env bash
# insta4k.sh - prepara um video para o Instagram com nitidez + grao + bitrate alto.
# Uso: ./insta4k.sh entrada.mov [saida.mp4] [--4k] [--sharp 0.8] [--grain 6] [--bitrate 35]
set -euo pipefail

IN="${1:-}"; [[ -z "$IN" || ! -f "$IN" ]] && { echo "Uso: $0 entrada.mov [saida.mp4] [--4k] [--sharp N] [--grain N] [--bitrate Mbps]"; exit 1; }
shift
OUT=""; [[ "${1:-}" != --* && -n "${1:-}" ]] && { OUT="$1"; shift; }
OUT="${OUT:-${IN%.*}_insta4k.mp4}"

W=1080; H=1920; SHARP=0.8; GRAIN=6; BR=35
while [[ $# -gt 0 ]]; do
  case "$1" in
    --4k) W=2160; H=3840; BR=60 ;;
    --sharp) SHARP="$2"; shift ;;
    --grain) GRAIN="$2"; shift ;;
    --bitrate) BR="$2"; shift ;;
    *) echo "Opcao desconhecida: $1"; exit 1 ;;
  esac; shift
done

# iPhone grava HDR (HLG/Dolby Vision) por padrao: converte para SDR/BT.709 para nao ficar lavado no Instagram
TRC=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$IN" || true)
PRE=""
if [[ "$TRC" == "arib-std-b67" || "$TRC" == "smpte2084" ]]; then
  if ffmpeg -hide_banner -filters 2>/dev/null | grep -q zscale; then
    PRE="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,"
    echo ">> HDR detectado: convertendo para SDR"
  else
    echo ">> HDR detectado, mas este ffmpeg nao tem zscale; as cores podem ficar lavadas."
  fi
fi

# Ordem: escala (lanczos) -> nitidez leve (unsharp) -> grao sutil (noise)
VF="${PRE}scale=${W}:${H}:force_original_aspect_ratio=decrease:flags=lanczos,pad=${W}:${H}:(ow-iw)/2:(oh-ih)/2,\
unsharp=5:5:${SHARP}:5:5:0.0,\
noise=alls=${GRAIN}:allf=t,\
format=yuv420p"

echo ">> ${IN} -> ${OUT}  (${W}x${H}, ${BR} Mbps, nitidez ${SHARP}, grao ${GRAIN})"
ffmpeg -hide_banner -y -i "$IN" -vf "$VF" \
  -c:v libx264 -preset slow -profile:v high -b:v "${BR}M" -maxrate "$((BR*3/2))M" -bufsize "$((BR*2))M" \
  -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 320k -ar 48000 -movflags +faststart "$OUT"
echo ">> Pronto: ${OUT}"
