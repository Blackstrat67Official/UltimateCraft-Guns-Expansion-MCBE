"""Prima persona con i modificatori montati: fianco e mira. Uso: vedi_mod.py arma:codice,... uscita.png"""
import sys; from vedi_braccia import *; import modificatori as MO
def scena_mod(id,cod,mira=False):
    m=arma_modello(id); cuoci(m,14); mods=MO.montati(id,cod); MM=[MO.monta(m,k) for k in mods]; nas=tuple(MO.NASCOSTI(id,mods))+('fiamma','ottica')
    asse=next((o.info['asse'] for o in MM if 'asse' in o.info),None); P=pose(m); Pm=P
    if asse is not None: v=(m.info['mira'],m.info.get('zoom')); m.info['mira']=asse; m.info['zoom']=None; Pm=pose(m); m.info['mira'],m.info['zoom']=v
    G0,Fd,Fs,_=posa_base(m,P)
    if mira: G0=G_cam(Pm['mira']); Fd,Fs=stato(m,G0)
    tl=Tela(W,H,2); tl.disegna(m,G0,fov=70.25,salta=nas); [tl.disegna(o,G0,fov=70.25,salta=('fiamma','ottica')) for o in MM]
    tl.disegna(PEL,np.eye(4),fov=70.25,ossi={'d':Fd,'s':Fs if Fs is not None else M4(None,(0,0,50))})
    a=tl.fine(); al=a[...,3:]/255.; bg=np.zeros((H,W,3)); bg[:H//2]=(140,190,235); bg[H//2:]=(105,150,90); im=(a[...,:3]*al+bg*(1-al)).astype(np.uint8)[...,::-1].copy()
    cv2.line(im,(W//2-6,H//2),(W//2+6,H//2),(255,255,255),1); cv2.line(im,(W//2,H//2-6),(W//2,H//2+6),(255,255,255),1); cv2.putText(im,f'{id} {cod}'+(' mira' if mira else ''),(6,16),0,.45,(20,20,20),1,cv2.LINE_AA); return im
if __name__=='__main__':
    T=[]
    for x in sys.argv[1].split(','): i,c=x.split(':'); T+=[scena_mod(i,c),scena_mod(i,c,True)]
    n=4; T+=[np.full_like(T[0],255)]*(-len(T)%n); cv2.imwrite(sys.argv[2],cv2.resize(np.vstack([np.hstack(T[r:r+n]) for r in range(0,len(T),n)]),None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA))
