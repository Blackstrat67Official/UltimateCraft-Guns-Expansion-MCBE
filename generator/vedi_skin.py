"""python3 vedi_skin.py <armi|tutte> <png>: ogni arma normale e rivestita, con i modificatori montati"""
import sys; from modificatori import *; from rivestimenti import *
def scena(m,MM,nas,W=560,H=250,R=None):
    mis=m.info['classe']=='mischia'; R=R if R is not None else euler(0,0,-72)@euler(0,70,0) if mis else euler(10,0,0)@euler(0,112,0)
    P=np.array([q.R@(np.array(s)*q.s/2)+q.c for x in [m]+MM for q in x.cubi if q.bone not in nas for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1))])@R.T; a,b=P.min(0),P.max(0); k=min((W-30)/(b[0]-a[0]),(H-50)/(b[1]-a[1]),34 if W<800 else 60); c=(a+b)/2
    t=Tela(W,H,2); V=M4(R,(-c[0],-c[1]-8/k,0)); t.disegna(m,V,orto=k,salta=nas); [t.disegna(x,V,orto=k,salta=('fiamma','ottica')) for x in MM]; return t.fine((104,112,122))[...,::-1].copy()
def coppia(i,n=1,mod=True,dens=16):
    m=arma_modello(i); cuoci(m,dens); fuoco=i in ARMI_FUOCO; pr=[k for k in adatti(i) if MODS[k][3]==1] if fuoco and mod else []; MM=[monta(m,k) for k in pr]; nas=(tuple(NASCOSTI(i,pr)) if fuoco else ())+('fiamma','ottica','mano_d','mano_s'); A=scena(m,MM,nas)
    m.tex=rivesti(m,n)
    for x,k in zip(MM,pr): mm=cassa_ks() if i=='ks12' and k=='g_mag' else modello_mod(k); x.tex=rivesti(mm,n)
    B=scena(m,MM,nas); nome=(ARMI_FUOCO.get(i) or ARMI_MISCHIA[i])[0]; cv2.putText(A,nome,(10,20),0,.55,(245,245,245),1,cv2.LINE_AA); cv2.putText(B,RIVESTIMENTI[n]['nome'],(10,20),0,.55,(245,245,245),1,cv2.LINE_AA); return np.vstack([A,B])
def tavola(ids,W=440,H=200):
    """una riga per arma: di fabbrica e con ogni rivestimento, modificatori compresi"""
    T=[]; t=np.full((34,W*(1+len(RIVESTIMENTI)),3),(43,37,33),np.uint8)
    for j,n in enumerate(['Factory']+[r['nome'] for r in RIVESTIMENTI.values()]): (w,_h),_b=cv2.getTextSize(n,0,.7,2); cv2.putText(t,n,(j*W+(W-w)//2,24),0,.7,(245,245,245),2,cv2.LINE_AA)
    T.append(t)
    for i in ids:
        m=arma_modello(i); cuoci(m,16); fu=i in ARMI_FUOCO; pr=[k for k in adatti(i) if MODS[k][3]==1] if fu else []; MM=[monta(m,k) for k in pr]; nas=(tuple(NASCOSTI(i,pr)) if fu else ())+('fiamma','ottica'); r=[scena(m,MM,nas,W=W,H=H)]
        for n in RIVESTIMENTI:
            m.tex=rivesti(m,n)
            for x,k in zip(MM,pr): x.tex=rivesti(cassa_ks() if i=='ks12' and k=='g_mag' else modello_mod(k),n)
            r.append(scena(m,MM,nas,W=W,H=H))
        T.append(np.hstack(r))
    return np.vstack(T)
if __name__=='__main__':
    ids=['lupo','orso','sceriffo','artico','rinoceronte','rg1','xb4','katana','ascia','motosega'] if sys.argv[1]=='docs' else list(ARMI) if sys.argv[1]=='tutte' else sys.argv[1].split(','); im=tavola(ids); cv2.imwrite('../docs/coatings.png' if sys.argv[1]=='docs' else sys.argv[2],cv2.resize(im,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA) if sys.argv[1]=='docs' else im)
