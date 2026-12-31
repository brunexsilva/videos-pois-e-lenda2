# Fila de publicação: a única lista que vale
Um arquivo por vídeo: `AAAA-MM-DD-09h.md` ou `AAAA-MM-DD-19h.md` (sexta: `-16h.md`). Campos: Data, Publicar às, Ordem, Arquivo, Enviar por, Situação, Título, Descrição.

## Regra do dono do canal (27/12/2026, vale sobre qualquer texto mais antigo, inclusive o da tarefa)
Todo dia tem dois vídeos, um de manhã e um à tarde ou à noite.
- **Vídeo da manhã é parte 1:** o segundo do mesmo dia é obrigatoriamente a parte 2.
- **Parte 1 é o segundo do dia:** a parte 2 é obrigatoriamente o primeiro do dia seguinte.
- **Sem continuação:** o segundo pode ser qualquer história.
- **Nunca** uma parte 2 sai antes da parte 1. Se a parte 1 falhar ou atrasar, a parte 2 espera, e um vídeo avulso ocupa o horário.
- Parte 1 só entra na fila com a parte 2 já pronta, também na fila.
- Se um vídeo não ficar bom, refaça ou troque por uma história mais simples, para o dia não ficar com um só. Só entregue um se não houver mesmo jeito, e avise.

## DOIS POR DIA, 16:00 E 20:00, TUDO PELO ZERNIO (dono, 31/12/2026; vale sobre todo o resto deste arquivo)
- Arquivos: `AAAA-MM-DD-16h.md` e `-20h.md`. Máximo de 2 por dia, com 4 horas entre eles. Não existe mais 9h, 13h nem 19h (exceção: 31/12 sai às 9h e 18h).
- A tarefa das 21h37 agenda os dois do dia seguinte. A das 12h37 pega o que sobrou.
- **A tarefa das 06h38 não envia nada.** Desde 31/12 ela é o agente Analytics e só lê números; quem confere o agendamento é a das 12h37.
- Windsor (1 envio por dia) é reserva: só se o Zernio falhar duas vezes.
- Partes 1 e 2: 16h e 20h do mesmo dia.

## AGENDAR TUDO DE UMA VEZ, SÓ NA COTA GRÁTIS (dono, 30/12/2026, 12h07; vale sobre todo o resto deste arquivo)
- Assim que os vídeos do dia seguinte ficam prontos, a tarefa das **21h37** agenda **todos** pelo Zernio, com data e hora. A das **12h37** só pega o que sobrou.
- **Tarefa das 06h38 (Windsor): é reserva.** Se o vídeo das 9h já estiver "agendado" ou "publicado", não envie nada: só confira se está certo. Só envie pelo Windsor se o das 9h ainda estiver "aguardando envio" e não existir em lugar nenhum (canal, Zernio, Windsor).
- **Cotas grátis, nunca passar:** Zernio = posts ilimitados, no máximo 2 contas ligadas (a terceira pede cartão), até 50 por dia. Windsor = 1 envio por dia. ElevenLabs = o crédito grátis do mês. Buffer = não serve mais. Nunca comprar, pôr cartão, trocar de conta ou usar função paga (no Zernio, `support_ask` é paga). Apareceu cobrança ou limite: pare e avise.
- O arquivo do vídeo não pode sair do repositório nem mudar de nome antes de publicar.

## TRÊS POR DIA A PARTIR DE 31/12/2026 (vale sobre todo o resto deste arquivo)
- **09:00 → Windsor** (tarefa das 06h38). **13:00 e 19:00 → Zernio**, os dois agendados pela tarefa das 12h23. Sexta também é 19:00.
- Arquivos da fila: `AAAA-MM-DD-09h.md`, `-13h.md`, `-19h.md`. Máximo de 3 por dia, com pelo menos 3h30 entre eles, sempre na `Ordem`.
- 30/12 continua com 2: campainha parte 2 (9h) e Mega (19h).
- Se faltar o das 13h, não puxe o das 19h: o dia fica com 2.
- Se o Windsor falhar de manhã, a tarefa das 12h23 manda o das 9h para as 13:00, e o das 13h passa para as 9h do dia seguinte, a não ser que tenha data marcada. Partes 1 e 2 seguem coladas e na ordem.

## MUDOU EM 29/12/2026, 13h: ZERNIO NO LUGAR DO BUFFER (vale sobre o resto deste arquivo e das tarefas)
O Buffer grátis parou de postar no YouTube. **Não use mais o Buffer.** O dono conectou o Zernio, com o canal ligado (conta 6b33d83fab3ccb4b0611fee2).
- **09:00 → Windsor** (tarefa das 06h38, 1 envio por dia). **19:00, sexta 16:00 → Zernio** (tarefa das 12h23).
- Grade normal de volta, 2 por dia: 30/12 campainha parte 2 (9h, pronta) e Mega (19h, produzir em 29/12); 31/12 refri e vizinho do som; 01/01 Ano-Novo e carregador.
- **Horário ainda sem arquivo na fila deve ser produzido.** Em 29/12, 18h13, falta só a Mega, para 30/12, 19:00.

**Zernio (noite):** `mcp__Zernio__call_tool`, name `posts_create_post`, arguments: `content` = descrição; `media_items` = [{type: "video", url: "https://raw.githubusercontent.com/brunexsilva/videos-pois-e-lenda2/main/" + arquivo}]; `platforms` = [{platform: "youtube", accountId: "6b33d83fab3ccb4b0611fee2", platformSpecificData: {title, visibility: "public", madeForKids: false, categoryId: "24"}}]; `scheduled_for` = "AAAA-MM-DDT19:00:00"; `timezone` = "America/Sao_Paulo". Testado em 29/12: aceitou e agendou. O vídeo sobe até 15 minutos antes da hora, então só aparece no canal perto do horário: não confunda isso com falha.

**Falha:** se o Windsor falhar de manhã, a tarefa das 12h23 manda o da manhã para as 13:00 e o da noite no horário normal, os dois pelo Zernio, com 5 horas de distância. Se o Zernio falhar, o vídeo passa para as 9h do dia seguinte, pelo Windsor.
**Vídeo de data tem prioridade se sobrar um horário só:** Mega (só até 01/01, 9h), refri (31/12), Ano-Novo (01/01, 9h).
Na trava, confira também os posts do Zernio.

## Quem envia (mudou em 28/12/2026; vale a partir dos vídeos de 29/12)
- **09:00 → Windsor**, na tarefa das 06h38. O limite do Windsor zera por volta das 5h.
- **19:00 (sexta 16:00) → Buffer**, na tarefa das 12h38.
- Motivo: o Buffer grátis só aceita 1 envio a cada **24 horas corridas**. Às 06h38 ele recusaria todo dia; às 12h38 sobra tempo até a noite.
- Isto vale mais que o campo "Enviar por" de arquivo antigo. Só em 28/12/2026 ficou ao contrário (manhã pelo Buffer às 09h04, noite pelo Windsor).
- Cada vídeo vai por UMA ferramenta só. A tarefa de produção nunca envia. O vídeo da noite só é enviado depois de o da manhã estar publicado ou agendado.

## Como mandar
**Windsor (manhã):** `youtube_upload_video`, conta 259751, `video_url` = https://raw.githubusercontent.com/brunexsilva/videos-pois-e-lenda2/main/ + arquivo, título e descrição da fila, `category_id` "24", `made_for_kids` false, `privacy_status` private e `publish_at` hoje às 09:00:00-03:00. Se já passou das 08:50, 20 minutos a partir de agora.

**Buffer (noite), subindo antes e escondido:**
1. Em `list_posts`, veja o `sentAt` do último post com `via: buffer`. Se ainda não fez 24 horas, espere completar 24 horas e 2 minutos antes de tentar.
2. `upload_asset` com a mesma URL; espere `ready` em `list_assets`; `create_post` com schedulingType automatic, mode `shareNow`, text = descrição, metadata.youtube: type short, title = título, categoryId "24", privacy "private", madeForKids false.
3. Pegue o código (`externalLink` em `get_post`, ou a lista do canal no Windsor).
4. No Windsor, `youtube_update_video_details` com `privacy_status: private` e `publish_at` no horário da fila. Não gasta o envio diário.
5. Confirme no canal que está privado e grave `agendado (Buffer, código)`. Se o passo 4 falhar duas vezes, use `privacy_status: public` o mais perto possível do horário, e avise.

## Trava contra repetição
1. Antes de enviar, procure o título em três lugares: vídeos do canal no YouTube, posts do Buffer (agendados, enviando e enviados) e esta fila com `publicados.md`. Achou em qualquer um: não envie, só acerte a situação.
2. Mude a situação para `enviando (ferramenta, hora)`, faça commit e push. Só depois chame a ferramenta, uma vez.
3. Deu certo: `agendado (ferramenta, código)`. Deu erro ou não respondeu: confira os três lugares antes de qualquer nova tentativa, no máximo uma.
4. Encontrou `enviando` de uma execução anterior: confira os três lugares; se não estiver em nenhum, volte para `aguardando envio`.
5. Um vídeo que falhou por uma ferramenta só pode ir pela outra depois de confirmado que não está em nenhum dos três lugares e que o post da primeira não está agendado.

## Reserva antes de produzir
Quem vai produzir primeiro cria o arquivo do horário na fila com `Situação: produzindo (data e hora de início)`, faz commit e push, e só então começa. Se o push for recusado porque outro chegou antes, puxe de novo e respeite a reserva do outro. Horário reservado ou ocupado não é produzido de novo: se todos os horários de amanhã já têm arquivo, termine com uma linha. Reserva com mais de 4 horas sem vídeo pode ser assumida. Vídeo `produzindo` nunca é enviado; ao terminar, mude para `aguardando envio`.

## Ordem
- `Ordem` é um número que só cresce. Envie sempre do menor para o maior, e nunca agende um vídeo para antes de outro de número menor.
- Pelo menos 5 horas entre dois vídeos, e no máximo 2 por dia.
- Parte 2 só é enviada depois de confirmar que a parte 1 está publicada ou agendada para antes. Nenhum outro vídeo entra entre a parte 1 e a parte 2.
- Se um vídeo atrasar, empurre os seguintes de número maior para os próximos horários livres. Não pule nem junte.
- Sem canal do YouTube conectado no Buffer: use só o horário das 9h, pelo Windsor, 1 por dia, mantendo a ordem. O vídeo da noite passa para as 9h do dia seguinte.

Apague os arquivos com mais de 3 dias que já foram publicados.
