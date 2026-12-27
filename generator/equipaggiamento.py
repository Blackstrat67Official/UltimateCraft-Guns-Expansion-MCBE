"""Equipaggiamento da indossare: modelli sul corpo del giocatore, oggetti, file delle armature.
Spazio del modello: x a specchio rispetto a Bedrock (braccio destro a x=+6), davanti = -z, altezze del giocatore vanilla."""
from componenti import *
MAT.update({'cordura':((66,68,60),.12,.10,.05,'stoffa'),'cordura_nera':((44,46,49),.12,.10,.05,'stoffa'),'cordura_sabbia':((150,130,96),.12,.10,.05,'stoffa'),'oliva':((86,92,62),.10,.35,.20,'polimero'),'oliva_scuro':((62,68,46),.10,.30,.16,'polimero'),'lente_verde':((70,190,110),0,0,.9,'lente'),'visiera':((40,58,70),0,0,.9,'lente'),'mimetica_t':((84,88,62),0,.05,.03,'mimetica')})
OSSA={'waist':(None,(0,12,0)),'body':('waist',(0,24,0)),'head':('body',(0,24,0)),'rightArm':('body',(5,22,0)),'leftArm':('body',(-5,22,0)),'rightLeg':('body',(1.9,12,0)),'leftLeg':('body',(-1.9,12,0))}
LATI=(('rightArm','rightLeg',1),('leftArm','leftLeg',-1))
def guscio(m,x0,x1,y0,y1,z0,z1,sp,mat,facce='tutte'):
    """scatola cava attorno a una parte del corpo"""
    if 'n' in facce or facce=='tutte': m.bb((x0-sp,y0,z0-sp),(x1+sp,y1,z0),mat)
    if 's' in facce or facce=='tutte': m.bb((x0-sp,y0,z1),(x1+sp,y1,z1+sp),mat)
    if 'x' in facce or facce=='tutte': m.bb((x0-sp,y0,z0),(x0,y1,z1),mat); m.bb((x1,y0,z0),(x1+sp,y1,z1),mat)
def calotta(m,mat,largo=0.0,bordo=26.9,orecchie=True):
    """elmo arrotondato: strati che si stringono verso l'alto"""
    r=4.62+largo; m.bb((-4.55,28.9,-4.55),(4.55,32.55,4.55),mat)
    for y0,y1,k in((29.2,30.6,0),(30.6,31.7,-.12),(31.7,32.6,-.5),(32.6,33.2,-1.15),(33.2,33.6,-2.0)):
        a=r+k; m.bb((-a,y0,-a+.7),(a,y1,a-.7),mat); m.bb((-a+.7,y0+.004,-a),(a-.7,y1-.004,a),mat); [m.b((sx*(a-.35),(y0+y1)/2,sz*(a-.35)),(1.0,y1-y0-.01,1.0),mat,(0,45,0)) for sx in(1,-1) for sz in(1,-1)]
    m.bb((-r+.5,28.6,-r-.12),(r-.5,29.3,-r+.5),mat); m.bb((-r,bordo,1.2),(r,29.25,r-.7),mat); m.bb((-r+.7,bordo-.3,r-.7),(r-.7,29.25,r),mat)
    if orecchie: [m.bb((sx*r-(.0 if sx>0 else .0) if sx>0 else -r,26.6,-1.6),(sx*r-sx*.62 if sx>0 else -r+.62,29.25,1.4),mat) for sx in(1,-1)]
def guide(m,r=4.62):
    for sx in(1,-1): m.bb((sx*(r+.02),28.9,-2.6),(sx*(r+.34),30.1,1.8),'acciaio_nero'); [m.bb((sx*(r+.3),29.0,-2.3+i*.8),(sx*(r+.46),30.0,-1.95+i*.8),'polimero') for i in range(5)]
def cinturino(m):
    for sx in(1,-1): m.b((sx*4.42,25.9,-1.6),(.22,2.4,.5),'cordura_nera',(12,0,0)); m.b((sx*4.42,25.9,.6),(.22,2.4,.5),'cordura_nera',(-14,0,0))
    m.bb((-4.5,24.5,-2.2),(4.5,24.8,-1.5),'cordura_nera')
def cuffie(m,mat='cordura'):
    for sx in(1,-1): m.cil((sx*5.0,27.5,.1),2.5,.9,mat,'x',12); m.cil((sx*5.5,27.5,.1),1.7,.25,'polimero','x',12)
    m.b((5.2,26.3,-2.0),(.22,.22,3.6),'acciaio_nero',(24,-10,0)); m.b((3.6,25.6,-4.5),(1.9,.6,.6),'gomma',(0,20,0))
def attacco_nvg(m): m.bb((-1.0,30.0,-5.05),(1.0,31.5,-4.5),'acciaio_nero'); m.bb((-.5,30.2,-5.3),(.5,31.2,-5.0),'acciaio'); m.vite(1.0,30.8,-4.8,.3)
def elmo_t(m,mat='oliva_scuro'):
    with m.osso('head'):
        calotta(m,mat); guide(m); cinturino(m); cuffie(m); attacco_nvg(m)
        m.bb((-1.6,30.7,4.55),(1.6,32.2,4.8),'cordura_nera'); m.b((3.0,32.85,-1.5),(1.4,.3,1.8),'cordura_nera'); m.bb((-4.5,24.9,3.7),(-3.9,28.0,4.5),'cordura_nera'); m.bb((3.9,24.9,3.7),(4.5,28.0,4.5),'cordura_nera')
def elmo_nvg(m):
    elmo_t(m,'polimero')
    with m.osso('head'):
        m.b((0,30.0,-5.6),(.9,2.0,.7),'acciaio_nero',(-12,0,0)); m.bb((-2.2,28.0,-6.0),(2.2,29.0,-5.1),'polimero')
        for sx in(1,-1): m.cil((sx*1.5,28.0,-6.7),1.9,3.2,'polimero',n=12); m.cil((sx*1.5,28.0,-8.35),2.15,.6,'acciaio_nero',n=12); m.cil((sx*1.5,28.0,-8.68),1.6,.06,'lente_verde',n=12); m.cil((sx*1.5,28.0,-5.0),1.6,.5,'gomma',n=12)
        m.bb((-1.1,31.4,4.6),(1.1,33.0,5.5),'polimero'); m.b((0,32.9,.2),(.5,.2,9.0),'cordura_nera')
def elmo_p(m):
    with m.osso('head'):
        calotta(m,'oliva',.35,25.0,False)
        for sx in(1,-1): m.bb((sx*4.4,24.4,-4.6),(sx*5.15,29.3,1.4),'oliva'); m.cil((sx*5.25,28.6,-1.4),1.9,.5,'acciaio_nero','x',12); m.vite(5.45,28.6,-1.4,.6,'acciaio_chiaro',sx)
        m.bb((-4.9,24.2,-5.35),(4.9,26.2,-4.65),'oliva_scuro'); m.bb((-4.7,26.2,-5.25),(4.7,28.9,-4.75),'visiera'); m.bb((-5.0,28.7,-5.5),(5.0,29.6,-4.6),'oliva_scuro'); [m.bb((sx*4.4,24.2,-5.45),(sx*5.1,29.4,-4.6),'oliva_scuro') for sx in(1,-1)]
        for i in range(5): m.bb((-2.4+i*1.1,24.6,-5.42),(-1.9+i*1.1,25.7,-5.34),'nero',facce=['north'],bordo=False)
        m.bb((-4.6,23.6,3.6),(4.6,25.2,5.2),'cordura'); m.bb((-1.0,33.3,-4.0),(1.0,33.9,4.0),'oliva_scuro'); m.b((-3.4,31.4,-4.7),(2.2,1.3,.9),'acciaio_nero'); m.cil((-3.4,31.4,-5.2),1.0,.2,'bianco',n=12)
def maschera(m):
    with m.osso('head'):
        m.bb((-4.6,24.6,-4.75),(4.6,30.6,-4.35),'gomma'); [m.bb((sx*4.3,24.6,-4.6),(sx*4.75,30.6,-.6),'gomma') for sx in(1,-1)]; m.b((0,25.8,-5.2),(3.6,2.8,1.6),'gomma',(10,0,0)); m.bb((-3.2,24.3,-5.2),(3.2,25.2,-4.3),'gomma')
        for sx in(1,-1): m.cil((sx*2.05,28.5,-4.85),3.3,.5,'acciaio_nero',n=12); m.cil((sx*2.05,28.5,-5.12),2.6,.06,'visiera',n=12)
        for sx in(1,-1):
            with m.tr((0,sx*-38,0),(sx*2.2,25.6,-5.4)): m.cil((sx*2.2,25.5,-6.4),2.5,1.8,'oliva_scuro',n=12); m.cil((sx*2.2,25.5,-7.35),2.6,.3,'acciaio_nero',n=12); [m.b((sx*2.2,25.5+j*.6,-7.52),(1.7,.22,.05),'nero',facce=['north'],bordo=False) for j in(-1,0,1)]
        m.cil((0,25.4,-6.3),1.3,.7,'acciaio_medio',n=12)
        for y in(26.4,29.6): m.bb((-4.8,y,-.8),(-4.55,y+.7,4.6),'cordura_nera'); m.bb((4.55,y,-.8),(4.8,y+.7,4.6),'cordura_nera'); m.bb((-4.8,y,4.55),(4.8,y+.7,4.8),'cordura_nera')
        m.bb((-.5,30.4,-4.7),(.5,32.6,-4.5),'cordura_nera'); m.bb((-.5,32.5,-4.7),(.5,32.75,4.8),'cordura_nera'); m.bb((-.5,27.0,4.55),(.5,32.7,4.82),'cordura_nera')
def tasca(m,x,y,z,w,h,p,mat,verso=-1,patta=True):
    m.b((x,y,z+verso*p/2),(w,h,p),mat)
    if patta: m.b((x,y+h*.36,z+verso*(p+.08)),(w+.12,h*.34,.2),mat); m.b((x,y+h*.24,z+verso*(p+.2)),(w*.28,h*.14,.1),'polimero')
def giubbotto_t(m,c='cordura',s='cordura_nera'):
    with m.osso('body'):
        # maglia sotto e piastre
        guscio(m,-4,4,12.0,24.0,-2,2,.42,s); m.bb((-3.5,14.4,-3.5),(3.5,22.6,-2.42),c); m.bb((-2.7,22.6,-3.45),(2.7,23.6,-2.42),c); m.bb((-3.6,14.4,2.42),(3.6,23.2,3.4),c)
        [m.bb((-3.5,y,-3.62),(3.5,y+.35,-3.48),s) for y in(15.0,16.6,18.2,19.8,21.2)]
        for sx in(1,-1): m.bb((sx*2.0,23.2,-3.2),(sx*3.4,24.75,3.2),c); m.bb((sx*2.1,24.5,-1.8),(sx*3.3,24.95,1.8),s); m.bb((sx*4.2,13.6,-2.3),(sx*4.85,18.6,2.3),c); m.bb((sx*4.8,15.4,-1.7),(sx*5.0,16.4,1.7),s)
        # caricatori, radio, kit medico, coltello
        for i,x in enumerate((-2.25,0,2.25)): m.b((x,17.0,-4.1),(1.7,2.9,1.0),c); m.b((x,18.8,-4.1),(1.3,1.4,.75),'polimero_grigio'); m.b((x,18.0,-4.65),(1.75,.35,.12),s)
        tasca(m,2.2,21.1,-3.5,2.0,1.7,.7,c); m.b((-2.6,21.0,-4.0),(1.3,2.6,.9),'polimero'); m.b((-2.95,23.3,-4.0),(.26,2.6,.26),'gomma'); m.b((-2.6,21.6,-4.48),(.8,.7,.06),'verde',bordo=False)
        m.bb((-4.6,12.0,-2.75),(4.6,13.6,2.75),s); m.bb((-1.0,12.1,-3.1),(1.0,13.5,-2.7),'acciaio_nero'); tasca(m,-3.2,12.6,-2.75,1.8,2.0,.9,c); tasca(m,3.2,12.4,-2.75,1.6,2.2,.9,c)
        m.bb((-2.6,15.6,3.4),(2.6,21.6,4.9),c); m.bb((-2.7,20.4,3.4),(2.7,21.9,5.05),c); [m.bb((-2.4,y,4.9),(2.4,y+.3,5.0),s) for y in(16.4,17.8,19.2)]; m.b((0,21.0,5.1),(.6,.5,.15),'polimero'); m.b((0,22.6,3.6),(2.2,.4,.4),s)
    for a,_l,sx in LATI:
        with m.osso(a):
            x0,x1=(4,8) if sx>0 else (-8,-4); guscio(m,x0,x1,18.6,24.0,-2,2,.34,'mimetica_t'); m.bb((x0-.34,24.0,-2.34),(x1+.34,24.3,2.34),'mimetica_t'); m.b((sx*8.42,21.4,0),(.18,1.8,1.8),'oliva_scuro'); m.b((sx*8.52,21.4,0),(.06,.9,1.1),'arancio' if sx>0 else 'bianco',bordo=False)
            guscio(m,x0,x1,11.9,14.6,-2,2,.36,'cordura_nera'); m.bb((x0-.45,14.2,-2.45),(x1+.45,14.9,2.45),'gomma'); [m.b((sx*(5.0+i*.75)*1.0,12.6,-2.45),(.55,.8,.25),'polimero') for i in range(3)]
def corazza_p(m):
    with m.osso('body'):
        guscio(m,-4,4,12.0,24.0,-2,2,.5,'cordura'); m.b((0,20.6,-3.4),(7.8,5.0,1.9),'oliva',(-5,0,0)); m.b((0,16.0,-3.3),(7.0,3.9,1.7),'oliva_scuro',(4,0,0)); m.b((0,13.1,-3.0),(6.2,2.2,1.5),'oliva',(6,0,0)); m.b((0,20.6,-4.5),(3.0,3.0,.4),'oliva_scuro',(-5,0,0)); [m.vite(0,0,0,.01) for _i in()]
        m.bb((-4.0,13.6,2.5),(4.0,23.4,4.3),'oliva'); m.bb((-2.8,14.8,4.3),(2.8,22.2,5.3),'oliva_scuro'); [m.bb((-2.2,16.0+i*1.6,5.3),(2.2,16.6+i*1.6,5.4),'nero',facce=['south'],bordo=False) for i in range(3)]
        for sx in(1,-1): m.b((sx*4.7,16.6,0),(.9,6.4,4.6),'oliva_scuro'); [m.b((sx*3.2,y,-4.42),(.5,.5,.3),'acciaio_medio',(0,0,45)) for y in(19.0,22.2)]
        # colletto alto
        m.bb((-4.9,23.6,-4.0),(4.9,25.2,-3.2),'oliva_scuro'); m.bb((-4.9,23.6,4.9),(4.9,26.6,5.6),'oliva_scuro'); [m.bb((sx*4.9,23.6,-4.0),(sx*5.5,25.8,5.6),'oliva_scuro') for sx in(1,-1)]
        m.bb((-4.7,11.8,-2.9),(4.7,13.0,2.9),'cordura_nera'); [m.b((x,11.0,-3.0),(2.0,2.6,.6),'oliva',(8,0,0)) for x in(-3.0,0,3.0)]
    for a,_l,sx in LATI:
        with m.osso(a):
            x0,x1=(4,8) if sx>0 else (-8,-4); guscio(m,x0,x1,12.0,24.0,-2,2,.42,'cordura')
            m.b((sx*6.9,23.6,0),(4.4,2.6,6.2),'oliva',(0,0,sx*-16)); m.b((sx*7.7,21.4,0),(2.8,2.2,5.8),'oliva_scuro',(0,0,sx*-10)); m.b((sx*8.1,19.5,0),(1.9,2.0,5.2),'oliva',(0,0,sx*-6)); [m.b((sx*8.9,23.9,z),(.4,.5,.5),'acciaio_medio',(45,0,0)) for z in(-2.0,2.0)]
            m.b((sx*8.45,15.0,0),(.9,4.6,4.4),'oliva'); m.b((sx*6.0,15.0,-2.8),(3.8,4.4,.8),'oliva_scuro'); guscio(m,x0,x1,11.8,13.0,-2,2,.55,'gomma')
def pantaloni_t(m):
    with m.osso('body'): m.bb((-4.32,11.9,-2.32),(4.32,13.0,2.32),'mimetica_t')
    for _a,g,sx in LATI:
        with m.osso(g):
            c=sx*1.9; guscio(m,c-2,c+2,3.2,12.0,-2,2,.28,'mimetica_t'); m.b((c,6.1,-2.65),(3.6,2.9,.8),'polimero'); m.b((c,6.1,-3.15),(2.4,1.9,.4),'gomma'); [m.b((c,y,.6),(4.75,.45,3.4),'cordura_nera') for y in(5.2,7.0)]
            tasca(m,c+sx*0,8.9,2.28,2.4,2.2,.6,'mimetica_t',1); m.b((c+sx*2.6,8.6,0),(.7,2.8,2.6),'mimetica_t'); m.b((c+sx*2.75,9.6,0),(.6,.7,2.75),'mimetica_t')
    with m.osso('rightLeg'):   # fondina
        m.b((4.75,8.9,-.2),(.9,4.2,2.4),'polimero'); m.b((4.75,11.3,.6),(.8,1.4,1.5),'acciaio_nero',(-14,0,0)); m.b((4.75,11.2,-.9),(.7,.9,1.2),'acciaio'); [m.b((1.9,y,0),(5.0,.5,4.9),'cordura_nera') for y in(7.8,10.0)]
def gambali_p(m):
    with m.osso('body'): m.bb((-4.5,11.6,-2.5),(4.5,13.2,2.5),'cordura_nera')
    for _a,g,sx in LATI:
        with m.osso(g):
            c=sx*1.9; guscio(m,c-2,c+2,3.0,12.0,-2,2,.36,'cordura'); m.b((c,9.6,-2.9),(3.7,4.0,1.1),'oliva',(-3,0,0)); m.b((c,6.4,-3.2),(3.9,2.4,1.5),'oliva_scuro'); m.b((c,6.4,-4.05),(2.2,1.4,.5),'oliva'); m.b((c,4.0,-2.8),(3.5,2.4,1.0),'oliva',(3,0,0)); m.b((c+sx*2.75,8.6,0),(.8,5.2,3.6),'oliva_scuro'); [m.b((c,y,.5),(4.9,.5,3.9),'cordura_nera') for y in(5.0,7.9)]
def stivali_t(m,mat='cuoio_nero',piastra=None):
    for _a,g,sx in LATI:
        with m.osso(g):
            c=sx*1.9; guscio(m,c-2,c+2,.4,4.6,-2,2,.52,mat); m.bb((c-2.6,-.05,-3.3),(c+2.6,.75,2.7),'gomma'); m.bb((c-2.35,.6,-3.2),(c+2.35,2.1,-2.3),mat); m.b((c,2.2,-2.75),(3.6,1.2,.7),mat,(-30,0,0)); [m.b((c,1.9+i*.62,-2.68),(2.0,.18,.12),'corda' if not piastra else 'gomma') for i in range(4)]; m.bb((c-2.65,4.1,-2.65),(c+2.65,4.75,2.65),'cordura_nera')
            [m.bb((c-2.2+i*.95,-.06,-3.36),(c-1.7+i*.95,.5,-3.25),'nero',facce=['north'],bordo=False) for i in range(5)]
            if piastra: m.b((c,3.0,-3.0),(3.6,3.0,.8),piastra,(-6,0,0)); m.bb((c-2.4,.7,-3.9),(c+2.4,2.0,-3.0),piastra); m.b((c+sx*2.8,2.6,0),(.5,3.2,3.6),piastra)
def giubbotto_s(liv):
    """giubbotti antiproiettile singoli, dal sottile da portare sotto alla corazza in ceramica"""
    c,s={2:('cordura_nera','cuoio_nero'),3:('blu_g','cordura_nera'),4:('cordura_sabbia','cuoio'),5:('ceramica','cordura_nera')}[liv]
    def f(m):
        with m.osso('body'):
            sp=.34+.05*liv; m.bb((-4-sp,13.2,-2-sp),(4+sp,23.0,-2),c); m.bb((-4-sp,13.2,2),(4+sp,23.6,2+sp),c); [m.bb((sx*4,13.6,-2),(sx*(4+sp),18.4,2),s) for sx in(1,-1)]
            for sx in(1,-1): m.bb((sx*2.1,22.8,-2-sp+.06),(sx*3.7,24.45,2+sp-.06),c); m.bb((sx*(4+sp-.05),14.6,-1.5),(sx*(4.14+sp),15.6,1.5),'gomma'); m.bb((sx*(4+sp-.05),16.6,-1.5),(sx*(4.14+sp),17.6,1.5),'gomma')
            z=-2-sp
            if liv==2: m.bb((-3.3,14.2,z-.12),(3.3,21.6,z),s); m.bb((-3.0,14.5,z-.2),(3.0,21.3,z-.1),c); m.b((2.2,20.4,z-.22),(1.2,.7,.06),'bianco',bordo=False)
            if liv==3:
                m.bb((-3.6,14.0,z-.45),(3.6,22.0,z),c); m.b((-1.9,20.6,z-.5),(2.4,1.0,.14),'bianco',bordo=False); m.b((2.1,20.4,z-.55),(1.1,1.3,.2),'ottone'); tasca(m,-2.0,16.2,z-.4,2.6,2.6,.7,c); tasca(m,1.9,16.2,z-.4,1.7,2.2,.7,c); m.b((3.1,22.2,z-.4),(.8,1.7,.7),'polimero'); m.bb((-2.6,19.4,2+sp),(2.6,21.0,2.14+sp),'bianco'); m.bb((-4.4,13.2,z-.1),(4.4,13.9,z+.1),s)
            if liv==4:
                m.bb((-3.5,14.0,z-.95),(3.5,22.2,z),c); [m.bb((-3.5,y,z-1.06),(3.5,y+.34,z-.94),s) for y in(18.4,19.8,21.2)]
                for x in(-2.3,0,2.3): m.b((x,16.0,z-1.4),(1.9,3.0,1.1),c); m.b((x,17.2,z-1.98),(1.9,.4,.12),s)
                m.bb((-3.6,14.2,2+sp),(3.6,22.8,2.9+sp),c); tasca(m,0,18.2,2.8+sp,4.2,4.6,.9,c,1); m.bb((-1.0,22.6,2.2+sp),(1.0,23.2,2.7+sp),s)
            if liv==5:
                m.b((0,20.0,z-.9),(7.2,4.4,1.9),c,(-5,0,0)); m.b((0,16.2,z-.85),(6.6,3.2,1.7),c,(5,0,0)); m.b((0,13.4,z-.4),(5.4,2.4,1.1),s,(8,0,0)); [m.b((sx*2.9,y,z-1.95),(.6,.6,.3),'acciaio_chiaro',(0,0,45)) for sx in(1,-1) for y in(18.6,21.4)]; m.b((0,20.0,z-1.95),(2.6,.5,.12),'arancio',(-5,0,0),bordo=False)
                m.bb((-3.8,14.2,2+sp),(3.8,23.0,3.6+sp),c); m.bb((-2.4,16.0,3.6+sp),(2.4,21.4,4.1+sp),s); m.bb((-4.6,23.2,-3.2),(4.6,24.6,-2.7),s); m.bb((-4.6,23.2,3.6),(4.6,25.6,4.2),s); [m.bb((sx*4.5,23.2,-3.2),(sx*5.0,25.0,4.2),s) for sx in(1,-1)]
        if liv==5:
            for a,_l,sx in LATI:
                with m.osso(a): m.b((sx*6.5,24.0,0),(4.7,1.7,5.0),c,(0,0,sx*-5)); m.b((sx*8.35,21.6,0),(.9,3.0,4.4),c)
    return f
MAT['blu_g']=((34,48,84),.12,.10,.06,'stoffa'); MAT['ceramica']=((150,154,158),.08,.45,.25,'polimero')
VF=euler(14,0,0)@euler(0,212,0)
# id: nome, posto, disegno, protezione, durata, effetto, costo, ripara, gruppo
EQUIP={
 'combat_helmet':("Kessler TH-3 Combat Helmet",'head',elmo_t,2,340,"Light helmet with headset.",{'kevlar_fabric':2,'ballistic_plate':1}),
 'plate_carrier':("Kessler PC-2 Plate Carrier",'chest',giubbotto_t,6,490,"Vest with pouches and radio. Full Kessler set: Speed.",{'kevlar_fabric':4,'ballistic_plate':2}),
 'combat_pants':("Kessler Combat Pants",'legs',pantaloni_t,5,460,"Knee pads and thigh holster.",{'kevlar_fabric':3,'ballistic_plate':1}),
 'combat_boots':("Kessler Combat Boots",'feet',lambda m:stivali_t(m),2,400,"Sturdy boots with a thick sole.",{'kevlar_fabric':1,'leather':3}),
 'bulwark_helmet':("Ravelin Bulwark Helmet",'head',elmo_p,3,520,"Heavy helmet with visor.",{'kevlar_fabric':2,'ballistic_plate':3,'glass':2}),
 'bulwark_armor':("Ravelin Bulwark Armor",'chest',corazza_p,8,740,"Very strong, but heavy. Full Bulwark set: Resistance.",{'kevlar_fabric':4,'ballistic_plate':6,'diamond':1}),
 'bulwark_legs':("Ravelin Bulwark Leg Plates",'legs',gambali_p,6,690,"Steel over kevlar.",{'kevlar_fabric':3,'ballistic_plate':4}),
 'bulwark_boots':("Ravelin Bulwark Boots",'feet',lambda m:stivali_t(m,'cuoio_nero','oliva'),3,600,"Plated boots.",{'kevlar_fabric':1,'ballistic_plate':2,'leather':2}),
 'vest_soft':("Soft Vest IIA",'chest',giubbotto_s(2),3,280,"Thin and light, hides under clothes. Stops 15% of bullet damage.",{'kevlar_fabric':3}),
 'vest_patrol':("Patrol Vest IIIA",'chest',giubbotto_s(3),4,380,"Police vest with radio. Stops 25% of bullet damage.",{'kevlar_fabric':4,'iron':1}),
 'vest_tactical':("Tactical Vest III",'chest',giubbotto_s(4),6,520,"Steel plates and pouches. Stops 35% of bullet damage.",{'kevlar_fabric':4,'ballistic_plate':2,'leather':1}),
 'vest_ceramic':("Ceramic Vest IV",'chest',giubbotto_s(5),7,640,"Ceramic plates, collar and shoulders. Stops 50% of bullet damage.",{'kevlar_fabric':4,'ballistic_plate':3,'quartz':4}),
 'nv_helmet':("Norden NV-4 Night Vision",'head',elmo_nvg,2,340,"Lets you see in the dark. Crouch and look straight up to switch it on or off.",{'kevlar_fabric':2,'ballistic_plate':1,'optic_tube':2}),
 'gas_mask':("Norden GM-12 Gas Mask",'head',maschera,1,260,"Stops poison and nausea.",{'kevlar_fabric':1,'glass':2,'coal':4,'iron':1}),
}
PROIETTILI={'vest_soft':.15,'vest_patrol':.25,'vest_tactical':.35,'vest_ceramic':.5,'plate_carrier':.3,'bulwark_armor':.45}   # parte dei danni da proiettile fermata
POSTI_E={'head':('slot.armor.head','armor_head','helmet'),'chest':('slot.armor.chest','armor_torso','chest'),'legs':('slot.armor.legs','armor_legs','leg'),'feet':('slot.armor.feet','armor_feet','boot')}
def modello_equip(k,liscio=True):
    m=Modello(k); m.info['classe']='banco'; EQUIP[k][2](m); m.info['classe']='banco'; (smussa(m) if liscio else None); cuoci(m,8,256); return m
def geo_equip(m,k):
    g=esporta_geo(m,f"geometry.arsenale.equip.{k}"); G=g['minecraft:geometry'][0]; per={b['name']:b.get('cubes',[]) for b in G['bones']}
    for L in per.values():
        for c in L:
            for f in('origin','pivot'):
                if f in c: c[f][1]=r4(c[f][1]-ALT)
    G['bones']=[{"name":n,**({"parent":p} if p else {}),"pivot":[r4(-x),y,z],**({"cubes":per[n]} if per.get(n) else {})} for n,(p,(x,y,z)) in OSSA.items()]; assert sum(map(len,per.values()))==len(m.cubi)
    G['description'].update(visible_bounds_width=4,visible_bounds_height=4,visible_bounds_offset=[0,1.2,0]); return g
def scrivi_equip(BP,RP,J,PNG,oggetto,icona,lang):
    mod={}
    for k,(nome,posto,_f,pro,dur,_t,_c) in EQUIP.items():
        m=modello_equip(k); mod[k]=m; J(f"{RP}/models/entity/arsenale/equip_{k}.geo.json",geo_equip(m,k)); PNG(f"{RP}/textures/entity/arsenale/equip_{k}.png",m.tex); PNG(f"{RP}/textures/items/arsenale/{k}.png",icona(m,VF)); lang.append((f"item.arsenale.{k}.name",nome)); slot,inc,strato=POSTI_E[posto]
        oggetto(k,{"minecraft:max_stack_size":1,"minecraft:wearable":{"slot":slot,"protection":pro},"minecraft:durability":{"max_durability":dur},"minecraft:enchantable":{"slot":inc,"value":12},"minecraft:repairable":{"repair_items":[{"items":["arsenale:kevlar_fabric" if 'bulwark' not in k else "arsenale:ballistic_plate"],"repair_amount":"q.max_durability * 0.3"}]}})
        J(f"{RP}/attachables/equip/{k}.json",{"format_version":"1.10.0","minecraft:attachable":{"description":{"identifier":f"arsenale:{k}","materials":{"default":"armor","enchanted":"armor_enchanted"},"textures":{"default":f"textures/entity/arsenale/equip_{k}","enchanted":"textures/misc/enchanted_actor_glint"},"geometry":{"default":f"geometry.arsenale.equip.{k}"},"scripts":{"parent_setup":f"variable.{strato}_layer_visible = 0.0;"},"render_controllers":["controller.render.arsenale.equip"]}}})
    J(f"{RP}/render_controllers/arsenale_equip.render_controllers.json",{"format_version":"1.8.0","render_controllers":{"controller.render.arsenale.equip":{"geometry":"Geometry.default","materials":[{"*":"(variable.is_enchanted ?? 0.0) ? Material.enchanted : Material.default"}],"textures":["Texture.default","Texture.enchanted"],"part_visibility":[{"*":"!(c.is_first_person ?? 0.0)"}]}}}); return mod
def omino():
    m=Modello('o'); m.info['classe']='x'
    with m.osso('head'): m.bb((-4,24,-4),(4,32,4),'pelle')
    with m.osso('body'): m.bb((-4,12,-2),(4,24,2),'maglia')
    for a,g,sx in LATI:
        with m.osso(a): m.bb((sx*4,12,-2),(sx*8,24,2),'maglia')
        with m.osso(g): m.bb((sx*1.9-2,0,-2),(sx*1.9+2,12,2),'seta')
    cuoci(m,4,256); return m
if __name__=='__main__':
    # immagine per il README
    import sys; from braccia import *; from PIL import Image,ImageDraw,ImageFont
    MAT.setdefault('pelle',((170,125,100),.03,.05,.05,'piatto')); MAT.setdefault('maglia',((28,120,118),.03,.05,.05,'piatto'))
    M={k:modello_equip(k) for k in EQUIP}; o=omino(); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); 
    def foto(gruppi,uscita):
        out=Image.new('RGB',(len(gruppi)*400,790),(33,37,43)); d=ImageDraw.Draw(out)
        for n,(tit,s) in enumerate(gruppi):
            t=Tela(400,740,3); V=M4(euler(10,0,0)@euler(0,208,0))@M4(None,(0,-16.5,0)); t.disegna(o,V,orto=19.5); [t.disegna(M[k],V,orto=19.5) for k in s]; out.paste(Image.fromarray(t.fine((33,37,43))),(n*400,0)); d.text((n*400+200,760),tit,font=F,fill=(235,235,235),anchor='mm')
        out.save(uscita)
    c=sys.argv[1] if len(sys.argv)>1 else '/tmp'
    foto((("Kessler set",['combat_helmet','plate_carrier','combat_pants','combat_boots']),("Bulwark set",['bulwark_helmet','bulwark_armor','bulwark_legs','bulwark_boots']),("NV-4 Night Vision",['nv_helmet','plate_carrier','combat_pants','combat_boots']),("GM-12 Gas Mask",['gas_mask','plate_carrier','combat_pants','combat_boots'])),c+'/gear.png')
    foto([(EQUIP[k][0],[k]) for k in('vest_soft','vest_patrol','vest_tactical','vest_ceramic')],c+'/vests.png')
