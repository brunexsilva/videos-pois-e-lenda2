# Como produzir o vídeo do dia

1. Leia `canal.md`, `atencao.md` e `publicados.md`.
2. **Pauta:** veja o que está em alta no Brasil e escolha uma história que passe no teste de entrada. Varie o campo em relação aos 3 últimos vídeos. Aproveite datas próximas.
3. **Fatos:** confirme em pelo menos duas fontes confiáveis e independentes, abertas de verdade. Se elas divergirem no ponto central, escolha outra pauta. Fale só o que as fontes sustentam ("não há prova" é diferente de "é falso").
4. **Combinação do dia:** leia `variedade.md` e defina estilo, voz, forma de contar, protagonista e trilha. Escreva a escolha antes de começar e confira contra `publicados.md`.
5. **Roteiro:** 300 a 500 caracteres, na forma de contar escolhida, cumprindo os 12 itens de `atencao.md`. Escreva 5 aberturas e fique com a mais forte. Evite palavras que emendam e mudam o sentido ("não há prova" soa como "não aprova").
6. **Voz:** siga a seção Voz de `canal.md`. O resultado fica em `voz.mp3`, com os tempos de cada fala.
7. **Cenas:** escreva o código do estilo do zero, em uma página com `window.draw(t)`, `window.ready` e a tela em `C`. 6 a 8 cenas, cada batida presa ao tempo da palavra. Letras: `npm i @fontsource/NOME`. Teste com `python3 gravar.py q 1.2 5 9 ...` e olhe um quadro de cada cena. Corrija texto cortado, sobreposição, acento errado e rosto coberto.
8. **Som:** componha a trilha e os efeitos do zero em Python, no gênero escolhido, gerando `trilha.wav` e `efeitos.wav`. Veja `ferramentas/som.py` e `exemplos/videogame/som8.py` só como referência técnica. Em `montar.sh`, troque a linha do som pelo seu arquivo.
9. **Montagem:** `bash montar.sh saida.mp4 DURACAO`. Duração = fim da voz + 1,2 s.
10. **Conferência:** confira os 12 itens de `atencao.md` um por um; faça o teste final de `variedade.md`, olhe quadros do arquivo final, confirme duração, volume perto de -15 LUFS e nenhuma tela preta.
11. **Registro:** copie para `videos/AAAA-MM-DD-tema.mp4`, acrescente a linha em `publicados.md` e crie o arquivo do vídeo em `fila/` (veja `fila/LEIA.md`).

## Os 9 departamentos, em cada vídeo
Cumpra as nove etapas, uma de cada vez, sem pular: 1 pauta, 2 roteiro, 3 voz, 4 visual, 5 animação, 6 som, 7 montagem, 8 capa (o primeiro segundo tem que funcionar como capa: personagem grande e imagem clara), 9 postagem (título, descrição e fila).

Dependências: `pip install --break-system-packages soundfile scipy numpy`, Playwright com Chromium e ffmpeg.
