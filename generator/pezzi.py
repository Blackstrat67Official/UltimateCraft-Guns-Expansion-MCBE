from lib import *
def grilletto(m,z=-1.75,y=-.1,mat='acciaio'):
    with m.osso('grilletto',(0,y,z)):
        m.b((0,y-.42,z+.04),(.26,.8,.24),mat,(-10,0,0)); m.b((0,y-.95,z-.09),(.26,.5,.22),mat,(24,0,0))
def guardia(m,z0=-3.5,z1=-.7,y=-.05,h=1.65,w=.5,mat='polimero'):
    m.bb((-w/2,y-h,z0+.25),(w/2,y-h+.22,z1),mat); m.bb((-w/2,y-h+.2,z0),(w/2,y,z0+.24),mat)
    m.b((0,y-h+.17,z0+.17),(w,.24,.42),mat,(45,0,0))
def impugnatura(m,l=3.9,w=1.15,p=1.85,ang=-16,mat='polimero',zig='zigrino',o=(0,0,0),dita=True,base=True):
    """profilo curvo: incavo per la mano in alto, rigonfiamento al palmo, svaso in fondo"""
    with m.tr((ang,0,0),(0,0,0),o):
        ys=[.25,-.12*l,-.30*l,-.52*l,-.76*l,-l]; fr=[-p/2,-p*.47,-p*.42,-p*.46,-p*.44,-p*.52]; re=[p*.44,p*.36,p*.42,p*.54,p*.50,p*.54]
        n=10
        for i in range(n):
            y0=.25-(l+.25)*i/n; y1=.25-(l+.25)*(i+1)/n; ym=(y0+y1)/2; a=np.interp(-ym,[-y for y in ys],fr); b=np.interp(-ym,[-y for y in ys],re); m.b((0,ym,(a+b)/2),(w*.97,(l+.25)/n+.01,b-a-.10),mat,bordo=False)
        for K,s in((fr,-1),(re,1)):
            for i in range(5):
                d=math.hypot(ys[i+1]-ys[i],K[i+1]-K[i]); a_=math.atan2(K[i+1]-K[i],ys[i+1]-ys[i])/D
                m.b((0,(ys[i]+ys[i+1])/2,(K[i]+K[i+1])/2-s*.17),(w,d+.05,.34),mat,(180+a_ if False else -math.atan2(K[i+1]-K[i],ys[i]-ys[i+1])/D,0,0))
        for s in(1,-1): m.b((s*(w/2+.03),-l*.55,p*.035),(.10,l*.66,p*.68),zig)
        if dita:
            for i in range(3): m.b((0,-l*.34-i*l*.19,-p*.485),(w*.62,.13,.16),mat,(0,0,0),bordo=False)
        if base: m.bb((-w/2-.05,-l-.2,-p*.55),(w/2+.05,-l+.05,p*.59),mat)
def rot_grip(ang,o=(0,0,0)):
    return dict(rot=(ang,0,0),sposta=o)
def avambraccio(m,p,dirz,l=16,d=3.1):
    """p=polso, dirz=(rx,ry): orienta l'asse +z del braccio"""
    with m.tr((dirz[0],dirz[1],0),(0,0,0),p):
        m.b((0,0,.9),(2.5,2.4,1.8),'guanto'); m.b((0,0,1.9),(2.75,2.65,.55),'guanto_nocca')
        m.b((0,0,2.1+l/2),(d,d,l),'manica'); m.b((0,0,2.35),(d+.25,d+.25,.7),'manica')
def mano_destra(m,ang=-16,w=1.15,p=1.85,o=(0,0,0),indice=True,braccio=(24,16)):
    with m.osso('mano_d',(0,-2,1)):
        with m.tr((ang,0,0),(0,0,0),o):
            m.b((w/2+.42,-1.65,.25),(.85,3.1,2.3),'guanto'); m.b((.25,-1.45,p/2+.5),(w+1.35,2.8,.85),'guanto')
            for i in range(3):
                y=-1.12-i*.86
                m.b((.05,y,-p/2-.42),(w+1.3,.78,.78),'guanto'); m.b((-w/2-.42,y,-.2),(.74,.76,1.5),'guanto')
                m.b((w/2+.75,y,-p/2-.25),(.34,.6,.7),'guanto_nocca')
            m.b((-w/2-.4,-.42,-.35),(.72,.78,2.5),'guanto',(0,4,0)); m.b((-w/2-.1,-.4,1.0),(1.0,.9,1.1),'guanto')
            if indice:
                m.b((w/2+.3,-.42,-1.35),(.68,.74,1.9),'guanto',(4,8,0)); m.b((.12,-.62,-2.12),(.95,.62,.62),'guanto')
        avambraccio(m,(w/2+.35+o[0],-1.75+o[1],1.75+o[2]),braccio)
def mano_sinistra(m,y,z,w=1.6,braccio=(38,-34),gir=0):
    """sotto l'astina; y = bordo inferiore"""
    with m.osso('mano_s',(0,y-1,z)):
        with m.tr((0,gir,0),(0,0,z)):
            m.b((0,y-.42,z),(w+1.5,.82,3.4),'guanto')
            for i in range(4):
                zz=z-1.32+i*.87
                m.b((w/2+.42,y+.45,zz),(.72,1.75,.78),'guanto'); m.b((w/2+.18,y+1.2,zz),(.9,.55,.74),'guanto',(0,0,18)); m.b((w/2+.72,y-.35,zz),(.36,.62,.6),'guanto_nocca')
            m.b((-w/2-.42,y+.5,z-.5),(.72,1.5,1.05),'guanto',(12,0,0)); m.b((-w/2-.42,y+.2,z+.7),(.78,1.2,1.4),'guanto')
        avambraccio(m,(-w/2+.1,y-.75,z+1.2),braccio)
def mano_sinistra_pistola(m,ang=-16,w=1.15,p=1.85):
    with m.osso('mano_s',(0,-2,1)):
        with m.tr((ang,0,0)):
            m.b((-w/2-1.1,-1.75,.15),(.8,2.9,2.5),'guanto')
            for i in range(3):
                y=-1.35-i*.86; m.b((-.1,y,-p/2-1.12),(w+1.9,.76,.72),'guanto'); m.b((w/2+.95,y,-p/2-.75),(.6,.7,1.0),'guanto')
            m.b((-w/2-1.0,-.5,-1.0),(.7,.76,2.4),'guanto',(0,3,0))
        avambraccio(m,(-w/2-.9,-1.9,1.5),(26,-30))
def fiamma(m,y,z,d=4.2,x=0):
    with m.osso('fiamma',(x,y,z)):
        m.b((x,y,z-.35),(d*.8,d*.8,.02),'fiamma',facce=['south','north'],bordo=False)
        m.b((x,y,z-d*.62),(d*.62,.02,d*1.35),'fiamma',(0,0,45),facce=['up','down'],bordo=False)
        m.b((x,y,z-d*.62),(d*.62,.02,d*1.35),'fiamma',(0,0,-45),facce=['up','down'],bordo=False)
    m.info['bocca']=(x,y,z)
def bocca(m,y,z,d=.42,x=0): m.cil((x,y,z),d,.04,'nero',n=8)
def canna(m,y,z0,z1,d,mat='acciaio',x=0,foro=None):
    """z0 = bocca (avanti)"""
    m.cil((x,y,(z0+z1)/2),d,z1-z0,mat,n=12); bocca(m,y,z0,foro or d*.55,x)
def spegnifiamma(m,y,z,d=.95,l=1.9,mat='acciaio_nero'):
    m.cil((0,y,z-l*.12),d*.86,l*.24,mat,n=8)
    for a in range(0,360,60):
        with m.tr((0,0,a),(0,y,0)): m.b((0,y+d*.38,z-l*.55),(d*.30,d*.2,l*.75),mat)
    m.cil((0,y,z-l*.5),d*.5,l*.7,'nero',n=8,tappi=False); m.cil((0,y,z-l*.95),d,l*.12,mat,n=8); bocca(m,y,z-l*1.01-.01,d*.55); return z-l
def freno(m,y,z,d=1.3,l=2.4,mat='acciaio_nero',w=1.0):
    m.b((0,y,z-l/2),(d*w,d,l),mat)
    for i in range(3):
        zz=z-l*(.24+.26*i); 
        for s in(1,-1): m.b((s*(d*w/2+.005),y,zz),(.02,d*.62,l*.13),'nero',facce=['east' if s>0 else 'west'],bordo=False)
    m.b((0,y+d/2+.05,z-l/2),(d*.4,.12,l*.9),mat); bocca(m,y,z-l-.01,d*.5); return z-l
def silenziatore(m,y,z,d=1.5,l=6.5,mat='acciaio_nero'):
    m.cil((0,y,z-l/2),d,l,mat,n=12); m.cil((0,y,z-.35),d*1.07,.6,mat,n=12); m.cil((0,y,z-l+.3),d*1.05,.5,mat,n=12)
    for i in range(3): m.cil((0,y,z-l*.3-i*.5),d*1.03,.16,'acciaio',n=12)
    bocca(m,y,z-l-.01,d*.36); return z-l
def mirino_ant(m,y0,y,z,mat='acciaio_nero',alette=True,punto=None):
    """tacca anteriore: y0 base, y linea di mira"""
    m.bb((-.42,y0-.05,z-.45),(.42,y0+.25,z+.45),mat); m.bb((-.07,y0+.2,z-.1),(.07,y,z+.1),mat)
    if punto: m.b((0,y-.08,z+.105),(.12,.12,.02),punto,facce=['south'],bordo=False)
    if alette:
        for s in(1,-1): m.bb((s*.34-.06,y0+.2,z-.28),(s*.34+.06,y+.12,z+.28),mat); m.b((s*.34,y+.12,z),(.12,.12,.3),mat)
def mirino_post(m,y0,y,z,mat='acciaio_nero',w=1.0,aperto=True):
    m.bb((-w/2,y0-.05,z-.35),(w/2,y-.42,z+.35),mat)
    if aperto:
        for s in(1,-1): m.bb((s*w*.32-w*.17,y-.45,z-.12),(s*w*.32+w*.17,y+.02,z+.12),mat)
    else:
        m.tubo((0,y,z),1.0,.22,.17,mat,n=8)
        m.bb((-.2,y-.7,z-.15),(.2,y-.42,z+.15),mat)
def di_serie(f):
    def g(m,y0,z,*a,**k):
        m.info['ott']=(y0,z); v=m.bone; m.bone='ott0' if v=='corpo' else v
        try: return f(m,y0,z,*a,**k)
        finally: m.bone=v
    return g
@di_serie
def punto_rosso(m,y0,z,mat='polimero'):
    """ottica a punto rosso aperta; restituisce y di mira"""
    y=y0+1.15
    m.bb((-.62,y0,z-1.3),(.62,y0+.34,z+1.3),mat); m.vite(.62,y0+.17,z-.7,.3); m.vite(.62,y0+.17,z+.7,.3)
    m.bb((-.72,y0+.3,z-1.25),(-.58,y+.72,z-.75),mat); m.bb((.58,y0+.3,z-1.25),(.72,y+.72,z-.75),mat); m.bb((-.72,y+.62,z-1.25),(.72,y+.78,z-.75),mat)
    m.b((.78,y0+.62,z+.1),(.3,.55,.55),mat); m.b((-.66,y0+.45,z),(.12,.5,2.2),mat); m.b((.66,y0+.45,z),(.12,.5,2.2),mat)
    m.b((0,y0+.45,z+.95),(.5,.24,.4),'acciaio_nero')
    with m.osso('punto',(0,y,z-1)): m.b((0,y,z-1.0),(.07,.07,.02),'punto_rosso',bordo=False)
    return y
@di_serie
def olografico(m,y0,z,mat='polimero'):
    y=y0+1.2
    m.bb((-.8,y0,z-1.7),(.8,y0+.62,z+1.5),mat); m.bb((-.86,y0+.1,z-.3),(.86,y0+.5,z+1.2),'polimero_grigio')
    for s in(1,-1): m.bb((s*.76-.09,y0+.5,z-1.6),(s*.76+.09,y+.8,z-1.0),mat); m.b((s*.76,y-.05,z-.55),(.18,.34,1.5),mat,(-32,0,0))
    m.bb((-.86,y+.72,z-1.6),(.86,y+.9,z-1.0),mat)
    for i in range(3): m.b((-.5+.5*i,y0+.4,z+1.52),(.3,.22,.06),'gomma')
    m.vite(.86,y0+.3,z+.9,.4)
    with m.osso('punto',(0,y,z-1)): m.b((0,y,z-1.0),(.07,.07,.02),'punto_rosso',bordo=False); [m.b((.36*math.cos(a*D),y+.36*math.sin(a*D),z-1.0),(.05,.14,.02),'punto_rosso',(0,0,a),bordo=False) for a in range(0,360,45)]
    return y
@di_serie
def cannocchiale(m,y0,z,l=9.5,d=1.15,mat='acciaio_nero',campana=1.75):
    """ottica da precisione, y0=piano di montaggio; restituisce y asse"""
    y=y0+.55+campana/2; 
    m.cil((0,y,z),d,l*.62,mat,n=12)
    m.cil((0,y,z-l*.40),campana,l*.22,mat,n=12); m.cil((0,y,z-l*.27),(campana+d)/2,l*.06,mat,n=12); m.cil((0,y,z-l*.515),campana*1.05,l*.03,mat,n=12)
    m.cil((0,y,z+l*.38),campana*.9,l*.2,mat,n=12); m.cil((0,y,z+l*.27),(campana*.9+d)/2,l*.05,mat,n=12); m.cil((0,y,z+l*.485),campana*.95,l*.03,'gomma',n=12)
    m.cil((0,y,z-l*.532),campana*.84,.03,'lente',n=12); m.cil((0,y,z+l*.502),campana*.72,.03,'lente',n=12)
    m.cil((0,y+d*.5+.3,z-.1),.85,.75,mat,'y',8); m.cil((0,y+d*.5+.72,z-.1),.95,.2,'acciaio','y',8)
    m.cil((d*.5+.3,y,z-.1),.85,.75,mat,'x',8); m.cil((d*.5+.72,y,z-.1),.95,.2,'acciaio','x',8)
    m.cil((-d*.5-.2,y,z-.1),.75,.5,mat,'x',8)
    for zz in(z-l*.2,z+l*.19):
        m.bb((-.5,y0-.02,zz-.35),(.5,y-d*.3,zz+.35),'acciaio'); m.cil((0,y,zz),d+.26,.7,'acciaio',n=12); m.vite(d/2+.12,y-.05,zz,.26)
    ottica(m); return y
def ottica(m): pass   # la vista attraverso la lente sta in ottiche.py, con una texture propria
def caricatore_dritto(m,z,y,l,w=.9,p=1.7,ang=0,mat='acciaio_nero',nerv=3,base='polimero'):
    with m.osso('caricatore',(0,y,z)):
        with m.tr((ang,0,0),(0,y,z)):
            m.bb((-w/2,y-l,z-p/2),(w/2,y+.3,z+p/2),mat); m.bb((-w/2-.08,y-l-.28,z-p/2-.1),(w/2+.08,y-l+.06,z+p/2+.1),base)
            for i in range(nerv):
                zz=z-p*.28+p*.56*(i/(max(1,nerv-1)))
                for s in(1,-1): m.b((s*(w/2+.03),y-l*.52,zz),(.08,l*.78,p*.09),mat)
def caricatore_curvo(m,z,y,n=7,l=.95,w=.95,p=1.9,ang=4,piega=5,mat='acciaio',nerv=True,base=None):
    with m.osso('caricatore',(0,y,z)):
        pf,a,seg=m.arco((0,y+.35,z),ang,[(l,p)]*n,mat,w,piega)
        for c,an in seg[1:]:
            if nerv:
                for s in(1,-1): m.b((s*(w/2+.02),c[1],c[2]-p*.02),(.07,l*1.02,p*.16),mat,(an,0,0),bordo=False); m.b((s*(w/2+.02),*(c[1:]+euler(an,0,0)[1:,1:]@np.array([0,p*.30]))),(.07,l*1.02,p*.10),mat,(an,0,0),bordo=False)
            m.b((0,*(c[1:]+euler(an,0,0)[1:,1:]@np.array([0,p/2+.05]))),(w*.4,l,.12),mat,(an,0,0))
        c,an=seg[-1]; e=euler(an,0,0)@np.array([0,-l/2-.1,0]); m.b(c+e,(w+.16,.26,p+.18),base or mat,(an,0,0))
def nastro(m,pt,lar,sp,mat,filo=0,x=0,lf=.28,matf='filo',spf=None):
    """lama lungo una linea (y,z); filo: -1 lato davanti, +1 dietro, 2 entrambi"""
    pt=[np.array(p,float) for p in pt]; P2=[];L2=[]; n=len(pt)
    for i in range(n-1):
        p0=pt[max(0,i-1)];p1=pt[i];p2=pt[i+1];p3=pt[min(n-1,i+2)]
        a1=math.atan2(*(p2-p0));a2=math.atan2(*(p3-p1)); g=abs((a2-a1+math.pi)%(2*math.pi)-math.pi)/D
        k=max(1,min(6,math.ceil(max(abs(lar[i+1]-lar[i])/.2,g/7))))
        for j in range(k):
            t=j/k; P2.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)); L2.append(lar[i]+(lar[i+1]-lar[i])*t)
    pt=P2+[pt[-1]]; lar=L2+[lar[-1]]
    N_=len(pt)-1
    for i in range(N_):
        d=pt[i+1]-pt[i]; L=np.linalg.norm(d); th=math.atan2(d[1],d[0])/D; c=(pt[i]+pt[i+1])/2; w=(lar[i]+lar[i+1])/2; stretta=min(lar[i],lar[i+1])
        R=euler(th,0,0); m.b((x,c[0],c[1]),(sp,L+.05*w+.02,max(.04,stretta-(.08 if filo else 0))),mat,(th,0,0),bordo=False)
        if not filo: continue
        da=math.atan2((lar[i+1]-lar[i])/2,L)/D
        for s in(-1,1):
            tag=filo==2 or filo==s; b=min(lf if tag else .2,max(.06,w*.45)); a_=th+s*da; Rr=euler(a_,0,0); bordo_=R@np.array([0,0,s*w/2]); dentro=Rr@np.array([0,0,-s*b/2]); o=bordo_+dentro
            m.b((x,c[0]+o[1],c[1]+o[2]),(sp*1.05,L/math.cos(da*D)+.06,b),matf if tag else mat,(a_,0,0),bordo=False)
            if tag: o=bordo_+Rr@np.array([0,0,s*.035]); m.b((x,c[0]+o[1],c[1]+o[2]),(sp*.42,L/math.cos(da*D)+.05,.09),matf,(a_,0,0),bordo=False)
def calcio_telescopico(m,y,z,l=6.5,mat='polimero'):
    m.cil((0,y,z+l*.42),.95,l*.84,'acciaio_nero',n=8); m.cil((0,y,z+.2),1.25,.4,'acciaio',n=8)
    m.bb((-.62,y-.75,z+l*.38),(.62,y+.62,z+l),mat); m.bb((-.5,y-2.0,z+l*.62),(.5,y-.6,z+l),mat); m.b((0,y-1.35,z+l*.52),(.95,.5,3.1),mat,(28,0,0))
    m.bb((-.6,y-3.2,z+l-.55),(.6,y+.72,z+l),mat); m.bb((-.64,y-3.3,z+l-.02),(.64,y+.76,z+l+.32),'gomma')
    for i in range(6): m.b((0,y-3.0+i*.7,z+l+.33),(1.2,.18,.06),'gomma')
    m.b((0,y-.62,z+l*.5),(.5,.5,1.2),mat); m.vite(.62,y-.1,z+l*.8,.45,'acciaio')
def calcio_legno(m,y,z,l=10,mat='legno',cala=1.6,gomma='gomma',poggia=False):
    """calcio pieno: profilo liscio, dorso e pancia inclinati"""
    n=16; top=lambda t:y+.75-cala*.62*t; bot=lambda t:y-1.05-cala*.75*t-2.35*max(0,t-.12)**1.15
    for i in range(n):
        t=(i+.5)/n; a,b_=top(t),bot(t); m.b((0,(a+b_)/2,z+l*t),(1.2,a-b_-.2,l/n+.02),mat,bordo=False)
    for f,s in((top,-1),(bot,1)):
        k=4
        for i in range(k):
            t0,t1=i/k,(i+1)/k; y0,y1=f(t0),f(t1); d=math.hypot(y1-y0,l/k); m.b((0,(y0+y1)/2+s*.24,z+l*(t0+t1)/2),(1.26,.56,d+.10),mat,(-math.atan2(y1-y0,l/k)/D,0,0),bordo=False)
    if poggia: m.b((0,y-cala*.35+.95,z+l*.55),(1.1,.8,l*.42),mat,(cala*.62/l/D,0,0))
    a,b_=top(1)+.06,bot(1)-.06; m.b((0,(a+b_)/2,z+l+.14),(1.34,a-b_,.42),gomma)
def astina_scanalata(m,y,z0,z1,w=1.9,h=1.9,mat='polimero',fori=5,rail=True):
    m.bb((-w/2,y-h/2+.28,z0),(w/2,y+h/2-.28,z1),mat); m.bb((-w/2+.32,y-h/2,z0+.02),(w/2-.32,y+h/2,z1-.02),mat)
    for s in(1,-1):
        for t in(1,-1): m.b((s*(w/2-.19),y+t*(h/2-.19),(z0+z1)/2),(.40,.40,z1-z0-.04),mat,(0,0,45))
    feritoie(m,w/2,y,z0+.35,z1-.35,max(2,fori-1),h*.20)
    for i in range(max(2,fori-1)):
        L=(z1-z0-.7)/max(2,fori-1); m.b((0,y-h/2-.006,z0+.35+L*(i+.5)),(w*.24,.02,L*.7),'nero',facce=['down'],bordo=False)
    for s in(1,-1): m.vite(w/2,y-h*.27,z1-.45,.28,'acciaio_medio')
def zigrinature(m,x,y,h,z0,n,passo=.24,mat='nero',ang=0):
    for i in range(n):
        for s in(1,-1): m.b((s*(x+.004),y,z0+i*passo),(.02,h,passo*.42),mat,(ang,0,0),facce=['east' if s>0 else 'west'],bordo=False)

def caricatore_polimero(m,z,y,n=6,l=.92,w=.9,p=1.75,ang=1,piega=3.2,mat='polimero',finestra=True):
    """caricatore moderno: costole orizzontali e finestrella con le munizioni"""
    with m.osso('caricatore',(0,y,z)):
        pf,a,seg=m.arco((0,y+.35,z),ang,[(l,p)]*n,mat,w,piega)
        for j,(c,an) in enumerate(seg):
            E=euler(an,0,0)[1:,1:]
            if j>1:
                for k in(-.24,.24):
                    for s in(1,-1): m.b((s*(w/2+.025),*(c[1:]+E@np.array([k*l,-p*.06]))),(.07,l*.2,p*.80),mat,(an+(8 if s else 0),0,0))
            if finestra and j in(1,2,3):
                for s in(1,-1): m.b((s*(w/2+.03),*(c[1:]+E@np.array([0,p*.36]))),(.05,l*.62,p*.13),'ambra',(an,0,0),bordo=False); m.b((s*(w/2+.057),*(c[1:]+E@np.array([0,p*.36]))),(.01,l*.3,p*.09),'ottone',(an,0,0),bordo=False)
        c,an=seg[-1]; e=euler(an,0,0)@np.array([0,-l/2-.12,0]); m.b(c+e,(w+.22,.32,p+.26),mat,(an,0,0))
def feritoie(m,x,y,z0,z1,n,h=.34,mat='nero'):
    """asole allungate con bordo (tipo M-LOK)"""
    L=(z1-z0)/n
    for i in range(n):
        z=z0+L*(i+.5)
        for s in(1,-1):
            f=['east' if s>0 else 'west']; m.b((s*(x+.004),y,z),(.02,h,L*.70),mat,facce=f,bordo=False)
            for t in(1,-1): m.b((s*(x+.012),y+t*(h/2+.035),z),(.03,.07,L*.76),'polimero_grigio',facce=f+['up','down'],bordo=False)
def anello_cinghia(m,x,y,z,mat='acciaio_medio'):
    m.tubo((x,y,z),.62,.12,.12,mat,'x',8); m.b((x*.8,y+.3,z),(abs(x)*.4+.1,.2,.24),mat)

# ---------------------------------------------------------------- pezzi dell'arma: chi disegna un pezzo ne segna anche il gruppo (lo usa parti_arma.py)
def _segna(f,gr):
    def g(m,*a,**k):
        v=m.gr; m.gr=v or gr
        try: return f(m,*a,**k)
        finally: m.gr=v
    return g
for _g,_n in(('canna','canna spegnifiamma freno silenziatore bocca mirino_ant'),('calcio','calcio_telescopico calcio_legno'),('impugnatura','impugnatura'),('castello','guardia grilletto mirino_post'),('astina','astina_scanalata'),('caricatore','caricatore_dritto caricatore_curvo caricatore_polimero nastro'),('ottica','punto_rosso olografico cannocchiale')):
    for _k in _n.split(): globals()[_k]=_segna(globals()[_k],_g)
