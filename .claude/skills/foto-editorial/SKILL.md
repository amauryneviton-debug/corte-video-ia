---
name: foto-editorial
description: Edita FOTO de pessoas no padrao editorial 4K do usuario - detalhe de rosto nivel camera profissional de esporte, enquadramento, fundo com desfoque leve de lente 35 mm e levemente escuro, pessoas em destaque, luz e cor realistas, flash e ruido corrigidos, rosto original preservado e conferido um a um. Use sempre que chegar foto de pessoa, casal, equipe ou evento com "edita essa foto", "arruma essa foto", "padrao de edicao", "deixa profissional", "foto editorial", ou foto sem texto.
---

# Foto editorial 4K

Recebeu a foto e a ordem, mesmo curta: edite e entregue. Nao pergunte o padrao, ele e este:

1. Nivel foto de jogador com camera profissional: ao dar zoom, o rosto mostra cilio, iris, fio de cabelo e pele. Saida com 3840 px no lado menor (3:4 = 20 MP).
2. Rosto original: o detalhe novo entra por cima da foto, travado nas feicoes dela. **Nunca** recriar, rejuvenescer, alisar, trocar olhar ou sorriso.
3. Visual de lente 35 mm: fundo perde foco com a distancia; chao perto dos pes fica nitido.
4. Fundo com desfoque e escurecimento leves; os logos do painel continuam reconheciveis.
5. Luz editorial de atleta, equilibrada: volume e textura na roupa, pele com poro.
6. Contraste e cor realistas; brilho de flash reduzido na pele; ruido limpo so se existir.
7. Enquadramento sempre examinado (secao abaixo).
8. Cada rosto conferido antes da entrega.

## Enquadrar (faca antes, com `--quadro x,y,w,h`)

- Corte no limite do painel do evento: nao pode aparecer a emenda, os ilhoses, a parede nem a cortina acima. O painel costuma estar inclinado: meca a borda nos dois lados e use a mais baixa.
- Prefira 3:4 (ou 4:5). Tire dedo, sobra de chao e vazio. Deixe respiro acima da cabeca e abaixo dos pes; nunca corte pe, mao ou cabelo.
- Foto espontanea com gente em volta: corte na cintura ou acima do joelho e deixe fora quem atravessa a frente. Pessoa ao fundo que entrou no recorte: `--tirar`.
- Mantenha inteiro o logo da marca do usuario, se couber.

## Como fazer

```bash
pip install -q numpy pillow onnxruntime "opencv-python-headless<5"
python3 .claude/skills/foto-editorial/scripts/foto_editorial.py FOTO \
  --saida PASTA --pessoas N --quadro X,Y,W,H --mascara PASTA/recorte.npy
```

`N` = numero de rostos que voce conta na foto. Os modelos (1 GB) baixam sozinhos uma vez.
Leva cerca de 1 min por rosto: rode em segundo plano. `--mascara` guarda recorte e detalhe, e os ajustes seguintes saem em 15 s. Mudou o `--quadro`, use outro nome de mascara. Uma foto por vez (memoria).
O script mede o fundo e reduz a dose se a foto ja veio desfocada ou escura.
Trabalhe fora do repositorio (scratchpad): ele e publico e foto de pessoa nao vai para o Git.

Ajustes, so se o resultado pedir: `--desfoque 1.3` (mais), `0.6` (menos); `--escurecer` igual.
Objeto na mao que borrou (celular, bolsa, trofeu): `--manter "x,y x,y x,y"` com o contorno em pixels da foto. Resto de fundo grudado na pessoa (letra do painel no cabelo): `--tirar`, igual.
Letra miuda gravada (placa, trofeu): `--texto` com o contorno, porque a super-resolucao embola letra.
Todas as coordenadas sao da foto inteira, mesmo com `--quadro`.

## Conferencia (obrigatoria)

1. O script precisa terminar em `APROVADO`. Se contar rosto errado, passe as caixas em `--rostos "x,y,w,h;..."`. Nunca baixe os limites para passar.
   Ele mede semelhanca, deslocamento dos tracos, textura da pele e se o recorte comeu parte do rosto (`corte`).
   Rosto de perfil ou de lado: passe `--rostos`, o detector so acha rosto de frente.
   Se reprovar por pouco, ache a causa (ja foi degrau no tratamento de brilho, nao o rosto).
2. Abra `<nome>_conferencia_rostos.jpg` (cima original, baixo editado) e olhe pessoa por pessoa: olhos, sorriso, pele, oculos, barba, sinais. Amplie os olhos e a pele a 100%: pinta, ruga ou cilio que a original nao tem e defeito.
3. Amplie as bordas: cabelo, orelha, oculos, bone, maos e o que elas seguram, entre os corpos, sapatos. Sem halo nem pedaco cortado.
4. Se falhar, corrija e repita. Nao entregue arquivo `_REPROVADO`.

## Antes de editar

- Olhe cada rosto da original a 100%. Se ja vier com defeito (olho apagado, rosto borrado por retoque do celular), nao edite nem reconstrua: avise e peca a foto sem o retoque (Fotos > Editar > Reverter).
- HEIC do iPhone: `pip install pillow-heif` e converta para PNG guardando o perfil de cor (`icc_profile`).

## Entrega

`<nome>_editorial4k.jpg` e a conferencia de rostos. Diga em poucas linhas o que mudou e o que nao deu.
Seja honesto: o detalhe fino e reconstruido a partir do que a foto mostra; nao iguala o arquivo da camera. O chat reduz a foto ao enviar: para o melhor resultado, peca a original pelo Drive.

## Nao usar

Gerador de imagem, restaurador de rosto (GFPGAN, CodeFormer) ou upscale de terceiros (Higgsfield, Picsart, Canva, RealESRGAN): redesenham rosto. So com pedido explicito, avisando do risco. Testados e piores no rosto: RealWebPhoto e ClearReality (escurecem a iris), nomos2-atd e RealPLKSR (quadriculado). Nao mudar corpo nem roupa.
