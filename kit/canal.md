# IDENTIDADE DO CANAL — Pois é Lenda

Leia este arquivo antes de qualquer etapa. Ele vale mais que as regras gerais dos departamentos quando houver conflito de estilo ou de tema.

## O canal
- **Nome:** Pois é Lenda
- **Frase:** A verdade por trás do que te contaram
- **Promessa:** pegar uma história que todo mundo repete e mostrar, com fonte, se é lenda ou verdade, em menos de um minuto.
- **Tom:** curioso, leve e bem-humorado. Nunca debocha de quem acreditou.

## Teste de entrada da pauta
Só entra pauta que responda "sim" às quatro perguntas:
1. Dá para começar com "Te contaram que..."?
2. Muita gente no Brasil já ouviu isso?
3. Existe fonte confiável que confirme ou desminta?
4. Dá para mostrar com desenhos de papel?

O assunto em alta é o **gancho**, não o tema: a data ou a notícia só ajuda a escolher qual crença testar. Notícia sem crença popular por trás fica fora.

**Campos bons:** comida, datas e tradições, história, bichos, corpo humano, objetos do dia a dia, origem de expressões.

**Fora:** política e eleições, fé e doutrina religiosa, pessoas vivas acusadas de algo, tragédias recentes, tratamento de doença e remédio. Crença sobre corpo ou alimento só entra com fonte médica ou científica, sem virar conselho de saúde.

## Vereditos
Escolha pelo que a fonte sustenta, nunca pelo que dá mais graça:
- **LENDA!** — a fonte desmente ou não há nenhum registro. Se for só falta de prova, o texto diz "não há prova", e não "é falso".
- **É VERDADE!** — confirmado. Use de vez em quando, para ninguém adivinhar o final.
- **MEIO A MEIO** — uma parte é verdade; diga qual.

## Formato fixo do roteiro
1. **Te contaram que...** (até 4 s): a crença, em uma frase.
2. **A história**: a versão popular, com graça.
3. **A prova**: o que a fonte mostra.
4. **A virada**: o fato que ninguém esperava.
5. **Final leve**: uma frase boa de repetir, sem pedir inscrição toda vez.

Duração: 28 a 50 segundos.

## Visual
- Papel recortado, com sombra e leve tremida de stop-motion.
- Cores: vermelho `#9E1F23`, creme `#F7E8CA`, dourado `#E5A93B`, verde `#1F5140`, azul-petróleo `#2E6E74`, tinta `#2B1512`.
- Letra: Lilita One. IM Fell English só para livros e documentos antigos.
- **Carimbo** com o veredito em todo vídeo, batendo junto com a palavra falada.
- **Mascote:** o balão de fala desconfiado. Aparece em pelo menos um momento de cada vídeo.
- Legenda palavra por palavra, com a palavra falada em amarelo.
- Títulos na parte de cima, legenda por volta de 78% da altura, nada importante no quinto de baixo.

As peças prontas estão em `modelo/`: copie a pasta para a área de trabalho, escreva as cenas do vídeo e grave com `gravar.py`. Não redesenhe o mascote nem o carimbo.

## Voz
- **Ana Dias**, do ElevenLabs: `voice_id` `MZxV5lN3cv7hi1376O0m`, modelo `eleven_v4`, `generations_count: 1`.
- Texto entre 280 e 330 caracteres (cerca de 26 s). Cada caractere gasta 1 crédito.
- A resposta de `creative_get_flow_run_status`, quando completa, traz `media[].url` (baixar com `curl`) e `media[].words` (início e fim de cada palavra). Use esses tempos na legenda e nas cenas.
- Plano grátis: o vídeo leva "Voz: elevenlabs.io" na tela, no fim, e na descrição, e não pode ser monetizado. Uma conta só; não reveze contas.
- Geração que falhou: confira o saldo antes de tentar de novo, porque a chamada repetida cobra outra vez.
- Sem créditos: não troque de voz nem improvise. Avise o dono do canal.

## Capa do vídeo
Fundo com raios, o objeto do tema com cara de personagem, a crença em até 5 palavras e o carimbo cobrindo parte do objeto. Não entregue o veredito na capa quando ele for "É VERDADE!" ou "MEIO A MEIO": use "SERÁ?".

## Título e descrição
- Título: a crença em forma de dúvida ou surpresa, sem mentir.
- Descrição: uma frase, as fontes usadas, a pergunta "Qual versão te contaram?" e o crédito da voz quando for exigido.

## Já publicados
A lista fica em `publicados.md`. Não repita assunto.
