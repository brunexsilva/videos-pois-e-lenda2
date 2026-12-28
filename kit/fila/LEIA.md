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

## Quem envia
- Só a tarefa "enviar os vídeos do dia" envia, e mais ninguém. A tarefa de produção nunca envia.
- **09:00 → Buffer. 19:00 (sexta 16:00) → Windsor.** Cada vídeo vai por UMA ferramenta só. Nunca mande o mesmo vídeo pelas duas.

## Jeito novo de mandar pelo Buffer (27/12/2026)
O vídeo do peixe subiu e ficou público no mesmo minuto, às 9h, e passou 7 horas com 3 visualizações. Os que subiram horas antes, privados, não tiveram isso. Não dá para provar que foi a causa, mas o jeito mais seguro é subir antes:
1. Cedo, `create_post` no Buffer com `mode: shareNow` e `privacy: private`.
2. Pegue o código do vídeo (`externalLink` em `get_post`, ou a lista do canal no Windsor).
3. No Windsor, `youtube_update_video_details` com `privacy_status: private` e `publish_at` no horário da fila. Isso não gasta o envio diário do Windsor. O próprio YouTube publica.
4. Confirme no canal que está privado e grave `agendado (Buffer, código)`.
- O Buffer grátis aceita **1 envio por dia** no YouTube: são **24 horas corridas** desde o último envio feito pelo Buffer (em 28/12/2026 ele recusou às 06h39 porque o anterior saiu às 09h01 do dia 27). Antes disso, nem tente: veja `sentAt` do último post com `via: buffer`.
- Se o passo 3 falhar duas vezes, use `privacy_status: public` o mais perto possível do horário, e avise.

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
- Sem canal do YouTube conectado no Buffer: use só o horário das 19h (sexta 16h), 1 por dia, mantendo a ordem.

Apague os arquivos com mais de 3 dias que já foram publicados.
