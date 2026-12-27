# 3D de verdade, sem gastar crédito
Preparo na pasta de trabalho: `npm i three world-atlas topojson-client d3-geo @fontsource/fredoka`, copie os arquivos desta pasta e rode `node mapa.mjs` se precisar refazer `terra.js`.
- `mundo.js`: peças prontas (palco com luz e sombra, mar, navio, gelo, globo com rota, nuvem, respingo, patinho, bichos, pessoa de bloquinho, legenda animada). **Crie personagens e cenários novos a cada vídeo**; reaproveite só a técnica (formas arredondadas, luz, pose com boca, olhos, sobrancelha e asas).
- `gravar3d.py`: `python3 gravar3d.py a.html q 0 1.5 3` testa quadros (cerca de 0,5 s cada). `montar3d.sh a saida.mp4` monta tudo (cerca de 10 minutos por vídeo de 30 s; rode em segundo plano).
- Exemplo completo em `exemplos/3d-patinhos` (a = parte 1, b = parte 2, som em `som3d.py`).
- Teste sempre o quadro 0: rosto inteiro, grande e sem nada na frente.
- Variações de visual: brinquedo brilhante, massinha (sem brilho, 12 quadros por segundo), facetado, miniatura, noite neon, tudo de papelão, tudo de pelúcia, dentro de uma tela de celular, visão de drone, câmera na altura do chão.
- Personagem com voz própria: mude o tom com `ffmpeg -af "rubberband=pitch=1.26:formant=shifted"` e confira a transcrição.
