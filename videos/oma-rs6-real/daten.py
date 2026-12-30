"""Schreibt Zeiten und Tempo aus fahrt.py fuer die 2D-Ebene nach daten.js"""
import json,math,fahrt as F
N=math.ceil(F.ENDE*F.FPS)
open('daten.js','w').write('const D='+json.dumps(dict(FPS=F.FPS,N=N,FAHRT=F.FAHRT,HALT=F.HALT,NULL=F.NULL_UHR,ENDE=F.ENDE,EINST=F.EINST,TEMPO=[round(F.an('v',min(i/F.FPS,F.FAHRT))*3.6,1) for i in range(N)])))
