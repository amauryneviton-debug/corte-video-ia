# Retomada da edição final (Botox, Dr. Bocalletti)

Estado: Partes 1 e 2 APROVADAS (Parte 1 = 5:43 com animação das linhas; Parte 2 = 5:35 sem a pergunta da frequência).
Falta apenas: render final + Insta 4K de cada parte e entrega individual ao usuário (parte1 e parte2 separadas).
Vídeos NÃO vão no Git. O bruto (1,67 GB) está no Google Drive, pasta "Dr. Bocalletti", arquivo copy_721BC198-….mov, id 1wOszorsHpY9H2muUp-eXEKfbZKH8zEYG.
Baixar: https://drive.usercontent.google.com/download?id=1wOszorsHpY9H2muUp-eXEKfbZKH8zEYG&export=download&confirm=t
(exige hosts drive.google.com e drive.usercontent.google.com liberados no ambiente `corte-video-ia`; já foram aprovados antes).

## Passos
1. Baixar o bruto para `bruto/bruto.mov` (fora do repositório).
2. `pip install faster-whisper` NÃO é necessário: as transcrições estão em `projeto-botox/transcricoes/`.
3. Ajustar caminhos em `projeto-botox/run_final.sh` (scratchpad) e rodar:
   `ANIM_ROSTO=projeto-botox/anim/anim_marcas.mp4 PERFIS_DIR=projeto-botox/perfis python3 -I .claude/skills/edicao-video-social/scripts/parte1.py bruto/bruto.mov projeto-botox/transcricoes/p1_lv3.json final/p1 final`
   (idem parte2.py com p2_lv3.json). Cada parte separada.
4. Passar CADA parte por `.claude/skills/insta-4k/scripts/insta4k.sh parteN.mp4 parteN_insta4k.mp4 --4k` (modo automático). ~90 min por parte em 4 CPUs; rodar com nohup, uma de cada vez. Pode usar `PRESET`/menos tempo só se o usuário pedir.
5. Conferir um quadro, enviar cada arquivo individualmente (SendUserFile; se não couber, Google Drive).
Responder sempre em português.
