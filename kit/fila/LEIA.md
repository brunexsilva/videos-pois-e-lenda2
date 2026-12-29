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

## PLANO DE 29/12/2026: O BUFFER GRÁTIS PAROU (vale sobre todo o resto deste arquivo, os textos das tarefas e o número de Ordem)
Em 29/12 o Buffer passou a recusar YouTube automático no plano grátis ("not available on the Free plan right now"); outras contas receberam o mesmo aviso no mesmo dia. **Não tente mais enviar pelo Buffer.** Não contratar plano. Sobra o Windsor, com 1 envio por dia, às 09:00. O dono vai conectar o Zernio (YouTube e TikTok).
**Horários de data marcada têm prioridade no único envio do dia:**
| Dia, 09:00, Windsor | Vídeo |
|---|---|
| qua 30/12 | Mega da Virada, se a campainha parte 1 NÃO estiver no canal até 06h38. Se estiver, campainha parte 2 |
| qui 31/12 | Você gela o refri errado. (Se a Mega ainda não saiu, sai a Mega) |
| sex 01/01 | Ano-Novo |
| sáb 02/01 em diante | campainha 1 e depois 2, depois o que estiver na fila |
- **Hoje, 29/12, 19h:** o dono pode postar a campainha parte 1 à mão, com o mesmo título. Procure no canal por "campainha às 3 da manhã"; se estiver lá, marque publicado.
- **Produção de 29/12, 18h13:** o horário de 30/12 NÃO está ocupado pela campainha. Produza a Mega da Virada e só ela.
- **Produção de 30/12:** o refri. O vizinho do som só se já houver segundo conector funcionando. **Produção de 31/12:** o Ano-Novo; o do carregador, só com segundo conector.
- **Tarefa das 12h38:** sem segundo conector, não envie nada e termine com uma linha.
- Segundo conector funcionando (anotado aqui por quem testou): a noite volta às 19:00, na ordem normal.
- Vídeo com data que passou do dia não sai mais: Mega só até 01/01, 09:00.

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
