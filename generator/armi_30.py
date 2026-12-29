"""Armi aggiunte nella 3.0: tre ad avancarica (pietra focaia, palla e polvere), una sciabola e tre moderne"""
from armi_19 import *
MAT.update({'acciaio_an':((138,132,124),.12,.45,.55,'metallo'),'carta_p':((206,190,154),.08,.10,.08,'polimero'),'pietra_f':((70,64,60),.10,.20,.10,'polimero'),'noce':((104,62,36),.14,.30,.22,'legno') if 'legno' in MAT else ((104,62,36),.14,.30,.22,'polimero'),'verde_t':((62,74,62),.08,.30,.20,'polimero')})
def acciarino(m,x,y,z):
    """meccanismo a pietra focaia sul fianco destro: piastra, scodellino, martellina e cane (osso 'cane', armato a riposo)"""
    m.bb((x,y-.42,z-1.7),(x+.16,y+.36,z+1.7),'acciaio_an'); m.b((x+.08,y-.02,z+1.85),(.16,.5,.5),'acciaio_an',(45,0,0)); [m.vite(x+.1,yy,zz,.26,'acciaio_chiaro') for yy,zz in((y-.05,z-1.2),(y-.1,z+1.2))]
    m.b((x+.30,y+.36,z-.75),(.46,.20,.70),'ottone'); m.b((x+.32,y+.86,z-1.18),(.40,.92,.14),'acciaio_chiaro',(-14,0,0)); m.b((x+.32,y+.46,z-1.0),(.36,.14,.56),'acciaio_an'); m.b((x+.24,y+.02,z-1.25),(.10,.12,.9),'acciaio_an',(-18,0,0))
    with m.osso('cane',(x+.26,y,z+.55)):
        m.cil((x+.22,y,z+.55),.62,.16,'acciaio_an','x',10); m.b((x+.30,y+.50,z+.78),(.22,1.0,.32),'acciaio_an',(18,0,0)); m.b((x+.30,y+1.05,z+.62),(.26,.30,.66),'acciaio_an',(-8,0,0)); m.b((x+.30,y+1.28,z+.48),(.30,.12,.60),'acciaio_chiaro',(-8,0,0)); m.b((x+.30,y+1.14,z+.16),(.26,.13,.36),'pietra_f',(-8,0,0)); m.b((x+.30,y+1.50,z+.86),(.12,.40,.12),'acciaio_an',(30,0,0))
def bacchetta(m,y,z0,z1):
    """bacchetta di caricamento sotto la canna; nella ricarica esce, entra nella canna e spinge la palla"""
    with m.osso('bacchetta',(0,y,z0)): m.cil((0,y,(z0+z1)/2),.26,z1-z0,'legno_scuro',n=8); m.cil((0,y,z0-.18),.40,.40,'ottone',n=8)
    m.info['bacchetta']=(y,z0,z1-z0)
@arma('flint','pistola')
def _(m):
    y=1.35; m.info.update(mira=2.22,avancarica=True)
    m.b((0,.40,1.5),(1.06,1.5,2.4),'noce',(-18,0,0)); m.b((0,-.75,2.35),(1.02,2.3,1.65),'noce',(-32,0,0)); m.b((0,-2.25,3.25),(1.08,1.6,1.65),'noce',(-42,0,0)); m.b((0,-3.15,3.85),(1.34,.95,1.75),'ottone',(-42,0,0)); m.b((0,-3.62,4.2),(1.0,.36,1.25),'ottone',(-42,0,0)); m.cil((0,-3.80,4.36),.5,.2,'acciaio_an','y',8)
    m.b((0,-.45,3.2),(.44,2.4,.12),'ottone',(-32,0,0)); [m.b((s*.53,-1.0,2.5),(.04,1.7,.95),'legno_zigrino',(-32,0,0)) for s in(1,-1)]
    m.bb((-.56,.30,-8.8),(.56,1.20,.9),'noce'); m.b((0,.30,-4.2),(.80,.30,9.2),'noce'); m.bb((-.62,.12,-9.2),(.62,1.24,-8.7),'ottone')
    canna(m,y,-11.8,.6,1.02,'acciaio_an',foro=.62); m.cil((0,y,-11.6),1.20,.42,'ottone',n=12); m.cil((0,y,-4.0),1.10,.28,'ottone',n=12); m.b((0,y+.46,.35),(.8,.26,1.3),'acciaio_an')
    bacchetta(m,.12,-11.0,-2.6); [m.b((0,.16,zz),(.52,.36,.34),'ottone') for zz in(-8.0,-5.0)]
    acciarino(m,.55,.98,-1.2); m.bb((-.66,.55,-2.7),(-.55,1.20,.7),'ottone'); m.cil((-.70,.88,-.2),.56,.08,'acciaio_an','x',12); m.b((-.70,.88,-1.7),(.04,.14,1.4),'acciaio_an')
    guardia(m,-2.9,1.0,-.05,1.35,.42,'ottone'); grilletto(m,-1.3,-.05,'acciaio_an'); m.b((0,y+.60,-11.1),(.12,.32,.26),'ottone'); m.bb((-.34,y+.48,-.5),(-.12,y+.86,-.2),'acciaio_an'); m.bb((.12,y+.48,-.5),(.34,y+.86,-.2),'acciaio_an')
    fiamma(m,y,-11.9,4.4); mano_destra(m,-30,1.1,1.7)
@arma('musket','lunga')
def _(m):
    y=1.55; m.info['avancarica']=True
    m.b((0,.18,1.7),(1.14,1.55,4.0),'noce',(-15,0,0)); calcio_legno(m,-.32,3.0,9.6,'noce',1.6,'ottone'); m.b((0,-1.3,8.6),(1.28,.18,1.5),'ottone',(18,0,0))
    m.bb((-.62,.35,-19.8),(.62,1.42,1.2),'noce'); m.b((0,.34,-9.4),(.86,.34,20.0),'noce'); m.bb((-.70,.1,-3.4),(.70,1.5,.6),'noce')
    canna(m,y,-23.6,.8,.98,'acciaio_an',foro=.62); [(m.bb((-.70,.08,zz-.24),(.70,1.66,zz+.24),'ottone'),m.cil((0,y,zz),1.16,.48,'ottone',n=12)) for zz in(-6.6,-13.0,-19.4)]; m.tubo((0,-.38,-13.0),.95,.14,.14,'acciaio_an','x',10); m.b((0,y+.44,.3),(.78,.24,1.6),'acciaio_an')
    bacchetta(m,.05,-21.6,-7.0); acciarino(m,.68,1.0,-1.3); m.bb((-.78,.62,-2.9),(-.68,1.18,.6),'ottone'); m.vite(.68,.9,-2.2,.3,'acciaio_chiaro')
    guardia(m,-3.0,1.0,-.05,1.4,.42,'ottone'); grilletto(m,-1.3,-.05,'acciaio_an')
    # baionetta a zoccolo, sfalsata a destra
    m.tubo((0,y,-22.6),1.34,1.6,.17,'acciaio_an',n=12); m.b((.78,y,-23.0),(.50,.34,.40),'acciaio_an'); m.b((1.02,y,-23.7),(.32,.32,1.4),'acciaio_an'); m.b((1.02,y,-27.2),(.46,.46,6.2),'acciaio_chiaro',(0,0,45)); m.b((1.02,y,-31.0),(.32,.32,1.8),'acciaio_chiaro',(0,0,45)); m.b((1.02,y,-32.1),(.16,.16,.8),'filo',(0,0,45),bordo=False)
    m.b((0,y+.62,-21.2),(.12,.34,.34),'ottone'); m.bb((-.42,y+.44,-3.2),(-.14,y+.86,-2.9),'acciaio_an'); m.bb((.14,y+.44,-3.2),(.42,y+.86,-2.9),'acciaio_an'); m.info['mira']=y+.76
    fiamma(m,y,-23.7,5.2); mano_destra(m,-30,1.15,1.8); mano_sinistra(m,.1,-9.4,1.5)
@arma('tromb','lunga')
def _(m):
    y=1.6; m.info['avancarica']=True
    m.b((0,.18,1.7),(1.20,1.60,4.0),'legno_scuro',(-15,0,0)); calcio_legno(m,-.32,3.0,8.2,'legno_scuro',1.5,'ottone'); m.bb((-.76,.05,-3.6),(.76,1.55,.8),'legno_scuro'); m.bb((-.68,.25,-9.6),(.68,1.35,-3.2),'legno_scuro'); m.b((0,.26,-6.4),(.94,.36,6.4),'legno_scuro'); m.bb((-.76,.1,-10.0),(.76,1.5,-9.5),'ottone')
    # canna di ottone che si allarga come una campana
    m.cil((0,y,-3.0),1.50,7.6,'ottone',n=12); m.cil((0,y,.3),1.62,.8,'ottone',n=12); m.cil((0,y,-7.0),1.62,.34,'ottone',n=12)
    for i in range(9): t=i/8; m.tubo((0,y,-7.2-i*.86),1.44+1.75*t**2.1,.90,.24+.02*i,'ottone',n=16)
    m.tubo((0,y,-14.35),3.50,.42,.34,'ottone',n=16); m.cil((0,y,-10.6),1.10,.10,'nero',n=12); [m.b((0,y+.80+.0*i,-1.0-i*1.4),(.5,.10,.7),'acciaio_an') for i in range(3)]
    m.info['bocca']=(0,y,-14.6); bacchetta(m,-.05,-11.4,-4.0); acciarino(m,.74,1.05,-1.3); m.bb((-.86,.55,-2.9),(-.74,1.25,.6),'ottone'); m.cil((-.90,.9,-1.1),.8,.08,'acciaio_an','x',12)
    guardia(m,-3.0,1.0,-.05,1.45,.46,'ottone'); grilletto(m,-1.3,-.05,'acciaio_an'); m.tubo((-.95,.5,-4.6),1.1,.16,.16,'acciaio_an','x',10); m.b((0,y+1.0,-8.4),(.12,.30,.30),'acciaio_an'); m.info['mira']=y+1.72; m.b((0,y+1.62,-14.2),(.14,.30,.26),'acciaio_an')
    fiamma(m,y,-14.6,8.5); mano_destra(m,-30,1.2,1.8); mano_sinistra(m,.0,-7.0,1.6)
@arma('tri12','lunga')
def _(m):
    # tre canne basculanti, calcio sintetico regolabile
    y=1.35; z0=-16.0; impugnatura(m,3.9,1.15,1.9,-20,'polimero','zigrino'); m.bb((-1.06,-.10,-3.6),(1.06,1.30,1.9),'acciaio_nero'); m.bb((-.66,1.20,-3.6),(.66,2.75,1.7),'acciaio_nero'); [m.b((s*.80,1.62,-.95),(.52,.52,5.2),'acciaio_nero',(0,0,45)) for s in(1,-1)]
    [m.vite(1.06,.55,zz,.42,'acciaio_medio') for zz in(-3.0,1.3)]; m.b((1.08,.60,-1.0),(.05,.70,2.6),'acciaio_medio'); m.b((-1.08,.60,-1.0),(.05,.70,2.6),'acciaio_medio'); m.b((0,2.86,.9),(.46,.22,1.5),'rosso_f'); m.b((.72,2.2,.4),(.24,.30,.9),'acciaio_medio')
    guardia(m,-2.9,-.4,0,1.6,.5,'polimero'); grilletto(m,-1.5,-.05,'rosso_f'); m.pivot['canne']=(0,.1,-3.5)
    with m.osso('canne'):
        L=-z0-3.6; zc=(z0-3.6)/2; G=((.56,1.05),(-.56,1.05),(0,2.02))
        for x,h in G: m.cil((x,h,zc),1.10,L,'acciaio_nero',n=12); bocca(m,h,z0-.01,.80,x); m.cil((x,h,z0+.35),1.24,.70,'acciaio_medio',n=12); m.cil((x,h,-3.58),.86,.05,'ottone',n=8)
        [m.b((0,1.45,zz),(1.9,1.7,.36),'acciaio_nero') for zz in(-14.2,-11.6)]; m.bb((-.42,2.45,z0+.9),(.42,2.72,-3.8),'acciaio_nero')
        for i in range(8): m.b((0,2.78,-5.0-i*1.1),(.40,.14,.5),'nero')
        m.bb((-1.24,.10,-10.6),(1.24,1.62,-3.8),'polimero'); [m.b((s*1.10,1.55,-7.2),(.46,.46,6.6),'polimero',(0,0,45)) for s in(1,-1)]; feritoie(m,1.24,.86,-10.2,-4.2,4,.36); m.b((0,.12,-7.2),(1.7,.5,6.4),'polimero')
        m.b((0,2.96,z0+.8),(.16,.36,.5),'rosso_f')
    m.bb((-.34,2.70,.2),(.34,3.0,.6),'acciaio_nero'); m.info['mira']=3.08
    m.cil((0,1.35,4.6),1.0,5.6,'acciaio_nero',n=8); m.bb((-.62,.2,5.2),(.62,2.15,10.0),'polimero'); m.bb((-.52,-1.9,7.6),(.52,.4,10.0),'polimero'); m.b((0,-.2,6.4),(.98,.5,3.4),'polimero',(30,0,0)); m.bb((-.66,-2.2,10.0),(.66,2.3,10.5),'gomma'); m.b((0,2.26,7.6),(.9,.3,3.6),'gomma')
    # cartucce di riserva sul fianco sinistro
    m.bb((-1.22,.35,-3.2),(-1.06,1.0,1.4),'polimero'); [(m.cil((-1.42,.85,-2.8+i*.95),.66,1.5,'rosso_f','y',10),m.cil((-1.42,.02,-2.8+i*.95),.70,.30,'ottone','y',10)) for i in range(5)]
    fiamma(m,1.5,z0-.1,7.5); mano_destra(m,-20,1.15,1.9); mano_sinistra(m,.0,-7.2,2.3); m.genitore['mano_s']='canne'
@arma('p57','pistola')
def _(m):
    z=pistola(m,L=8.2,h=1.16,carr='verde_t',telaio='polimero',zig='zigrino',lg=3.9,pg=1.9); canna(m,.95,z-1.7 if False else -8.1,-6.3,.62,'acciaio'); [m.cil((0,.95,-7.0-i*.35),.72,.14,'acciaio_medio',n=12) for i in range(3)]; fiamma(m,.95,-8.2,3.0)
    with m.osso('carrello'):
        for i in range(4):
            for s in(1,-1): m.b((s*.55,1.08,-2.5-i*.85),(.03,.44,.46),'acciaio_nero',(-18,0,0),facce=['east' if s>0 else 'west'],bordo=False)
        m.bb((-.30,1.40,-5.6),(.30,1.56,-2.2),'acciaio_nero')
    m.b((0,-.42,-4.7),(.72,.56,1.9),'polimero_grigio'); m.cil((0,-.40,-5.72),.44,.16,'acciaio_nero',n=10); m.cil((0,-.40,-5.82),.30,.06,'luce_b',n=10); m.b((.58,.18,-1.2),(.12,.20,.9),'rosso_f')
    with m.osso('caricatore'):
        with m.tr((-16,0,0)): m.bb((-.62,-4.95,-1.02),(.62,-4.32,1.12),'polimero_grigio')
@arma('hx64','lunga')
def _(m):
    # mitraglietta con caricatore elicoidale sotto la canna
    y=1.7; impugnatura(m,3.8,1.15,1.9,-14,'polimero','zigrino'); m.bb((-.74,-.05,-5.4),(.74,2.3,3.6),'polimero_grigio'); m.bb((-.60,2.2,-5.2),(.60,2.55,3.4),'acciaio_nero'); [m.vite(.74,yy,zz,.32) for yy,zz in((.4,-4.8),(.45,3.0),(1.9,3.0))]; m.b((.76,1.6,-1.6),(.05,.66,2.1),'acciaio_chiaro')
    guardia(m,-3.0,-.7,0,1.55,.5,'polimero_grigio'); grilletto(m,-1.6); m.bb((-.70,1.0,-14.0),(.70,2.4,-5.2),'polimero_grigio'); [m.b((s*.72,1.95,-7.0-i*1.6),(.03,.42,1.0),'nero',facce=['east' if s>0 else 'west'],bordo=False) for i in range(4) for s in(1,-1)]; m.slitta(0,2.4,-13.4,3.0,.95,'acciaio_nero')
    canna(m,y,-17.0,-14.0,.74,'acciaio'); m.tubo((0,y,-15.8),1.22,2.2,.16,'acciaio_nero','z',12); [m.b((s*.62,y,-15.1-i*.62),(.02,.36,.30),'nero',facce=['east' if s>0 else 'west'],bordo=False) for i in range(3) for s in(1,-1)]
    with m.osso('carrello',(0,2.0,0)): m.b((-.92,2.0,-4.2),(.46,.36,.6),'acciaio_nero')
    m.info['corsa']=1.3
    with m.osso('caricatore',(0,-.1,-9.0)):
        m.cil((0,-.15,-9.0),2.10,8.6,'polimero',n=16); m.cil((0,-.15,-13.5),1.86,.5,'acciaio_nero',n=16); m.cil((0,-.15,-4.6),1.90,.4,'acciaio_nero',n=16); m.cil((0,-.15,-13.8),.9,.2,'acciaio_medio',n=12)
        for i in range(22): a=i*38; m.b((1.05*math.sin(a*D),-.15+1.05*math.cos(a*D),-12.8+i*.36),(.72,.12,.30),'polimero_grigio',(0,0,-a),bordo=False)
        for s in(1,-1): m.b((s*1.05,-.15,-9.0),(.06,.40,5.0),'ambra',bordo=False); [m.b((s*1.09,-.15,-11.0+i*1.0),(.03,.24,.40),'ottone',bordo=False) for i in range(5)]
        m.b((0,.80,-5.6),(.8,.6,1.6),'polimero')
    m.b((0,-.55,-4.6),(.9,.9,.5),'polimero_grigio')
    # calcio ripiegabile
    [m.b((s*.42,1.75,6.2),(.20,.30,5.4),'acciaio_nero') for s in(1,-1)]; m.b((0,.2,6.0),(.40,.30,5.0),'acciaio_nero',(24,0,0)); m.bb((-.56,-1.5,8.6),(.56,2.3,9.1),'polimero'); m.bb((-.62,-1.6,9.1),(.62,2.4,9.5),'gomma'); m.cil((0,1.75,3.8),1.0,.6,'acciaio_medio','x',12)
    m.info['mira']=punto_rosso(m,2.72,-.6); fiamma(m,y,-17.1,3.8); mano_destra(m,-14,1.15,1.9); mano_sinistra(m,-1.2,-8.8,2.1)
def _sciabola():
    from mischia import arma as am, manico, mano_m
    @am('sciabola','mischia')
    def _(m):
        manico(m,-2.7,2.3,.80,1.05,'cuoio_nero'); [m.b((0,yy,0),(.88,.16,1.12),'ottone') for yy in(-1.9,-.9,.1,1.1)]; m.cil((0,-3.0,0),1.25,.55,'ottone','y',10); m.cil((0,-3.4,0),.6,.3,'ottone','y',8)
        # guardia a conchiglia: dal cannone al pomolo, davanti alle dita
        m.cil((0,2.55,-.2),3.3,.24,'ottone','y',12); m.tubo((0,2.6,-.2),3.42,.30,.20,'ottone','y',12)
        P=[(2.5,-1.7),(1.7,-2.25),(.6,-2.45),(-.6,-2.35),(-1.7,-1.85),(-2.6,-1.0),(-3.0,-.35)]
        nastro(m,P,[1.3,1.15,1.0,.9,.75,.6,.45],.9,'ottone'); nastro(m,[(2.5,-1.86),(1.7,-2.42),(.6,-2.62),(-.6,-2.52),(-1.7,-2.0)],[.28]*5,.36,'acciaio_an'); m.b((0,2.6,1.7),(.6,.5,.8),'ottone',(-20,0,0))
        pt=[];la=[]
        for i in range(13): t=i/12; pt.append((2.8+t*14.6,-.1+1.75*t**1.9)); la.append([1.45,1.48,1.5,1.52,1.55,1.58,1.62,1.66,1.68,1.6,1.3,.8,.08][i])
        nastro(m,pt,la,.24,'lama',-1,lf=.36); [m.b((0,4.6+i*1.5,.40+.012*i*i),(.27,1.5,.14),'acciaio_an',(2+i*1.4,0,0),bordo=False) for i in range(5)]
        m.info['punta']=17.4; mano_m(m,.80,1.05)
_sciabola()
