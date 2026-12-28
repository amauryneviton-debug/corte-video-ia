cd "$(dirname "$0")"
r(){ rm -rf $1/o7; node render.js seg.html "$2" $3 $4 $1/o7; }
N='"fa":150,"fb":150'
r s1 '{"d":7.8,"kick":"LOUVOR","a":"MORGANA","b":"VIEIRA",'$N',"cf":"CONFIRMADA!","pc":"pc/s1.png","pw":560,"pt":840}' s1/bz6 234 &
r s2 '{"d":7.3,"kick":"LOUVOR","a":"GABRIEL","b":"DE JESUS",'$N',"cf":"CONFIRMADO!","pc":"pc/s2.png"}' s2/bz6 219 &
r s3 '{"d":7.3,"kick":"LOUVOR","a":"NYCOLLE","b":"SILVEIRA",'$N',"cf":"CONFIRMADA!","pc":"pc/s3.png","pw":580,"pt":830}' s3/bz6 219 &
r p0 '{"d":8.4,"kick":"ADMAA","a":"PR. MARCOS","b":"VINICIO",'$N',"cf":"PASTOR PRESIDENTE","cs":76,"ct":46,"cw":780}' p0/bz6 252 &
wait
r s4 '{"d":9.4,"kick":"PALAVRA","a":"PR. MARCELO","b":"RIBEIRO",'$N',"cf":"CONFIRMADO!","pc":"pc/s4.png","pw":660,"pt":800}' s4/bz6 282 &
r p2 '{"d":9.7,"kick":"PALAVRA","a":"PR. LUCIEL","b":"PORTELA",'$N',"cf":"CONFIRMADO!","pc":"pc/p2.png","pw":600,"pt":830}' p2/bz6 291 &
r p3 '{"d":5,"kick":"PALAVRA","a":"PR. STEFANI","b":"SANTOS",'$N',"cf":"CONFIRMADO!"}' p3/b6 150 &
r p4 '{"d":5,"kick":"PALAVRA","a":"PR. ROBSON","b":"MALDONADO",'$N',"cf":"CONFIRMADO!"}' p4/b6 150 &
wait
r p5 '{"d":10.1,"kick":"PALAVRA","a":"EV. MILMER","b":"ARAÚJO",'$N',"bm":14,"cf":"CONFIRMADO!","pc":"pc/p5.png","pw":580,"pt":840}' p5/bz6 303 &
r p6 '{"d":5,"kick":"PALAVRA","a":"EV. ISAÍAS","b":"SILVA",'$N',"cf":"CONFIRMADO!"}' p6/b6 150 &
r p7 '{"d":10.6,"kick":"PALAVRA","a":"EV. PAULO","b":"JÚNIOR",'$N',"bm":14,"cf":"CONFIRMADO!","pc":"pc/p7.png","pw":560,"pt":840}' p7/bz6 318 &
r p8 '{"d":5,"kick":"PALAVRA","a":"PR. R. V.","b":"SILVA",'$N',"cf":"CONFIRMADO!"}' p8/b6 150 &
wait
for s in s1 s2 s3 p0 s4 p2 p3 p4 p5 p6 p7 p8; do ffmpeg -v error -y -framerate 30 -i $s/o7/%04d.jpg -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 30 v7_$s.mkv & done; wait
cp v6_intro.mkv v7_intro.mkv; cp v6_outro.mkv v7_outro.mkv
printf "file 'v7_%s.mkv'\n" intro s1 s2 s3 p0 s4 p2 p3 p4 p5 p6 p7 p8 outro > list7.txt
ffmpeg -v error -y -f concat -safe 0 -i list7.txt -c copy v7.mkv
ffmpeg -v error -y -i v7.mkv -i mix6.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 22 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart amostra-final-v7.mp4
echo ALLDONE
