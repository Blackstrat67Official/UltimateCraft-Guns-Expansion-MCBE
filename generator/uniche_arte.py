"""Disegni delle varianti uniche: materiali, motivi (posizione -> colore) e modelli. La tabella con valori e testi sta in uniche.py.
Mani, linea di mira, bocca e ossa mobili restano dove le ha l'arma di base."""
from modificatori import *; from armi import base_ar, revolver, otturatore; from mischia import manico, mano_m; from armi import *
MAT.update({'u_avorio':((232,224,208),.05,.10,.22,'polimero'),'u_terra':((190,98,66),.08,.16,.16,'polimero'),'u_terra_z':((176,88,58),.08,.16,.12,'zigrino'),'u_ardesia':((58,62,72),.10,.55,.42,'metallo'),'u_ardesia_c':((84,89,101),.09,.45,.5,'metallo'),
 'u_oro':((222,170,74),.06,.25,.85,'metallo'),'u_ambra':((255,176,70),0,0,0,'luce'),'u_schermo':((24,20,20),0,.02,.5,'piatto'),'u_segno':((255,178,84),0,0,.2,'piatto'),
 'l_blu':((40,48,72),.08,.6,.75,'metallo'),'l_liscio':((34,42,64),.06,.5,.8,'metallo'),'l_arg':((186,190,200),.06,.4,.8,'metallo'),'l_perla':((226,222,226),.04,.08,.5,'polimero'),'l_rubino':((214,36,56),0,.05,.6,'piatto'),
 'p_notte':((16,22,46),.04,.10,.35,'polimero'),'p_ghiaccio':((150,176,198),.06,.4,.75,'metallo'),'p_scuro':((44,56,82),.08,.5,.55,'metallo'),'p_luce':((150,236,255),0,0,.3,'piatto'),
 'c_basalto':((46,42,42),.14,.25,.10,'polimero'),'c_ferro':((58,54,54),.14,.6,.4,'metallo'),'c_rame':((170,88,50),.12,.45,.7,'metallo'),'c_brace':((255,140,40),0,0,.2,'piatto'),'c_brace_s':((214,60,22),0,0,.2,'piatto'),
 'f_pietra':((58,60,92),.03,.10,.18,'polimero'),'f_cappa':((128,8,4),.03,.10,.10,'polimero'),'f_fuoco':((222,110,10),.0,.06,.15,'polimero'),'f_braccia':((160,30,6),.03,.10,.15,'polimero'),'f_scuro':((40,41,60),.08,.45,.40,'metallo'),'f_viola':((104,106,168),.06,.35,.45,'metallo'),
 'f_giallo':((255,244,60),0,0,.1,'piatto'),'f_chiaro':((254,250,225),0,0,.1,'piatto'),'f_arancio':((236,132,8),0,0,.2,'piatto'),'f_gemma':((44,214,30),0,0,.5,'piatto'),'f_gemma_c':((226,250,222),0,0,.5,'piatto'),'f_nucleo':((40,14,20),0,0,.2,'piatto'),
 'h_lama':((214,216,226),.04,.4,.8,'lama'),'h_seta':((74,24,46),.08,.1,.12,'seta'),'h_oro':((222,150,130),.06,.3,.8,'metallo'),'h_rosa':((240,164,186),.03,.1,.4,'polimero'),'h_nastro':((214,84,120),.08,.1,.08,'corda')})
_h=lambda K,w,s=0:np.abs(np.sin(K@np.array(w)+s)*43758.5453)%1
W3=((127.1,311.7,74.7),(269.5,183.3,246.1),(113.5,271.9,124.6))
def _celle(P,f,seme=0):
    """distanza dalla crepa piu' vicina: bordi delle celle di Voronoi"""
    Q=P*np.array(f); C=np.floor(Q); v=np.zeros((len(P),27,3)); n=0
    for a in(-1,0,1):
        for b in(-1,0,1):
            for c in(-1,0,1): K=C+(a,b,c); v[:,n]=K+.12+.76*np.stack([_h(K,w,seme) for w in W3],1)-Q; n+=1
    d=(v**2).sum(2); i=d.argmin(1); v0=v[np.arange(len(P)),i][:,None]; e=v-v0; l=np.sqrt((e**2).sum(2)); m=np.where(l>1e-6,((v0+v)*.5*e).sum(2)/np.maximum(l,1e-6),9.); return m.min(1)/np.mean(f)
_storto=lambda P,k,f=1.3:P+np.stack([rumore(P+q,f,f,f)-.5 for q in(0,31,67)],1)*k
mischia_=lambda a,b,t:a+(b-a)*np.clip(t,0,1)[:,None]
AVORIO,ORO=np.array([232,224,208.]),np.array([222,168,72.])
def kintsugi(P):
    """ceramica color avorio riparata con l'oro: le crepe non si nascondono, diventano il disegno"""
    d=_celle(_storto(P,.38),(.30,.36,.26)); s=rumore(P+9,.35,.35,.35); g=.030+.022*rumore(P,2.2,2.2,2.2); vivo=s>.34
    c=AVORIO*(1+.05*(rumore(P,.7,.7,.7)-.5))[:,None]; c=np.where(((d<g*1.9)&vivo)[:,None],c*.90,c); c=np.where(((d<g)&vivo)[:,None],ORO,c); return np.where(((d<g*.45)&vivo)[:,None],ORO*1.08,c).clip(0,255)
def filigrana(P):
    """volute d'argento incise nell'acciaio brunito, come sulle armi da cerimonia"""
    u,v=P[:,2]*.62+P[:,0]*.18+.13,P[:,1]*.62+.21; b=np.array([40,48,72.]); o=np.zeros(len(P))
    for q,(du,dv) in enumerate(((0,0),(.5,.5))):
        a,c=u+du,v+dv; K=np.stack([np.floor(a),np.floor(c),np.full(len(P),float(q))],1); x,y=a-np.floor(a)-.5,c-np.floor(c)-.5; r=np.hypot(x,y); s=np.where(_h(K,W3[0])>.5,1,-1); th=np.arctan2(y*s,x)/(2*np.pi)+_h(K,W3[1])
        g=np.abs((r/.155-th)%1-.5)>.385; o=np.maximum(o,np.where((r<.44)&(r>.05)&g,1.-q*.35,0)); o=np.maximum(o,np.where(r<.055,1,0))
    return mischia_(np.tile(b*(1+.0),(len(P),1)),np.array([168,176,196.]),o*.80)
def perla(P):
    k=rumore(_storto(P,.8,.8),.9,.9,.9); h=k*6.28*1.7; c=np.stack([226+16*np.sin(h),220+14*np.sin(h+2.1),228+14*np.sin(h+4.2)],1); return c*(1+.10*(rumore(P,3,3,3)-.5))[:,None]
def aurora(P):
    """cielo d'inverno: stelle, e l'aurora che attraversa il calcio"""
    y,z=P[:,1],P[:,2]; c=mischia_(np.tile(np.array([12,16,40.]),(len(P),1)),np.array([30,38,84.]),(y+3)/6)
    for q,(col,y0,am,f,fa) in enumerate(((np.array([60,232,164.]),.10,.85,.42,0),(np.array([126,92,232.]),.95,.75,.33,1.9),(np.array([64,196,224.]),-.75,.55,.52,3.6))):
        cen=y0+am*np.sin(z*f+fa+1.6*(rumore(P+q*17,.22,.22,.22)-.5)); d=y-cen; raggi=.45+.75*rumore(np.stack([P[:,0]*0,y*.12,z],1)+q*9,1,1,2.6); i=np.where(d>0,np.exp(-d/.85),np.exp(-(d/.16)**2))*raggi*np.clip(rumore(P+q*23,.18,.18,.18)*2.3-.45,0,1); c=mischia_(c,col,i*.92)
    K=np.floor(P*2.1); f=P*2.1-K-.5; r=np.sqrt(((f-(np.stack([_h(K,w) for w in W3],1)-.5)*.5)**2).sum(1)); s=_h(K,(41.3,289.1,97.7)); stella=(s>.80)&(r<.10+.10*(s>.95)); return np.where(stella[:,None],np.array([236,244,255.]),c)
def lava(P):
    """basalto spaccato: sotto la crosta e' ancora incandescente"""
    d=_celle(_storto(P,.55),(.50,.55,.42),2.); g=.050+.055*rumore(P,.8,.8,.8); caldo=np.clip(rumore(P+5,.30,.30,.30)*2.1-.42,0,1); g=g*(.35+caldo)
    c=np.array([48,44,44.])*(1+.35*(rumore(P,2.6,2.6,2.6)-.5))[:,None]; t=d/np.maximum(g,1e-3)
    c=np.where((t<2.6)[:,None],mischia_(c,np.array([110,24,14.]),(2.6-t)*.55),c); c=np.where((t<1.25)[:,None],np.array([222,66,20.]),c); c=np.where((t<.75)[:,None],np.array([255,142,38.]),c); return np.where(((t<.34)&(caldo>.35))[:,None],np.array([255,224,120.]),c)
def petali(P):
    """petali di ciliegio che scendono lungo la lama, fitti vicino alla guardia"""
    y,z=P[:,1],P[:,2]; c=mischia_(np.tile(np.array([222,222,230.]),(len(P),1)),np.array([244,196,208.]),(1.1-(y-3.4)/9)*.55)
    for q,f in enumerate((1.15,1.7)):
        a,b=y*f+q*.37,z*f+q*.61+.5
        for i in(-1,0,1):
            for j in(-1,0,1):
                K=np.stack([np.floor(a)+i,np.floor(b)+j,np.full(len(P),q*7.)],1); h=[_h(K,w) for w in W3]; x0,z0=a-K[:,0]-h[0],b-K[:,1]-h[1]; g=h[2]*6.28; u,v=x0*np.cos(g)+z0*np.sin(g),-x0*np.sin(g)+z0*np.cos(g); vivo=_h(K,(41.3,289.1,97.7))<np.clip(.95-(K[:,0]/f-3)/15,.06,.9)
                dentro=((u/.40)**2+(v/(.24*(1-.35*(u/.4))))**2<1)&~((u>.24)&(np.abs(v)<(u-.24)*.8)); c=np.where((dentro&vivo)[:,None],np.array([238,128,160.]) if q==0 else np.array([250,172,192.]),c); c=np.where((dentro&vivo&(np.abs(v)<.022)&(u<.1))[:,None],np.array([204,84,124.]),c)
    return c
# colori presi dalla skin dell'autore dell'addon, a pixel grandi come quelli della skin
_q=lambda P,k=2.3:np.floor(P*k)
_pal=lambda s:np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in s.split()],float)
S_PIETRA,S_CAPPA=_pal('2c2d3f 32344b 3a3c5a 474769 595a86 7a7ab8'),_pal('6c0000 7c0402 960200 b60a00 d23a00 f08a20')
S_FUOCO=_pal('1c1b2d 2c2840 6a1808 a83200 c64700 dc6000 f09000 ffc000 fef200 ffffb4')
def pietra(P):
    K=_q(P); h=.62*_h(K,W3[0])+.38*rumore(P,.55,.55,.55); return S_PIETRA[np.digitize(h,(.26,.44,.60,.76,.90))]
def cappa(P):
    """il cappuccio: rosso scuro, con le lingue di fuoco che salgono dal bordo"""
    K=_q(P); t=np.clip((P[:,2]-3.6)/9.4,0,1); lingua=.30+.55*np.abs(np.sin(K[:,1]*1.9+1.3*np.floor(K[:,0]*.5))); h=_h(K,W3[1]); i=np.digitize(h,(.34,.72,.93)); caldo=t>1.0-.42*lingua; i=np.where(caldo,3+np.digitize(h+(t-.8)*1.2,(.34,.78)),i); return S_CAPPA[np.clip(i,0,5)]
def _rampa(P,t):
    K=_q(P); v=t*8.6+(_h(K,W3[2])-.5)*3.0+(np.where(_h(np.stack([K[:,0]*0,K[:,2],K[:,0]*0],1),W3[0])>.5,1.0,-.6)); return S_FUOCO[np.clip(np.round(v),0,9).astype(int)]
fuoco_piedi=lambda P:_rampa(P,np.clip((-P[:,1]-.6)/6.2,0,1))          # il caricatore: buio in alto, fiamma in fondo
braccia_f=lambda P:np.where((np.clip((-P[:,2]-5.0)/6.4,0,1)+(_h(_q(P),W3[0])-.5)*.35<.30)[:,None],pietra(P),S_CAPPA[np.clip(np.digitize(_h(_q(P),W3[1])+np.clip((-P[:,2]-7)/9,0,1)*.45,(.40,.66,.86,1.02,1.22)),0,5)])
# ---------------------------------------------------------------- modelli
def opus(m):
    """Arden CR-556 'Opus'. Una carabina calma e precisa: ardesia, avorio e terracotta, oro dove si e' rotta"""
    y=1.5; base_ar(m,'u_ardesia','u_terra','u_terra_z',car=False)
    # astina: anima di ardesia, due gusci di ceramica con lo spigolo smussato e una fessura da cui si vede il tubo dorato
    m.bb((-.66,.62,-13.3),(.66,2.4,-4.9),'u_ardesia'); m.slitta(0,2.42,-13.1,-5.0,.95,'u_ardesia')
    for s in(1,-1):
        m.bb((s*.66,1.62,-13.1),(s*.98,2.2,-5.15),'u_avorio'); m.bb((s*.66,.62,-13.1),(s*.98,1.32,-5.15),'u_avorio'); m.b((s*.80,2.25,-9.12),(.34,.34,7.9),'u_avorio',(0,0,45)); m.b((s*.80,.60,-9.12),(.34,.34,7.9),'u_avorio',(0,0,45))
        for z0,z1 in((-13.1,-12.3),(-8.3,-7.6),(-5.8,-5.15)): m.bb((s*.66,1.3,z0),(s*.97,1.64,z1),'u_avorio')
        m.bb((s*.62,1.36,-12.4),(s*.74,1.58,-5.6),'u_oro')
    m.bb((-.70,.55,-13.42),(.70,2.45,-13.2),'u_oro'); m.bb((-.7,.58,-5.1),(.7,2.42,-4.88),'u_oro')
    # canna, anello e freno di bocca
    canna(m,y,-17.0,-13.2,.62,'u_ardesia_c'); m.cil((0,y,-14.6),.8,.5,'u_oro',n=12); m.cil((0,y,-15.3),.76,.22,'u_ardesia',n=12); freno(m,y,-16.2,1.12,2.0,'u_ardesia'); m.b((0,y,-16.22),(1.2,1.2,.16),'u_oro'); m.b((0,y,-18.18),(1.18,1.18,.14),'u_oro')
    # calcio aperto: un ponte di ceramica, una costola inclinata, il tallone di terracotta
    m.cil((0,1.4,5.6),.95,6.0,'u_ardesia',n=8); m.cil((0,1.4,2.95),1.25,.4,'u_oro',n=8); m.bb((-.60,.92,5.4),(.60,2.12,10.1),'u_avorio'); m.b((0,2.14,7.8),(.86,.3,4.4),'u_avorio',(1.5,0,0))
    m.b((0,-.42,7.35),(.8,.62,5.1),'u_avorio',(27,0,0)); m.bb((-.56,-1.9,9.15),(.56,1.0,10.1),'u_avorio'); m.b((0,.60,5.9),(.7,.7,.9),'u_ardesia'); m.bb((-.64,-2.05,10.05),(.64,2.2,10.4),'u_terra'); [m.b((0,-1.7+i*.62,10.42),(1.2,.16,.06),'u_terra_z') for i in range(7)]; m.vite(.60,1.35,8.9,.42,'u_oro')
    # ottica a prisma: finestra larga, cappuccio di ceramica
    y0,z=2.42,-.8; Y=y0+1.15; m.info['ott']=(y0,z); m.bb((-.62,y0,z-1.4),(.62,y0+.36,z+1.5),'u_ardesia'); m.bb((-.70,y0+.34,z-.2),(.70,y0+.62,z+1.4),'u_ardesia'); [m.vite(.62,y0+.18,z+k,.28,'u_oro') for k in(-.9,.9)]
    for s in(1,-1): m.bb((s*.60,y0+.3,z-1.35),(s*.78,Y+.70,z-.55),'u_ardesia'); m.b((s*.69,Y-.02,z+.05),(.16,.34,1.5),'u_ardesia',(-34,0,0)); m.bb((s*.76,Y-.45,z-1.2),(s*.84,Y+.45,z-.72),'u_oro')
    m.bb((-.78,Y+.62,z-1.35),(.78,Y+.80,z-.55),'u_ardesia'); m.bb((-.84,Y+.76,z-1.45),(.84,Y+.96,z-.45),'u_avorio')
    with m.osso('punto',(0,Y,z-1)): m.b((0,Y,z-1.0),(.07,.07,.02),'u_ambra',(0,0,45),bordo=False); [m.b((.34*sx,Y+.34*sy,z-1.0),(.16 if k else .035,.035 if k else .16,.02),'u_ambra',bordo=False) for sx in(1,-1) for sy in(1,-1) for k in(0,1)]
    m.info['mira']=Y
    # impugnatura anteriore inclinata
    m.b((0,.40,-9.6),(.9,.36,3.6),'u_ardesia'); m.b((0,-.42,-9.0),(.88,1.75,1.05),'u_terra',(-22,0,0)); m.b((0,-.10,-10.2),(.84,.55,2.0),'u_terra',(30,0,0)); [m.b((0,-.95+i*.36,-8.62-i*.14),(.92,.10,.9),'u_terra_z',(-22,0,0)) for i in range(4)]
    # caricatore piu' lungo, fondello dorato
    caricatore_polimero(m,-3.5,-.7,7,.92,.92,1.78,1,2.9,'u_ardesia')
    b=[q for q in m.cubi if q.bone=='caricatore']; u=min(b,key=lambda q:q.c[1]); 
    with m.osso('caricatore'): m.b(tuple(u.c+u.R@np.array([0,-.30,0])),(1.12,.24,2.02),'u_oro',(math.degrees(math.atan2(u.R[2,1],u.R[1,1])),0,0))
    # il modulo, sul fianco sinistro (quello che vede chi spara): guscio, vetro scuro e il segno di un pensiero che prende forma
    x=-.60; m.bb((x-.36,.98,-4.75),(x+.02,2.02,-1.0),'u_ardesia'); m.bb((x-.44,1.10,-4.55),(x-.34,1.90,-1.25),'u_avorio'); m.bb((x-.475,1.24,-4.25),(x-.43,1.76,-1.95),'u_schermo',bordo=False)
    for i,h in enumerate((.06,.10,.20,.34,.16,.40,.26,.12,.30,.18,.08,.05)): m.b((x-.48,1.50,-4.08+i*.182),(.02,h,.085),'u_segno',facce=['west'],bordo=False)
    m.cil((x-.46,1.50,-1.60),.34,.08,'u_oro','x',8); [m.cil((x-.42,yy,zz),.16,.08,'u_oro','x',8) for yy in(1.2,1.8) for zz in(-4.42,-1.36)]
    m.cil((x-.18,2.18,-1.5),.17,.5,'gomma','y',8); m.b((x-.05,2.42,-1.5),(.42,.17,.17),'gomma')
    fiamma(m,y,-18.3,3.8); mano_destra(m,-20,1.12,1.8); mano_sinistra(m,.55,-8.2,1.85)
    # viti, leve e otturatore dorati; il resto dell'acciaio in ardesia chiara
    for q in m.cubi:
        if q.bone=='grilletto' or q.mat=='acciaio_chiaro': q.mat='u_oro'
        elif q.mat in('acciaio','acciaio_medio'): q.mat='u_oro' if max(q.s)<.5 else 'u_ardesia_c'
        elif q.mat in('polimero','polimero_grigio','acciaio_nero'): q.mat='u_ardesia'
def last_word(m):
    """Cordell Ranger 'Last Word': acciaio brunito con volute d'argento, guancette di madreperla, un rubino sul mirino"""
    revolver(m,5.6,'l_blu','l_perla','l_perla'); y=1.15; z0=-9.6
    for q in m.cubi:
        if q.bone=='tamburo': q.mat={'l_blu':'l_arg','ottone':'u_oro'}.get(q.mat,q.mat)
        elif q.bone in('cane','grilletto') or q.mat=='ottone' or q.mat=='acciaio_nero' and not q.bone.startswith('mano'): q.mat='l_arg'
    [setattr(q,'mat','l_liscio') for q in m.cubi if q.mat=='l_blu' and q.c[1]<-.2]; m.info['marchi_lisci']=1; m.bb((-.37,.42,-9.25),(.37,1.3,-4.0),'l_liscio'); m.bb((-.30,.36,-9.1),(.30,.46,-4.1),'l_arg'); m.cil((0,y+.38,-9.42),1.02,.32,'l_arg',n=12); m.cil((0,y+.38,-4.18),1.02,.24,'l_arg',n=12)
    for s in(1,-1): m.bb((s*.36,1.16,-9.0),(s*.40,1.24,-4.3),'l_arg'); m.bb((s*.51,-.02,-3.95),(s*.55,.10,1.0),'l_arg'); m.vite(.515,1.45,.75,.24,'l_arg')
    [m.b((0,2.03,-8.6+i*.62),(.30,.03,.30),'nero',facce=['up'],bordo=False) for i in range(7)]; m.b((0,1.98,-9.05),(.17,.22,.36),'l_rubino',bordo=False)
    with m.tr((-20,0,0)):
        m.b((0,-3.62,.17),(1.30,.30,2.16),'l_arg',(8,0,0)); [m.cil((s*.74,-1.05,.05),.52,.05,'l_arg','x',12) for s in(1,-1)]; [m.b((s*.775,-1.05,.05),(.02,.20,.20),'l_rubino',(45,0,0),bordo=False) for s in(1,-1)]
def polaris(m):
    """Brenner Alpine 'Polaris': calcio dipinto con il cielo del nord, metallo color ghiaccio"""
    y=1.6; z0=-22.5
    with m.tr((-36,0,0)): m.b((0,-1.7,.2),(1.2,3.8,1.9),'p_notte'); m.b((0,-1.9,.2),(1.28,1.9,1.4),'zigrino'); m.b((0,-3.6,.35),(1.18,.8,1.75),'p_ghiaccio',(20,0,0))
    m.bb((-.78,-.05,-6.0),(.78,1.3,3.2),'p_notte'); m.b((0,.6,3.8),(1.34,1.6,2.0),'p_notte',(-14,0,0)); calcio_legno(m,.75,3.6,9.4,'p_notte',1.7,'p_ghiaccio',poggia=True)
    m.bb((-.84,-.10,-13.2),(.84,1.22,-5.8),'p_notte'); m.b((0,.46,-13.5),(1.46,1.05,1.3),'p_notte',(14,0,0)); m.bb((-.88,-.14,-6.35),(.88,1.26,-6.05),'p_ghiaccio'); [m.b((s*.85,.30,-9.6),(.03,.10,5.6),'p_luce',bordo=False) for s in(1,-1)]
    m.bb((-.6,1.2,-5.6),(.6,2.0,2.4),'p_scuro'); m.cil((0,y,-1.6),1.25,8.0,'p_scuro',n=8); m.cil((0,y,-6.6),1.15,2.4,'p_ghiaccio',n=12); canna(m,y,-20.6,-7.5,.72,'p_ghiaccio')
    for a in range(0,360,60):
        with m.tr((0,0,a),(0,y,0)): m.b((0,y+.352,-13.4),(.13,.03,8.6),'p_scuro',bordo=False)
    m.cil((0,y,-20.2),.92,.5,'p_scuro',n=12); freno(m,y,-20.4,1.12,2.1,'p_ghiaccio'); otturatore(m,y+.05,1.6); guardia(m,-3.0,-.7,0,1.5,.5,'p_scuro'); grilletto(m,-1.6,mat='u_oro'); caricatore_dritto(m,-3.9,.1,2.1,.95,2.4,0,'p_scuro',2,'p_ghiaccio')
    m.info['mira']=cannocchiale(m,2.15,-1.8,10.5,mat='p_scuro'); m.info['zoom']=2; Y=m.info['mira']; [m.cil((0,Y,z),d,.16,'p_luce',n=12) for z,d in((-6.95,1.86),(2.95,1.62))]
    for s in(1,-1):   # la stella polare, intarsiata sul castello
        for r,(a,b) in((0,(.62,.10)),(90,(.62,.10)),(45,(.34,.07)),(135,(.34,.07))): m.b((s*.80,.62,.9),(.05,a,b),'u_oro' if r%90==0 else 'p_luce',(r,0,0),bordo=False)
    m.b((0,-.2,-12.4),(.2,.5,.6),'p_scuro')
    for q in m.cubi:
        if q.mat in('acciaio_chiaro','acciaio'): q.mat='p_ghiaccio'
        elif q.mat=='acciaio_nero': q.mat='p_scuro'
    fiamma(m,y,z0-.1,4.8); mano_destra(m,-32,1.2,1.9); mano_sinistra(m,-.02,-9.0,1.6)
def cinder(m):
    """Harlan PG-12 'Cinder': basalto e ferro bruciato, con la brace che si vede dalle crepe"""
    y=1.75; z0=-17.5; impugnatura(m,3.9,1.2,1.95,-22,'c_basalto','zigrino',base=False)
    m.bb((-.72,-.05,-5.0),(.72,2.15,3.2),'c_basalto'); [m.b((s*.52,2.1,-.9),(.45,.45,8.0),'c_basalto',(0,0,45)) for s in(1,-1)]; m.b((.73,1.5,-1.9),(.05,.75,2.6),'c_rame'); m.b((0,-.08,-3.9),(.8,.1,2.2),'nero'); m.bb((-.76,-.10,2.7),(.76,2.2,3.0),'c_ferro'); m.bb((-.76,-.10,-5.05),(.76,2.22,-4.75),'c_ferro')
    guardia(m,-2.9,-.6,0,1.5,.55,'c_ferro'); grilletto(m,-1.5,mat='c_rame'); [m.vite(.72,.4,zz,.34,'c_rame') for zz in(-.6,2.2)]; m.b((.3,-.2,-.35),(.5,.22,.22),'c_brace')
    canna(m,y,z0,-5,1.02,'c_ferro',foro=.74); m.cil((0,.55,-10.6),1.0,11.2,'c_ferro',n=12); m.cil((0,.55,-16.3),1.12,.6,'c_rame',n=12); m.b((0,1.2,-15.4),(1.15,1.9,.55),'c_ferro')
    # scudo termico: due fianchi forati, si vede la canna rovente
    for s in(1,-1):
        m.bb((s*.50,1.36,-14.7),(s*.66,2.22,-5.2),'c_ferro')
        for i in range(8): zz=-14.1+i*1.16; m.b((s*.665,1.80,zz),(.03,.40,.66),'c_brace_s',(0,0,0),bordo=False); m.b((s*.672,1.80,zz),(.03,.18,.44),'c_brace',bordo=False)
    m.bb((-.62,1.34,-17.55),(.62,2.24,-16.7),'c_ferro'); [m.b((s*.625,1.8,-17.1),(.02,.5,.18),'c_brace',bordo=False) for s in(1,-1)]; m.b((0,y+.56,-11),(.4,.14,12.6),'c_ferro'); m.cil((0,y+.75,z0+.4),.24,.24,'c_brace',n=8); m.info['mira']=2.58
    m.pivot['pompa']=(0,.5,-9.5)
    with m.osso('pompa'):
        m.bb((-.88,-.25,-12.0),(.88,1.12,-7.2),'c_basalto'); m.bb((-.72,-.42,-11.9),(.72,1.2,-7.3),'c_basalto'); [m.bb((-.95,-.36,-11.7+i*.98),(.95,1.0,-11.45+i*.98),'c_ferro') for i in range(5)]; [m.b((s*.5,.6,-5.8),(.1,.3,3.0),'c_ferro') for s in(1,-1)]
    m.info['marchi_lisci']=1; m.bb((-.80,.86,-4.5),(-.71,1.86,1.4),'c_ferro'); [m.cil((-.80,yy,zz),.20,.06,'c_rame','x',8) for yy in(1.02,1.70) for zz in(-4.3,1.2)]
    m.info['pompa']=2.6; m.b((0,.6,3.8),(1.34,1.9,1.8),'c_basalto',(-10,0,0)); calcio_legno(m,.9,3.6,9.4,'c_basalto',1.9,'c_ferro'); m.b((0,.42,6.6),(1.40,2.4,.34),'c_ferro',(-6,0,0))
    for i in range(5): m.cil((.98,1.0,-.2+i*.72),.6,2.0,'c_brace_s','y',8); m.cil((.98,-.05,-.2+i*.72),.64,.35,'c_rame','y',8); m.cil((.98,1.9,-.2+i*.72),.62,.22,'c_brace','y',8)
    m.b((.75,.8,1.2),(.1,1.0,3.9),'c_ferro'); fiamma(m,y,z0-.1,6.2); mano_destra(m,-22,1.15,1.9); mano_sinistra(m,-.35,-9.6,1.7); m.genitore['mano_s']='pompa'
def hanami(m):
    """Tamahagane 'Hanami': seta color prugna, guardia a fiore di ciliegio, petali sulla lama"""
    manico(m,-5.0,2.6,.72,1.05,'h_seta'); m.b((0,-5.2,0),(.86,.5,1.2),'h_oro'); m.b((.38,-1.4,0),(.12,1.0,.32),'h_rosa'); m.b((-.38,.6,0),(.12,1.0,.32),'h_rosa'); m.b((0,2.75,0),(.84,.4,1.18),'h_oro')
    # guardia: cinque petali con la tacca, e il cuore del fiore
    for i in range(5):
        a=i*72+90; c,s=math.cos(a*D),math.sin(a*D); m.cil((.86*c,3.1,.86*s),1.12,.24-.012*(i%2),'h_rosa','y',12); m.b((1.40*c,3.1,1.40*s),(.26,.30,.26),'h_oro',(0,-a+45,0)); m.b((.80*c,3.235,.80*s),(.62,.02,.07),'h_nastro',(0,-a,0),bordo=False)
    m.cil((0,3.1,0),1.25,.34,'h_oro','y',12); m.b((0,3.45,0),(.42,.55,1.02),'h_oro')
    pt=[];la=[]
    for i in range(15): t=i/14; pt.append((3.6+t*18.5,1.6*t**1.9)); la.append(.98-.22*t if i<13 else (.55 if i==13 else .08))
    nastro(m,pt,la,.22,'h_lama',-1,lf=.34)
    # nastro annodato al pomolo
    m.b((0,-5.55,.25),(.30,.34,.34),'h_nastro',(20,0,0)); m.b((.10,-6.35,.55),(.10,1.7,.34),'h_nastro',(-14,0,8)); m.b((-.12,-6.05,.05),(.10,1.2,.30),'h_nastro',(10,0,-10)); m.cil((.20,-7.2,.78),.30,.34,'h_oro','y',8)
    m.info['punta']=22; m.info['presa']=-3.4; mano_m(m,.72,1.05); mano_m(m,.72,1.05,-3.55,(50,-34),'mano_s',-1)
def fiend(m):
    """Volkov VK-62 'Fiend': pietra violacea, cappuccio di brace, un cuore di lava e una gemma verde. Dalla skin dell'autore"""
    y=1.2
    with m.tr((-18,0,0)): m.bb((-.54,-3.9,-.82),(.54,.3,.82),'f_pietra'); m.bb((-.62,-3.7,-.55),(.62,-.6,.55),'zigrino'); m.bb((-.60,-4.15,-.92),(.60,-3.8,.92),'f_viola')
    m.bb((-.68,-.05,-4.8),(.68,1.6,4.2),'f_pietra'); [m.b((s*.69,.30,-.3),(.04,.6,8.4),'f_scuro') for s in(1,-1)]
    m.bb((-.62,1.55,-3.6),(.62,2.15,4.1),'f_pietra'); m.b((0,2.12,.25),(.9,.35,7.5),'f_cappa'); [m.b((0,2.29,-2.7+i*.98),(.62,.10,.46),'f_arancio' if i%2 else 'f_viola') for i in range(7)]
    [m.vite(.70,yy,zz,.24,'f_viola') for yy,zz in((.7,-4.3),(.2,3.6),(1.2,3.7))]
    guardia(m,-2.9,-.6,0,1.5,.55,'f_scuro'); grilletto(m,-1.5,mat='f_arancio'); m.b((.72,.9,.4),(.1,.25,3.4),'f_viola',(6,0,0)); m.b((0,-.5,-2.6),(.3,1.0,.3),'f_scuro')
    with m.osso('carrello',(0,1.5,0)): m.b((.68,1.55,-1.4),(.1,.5,2.6),'f_viola'); m.b((1.0,1.6,-2.5),(.75,.32,.40),'f_arancio')
    m.info['corsa']=1.6
    # astina: come le braccia, pietra che diventa brace verso le mani
    m.bb((-.90,-.05,-11.0),(.90,1.35,-5.0),'f_braccia'); m.b((0,-.12,-8.0),(1.3,.30,5.6),'f_braccia'); m.bb((-.66,1.72,-10.6),(.66,2.58,-5.0),'f_braccia'); m.bb((-.78,-.12,-11.4),(.78,2.6,-10.95),'f_viola'); m.bb((-.78,-.10,-5.1),(.78,2.36,-4.7),'f_viola')
    [m.b((s*.905,.62,-6.3-i*1.05),(.03,.24,.62),'f_giallo' if i>2 else 'f_arancio',bordo=False) for i in range(5) for s in(1,-1)]
    canna(m,y,-17.6,-11.0,.68,'f_scuro'); m.cil((0,2.0,-12.2),.62,1.8,'f_scuro',n=8); m.b((0,1.6,-13.0),(.6,1.4,.8),'f_scuro',(28,0,0)); m.cil((0,.6,-14.5),.22,6.5,'f_viola',n=8)
    # il volto: blocco del mirino con gli occhi, corna ai lati, denti sul freno di bocca
    m.bb((-.52,.62,-16.6),(.52,2.02,-15.1),'f_pietra'); m.bb((-.56,1.86,-16.5),(.56,2.10,-15.2),'f_cappa'); mirino_ant(m,1.9,2.95,-15.9,'f_viola')
    for s in(1,-1):
        m.b((s*.53,1.52,-16.12),(.04,.30,.44),'f_giallo',(-18,0,0),bordo=False); m.b((s*.54,1.50,-16.02),(.04,.20,.20),'f_chiaro',(-18,0,0),bordo=False); m.b((s*.545,1.72,-16.0),(.06,.12,.84),'f_cappa',(-18,0,0),bordo=False)
        m.b((s*.58,2.20,-15.50),(.24,.30,.95),'f_arancio',(-30,0,0)); m.b((s*.58,2.64,-15.02),(.18,.22,.62),'f_giallo',(-55,0,0))
    freno(m,y,-17.3,1.0,1.3,'f_pietra'); [m.b((s*.515,.86,-17.5-i*.32),(.03,.20,.16),'f_giallo',bordo=False) for i in range(4) for s in(1,-1)]
    m.bb((-.42,2.1,-4.9),(.42,2.5,-3.4),'f_scuro'); mirino_post(m,2.4,2.95,-3.6,w=.9,mat='f_viola'); m.info['mira']=2.95
    calcio_legno(m,.95,4.2,9.0,'f_cappa',1.9,'f_viola'); m.bb((-.70,-.35,4.1),(.70,1.72,4.55),'f_viola'); m.b((0,.25,8.6),(1.32,2.6,.30),'f_arancio',(-6,0,0))
    caricatore_curvo(m,-3.9,-.1,8,.95,.9,1.9,-2,7,'f_fuoco',base='f_giallo')
    # il cuore e la gemma, su tutti e due i fianchi
    for s in(1,-1):
        for z,yy,w,h,c,x in((2.15,.92,1.30,.78,'f_arancio',.700),(2.15,.92,.78,1.30,'f_arancio',.704),(2.15,.92,.78,.78,'f_giallo',.716),(2.02,1.05,.34,.34,'f_chiaro',.728)): m.b((s*x,yy,z),(.05,h,w),c,bordo=False)
        m.b((s*.700,1.0,-3.95),(.05,.92,.66),'f_nucleo',bordo=False); m.b((s*.716,1.0,-3.95),(.05,.72,.46),'f_gemma',bordo=False); m.b((s*.730,1.20,-4.05),(.05,.26,.22),'f_gemma_c',bordo=False)
    fiamma(m,y,-18.8,4.4); mano_destra(m,-18,1.05,1.6); mano_sinistra(m,.0,-8.0,1.7)
    m.info['marchi_lisci']=0
# ---- segni disegnati sul modulo (piano x-y, davanti = -z), uno per variante
def s_opus(m): [m.b((-2.0+i*.5,.6,-.92),(.24,h,.04),'u_segno',bordo=False) for i,h in enumerate((.2,.45,.9,.55,1.2,.75,.35,.6,.25))]
def s_last(m): [m.cil((.62*math.cos(a*D),.6+.62*math.sin(a*D),-.92),.44,.04,'l_rubino' if a==90 else 'l_arg',n=8) for a in range(30,390,60)]
def s_polaris(m): [m.b((0,.6,-.92-.004*i),(w,h,.04),'p_luce',(0,0,r),bordo=False) for i,(w,h,r) in enumerate(((.16,1.5,0),(.16,1.5,90),(.12,.85,45),(.12,.85,135)))]; [m.b((x,y,-.92),(.12,.12,.04),'l_perla',bordo=False) for x,y in((-2.0,.1),(-1.5,1.0),(1.4,.2),(2.1,1.1))]
def s_cinder(m): [m.b((0,.12+dy,-.92-.01*i),(w,w,.04),c,(0,0,45),bordo=False) for i,(dy,w,c) in enumerate(((.28,.86,'c_brace_s'),(.22,.58,'c_brace'),(.16,.30,'u_segno')))]; m.b((0,1.05,-.92),(.34,.34,.04),'c_brace_s',(0,0,45),bordo=False); [m.b((s*1.5,.5,-.92),(.26,.26,.04),'c_brace',(0,0,45),bordo=False) for s in(1,-1)]
def s_hanami(m): [m.cil((.40*math.cos((a+90)*D),.6+.40*math.sin((a+90)*D),-.92),.52,.04-.004*(a%3),'h_rosa',n=8) for a in range(0,360,72)]; m.cil((0,.6,-.95),.28,.04,'h_oro',n=8); m.b((1.7,.9,-.92),(.34,.2,.04),'h_rosa',(0,0,30),bordo=False); m.b((-1.7,.2,-.92),(.34,.2,.04),'h_rosa',(0,0,-40),bordo=False)
def s_fiend(m):
    [m.b((s*.95,.78,-.92),(.62,.30,.04),'f_giallo',(0,0,s*-24),bordo=False) for s in(1,-1)]; [m.b((s*.80,.70,-.95),(.26,.24,.04),'f_chiaro',(0,0,s*-24),bordo=False) for s in(1,-1)]
    m.b((0,.12,-.92),(.72,.22,.04),'f_arancio',bordo=False); [m.b((s*.48,-.02,-.92),(.22,.20,.04),'f_giallo',bordo=False) for s in(1,-1)]; m.b((0,1.18,-.92),(.24,.28,.04),'f_gemma',bordo=False)
