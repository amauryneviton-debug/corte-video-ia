# Personagem (rosto e corpo) — Amaury Gomez

Criado no Higgsfield em 10/12/2026 como Element de categoria personagem, com fotos enviadas pelo próprio Amaury.

- element_id: `e906bfe1-3090-43a4-a9ee-23ae33abdaea`
- handle: `char_amaury-gomez`
- Uso em prompt: `<<<e906bfe1-3090-43a4-a9ee-23ae33abdaea>>>`

## Referências usadas (5 fotos)
1. Corpo inteiro sentado (showroom)
2. Sorrindo, dentro do carro
3. Blazer e camisa branca, sorrindo
4. Olhando de lado, dentro do carro
5. Terno preto (PNG sem fundo)

## Pendências
- O vídeo de 9 s foi recusado pelo Higgsfield (erro 422) junto com as fotos; ficou de fora.
- Faltam fotos de perfil esquerdo/direito, rosto de baixo para cima e corpo inteiro em mais poses.
- Logo "Auto Show" aparece na camisa e nas placas das fotos 1 e 2; evitar no enquadramento final.
- Escolher o penteado oficial (as fotos variam).
- Nada foi gerado ainda com o personagem: a semelhança não foi avaliada.

## Atualização — Soul (clone de rosto) em treino
- Os testes com Element e com fotos de referência (nano_banana) NÃO ficaram parecidos: nota 2 do Amaury (sem barba, pele com marcas, sorriso diferente).
- Treino de Soul iniciado em 10/12/2026: soul_id `7a98ff00-7730-4af7-a382-1d7af447955d` (tipo soul_2, ~10 min).
- 11 imagens: 5 fotos + 6 quadros extraídos do vídeo de 9 s (todos de frente, barba cheia, expressão triste/séria).
- Custo: 25 créditos (saldo 120 -> 95).
- Uso depois de pronto: generate_image com model `soul_2` e este soul_id.
- Limitação conhecida: poucos sorrisos no treino (3 fotos). Se o sorriso não ficar fiel, reforçar com fotos novas sorrindo.

## Atualização: Soul v2 aprovado (10/12/2026)

- **Soul v2 (aprovado):** `b182556a-c553-41c1-a619-c1169c53060c` ("Amaury Gomez v2"), treinado com 19 imagens: as 11 do primeiro Soul mais 8 quadros de 7 vídeos curtos (sorriso com dentes, boca aberta, perfis e 3/4).
- O Soul v1 (`7a98ff00-7730-4af7-a382-1d7af447955d`) fica como reserva.
- **Resultado:** o usuário aprovou rosto, corpo, barba e sorriso ("o rosto ficou excelente", "o corpo tá bom"). Único ajuste pedido: cabelo penteado para trás, liso e assentado (estilo old money), sem fios soltos.
- **Custo:** treino 25 créditos; cada imagem de teste 0,12.
- **Modelo:** `soul_2` com `soul_id` acima, 9:16, 2k.

### Prompt-base aprovado (meio corpo)

> Medium shot, waist-up, of a Brazilian man with a full dark beard, hair neatly slicked back in a clean old money style, smooth combed back with a sharp tidy finish, no part, no flyaways, no messy strands, wearing a plain black t-shirt, standing a step back from the camera, looking at camera with a wide natural smile showing his teeth, relaxed confident expression, soft indoor light, shot on iPhone, realistic skin with natural texture, blue textured wall in the background

### Regras
- Usar sempre o Soul v2 (não Element nem fotos como referência: ficaram parecidos 2/10).
- Manter o cabelo liso para trás em todo prompt.
- Próximo passo: animar as imagens aprovadas com a voz clonada e revisar com o usuário antes de qualquer publicação.
