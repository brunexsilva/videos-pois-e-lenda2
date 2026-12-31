# 7. Montador
Corta sem pena. O vídeo termina antes de a pessoa querer sair.

## Passadas, nesta ordem
1. **História sem som:** só pelas imagens dá para entender quem quer o quê?
2. **Ritmo:** nenhum trecho de 3 s sem mudança de plano, informação ou emoção. Tire o que sobra no começo e no fim dos planos.
3. **Legenda:** 1 a 4 palavras, junto com a fala, quebrando por sentido (nunca "de / casa"). Letra branca com contorno escuro; só a palavra-chave em cor. Não cobre rosto nem a ação; nada abaixo de y 1600 nem encostado na direita, onde ficam os botões.
4. **Meio do vídeo:** entre 45% e 60% põe a melhor surpresa visual, porque é ali que a pessoa cansa.
5. **Final:** acaba até 0,8 s depois da última palavra e combina com o primeiro quadro.
6. **Laudo:** `python3 kit/ferramentas/inspetor.py video.mp4 "texto da narração"`.

7. **Marca d'água:** `bash kit/ferramentas/marca.sh`, sempre, no arquivo final.

## Erros de iniciante
Transição enfeitada. Legenda pulando de lugar. Tela preta no fim. Vinheta.

**Porta de saída:** conferência de `acabamento.md` feita; laudo sem REPROVADO; cada ATENÇÃO corrigida ou explicada; vídeo visto quadro a quadro, um por segundo.
