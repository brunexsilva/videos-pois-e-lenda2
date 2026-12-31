#!/bin/bash
# bash pronto.sh pasta nome : espera gravar, monta, marca, confere, copia
cd /home/claude/refri; R=/home/claude/videos-pois-e-lenda2; while [ ! -f $1.ok ]; do sleep 4; done
bash montar.sh $1 $1_f.mp4; bash $R/kit/ferramentas/marca.sh $1_f.mp4 $2.mp4; python3 $R/kit/ferramentas/inspetor.py $2.mp4 ; ffmpeg -v error -y -i $2.mp4 -ac 1 -ar 16000 $1_o.wav; python3 /home/claude/cb/ou.py $1_o.wav 2>&1 | tail -4; ls -la $2.mp4
