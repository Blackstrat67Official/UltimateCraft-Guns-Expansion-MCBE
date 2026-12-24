"""Quattro set speciali: Wraith (mimetico da tiratore), Mastiff (artificiere), Biosafe (antigas), Airborne (paracadutista)."""
from equipaggiamento import *; import equipaggiamento as EQ
MAT.update({'foglia_a':((74,92,46),.16,.12,.03,'stoffa'),'foglia_b':((104,106,58),.16,.12,.03,'stoffa'),'foglia_c':((58,70,38),.16,.12,.03,'stoffa'),'foglia_d':((112,92,58),.16,.12,.03,'stoffa'),'rete':((62,66,42),.14,.10,.03,'corda'),
 'eod':((58,70,56),.12,.12,.05,'stoffa'),'eod_s':((38,46,40),.12,.12,.05,'stoffa'),'eod_p':((74,84,72),.10,.35,.18,'polimero'),'vetro_e':((88,120,132),0,0,.9,'lente'),
 'giallo_t':((206,172,46),.07,.14,.10,'polimero'),'giallo_s':((172,138,34),.08,.14,.08,'polimero'),'gomma_n':((36,37,39),.10,.12,.08,'polimero'),'vetro_t':((70,104,112),0,0,.9,'lente'),
 'blu_v':((62,76,96),.12,.10,.05,'stoffa'),'blu_vs':((42,52,68),.12,.10,.05,'stoffa'),'cinghia':((156,140,104),.12,.12,.05,'corda'),'vela_a':((196,188,166),.05,.05,.03,'stoffa'),'vela_b':((92,104,74),.05,.05,.03,'stoffa')})
# ---- Wraith: ciuffi di foglie e juta, sempre uguali grazie al seme fisso
def ciuffi(m,seme,x0,x1,y0,y1,z0,z1,n,l=(1.4,3.2),facce='nsew',sp=.55):
    r=np.random.default_rng(seme); col=['foglia_a','foglia_b','foglia_c','foglia_d','foglia_a','foglia_c']
    for i in range(n):
        f=facce[i%len(facce)]; L=r.uniform(*l); w=r.uniform(.5,1.05); y=r.uniform(y0,y1); c=col[r.integers(6)]; t=r.uniform(6,26); zz=r.uniform(-14,14)
        if f in 'ns': s=-1 if f=='n' else 1; m.b((r.uniform(x0,x1),y,(z0 if f=='n' else z1)+s*sp),(w,L,.22),c,(s*-t,0,zz))
        elif f in 'ew': s=1 if f=='e' else -1; m.b(((x1 if f=='e' else x0)+s*sp,y,r.uniform(z0,z1)),(.22,L,w),c,(zz,0,s*t))
        else: m.b((r.uniform(x0,x1),y1+.2,r.uniform(z0,z1)),(w,.22,L),c,(r.uniform(-16,16),r.uniform(0,180),0))
def cappuccio_w(m):
    with m.osso('head'):
        guscio(m,-4,4,23.7,32.0,-4,4,.5,'rete','sx'); m.bb((-4.5,32.0,-4.4),(4.5,32.6,4.5),'rete'); m.bb((-4.5,30.4,-4.75),(4.5,32.3,-4.2),'rete'); m.bb((-4.5,24.2,-4.7),(4.5,26.9,-4.15),'foglia_c'); m.bb((-4.7,24.0,-4.4),(-4.2,30.6,.2),'rete'); m.bb((4.2,24.0,-4.4),(4.7,30.6,.2),'rete')
        ciuffi(m,1,-4,4,25,32,-4,4,52,facce='eswsewu',sp=.6); ciuffi(m,2,-4,4,31.4,32.4,-4,4,14,(1.8,3.6),'uunu'); ciuffi(m,3,-3.8,3.8,23.6,25.4,-4,4,9,(1.2,2.2),'n',.75)
def mantella_w(m):
    with m.osso('body'):
        guscio(m,-4,4,12,24,-2,2,.4,'rete'); m.bb((-4.6,22.6,-2.7),(4.6,24.6,2.9),'foglia_c'); ciuffi(m,4,-4,4,12.6,23.4,-2,2,84,(1.8,3.8),'nsnsew'); m.bb((-4.5,12.4,-2.6),(4.5,13.4,2.6),'cuoio'); m.b((0,12.9,-2.8),(1.4,1.2,.3),'acciaio_medio'); tasca(m,-3.0,12.8,-2.6,1.8,1.9,.9,'cordura'); tasca(m,3.0,12.8,-2.6,1.8,1.9,.9,'cordura')
    for a,_l,sx in LATI:
        with m.osso(a): x0,x1=(4,8) if sx>0 else (-8,-4); guscio(m,x0,x1,12.6,24.0,-2,2,.34,'rete'); m.bb((x0-.4,23.8,-2.4),(x1+.4,24.4,2.4),'foglia_c'); ciuffi(m,5+sx,x0,x1,13.4,23.6,-2,2,42,(1.4,3.0),'nsew' if sx>0 else 'nswe'); guscio(m,x0,x1,11.8,13.0,-2,2,.45,'cuoio')
def pantaloni_w(m):
    with m.osso('body'): m.bb((-4.35,11.8,-2.35),(4.35,12.8,2.35),'rete')
    for _a,g,sx in LATI:
        with m.osso(g): c=sx*1.9; guscio(m,c-2,c+2,2.8,12,-2,2,.3,'rete'); ciuffi(m,8+sx,c-1.8,c+1.8,3.6,11.4,-2,2,36,(1.4,2.8),'nsn'+('e' if sx>0 else 'w'),.45); m.b((c,6.0,-2.6),(3.4,2.4,.7),'cuoio')
def stivali_w(m):
    stivali_t(m,'cuoio')
    for _a,g,sx in LATI:
        with m.osso(g): c=sx*1.9; ciuffi(m,12+sx,c-2,c+2,3.4,4.6,-2.4,2.4,12,(1.0,1.8),'ns'+('e' if sx>0 else 'w'),.5)
# ---- Mastiff: imbottitura spessa, collare alto, visiera blindata
def elmo_m(m):
    with m.osso('head'):
        calotta(m,'eod',.55,25.0,False); m.bb((-5.3,24.0,-.4),(5.3,29.4,5.3),'eod'); [m.bb((sx*4.6,24.2,-4.9),(sx*5.5,30.4,.4),'eod_s') for sx in(1,-1)]
        m.bb((-4.9,24.6,-6.1),(4.9,31.3,-5.3),'vetro_e'); [m.bb((sx*4.7,24.2,-6.3),(sx*5.4,31.7,-4.9),'eod_p') for sx in(1,-1)]; m.bb((-5.4,31.2,-6.3),(5.4,32.2,-4.8),'eod_p'); m.bb((-5.4,23.8,-6.3),(5.4,24.8,-4.8),'eod_p')
        for sx in(1,-1): m.cil((sx*5.6,29.2,-1.6),2.2,.5,'acciaio_nero','x',12); m.vite(5.8,29.2,-1.6,.6,'acciaio_chiaro',sx); m.b((sx*3.4,33.4,-3.4),(1.8,1.2,1.6),'polimero'); m.cil((sx*3.4,33.4,-4.3),1.1,.2,'bianco',n=12)
        m.bb((-1.2,33.6,-2.0),(1.2,34.6,3.6),'eod_s'); m.b((0,29.0,5.6),(3.0,3.4,1.0),'polimero')
def giacca_m(m):
    with m.osso('body'):
        guscio(m,-4,4,11.6,24,-2,2,1.0,'eod'); m.b((0,19.4,-3.8),(7.6,7.4,1.7),'eod_p',(-3,0,0)); m.b((0,13.6,-3.7),(7.0,3.8,1.5),'eod_p',(5,0,0)); [m.bb((-4.9,y,-3.2),(4.9,y+.3,3.2),'eod_s') for y in(15.2,17.4,21.8)]; m.b((0,19.6,-4.75),(3.6,1.1,.12),'bianco',(-3,0,0),bordo=False)
        m.bb((-5.8,23.0,-5.2),(5.8,26.4,-4.2),'eod'); m.bb((-5.8,23.0,4.2),(5.8,28.2,5.4),'eod'); [m.bb((sx*4.8,23.0,-5.0),(sx*5.9,27.4,5.2),'eod') for sx in(1,-1)]; m.bb((-6.0,26.2,-5.3),(6.0,26.8,-4.1),'eod_s')
        m.b((0,10.0,-3.2),(4.2,4.6,1.2),'eod_p',(4,0,0)); m.bb((-2.6,14.0,3.0),(2.6,21.6,4.8),'eod_s'); m.bb((-1.8,15.0,4.8),(1.8,18.0,5.4),'polimero'); m.b((1.2,19.6,4.95),(.5,.5,.2),'verde',bordo=False); m.bb((-5.1,11.6,-3.2),(5.1,12.8,3.2),'cordura_nera'); [m.b((sx*3.0,16.2,-4.8),(1.6,2.4,.7),'cordura_nera') for sx in(1,-1)]
    for a,_l,sx in LATI:
        with m.osso(a):
            x0,x1=(4,8) if sx>0 else (-8,-4); guscio(m,x0,x1,12.4,24,-2,2,.75,'eod'); m.b((sx*6.8,23.8,0),(5.4,2.6,6.4),'eod',(0,0,sx*-10)); m.b((sx*8.8,18.6,0),(.8,6.6,4.8),'eod_p'); m.b((sx*6.1,15.2,-2.9),(4.4,4.6,.7),'eod_p'); [m.bb((x0-.85,y,-2.85),(x1+.85,y+.35,2.85),'eod_s') for y in(17.4,21.0)]; guscio(m,x0,x1,11.6,13.0,-2,2,.6,'gomma')
def gambe_m(m):
    with m.osso('body'): m.bb((-4.8,11.2,-2.8),(4.8,12.8,2.8),'eod_s')
    for _a,g,sx in LATI:
        with m.osso(g): c=sx*1.9; guscio(m,c-2,c+2,2.6,12,-2,2,.55,'eod'); m.b((c,9.4,-3.1),(4.2,4.4,1.1),'eod_p',(-3,0,0)); m.b((c,6.0,-3.3),(4.2,2.4,1.5),'eod_s'); m.b((c,3.8,-3.0),(4.0,2.4,1.1),'eod_p',(3,0,0)); m.b((c+sx*2.9,7.4,0),(.7,7.6,4.0),'eod_p'); [m.b((c,y,.4),(5.4,.5,4.4),'eod_s') for y in(4.9,7.7)]
def stivali_m(m): stivali_t(m,'eod','eod_p')
# ---- Biosafe: tuta stagna, visiera larga, filtri e bombola
def cappuccio_b(m):
    with m.osso('head'):
        m.bb((-4.6,24.2,-4.4),(4.6,32.7,4.7),'giallo_t'); m.bb((-4.0,32.7,-3.6),(4.0,33.2,4.0),'giallo_t'); m.bb((-4.9,23.8,-4.2),(4.9,25.2,4.9),'giallo_s'); m.bb((-4.0,27.0,-5.0),(4.0,31.6,-4.4),'gomma_n'); m.bb((-3.5,27.5,-5.12),(3.5,31.1,-4.95),'vetro_t')
        m.b((0,25.7,-5.0),(4.4,2.4,1.5),'gomma_n',(8,0,0)); m.cil((0,25.6,-5.9),1.4,.5,'acciaio_medio',n=12)
        for sx in(1,-1):
            with m.tr((0,sx*-34,0),(sx*2.2,25.4,-5.3)): m.cil((sx*2.3,25.3,-6.2),2.3,1.7,'giallo_s',n=12); m.cil((sx*2.3,25.3,-7.1),2.4,.3,'gomma_n',n=12)
            m.cil((sx*2.4,33.2,.4),.5,7.0,'giallo_s',n=8)
def tuta_b(m):
    with m.osso('body'):
        guscio(m,-4,4,11.8,24,-2,2,.55,'giallo_t'); m.bb((-.35,12.6,-2.75),(.35,23.4,-2.5),'gomma_n'); m.bb((-4.75,22.6,-2.75),(4.75,24.5,2.75),'giallo_s'); m.bb((-4.8,12.0,-2.8),(4.8,13.2,2.8),'gomma_n'); m.b((0,12.6,-3.0),(1.5,1.4,.35),'acciaio_medio'); m.b((-2.4,20.2,-2.68),(2.4,2.4,.16),'nero',bordo=False); m.b((-2.4,20.2,-2.78),(1.3,1.3,.1),'giallo_t',(0,0,45),bordo=False)
        m.b((2.4,18.4,-2.9),(2.2,3.2,.8),'gomma_n'); m.b((2.4,19.2,-3.35),(1.4,.9,.1),'verde',bordo=False); [m.bb((sx*2.4,13.4,-2.72),(sx*3.2,24.6,-2.5),'gomma_n') for sx in(1,-1)]
        for sx in(1,-1): m.cil((sx*1.7,18.0,4.6),3.0,8.4,'giallo_s','y',12); m.cil((sx*1.7,22.4,4.6),2.2,.6,'acciaio_medio','y',12); m.cil((sx*1.7,22.9,4.6),1.0,.7,'acciaio_nero','y',12)
        m.bb((-3.6,14.6,2.6),(3.6,15.6,6.3),'gomma_n'); m.bb((-3.6,20.0,2.6),(3.6,21.0,6.3),'gomma_n'); m.bb((-2.6,14.0,2.55),(2.6,22.4,3.2),'gomma_n')
    for a,_l,sx in LATI:
        with m.osso(a): x0,x1=(4,8) if sx>0 else (-8,-4); guscio(m,x0,x1,14.0,24,-2,2,.45,'giallo_t'); m.bb((x0-.45,24.0,-2.45),(x1+.45,24.4,2.45),'giallo_t'); m.bb((x0-.6,18.0,-2.6),(x1+.6,18.7,2.6),'giallo_s'); guscio(m,x0,x1,11.8,14.4,-2,2,.55,'gomma_n'); m.bb((x0-.75,14.0,-2.75),(x1+.75,14.8,2.75),'gomma_n')
def gambe_b(m):
    with m.osso('body'): m.bb((-4.5,11.6,-2.5),(4.5,12.6,2.5),'giallo_t')
    for _a,g,sx in LATI:
        with m.osso(g): c=sx*1.9; guscio(m,c-2,c+2,2.8,12,-2,2,.38,'giallo_t'); m.b((c,6.2,-2.5),(3.6,2.8,.4),'giallo_s'); m.bb((c-2.5,9.4,-2.5),(c+2.5,9.9,2.5),'giallo_s'); tasca(m,c+sx*0,8.6,2.3,2.4,2.2,.5,'giallo_s',1)
def stivali_b(m):
    for _a,g,sx in LATI:
        with m.osso(g): c=sx*1.9; guscio(m,c-2,c+2,.4,5.4,-2,2,.55,'gomma_n'); m.bb((c-2.65,-.05,-3.4),(c+2.65,.9,2.75),'giallo_s'); m.bb((c-2.4,.7,-3.3),(c+2.4,2.3,-2.3),'gomma_n'); m.b((c,2.4,-2.8),(3.8,1.2,.7),'gomma_n',(-30,0,0)); m.bb((c-2.8,4.9,-2.8),(c+2.8,5.7,2.8),'gomma_n')
# ---- Airborne: elmo con occhiali, imbracatura e paracadute
def elmo_a(m):
    with m.osso('head'):
        calotta(m,'blu_vs',0,26.8); cinturino(m); m.bb((-4.75,28.7,-4.85),(4.75,29.2,4.75),'cinghia'); m.bb((-4.0,30.0,-5.5),(4.0,32.2,-4.4),'gomma_n'); [m.bb((sx*.35 if sx>0 else -3.6,30.35,-5.62),(3.6 if sx>0 else -.35,31.85,-5.45),'vetro_t') for sx in(1,-1)]; [m.bb((sx*4.62,30.6,-4.0),(sx*4.85,31.5,4.6),'cinghia') for sx in(1,-1)]; m.bb((-4.8,30.6,4.5),(4.8,31.5,4.8),'cinghia')
        m.b((0,24.9,-4.5),(2.6,1.2,.9),'cuoio'); m.b((4.4,26.4,-2.4),(.24,.24,3.4),'acciaio_nero',(20,-12,0)); m.b((3.0,25.6,-4.7),(1.6,.5,.5),'gomma',(0,20,0))
def imbraco_a(m):
    with m.osso('body'):
        guscio(m,-4,4,11.9,24,-2,2,.4,'blu_v'); m.bb((-4.5,23.4,-2.5),(4.5,24.5,2.5),'blu_vs')
        for sx in(1,-1): m.bb((sx*2.2,12.6,-2.72),(sx*3.2,24.6,-2.4),'cinghia'); m.bb((sx*2.2,24.4,-2.6),(sx*3.2,24.8,3.0),'cinghia'); m.b((sx*2.7,20.6,-2.85),(1.3,.9,.3),'acciaio_medio'); m.b((sx*2.7,14.6,-2.85),(1.3,.9,.3),'acciaio_medio')
        m.bb((-3.2,19.0,-2.74),(3.2,19.9,-2.42),'cinghia'); m.b((0,19.4,-3.0),(1.7,1.6,.5),'acciaio'); m.b((0,15.6,-3.6),(6.2,3.6,2.2),'verde_z'); m.b((0,17.0,-4.0),(6.4,1.0,1.6),'blu_vs'); m.b((3.3,16.0,-3.8),(.5,1.4,1.0),'rosso'); m.bb((-4.6,12.0,-2.7),(4.6,13.0,2.7),'cinghia')
        m.b((0,18.0,4.4),(7.2,10.4,4.0),'verde_z'); m.b((0,18.0,6.45),(5.6,8.4,.3),'blu_vs'); [m.b((x,18.0,6.62),(.5,8.6,.12),'cinghia') for x in(-1.9,1.9)]; m.b((0,23.4,4.4),(6.0,.8,3.2),'blu_vs'); m.b((-3.7,21.0,4.0),(.4,1.8,1.0),'rosso')
    for a,_l,sx in LATI:
        with m.osso(a): x0,x1=(4,8) if sx>0 else (-8,-4); guscio(m,x0,x1,12.6,24,-2,2,.34,'blu_v'); m.bb((x0-.34,24.0,-2.34),(x1+.34,24.3,2.34),'blu_v'); m.b((sx*8.42,21.2,0),(.16,2.0,2.0),'blu_vs'); m.b((sx*8.52,21.3,0),(.06,.5,1.5),'bianco',bordo=False); m.b((sx*8.52,20.6,0),(.06,.5,.5),'bianco',bordo=False); guscio(m,x0,x1,11.8,13.4,-2,2,.45,'cuoio')
MAT['verde_z']=((78,84,60),.12,.12,.05,'stoffa')
def pantaloni_a(m):
    with m.osso('body'): m.bb((-4.35,11.8,-2.35),(4.35,12.9,2.35),'blu_v')
    for _a,g,sx in LATI:
        with m.osso(g): c=sx*1.9; guscio(m,c-2,c+2,4.2,12,-2,2,.36,'blu_v'); guscio(m,c-2,c+2,3.6,5.2,-2,2,.6,'blu_v'); m.b((c+sx*2.7,8.4,0),(.8,3.4,2.8),'blu_vs'); m.b((c+sx*2.85,9.7,0),(.7,.8,2.95),'blu_v'); m.b((c,10.4,0),(5.0,.7,5.0),'cinghia'); m.b((c,6.6,-2.5),(3.2,2.6,.35),'blu_vs')
def vela():
    """paracadute aperto: spicchi della calotta e funi, modello e texture a parte"""
    m=Modello('vela'); m.info['classe']='banco'; Y=78
    for i in range(12):
        a=i*30; c='vela_a' if i%2 else 'vela_b'; R=lambda r:(math.sin(a*D)*r,math.cos(a*D)*r)
        for r,y,w,l,t in((25,Y-9,14.0,9,-62),(19,Y-2.6,11.6,9,-34),(11,Y+1.6,8.0,9.4,-14)): x,z=R(r); m.b((x,y,z),(w,.7,l),c,(0,a,0)); m.cubi[-1].R=euler(0,a,0)@euler(-t,0,0)
        x,z=R(27.5); p0=np.array([x,Y-13.5,z]); p1=np.array([2.7*(1 if x>0 else -1),24.6,1.0 if z<0 else 2.2]); d=p1-p0; L=np.linalg.norm(d); y=d/L; e1=nrm_(np.cross(y,[0,0,1.])); m.b(tuple((p0+p1)/2),(.35,L,.35),'cinghia',bordo=False); m.cubi[-1].R=np.stack([e1,y,np.cross(e1,y)],1)
    m.b((0,Y+2.6,0),(8,.7,8),'vela_a'); 
    for q in m.cubi: q.bone='body'
    cuoci(m,2.2,256); return m
nrm_=lambda v:np.array(v)/np.linalg.norm(v)
NUOVI={
 'wraith_hood':("Norden Wraith Hood",'head',cappuccio_w,2,300,"Leaves and burlap. Full Wraith set: crouched shots are twice as accurate.",{'wheat':4,'string':2,'green_dye':1}),
 'wraith_cloak':("Norden Wraith Cloak",'chest',mantella_w,5,420,"Ghillie jacket. Full set: tighter shots and less recoil while crouched.",{'wheat':8,'kevlar_fabric':2,'string':4,'green_dye':2}),
 'wraith_pants':("Norden Wraith Pants",'legs',pantaloni_w,4,390,"Netting covered in strips of cloth.",{'wheat':6,'kevlar_fabric':1,'string':3,'green_dye':1}),
 'wraith_boots':("Norden Wraith Boots",'feet',stivali_w,2,340,"Soft soles for long stalks.",{'wheat':3,'leather':3}),
 'mastiff_helmet':("Ravelin Mastiff Helmet",'head',elmo_m,3,560,"Bomb disposal helmet. Flashbangs do not blind you.",{'kevlar_fabric':3,'ballistic_plate':2,'glass':3}),
 'mastiff_jacket':("Ravelin Mastiff Jacket",'chest',giacca_m,8,760,"Padding and high collar. Full Mastiff set: 80% less explosion damage.",{'kevlar_fabric':8,'ballistic_plate':4,'wool':3}),
 'mastiff_legs':("Ravelin Mastiff Leggings",'legs',gambe_m,6,700,"Thick armored padding.",{'kevlar_fabric':5,'ballistic_plate':3,'wool':2}),
 'mastiff_boots':("Ravelin Mastiff Boots",'feet',stivali_m,3,600,"Blast resistant overboots.",{'kevlar_fabric':2,'ballistic_plate':1,'leather':3}),
 'biosafe_hood':("Varga Biosafe Hood",'head',cappuccio_b,2,300,"Sealed hood with filters: no poison, no toxic gas.",{'kevlar_fabric':1,'glass':3,'coal':4,'yellow_dye':1}),
 'biosafe_suit':("Varga Biosafe Suit",'chest',tuta_b,5,420,"Airtight, with its own tanks. Full Biosafe set: fire does not hurt you.",{'kevlar_fabric':4,'iron':3,'slime':2,'yellow_dye':2}),
 'biosafe_pants':("Varga Biosafe Trousers",'legs',gambe_b,4,390,"Rubberized trousers.",{'kevlar_fabric':3,'slime':1,'yellow_dye':1}),
 'biosafe_boots':("Varga Biosafe Boots",'feet',stivali_b,2,340,"Tall rubber boots.",{'leather':3,'slime':2,'yellow_dye':1}),
 'airborne_helmet':("Falk Airborne Helmet",'head',elmo_a,2,340,"Jump helmet with goggles.",{'kevlar_fabric':2,'iron':1,'glass':2}),
 'airborne_harness':("Falk Airborne Harness",'chest',imbraco_a,5,460,"Parachute pack. Full Airborne set: crouch while falling to open it.",{'kevlar_fabric':3,'wool':6,'string':6,'iron':2}),
 'airborne_pants':("Falk Airborne Trousers",'legs',pantaloni_a,4,430,"Reinforced for hard landings.",{'kevlar_fabric':3,'leather':2}),
 'airborne_boots':("Falk Jump Boots",'feet',lambda m:stivali_t(m,'cuoio'),2,420,"Soften landings: 40% less fall damage.",{'kevlar_fabric':1,'leather':4,'slime':1}),
}
EQUIP.update(NUOVI); PROIETTILI.update({'wraith_cloak':.15,'mastiff_jacket':.45,'biosafe_suit':.05,'airborne_harness':.25})
SET_NUOVI=[("Wraith set",[k for k in NUOVI if k.startswith('wraith')]),("Mastiff set",[k for k in NUOVI if k.startswith('mastiff')]),("Biosafe set",[k for k in NUOVI if k.startswith('biosafe')]),("Airborne set",[k for k in NUOVI if k.startswith('airborne')])]
APERTO="!(c.is_first_person ?? 0.0) && !q.is_on_ground && q.is_sneaking && (q.vertical_speed < -0.5)"
def scrivi_vela(RP,J,PNG):
    m=vela(); g=geo_equip(m,'vela'); g['minecraft:geometry'][0]['description'].update(visible_bounds_width=10,visible_bounds_height=12,visible_bounds_offset=[0,4,0]); J(f"{RP}/models/entity/arsenale/equip_vela.geo.json",g); PNG(f"{RP}/textures/entity/arsenale/equip_vela.png",m.tex); p=f"{RP}/attachables/equip/airborne_harness.json"; a=json.load(open(p)); d=a['minecraft:attachable']['description']
    d['geometry']['vela']="geometry.arsenale.equip.vela"; d['textures']['vela']="textures/entity/arsenale/equip_vela"; d['render_controllers'].append("controller.render.arsenale.paracadute"); J(p,a)
    J(f"{RP}/render_controllers/arsenale_paracadute.render_controllers.json",{"format_version":"1.8.0","render_controllers":{"controller.render.arsenale.paracadute":{"geometry":"Geometry.vela","materials":[{"*":"Material.default"}],"textures":["Texture.vela"],"part_visibility":[{"*":APERTO}]}}}); return m
def foto_nuovi(uscita):
    from PIL import Image,ImageDraw,ImageFont
    MAT.setdefault('pelle',((170,125,100),.03,.05,.05,'piatto')); MAT.setdefault('maglia',((28,120,118),.03,.05,.05,'piatto')); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); o=omino(); out=Image.new('RGB',(2000,1560),(33,37,43)); d=ImageDraw.Draw(out); M={k:modello_equip(k) for k in NUOVI}
    for n,(tit,s) in enumerate(SET_NUOVI):
        for r,gy in enumerate((208,28)):
            t=Tela(400,740,3); V=M4(euler(10,0,0)@euler(0,gy,0))@M4(None,(0,-16.5,0)); t.disegna(o,V,orto=19.5); [t.disegna(M[k],V,orto=19.5) for k in s]; out.paste(Image.fromarray(t.fine((33,37,43))),(n*400,r*780)); d.text((n*400+200,760+r*780),tit+('' if not r else ' (back)'),font=F,fill=(235,235,235),anchor='mm')
    v=vela(); t=Tela(400,1500,2); V=M4(euler(-6,0,0)@euler(0,200,0))@M4(None,(0,-46,0)); [t.disegna(x,V,orto=6.4) for x in [o,v]+[M[k] for k in SET_NUOVI[3][1]]]; out.paste(Image.fromarray(t.fine((33,37,43))),(1600,0)); d.text((1800,1540),"Parachute open",font=F,fill=(235,235,235),anchor='mm'); out.save(uscita)
if __name__=='__main__': import sys; foto_nuovi(sys.argv[1] if len(sys.argv)>1 else '/tmp/eq.png')
