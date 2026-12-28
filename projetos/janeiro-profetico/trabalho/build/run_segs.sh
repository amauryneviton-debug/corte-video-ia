cd "$(dirname "$0")"
node render.js seg.html '{"d":12,"kick":"LOUVOR","a":"SHIRLEY","b":"CARVALHAES","fa":250,"fb":168,"cf":"CONFIRMADA!"}' s1/base 360 s1/out &
node render.js seg.html '{"d":12,"kick":"LOUVOR","a":"GABRIEL","b":"DE JESUS","fa":250,"fb":178,"cf":"CONFIRMADO!"}' s2/base 360 s2/out &
wait
node render.js seg.html '{"d":12,"kick":"LOUVOR","a":"NYCOLLE","b":"SILVEIRA","fa":250,"fb":178,"cf":"CONFIRMADA!"}' s3/base 360 s3/out &
node render.js seg.html '{"d":13.8,"kick":"PALAVRA","a":"PR. MARCELO","b":"RIBEIRO","fa":196,"fb":196,"cf":"CONFIRMADO!"}' s4/base 414 s4/out &
wait
echo done
