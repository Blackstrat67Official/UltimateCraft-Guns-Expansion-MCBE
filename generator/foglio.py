import sys; from mischia import *
import time
ids=sys.argv[1].split(',') if len(sys.argv)>1 else list(ARMI)
W,H=640,330; col=3; T=[]
for i in ids:
    t=time.time(); m=ARMI[i](); cuoci(m,10)
    P=np.array([q.R@(np.array(s)*q.s/2)+q.c for q in m.cubi if not q.bone.startswith(('mano','fiamma','ottica')) for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1))])
    mis=m.info['classe']=='mischia'
    R=euler(14,0,0)@euler(0,118 if not mis else 100,0) if not mis else euler(10,0,0)@euler(0,62,0)
    if mis: R=euler(0,0,-90+18)@R
    Q=P@R.T; a,b=Q.min(0),Q.max(0); k=min((W-30)/(b[0]-a[0]),(H-40)/(b[1]-a[1])); c=(a+b)/2
    tl=Tela(W,H,3); tl.disegna(m,M4(R,(-c[0],-c[1],0)),orto=k,salta=('mano_d','mano_s','fiamma','ottica'))
    im=tl.fine((214,219,224))[...,::-1].copy(); cv2.putText(im,f"{i} {len(m.cubi)}c {m.W} d{m.dens:.1f}",(8,20),0,.5,(40,40,40),1,cv2.LINE_AA); T.append(im); print(i,len(m.cubi),m.W,round(m.dens,1),round(time.time()-t,1),flush=True)
while len(T)%col: T.append(np.full((H,W,3),255,np.uint8))
cv2.imwrite(sys.argv[2] if len(sys.argv)>2 else '/tmp/f.png',np.vstack([np.hstack(T[r:r+col]) for r in range(0,len(T),col)]))
