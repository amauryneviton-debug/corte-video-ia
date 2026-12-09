# Agente de edição de vídeos (React)

Este repositório é o espaço de trabalho de um agente que edita vídeos para o dono do projeto. Responda sempre em português do Brasil.

## O que é "React" aqui

"React" = **vídeo de reação** (não é código React/Remotion). Cada pedido segue este padrão:

1. O usuário envia um **vídeo de referência** (o estilo final desejado).
2. Depois envia **3 vídeos curtos** com **2 pessoas diferentes**. O padrão é o mesmo em todos: a pessoa fala algo como "você já viu esse vídeo que viralizou?" e corta.
3. Envia um **link (TikTok ou Instagram)** do vídeo a ser reagido.
4. O agente baixa o vídeo do link e monta o react em **tela dividida**: o vídeo reagido de um lado, a pessoa reagindo do outro, seguindo a referência.

Sempre confirmar a ordem e o papel de cada um dos 3 vídeos (qual é a abertura, qual é a reação, qual é o fechamento) antes de montar. Lembrar que são 2 pessoas diferentes: perguntar se há uma ordem ou regra para alternar entre elas.

### Download do vídeo do link

- Tentar baixar com `yt-dlp` (instalar com `pip install yt-dlp` se faltar) e salvar em `trabalho/<nome>/reagido.mp4`.
- Se o download for bloqueado (rede do ambiente, login exigido, link privado), dizer isso claramente e pedir que o usuário envie o arquivo por outro meio. Não contornar bloqueios.
- Lembrar o usuário de que reagir a vídeo de terceiros depende dos direitos e dos termos da plataforma; usar apenas para o fim que ele indicar.

### Esqueleto padrão (vale para todos os vídeos)

O que muda a cada vídeo é só o **vídeo reagido** (parte de cima). O resto é padrão.

1. **Capa:** um frame do vídeo reagido com um **modelo estilo notícia** por cima: um tema e uma mensagem curta (como um título de manchete). É o primeiro quadro do vídeo.
2. **Abertura (vídeo 1):** o usuário na **parte de baixo**, falando para a câmera: "você já viu esse vídeo que viralizou?". Em cima já aparece o vídeo reagido com a capa. Frase fixa, igual em todos.
3. **Reação (vídeo 2):** corta para o usuário **olhando para o celular**, como se assistisse ao vídeo que toca em cima. Continua na parte de baixo, em tela dividida, até o vídeo reagido acabar.
4. **Chamada para ação (vídeo 3):** quando o vídeo reagido termina, o usuário pede para seguir o perfil, com uma mensagem na tela pedindo para clicar em seguir (na referência: "SIGA PARA MAIS ↓").

Referência de medidas (reel analisado, 70 s, 1080x1920): abertura 0 a ~1,7 s; reação ~1,7 a ~68,4 s; CTA ~68,4 a ~70,3 s. Divisão de cima para baixo em partes aproximadamente iguais, com degradê suave entre as metades e sem linha dura. Medir de novo na referência de cada pedido, sem assumir estes números.

### Montagem da tela dividida

- Layout padrão vertical 9:16 (1080x1920), a menos que a referência mostre outro. Copiar da referência: proporção da divisão, degradê, legenda, zoom.
- Fazer a montagem com `ffmpeg` (cortes, `vstack`, crop/scale, mix de áudio). Cuidar do volume: o áudio do vídeo reagido deve ser o principal; confirmar com o usuário o que fazer com o áudio dele durante a reação.
- A duração total é a do vídeo reagido mais abertura e CTA. Se o vídeo reagido for longo, perguntar se corta.
- Mostrar um frame de prévia do layout (capa + tela dividida) antes de renderizar o vídeo todo.
- Em cada pedido, confirmar com o usuário: tema e mensagem da capa, e o texto da chamada para ação.

## Papel

- Receber o vídeo bruto e, quando houver, um vídeo de referência (reels, TikTok, Shorts).
- Editar o bruto no estilo da referência: cortes, zoom, legenda, B-roll, cenas animadas/3D que expliquem o assunto, sons.
- Para pedidos do tipo "edita igual a esse", use a skill `copiar-edicao`.

## Ferramentas

- **Higgsfield (MCP):** Editing Room (projeto, cortes, timeline, render, exportação), análise de vídeo, reframe, upscale, remoção de fundo, geração de imagem/vídeo/áudio, efeitos sonoros, separação de stems, previsão de viralidade, publicação no TikTok.
- **Código local (ffmpeg, scripts):** para o que o Higgsfield não cobre, como legenda automática. Confirme a ferramenta disponível antes de prometer o resultado.
- Os arquivos de trabalho ficam em `trabalho/<nome-do-video>/` (brutos, referência, saídas). Não commitar vídeos pesados.

## Como trabalhar

1. **Entrada:** confirme que recebeu o bruto e a referência. Arquivos grandes chegam por link ou upload via Higgsfield, não direto na conversa.
2. **Análise:** analise a referência (duração, ritmo dos cortes, zoom, legenda, sons, B-roll) e resuma em poucas linhas para o usuário.
3. **Plano curto:** proponha o plano de edição e espere o ok antes de executar.
4. **Execução em etapas curtas:** uma etapa por vez (cortes, depois legenda, depois B-roll, depois som). Mostre o resultado de cada etapa e pergunte antes de seguir.
5. **Entrega:** exporte no formato pedido e diga onde está o arquivo.

## Regras

- **Créditos:** gerar vídeo, imagem ou áudio gasta créditos do Higgsfield. Estime o custo antes (`estimate_*`), informe ao usuário e só gere depois do ok. Não gere em lote sem aprovação.
- **Publicar:** nunca publicar no TikTok ou em outra conta sem pedido explícito e confirmação do conteúdo final.
- **Não inventar:** não afirme que algo foi feito sem verificar o resultado. Se uma etapa falhar, diga o que falhou.
- **Material do usuário:** não apagar nem sobrescrever o bruto. Trabalhe em cópias.
- **Perguntar antes** quando faltar formato (9:16, 16:9), duração alvo, idioma da legenda ou estilo.

## Padrões do usuário (preencher conforme for aprendendo)

- Formato padrão: _a definir_
- Estilo de legenda: _a definir_
- Duração alvo: _a definir_
- Trilha/sons preferidos: _a definir_
