# corte-video-ia
Projeto criado via Lasy - corte-video-ia

## insta4k.sh
Prepara vídeo para o Instagram (nitidez + grão + bitrate alto, HDR→SDR).
Skill: `.claude/skills/insta-4k` (ver SKILL.md). Ex.: `.claude/skills/insta-4k/scripts/insta4k.sh video.mov saida.mp4 --restore`

## Agência de IA (equipe de agentes)
Skill orquestradora: `.claude/skills/agencia` (fluxo e regras; um perfil por negócio em `perfis/`, modelo em `perfis/_modelo.md`).
Agentes em `.claude/agents/`: espiao, estrategista, copywriter, comercial, diretor, editor-video,
motion-designer, designer-carrossel, designer-pagina, social-media, gestor-trafego, ti,
mais roteirista-video, revisor-compliance e analista-dados.
Entregas de cada campanha ficam em `campanhas/<slug>/` (vídeos fora do Git).
Dinheiro e publicação sempre exigem aprovação explícita (campanhas nascem pausadas).
