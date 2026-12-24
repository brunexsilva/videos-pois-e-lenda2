# Como produzir o vídeo do dia

1. Leia `canal.md` e `publicados.md`.
2. **Pauta:** escolha uma crença que passe no teste de entrada. Varie o campo em relação aos 3 últimos vídeos. Aproveite datas próximas.
3. **Fatos:** confirme em pelo menos duas fontes confiáveis e independentes, abertas de verdade. Se elas divergirem no ponto central, escolha outra pauta. Fale só o que as fontes sustentam ("não há prova" é diferente de "é falso").
4. **Roteiro:** formato fixo de `canal.md`, 280 a 330 caracteres, frases curtas, português falado. Evite palavras que emendam e mudam o sentido quando faladas (exemplo: "não há prova" soa como "não aprova").
5. **Voz:** uma geração. Baixe em `voz.mp3`.
6. **Cenas:** copie `modelo/` para uma pasta nova. Crie `palavras.js` (`window.WORDS=[[["Te",0,0.16],...]]`) e `cenas.js`. Use `exemplo-papai-noel/cenas.js` como referência de qualidade: 6 a 8 cenas, cada batida presa ao tempo da palavra, um desenho próprio para o tema, mascote (`balao`) e veredito (`carimbo`).
   - Peças prontas em `papel.js`: `rays`, `bg`, `bunting`, `snow`, `label`, `carimbo`, `balao`, `burst`, `person`, `pan`, `cut`, `rect`, `ell`, `limb`, `txt`, `at`, `P`, `lerp`, `back`, `io`, `wob`.
   - Arte entre y 250 e 1330; legenda fica em y 1500; nada importante abaixo de 1600.
   - Sem logotipo, personagem protegido ou rosto de pessoa real.
7. **Teste:** `python3 gravar.py q 1.2 5 9 ...` e olhe um quadro de cada cena. Corrija texto cortado, sobreposição, rosto coberto.
8. **Som:** escreva `som.json` (veja o topo de `som.py`). Mude o `tom` a cada vídeo.
9. **Montagem:** `bash montar.sh saida.mp4 DURACAO`. Duração = fim da voz + 1,2 s.
10. **Conferência:** olhe quadros do arquivo final, confirme duração, volume perto de -15 LUFS e nenhuma tela preta.
11. **Registro:** copie para `videos/AAAA-MM-DD-tema.mp4` e acrescente a linha em `publicados.md`.

Dependências: `pip install --break-system-packages soundfile scipy numpy`, Playwright com Chromium e ffmpeg.
