---
name: foto-editorial
description: Edita FOTO de pessoas no padrao editorial 4K do usuario - fundo com desfoque leve de lente 35 mm e levemente escuro, pessoas em destaque, luz e cor realistas, flash e ruido corrigidos, rosto original preservado e conferido um a um. Use sempre que chegar foto de pessoa, casal, equipe ou evento com "edita essa foto", "arruma essa foto", "padrao de edicao", "deixa profissional", "foto editorial", ou foto sem texto.
---

# Foto editorial 4K

Recebeu a foto e a ordem, mesmo curta: edite e entregue. Nao pergunte o padrao, ele e este:

1. 4K (3840 px no lado maior), JPEG 95 sem perda de cor.
2. Rosto original: **nunca** recriar, rejuvenescer, alisar, trocar olhar ou sorriso.
3. Visual de lente 35 mm: fundo perde foco com a distancia; chao perto dos pes fica nitido.
4. Fundo com desfoque e escurecimento leves; os logos do painel continuam reconheciveis.
5. Luz editorial de atleta: volume e textura na roupa, pele com poro.
6. Contraste e cor realistas; brilho de flash reduzido na pele; ruido limpo so se existir.
7. Cada rosto conferido antes da entrega.

## Como fazer

```bash
pip install -q numpy pillow onnxruntime "opencv-python-headless<5"
python3 .claude/skills/foto-editorial/scripts/foto_editorial.py FOTO \
  --saida PASTA --pessoas N --mascara PASTA/recorte.npy
```

`N` = numero de rostos que voce conta na foto. O modelo de recorte (970 MB) baixa sozinho uma vez.
O script mede o fundo e reduz a dose se a foto ja veio desfocada ou escura.
Trabalhe fora do repositorio (scratchpad): ele e publico e foto de pessoa nao vai para o Git.

Ajustes, so se o resultado pedir: `--desfoque 1.3` (mais), `0.6` (menos); `--escurecer` igual.
Objeto na mao que borrou (celular, bolsa, trofeu): `--manter "x,y x,y x,y"` com o contorno em pixels da foto. Resto de fundo grudado na pessoa (letra do painel no cabelo): `--tirar`, igual.
Dedo ou sujeira no canto: corte antes so o minimo, numa copia, sem decepar logo nem pes, e avise.

## Conferencia (obrigatoria)

1. O script precisa terminar em `APROVADO`. Se contar rosto errado, passe as caixas em `--rostos "x,y,w,h;..."`. Nunca baixe os limites para passar.
   Ele mede semelhanca, deslocamento dos tracos e textura da pele de cada rosto.
2. Abra `<nome>_conferencia_rostos.jpg` (cima original, baixo editado) e olhe pessoa por pessoa: olhos, sorriso, pele, oculos, barba, sinais.
3. Amplie as bordas: cabelo, orelha, oculos, bone, maos e o que elas seguram, entre os corpos, sapatos. Sem halo nem pedaco cortado.
4. Se falhar, corrija e repita. Nao entregue arquivo `_REPROVADO`.

## Entrega

`<nome>_editorial4k.jpg` e a conferencia de rostos. Diga em poucas linhas o que mudou e o que nao deu.
Seja honesto: 4K por ampliacao nao cria detalhe que a foto nao tem. Se o arquivo veio pequeno ou por WhatsApp, peca o original.

## Nao usar

Gerador de imagem ou upscale com IA (Higgsfield, Picsart, Canva, RealESRGAN): redesenham rosto; o RealESRGAN ja mudou o olhar em rosto pequeno. So com pedido explicito, avisando do risco. Nao mudar corpo nem roupa.
