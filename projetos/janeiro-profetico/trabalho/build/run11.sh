cd "$(dirname "$0")"
r(){ rm -rf $1/o7; node render.js seg.html "$2" $3 $4 $1/o7; }
N='"fa":150,"fb":150'
r s1 '{"d":7.8,"kick":"LOUVOR","a":"MORGANA","b":"VIEIRA",'$N',"cf":"CONFIRMADA!","pc":"pc/s1.png","pw":560,"pt":840}' s1/bz6 234 &
r p4 '{"d":5,"kick":"PALAVRA","a":"PR. ROBSON","b":"MALDONADO",'$N',"cf":"CONFIRMADO!"}' p4/b6 150 &
(cd .. && python3 -I build/audio6.py) &
wait
for s in s1 p4; do ffmpeg -v error -y -framerate 30 -i $s/o7/%04d.jpg -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 30 v7_$s.mkv & done; wait
ffmpeg -v error -y -f concat -safe 0 -i list7.txt -c copy v7.mkv
ffmpeg -v error -y -i v7.mkv -i mix6.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 22 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart amostra-final-v11.mp4
echo ALLDONE
