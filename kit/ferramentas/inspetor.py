#!/usr/bin/env python3
"""Laudo do vídeo: python3 inspetor.py video.mp4 ["texto da narração"]  (precisa de ffmpeg)"""
import sys,re,subprocess as S,json
v=sys.argv[1];txt=sys.argv[2] if len(sys.argv)>2 else ''
def ff(*a):return S.run(['ffmpeg','-hide_banner','-nostats',*a],capture_output=True,text=True).stderr
j=json.loads(S.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',v],capture_output=True,text=True).stdout)
vi=next(s for s in j['streams'] if s['codec_type']=='video');d=float(j['format']['duration']);mb=int(j['format']['size'])/1e6
e=ff('-i',v,'-vf',"scale=270:-2,select='gt(scene,0.18)',showinfo",'-an','-f','null','-')
c=[]
for x in map(float,re.findall(r'pts_time:([\d.]+)',e)):
    if x>.2 and (not c or x-c[-1]>.35):c.append(x)
p=[0]+c+[d];g=[b-a for a,b in zip(p,p[1:])];mx=max(g);i=g.index(mx)
b=ff('-i',v,'-vf','blackdetect=d=0.08:pix_th=0.08','-an','-f','null','-');pr=re.findall(r'black_start:([\d.]+)',b)
f=ff('-i',v,'-vf','scale=270:-2,freezedetect=n=0.0008:d=0.7','-an','-f','null','-');fr=re.findall(r'freeze_start: ([\d.]+)',f)
l=ff('-i',v,'-af','ebur128=peak=true','-vn','-f','null','-');lu=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',l)[-1]);pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',l)[-1])
s=ff('-i',v,'-af','silencedetect=n=-45dB:d=0.7','-vn','-f','null','-');si=re.findall(r'silence_start: (-?[\d.]+)',s)
R=[]
def t(n,ok,av,m):R.append(n);print(('OK        ' if ok else 'ATENÇÃO   ' if av else 'REPROVADO ')+n+': '+m)
t('tamanho',(vi['width'],vi['height'])==(1080,1920),False,f"{vi['width']}x{vi['height']}")
t('peso',mb<=90,False,f'{mb:.1f} MB (até 90)')
t('duração',28<=d<=42 or 60<=d<=100,28<=d<=115,f'{d:.1f} s (curto 30 a 38; Plano Maluco e Fábula 60 a 100)')
t('trocas de imagem',len(c)/d*60>=18,True,f'{len(c)} ({len(c)/d*60:.0f} por minuto; alvo 21 ou mais)')
t('primeira troca',g[0]<=2.6,True,f'{g[0]:.1f} s (alvo até 2,4)')
t('trecho mais longo',mx<=3.6,True,f'{mx:.1f} s, a partir de {p[i]:.1f} s (alvo até 3)')
t('tela preta',not pr,False,', '.join(pr) or 'nenhuma')
t('imagem parada',not fr,True,', '.join(fr) or 'nenhuma')
t('volume',-16.5<=lu<=-13.5,-19<=lu<=-11,f'{lu:.1f} LUFS (alvo -15)')
t('pico',pk<=-1,pk<=0,f'{pk:.1f} dB (até -1)')
t('silêncio longo',not si,True,', '.join(si) or 'nenhum')
if txt:
    n=len(re.findall(r'\w+',txt));t('ritmo da fala',2.3<=n/d<=3.2,True,f'{n} palavras, {n/d:.1f} por segundo do vídeo')
print('\nTrocas em:',' '.join(f'{x:.1f}' for x in c))
print('A contagem é automática: movimento forte pode contar como troca e corte suave pode escapar. Confira olhando.')
