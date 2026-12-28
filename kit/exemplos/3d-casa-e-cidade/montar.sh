#!/bin/bash
# bash montar.sh a saida.mp4 : junta a-1 e a-2 com voz, trilha e efeitos
set -e;d=$1;D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $d-1.mp4);D2=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $d-2.mp4);D=$(python3 -c "print(round($D+$D2,3))")
printf "file $d-1.mp4\nfile $d-2.mp4\n" > $d-l.txt
ffmpeg -v error -y -i $d/voz.mp3 -i $d/trilha.wav -i $d/efeitos.wav -filter_complex "[0]loudnorm=I=-15:TP=-1.5,aresample=44100,aformat=channel_layouts=mono,apad=whole_dur=$D,asplit[v][k];[1]volume=0.36[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=10:release=300[md];[2]volume=0.34[e];[v][md][e]amix=3:normalize=0,volume=1.6dB,alimiter=limit=0.84:level=0,atrim=0:$D[o]" -map "[o]" -ar 44100 -ac 2 $d/mix.wav
ffmpeg -v error -y -f concat -i $d-l.txt -i $d/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $2
