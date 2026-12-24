#!/usr/bin/env bash
# Uso: prepara_reacao.sh <entrada> <saida_base> [cx cy]   (cx,cy = centro do rosto no vídeo 1280x720)
# Tira o som SEMPRE e gera 1080x740 (metade de baixo): _wide (zoom out), _close (zoom in), _in (empurra), _out (afasta).
set -e
IN="$1"; OUT="$2"; CX=${3:-640}; CY=${4:-330}
ENC="-an -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -r 30"
X0=$((CX-525)); [ $X0 -lt 0 ] && X0=0; [ $X0 -gt 229 ] && X0=229
W="crop=1051:720:$X0:0"
ffmpeg -v error -y -i "$IN" -vf "$W,scale=1080:740:flags=lanczos" $ENC "${OUT}_wide.mp4"
# close: janela 640x438 em torno do rosto
CXC=$((CX-320)); CYC=$((CY-170)); [ $CXC -lt 0 ] && CXC=0; [ $CYC -lt 0 ] && CYC=0
ffmpeg -v error -y -i "$IN" -vf "crop=640:438:$CXC:$CYC,scale=1080:740:flags=lanczos" $ENC "${OUT}_close.mp4"
# empurra / afasta (zoom contínuo de 1.0 a 1.65 sobre o rosto)
FX=$(( (CX-X0)*2 )); FY=$(( CY*2 ))
Z="zoompan=z='ZEXPR':x='min(max($FX-iw/zoom/2,0),iw-iw/zoom)':y='min(max($FY-ih/zoom/2,0),ih-ih/zoom)':d=1:s=1080x740:fps=30"
N=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$IN")
ffmpeg -v error -y -i "$IN" -vf "$W,scale=2102:1440,${Z/ZEXPR/1+0.65*on/$N}" $ENC "${OUT}_in.mp4"
ffmpeg -v error -y -i "$IN" -vf "$W,scale=2102:1440,${Z/ZEXPR/1.65-0.65*on/$N}" $ENC "${OUT}_out.mp4"
