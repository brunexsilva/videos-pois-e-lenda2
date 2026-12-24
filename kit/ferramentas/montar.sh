#!/bin/bash
# Uso: bash montar.sh SAIDA.mp4 DURACAO   (precisa de voz.mp3, som.json, index.html e cenas.js na pasta atual)
set -e
S="$1"; D="$2"; F=$(python3 -c "print(round($D*30))"); M=$((F/2))
python3 som.py som.json
python3 gravar.py v p1.mp4 0 $M & A=$!
python3 gravar.py v p2.mp4 $M $F; wait $A
printf "file p1.mp4\nfile p2.mp4\n" > lista.txt
ffmpeg -v error -y -i voz.mp3 -i trilha.wav -i efeitos.wav -filter_complex "[0]loudnorm=I=-15:TP=-1.5,aresample=44100,aformat=channel_layouts=mono,apad=whole_dur=$D,asplit[v][k];[1]volume=0.34[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=10:release=350[md];[2]volume=0.32[e];[v][md][e]amix=3:normalize=0,alimiter=limit=0.87:level=0,atrim=0:$D[o]" -map "[o]" -ar 44100 -ac 2 mix.wav
ffmpeg -v error -y -f concat -i lista.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "$S"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -show_entries format=size -of csv "$S"
ffmpeg -hide_banner -i "$S" -af ebur128=peak=true -vf blackdetect=d=0.05 -f null - 2>&1 | grep -E "^ +(I|Peak):|black_start" || true
