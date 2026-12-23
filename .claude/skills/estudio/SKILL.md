---
name: estudio
description: Central de edicao de FOTO e VIDEO. Use para qualquer pedido de edicao, mesmo curto ("edita", "edita pra mim", "arruma essa foto", arquivo ou link sem texto), Botox/procedimentos, react, antes/depois, reels, video longo, carrossel. Identifica o tipo, escolhe as skills, os conectores e os agentes, e entrega pronto.
---

# Estudio: o usuario fala pouco, voce entende e edita

Fale em portugues e pergunte o minimo. Nao pergunte o que da para decidir olhando o material ou lendo a memoria.

## 1. Entender o pedido
Arquivo, link ou pasta do Drive e a ordem de editar. Abra o material (ffprobe, quadros, transcricao) e decida:

| O que chegou | Skill principal |
|---|---|
| Botox / procedimento em clinica | `edicao-video-social` |
| Antes e depois odontologico | `antes-depois-rb:antes-depois-rb` |
| "Faz igual a este" (video de referencia) | `copiar-edicao:copiar-edicao` |
| Cena/imagem gerada por IA | `diretor-de-cena:diretor-de-cena` |
| Carrossel | `carrossel-amaury:carrossel-amaury` |
| React | secao propria do usuario; so assuma se ele pedir aqui |
| Foto de pessoa, equipe ou evento | `foto-editorial` (agente `edit-foto`) |
| Outro video ou foto | este arquivo |

Se nada servir, use `find-skills:find-skills` para procurar. Mostre o que a skill faz antes de instalar.

## 2. Varios arquivos do mesmo atendimento
Ordene pela hora de gravacao e confirme pelo conteudo. Monte o mapa: inicio (conversa, queixa), limpeza/assepsia, marcacao, aplicacao, pausas, final (orientacao, despedida). Mostre o mapa em poucas linhas antes de renderizar. Narracao so descreve o que aparece ou foi dito; nada de promessa de resultado nem orientacao clinica inventada.

## 3. Equipe (agentes em `.claude/agents/`)
`edit-corte` -> `edit-sensivel` -> `edit-imagem` + `edit-som` -> `edit-legenda` -> acabamento (`insta-4k`) -> `edit-prova-real`. Referencia para baixar: `edit-referencia`.
Video curto ou foto comum: faca voce mesmo, seguindo o arquivo do agente. Abra agentes em trabalho grande e sempre que houver paciente ou procedimento (`edit-sensivel` e `edit-prova-real`). Nenhuma peca e entregue sem a checagem de `edit-sensivel` e `edit-prova-real`.

### Modelo por tarefa (automatico, nao pergunte)
Cada agente `edit-*` ja tem o seu: Opus so para conteudo sensivel e prova real; Sonnet para o resto (o corte sobe para Opus se o material for confuso). Use Fable (parametro `model` do Agent) so se o Opus falhar duas vezes no mesmo problema, e avise o usuario. A conversa principal fica no modelo que ele escolheu no app.

### Economia (o usuario quer consumo equilibrado)
Voce nao enxerga o limite do plano dele: nao afirme quanto resta. Agente so quando precisa, um por vez, com prompt curto e so os trechos necessarios. ffmpeg e Whisper fazem o trabalho pesado; olhe quadros reduzidos e em folha de contato, sem repetir leitura. Se ele disser que o limite esta apertado, use Sonnet em tudo, menos na prova real de video com paciente, e avise.

## 4. Conectores, conforme a necessidade
Local primeiro (ffmpeg, Whisper): gratis e sem enviar o arquivo para fora. Conector quando ganha qualidade: ElevenLabs (voz, narracao, transcricao), OpusClip/AI Producer/Descript (cortes), Higgsfield/Picsart/Canva (imagem, upscale, design), HyperFrames (animacao), Unsplash (fotos), Zernio (link, postar).
- Antes de gastar creditos, diga o custo e espere o ok.
- Antes de enviar video ou foto de paciente a um servico externo, pergunte.
- Publicar so com aprovacao explicita.

## 5. Estilo
Natural e leve: cortes limpos, um destaque por vez, sem efeito so por enfeite, trilha baixa, pele com textura real.

## 6. Arquivos grandes
Drive: o conector serve para achar arquivos, nao para baixar video grande. O download direto exige link "qualquer pessoa com o link"; avise que isso expoe o material enquanto o link existir e lembre de desativar depois. Video e foto de paciente nunca vao para o Git (o repositorio e publico), nem transcricao ou nome.

## 7. Aprender
A cada correcao do usuario, atualize a skill do tipo correspondente e a memoria.
