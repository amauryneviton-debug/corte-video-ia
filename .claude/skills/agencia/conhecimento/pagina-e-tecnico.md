# Conhecimento: página no ar e parte técnica (designer de página e TI)

## Página de conversão
- **Mobile primeiro**: texto ≥ 16 px, botões grandes, sem rolagem lateral.
- **Clareza em 5 segundos**: o que é, para quem é, qual o próximo passo.
- **Velocidade**: imagens comprimidas (WebP), poucas bibliotecas, fontes limitadas. Página lenta perde conversão.
- Um objetivo, um caminho: sem menu que tire o visitante da página.
- Botão de ação pelo menos 3 vezes; botão do WhatsApp com mensagem pré-preenchida.
- Rodapé com política de privacidade, contato e CNPJ (quando houver).
- Formulário curto: só o necessário.

## Do rascunho ao ar (checklist do designer de página)
1. HTML responsivo em arquivo único; salvar em `campanhas/<slug>/pagina/index.html`.
2. Publicar (artifact ou hospedagem escolhida pelo usuário).
3. Abrir e conferir no celular e no computador: texto, botão, link, WhatsApp.
4. Passar domínio e pixel para o TI.
5. Só dar como pronta depois de conferir.

## Domínio (guia do TI, um passo por vez)
1. **Registrar** o domínio (Registro.br para .com.br, ou registrador de preferência).
2. Escolher onde a página fica hospedada.
3. **Apontar o DNS**: registro A/CNAME conforme a hospedagem indicar.
4. **SSL (https)**: geralmente automático na hospedagem; conferir o cadeado.
5. Esperar a propagação (de minutos a algumas horas) e testar.
6. Conferir: abre com e sem "www", redireciona para https.
Se o usuário já tem domínio, perguntar onde ele está registrado antes de qualquer passo.

## Pixel da Meta (guia do TI, um passo por vez)
1. No Gerenciador de Eventos da Meta, criar o Pixel e anotar o ID.
2. Instalar o código base no `<head>` da página (ou usar a integração da plataforma).
3. Configurar eventos: `PageView`, `ViewContent`, `Lead`/`Contact` (clique no WhatsApp ou envio do formulário), `InitiateCheckout`, `Purchase`.
4. Instalar a extensão de diagnóstico do Pixel (Meta Pixel Helper) e **testar** cada evento.
5. Se possível, configurar a **API de Conversões** e usar o mesmo `event_id` no navegador e no servidor para evitar duplicidade.
6. Verificar o domínio na Meta, quando exigido.
7. Registrar em `campanhas/<slug>/` o ID do Pixel e os eventos ativos (nunca tokens).

## UTMs (padrão)
`utm_source=meta&utm_medium=cpc&utm_campaign=<campanha>&utm_content=<codigo-da-peca>`

## Automação e integrações
- Conectores: Meta Ads (via Higgsfield/Zernio), Zernio (publicação e inbox), Google Drive, Canva, ElevenLabs, Apify, Unsplash. Verificar o que está conectado antes de prometer.
- Tarefas agendadas: relatório semanal, coleta de métricas.
- Vídeo: `ffmpeg`/`ffprobe`.

## Segurança
Nunca colocar token, senha ou chave em arquivo do projeto, no Git ou no chat. Usar o fluxo de credenciais do ambiente. Não executar script de origem desconhecida sem ler. Guardar o mínimo de dado de lead (LGPD).
