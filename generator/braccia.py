"""Braccia vere del giocatore in prima persona.
Il fotogramma dell'oggetto (ITEM_FP) resta quello del gioco: se le animazioni del giocatore non partissero, l'arma sarebbe comunque al suo posto."""
from moto import *
SC=np.array([.62]*3); SCS=np.array([.62,.92,.62]); PIV_D=np.array([5,22,0.]); PIV_S=np.array([-5,22,0.]); REL=np.array([1,-7,1.])
BASE_POS=np.array([-13.5,-10,12.]); BASE_ROT=np.array([-95,45,115.])
inv=np.linalg.inv
def nrm(v): v=np.array(v,float); return v/np.linalg.norm(v)
def arma_modello(id):
    m=ARMI[id](); m.cubi=[q for q in m.cubi if not q.bone.startswith('mano')]
    for q in m.cubi:   # maniglia anteriore di serie: un'altra montata al suo posto la sostituisce
        if m.info['classe']=='lunga' and id not in('gl6','rl7') and q.bone=='corpo' and 1.7<q.s[1]<3.7 and .8<=q.s[0]<=1.2 and .9<=q.s[2]<=1.4 and q.c[1]<0 and q.c[2]<-4.5 and q.mat in('polimero','legno'): q.bone='imp0'; m.info['imp0']=(q.c[1]+q.s[1]/2,q.c[2])
    smussa(m)
    if id in ARMI_FUOCO: m.info['marchi']=marchi_di(id); m.info['marchi_corti']=corti_di(id)
    return m
def sR(M): s=np.linalg.norm(M[:3,:3],axis=0); return M[:3,:3]/s,s,M[:3,3]
def braccio(h,d,lato,sc=None,rollio=0):
    """trasformazione camera del braccio: h=mano, d=direzione spalla->mano, lato=+1 destro"""
    y=-nrm(d); x=nrm(np.cross(y,[0,0,1.]) if abs(y[2])<.98 else [1,0,0]); 
    if x[0]<0: x=-x
    z=np.cross(x,y); R=np.stack([x,y,z],1)@euler(0,rollio,0); sc=sc if sc is not None else SC if lato>0 else SCS; loc=np.array([lato*1.0,-9.4,0])*sc
    return M4v(R,np.array(h)-R@loc,sc)
PRESA_P={'sceriffo':-.75,'mastino':-.75,'titano':-.70}   # altezza della mano sul calcio: il taglio tra pollice e indice arriva sotto il castello
def presa(m):
    """punti di presa e direzioni, spazio arma / camera"""
    I=m.info; c=I['classe']; id=I['id']
    if c=='pistola': y=PRESA_P.get(id,-1.0); return dict(d=(.1,y,.40),dd=(-.30,.24,-.92),s=(-.55,y-.40,-.1),ds=(.52,.28,-.81))
    if c=='mischia': return dict(d=(0,-.2,0),dd=(-.42,.42,-.80),s=None,ds=None)
    if I.get('arco'): a=I['arco']; return dict(d=(.1,-1.8,.45),dd=(-.24,.40,-.88),s=(-.1,a['y0']-.75,a['zs']+.5),ds=(.34,.60,-.72),sc_s=np.array([.40,.92,.40]))   # la sinistra sulla cocca
    p=m.pivot['mano_s']; s=(0,p[1]+.55,p[2]+.2)
    if id=='tempesta': return dict(d=(0,-1.6,.2),dd=(-.32,.30,-.9),s=(-2.6,-4.2,-6.0),ds=(.40,.66,-.64))
    if id=='motosega': return dict(d=(0,-1.6,.2),dd=(-.32,.34,-.88),s=(-1.75,.6,-6.4),ds=(.40,.70,-.60))
    return dict(d=(.1,-1.7,.5),dd=(-.30,.36,-.88),s=s,ds=(.34,.52,-.78))
def G_cam(A): return VISTA@ITEM_FP@T_di(A)      # arma nello spazio camera, data la posa locale
def canali(Gc,Fd,Fs,Afp):
    """matrici camera -> delta dei canali (mondo): braccio destro, oggetto, braccio sinistro"""
    I=CAM@Gc@inv(T_di(Afp)); Fw=CAM@Fd; R,s,t=sR(Fw); o={}
    o['rightarm']=dict(pos=t-PIV_D-BASE_POS,rot=np.array(deuler(R))-BASE_ROT,scala=s)
    R2,s2,t2=sR(inv(Fw)@I); o['rightitem']=dict(pos=t2-REL-np.array([0,0,-1.]),rot=np.array(deuler(R2)),scala=s2)
    if Fs is not None: R3,s3,t3=sR(CAM@Fs); o['leftarm']=dict(pos=t3-PIV_S,rot=np.array(deuler(R3)),scala=s3)
    return o
def vicino(a,b):
    """sceglie la terna di Eulero equivalente piu' vicina a b"""
    best=None
    for q in (np.array(a),np.array([a[0]+180,180-a[1],a[2]+180])):
        q=b+(q-b+180)%360-180
        if best is None or np.abs(q-b).sum()<np.abs(best-b).sum(): best=q
    return best
def stato(m,Gc,off_d=(0,0,0),off_s=(0,0,0),pr=None,dirs=None):
    pr=pr or presa(m); hd=(Gc@np.append(np.array(pr['d'])+off_d,1))[:3]; dd=np.array(pr['dd'],float); 
    Fd=braccio(hd,dd,1); Fs=None
    if pr['s'] is not None: hs=(Gc@np.append(np.array(pr['s'])+off_s,1))[:3]; Fs=braccio(hs,pr['ds'],-1,pr.get('sc_s'))
    return Fd,Fs
def posa_base(m,P):
    G0=G_cam(P['fp']); Fd,Fs=stato(m,G0); return G0,Fd,Fs,canali(G0,Fd,Fs,P['fp'])
def tempi(A,L,ossi=('rinculo','mano_d','mano_s'),passo=.09):
    t={0.,L}
    for b in ossi:
        for kf in A.get(b,{}).values():
            if isinstance(kf,list): t|={x for x,_ in kf if x<=L}
    t=sorted(t); o=[]
    for a,b in zip(t,t[1:]): n=max(1,math.ceil((b-a)/passo)); o+=[a+(b-a)*i/n for i in range(n)]
    return o+[t[-1]]
def liscia(kf,t):
    """interpolazione morbida fra le chiavi"""
    if t<=kf[0][0]: return np.array(kf[0][1],float)
    for (a,va),(b,vb) in zip(kf,kf[1:]):
        if t<=b: u=(t-a)/max(b-a,1e-6); u=u*u*(3-2*u); return np.array(va)*(1-u)+np.array(vb)*u
    return np.array(kf[-1][1],float)
def seq(m,P,A,L,Gbase=None,passo=.09,morbido=True):
    """[(t, delta dei canali rispetto alla posa base)]"""
    G0,_,_,C0=posa_base(m,P); out=[]; prev=C0; f=liscia if morbido else (lambda kf,t:np.array(val(kf,t)))
    for t in tempi(A,L,passo=passo):
        r=A.get('rinculo',{}); g=lambda b,c:f(A[b][c],t) if b in A and c in A[b] else np.zeros(3)
        Gc=(Gbase if Gbase is not None else G0)@T_di(dict(rot=g('rinculo','rot'),pos=g('rinculo','pos')))
        Fd,Fs=stato(m,Gc,g('mano_d','pos'),g('mano_s','pos')); C=canali(Gc,Fd,Fs,P['fp'])
        for b in C: C[b]['rot']=vicino(C[b]['rot'],prev[b]['rot'])
        prev=C; out.append((t,{b:{'pos':C[b]['pos']-C0[b]['pos'],'rot':C[b]['rot']-C0[b]['rot']} for b in C},Gc,Fd,Fs))
    return out
# ------------------------------------------------ esportazione
n2=lambda x:f"{x:.2f}".rstrip('0').rstrip('.') if abs(x)>=.005 else '0'
SEG={'pos':(-1,1,1),'rot':(-1,-1,1)}
FPV='v.is_first_person'
def canale(c,v,tp=None,fatt=''):
    o=[]
    for i,(x,s) in enumerate(zip(v,SEG[c])):
        a=n2(x*s); e=[]
        if a!='0': e.append(f"{a} * {FPV}{fatt}")
        if tp is not None and abs(tp[i])>.01: e.append(f"{n2(tp[i])} * (1.0 - {FPV})")
        o.append(' + '.join(e) if e else 0.0)
    return o
IMP=np.array([0,-2.6,-1.2]) # impugnatura rispetto al perno del polso, in terza persona
def fermo(g):
    """spostamento che tiene l'impugnatura nella mano mentre il polso ruota di g gradi"""
    return IMP-euler(-g,0,0)@IMP
def anim_delta(S,L,loop,tp=None,fatt=''):
    B={}
    for b in S[0][1]:
        ch={}
        for c,n in(('pos','position'),('rot','rotation')):
            k={}
            for x in S:
                t=x[0]; T=liscia(tp[b],t/L) if tp and c=='rot' and b in tp else None
                if tp and c=='pos' and b=='rightitem' and b in tp: T=fermo(liscia(tp[b],t/L)[0])
                k[f"{t:.3f}" if t else "0.0"]=canale(c,x[1][b][c],T,fatt)
            if any(any(q!=0.0 for q in v) for v in k.values()): ch[n]=k
        if ch: B[b]=ch
    return {"loop":loop,"animation_length":round(L,4),"bones":B}
TP_RIC={'rightarm':[(0,(0,0,0)),(.12,(16,-14,0)),(.8,(16,-14,0)),(1,(0,0,0))],'leftarm':[(0,(0,0,0)),(.14,(14,6,0)),(.32,(62,-22,0)),(.44,(62,-22,0)),(.62,(12,4,0)),(.72,(20,4,0)),(.84,(-6,10,0)),(1,(0,0,0))]}
TP_TENDI={'rightarm':[(0,(0,0,0)),(1,(0,3,0))],'leftarm':[(0,(0,0,0)),(.5,(2,-10,0)),(1,(4,-20,0))]}
TP_COLPO={'rightarm':[(0,(0,0,0)),(.2,(-7,0,0)),(1,(0,0,0))],'leftarm':[(0,(0,0,0)),(.2,(-6,0,0)),(1,(0,0,0))]}
