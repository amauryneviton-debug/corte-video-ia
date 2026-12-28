cd "$(dirname "$0")"
r(){ rm -rf $1/o6; node render.js seg.html "$2" $3 $4 $1/o6; }
r s1 '{"d":7.8,"kick":"LOUVOR","a":"MORGANA","b":"VIEIRA","fa":250,"fb":200,"cf":"CONFIRMADA!"}' s1/bz6 234 &
r s2 '{"d":7.3,"kick":"LOUVOR","a":"GABRIEL","b":"DE JESUS","fa":250,"fb":178,"cf":"CONFIRMADO!"}' s2/bz6 219 &
r s3 '{"d":7.3,"kick":"LOUVOR","a":"NYCOLLE","b":"SILVEIRA","fa":250,"fb":178,"cf":"CONFIRMADA!"}' s3/bz6 219 &
r p0 '{"d":8.4,"kick":"ADMAA","a":"PR. MARCOS","b":"VINICIO","fa":180,"fb":215,"cf":"PASTOR PRESIDENTE","cs":76,"ct":46,"cw":780}' p0/bz6 252 &
wait
r s4 '{"d":9.4,"kick":"PALAVRA","a":"PR. MARCELO","b":"RIBEIRO","fa":168,"fb":200,"cf":"CONFIRMADO!"}' s4/bz6 282 &
r p2 '{"d":9.7,"kick":"PALAVRA","a":"PR. LUCIEL","b":"PORTELA","fa":190,"fb":215,"cf":"CONFIRMADO!"}' p2/bz6 291 &
r p3 '{"d":5,"kick":"PALAVRA","a":"PR. STEFANI","b":"SANTOS","fa":180,"fb":215,"cf":"CONFIRMADO!"}' p3/b6 150 &
r p4 '{"d":5,"kick":"PALAVRA","a":"PR. ROBSON","b":"MALDONADO","fa":190,"fb":165,"cf":"CONFIRMADO!"}' p4/b6 150 &
wait
r p5 '{"d":10.1,"kick":"PALAVRA","a":"EV. MILMER","b":"ARAÚJO","fa":190,"fb":215,"cf":"CONFIRMADO!"}' p5/bz6 303 &
r p6 '{"d":5,"kick":"PALAVRA","a":"EV. ISAÍAS","b":"SILVA","fa":190,"fb":230,"cf":"CONFIRMADO!"}' p6/b6 150 &
rm -rf intro/o6 outro/o6
node render.js card.html '{"mode":"intro","d":9.4}' . 282 intro/o6 &
node render.js card.html '{"mode":"outro","d":11.2}' . 336 outro/o6 &
wait
echo RENDERDONE
