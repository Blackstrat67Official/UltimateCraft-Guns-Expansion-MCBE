"""primi piani per giudicare i dettagli: python3 primo_piano.py id,id out.png [zoom]"""
import sys; from braccia import *
def primo(m,W=1150,H=560,ang=(14,122),k=None,cx=None,salta=('fiamma','ottica')):
    mis=m.info['classe']=='mischia'; R=euler(0,0,-70)@euler(0,70,0) if mis else euler(ang[0],0,0)@euler(0,ang[1],0)
    P=np.array([q.R@(np.array(s)*q.s/2)+q.c for q in m.cubi if q.bone not in salta for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1))])@R.T; a,b=P.min(0),P.max(0); kk=k or min((W-30)/(b[0]-a[0]),(H-30)/(b[1]-a[1])); c=(a+b)/2
    if cx is not None: c[0]=a[0]+(b[0]-a[0])*cx
    t=Tela(W,H,2); t.disegna(m,M4(R,(-c[0],-c[1],0)),orto=kk,salta=salta); return t.fine((214,219,224))[...,::-1].copy()
if __name__=='__main__':
    T=[]
    for i in sys.argv[1].split(','): m=arma_modello(i); cuoci(m,int(sys.argv[3]) if len(sys.argv)>3 else 8); print(i,m.W,round(m.dens,1),len(m.cubi)); T.append(primo(m))
    while len(T)%2: T.append(np.full_like(T[0],255))
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[r:r+2]) for r in range(0,len(T),2)]))
