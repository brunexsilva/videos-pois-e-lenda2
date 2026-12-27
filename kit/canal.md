# IDENTIDADE DO CANAL — Pior Que É Verdade

O canal começou em 24/12/2026 como "Pois é Lenda". Em 27/12/2026 o dono pediu assunto geral, 3D, estilos variados, histórias em duas partes e nome novo. Leia também `atencao.md`: ele manda no roteiro.

## O canal
- **Nome:** Pior Que É Verdade (se o YouTube ainda mostrar "Pois é Lenda", o dono ainda não trocou; não cite nenhum nome nos vídeos)
- **Frase:** Histórias reais que parecem mentira
- **Promessa:** uma história curta, verdadeira e difícil de acreditar, em animação, com surpresa no fim.
- **Tom:** divertido, com emoção e ritmo. Nunca debocha de quem acreditou.

## Teste de entrada da pauta
Só entra pauta que responda "sim" às cinco perguntas:
1. Contada em uma frase, dá vontade de dizer "duvido"?
2. Qualquer brasileiro entende sem conhecer o assunto?
3. Existe fonte confiável que confirme?
4. Dá uma história com personagem, problema e virada?
5. Dá para mostrar bem em animação?

O canal é geral: veja os tipos de assunto em `atencao.md`. Não repita o mesmo tipo em dois vídeos seguidos.

**Fora:** política e eleições, fé e doutrina religiosa, pessoas vivas acusadas de algo, tragédias recentes, tratamento de doença e remédio. Crença sobre corpo ou alimento só entra com fonte médica ou científica, sem virar conselho de saúde.

## Verdade
Conte só o que a fonte sustenta. Dúvida se diz na fala ("teve gente jurando que..."). Exagero visual e piada podem; número, data e fato, não. Crença popular ainda pode ser tema, com veredito honesto.

## Roteiro
Siga `atencao.md`. Fale como gente fala. De 75 a 105 palavras, 30 a 38 segundos (medidas em `agentes/02-roteirista.md`).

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
