import sys; from anim import *
def manichino(due):
    m=Modello('omino'); m.bb((-4,12,-2),(4,24,2),'cuoio'); m.bb((-4,24,-4),(4,32,4),'legno_chiaro'); m.bb((-4,0,-2),(-.1,12,2),'seta'); m.bb((.1,0,-2),(4,12,2),'seta')
    rx,ry=(93,0) if due else (18,0)
    Rr=M4(euler(rx,ry,0),(5,22,0)); 
    with m.osso('bd'): m.b((6,18,0),(4,12,4),'legno_chiaro')
    with m.osso('bs'): m.b((-6,18,0),(4,12,4),'legno_chiaro')
    cuoci(m,6); L=M4(euler(93,-42,0),(-5,22,0)) if due else M4(None,(-5,22,0))
    return m,{'bd':Rr@M4(None,(-5,-22,0)),'bs':L@M4(None,(5,-22,0))},Rr@M4(None,(1,-7,1))
if __name__=='__main__':
    ids=sys.argv[1].split(','); W,H=420,420; T=[]
    for i in ids:
        m=ARMI[i](); cuoci(m); P=pose(m); d=m.info['classe'] in('lunga','pesante','pistola'); o,ob,item=manichino(d)
        V=M4(euler(10,0,0)@euler(0,-125,0),(0,-17,0)); V=M4(None,(0,0,0))@M4(euler(12,0,0)@euler(0,128,0))@M4(None,(0,-18,3))
        tl=Tela(W,H,2); tl.disegna(o,V,orto=11,ossi=ob); O=ossi_T(m,T_di(P['tp'])); tl.disegna(m,V@item,orto=11,ossi=O,salta=('mano_d','mano_s','fiamma','ottica'))
        im=tl.fine((214,219,224))[...,::-1].copy(); cv2.putText(im,i,(8,20),0,.5,(20,20,20),1); T.append(im)
    while len(T)%5: T.append(np.full((H,W,3),255,np.uint8))
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[r:r+5]) for r in range(0,len(T),5)]))
