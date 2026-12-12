#!/usr/bin/env bash
set -e
cd /tmp/claude-0/s/581447430715/scratchpad
export ANIM_ROSTO=$PWD/anim_out/anim_marcas.mp4 PERFIS_DIR=$PWD/perfis
S=/home/user/corte-video-ia/.claude/skills/insta-4k/scripts/insta4k.sh
for n in 1 2; do
  python3 -I scripts/parte$n.py bruto/bruto.mov bruto/p${n}_lv3.json final/p$n final
  cp final/p$n/parte${n}_final.mp4 final/parte$n.mp4
  echo "RENDER_FINAL_$n_OK"
  bash $S final/parte$n.mp4 final/parte${n}_insta4k.mp4 --4k
  echo "INSTA4K_${n}_OK"
done
echo TUDO_PRONTO
