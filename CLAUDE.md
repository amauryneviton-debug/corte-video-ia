# corte-video-ia

## Edicao de video
- Ao terminar QUALQUER edicao de video (corte, legenda, B-roll, etc.), passe o resultado pela skill `insta-4k` antes de entregar.
- A skill e AUTOMATICA: nao pergunte qual modo usar; ela escolhe restore ou padrao sozinha. Aplique mesmo que o usuario esqueca de pedir.
- O video pode vir por upload no chat ou por link (Drive, direto, Instagram/TikTok/YouTube): obtenha sozinho conforme a skill.
- Varios videos: processe cada um separado, sem unir, e entregue individualmente para baixar.
- Nunca sobrescreva o arquivo original; a saida vai em `<nome>_insta4k.mp4`.
- Confira um quadro do resultado antes de entregar e avise se a fonte e ruim demais para recuperar.
- Nao versione videos no Git (arquivos grandes): entregue por link (ex.: Google Drive) ou upload.
- EXCECAO: videos criados do zero (animacao/desenho, motion graphics, narracao gerada) NAO passam pela `insta-4k`; ela e so para video gravado.
- Idioma: responder em portugues.

## Videos de Botox (memoria do processo)
- Todo bruto de Botox do Dr. Bocalletti segue a skill `edicao-video-social` do inicio ao fim (Drive -> transcricao -> cortes -> legenda/cartoes/selos/animacao -> divisao em partes -> `insta-4k` em 4K -> entrega -> descricao curta). Nao perguntar o processo de novo.
- O usuario grava em 4K, sobe no Drive e quer textura e qualidade maxima.
- Perguntas sem resposta, conversa de terceiros e assuntos delicados (ex.: esposa do paciente) sao cortados.
- Aperfeicoar a skill a cada video: registrar o que funcionou e remover o que falhou.
- Gatilho "edita pra mim": rodar o processo completo da skill `edicao-video-social` sem pedir nada, incluindo a adaptacao para fonte 4K (W,H=2160x3840, margens/fontes x2, amostra de teste antes do render) e `insta-4k --4k`.
