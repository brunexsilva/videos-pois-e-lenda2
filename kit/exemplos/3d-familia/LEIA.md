# Exemplo de 30/12/2026: r = refri quente, v = vizinho do som, n = prato da vó
- `familia.js`: mãe, vó, Seu Adilson, senhor de barba, lata, bichinho de calor, caixa de som, relógio, gelo. Usa `elenco.js` de `3d-casa-e-cidade` e `mundo.js` de `ferramentas/3d`; `r.html` é o `m.html` com o nome trocado.
- `gera.py x`: vozes gratuitas com o tempo de cada palavra, uma voz por frase (`x/falas.json`: texto, pausa, voz, velocidade, tom). Depois `som.py`, `folha.py`, `grava.sh` e `montar.sh` como em `3d-casa-e-cidade`.
- `corta.py` corrigido: ignora marcas de atuação com duas palavras, como `[shouting, excited]`.
- Tudo que uma cena muda tem que voltar ao normal em `lim`, porque o vídeo é gravado em duas metades.
