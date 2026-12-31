set -e
# Uso: render_react.sh <pasta>  (a pasta tem A.${EXT:-mov} B.${EXT:-mov} C.${EXT:-mov} reagido.mp4 banner.png cta.png)
# Opcional por variável: ACROP BCROP (padrão do set1, clipes horizontais 4K).
SD="$(cd "$(dirname "$0")" && pwd)"
cd "$1"; mkdir -p out
[ -f params.env ] && . ./params.env
COLOR=${COLOR:-"colorbalance=rm=0.015:bm=-0.01,eq=saturation=1.08"}
ACROP=${ACROP:-"crop=2700:1850:570:0"}; BCROP=${BCROP:-"crop=3070:2104:770:0"}
[ -f cover_src.png ] || ffmpeg -v error -ss 0.2 -i reagido.mp4 -frames:v 1 -y cover_src.png
# A e C começam na primeira palavra e terminam logo após a última (sem silêncio)
if [ -z "$FORMATO2" ]; then
read AS AD < <(python3 "$SD/fala_trim.py" A.${EXT:-mov})
read CS CD < <(python3 "$SD/fala_trim.py" C.${EXT:-mov})
echo "A: início $AS dur $AD | C: início $CS dur $CD"
fi
HDR="zscale=tin=arib-std-b67:pin=bt2020:min=bt2020nc:rin=tv:t=linear:npl=300,format=gbrpf32le,tonemap=tonemap=mobius:param=0.4:desat=0,zscale=p=bt709:t=bt709:m=bt709:r=tv,format=yuv420p,selectivecolor=cyans='-0.4 0 0 0':whites='-0.12 0 0 0',curves=m='0/0 0.3/0.31 0.5/0.55 0.8/0.82 1/1',$COLOR"
RAMP="format=yuva420p,geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='255*clip(Y/80,0,1)'"
ENC="-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -r 30 -c:a aac -b:a 192k -ar 48000 -ac 2"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 reagido.mp4)
echo "duração reagido: $D"
# B processado (1080x820, sem áudio) e ida e volta
if [ -z "$FORMATO2" ] && { [ -z "$ONLY_REACAO" ] || [ ! -f b_pp.mp4 ]; }; then
ffmpeg -v error -y -i B.${EXT:-mov} -an -vf "$BCROP,$HDR,scale=1080:740,fps=30" -c:v libx264 -crf 14 -pix_fmt yuv420p b_proc.mp4
ffmpeg -v error -y -i b_proc.mp4 -filter_complex "[0:v]split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0" -c:v libx264 -crf 14 -pix_fmt yuv420p b_pp.mp4
fi
echo "B pronto"
# 1) abertura
if [ -z "$ONLY_REACAO" ] && [ -z "$FORMATO2" ]; then
ffmpeg -v error -y -loop 1 -framerate 30 -i cover_src.png -ss $AS -t $AD -i A.${EXT:-mov} -loop 1 -framerate 30 -i banner.png -filter_complex \
"[0:v]${TOPVF:-scale=1080:-2:flags=lanczos,crop=1080:1250:0:${TOPY:-470}},format=yuv420p[top];\
[1:v]$ACROP,$HDR,scale=1080:740,fps=30,trim=start_frame=1,setpts=PTS-STARTPTS,${BOTVF}$RAMP[bot];\
color=c=black:s=1080x1920:r=30[bg];[bg][top]overlay=0:0[t1];[t1][bot]overlay=0:${BOTY:-1180}[t2];[t2][2:v]overlay=0:0,format=yuv420p[v];\
[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]" \
-map "[v]" -map "[a]" -t $AD $ENC out/seg1.mp4
echo "abertura pronta"
fi
if [ -n "$ONLY_INTRO" ]; then printf "file 'out/seg1.mp4'\nfile 'out/seg2.mp4'\nfile 'out/seg3.mp4'\n" > list.txt; ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy out/react_final.mp4; echo "FINAL OK"; exit 0; fi
# 2) reação (com pedidos de comentário engage*.png, se existirem: 1 pedido em 40%, 2 pedidos em 35% e 70% da duração; ENG_PCT="35,70" muda)
NE=$(ls engage*.png 2>/dev/null | wc -l)
if [ "$NE" -eq 1 ]; then PCTS="${ENG_PCT:-40}"; elif [ "$NE" -ge 2 ]; then PCTS="${ENG_PCT:-35,70}"; fi
EXTRA_IN=""; EXTRA_F=""; LAST="t2"; i=0
IFS=',' read -ra PA <<< "${PCTS:-}"
for f in $(ls engage*.png 2>/dev/null | sort); do
  i=$((i+1)); st=$(python3 -c "print(round($D*${PA[$((i-1))]}/100,2))"); en=$(python3 -c "print(round($st+4,2))")
  EXTRA_IN="$EXTRA_IN -i $f"; EXTRA_F="$EXTRA_F;[$LAST][$((i+1)):v]overlay=0:${ENG_Y:-0}:enable='between(t,$st,$en)'[o$i]"; LAST="o$i"
  echo "pedido de comentário $i: $f de ${st}s a ${en}s"
done
# lembretes de seguir animados + efeito sonoro (follow1..3.png; FOLLOW=0 desliga). Intervalo: <=45 s: 20 s; <=90 s: 28 s; mais longo: 38 s (FOLLOW_IV=n muda). Posição alterna entre 3 lugares; o som alterna entre 3 variações. Se cair em cima de um pedido de comentário, desloca para depois dele.
NI=$((NE+2)); FOLLOW_F=""; FOLLOW_A=""; NS=0
SEG=0; [ -f seguir_1.mov ] && [ -f seguir_sfx.wav ] && SEG=1   # botão Seguir->Seguindo com dedinho (scripts/gera_seguir.py); sem ele cai na pílula simples
if [ "${FOLLOW:-1}" != "0" ] && { [ "$SEG" = 1 ] || [ -f follow1.png ]; }; then
  [ -f sfx.wav ] || ffmpeg -v error -y -f lavfi -i "sine=f=1175:d=0.09" -f lavfi -i "sine=f=1760:d=0.25" -filter_complex "[0]afade=t=out:st=0.05:d=0.04[a];[1]afade=t=out:st=0.04:d=0.21[b];[a][b]concat=n=2:v=0:a=1,volume=2.5,aresample=48000" sfx.wav
  if [ "$SEG" = 1 ]; then NF=$(ls seguir_[0-9].mov | wc -l); else NF=$(ls follow*.png | wc -l); fi
  PLAN=$(python3 - "$D" "${PCTS:-}" "$NE" <<'PY'
import sys
D=float(sys.argv[1]); pcts=[float(x) for x in sys.argv[2].split(',') if x]; ne=int(sys.argv[3])
iv=int(__import__("os").environ.get("FOLLOW_IV","0")) or (20 if D<=45 else 28 if D<=90 else 38)
eng=[(D*p/100-1.0,D*p/100+5.0) for p in pcts[:ne]]
t=7.0; out=[]
while True:
    moved=True
    while moved:
        moved=False
        for a,b in eng:
            if a<t+3.6 and t<b: t=b+0.5; moved=True
    if t+3.6>D-4: break
    out.append(round(t,2)); t+=iv
print(' '.join(map(str,out)))
PY
)
  k=0
  for st in $PLAN; do
    k=$((k+1)); en=$(python3 -c "print(round($st+3.6,2))"); n=$(( (k-1) % NF + 1 ))
    if [ "$SEG" = 1 ]; then
    EXTRA_IN="$EXTRA_IN -i seguir_$n.mov"
    FP=$(( (k-1) % 3 )); case $FP in 0) FX=380; FDY=0;; 1) FX=30; FDY=0;; 2) FX=205; FDY=-34;; esac
    FOLLOW_F="$FOLLOW_F;[$NI:v]setpts=PTS+$st/TB[sg$k];[$LAST][sg$k]overlay=$FX:$(( ${FOLLOW_Y:-1092} + FDY )):eof_action=pass[f$k]"; LAST="f$k"; NI=$((NI+1))
    else
    EXTRA_IN="$EXTRA_IN -i follow$n.png"
    FOLLOW_F="$FOLLOW_F;[$LAST][$NI:v]overlay=x='if(lt(t-$st,0.4),1080-660*(1-pow(1-(t-$st)/0.4,3)),if(gt(t-$st,3.2),420+660*pow((t-$st-3.2)/0.4,2),420))':y=1192:enable='between(t,$st,$en)'[f$k]"; LAST="f$k"; NI=$((NI+1))
    fi
    echo "lembrete de seguir $k: follow$n.png de ${st}s a ${en}s"
  done
  NS=$k
  for j in $(seq 1 $NS); do
    st=$(echo $PLAN | cut -d' ' -f$j); ms=$(python3 -c "print(int($st*1000))")
    if [ "$SEG" = 1 ]; then SF=seguir_sfx_$(( j % 3 + 1 )).wav; [ -f "$SF" ] || SF=seguir_sfx.wav; EXTRA_IN="$EXTRA_IN -i $SF"; else EXTRA_IN="$EXTRA_IN -i sfx.wav"; fi
    FOLLOW_A="$FOLLOW_A;[$NI:a]adelay=${ms}:all=1,volume=1.0[s$j]"; NI=$((NI+1))
  done
fi
if [ "$NS" -gt 0 ]; then
  MIXIN="[a0]"; for j in $(seq 1 $NS); do MIXIN="$MIXIN[s$j]"; done
  AUD="[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a0]$FOLLOW_A;${MIXIN}amix=inputs=$((NS+1)):normalize=0:duration=first[a]"
else
  AUD="[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]"
fi
# FORMATO2 (cj3): tela dividida direto; manchete (banner.png) nos primeiros ${HOOK:-4} s e CTA (cta.png) nos últimos 3 s. b_pp.mp4 = trilha de baixo pronta (scripts/monta_reacoes.py).
if [ -n "$FORMATO2" ]; then
  EXTRA_IN="$EXTRA_IN -loop 1 -framerate 30 -i banner.png -loop 1 -framerate 30 -i cta.png"
  CT=$(python3 -c "print(round($D-3,2))")
  FOLLOW_F="$FOLLOW_F;[$LAST][$NI:v]overlay=0:${BAN_Y:-0}:enable='lt(t,${HOOK:-4})'[h1];[h1][$((NI+1)):v]overlay=0:${CTA_Y:-0}:enable='gte(t,$CT)'[h2]"; LAST="h2"
fi
if [ -n "$LAYOUT_INV" ]; then   # reação (b_pp) em cima 1080x740, vídeo reagido embaixo (1250 de altura a partir de y=670, degradê no topo dele)
FC="[0:v]scale=1080:-2:flags=lanczos,crop=1080:1250:0:${TOPY:-250},fps=30,$RAMP[top];\
[1:v]format=yuv420p[bot];color=c=black:s=1080x1920:r=30[bg];[bg][bot]overlay=0:0:shortest=0[t1];[t1][top]overlay=0:670:shortest=0[t2]$EXTRA_F$FOLLOW_F;[$LAST]format=yuv420p[v];$AUD"
else
FC="[0:v]${TOPVF:-scale=1080:-2:flags=lanczos,crop=1080:1250:0:${TOPY:-470}},fps=30,format=yuv420p[top];\
[1:v]${BOTVF}$RAMP[bot];\
color=c=black:s=1080x1920:r=30[bg];[bg][top]overlay=0:0:shortest=0[t1];[t1][bot]overlay=0:${BOTY:-1180}:shortest=0[t2]$EXTRA_F$FOLLOW_F;[$LAST]format=yuv420p[v];$AUD"
fi
ffmpeg -v error -y -i reagido.mp4 -stream_loop -1 -i b_pp.mp4 $EXTRA_IN -filter_complex \
"$FC" \
-map "[v]" -map "[a]" -t $D $ENC out/seg2.mp4
echo "reação pronta"
if [ -n "$FORMATO2" ]; then cp out/seg2.mp4 out/react_final.mp4; echo "FINAL OK"; exit 0; fi
if [ -n "$ONLY_REACAO" ]; then printf "file 'out/seg1.mp4'\nfile 'out/seg2.mp4'\nfile 'out/seg3.mp4'\n" > list.txt; ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy out/react_final.mp4; echo "FINAL OK"; exit 0; fi
# 3) chamada para seguir
ffmpeg -v error -y -ss $CS -t $CD -i C.${EXT:-mov} -loop 1 -framerate 30 -i cta.png -filter_complex \
"[0:v]$HDR,scale=1080:1920,fps=30[v0];[v0][1:v]overlay=0:0,format=yuv420p[v];\
[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]" \
-map "[v]" -map "[a]" -t $CD $ENC out/seg3.mp4
echo "CTA pronta"
printf "file 'out/seg1.mp4'\nfile 'out/seg2.mp4'\nfile 'out/seg3.mp4'\n" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy out/react_final.mp4
echo "FINAL OK"
