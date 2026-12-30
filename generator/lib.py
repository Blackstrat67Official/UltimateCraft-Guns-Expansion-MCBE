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
    __slots__='c s R bone mat facce bordo uv lum dec lungo gr'.split()   # gr: pezzo dell'arma a cui appartiene (parti_arma.py)
    def __init__(s): s.gr=None; s.dec=None; s.lum=0; s.lungo=None
class Modello:
    def __init__(m,nome):
        m.nome=nome; m.cubi=[]; m.T=np.eye(4); m.bone='corpo'; m.pivot={}; m.genitore={}; m.info={}; m.gr=None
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
        q.bone=m.bone; q.mat=mat; q.facce=facce or list(FACCE); q.bordo=bordo; q.uv={}; q.lum=0; q.gr=m.gr
        m.cubi.append(q); return q
    def bb(m,a,z,mat,**k):
        a=np.array(a,float); z=np.array(z,float)
        return m.b((a+z)/2,np.abs(z-a),mat,**k)
    def cil(m,c,d,l,mat,asse='z',n=8,bordo=False,tappi=True):
        """cilindro: centro, diametro, lunghezza"""
        n=12 if n==8 and d>=.9 else 16 if n==12 and d>=1.15 else n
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
            m.b(c,(lw,l+.12*pr*abs(math.sin(piega*D))*2+.02,pr),mat,(a,0,0)).lungo=1
            out.append((c.copy(),a)); p=p+d*l; a+=piega
        return p,a,out

PIATTI={'nero','lente','lente_rossa','reticolo','fiamma','punto_rosso','filo'}
def smussa(m,cmax=.17,minimo=.42):
    """smussa a 45 gradi gli spigoli lunghi delle parti piene: due scatole incrociate piu' quattro strisce"""
    out=[]
    for q in m.cubi:
        s=q.s; k=int(np.argmax(s)) if q.lungo is None else q.lungo; a,b=[i for i in range(3) if i!=k]; mn=min(s[a],s[b])
        if not q.bordo or len(q.facce)<6 or q.mat in PIATTI or mn<minimo or q.bone in('ottica','fiamma','punto'): out.append(q); continue
        c=min(cmax,.17*mn); nome={0:('west','east'),1:('down','up'),2:('north','south')}
        def nuovo(sz,facce,R=None,c0=None,bordo=True):
            n=Cubo(); n.s=np.maximum(np.array(sz,float),.02); n.R=q.R if R is None else R; n.c=q.c.copy() if c0 is None else c0; n.bone=q.bone; n.mat=q.mat; n.facce=list(facce); n.bordo=bordo; n.uv={}; n.lum=0; n.gr=q.gr; out.append(n)
        sa=s.copy(); sa[a]-=2*c; nuovo(sa,nome[b]+nome[k])
        sb=s.copy(); sb[b]-=2*c; sb[k]-=.008; nuovo(sb,nome[a]+nome[k])
        ax=np.eye(3)[k]
        for da in(1,-1):
            for db in(1,-1):
                p=np.zeros(3); p[a]=da*(s[a]/2-c); p[b]=db*(s[b]/2-c); n_=np.zeros(3); n_[a]=da; n_[b]=db; n_/=math.sqrt(2)
                # asse locale y verso l'esterno, z (o x) lungo il pezzo
                y=n_; z=ax; x=np.cross(y,z); L=np.stack([x,y,z],1); nuovo((c*math.sqrt(2),c*math.sqrt(2),s[k]-.014),['up'],q.R@L,q.c+q.R@p,False); out[-1].lum=1
    m.cubi=out; return m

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
def occlusione(P,N,ini,fin,own,C,S,R,bid,raggi,dist):
    """un gruppo di texel per faccia; per ogni faccia si considerano solo i pezzi vicini"""
    F=ini.shape[0]; n=P.shape[0]; ao=np.ones(n); nas=np.zeros(n,np.bool_); K=C.shape[0]
    for f in prange(F):
        a0,a1=ini[f],fin[f]; k0=own[f]
        cx=0.;cy=0.;cz=0.
        for i in range(a0,a1): cx+=P[i,0];cy+=P[i,1];cz+=P[i,2]
        m=a1-a0;cx/=m;cy/=m;cz/=m; r=0.
        for i in range(a0,a1):
            d=(P[i,0]-cx)**2+(P[i,1]-cy)**2+(P[i,2]-cz)**2
            if d>r:r=d
        r=math.sqrt(r); nx,ny,nz=N[a0]
        cand=np.empty(K,np.int64);nc=0
        for k in range(K):
            if k==k0: continue
            bs=math.sqrt(S[k,0]**2+S[k,1]**2+S[k,2]**2); dx=C[k,0]-cx;dy=C[k,1]-cy;dz=C[k,2]-cz
            if math.sqrt(dx*dx+dy*dy+dz*dz)>r+dist+bs: continue
            if dx*nx+dy*ny+dz*nz<-bs-.05-.0*r: continue
            cand[nc]=k;nc+=1
        if abs(ny)<.9: tx,ty,tz=nz,0.,-nx
        else: tx,ty,tz=1.,0.,0.
        l=math.sqrt(tx*tx+ty*ty+tz*tz);tx/=l;ty/=l;tz/=l
        bx=ny*tz-nz*ty;by=nz*tx-nx*tz;bz=nx*ty-ny*tx
        for i in range(a0,a1):
            px=P[i,0]+nx*.012;py=P[i,1]+ny*.012;pz=P[i,2]+nz*.012
            for q in range(nc):
                k=cand[q]
                if bid[k]!=bid[k0]: continue
                dx=px-C[k,0];dy=py-C[k,1];dz=pz-C[k,2]
                if abs(dx*R[k,0,0]+dy*R[k,1,0]+dz*R[k,2,0])<S[k,0] and abs(dx*R[k,0,1]+dy*R[k,1,1]+dz*R[k,2,1])<S[k,1] and abs(dx*R[k,0,2]+dy*R[k,1,2]+dz*R[k,2,2])<S[k,2]:
                    nas[i]=True;break
            if nas[i]: ao[i]=0;continue
            tot=0.
            for rr in range(raggi.shape[0]):
                a,b,c=raggi[rr]; dx=tx*a+bx*b+nx*c;dy=ty*a+by*b+ny*c;dz=tz*a+bz*b+nz*c; best=dist
                for q in range(nc):
                    k=cand[q]; ox=px-C[k,0];oy=py-C[k,1];oz=pz-C[k,2]
                    bs=S[k,0]*S[k,0]+S[k,1]*S[k,1]+S[k,2]*S[k,2]; pr=ox*dx+oy*dy+oz*dz
                    if ox*ox+oy*oy+oz*oz-pr*pr>bs: continue
                    t0=0.;t1=best;ok=True
                    for ax in range(3):
                        o=ox*R[k,0,ax]+oy*R[k,1,ax]+oz*R[k,2,ax]; d=dx*R[k,0,ax]+dy*R[k,1,ax]+dz*R[k,2,ax]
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
def _raggi(n=24):
    o=[]
    for i in range(n):
        u=(i+.5)/n; r=math.sqrt(u*.97); a=i*2.399963
        o.append((r*math.cos(a),r*math.sin(a),math.sqrt(1-r*r)))
    return np.array(o)
RAGGI=_raggi()

# ---------------------------------------------------------------- materiali
# colore, grana, bordo(usura), lucido, tipo
MAT={
 'acciaio':((88,93,102),.12,.75,.55,'metallo'),
 'acciaio_nero':((66,70,78),.12,.80,.50,'metallo'),
 'acciaio_medio':((92,96,103),.10,.45,.6,'metallo'),
 'acciaio_chiaro':((156,160,166),.08,.35,.7,'metallo'),
 'cromo':((192,197,204),.05,.25,.9,'metallo'),
 'ottone':((190,146,62),.08,.35,.8,'metallo'),
 'rame':((176,98,58),.08,.35,.7,'metallo'),
 'bronzo':((133,98,54),.12,.4,.6,'metallo'),
 'polimero':((52,53,55),.11,.42,.22,'polimero'),
 'polimero_grigio':((74,77,82),.09,.22,.18,'polimero'),
 'polimero_sabbia':((166,142,104),.08,.20,.16,'polimero'),
 'polimero_verde':((78,86,58),.10,.20,.14,'polimero'),
 'zigrino':((44,45,47),.10,.2,.12,'zigrino'),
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
 'lama_katana':((182,188,196),.05,.4,.8,'lama'),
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
CHIARO=[1.0]; SETA=[(206,198,178)]   # incisioni e rombi dell'impugnatura: cambiano con i rivestimenti
LUCE=np.array([.35,.86,-.36]); LUCE/=np.linalg.norm(LUCE)
ASSE=['z']; MOTIVO=[None]   # rivestimenti con disegno: (materiali, funzione posizione -> colore)
def dipingi(q,f,w,h,ao,P,N,nas):
    Pm=P; P=P[:,[0,2,1]] if ASSE[0]=='y' else P[:,{0:[1,2,0],1:[0,2,1],2:[0,1,2]}[int(np.argmax(q.s))]]*(np.array([.45,.45,.8]) if q.mat.startswith('legno') else 1) if ASSE[0]=='lungo' else P
    base,gr,bd,luc,tipo=MAT[q.mat]; mot=MOTIVO[0] if MOTIVO[0] and q.mat in MOTIVO[0][0] else None; c=np.array((100,100,100) if mot else base,float); n=w*h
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
    hi=rumore(P,17,17,17)-.5; md=rumore(P,5.3,5.3,5.3)-.5; lo=rumore(P,1.1,1.1,1.1)-.5
    lum=1+gr*(hi*.45+md*.5+lo*1.1)
    nl0=N[:,1]; lato=1-np.abs(nl0)                       # 1 sulle facce verticali
    if tipo=='metallo':
        lum+=gr*(rumore(P,30,30,1.3)-.5)*.9              # satinatura lungo la canna
        gf=np.sin((v if abs(vv[1])>.5 else u)*math.pi)    # riflesso morbido a mezza altezza
        lum+=(luc*lato*(.16*gf-.07) if q.bordo else 0)
        gx=np.abs(rumore(P,2.1,7.5,.55)-.5); lum+=(gx<.006)*bd*.28*(hi>-.15)          # graffi
        mac=rumore(P,1.7,1.7,1.7); lum-=np.clip(mac-.72,0,1)*gr*2.2                    # brunitura irregolare
    if tipo=='polimero': lum+=gr*(rumore(P,46,46,46)-.5)*1.25+luc*lato*.10*np.sin(v*math.pi)
    if tipo=='zigrino':
        k=2.15; s1=np.abs(((u*fw+v*fh)*k)%1-.5); s2=np.abs(((u*fw-v*fh)*k)%1-.5); d_=np.minimum(s1,s2)
        lum*=np.where(d_<.12,.56,.92+.75*(d_-.12))
        cr=np.minimum(np.minimum(u,1-u)*fw,np.minimum(v,1-v)*fh); lum=np.where((cr>.05)&(cr<.11),.6,np.where(cr<=.05,1.02,lum))
    if tipo=='legno':
        wv=rumore(P,.9,.9,.16); wv2=rumore(P,2.6,2.6,.4); g=np.sin((wv*7+wv2*1.6+P[:,1]*.9+P[:,0]*.8)*5.2)
        po=rumore(P,34,34,1.6); lum+=.10*g+.07*np.sign(g)*np.abs(g)**3+(rumore(P,22,22,.7)-.5)*.20-(po>.80)*.20
        lum+=luc*lato*(.18*np.sin(v*math.pi)-.06); col=col*np.stack([np.ones(n),1+.05*g,1-.05*g],1)
    if tipo in('lama',):
        lz=((Pm-q.c)@q.R[:,2])/max(q.s[2],.2); lum+=.13*lz+gr*(rumore(P,1.2,1.2,1.2)-.5)*1.2+gr*(rumore(P,40,2,40)-.5)*.8
        if q.mat=='lama_katana':
            on=-.12+.07*np.sin(Pm[:,1]*3.1)+.05*np.sin(Pm[:,1]*7.3+1)+.05*(rumore(Pm,3,3,3)-.5); lum=np.where(lz<on,lum*1.16+.03,lum*.90); lum=np.where(np.abs(lz-on)<.03,lum*1.07,lum)
    if tipo=='cuoio':
        k=np.abs(((Pm@np.array([.35,1,.35]))*1.25)%1-.5); lum*=np.where(k>.44,.50 if ASSE[0]!='lungo' else .84,1+.22*(.44-k)); lum+=(rumore(P,13,13,13)-.5)*.16
    if tipo=='corda':
        k=((Pm@np.array([.55,1,.55]))*3)%1; lum*=.66+.52*np.sin(k*math.pi); lum+=(rumore(P,24,24,24)-.5)*.2
    if tipo=='seta':
        L_=v*fh if fh>=fw else u*fw; W_=(u if fh>=fw else v)
        t=(L_/1.0)%1; dm=np.abs(W_-.5)*2+np.abs(t-.5)*2
        col=np.where((dm<.58)[:,None],np.array(SETA[0],float)*(.86+.25*rumore(P,14,14,14)[:,None]),col); lum*=np.where(np.abs(dm-.68)<.09,.5,np.where(dm>.77,.86+.28*(((L_*7+W_*3)%1)>.5),1.02))
    if tipo=='stoffa': lum+=.10*np.sign(np.sin(u*fw*16)*np.sin(v*fh*16)) if ASSE[0]!='lungo' else .20*(rumore(Pm,7,7,7)-.5)+.05*np.sign(np.sin(v*fh*4.2))
    if tipo=='mimetica':
        k=rumore(P,.9,.9,.9)+.35*(rumore(P,2.3,2.3,2.3)-.5)
        pal=np.array([[62,58,38],[84,88,62],[112,110,80],[48,56,40.]]); idx=np.digitize(k,[.33,.52,.68]); col=pal[idx]; lum=1+.1*hi
    if tipo=='lente':
        k=np.clip(1.25-np.hypot(u-.35,v-.3)*1.5,.25,1.4); lum=k; col=col+np.clip((.16-np.hypot(u-.3,v-.25))*900,0,120)[:,None]
    # luce finta
    nl=N@LUCE; lum*=.82+(.15 if tipo!='lama' else .03)*N[:,1]+.12*np.abs(N[:,0])
    lum+=luc*.42*np.clip(nl,0,1)**6
    # occlusione
    lum*=.42+.60*np.clip(ao*1.15,0,1)**.8
    # bordi: filo chiaro in alto, scuro in basso, usura irregolare; gli smussi prendono luce
    us=rumore(P,2.7,2.7,2.7)
    if q.lum==1: lum*=1.05+bd*(.10+.34*np.clip(us-.42,0,1)*2)*np.clip(ao*1.3-.1,0,1)
    if q.bordo and bd>0:
        e=np.zeros(n)
        if w>5: e=np.maximum(e,np.minimum(u,1-u)*w<1)
        if h>5: e=np.maximum(e,v*h<1); lum*=np.where((1-v)*h<1,.86,1)
        lum+=e*bd*.30*np.clip(.3+1.5*(us-.35),.1,1)*np.clip(ao*1.4-.2,0,1)
    if tipo in('metallo','polimero','legno'): lum-=np.clip(.62-ao,0,1)*.35*(.6+.8*md)      # sporco negli angoli
    if q.dec: lum,col=q.dec(f,w,h,lum,col)
    if mot: col=col/100*(mot[1][q.mat] if isinstance(mot[1],dict) else mot[1])(Pm)
    out=col*lum[:,None]
    if luc>.3: out+=np.clip(nl,0,1)[:,None]**8*luc*26
    return np.clip(out,0,255),a

def _testo(t):
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.load_default_imagefont(); b=f.getbbox(t); im=Image.new('L',(b[2]+2,b[3]+2)); ImageDraw.Draw(im).text((0,0),t,font=f,fill=255); a=np.array(im)>120
    r=np.where(a.any(1))[0]; c=np.where(a.any(0))[0]; return a[r[0]:r[-1]+1,c[0]:c[-1]+1]
def marchi(m,L,ao,na,sl,d):
    """cerca su ogni fianco la zona libera piu' larga e ci incide le scritte (m.info['marchi']={'west':[righe],'east':[righe]})"""
    out={}; fatti=set()
    for lato,righe in [(l,r) for l,r in m.info['marchi'].items()]+[(l,r[1:] if l=='west' else r[:1]) for l,r in m.info['marchi'].items()]+[(l,[r]) for l,r in m.info.get('marchi_corti',{}).items()]:
        if lato in fatti or not righe: continue
        ms=[_testo(r) for r in righe]; tw=max(x.shape[1] for x in ms); th=sum(x.shape[0] for x in ms)+2*(len(ms)-1); T=np.zeros((th,tw),bool); y=0
        for x in ms: T[y:y+x.shape[0],:x.shape[1]]=x; y+=x.shape[0]+2
        best=None
        for scala in(2,1):
            K=np.kron(T,np.ones((scala,scala),bool)); H_,W_=K.shape
            for (i,f,w,h,n,u,v),(a0,a1) in zip(L,sl):
                q=m.cubi[i]; nn=q.R@n
                if q.bone not in('corpo','carrello','canne','tamburo') or nn[0]*(1 if lato=='east' else -1)<.999 or q.mat in PIATTI or (m.info.get('marchi_lisci') and MOTIVO[0] and q.mat in MOTIVO[0][0]) or MAT[q.mat][4] not in('metallo','polimero') or w<W_+4 or h<H_+2 or H_>max(9,d*1.05): continue
                A=ao[a0:a1].reshape(h,w).astype(np.float32); B=(na[a0:a1].reshape(h,w)|(A<.36)).astype(np.float32); k=(W_+2,H_)
                bm=cv2.boxFilter(B,-1,k,normalize=False,anchor=(0,0),borderType=cv2.BORDER_CONSTANT)[:h-H_+1,:w-W_-1]
                if bm.size==0 or bm.min()>.5: continue
                am=cv2.boxFilter(A,-1,k,anchor=(0,0))[:h-H_+1,:w-W_-1]; pt=np.where(bm<.5,am,-1); yy,xx=np.unravel_index(pt.argmax(),pt.shape); val=pt[yy,xx]+min(1,w*h/9000)*.4+scala*.3
                if best is None or val>best[0]: best=(val,(i,f),yy,xx+1,K)
            if best: break
        if best:
            fatti.add(lato); _,k,yy,xx,K=best
            def incidi(col,w,h,yy=yy,xx=xx,K=K):
                c=col.reshape(h,w,3).copy(); H_,W_=K.shape; z=c[yy:yy+H_,xx:xx+W_]; chiaro=c.mean()<95; z[K]=z[K]*(1.0 if chiaro else .42)+(np.array([118,120,122])*CHIARO[0] if chiaro else 0)
                o=np.zeros_like(K); o[1:]=K[:-1]&~K[1:]; z[o]=z[o]*(.6 if chiaro else 1.25); return np.clip(c,0,255).reshape(-1,3)
            out[k]=incidi
    if len(fatti)<2: print('   marchio senza posto',m.nome,{'east','west'}-fatti)
    return out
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
    ASSE[0]={'mischia':'y','banco':'lungo'}.get(m.info.get('classe'),'z')
    C=np.array([q.c for q in m.cubi]);S=np.array([q.s/2 for q in m.cubi]);R=np.array([q.R for q in m.cubi])
    ossi=sorted({q.bone for q in m.cubi}); 
    # mani, fiamma, ottica non proiettano ombra sull'arma
    spec=lambda b:b.startswith('mano') or b in('fiamma','ottica','punto','freccia')
    bid=np.array([ossi.index(q.bone) for q in m.cubi])
    grp=np.array([1 if spec(q.bone) else 0 for q in m.cubi])
    def campioni(d):
        L=[]
        for i,q in enumerate(m.cubi):
            for f in q.facce:
                n,u,v=[np.array(k,float) for k in FACCE[f]]
                fw,fh=abs(u@q.s),abs(v@q.s)
                dd=d if q.mat!='reticolo' else 208/fw
                if q.mat in('guanto','manica','guanto_nocca'): dd=min(d,6)
                if q.mat=='nero': w=h=2
                else: w,h=max(1,round(fw*dd)),max(1,round(fh*dd))
                if q.mat!='reticolo': w,h=min(w,500),min(h,500)
                L.append([i,f,w,h,n,u,v])
        return L
    # facce nascoste: prova a densita' fissa
    def occ(L,raggi):
        Ps=[];Ns=[];ow=[];sl=[];k=0
        for i,f,w,h,n,u,v in L:
            q=m.cubi[i]; U,V=np.meshgrid((np.arange(w)+.5)/w-.5,(np.arange(h)+.5)/h-.5)
            p=(n*q.s/2)[None]+U.ravel()[:,None]*(u*q.s)[None]*1+V.ravel()[:,None]*(v*q.s)[None]
            Ps.append(p@q.R.T+q.c); Ns.append(np.tile(q.R@n,(w*h,1))); ow.append(np.full(w*h,i)); sl.append((k,k+w*h)); k+=w*h
        P=np.concatenate(Ps);N=np.concatenate(Ns); ao=np.ones(len(P));na=np.zeros(len(P),bool); lo=np.array([l[0] for l in L]); ini=np.array([x[0] for x in sl]);fin=np.array([x[1] for x in sl])
        for g in (0,1):
            km=np.where(grp==g)[0]; fs=np.where(grp[lo]==g)[0]
            if len(km)==0 or len(fs)==0: continue
            mp=-np.ones(len(grp),int); mp[km]=np.arange(len(km))
            A,B=occlusione(P,N,ini[fs],fin[fs],mp[lo[fs]],C[km],S[km],R[km],bid[km],raggi,4.0)
            for f in fs: x,y=sl[f]; ao[x:y]=A[x:y]; na[x:y]=B[x:y]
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
        for W in (((128,) if d>2 else (256,)) if maxW<256 else (256,512)):   # 128: solo gli oggetti in mano
            if W>maxW and maxW>=256: continue
            pos,H=impacchetta(r,W)
            if H<=W: best=(W,pos);break
        if best: break
        d*=.955
    W,pos=best
    P,N,ao,na,sl=occ(L,RAGGI)
    ao=np.where(na,.88,ao)
    segni=marchi(m,L,ao,na,sl,d) if m.info.get('marchi') else {}
    asse=ASSE[0]
    def pittura():   # si puo' richiamare dopo aver cambiato MAT: stesse misure e stesse UV, altri colori (rivestimenti)
        ASSE[0]=asse; tex=np.zeros((W,W,4),np.uint8)
        for l,(x,y),(a0,a1) in zip(L,pos,sl):
            i,f,w,h,n,u,v=l; q=m.cubi[i]
            col,al=dipingi(q,f,w,h,ao[a0:a1],P[a0:a1],N[a0:a1],na[a0:a1])
            if (i,f) in segni: col=segni[(i,f)](col,w,h)
            t=np.concatenate([col,al[:,None]],1).reshape(h,w,4).round().astype(np.uint8)
            t[t[...,3]==0]=0
            tex[y:y+h+2,x:x+w+2]=np.pad(t,((1,1),(1,1),(0,0)),'edge')
            q.uv[f]=(x+1,y+1,w,h)
        return tex
    m.pittura=pittura; tex=pittura()
    m.tex=tex; m.W=W; m.dens=d
    return m
r4=lambda x:(lambda y:0.0 if y==0 else y)(round(float(x),4))
ALT=24.0
def esporta_geo(m,ident,aggancio=None):
    ossi=[]
    ossi.append({"name":"radice","binding":aggancio or "q.item_slot_to_bone_name(c.item_slot)","pivot":[0,ALT,0]})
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
