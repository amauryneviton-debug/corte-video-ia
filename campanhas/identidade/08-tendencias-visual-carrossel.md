# 08. Tendencias de visual de carrossel (Instagram BR) - o que os dados mostram

- Data da coleta: 18/12/2026. Janela: posts de 18/11/2026 a 18/12/2026.
- Perfil: @AmauryGomes_ (estrategista; publico: donos de empresas de servicos).
- Fontes: apenas dados publicos (scraper de perfil do Apify + busca web). Nenhum login, nenhum bloqueio contornado.
- Proximo passo: `estrategista` (escolher 2 a 3 formatos para o plano) e depois `designer-de-carrossel`.

## 0. Limites desta amostra (leia primeiro)

1. **Nao consegui ver as imagens dos slides.** O download das imagens do CDN do Instagram foi recusado pela rede da sessao (HTTP 403). Nao tentei contornar. Portanto **nenhum formato visual abaixo foi confirmado olhando o slide**. A classificacao vem de: proporcao do arquivo, texto alternativo automatico do Instagram ("May be an image of text"), legenda e numero de slides. Tudo que for leitura visual esta marcado como INFERIDO.
2. **Amostra pequena e enviesada.** O scraper devolve so os ~12 posts mais recentes por perfil. Achei 9 perfis com dados utilizaveis, nao 8 a 12 "viralizando". Varios sao celebridades de negocio/financas (milhoes de seguidores), nao o tipo de perfil que viraliza por visual. Nao ha ranking global de "mais virais do Brasil".
3. **Medido = curtidas, comentarios e seguidores da hora da coleta.** Nao tenho alcance, salvamentos nem compartilhamentos (que sao o que mais pesa em carrossel). Curtida/seguidor e uma aproximacao fraca.
4. Perfis testados que nao entraram: @primorico (0 carrosseis nos 12 posts recentes), @brandsdecoded__ (sem dados utilizaveis), @rockcontent (0 carrosseis na janela), e handles que nao existem ou eram homonimos errados (@rodolfomori, @me.poupe, @resultadosdigitais, @flavioaugustooficial, @brunoperini privado).
5. Os perfis de carros (@classecar etc.) que aparecem em arquivos antigos do ambiente sao de outra campanha e foram ignorados.

## 1. Perfis medidos (carrosseis da janela de 30 dias)

Taxa = curtidas / seguidores do perfil (MEDIDO, aproximacao).

| Perfil | Seguidores | Carrosseis na janela | Curtidas (min a max) | Comentarios (min a max) | Taxa (min a max) |
|---|---|---|---|---|---|
| @abarbaratorres (comunicacao/conteudo, verificado) | 722 mil | 7 | 1.841 a 14.209 | 11 a 156 | 0,25% a 1,97% |
| @tallisgomes (empreendedor, verificado) | 2,78 mi | 2 | 991 a 27.621 | 30 a 154 | 0,04% a 0,99% |
| @caiocarneiro (negocios/vendas, verificado) | 2,99 mi | 1 | 17.171 | 714 | 0,57% |
| @nathaliaarcuri (financas, verificado) | 3,63 mi | 3 | 6.774 a 22.710 (1 post com curtidas ocultas) | 116 a 2.536 | 0,19% a 0,63% |
| @camilafarani (investidora, verificado) | 1,16 mi | 5 | 121 a 8.494 | 16 a 388 | 0,01% a 0,73% |
| @pedrosobral (trafego/marketing, verificado) | 2,35 mi | 3 | 1.220 a 2.777 | 23 a 2.864 | 0,05% a 0,12% |
| @gustavocerbasi (financas, verificado) | 1,78 mi | 5 | 726 a 1.838 | 21 a 56 | 0,04% a 0,10% |
| @lucasmontano (tech/carreira, verificado) | 89,7 mil | 3 | 741 a 1.183 | 10 a 21 | 0,83% a 1,32% |
| @paulomuzy (medico/saude; fora de negocios, so referencia) | 7,46 mi | 3 | 242 a 54.956 | 10 a 350 | 0,00% a 0,74% |
| @primorico (financas) | 472 mil | 0 | - | - | - |

Leituras MEDIDAS:
- Os melhores carrosseis em **taxa** vieram de perfis menores/medios e de texto curto: @abarbaratorres (ate 1,97%) e @lucasmontano (ate 1,32%). Perfis de milhoes e conteudo mais denso (@gustavocerbasi, @pedrosobral) ficam em 0,04% a 0,12%.
- Em **comentarios**, o que explode e CTA de palavra-chave: @nathaliaarcuri "Comenta 2027..." (2.536) e @pedrosobral post sobre o assistente de IA da Meta (2.864 comentarios para 2.777 curtidas, tipico de "comente X para receber").
- @abarbaratorres: 6 dos 7 carrosseis de 5 slides, legenda curta ("." ou 1 frase). O unico que fala de venda direta (comunidade Hotmart, 09/12) teve 2.571 curtidas, bem abaixo dos de conteudo (14.209, 10.584, 7.713, 7.012).

## 2. Formatos visuais: o que da para afirmar e o que nao

Como nao vi os slides, trato "formato" por sinais. Grau de certeza em cada linha.

| Formato (hipotese) | Evidencia medida | Exemplos reais (@ e post) | Certeza |
|---|---|---|---|
| **A. Texto como imagem, vertical 4:5, poucos slides, legenda minima** | Alt "May be an image of text"; arquivos 2160x2700 (4:5), 5 slides; legenda "." ou 1 frase; 0,25% a 1,97% de curtida/seguidor | @abarbaratorres: https://www.instagram.com/p/DguqDexk3yF/ (14.209 curtidas, 1,97%); https://www.instagram.com/p/DgfXQFElTK0/ (10.584, 1,47%); https://www.instagram.com/p/Dg7jzOSmH71/ (7.012, 0,97%) | Media: texto sim, layout exato nao verificado |
| **B. Carrossel opinativo/educativo com legenda longa (noticia, opiniao, dica)** | 7 a 12 slides, 4:5 ou 3:4; engajamento baixo a medio | @gustavocerbasi https://www.instagram.com/p/DgdkuiTEXJD/ (1.838); @camilafarani https://www.instagram.com/p/Dgu9VYJDwux/ (8.494, 0,73%); @nathaliaarcuri https://www.instagram.com/p/DhD4SKLnqvu/ (6.774) | Media |
| **C. Carrossel de gatilho de comentario (CTA palavra-chave)** | Legenda pede "comenta X"; comentarios muito acima da media do perfil | @nathaliaarcuri https://www.instagram.com/p/DhBcw2oHg02/ (2.536 comentarios); @pedrosobral https://www.instagram.com/p/Dg-6gFDEiwP/ (2.864) | Alta no sinal de comentario; visual desconhecido |
| **D. Foto/registro pessoal em carrossel (dump, bastidor, marco)** | Quadrado ou 4:5; curtidas altas por forca da celebridade, nao do formato | @tallisgomes https://www.instagram.com/p/DhGZV6ggGAU/ (27.621, 5 itens); @paulomuzy (quadrados 704/540 px, "TBT/adivinhe o ano") | Baixa para tendencia: depende do tamanho do perfil |
| **E. Tweet/print de post (estilo X)** | **Nenhum sinal medido.** Os textos alternativos nao descrevem layout de tweet; nenhuma legenda cita "post do X" | nenhum confirmado | **Nao confirmado** |
| F. Print de conversa/notas do celular, meme, estilo documento/Notion | Sem sinal nos dados | nenhum | Nao confirmado |

Conclusao honesta: nos dados que consegui coletar, o que se sustenta e **A (texto vertical, poucos slides, legenda minima)** e **C (gatilho de comentario)**. "Estilo X" **nao aparece como tendencia comprovada** nesta amostra: nao encontrei prova nem contra-prova, porque nao consegui ver as imagens.

Observacao sobre fonte de marketing: um post de agencia (@brandsdecoded__, 04/08/2026, 899 curtidas, 131 comentarios) afirma que "carrossel recebe 9x mais salvamentos" e que uma conta de 3 mil seguidores chegou a 405 mil curtidas com um carrossel. E alegacao de quem vende servico, sem fonte nem link verificavel: **nao usar como dado**.

## 3. Formato "estilo X": layout de referencia (INFERIDO, nao medido aqui)

Descricao do padrao de cartao de post como ele e geralmente montado. Nao e leitura de um slide especifico dos perfis acima.

- **Proporcao**: 1080x1350 (4:5), igual ao recomendado em `conhecimento/instagram.md`. Manter 4:5 evita corte no feed.
- **Fundo**: branco (ou escuro, no modo noturno do X), liso, margem de 60 a 80 px.
- **Cabecalho**: foto de perfil redonda a esquerda (cerca de 90 a 110 px), ao lado nome em negrito e, abaixo, o @ em cinza; ou nome e @ na mesma linha.
- **Selo**: no X original, o selo ao lado do nome indica conta verificada.
- **Texto do post**: sans-serif neutra (tipo Inter/Helvetica), 44 a 56 px, entrelinha folgada, 3 a 6 linhas, sem mais de 1 ideia.
- **Rodape**: data e hora, "visualizacoes" e linha de icones (comentar, repostar, curtir, salvar). Opcional; parece autentico, mas e decoracao.
- **Slides seguintes**: duas opcoes comuns: (a) continuar como "thread": mesmo cabecalho e o texto 2/n, 3/n; (b) slide 1 em cartao e os demais em texto grande sobre fundo liso na mesma paleta. O mais legivel para ensinar e (b), com o cartao so de gancho no slide 1.
- **Por que tende a funcionar (hipotese)**: o cerebro le como "conversa/opiniao real", nao como anuncio; texto curto cabe no feed sem zoom.

Se for tendencia real em volume nao da para afirmar com esta amostra. Para decidir com dado, o caminho e testar no proprio perfil (ver secao 5).

## 4. O que NAO copiar (e a alternativa legitima)

Nao fazer:
1. **Logo oficial do X** no cartao: e marca registrada de terceiro e passa a impressao de captura de tela real da plataforma.
2. **Selo azul de verificado** na conta que nao e verificada: pode induzir a erro (parece credencial que nao existe) e fere a politica de autenticidade/identidade falsa das plataformas. Para uma conta de estrategista que vende servico, e risco de reputacao com o publico de empresarios.
3. **Cartao com a foto/nome/@ de outra pessoa** (print "inventado" de terceiro, citacao falsa): falsa atribuicao.
4. **Numeros de curtida/repost/visualizacao inventados** no rodape: informacao falsa.
5. Copiar slide a slide a identidade de @abarbaratorres ou de qualquer perfil: copiar so o principio (texto curto, 4:5, poucos slides).

Alternativa legitima que mantem a mesma leitura:
- **Cartao de post proprio**: foto de perfil do @AmauryGomes_, nome e @ proprios, texto, fundo branco liso.
- **Selo**: nenhum, ou um selo da propria marca (um simbolo/monograma proprio, em cor da identidade, que nao imita o azul do X).
- **Rodape**: sem metricas falsas; no lugar, "Salve para consultar depois" ou o numero do slide (1/6).
- **Sem logo do X**; sem palavra "tweet" no visual.
- Se quiser citar um post de terceiro, so com autorizacao e o nome real, ou parafrasear sem atribuir.

## 5. Recomendacao para o @AmauryGomes_ (hipoteses para testar)

1. Padrao base (formato A, o que o dado sustenta): **4:5 (1080x1350), 5 a 7 slides, texto grande, fundo liso, uma ideia por slide**, legenda de 1 a 3 linhas. Alinha com `conhecimento/instagram.md` (slide 1 gancho de ate ~8 palavras, ultimo slide CTA).
2. Variante "cartao de post proprio" (secao 4) so no slide 1, como teste de formato.
3. Para dono de empresa de servicos, mesclar com formato C: 1 a cada 3 carrosseis com CTA de palavra-chave, so se houver entrega real depois (checklist/modelo). A decisao do usuario foi "so engajamento" no trilho de venda; manter.
4. **Teste A/B** nas primeiras 2 semanas: mesmo tema em dois visuais (cartao proprio vs texto liso). Medir salvamentos e compartilhamentos por alcance, nao curtidas. Decidir pelo dado do proprio perfil (a audiencia de 31 mil esta parada, por isso o primeiro resultado sera ruido; usar pelo menos 6 a 8 posts por formato).
5. Antes de usar o numero de seguidores como prova, auditar a origem (decisao ja registrada pelo usuario).

## 6. Lacunas e como fechar

- Ver os slides de verdade (nao consegui): abrir os posts citados no navegador do proprio usuario e anotar layout, fonte e cor. Ou liberar o host do CDN de imagens na rede da sessao para eu analisar.
- Descobrir perfis que viralizam por visual (nao so celebridades): sera preciso busca por hashtag/tema com um scraper de busca (nao disponivel nesta sessao).
- Alcance, salvamentos e compartilhamentos so existem no Insights do dono da conta.
- Amostra: 9 perfis, ~12 posts cada, 1 dia de coleta. Nao generalizar.

## Aprendizados

- O usuario quer carrossel no visual em alta, com exemplo "fundo branco + post estilo X com foto, nome e selo". Fonte: pedido do usuario nesta sessao.
- Decisao pendente do usuario: usar ou nao o cartao "estilo X". Recomendo versao propria sem logo do X e sem selo azul (secao 4).
- Medido: os melhores carrosseis em taxa de curtida/seguidor foram de texto vertical 4:5, 5 slides, legenda minima (@abarbaratorres ate 1,97%). Nao ha dado que prove que "estilo X" esta em alta.
- Tecnico: o scraper devolve so ~12 posts recentes e a rede da sessao bloqueia o CDN de imagens do Instagram; o texto alternativo "May be an image of text" e o unico sinal visual disponivel. Para analise visual real, o usuario precisa liberar o host ou olhar manualmente.
- Pasta `campanhas/identidade/` ja tem o dossie anterior (03) e o plano de 30 dias (04); este arquivo (08) nao foi commitado.
