# Animação do clone falando — resultados dos testes (10/12/2026)

Meta: rosto igual ao do Amaury, a voz dele (clone), boca sincronizada e gestos naturais de braço e corpo.

| Teste | Custo | Resultado |
|---|---|---|
| Grok Video 1.5 Lite (5 s, imagem inicial) + Sync Lipsync 3 (`sync_so`) com a voz clonada | 5 + 18,15 créditos | Rosto fiel ao Soul e voz idêntica ao clone. Boca sincronizada. Quase sem movimento de braço. Sync custa cerca de 4,4 créditos por segundo de fala. |
| Seedance 2.0 Mini (480p, 4 s) com imagem inicial e áudio de referência | 2 créditos | **Descartado.** Gera gestos bons, mas troca o rosto (pele, sorriso) e gera uma voz própria: o áudio de referência não vira a fala. |

Cotações de referência: Grok Video 1.5 15 s 720p = 67,5 créditos; MAGI-2 15 s = 37,5; Seedance 2.5 draft 4 s = 12.
Nenhum modelo de vídeo entra no plano ilimitado do usuário (só áudio e algumas imagens).

## Caminho em teste (próximo)
1. Amaury grava 10–15 s de frente, com mãos e braços como numa explicação normal (720p, abaixo de 10 MB).
2. Genjutsu (`hf_mult_motion_control`) transfere os gestos desse vídeo para a imagem do Soul v2. Cotar antes.
3. Sync Lipsync 3 aplica a voz clonada.
4. Conferir semelhança de rosto e de voz antes de mostrar.

## A comparar depois
- Google Flow / Veo: não está no Higgsfield. Comparar naturalidade e custo se o Amaury trouxer um clipe de lá.
- Kling 3.0 e 4.0, Seedance 2.5 e Wan 2.7: testar em 480p ou draft se o caminho do Genjutsu não bastar.
- Regra: sempre checar o áudio do clipe e a semelhança do rosto antes de dizer que um teste deu certo.
