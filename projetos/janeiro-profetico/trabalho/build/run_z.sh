cd "$(dirname "$0")"
for s in s1 s2 s3 p0 s4 p2; do rm -rf $s/out; done
node render.js seg.html '{"d":12,"kick":"LOUVOR","a":"MORGANA","b":"VIEIRA","fa":250,"fb":200,"cf":"CONFIRMADA!"}' s1/basez 360 s1/out &
node render.js seg.html '{"d":12,"kick":"LOUVOR","a":"GABRIEL","b":"DE JESUS","fa":250,"fb":178,"cf":"CONFIRMADO!"}' s2/basez 360 s2/out &
node render.js seg.html '{"d":12,"kick":"LOUVOR","a":"NYCOLLE","b":"SILVEIRA","fa":250,"fb":178,"cf":"CONFIRMADA!"}' s3/basez 360 s3/out &
wait
node render.js seg.html '{"d":15,"kick":"ADMAA","a":"PR. MARCOS","b":"VINICIO","fa":180,"fb":215,"cf":"PASTOR PRESIDENTE","cs":76,"ct":46,"cw":780}' p0/basez 450 p0/out &
node render.js seg.html '{"d":13.8,"kick":"PALAVRA","a":"PR. MARCELO","b":"RIBEIRO","fa":168,"fb":200,"cf":"CONFIRMADO!"}' s4/basez 414 s4/out &
node render.js seg.html '{"d":15,"kick":"PALAVRA","a":"PR. LUCIEL","b":"PORTELA","fa":190,"fb":215,"cf":"CONFIRMADO!"}' p2/basez 450 p2/out &
wait
for p in s1 s2 s3 p0 s4 p2; do ffmpeg -v error -y -framerate 30 -i $p/out/%04d.jpg -i $p/audio.wav -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -r 30 -c:a pcm_s16le -ar 48000 -shortest $p.mkv; done
ffmpeg -v error -y -f concat -safe 0 -i list2.txt -c copy joined3.mkv
ffmpeg -v error -y -i joined3.mkv -i whoosh.wav -filter_complex "[1]asplit=7[w1][w2][w3][w4][w5][w6][w7];[w1]adelay=3000|3000[a1];[w2]adelay=15000|15000[a2];[w3]adelay=27000|27000[a3];[w4]adelay=39000|39000[a4];[w5]adelay=54000|54000[a5];[w6]adelay=67800|67800[a6];[w7]adelay=82800|82800[a7];[0:a][a1][a2][a3][a4][a5][a6][a7]amix=inputs=8:normalize=0:duration=first,alimiter=limit=0.9[o]" -map 0:v -map "[o]" -c:v libx264 -preset slow -crf 23 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart amostra-final-v4.mp4
echo done
