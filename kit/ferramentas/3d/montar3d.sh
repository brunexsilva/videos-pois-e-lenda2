#!/bin/bash
# bash montar3d.sh a SAIDA.mp4   (pasta a/ com voz.mp3, trilha.wav, efeitos.wav; página a.html)
set -e;d=$1;D=$(python3 -c "import json;print(round(json.load(open('$d/tempos.json'))[-1][1]+.9,2))");F=$(python3 -c "print(round($D*30))");M=$((F/2))
python3 gravar3d.py $d.html v $d-1.mp4 0 $M & A=$!; python3 gravar3d.py $d.html v $d-2.mp4 $M $F; wait $A
printf "file $d-1.mp4\nfile $d-2.mp4\n" > $d-l.txt
ffmpeg -v error -y -i $d/voz.mp3 -i $d/trilha.wav -i $d/efeitos.wav -filter_complex "[0]loudnorm=I=-15:TP=-1.5,aresample=44100,aformat=channel_layouts=mono,apad=whole_dur=$D,asplit[v][k];[1]volume=0.36[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=10:release=300[md];[2]volume=0.34[e];[v][md][e]amix=3:normalize=0,alimiter=limit=0.87:level=0,atrim=0:$D[o]" -map "[o]" -ar 44100 -ac 2 $d/mix.wav
ffmpeg -v error -y -f concat -i $d-l.txt -i $d/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $2
ffprobe -v error -show_entries stream=codec_name,width,height,duration -show_entries format=size -of csv $2;ffmpeg -hide_banner -i $2 -af ebur128=peak=true -vf blackdetect=d=0.05 -f null - 2>&1 | grep -E "^ +(I|Peak):|black_start" || true
ffmpeg -v error -y -i $2 -ac 1 -ar 44100 $d/chk.wav;python3 /home/claude/panetone/asr.py $d/chk.wav 2>/dev/null | head -1
