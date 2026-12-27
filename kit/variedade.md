# Variedade: a regra mais importante do canal

O YouTube não monetiza conteúdo repetitivo, produzido em massa ou feito com modelo genérico. O dono do canal pediu: estilo diferente, bonequinho diferente e voz diferente em **todos** os vídeos. Trocar cor ou nome não conta.

## Antes de criar
Leia `publicados.md` e escolha uma combinação que respeite tudo isto:
- **Estilo visual:** não usado nos últimos 10 vídeos.
- **Voz:** não usada nos últimos 7. No mesmo dia, uma feminina e uma masculina.
- **Forma de contar:** não usada nos últimos 8.
- **Protagonista:** novo sempre. Nunca reaproveite personagem.
- **Trilha:** gênero e andamento não usados nos últimos 5. Componha do zero.
- **Legenda, transição, abertura e final:** próprios do estilo. Nada de "Te contaram que..." e carimbo em todo vídeo.
- **Duração:** em geral 30 a 38 s; fuja disso só quando a história pedir.
- **Exceção:** história em duas partes mantém estilo, personagem e voz nas duas.

Escreva o código das cenas do zero para o estilo do dia. Os exemplos mostram a **qualidade** esperada; não copie o desenho, a estrutura nem os textos deles. `ferramentas/` serve só para gravar e montar.

**Teste final:** ponha 4 quadros do vídeo novo ao lado de quadros dos 3 últimos vídeos (baixe os arquivos de `videos/`). Se alguém pudesse achar que são do mesmo modelo, refaça.

## Estilos visuais (invente outros quando puder)
| Estilo | Como fazer | Letra |
|---|---|---|
| papel recortado | camadas com sombra | Lilita One |
| videogame pixel | tela de 216x384 ampliada sem suavizar | Press Start 2P |
| quadro-negro | traço de giz irregular que se desenha | Gochi Hand |
| quadrinhos | contorno grosso, retícula de pontos, balões, quadros | Bangers |
| jornal antigo | preto e branco, colagem, recortes, tinta falhada | Special Elite |
| néon anos 80 | linhas brilhantes, grade em perspectiva, noite | Monoton e Oswald |
| linha contínua | um traço só em fundo claro, cor em um único objeto | Fredoka fina |
| teatro de sombras | silhuetas, luz quente, cortina, varetas | serifada |
| planta técnica | fundo azul, cotas, setas, vista explodida | condensada |
| isométrico | cubos e cenários em 3D simples girando | geométrica |
| aquarela | manchas que se espalham, bordas molhadas | manuscrita |
| cartaz geométrico | formas simples, três cores, composição ousada | sem serifa pesada |
| conversa de celular | mensagens, áudios, figurinhas próprias | sem serifa |
| azulejo | painel azul e branco que ganha vida, ladrilho a ladrilho | serifada |
| bordado | pontos de linha sobre tecido | arredondada |
| massinha | volumes com luz, marcas de dedo, 12 quadros por segundo | arredondada |

## Estilos em 3D (use em cerca de 3 de cada 4 vídeos)
Em 27/12/2026 o dono do canal disse que quer a maioria dos vídeos em 3D. Isso vale sobre qualquer texto que fale em "metade". O vídeo restante de cada 4 usa outro estilo, para o canal não ficar repetitivo e para comparar resultados.
Dois vídeos 3D seguidos nunca têm o mesmo estilo, personagem, cenário, luz e cores (exceção: as duas partes de uma história).
Depois de 21 vídeos públicos, compare 3D com os outros em visualizações e tempo médio assistido e ajuste a proporção para o que rende mais.
Preparo em `ferramentas/3d/LEIA.md`. Contam como estilos diferentes: brinquedo brilhante; massinha 3D; facetado de poucos polígonos; bonecos de bloquinho; miniatura vista de cima; neon à noite; mundo de papelão; pelúcia e feltro; comida que fala; espaço e planetas; fundo do mar; corte por dentro das coisas.

## Formas de contar
detetive; tribunal; fase de jogo; telejornal de época; carta de alguém do passado; o objeto conta a própria história; três pistas; duelo entre lenda e fato; receita passo a passo; linha do tempo ao contrário; pergunta de criança; documentário de natureza; leilão; anúncio antigo; conversa entre dois objetos.

O veredito nem sempre vem no fim, nem sempre é "lenda", e a palavra muda conforme a forma de contar.

## Vozes gratuitas (padrão)
Femininas: st0, st1 (viva), st2 (grave), st3 (rápida), st4, pf_dora. Masculinas: st5 (expressiva), st6 (grave), st7 (rápida), st8, st9 (mais grave), pm_alex, pm_santa.
Mude também a velocidade (0,9 a 1,15) e o jeito de escrever a fala. Dois personagens conversando, com duas vozes, dão muita vida.

## Vozes do ElevenLabs (só com plano pago, modelo eleven_v4, generations_count 1)
| Voz | voice_id | Combina com |
|---|---|---|
| Ana Dias | MZxV5lN3cv7hi1376O0m | jornal, documentário |
| Elvis | zNEsdgTUa3ndwKry8Xcq | jogo, ritmo rápido |
| Amandinha | r2fkFV8WAqXq2AqBpgJT | conversa, leveza |
| Will | CstacWqMhJQlnfLPxRG4 | história contada |
| Keren | 33B4UnXyTNbgLmdEDh5P | energia jovem |
| Adriano | hwnuNyWkl9DjdTFykrN6 | suspense, trailer |
| Carla | oJebhZNaPllxk6W0LSBA | conto, fantasia |
| Lucas Social | 7lu3ze7orhWaNeSPowWx | redes, humor |
| Raquel | GDzHdQOi6jjf8zaXhCYD | explicação amigável |
| Marcelo Costa | bJrNspxJVFovUxNBQ0wh | narração clássica |
| Ana Alice | ORgG8rwdAiMYRug8RJwR | casual, clara |
| David Epic | 7i7dgyCkKt4c16dLtwT3 | épico, exagero cômico |
| Amanda Kelly | oi8rgjIfLgJRsQ6rbZh3 | doce, infantil |
| Matheus Santos | xWdpADtEio43ew1zGxUQ | conversa jovem |

Dá para achar outras em `creative_list_voices`. Use marcas de atuação (`[whispers]`, `[excited]`, `[chuckles]`) conforme o personagem.
