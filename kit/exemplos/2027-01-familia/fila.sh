#!/bin/bash
# grava em sequência: bash fila.sh s1 s2
for d in "$@"; do rm -f $d.ok; bash grava.sh $d > g_$d.log 2>&1; done
