import sys; from vedi_braccia import *
ANG={'tempesta':(48,8,66,-38),'motosega':(60,6,72,-34)}
def manichino(id,mis):
    m=Modello('omino'); m.bb((-4,12,-2),(4,24,2),'maglia'); m.bb((-4,24,-4),(4,32,4),'pelle'); m.bb((-4,0,-2),(-.1,12,2),'seta'); m.bb((.1,0,-2),(4,12,2),'seta')
    for n,x in(('bd',6),('bs',-6)):
        with m.osso(n): m.b((x,14,0),(4,4,4),'pelle'); m.b((x,20,0),(4,8,4),'maglia')
    cuoci(m,6); a=(18,0,0,0) if mis else ANG.get(id,(93,0,93,-42)); Rr=M4(euler(a[0],a[1],0),PIV_D); L=M4(euler(a[2],a[3],0),PIV_S)
    return m,{'bd':Rr@M4(None,-PIV_D),'bs':L@M4(None,-PIV_S)},Rr@M4(None,(1,-7,1))
if __name__=='__main__':
    ids=sys.argv[1].split(','); W,H=430,400; T=[]
    for i in ids:
        m=arma_modello(i); cuoci(m,8); P=pose(m); o,ob,item=manichino(i,m.info['classe']=='mischia')
        V=M4(euler(12,0,0)@euler(0,128,0))@M4(None,(0,-18,9)); tl=Tela(W,H,2); tl.disegna(o,V,orto=9.5,ossi=ob); tl.disegna(m,V@item,orto=9.5,ossi=ossi_T(m,T_di(P['tp'])),salta=('fiamma','ottica'))
        im=tl.fine((214,219,224))[...,::-1].copy(); cv2.putText(im,i,(8,20),0,.5,(20,20,20),1); T.append(im)
    while len(T)%5: T.append(np.full((H,W,3),255,np.uint8))
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[r:r+5]) for r in range(0,len(T),5)]))
