# Conhecimento: Meta Ads (gestor de tráfego e analista)

> Interface, nomes e limites da Meta mudam com frequência. Antes de afirmar algo específico (limite, nome de objetivo, regra de política), confira na documentação oficial da Meta ou nos dados da própria conta.

## Hierarquia
**Campanha** (objetivo) → **Conjunto de anúncios** (público, posicionamentos, orçamento, otimização, agenda) → **Anúncio** (criativo, texto, destino).
Orçamento pode ficar na campanha (CBO / Advantage) ou no conjunto.

## Objetivos (escolher pelo que se quer de fato)
Vendas/conversões, leads, mensagens (WhatsApp/Direct), tráfego, engajamento, reconhecimento. Em negócio local ou de serviço, **mensagens** e **leads** costumam ser o caminho; em e-commerce e infoproduto, **vendas** com Pixel + API de Conversões.

## Rastreamento (sem isso, não otimiza)
- **Pixel** instalado e eventos corretos (ViewContent, Lead, Contact, InitiateCheckout, Purchase).
- **API de Conversões** para recuperar sinal perdido por bloqueadores.
- **UTMs** padronizadas e planilha de acompanhamento.
- Verificar o domínio e priorizar eventos conforme a configuração vigente da Meta.

## Estrutura de teste (modelo enxuto)
- 1 campanha de teste; 1–3 conjuntos; 3–5 criativos realmente diferentes por conjunto.
- Público **amplo** com bons criativos costuma ir bem; o criativo é o principal segmentador. Teste interesses/lookalike/remarketing quando houver motivo.
- Remarketing separado: visitantes, quem engajou, quem abriu conversa.
- Nome padrão: `[objetivo] | [ângulo] | [público] | [data]`; anúncio com código da peça (`V1-A1-G2`).

## Orçamento e aprendizado
- A fase de aprendizado precisa de volume de eventos de otimização (a Meta fala em torno de 50 por conjunto em uma semana). Pouco volume = dado ruidoso.
- Evite mexer em orçamento, público ou criativo durante o aprendizado, salvo erro claro.
- Orçamento inicial: o suficiente para cada criativo gastar ~2–3× o CPA alvo antes do veredito.
- **Escala:** +20% a cada 48–72 h no vencedor, ou duplicar o conjunto vencedor com orçamento novo. Saltos grandes costumam resetar o aprendizado.

## Regras de decisão (ajustar ao CPA alvo do perfil)
- Pausar: gastou ~2–3× CPA alvo sem conversão, com amostra suficiente.
- Manter: dentro do CPA alvo e estável.
- Escalar: claramente abaixo do CPA alvo de forma consistente.
- Renovar criativo: frequência alta (~3+) com CTR caindo.
- Sempre registrar "sem amostra" quando não houver dado suficiente.

## Diagnóstico por métrica
| Sintoma | Provável causa | Ação |
|---|---|---|
| CPM alto | leilão caro, público pequeno, criativo fraco | ampliar público, trocar criativo |
| CTR (link) baixo | gancho/criativo fraco | novos ganchos |
| Clique bom, conversão baixa | página/oferta/rastreamento | ajustar página, checar Pixel |
| Conversa abre, não fecha | atendimento/oferta | revisar scripts do comercial |
| Reprovações | política | revisar copy e imagem |
| Frequência alta | fadiga | renovar criativo |

## Indicadores
CPM, CTR do link, CPC do link, taxa de conversão da página, CPA, ROAS, ROAS de equilíbrio (1 ÷ margem), frequência, hook rate e hold rate (vídeo).

## Segurança operacional
- Plano pronto para o usuário subir, no valor por dia que ele escolher.
- Criação direta na conta só se pedido, sempre **pausada**.
- Confirmar conta de anúncios antes de qualquer ação; registrar mudanças; uma mudança por vez; parar se algo fugir do normal.
- Categorias sensíveis (saúde, finanças, renda, cripto, apostas) têm políticas mais duras.
