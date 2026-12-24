"""immagine del catalogo per il README"""
from fendenti import *; from PIL import Image,ImageDraw,ImageFont
import glob
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)]; ff=next((f for f in F if 'DejaVuSans-Bold' in f or 'Sans-Bold' in f),F[0]); f1=ImageFont.truetype(ff,26); f2=ImageFont.truetype(ff,40)
W,H,C=470,250,4; righe=[]
def titolo(t): i=Image.new('RGB',(W*C,74),(24,27,31)); ImageDraw.Draw(i).text((24,16),t,font=f2,fill=(232,178,80)); return np.array(i)
M={}
for g,n,_ in GRUPPI[:-1]:
    ids=[i for i in ARMI_FUOCO if ARMI_FUOCO[i][1]==g] if g!='mischia' else list(ARMI_MISCHIA); righe.append(titolo(n)); cel=[]
    for i in ids:
        m=arma_modello(i); cuoci(m,20); M[i]=m; mis=m.info['classe']=='mischia'
        R=(euler(0,0,-62)@euler(0,68,0)) if mis else euler(12,0,0)@euler(0,116,0)
        P=np.array([q.R@(np.array(s)*q.s/2)+q.c for q in m.cubi if not q.bone.startswith(('mano','fiamma','ottica')) for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1))])@R.T; a,b=P.min(0),P.max(0); k=min((W-40)/(b[0]-a[0]),(H-80)/(b[1]-a[1]),26); c=(a+b)/2
        t=Tela(W,H,2); t.disegna(m,M4(R,(-c[0],-c[1]-14/k,0)),orto=k,salta=('mano_d','mano_s','fiamma','ottica')); im=t.fine().astype(float); al=im[...,3:]/255; o=(np.clip(im[...,:3]*1.3,0,255)*al+np.array([66,72,80])*(1-al)).astype(np.uint8); o[:3]=o[-3:]=(24,27,31); o[:,:3]=o[:,-3:]=(24,27,31)
        z=Image.fromarray(o); ImageDraw.Draw(z).text((16,12),(ARMI_FUOCO.get(i) or ARMI_MISCHIA[i])[0],font=f1,fill=(240,240,240)); cel.append(np.array(z))
    while len(cel)%C: cel.append(np.full((H,W,3),(24,27,31),np.uint8))
    righe+=[np.hstack(cel[r:r+C]) for r in range(0,len(cel),C)]
Image.fromarray(np.vstack(righe)).save('../docs/catalog.png')
