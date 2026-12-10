# Pipeline de produção (versão operacional)

Cada vídeo percorre estas etapas. Ferramentas e IDs reais estão em `CLAUDE.md`.

1. **Roteiro** (Claude) a partir do calendário. Conteúdo de valor, gancho nos 3 primeiros segundos, frases curtas, números por extenso. Aprovação do Amaury.
2. **Voz** (clone no Higgsfield): Seed Audio (principal), ElevenLabs e MiniMax em rodízio. Uma voz por vídeo.
3. **Imagem** (Soul v2): cena de frente, fundo de estúdio aprovado, cabelo liso para trás.
4. **Animação**: movimento de corpo e gestos (Genjutsu, em teste) + sincronia labial com a voz clonada (`sync_so`). Cotar antes e conferir rosto e voz.
5. **Edição** (ffmpeg + HTML/Playwright em `tools/edicao/`, ou as skills do Amaury no desktop): legenda palavra por palavra, zooms de ênfase, cartelas numeradas, efeitos sonoros (catálogo Epidemic Sound do Higgsfield), música baixa, formato 9:16 1080p.
6. **Revisão do Amaury** (as primeiras 2 semanas, tudo).
7. **Agendamento** no Zernio (Instagram @amaurygomez_, TikTok @_amaurygomez) com legenda e rótulo de conteúdo gerado por IA.
8. **Métricas** semanais (Zernio) alimentam o próximo calendário.

## Realismo sem enganar
Realismo vem de roteiro com opinião, ritmo natural, gestos e edição. O rótulo de IA das plataformas fica ligado. Só o rosto e a voz do Amaury, com consentimento dele.

## Controle de custo
- Voz: grátis até 12/12/2026 (ilimitado). Depois, cerca de 1,4 crédito por fala de 15 s. Gerar em lote antes do prazo.
- Imagem Soul: 0,12 por imagem. Vídeo: o gasto principal; cotar sempre antes (ver `video-animacao.md`).
- Edição por ffmpeg e HTML não gasta crédito.
