import sys; from braccia import *
def pelle():
    m=Modello('pelle'); m.info['classe']='x'
    MAT.setdefault('pelle',((196,150,122),.05,.0,.05,'polimero')); MAT.setdefault('maglia',((40,150,150),.08,0,.05,'polimero'))
    for n,x in(('d',1),('s',-1)):
        with m.osso(n): m.b((x,-8,0),(4,4,4),'pelle'); m.b((x,-2,0),(4,8,4),'maglia')
    cuoci(m,6); return m
PEL=pelle(); W,H=640,295
def scena(m,Gc,Fd,Fs,parti=None,t=0,lab='',mira=False,fl=True):
    O=ossi_T(m,np.eye(4),{k:v for k,v in (parti or {}).items() if k not in('rinculo','mano_d','mano_s')},t); tl=Tela(W,H,2)
    tl.disegna(m,Gc,fov=70.25,ossi=O,salta=('ottica',)+(() if parti and 'fiamma' in parti and fl else ('fiamma',)))
    tl.disegna(PEL,np.eye(4),fov=70.25,ossi={'d':Fd,'s':Fs if Fs is not None else M4(None,(0,0,50))})
    a=tl.fine(); al=a[...,3:]/255.; bg=np.zeros((H,W,3)); bg[:H//2]=(140,190,235); bg[H//2:]=(105,150,90); im=(a[...,:3]*al+bg*(1-al)).astype(np.uint8)[...,::-1].copy()
    cv2.line(im,(W//2-6,H//2),(W//2+6,H//2),(255,255,255),1); cv2.line(im,(W//2,H//2-6),(W//2,H//2+6),(255,255,255),1); cv2.putText(im,lab,(6,16),0,.45,(20,20,20),1,cv2.LINE_AA); return im
def griglia(T,col,out):
    while len(T)%col: T.append(np.full((H,W,3),255,np.uint8))
    cv2.imwrite(out,np.vstack([np.hstack(T[r:r+col]) for r in range(0,len(T),col)]))
if __name__=='__main__':
    T=[]
    for i in sys.argv[1].split(','):
        m=arma_modello(i); cuoci(m,8); P=pose(m); G0,Fd,Fs,_=posa_base(m,P); T.append(scena(m,G0,Fd,Fs,lab=i))
        if 'mira' in P and not m.info.get('zoom'): G=G_cam(P['mira']); T.append(scena(m,G,*stato(m,G),lab=i+' mira'))
    griglia(T,3,sys.argv[2])
