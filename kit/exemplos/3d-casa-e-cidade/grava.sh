#!/bin/bash
# bash grava.sh a : congela a página numa cópia e grava em 2 partes
d=$1;F=$(python3 -c "import json;print(round((json.load(open('$d/pal.json'))[-1][-1][2]+(.95 if '$d'=='a' else .9))*30))");M=$((F/2))
rm -rf r_$d;mkdir r_$d;cp -r $d *.js *.py *.css $d.html r_$d/;ln -s ../node_modules r_$d/node_modules;cd r_$d
python3 gravar3d.py $d.html v $d-1.mp4 0 $M & python3 gravar3d.py $d.html v $d-2.mp4 $M $F & wait;mv $d-1.mp4 $d-2.mp4 ..;touch ../$d.ok
