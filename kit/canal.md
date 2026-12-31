# IDENTIDADE DO CANAL: Exagerei 3D

**NOVO NOME, escolhido pelo dono em 31/12/2026: Exagerei 3D (@exagerei3d).** Vale daqui pra frente em tudo; "Conto Maluco" é o nome antigo (o canal, os inscritos e a conta no Zernio são os mesmos). Foto, capa e fontes em `kit/perfil/`. A marca d'água já é a foto nova (`kit/ferramentas/marca.png`). Frase do canal: "a história é simples, a gente é que exagera". O dono é quem troca o nome no YouTube Studio; até ele trocar, o link antigo @contomaluco3d continua valendo.

**Nome escolhido pelo dono em 27/12/2026:** Conto Maluco (@contomaluco3d). Onde algum texto ou tarefa disser "Vixe, Que História!" como nome do canal, leia Conto Maluco. O dono achou "Vixelândia" feio: não usar como nome do canal nem falar esse nome nos vídeos; nas histórias de cidade, dizer só "nessa cidade".

**Mudança pedida pelo dono em 27/12/2026, 9h24. Vale sobre qualquer texto mais antigo, inclusive o das tarefas.** Ele não quer mais lenda, verdade ou curiosidade, nem estilo que não seja 3D ("aquele vídeo do peixe" foi reprovado). Quer **contação de história, inventada, sempre em 3D**. Ele gostou dos patinhos.

O canal começou como "Pois é Lenda" e quase virou "Pior Que É Verdade". Se o YouTube ainda mostrar um nome antigo, o dono ainda não trocou; não cite nome de canal nos vídeos.

**29/12, 13h: o Buffer parou; a noite agora vai pelo Zernio, e a grade de 2 por dia continua. Regras no começo de `fila/LEIA.md`.**

**29/12, 15h40: leia "AS 3 PRISÕES DE VIEWS" em `atencao.md`. Família no centro, nada de pedido nem pergunta falada no fim do vídeo. Títulos dos próximos: "MEU PAI comprou um sofá que não passa na porta" (02/01) e "Quando a SUA MÃE liga a torneira e você tá no banho" (chuveiro, 03/01).**

**VOZ (dono, 31/12/2026, 9h11: "que voz é essa meu amigo? apaga lá e faz com a voz do eleven labs, credo"):** a voz gratuita foi reprovada. Vídeo novo só com voz do ElevenLabs. Sem crédito para o roteiro inteiro, deixe o vídeo sem narração pronta, não agende e avise o dono; não publique com voz gratuita. Isto vale sobre qualquer outra linha.

**MARCA D'ÁGUA (dono, 31/12/2026):** todo vídeo novo leva a **foto do canal em miniatura**, redonda e meio transparente, no canto de cima à esquerda (x 44, y 150, 132 px). Não ponha texto importante em cima dela. Último passo da montagem: `bash kit/ferramentas/marca.sh pronto.mp4 final.mp4`. Só agende o `final.mp4`.

**DE ONDE VEM A VOZ (31/12/2026):** o conector do ElevenLabs está ligado a uma segunda conta grátis: não gere nada por ele enquanto `account_get_usage` mostrar `free` com renovação em 31/01/2027. Quem grava é o dono, no site, e os áudios ficam em `kit/vozes/AAAA-MM-DD-nome/` (um mp3 por personagem). Sem os áudios lá, deixe o vídeo animado pronto para encaixar a voz, não agende e escreva no fim, para ele, as falas por personagem com o link de cada voz. Encaixe: `ferramentas/encaixa.py`.
**31/12, 14h: a conversa principal está ANIMANDO os cinco (Ano-Novo, sofá 1 e 2, torneira, "e se eu for aí e achar"), a pedido do dono. Não produza nenhum deles.** Se o arquivo de um deles não estiver em `fila/` até 10h do dia em que sai, aí sim produza.
**Já gravados e encaixados (31/12, 11h15): Ano-Novo, sofá 1, sofá 2, torneira e "e se eu for aí e achar".** Em cada pasta de `kit/vozes/`, `voz.mp3`, `pal.json`, `tempos.json` e `falas.json` já estão prontos e conferidos: copie para a pasta de trabalho e vá direto para as cenas. Não regrave, não mude texto nem velocidade. Faltam os áudios de Socorro 2, pai na estrada, carregador e cachorro (roteiros prontos em `kit/roteiros/`). Título e descrição estão no roteiro de cada um.

**O dono pediu os próximos vídeos mais ajeitados (31/12/2026): cumpra `acabamento.md` em todo vídeo novo, a começar pelo de Ano-Novo.**

**Antes de criar qualquer vídeo, leia `relatorios/ATUAL.md`, do agente Analytics (criado pelo dono em 31/12/2026), inclusive no modo economia. As ordens dele valem para todos os agentes. Quem produz não precisa consultar os números de novo.**

## DOIS VÍDEOS POR DIA, 16H E 20H (dono, 31/12/2026, 8h02: "cancela os 3 videos por dia, só dois, nos horarios q explodem"). Vale sobre qualquer grade ou texto antigo
| Dia | 16h | 20h |
|---|---|---|
| qui 31 | 9h: Sua mãe gela o refri errado (agendado) | 18h: A sua vó, "só mais um pouquinho" (agendado) |
| sex 01 | Ano-Novo, 14 parentes (roteiro pronto; produzir em 31/12) | O vizinho do som (pronto e agendado) |
| sáb 02 | MEU PAI comprou um sofá que não passa na porta, parte 1 | o sofá, parte 2 |
| dom 03 | Quando a SUA MÃE liga a torneira e você tá no banho | SUA MÃE falou: "e se eu for aí e achar?" |
| seg 04 | Socorro, episódio 2 | SEU PAI na estrada e você pediu pra ir no banheiro |
| ter 05 | Plano Maluco: o irmão que rouba o carregador | Vida Secreta: o cachorro que descobriu a senha da cama |
Só em 31/12 os horários são 9h e 18h, porque à noite é a virada. Primeiro resultado a favor da família: "Mãe, ganhei 1 bilhão na Mega" fez 1,9 mil em 13 horas, o melhor dos em 3D.
Ideia de cada um dos novos:
- **Vó:** cada "não, obrigado" vira mais uma colher; o prato cresce até furar o teto, você come para baixo como elevador, chega no fundo... e lá tem a vó com a sobremesa.
- **Pai na estrada:** "já já para" aos 5 km, aos 500, atravessando o deserto, a lua; quando enfim para, é só para ele fazer xixi, e vai embora sem você.
- **Mãe que acha tudo:** você revira a casa inteira, chama escavadeira e detetive; ela abre a mesma gaveta e tira de lá a meia, o cachorro perdido e o tio que sumiu em 2009.
- **Cachorro:** a cama tem senha, câmera e laser; ele tem uma equipe de gatos.
**Voz:** em 31/12, 8h, restavam 1.812 créditos do ElevenLabs: guarde para o Ano-Novo (uns 900) e use o resto em mais um vídeo. Depois, voz gratuita, sem crédito no título, até o dono trocar de plano ou o crédito renovar em 22/01.
**Puxar para outro vídeo nosso** (dono: "coloca os meus videos como sugeridos"): o "Vídeo relacionado" só se liga à mão no YouTube Studio. No resumo da produção, diga em uma linha qual par ligar: parte 1 com parte 2, mãe com mãe, vó com mãe.

## META DO DONO (28/12/2026, 21h18)
500 inscritos e 3 milhões de visualizações até 30/01/2027, com pelo menos um vídeo de 1,5 milhão. É muito difícil e não se promete; serve para decidir o que fazer. Ponto de partida: 7 vídeos, cerca de 7 mil visualizações, 10 inscritos. Os 500 + 3 milhões em 90 dias não acabam em fevereiro: só a entrada para ganhar com anúncio sobe em 01/02/2027.
- **Cada vídeo é uma tentativa de estourar.** Só entram os três formatos que passaram de 1 milhão nas referências: (1) ordem ou proibição, "NUNCA...", "É PROIBIDO..."; (2) problema irritante que todo brasileiro tem + invenção absurda que piora; (3) "Você..." em situação do dia a dia. Situação que a pessoa reconhece em 1 segundo e quer mandar para alguém.
- **Dobrar o que funcionar:** com 48 horas de vida, compare os vídeos. O que passar de 3 mil, ou de 60% em "Continuaram assistindo", ganha em até 2 dias outro vídeo do mesmo formato, com história, personagem e cenário novos. Formato que ficar em último duas vezes sai.
- **Pedir inscrição** só pela história: gancho para o próximo vídeo no último segundo, sem parar a cena.
- As duas histórias em duas partes por semana, pedidas pelo dono, continuam; cada parte precisa funcionar sozinha para quem não viu a outra.

## O QUE MUDOU EM 29/12/2026 (análise pedida pelo dono; vale sobre a grade e os textos antigos)
Números de 29/12, 12h31: visita 849 em 3,5 horas, com 15 inscritos no canal (eram 10 na véspera à noite); Socorro 1,4 mil; patinhos 1,5 e 1,2 mil; panetone 2,1 mil.
Referência: Nada Funciona Sozinho, 83,8 mil inscritos com 36 vídeos. Os primeiros, de explicação, têm de 11 a 100 mil. **Problema chato de brasileiro + solução exagerada** faz de 1 a 6,6 milhões (moto barulhenta, ladrão, calor, luz de Natal queimada). No mesmo canal, terremoto no Japão fez 37 mil: problema que o brasileiro não vive não pega.
"Nessa cidade é proibido" está cheio de cópia: os Shorts desta semana na busca têm de 500 a 1,1 mil, um só com 18 mil.
1. **Plano Maluco vira o formato principal:** pelo menos 1 por dia. "Nessa cidade" cai para no máximo 1 história a cada duas semanas depois da campainha e do pão.
2. **Escolha do problema:** todo brasileiro já passou, dá raiva e dá para contar em 5 palavras. Se precisa explicar, não serve.
3. **Cada solução é uma obra grande que se VÊ:** casa cortada ao meio mostrando por dentro, peça se montando, máquina funcionando, antes e depois no mesmo ângulo. Uma nova a cada 7 a 9 segundos, sempre maior.
4. **Cenário brasileiro reconhecível:** rua com poste e fio, portão, laje, varal, área de serviço, filtro de barro. Nada de sala genérica o vídeo todo: pelo menos 3 lugares.
5. **Título:** a raiva primeiro, o exagero depois. Ex.: "O vizinho ligou o som às 7 da manhã... e eu exagerei 😂".
6. **Fim:** a solução dá certo demais e cria um problema pior; feche na piada mais forte (a pergunta fica na descrição).
Não copiar: "à prova de" no título, boneco de gorro e óculos, temas e cenas daquele canal. Nada que alguém possa imitar e se machucar.

**Liberdade para trocar (dono, 29/12, 12h33: "se precisar mudar os videos pra gerar visualização, faça"):** pode trocar tema, ordem e formato dos vídeos ainda não enviados, sem perguntar. Continuam valendo: tudo em 3D, 2 por dia, parte 1 antes da 2, voz e crédito, Mega da Virada em 30/12 e Ano-Novo em 01/01. Avise a troca em uma linha no resumo.
**Decisão marcada para a produção de sábado, 02/01:** compare a campainha parte 1 com a visita na mesma idade (visita: 849 em 3,5 h). Se a campainha tiver ido igual ou melhor, "pão é crime" sai no domingo, 9h. Se tiver ido pior, sai o chuveiro e o pão fica guardado.

## FORMATO "VOCÊ FAZ ERRADO" (dono, 29/12, 12h48: "quero q viralize assim")
Referência: "Como usar o ventilador corretamente", canal Isso é normal..., 3,83 mil inscritos, 18 vídeos, 48 s, 977 mil views e 21 mil curtidas em 1 dia. No mesmo canal: vulcão ao lado da casa da vó 169 mil, bicicleta 33 mil, feira de ciências 3,8 mil. O assunto decide: objeto que todo mundo tem em casa, no dia em que mais precisa (calor).
O que dá para ver (o vídeo não toca aqui; só capa, título e comentários): rosto suado ocupando a tela, legenda "ventilador errado a...", cores fortes, 3D arredondado e brilhante. Os comentários discutem se funciona e perguntam "e quem tem ventilador de teto?". Discussão empurra o vídeo.
1. **1 a 3 por semana, 42 a 50 s.** Primeira frase: "Você [usa/faz] X errado a vida inteira!"
2. **O truque tem que ser VERDADEIRO**, simples, seguro, com coisa que já existe em casa e pelo menos duas fontes abertas. É exceção à regra de só história inventada: os personagens são inventados, o truque não. Sem fonte, não faz. Nada de remédio, saúde, gás, tomada, produto químico misturado ou altura.
3. **Mostre por dentro:** raio X, corte ao meio, calor e ar virando bichinhos.
4. Erro comum, por que falha, truque, exagero engraçado e corte seco; a pergunta que dá briga boa fica na descrição.
Próximas ideias, conferir antes: guardar banana, dobrar lençol de elástico, descascar alho, secar roupa em dia de chuva, tirar cheiro do tênis.
Não copiar: personagens, cenas, frases e o tema do ventilador daquele canal.

## MODO ECONOMIA (vale de 28/12 até quinta, 31/12/2026, meia-noite)
Pedido do dono em 28/12, 16h47: o uso do Claude que resta (ele falou em 25%) tem que durar até quinta à meia-noite. Pode postar sem perguntar nada a ele. Vale sobre qualquer texto, inclusive o das tarefas. Depois de quinta, ignore esta seção.
- Os dois vídeos por dia continuam. Se perceber que não dá para os dois, faça primeiro o que sai mais cedo e entregue um bem feito. Prioridade: parte 2 de história já começada, Mega da Virada (30/12, 19h) e Ano-Novo (01/01, 9h).
- Sem ajudantes (subagentes), sem espionagem, sem pesquisa na internet, sem navegador e sem relatório de números. A grade já está decidida.
- Se há roteiro em `roteiros/`, siga como está. Se não há, escreva uma versão só.
- Leia só: este arquivo, `atencao.md`, `fila/LEIA.md`, o roteiro do dia e UM exemplo 3D. Reaproveite cenário, personagem, luz e trilha do exemplo.
- Olhe poucas imagens: uma folha única com 8 a 10 quadros pequenos antes de gravar e outra no fim. Corrija só o que estiver quebrado, ilegível ou feio de verdade. Uma gravação final por vídeo.
- Não imprima arquivos nem registros longos na tela. Espere a gravação com um comando só, sem ficar conferindo.
- O que NÃO se corta: voz conferida, `inspetor.py`, crédito da voz no título, postar uma vez só e na ordem.
- Resumo ao dono: no máximo 3 linhas.

## O canal
- **Nome:** Exagerei 3D
- **Frase:** Historinhas em 3D todo dia
- **Promessa:** uma historinha inventada, engraçada e com virada, que dá vontade de ver a próxima.
- **Tom:** humor primeiro, coração no fim. Nunca tristeza pura.

## Elenco fixo
- **Socorro**, o pato de banheira amarelo. Todo mundo acha que o nome dele é esse porque, quando foi achado na praia, ele só gritava "socorro!". Medroso, exagerado, coração mole, fala direto com quem assiste. Voz: st7, velocidade perto de 1,05, tom 1,26. Usa crachá.
- **O sapo verde, o castor vermelho e a tartaruga azul:** moram na banheira.
- **O Sumido:** patinho com barba de fiapo, passou dois anos no ralo.
- Casa: a banheira. A série pode sair dela (pia, máquina de lavar, quintal, mochila, praia).
- Modelo 3D e código: `exemplos/3d-banheira`. Mantenha rosto, cores e voz. O que muda sempre é a história, o lugar, a luz, a câmera e o problema.
- **Genival** (bigode, camisa verde-água, suspensório laranja) vive os Planos Malucos; voz Lucas Social. **Primo Cleiton** (ruivo, camisa rosa, óculos na cabeça, pote azul) é a visita.
- **Nessa cidade:** **Dona Cidinha** (cabelo branco com bobes, óculos, roupão roxo, chinelo) e o **prefeito** (gorro azul, pijama, faixa amarela, pantufa de coelho). Ele é sonâmbulo e faz todas as leis malucas dormindo. A campainha parte 2 termina com ele carimbando "pão é crime": o vídeo de 31/12 continua daí. Voz Adriano.
- Modelos desses quatro: `exemplos/3d-casa-e-cidade` (use este como o exemplo 3D a ler).

## Programação
O dono pediu em 27/12/2026, 12h56: tudo em 3D e "pode sair um pouco do pato". Isto vale sobre qualquer texto que fale em um episódio do Socorro por dia.
- **Todos os vídeos em 3D**, sem exceção.
- **Socorro: no máximo 2 episódios por semana**, com pelo menos 2 dias entre eles. De 29 a 31/12/2026, nenhum pato, porque saíram três vídeos de pato seguidos.
- **O resto é historinha com personagens e mundos novos**: gente, comida, objeto, monstro, robô, bicho diferente. Os dois vídeos do mesmo dia nunca têm o mesmo elenco, menos quando são parte 1 e parte 2.
- **Pedido do dono em 27/12/2026, 16h59. Semana de segunda a domingo, 14 vídeos:**
  - **2 histórias em duas partes** (4 vídeos). De preferência terça 19h + quarta 9h, e sábado 9h + sábado 19h. As duas partes ficam prontas juntas. Se a primeira parte cair na véspera, reserve também o horário da parte 2 do dia seguinte.
  - **Cerca de 4 vídeos "Nessa cidade..."**: cada um com uma lei maluca e uma história específica de alguém. Nunca dois no mesmo dia.
  - **Até 2 do Socorro.**
  - **O resto, a partir de 29/12/2026: "Plano Maluco" (4 a 5 por semana) e "Fábula com veneno" (1 a 2).** O dono mandou três referências em 27/12, 21h, perguntando por que não fazemos algo que viraliza. Receita em `espionagem/2026-12-27-referencias-do-dono.md`. O vídeo das 19h de 29/12 ou o primeiro horário livre é um Plano Maluco.
  - Todos em 3D. Uma história em partes também pode ser "Nessa cidade" ou do Socorro e conta nos dois.
- **Grade de 28/12/2026 a 03/01/2027 (vale para esta semana):**
  | Dia | Manhã, 9h | Noite, 19h (sexta 16h) |
  |---|---|---|
  | seg 28 | Patinhos parte 2 | Socorro e a tampa |
  | ter 29 | Plano Maluco: a visita que nunca vai embora | Nessa cidade: é proibido atender a campainha às 3 da manhã, parte 1 |
  | qua 30 | campainha, parte 2 | **Mega da Virada: ganhei 1 bilhão e comprei tudo (luxo)** (roteiro pronto em `roteiros/2026-12-30-mega-da-virada.md`, pedido do dono) |
  | qui 31 | **Você faz errado: o refri quente** (`roteiros/2026-12-31-refri-quente.md`) | **Plano Maluco: o vizinho que liga o som às 7 da manhã** (`roteiros/2026-12-31-vizinho-do-som.md`) |
  | sex 01 | **Ano novo: 14 parentes dormindo na sala** (roteiro pronto em `roteiros/2027-01-01-ano-novo.md`, pedido do dono) | Plano Maluco: o irmão que rouba o carregador |
  | sáb 02 | Plano Maluco em duas partes: o sofá novo não passa na porta, parte 1 | o sofá, parte 2 |
  | dom 03 | Plano Maluco: o chuveiro só tem duas temperaturas (ou "pão é crime", ver decisão marcada) | Socorro, episódio 2 |

  A história da desculpa de 1 real saiu da grade em 28/12; só volta se ele pedir. **Cor (pedido do dono em 28/12):** cenários vivos e coloridos; nada de cinza ou apagado.
  A história da última fatia de pizza foi descartada pelo dono em 28/12: não fazer.

  Busque cada ideia antes. Se já existir igual ou não ficar boa, troque a história e mantenha o formato do horário. Partes 1 e 2 ficam prontas juntas, na véspera da parte 1.
- **Como fazer "Nessa cidade" sem ser cópia:** é sempre a mesma cidade nossa, sem nome, com praça, padaria, escola e prefeito, e cada episódio revela uma lei nova. A lei vem na primeira frase e nasce de uma mania brasileira. O episódio é sobre UMA pessoa com um motivo para quebrar a lei, tem virada e termina em piada ou susto. Busque a lei no YouTube antes. Lotado, não usar: abraço, tempo de vida, bateria, sombra, mentira que faz crescer, mãe que diz "tô bem", chuva.
- **Ideias para começar (busque antes):** quem diz "já tô chegando" aparece lá na hora, do jeito que estiver; toda desculpa esfarrapada acontece de verdade; apelido vira realidade; é proibido atender a campainha às 3 da manhã (boa em duas partes).
- Avulsa que render muito mais que o normal ganha outro episódio. Os números escolhem os próximos personagens fixos.
- Cada episódio se entende sozinho.

## Teste de entrada da história
1. Em uma frase, dá para sentir a confusão chegando?
2. Tem uma regra, proibição ou situação maluca, clara em 3 segundos?
3. O personagem quer algo e faz besteira por causa disso?
4. A virada muda o sentido de algo que já apareceu?
5. A última frase é uma piada ou um susto bom?
6. A busca no YouTube mostra que a ideia **não** está repetida? (veja `espionagem/2026-12-27-brasil-historinhas.md`)

**Fora:** política, religião, pessoa real, marca ou personagem de outros, violência com sangue, morte de criança ou de bicho como isca, autolesão, conteúdo sexual, imitação perigosa (fogo, remédio, tomada, altura). Se citar um fato do mundo real, ele tem que ser verdadeiro.

## Público
Família em geral, a partir de uns 10 anos, com piada que adulto também pega. Não é canal feito para criança pequena: nada de aula, musiquinha infantil ou "amiguinhos".

## Roteiro
Siga `atencao.md` e `agentes/02-roteirista.md`. 85 a 120 palavras, 32 a 40 segundos. **Plano Maluco e Fábula: 60 a 100 segundos, 170 a 270 palavras**, com situação nova a cada 8 a 12 segundos; se não houver situação nova, corte. Isto vale sobre os limites de duração dos outros manuais. Antes, compare o número de letras com o crédito de voz. Com 7 dias, compare com os curtos: fica o que render mais.

## Visual
Só 3D. 1080x1920, legenda legível, nada importante abaixo de y 1600, sem logotipo ou personagem protegido. Evite luz piscando mais de 3 vezes por segundo.

## Voz
- Troque a cada vídeo, conforme `variedade.md`.
- **Pedido do dono em 27/12/2026, 21h:** TODOS os vídeos produzidos a partir de agora usam voz do ElevenLabs, inclusive bicho e objeto (nesses, afine a voz depois, para ficar engraçada como a do pato que ele aprovou). Os dois vídeos de 28/12 já estão prontos e ficam como estão. Economize crédito: gere uma vez só, com o roteiro já fechado, e use um narrador por vídeo.
- **Conta grátis do ElevenLabs (tier "free"):** o dono aceitou o crédito SÓ no título. Todo vídeo com qualquer fala do ElevenLabs termina o título com ` | voz: elevenlabs.io` (obrigatório pela regra deles; confira que o título inteiro cabe em 100 caracteres e grave-o já assim no arquivo da fila). Não fale nem escreva o nome dentro do vídeo. Antes de gerar, veja o saldo (10 mil créditos por mês); se não der para o roteiro inteiro, use a voz grátis mais natural, sem afinar, e sem crédito no título. **A conta grátis proíbe uso comercial:** se o canal for monetizado ou o vídeo for propaganda, não use mais a conta grátis.
- **Reserva, só quando o crédito não der para o roteiro inteiro:** vozes gratuitas de `ferramentas/voz_local.py`. São 13, sem crédito de marca e com uso comercial permitido. A licença da Supertonic pede avisar que a fala é gerada por máquina: ponha "Narração com voz de IA." na descrição.
- **Se `account_get_usage` mostrar plano pago:** use o ElevenLabs em todos, com as vozes da tabela de `variedade.md`, e deixe de fora o nome da empresa.
- `creative_get_flow_run_status` traz `media[].url` (baixar com `curl`) e `media[].words` (tempo de cada palavra; ignore as marcas entre colchetes).
- Geração paga que falhou: confira o saldo antes de repetir.
- Confira a transcrição. Se uma palavra sair errada, mude o texto, a pontuação ou a velocidade daquela frase.

## Título e descrição
Título conta a situação maluca e para antes da virada, com 1 ou 2 palavras em maiúscula e até 1 emoji. Ex.: "É PROIBIDO puxar a tampa desta banheira". Descrição: uma frase, uma pergunta fácil, "História inventada. Narração com voz de IA." e até 3 hashtags (#shorts #historia #animacao3d).

## Já publicados
A lista fica em `publicados.md`. Não repita ideia.
