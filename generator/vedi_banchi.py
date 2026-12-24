"""Immagine dei banchi per il README: modelli e finestre. Uso: vedi_banchi.py forms.json cartella_texture_vanilla"""
import sys; from banchi import *; from vedi_finestra import Finestra; from PIL import Image
fo=json.load(open(sys.argv[1])); o=Image.new('RGB',(1500,2040),(33,37,43))
for r,(k,f) in enumerate((('parts_bench','parts2'),('assembly_bench','gun2'),('mod_bench','skin1'))):
    m=modello_banco(k); t=Tela(560,660,3); t.disegna(m,M4(euler(24,0,0)@euler(0,148,0),(0,0,0))@M4(None,(0,-13.5,0)),orto=19.5); o.paste(Image.fromarray(t.fine((33,37,43))),(20,10+r*680))
    w=Finestra(fo[f]).disegna(); K_=4; w=w.crop((19*K_,19*K_,339*K_,209*K_)); w=w.resize((900,round(900*w.height/w.width)),Image.LANCZOS); a=np.array(w.convert('RGB')); a[(np.abs(a.astype(int)-[96,120,92]).max(2)<14)]=(33,37,43); o.paste(Image.fromarray(a),(585,70+r*680))
o.save('../docs/workbenches.png')
