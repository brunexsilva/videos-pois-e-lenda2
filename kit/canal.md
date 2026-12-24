# IDENTIDADE DO CANAL — Pois é Lenda

Leia este arquivo antes de qualquer etapa. Ele vale mais que as regras gerais dos departamentos quando houver conflito de estilo ou de tema.

## O canal
- **Nome:** Pois é Lenda
- **Frase:** A verdade por trás do que te contaram
- **Promessa:** pegar uma história que todo mundo repete e mostrar, com fonte, se é lenda ou verdade, em menos de um minuto.
- **Tom:** curioso, leve e bem-humorado. Nunca debocha de quem acreditou.

## Teste de entrada da pauta
Só entra pauta que responda "sim" às quatro perguntas:
1. É uma história que as pessoas repetem como verdade?
2. Muita gente no Brasil já ouviu isso?
3. Existe fonte confiável que confirme ou desminta?
4. Dá para mostrar bem em desenho animado?

O assunto em alta é o **gancho**, não o tema: a data ou a notícia só ajuda a escolher qual crença testar. Notícia sem crença popular por trás fica fora.

**Campos bons:** comida, datas e tradições, história, bichos, corpo humano, objetos do dia a dia, origem de expressões.

**Fora:** política e eleições, fé e doutrina religiosa, pessoas vivas acusadas de algo, tragédias recentes, tratamento de doença e remédio. Crença sobre corpo ou alimento só entra com fonte médica ou científica, sem virar conselho de saúde.

## Vereditos
Escolha pelo que a fonte sustenta, nunca pelo que dá mais graça:
- **LENDA!** — a fonte desmente ou não há nenhum registro. Se for só falta de prova, o texto diz "não há prova", e não "é falso".
- **É VERDADE!** — confirmado. Use de vez em quando, para ninguém adivinhar o final.
- **MEIO A MEIO** — uma parte é verdade; diga qual.

## Roteiro
Conte cada vídeo de um jeito, conforme `variedade.md`. O que não muda: gancho nos 3 primeiros segundos, fatos com fonte, uma surpresa, final leve e linguagem falada. Traga sempre uma ideia ou comparação própria, não só o resumo do fato.

## Visual
Não há estilo fixo. Siga `variedade.md`. Comum a todos: 1080x1920, legenda legível, nada importante abaixo de y 1600, sem logotipo, personagem protegido ou rosto de pessoa real. Evite luz piscando mais de 3 vezes por segundo. Confira se a letra escolhida tem todos os acentos, inclusive em maiúsculas.
O mascote e as cores do canal ficam só na foto e na capa do canal.

## Voz
- Troque a cada vídeo, conforme `variedade.md`.
- **Conta grátis do ElevenLabs (tier "free"): não use.** Ela exige o nome da empresa no título, e o dono do canal não quer crédito de marca nos vídeos; também proíbe uso comercial.
- **Padrão:** vozes gratuitas de `ferramentas/voz_local.py`. São 13, sem crédito de marca e com uso comercial permitido. A licença da Supertonic pede avisar que a fala é gerada por máquina: ponha "Narração com voz de IA." na descrição.
- **Se `account_get_usage` mostrar plano pago:** use o ElevenLabs, com as vozes da tabela abaixo, e deixe de fora o nome da empresa.
- `creative_get_flow_run_status` traz `media[].url` (baixar com `curl`) e `media[].words` (tempo de cada palavra; ignore as marcas entre colchetes).
- Geração paga que falhou: confira o saldo antes de repetir.
- Confira a transcrição. Se uma palavra sair errada, mude o texto, a pontuação ou a velocidade daquela frase.

## Título e descrição
Varie o formato do título (pergunta, afirmação surpreendente, cena). A descrição tem uma frase própria do vídeo, as fontes, uma pergunta diferente a cada dia e "Narração com voz de IA.".

## Já publicados
A lista fica em `publicados.md`. Não repita assunto.
