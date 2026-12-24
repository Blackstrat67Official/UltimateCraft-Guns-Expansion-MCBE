"""python3 vedi_skin.py <armi|tutte> <png>: ogni arma normale e rivestita, con i modificatori montati"""
import sys; from modificatori import *; from rivestimenti import *
def scena(m,MM,nas,W=560,H=250,R=None):
    mis=m.info['classe']=='mischia'; R=euler(0,0,-72)@euler(0,70,0) if mis else euler(10,0,0)@euler(0,112,0)
    P=np.array([q.R@(np.array(s)*q.s/2)+q.c for x in [m]+MM for q in x.cubi if q.bone not in nas for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1))])@R.T; a,b=P.min(0),P.max(0); k=min((W-30)/(b[0]-a[0]),(H-50)/(b[1]-a[1]),34); c=(a+b)/2
    t=Tela(W,H,2); V=M4(R,(-c[0],-c[1]-8/k,0)); t.disegna(m,V,orto=k,salta=nas); [t.disegna(x,V,orto=k,salta=('fiamma','ottica')) for x in MM]; return t.fine((104,112,122))[...,::-1].copy()
def coppia(i,n=1,mod=True,dens=16):
    m=arma_modello(i); cuoci(m,dens); fuoco=i in ARMI_FUOCO; pr=[k for k in adatti(i) if MODS[k][3]==1] if fuoco and mod else []; MM=[monta(m,k) for k in pr]; nas=(tuple(NASCOSTI(i,pr)) if fuoco else ())+('fiamma','ottica','mano_d','mano_s'); A=scena(m,MM,nas)
    m.tex=rivesti(m,n)
    for x,k in zip(MM,pr): mm=cassa_ks() if i=='ks12' and k=='g_mag' else modello_mod(k); x.tex=rivesti(mm,n)
    B=scena(m,MM,nas); nome=(ARMI_FUOCO.get(i) or ARMI_MISCHIA[i])[0]; cv2.putText(A,nome,(10,20),0,.55,(245,245,245),1,cv2.LINE_AA); cv2.putText(B,RIVESTIMENTI[n]['nome'],(10,20),0,.55,(245,245,245),1,cv2.LINE_AA); return np.vstack([A,B])
if __name__=='__main__':
    if sys.argv[1]=='docs': sys.argv=['','lupo,orso,artico,sceriffo,rinoceronte,falco,cobra,cacciatore,katana,ascia,tempesta,motosega','../docs/coatings.png']
    ids=list(ARMI) if sys.argv[1]=='tutte' else sys.argv[1].split(','); T=[coppia(i) for i in ids]
    while len(T)%3: T.append(np.full_like(T[0],60))
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[r:r+3]) for r in range(0,len(T),3)]))
