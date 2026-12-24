import numpy as np, json, math, cv2
from contextlib import contextmanager
from numba import njit, prange
D=math.pi/180
def euler(rx,ry,rz):
    cx,sx,cy,sy,cz,sz=math.cos(rx*D),math.sin(rx*D),math.cos(ry*D),math.sin(ry*D),math.cos(rz*D),math.sin(rz*D)
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
def deuler(R):
    sy=-R[2,0]; ry=math.asin(max(-1,min(1,sy)))
    if abs(sy)>0.999999: return (math.atan2(-R[1,2],R[1,1])/D, ry/D, 0.0)
    return (math.atan2(R[2,1],R[2,2])/D, ry/D, math.atan2(R[1,0],R[0,0])/D)
def M4(R=None,t=(0,0,0),s=1):
    m=np.eye(4); m[:3,:3]=(np.eye(3) if R is None else R)*s; m[:3,3]=t; return m

# facce: normale, asse u (destra), asse v (giu) visti da fuori
FACCE={'north':((0,0,-1),(-1,0,0),(0,-1,0)),'south':((0,0,1),(1,0,0),(0,-1,0)),
       'east':((1,0,0),(0,0,-1),(0,-1,0)),'west':((-1,0,0),(0,0,1),(0,-1,0)),
       'up':((0,1,0),(1,0,0),(0,0,1)),'down':((0,-1,0),(1,0,0),(0,0,-1))}
class Cubo:
    __slots__='c s R bone mat facce bordo uv lum'.split()
class Modello:
    def __init__(m,nome):
        m.nome=nome; m.cubi=[]; m.T=np.eye(4); m.bone='corpo'; m.pivot={}; m.genitore={}; m.info={}
    @contextmanager
    def tr(m,rot=(0,0,0),piv=(0,0,0),sposta=(0,0,0)):
        old=m.T; R=euler(*rot); p=np.array(piv,float)
        m.T=old@M4(R,p+np.array(sposta,float)-R@p)
        try: yield
        finally: m.T=old
    @contextmanager
    def osso(m,nome,pivot=None,genitore=None):
        old=m.bone; m.bone=nome
        if pivot is not None: m.pivot[nome]=tuple(map(float,pivot))
        if genitore: m.genitore[nome]=genitore
        try: yield
        finally: m.bone=old
    def b(m,c,s,mat,rot=(0,0,0),facce=None,bordo=True):
        """scatola: centro, dimensioni, materiale"""
        q=Cubo(); R=m.T[:3,:3]@euler(*rot)
        q.c=m.T[:3,:3]@np.array(c,float)+m.T[:3,3]; q.s=np.maximum(np.array(s,float),0.02); q.R=R
        q.bone=m.bone; q.mat=mat; q.facce=facce or list(FACCE); q.bordo=bordo; q.uv={}; q.lum=0
        m.cubi.append(q); return q
    def bb(m,a,z,mat,**k):
        a=np.array(a,float); z=np.array(z,float)
        return m.b((a+z)/2,np.abs(z-a),mat,**k)
    def cil(m,c,d,l,mat,asse='z',n=8,bordo=False,tappi=True):
        """cilindro: centro, diametro, lunghezza"""
        k=n//2; w=d*math.tan(math.pi/n)
        for i in range(k):
            a=180/k*i; e=0.004*i
            if asse=='z': s=(w,d,l-e); r=(0,0,a); f=['up','down']+(['north','south'] if tappi else [])
            elif asse=='x': s=(l-e,d,w); r=(a,0,0); f=['up','down']+(['east','west'] if tappi else [])
            else: s=(w,l-e,d); r=(0,a,0); f=['north','south']+(['up','down'] if tappi else [])
            m.b(c,s,mat,r,f,bordo)
    def tubo(m,c,d,l,sp,mat,asse='z',n=8):
        """tubo cavo"""
        w=d*math.tan(math.pi/n)
        for i in range(n):
            a=360/n*i
            if asse=='z':
                R=euler(0,0,a); o=R@np.array([0,d/2-sp/2,0]); m.b(np.array(c)+o,(w,sp,l-0.004*(i%2)),mat,(0,0,a),bordo=False)
            elif asse=='x':
                R=euler(a,0,0); o=R@np.array([0,d/2-sp/2,0]); m.b(np.array(c)+o,(l-0.004*(i%2),sp,w),mat,(a,0,0),bordo=False)
            else:
                R=euler(0,a,0); o=R@np.array([0,0,d/2-sp/2]); m.b(np.array(c)+o,(w,l-0.004*(i%2),sp),mat,(0,a,0),bordo=False)
    def slitta(m,x,y,z0,z1,w=1.0,mat='acciaio',passo=0.62):
        """rotaia per ottiche; y = piano inferiore"""
        m.bb((x-w*.32,y,z0),(x+w*.32,y+.16,z1),mat)
        n=int((z1-z0)/passo)
        for i in range(n):
            z=z0+passo*(i+.5)+((z1-z0)-n*passo)/2
            m.b((x,y+.27,z),(w,.24,passo*.55),mat)
    def vite(m,x,y,z,d=.34,mat='acciaio_chiaro',lato=0,sp=.06):
        """vite passante su entrambi i lati, x = mezza larghezza"""
        for sgn in ((1,-1) if lato==0 else (lato,)):
            m.cil((sgn*(x+sp/2),y,z),d,sp,mat,'x',8)
            m.b((sgn*(x+sp+.005),y,z),(.012,d*.16,d*.72),'nero',(35,0,0),facce=['east' if sgn>0 else 'west'],bordo=False)
    def arco(m,p0,ang0,passi,mat,larg,piega,piano='x',rast=None):
        """catena di segmenti nel piano YZ. passi=[(lunghezza,profondita)], piega=gradi per segmento, direzione iniziale ang0 (0=giu, + verso avanti)"""
        p=np.array(p0,float); a=ang0; out=[]
        for i,(l,pr) in enumerate(passi):
            d=np.array([0,-math.cos(a*D),-math.sin(a*D)])
            c=p+d*l/2
            lw=larg[i] if isinstance(larg,(list,tuple)) else larg
            m.b(c,(lw,l+.12*pr*abs(math.sin(piega*D))*2+.02,pr),mat,(a,0,0))
            out.append((c.copy(),a)); p=p+d*l; a+=piega
        return p,a,out

# ---------------------------------------------------------------- rumore
@njit(cache=True)
def _h(x,y,z):
    n=(x*374761393+y*668265263+z*2147483647)&0xffffffff
    n=((n^(n>>13))*1274126177)&0xffffffff
    return ((n^(n>>16))&0xffff)/65535.0
@njit(cache=True)
def rumore(P,f0,f1,f2):
    o=np.empty(P.shape[0])
    for i in range(P.shape[0]):
        x=P[i,0]*f0+100;y=P[i,1]*f1+100;z=P[i,2]*f2+100
        X=int(math.floor(x));Y=int(math.floor(y));Z=int(math.floor(z));x-=X;y-=Y;z-=Z
        x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);v=0.
        for a in range(2):
            for b in range(2):
                for c in range(2):
                    v+=_h(X+a,Y+b,Z+c)*(x if a else 1-x)*(y if b else 1-y)*(z if c else 1-z)
        o[i]=v
    return o
@njit(parallel=True,cache=True)
def occlusione(P,N,C,S,R,bid,own,raggi,dist):
    n=P.shape[0]; ao=np.empty(n); nas=np.zeros(n,np.bool_); K=C.shape[0]
    for i in prange(n):
        nx,ny,nz=N[i]
        # base
        if abs(ny)<.9: tx,ty,tz=nz,0.,-nx
        else: tx,ty,tz=1.,0.,0.
        l=math.sqrt(tx*tx+ty*ty+tz*tz);tx/=l;ty/=l;tz/=l
        bx=ny*tz-nz*ty;by=nz*tx-nx*tz;bz=nx*ty-ny*tx
        px=P[i,0]+nx*.012;py=P[i,1]+ny*.012;pz=P[i,2]+nz*.012
        for k in range(K):
            if k==own[i] or bid[k]!=bid[own[i]]: continue
            dx=px-C[k,0];dy=py-C[k,1];dz=pz-C[k,2]
            if abs(dx*R[k,0,0]+dy*R[k,1,0]+dz*R[k,2,0])<S[k,0] and abs(dx*R[k,0,1]+dy*R[k,1,1]+dz*R[k,2,1])<S[k,1] and abs(dx*R[k,0,2]+dy*R[k,1,2]+dz*R[k,2,2])<S[k,2]:
                nas[i]=True;break
        if nas[i]: ao[i]=0;continue
        tot=0.
        for r in range(raggi.shape[0]):
            a,b,c=raggi[r]
            dx=tx*a+bx*b+nx*c;dy=ty*a+by*b+ny*c;dz=tz*a+bz*b+nz*c
            best=dist
            for k in range(K):
                if k==own[i]: continue
                ox=px-C[k,0];oy=py-C[k,1];oz=pz-C[k,2]
                bs=S[k,0]*S[k,0]+S[k,1]*S[k,1]+S[k,2]*S[k,2]
                pr=ox*dx+oy*dy+oz*dz
                if ox*ox+oy*oy+oz*oz-pr*pr>bs: continue
                t0=0.;t1=best;ok=True
                for ax in range(3):
                    o=ox*R[k,0,ax]+oy*R[k,1,ax]+oz*R[k,2,ax]
                    d=dx*R[k,0,ax]+dy*R[k,1,ax]+dz*R[k,2,ax]
                    if abs(d)<1e-9:
                        if abs(o)>S[k,ax]: ok=False;break
                    else:
                        u=(-S[k,ax]-o)/d;v=(S[k,ax]-o)/d
                        if u>v:u,v=v,u
                        if u>t0:t0=u
                        if v<t1:t1=v
                        if t0>t1: ok=False;break
                if ok: best=t0
            tot+=best/dist
        ao[i]=tot/raggi.shape[0]
    return ao,nas
def _raggi(n=28):
    o=[]
    for i in range(n):
        u=(i+.5)/n; r=math.sqrt(u*.97); a=i*2.399963
        o.append((r*math.cos(a),r*math.sin(a),math.sqrt(1-r*r)))
    return np.array(o)
RAGGI=_raggi()

# ---------------------------------------------------------------- materiali
# colore, grana, bordo(usura), lucido, tipo
MAT={
 'acciaio':((78,82,90),.12,.75,.55,'metallo'),
 'acciaio_nero':((56,59,65),.12,.80,.50,'metallo'),
 'acciaio_medio':((92,96,103),.10,.45,.6,'metallo'),
 'acciaio_chiaro':((156,160,166),.08,.35,.7,'metallo'),
 'cromo':((192,197,204),.05,.25,.9,'metallo'),
 'ottone':((190,146,62),.08,.35,.8,'metallo'),
 'rame':((176,98,58),.08,.35,.7,'metallo'),
 'bronzo':((133,98,54),.12,.4,.6,'metallo'),
 'polimero':((58,60,64),.11,.42,.22,'polimero'),
 'polimero_grigio':((74,77,82),.09,.22,.18,'polimero'),
 'polimero_sabbia':((166,142,104),.08,.20,.16,'polimero'),
 'polimero_verde':((78,86,58),.10,.20,.14,'polimero'),
 'zigrino':((50,52,56),.10,.2,.12,'zigrino'),
 'zigrino_sabbia':((150,127,92),.08,.2,.12,'zigrino'),
 'zigrino_verde':((68,75,50),.08,.2,.12,'zigrino'),
 'legno':((132,84,50),.16,.22,.30,'legno'),
 'legno_scuro':((96,62,42),.16,.22,.28,'legno'),
 'legno_chiaro':((172,122,70),.14,.2,.2,'legno'),
 'legno_zigrino':((108,68,42),.12,.2,.2,'zigrino'),
 'gomma':((40,40,43),.10,.10,.06,'polimero'),
 'nero':((9,9,11),.0,.0,.0,'piatto'),
 'lente':((46,92,138),.0,.0,.9,'lente'),
 'lente_rossa':((150,48,52),.0,.0,.9,'lente'),
 'rosso':((205,38,34),.05,.1,.2,'piatto'),
 'verde':((60,190,80),.05,.1,.2,'piatto'),
 'arancio':((222,112,28),.07,.15,.25,'polimero'),
 'bianco':((226,226,220),.05,.05,.2,'piatto'),
 'ambra':((168,104,40),.08,.1,.6,'polimero'),
 'lama':((176,182,190),.05,.5,.8,'lama'),
 'lama_scura':((70,73,79),.07,.6,.5,'lama'),
 'filo':((226,231,236),.03,.2,.9,'metallo'),
 'cuoio':((104,64,36),.16,.18,.15,'cuoio'),
 'cuoio_nero':((46,40,38),.14,.18,.15,'cuoio'),
 'corda':((158,134,96),.14,.12,.05,'corda'),
 'seta':((34,36,58),.10,.1,.1,'seta'),
 'ruggine':((120,66,38),.30,.3,.15,'metallo'),
 'guanto':((48,50,46),.14,.12,.05,'stoffa'),
 'guanto_nocca':((30,31,31),.10,.3,.15,'polimero'),
 'manica':((84,88,62),.0,.05,.03,'mimetica'),
 'fiamma':((255,214,96),0,0,0,'fiamma'),
 'punto_rosso':((255,40,30),0,0,0,'luce'),
 'reticolo':((8,8,8),0,0,0,'reticolo'),
}
LUCE=np.array([.35,.86,-.36]); LUCE/=np.linalg.norm(LUCE)
ASSE=['z']
def dipingi(q,f,w,h,ao,P,N,nas):
    Pm=P; P=P[:,[0,2,1]] if ASSE[0]=='y' else P
    base,gr,bd,luc,tipo=MAT[q.mat]; c=np.array(base,float); n=w*h
    a=np.full(n,255.); col=np.tile(c,(n,1))
    U,V=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h); u=U.ravel();v=V.ravel()
    nn,uu,vv=[np.array(k,float) for k in FACCE[f]]
    fw=abs(uu@q.s); fh=abs(vv@q.s)
    if tipo=='fiamma':
        r=np.hypot(u-.5,v-.5)*2; ang=np.arctan2(v-.5,u-.5)
        k=1-r*(1.15+.45*np.sin(ang*5+1)+.25*np.sin(ang*9)); 
        col[:]=np.stack([np.full(n,255.),200+55*np.clip(k*1.6,0,1),70+185*np.clip(k*1.8-.4,0,1)],1)
        a[:]=np.where(k>.05,26,0); return col,a
    if tipo=='luce':
        a[:]=26; return col,a
    if tipo=='reticolo':
        X=(u-.5)*2;Y=(v-.5)*2;r=np.hypot(X,Y); a[:]=0
        a[r>.93]=255
        ln=(np.abs(X)<.006)|(np.abs(Y)<.006); a[ln&(r>.10)]=255
        gr=(np.abs(X)<.022)|(np.abs(Y)<.022); a[gr&(r>.52)]=255
        for t in (.16,.24,.32,.40):
            a[(np.abs(np.abs(Y)-t)<.006)&(np.abs(X)<.03)]=255; a[(np.abs(np.abs(X)-t)<.006)&(np.abs(Y)<.03)]=255
        return col,a
    hi=rumore(P,9,9,9)-.5; lo=rumore(P,1.1,1.1,1.1)-.5
    lum=1+gr*(hi*.8+lo*1.3)
    if tipo=='metallo':
        br=rumore(P,14,14,.8)-.5; lum+=gr*br*1.1
    if tipo=='polimero': lum+=gr*(rumore(P,22,22,22)-.5)*1.3
    if tipo=='zigrino':
        k=1.55; s1=np.sin((u*fw+v*fh)*k*math.pi);s2=np.sin((u*fw-v*fh)*k*math.pi)
        lum*=np.where((np.abs(s1)<.42)|(np.abs(s2)<.42),.66,1.14)
    if tipo=='legno':
        wv=rumore(P,1.5,1.5,.35); g=np.sin((wv*9+P[:,1]*1.5+P[:,0]*1.2)*4)
        fi=rumore(P,16,16,.9)-.5
        lum+=.13*g*np.abs(g)+fi*.28; col*=np.stack([np.ones(n),1+.04*g,1-.03*g],1)
    if tipo in('lama',):
        lz=((Pm-q.c)@q.R[:,2])/max(q.s[2],.2); lum+=.16*np.abs(lz)*np.sign(lz)+gr*(rumore(P,1.2,1.2,1.2)-.5)*1.5
    if tipo=='cuoio':
        k=np.abs(((Pm@np.array([.35,1,.35]))*1.25)%1-.5); lum*=np.where(k>.42,.55,1+.18*(.42-k))
    if tipo=='corda':
        k=((Pm@np.array([.55,1,.55]))*3)%1; lum*=.72+.5*np.sin(k*math.pi)
    if tipo=='seta':
        L=v*fh if fh>=fw else u*fw; W=(u if fh>=fw else v)
        t=(L/1.0)%1; dm=np.abs(W-.5)*2+np.abs(t-.5)*2
        col=np.where((dm<.62)[:,None],np.array([214,206,186.])*(.85+.15*hi[:,None]),col); lum*=np.where(np.abs(dm-.72)<.10,.55,1.05)
    if tipo=='stoffa': lum+=.10*np.sign(np.sin(u*fw*16)*np.sin(v*fh*16))
    if tipo=='mimetica':
        k=rumore(P,.9,.9,.9)+.35*(rumore(P,2.3,2.3,2.3)-.5)
        pal=np.array([[62,58,38],[84,88,62],[112,110,80],[48,56,40.]]); idx=np.digitize(k,[.33,.52,.68]); col=pal[idx]
        lum=1+.08*np.sign(np.sin(u*fw*14)*np.sin(v*fh*14))+.1*hi
    if tipo=='lente':
        k=np.clip(1.25-np.hypot(u-.35,v-.3)*1.5,.25,1.4); lum=k; col=col+np.clip((.16-np.hypot(u-.3,v-.25))*900,0,120)[:,None]
    # luce finta
    nl=N@LUCE; lum*=.82+(.15 if tipo!='lama' else .03)*N[:,1]+.12*np.abs(N[:,0])
    lum+=luc*.42*np.clip(nl,0,1)**6
    # occlusione
    lum*=.42+.60*np.clip(ao*1.15,0,1)**.8
    # bordi consumati
    if q.bordo and bd>0:
        du=np.minimum(u,1-u)*w; dv=np.minimum(v,1-v)*h
        e=np.zeros(n)
        if w>3: e=np.maximum(e,(du<1))
        if h>3: e=np.maximum(e,(dv<1))
        us=rumore(P,2.7,2.7,2.7)
        e=e*np.clip(.35+1.3*(us-.35),0.1,1)*np.clip(ao*1.4-.2,0,1)
        lum+=e*bd*.55
        if tipo=='metallo': 
            gx=((us>.80)&(hi>.12)).astype(float); lum+=gx*bd*.16
    out=col*lum[:,None]
    if luc>.3: out+=np.clip(nl,0,1)[:,None]**8*luc*26
    return np.clip(out,0,255),a

def impacchetta(rett,W):
    """scaffali"""
    ordi=sorted(range(len(rett)),key=lambda i:(-rett[i][1],-rett[i][0])); x=y=hr=0; pos=[None]*len(rett)
    for i in ordi:
        w,h=rett[i]
        if w>W: return None,1e9
        if x+w>W: x=0;y+=hr;hr=0
        pos[i]=(x,y);x+=w;hr=max(hr,h)
    return pos,y+hr
def cuoci(m,dens=10,maxW=512):
    ASSE[0]='y' if m.info.get('classe')=='mischia' else 'z'
    C=np.array([q.c for q in m.cubi]);S=np.array([q.s/2 for q in m.cubi]);R=np.array([q.R for q in m.cubi])
    ossi=sorted({q.bone for q in m.cubi}); 
    # mani, fiamma, ottica non proiettano ombra sull'arma
    spec=lambda b:b.startswith('mano') or b in('fiamma','ottica','punto')
    bid=np.array([ossi.index(q.bone) for q in m.cubi])
    grp=np.array([1 if spec(q.bone) else 0 for q in m.cubi])
    def campioni(d):
        L=[]
        for i,q in enumerate(m.cubi):
            for f in q.facce:
                n,u,v=[np.array(k,float) for k in FACCE[f]]
                fw,fh=abs(u@q.s),abs(v@q.s)
                dd=d if q.mat!='reticolo' else 256/fw
                if q.mat in('guanto','manica','guanto_nocca'): dd=min(d,6)
                if q.mat=='nero': w=h=2
                else: w,h=max(1,round(fw*dd)),max(1,round(fh*dd))
                if q.mat!='reticolo': w,h=min(w,400),min(h,400)
                L.append([i,f,w,h,n,u,v])
        return L
    # facce nascoste: prova a densita' fissa
    def occ(L,raggi):
        Ps=[];Ns=[];ow=[];sl=[];k=0
        for i,f,w,h,n,u,v in L:
            q=m.cubi[i]; U,V=np.meshgrid((np.arange(w)+.5)/w-.5,(np.arange(h)+.5)/h-.5)
            p=(n*q.s/2)[None]+U.ravel()[:,None]*(u*q.s)[None]*1+V.ravel()[:,None]*(v*q.s)[None]
            Ps.append(p@q.R.T+q.c); Ns.append(np.tile(q.R@n,(w*h,1))); ow.append(np.full(w*h,i)); sl.append((k,k+w*h)); k+=w*h
        P=np.concatenate(Ps);N=np.concatenate(Ns);ow=np.concatenate(ow); ao=np.ones(len(P));na=np.zeros(len(P),bool)
        for g in (0,1):
            km=np.where(grp==g)[0]
            if len(km)==0: continue
            mp=-np.ones(len(grp),int); mp[km]=np.arange(len(km)); s=grp[ow]==g
            if not s.any(): continue
            a,b=occlusione(P[s],N[s],C[km],S[km],R[km],bid[km],mp[ow[s]],raggi,4.0); ao[s]=a;na[s]=b
        return P,N,ao,na,sl
    L=campioni(5); _,_,_,na,sl=occ(L,RAGGI[:1])
    viva={(l[0],l[1]) for l,(a,b) in zip(L,sl) if not na[a:b].all()}
    for i,q in enumerate(m.cubi): q.facce=[f for f in q.facce if (i,f) in viva]
    m.cubi=[q for q in m.cubi if q.facce]
    C=np.array([q.c for q in m.cubi]);S=np.array([q.s/2 for q in m.cubi]);R=np.array([q.R for q in m.cubi])
    bid=np.array([ossi.index(q.bone) for q in m.cubi]);grp=np.array([1 if spec(q.bone) else 0 for q in m.cubi])
    d=dens
    while True:
        L=campioni(d); r=[(l[2]+2,l[3]+2) for l in L]; best=None
        for W in (256,512):
            if W>maxW: continue
            pos,H=impacchetta(r,W)
            if H<=W: best=(W,pos);break
        if best: break
        d*=.94
    W,pos=best
    P,N,ao,na,sl=occ(L,RAGGI)
    tex=np.zeros((W,W,4),np.uint8)
    for l,(x,y),(a0,a1) in zip(L,pos,sl):
        i,f,w,h,n,u,v=l; q=m.cubi[i]
        col,al=dipingi(q,f,w,h,ao[a0:a1],P[a0:a1],N[a0:a1],na[a0:a1])
        t=np.concatenate([col,al[:,None]],1).reshape(h,w,4).round().astype(np.uint8)
        t[t[...,3]==0]=0
        tex[y:y+h+2,x:x+w+2]=np.pad(t,((1,1),(1,1),(0,0)),'edge')
        q.uv[f]=(x+1,y+1,w,h)
    m.tex=tex; m.W=W; m.dens=d
    return m
r4=lambda x:(lambda y:0.0 if y==0 else y)(round(float(x),4))
ALT=24.0
def esporta_geo(m,ident):
    ossi=[]
    ossi.append({"name":"radice","binding":"q.item_slot_to_bone_name(c.item_slot)","pivot":[0,ALT,0]})
    ossi.append({"name":"rinculo","parent":"radice","pivot":[0,ALT,0]})
    presenti=[]
    for q in m.cubi:
        if q.bone not in presenti: presenti.append(q.bone)
    for b in presenti:
        if b in('radice','arma','rinculo'): raise ValueError
        p=m.pivot.get(b,(0,0,0))
        o={"name":b,"parent":m.genitore.get(b,'radice' if b=='ottica' else 'rinculo'),"pivot":[r4(-p[0]),r4(p[1]+ALT),r4(p[2])],"cubes":[]}
        for q in m.cubi:
            if q.bone!=b: continue
            rx,ry,rz=deuler(q.R); c=q.c; s=q.s
            e={"origin":[r4(-(c[0]+s[0]/2)),r4(c[1]-s[1]/2+ALT),r4(c[2]-s[2]/2)],"size":[r4(k) for k in s]}
            if max(abs(rx),abs(ry),abs(rz))>1e-4:
                e["pivot"]=[r4(-c[0]),r4(c[1]+ALT),r4(c[2])]; e["rotation"]=[r4(-rx),r4(-ry),r4(rz)]
            uv={}
            for f,(x,y,w,h) in q.uv.items():
                uv[f]={"uv":[x+w,y+h],"uv_size":[-w,-h]} if f in('up','down') else {"uv":[x,y],"uv_size":[w,h]}
            e["uv"]=uv; o["cubes"].append(e)
        ossi.append(o)
    return {"format_version":"1.16.0","minecraft:geometry":[{"description":{"identifier":ident,"texture_width":m.W,"texture_height":m.W,
        "visible_bounds_width":6,"visible_bounds_height":6,"visible_bounds_offset":[0,1.5,0]},"bones":ossi}]}

# ---------------------------------------------------------------- resa
@njit(cache=True)
def _tri(img,zb,tex,V,UV,lum):
    H,W=zb.shape; TH,TW=tex.shape[:2]
    for t in range(V.shape[0]):
        x0,y0,w0=V[t,0];x1,y1,w1=V[t,1];x2,y2,w2=V[t,2]
        A=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(A)<1e-9: continue
        a=max(0,int(min(x0,x1,x2)));b=min(W-1,int(max(x0,x1,x2))+1);c=max(0,int(min(y0,y1,y2)));d=min(H-1,int(max(y0,y1,y2))+1)
        for y in range(c,d+1):
            for x in range(a,b+1):
                px=x+.5;py=y+.5
                l1=((px-x0)*(y2-y0)-(x2-x0)*(py-y0))/A;l2=((x1-x0)*(py-y0)-(px-x0)*(y1-y0))/A;l0=1-l1-l2
                if l0<0 or l1<0 or l2<0: continue
                iw=l0*w0+l1*w1+l2*w2
                if iw<=zb[y,x]: continue
                u=(l0*w0*UV[t,0,0]+l1*w1*UV[t,1,0]+l2*w2*UV[t,2,0])/iw;v=(l0*w0*UV[t,0,1]+l1*w1*UV[t,1,1]+l2*w2*UV[t,2,1])/iw
                iu=min(TW-1,max(0,int(u)));iv=min(TH-1,max(0,int(v)))
                al=tex[iv,iu,3]
                if al<13: continue
                zb[y,x]=iw; L=lum[t] if al>40 else 1.0
                for k in range(3): img[y,x,k]=min(255,tex[iv,iu,k]*L)
                img[y,x,3]=255
class Tela:
    def __init__(s,W,H,ss=2): s.W,s.H,s.ss=W,H,ss; s.img=np.zeros((H*ss,W*ss,4),np.float32); s.zb=np.zeros((H*ss,W*ss))
    def disegna(s,m,vista,fov=None,orto=None,ossi=None,salta=()):
        """vista: 4x4 modello->camera (x destra, y su, -z avanti). ossi: dict bone->4x4 in spazio modello"""
        Vs=[];UVs=[];L=[]
        for q in m.cubi:
            if q.bone in salta: continue
            B=vista@(ossi.get(q.bone,np.eye(4)) if ossi else np.eye(4))
            for f,(x,y,w,h) in q.uv.items():
                n,u,v=[np.array(k,float) for k in FACCE[f]]
                P=np.array([(n+a*u+b*v)*q.s/2 for a,b in((-1,-1),(1,-1),(1,1),(-1,1))])@q.R.T+q.c
                P=P@B[:3,:3].T+B[:3,3]; T=np.array([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],float)
                nn=B[:3,:3]@(q.R@n); nl=np.linalg.norm(nn)
                if nl<1e-9: continue
                nn/=nl; l=.62+.30*max(0,nn[1])+.12*abs(nn[0])+.18*max(0,nn[2])
                for t in((0,1,2),(0,2,3)): Vs.append(P[list(t)]);UVs.append(T[list(t)]);L.append(min(l,1.05))
        if not Vs:return
        V=np.array(Vs);UV=np.array(UVs);L=np.array(L); W,H=s.W*s.ss,s.H*s.ss
        if fov:
            ok=(V[:,:,2]<-.3).all(1); V,UV,L=V[ok],UV[ok],L[ok]
            f=H/2/math.tan(fov*D/2); iw=-1/V[:,:,2]; O=np.stack([W/2+V[:,:,0]*f*iw,H/2-V[:,:,1]*f*iw,iw],2)
        else:
            k=orto*s.ss; O=np.stack([W/2+V[:,:,0]*k,H/2-V[:,:,1]*k,1+(V[:,:,2]+500)/1e3],2)
        _tri(s.img,s.zb,m.tex,O,UV,L)
    def fine(s,bg=None):
        a=cv2.resize(s.img/255,(s.W,s.H),interpolation=cv2.INTER_AREA)
        if bg is None:
            al=a[...,3:]; rgb=np.where(al>0,a[...,:3]/np.maximum(al,1e-6),0); return (np.concatenate([rgb,al],2)*255).clip(0,255).astype(np.uint8)
        return ((a[...,:3]+(1-a[...,3:])*np.array(bg)/255)*255).clip(0,255).astype(np.uint8)
