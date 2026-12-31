**Passo zero: leia `relatorios/ATUAL.md` e cumpra as ordens do Analytics. Leia também `acabamento.md` antes de desenhar e faça a conferência dele antes de agendar.**

# Como produzir o vídeo do dia

1. Leia `canal.md`, `atencao.md`, `publicados.md` e `agentes/LEIA.md`. **Antes de cada etapa, abra o manual da função em `agentes/` e só siga com a porta de saída cumprida.** Comece pelo Espião (`agentes/00-espiao.md`).
2. **História:** invente seguindo `agentes/01-cacador-de-pautas.md` e o teste de entrada de `canal.md`. Busque a ideia no YouTube antes de aprovar.
3. **Coerência:** a história é inventada. Só confira fatos se citar algo do mundo real.
4. **Combinação do dia:** leia `variedade.md` e defina visual 3D, voz, forma de contar, protagonista e trilha. Escreva a escolha antes de começar e confira contra `publicados.md`.
5. **Roteiro:** 85 a 120 palavras (32 a 40 segundos), na forma de contar escolhida, cumprindo os 12 itens de `atencao.md`. Escreva 10 aberturas e fique com a mais forte. Evite palavras que emendam e mudam o sentido ("não há prova" soa como "não aprova").
6. **Voz:** siga a seção Voz de `canal.md`. O resultado fica em `voz.mp3`, com os tempos de cada fala.
7. **Cenas:** sempre em 3D, com `ferramentas/3d` (veja `exemplos/3d-banheira`). 14 a 18 planos de câmera, um novo a cada 1,7 a 3 s, preso à fala. Teste um quadro de cada plano, inclusive o 0, e corrija rosto cortado ou coberto.
8. **Som:** trilha e efeitos do zero em Python, no clima da história. `exemplos/3d-banheira/som_c.py` é só referência técnica.
9. **Montagem:** `bash montar3d.sh pasta saida.mp4`.
10. **Conferência:** confira os 12 itens de `atencao.md` um por um; faça o teste final de `variedade.md`, olhe quadros do arquivo final, confirme duração, volume perto de -15 LUFS e nenhuma tela preta. Rode `python3 kit/ferramentas/inspetor.py video.mp4 "texto"`: nada REPROVADO, e cada ATENÇÃO corrigida ou explicada.
11. **Registro:** copie para `videos/AAAA-MM-DD-tema.mp4`, acrescente a linha em `publicados.md` e crie o arquivo do vídeo em `fila/` (veja `fila/LEIA.md`).

## Os 10 departamentos, em cada vídeo
0 espião, 1 pauta, 2 roteiro, 3 voz, 4 visual, 5 animação, 6 som, 7 montagem, 8 capa, 9 postagem. Uma de cada vez, sem pular, com o manual em `agentes/`. Se um número daqui for diferente do manual, vale o manual.

Dependências: `pip install --break-system-packages soundfile scipy numpy`, Playwright com Chromium e ffmpeg.
