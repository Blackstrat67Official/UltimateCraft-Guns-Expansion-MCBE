import sys
from vedi_tp import *; from fendenti import *
def interp(K,t):
    for (a,x),(b,y) in zip(K,K[1:]):
        if a<=t<=b: u=(t-a)/(b-a); return np.array(x)*(1-u)+np.array(y)*u
W,H=300,330; R=[]
for i in ('katana','coltello','alabarda'):
    m=arma_modello(i); cuoci(m,8); P=pose(m); due=i in DUE_MANI
    for n in combo(i)[:3]+[ARMI_MISCHIA[i][3]]:
        tp=tp_di(n); row=[]
        for t in (0,.12,.2,.3,.4,.5,.6,.8):
            r=interp(tp['rightarm'],t); b=interp(tp['body'],t)
            base=(np.array([-42.,-14,0]),np.array([-60.,36,0])) if due else (np.array([-18.,0,0]),np.zeros(3))
            # animation deltas are in Bedrock degrees; manichino uses (93,0,93,-42) for (-93,0,-93,42): sign flipped
            rr=base[0]+r; ll=base[1]+(np.array([r[0],r[1]*.8+(26 if 0<t<1 else 0),0]) if due else 0)
            ANG['x']=(-rr[0],-rr[1],-ll[0],-ll[1]); o,ob,item=manichino('x',False); g=interp(polso_di(n,due),t)[0]; item=item@M4(euler(-g,0,0),fermo(g))
            V=M4(euler(12,0,0)@euler(0,150,0))@M4(None,(0,-18,9)); tl=Tela(W,H,2); tl.disegna(o,V,orto=6.5,ossi=ob); tl.disegna(m,V@item,orto=6.5,ossi=ossi_T(m,T_di(P['tp'])),salta=('fiamma','ottica'))
            im=tl.fine((214,219,224))[...,::-1].copy(); cv2.putText(im,f'{i} {n} {t}',(5,15),0,.42,(20,20,20),1); row.append(im)
        R.append(np.hstack(row))
im=np.vstack(R); cv2.imwrite(sys.argv[1],cv2.resize(im,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
