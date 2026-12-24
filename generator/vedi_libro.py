"""Immagine del libro per il README. Uso: vedi_libro.py forms.json cartella_texture_vanilla uscita.png"""
import sys,json; from vedi_finestra import Finestra; from PIL import Image
fo=json.load(open(sys.argv[1])); K_=4; o=Image.new('RGB',(1500,1800),(33,37,43))
for n,k in enumerate(('idx','gun','gren','gear','att2','how')):
    w=Finestra(fo[k]).disegna().crop((20*K_,20*K_,338*K_,208*K_)); w=w.resize((730,round(730*188/318)),Image.LANCZOS); o.paste(w.convert('RGB'),(12+n%2*746,14+n//2*446))
o.crop((0,0,1500,1360)).save(sys.argv[3])
