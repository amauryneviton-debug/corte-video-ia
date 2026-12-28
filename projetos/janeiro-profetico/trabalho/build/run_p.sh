cd "$(dirname "$0")"
node render.js seg.html '{"d":15,"kick":"ADMAA","a":"PR. MARCOS","b":"VINICIO","fa":180,"fb":215,"cf":"PASTOR PRESIDENTE","cs":76,"ct":46,"cw":780}' p0/base 450 p0/out &
node render.js seg.html '{"d":15,"kick":"PALAVRA","a":"PR. LUCIEL","b":"PORTELA","fa":190,"fb":215,"cf":"CONFIRMADO!"}' p2/base 450 p2/out &
wait; echo done
