#!/bin/bash
# bash marca.sh entrada.mp4 saida.mp4 : foto do canal em miniatura, redonda e meio transparente, no canto de cima à esquerda (pedido do dono, 31/12/2026)
set -e;D=$(cd "$(dirname "$0")";pwd)
ffmpeg -v error -y -i "$1" -i "$D/marca.png" -filter_complex "[0][1]overlay=44:150:format=auto,format=yuv420p" -c:v libx264 -crf 18 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart "$2"
