"""Modificatori delle armi: ogni categoria ha i suoi. Disegni attorno al punto di attacco, posizioni calcolate sul modello di ogni arma.
Posti: 0 mirino, 1 bocca, 2 binario, 3 caricatore. Un'arma modificata e' un oggetto a parte (arsenale:<arma>_m<4 cifre>), una cifra per posto."""
from braccia import *; import ottiche as OT; from componenti import I,CU,AU,NU,RE,CO,PL,GL,QZ,LE,DI,ST,BR,PM,CF,TI,CB
MAT.update({'reticolo_t':((225,96,20),0,0,0,'reticolo'),'tela':((118,108,78),.12,.1,.05,'corda'),'blu_o':((40,74,118),.08,.2,.3,'polimero')})
GRUPPO_M={'pistole':'h','mitragliette':'s','assalto':'a','precisione':'n','pompa':'g','pesanti':'v'}
# ---- mirini: origine sul piano della slitta; info['asse'] = altezza della linea di mira
def vetro(m,y,z,w,h,mat,sp=.12,l=.5):
    for s in(1,-1): m.bb((s*w/2-sp/2,y-h/2,z-l/2),(s*w/2+sp/2,y+h/2,z+l/2),mat)
    m.bb((-w/2-sp/2,y+h/2-.02,z-l/2),(w/2+sp/2,y+h/2+sp,z+l/2),mat); m.bb((-w/2-sp/2,y-h/2-sp,z-l/2),(w/2+sp/2,y-h/2,z+l/2),mat)
def segno(m,y,z,r=0):
    with m.osso('punto',(0,y,z)):
        m.b((0,y,z),(.07,.07,.02),'punto_rosso',bordo=False)
        if r: [m.b((r*math.cos(a*D),y+r*math.sin(a*D),z),(.05,.13,.02),'punto_rosso',(0,0,a),bordo=False) for a in range(0,360,45)]
def h_dot(m): y=.72; m.bb((-.42,-.05,-.85),(.42,.24,.75),'polimero'); vetro(m,y,-.55,.72,.62,'polimero',.1,.34); m.bb((-.34,.2,-.2),(.34,.36,.7),'acciaio_nero'); m.vite(.42,.1,.35,.2); segno(m,y,-.5); m.info['asse']=y
def s_holo(m):
    y=1.12; m.bb((-.6,-.02,-1.25),(.6,.5,1.25),'polimero_grigio'); m.bb((-.68,.05,-.2),(.68,.38,1.0),'polimero'); vetro(m,y,-.75,1.05,.95,'polimero_grigio',.14,.7); [m.b((s*.6,.66,.05),(.12,.36,1.1),'polimero_grigio') for s in(1,-1)]; [m.b((-.3+i*.3,.3,1.27),(.18,.18,.06),'gomma') for i in range(3)]; segno(m,y,-.7,.28); m.info['asse']=y
def a_holo(m):
    y=1.3; m.bb((-.78,-.02,-1.9),(.78,.62,1.7),'polimero_sabbia'); m.bb((-.86,.08,-.6),(.86,.5,1.2),'polimero'); vetro(m,y,-1.15,1.35,1.15,'polimero_sabbia',.18,.95); [m.b((s*.76,.82,-.1),(.16,.44,1.5),'polimero_sabbia') for s in(1,-1)]; m.cil((.95,.3,.3),.6,.25,'acciaio_medio','x',8); [m.b((-.45+i*.45,.34,1.72),(.28,.2,.06),'gomma') for i in range(3)]; segno(m,y,-1.0,.36); m.info['asse']=y
def tubo_ottico(m,y,l,d,camp,mat,lente='lente'):
    m.cil((0,y,0),d,l*.6,mat,n=12); m.cil((0,y,-l*.36),camp,l*.28,mat,n=12); m.cil((0,y,l*.36),camp*.92,l*.26,mat,n=12); m.cil((0,y,l*.5),camp*.98,l*.05,'gomma',n=12); m.cil((0,y,-l*.505),camp*.8,.03,lente,n=12); m.cil((0,y,l*.53),camp*.72,.03,lente,n=12)
def reticolo(m,mat='',quattro=False): pass   # vedi ottiche.py
def a_scope(m):
    y=1.45; m.bb((-.5,-.02,-1.6),(.5,.45,1.5),'acciaio_nero'); m.bb((-.62,.4,-1.5),(.62,.95,1.3),'polimero'); tubo_ottico(m,y,5.2,1.25,1.55,'polimero'); m.bb((-.55,.7,-1.3),(.55,2.1,1.1),'polimero'); m.b((0,2.18,-.2),(.24,.16,2.8),'arancio'); m.cil((.75,y,-.1),.7,.4,'acciaio_nero','x',8); m.vite(.62,.65,-.9,.3); m.vite(.62,.65,.8,.3); reticolo(m); m.info.update(asse=y,zoom=1)
def n_thermal(m):
    y=1.7; [m.bb((-.55,-.02,z-.45),(.55,.7,z+.45),'acciaio') for z in(-2.4,2.0)]; m.bb((-1.05,.6,-3.6),(1.05,2.75,2.6),'polimero_sabbia'); m.cil((0,y,-4.3),2.3,1.8,'polimero',n=12); m.cil((0,y,-5.22),1.9,.04,'lente_rossa',n=12); m.cil((0,y,3.3),1.7,1.6,'gomma',n=12); m.cil((0,y,4.12),1.2,.04,'lente_rossa',n=12)
    m.bb((-1.25,1.0,-1.4),(-1.0,2.3,1.6),'acciaio_nero'); m.bb((1.0,1.2,-.8),(1.35,2.2,1.4),'polimero'); [m.b((-.6+i*.6,2.8,.6),(.36,.12,.6),'gomma') for i in range(3)]; m.b((0,2.82,-2.0),(1.2,.1,1.2),'arancio'); reticolo(m,'reticolo_t'); m.info.update(asse=y,zoom=2)
def g_reflex(m): y=1.05; m.bb((-.7,-.02,-1.0),(.7,.34,1.2),'acciaio_nero'); vetro(m,y,-.7,1.3,1.05,'acciaio_nero',.16,.45); m.b((0,.4,.6),(.9,.3,.8),'rosso'); m.vite(.7,.16,.5,.26); segno(m,y,-.6,.3); m.info['asse']=y
def v_sight(m): y=1.5; m.bb((-1.0,-.02,-1.8),(1.0,.5,1.8),'oliva_s'); vetro(m,y,-1.0,1.9,1.5,'acciaio_nero',.22,.8); [m.b((s*1.05,.78,.2),(.2,.62,2.0),'oliva_s') for s in(1,-1)]; m.cil((1.15,.5,.6),.7,.4,'acciaio','x',8); segno(m,y,-.9,.5); m.info['asse']=y
MAT['oliva_s']=((70,76,52),.10,.30,.16,'polimero')
# ---- bocca: origine sulla punta della canna, asse z; info['punta'] = nuova punta
def punta(m,z,d=4,vampa=True):
    m.info['punta']=z
    if vampa: fiamma(m,0,z-.1,d)
def h_sup(m): m.cil((0,0,-2.7),1.3,5.6,'acciaio_nero',n=12); m.cil((0,0,.0),1.38,.5,'acciaio',n=12); [m.cil((0,0,-1.0-i*.32),1.35,.12,'acciaio_medio',n=12) for i in range(3)]; m.cil((0,0,-5.4),1.36,.3,'acciaio',n=12); bocca(m,0,-5.56,.5); punta(m,-5.6,vampa=False)
def h_comp(m):
    m.b((0,.02,-.85),(1.12,1.25,1.7),'acciaio'); [m.b((0,.65,-.45-i*.5),(.7,.03,.26),'nero',facce=['up'],bordo=False) for i in range(3)]; [m.b((s*.565,.1,-.45-i*.5),(.02,.6,.22),'nero',facce=['east' if s>0 else 'west'],bordo=False) for i in range(3) for s in(1,-1)]; bocca(m,0,-1.72,.5); punta(m,-1.75,3.6)
def s_sup(m): m.cil((0,0,-3.0),1.75,6.6,'polimero',n=12); m.cil((0,0,.1),1.85,.7,'acciaio_nero',n=12); [m.b((.89*math.sin(a*D),.89*math.cos(a*D),-3.2),(.32,.12,5.0),'gomma',(0,0,-a)) for a in range(0,360,45)]; m.cil((0,0,-6.2),1.82,.3,'acciaio_nero',n=12); bocca(m,0,-6.36,.55); punta(m,-6.4,vampa=False)
def s_barrel(m): m.cil((0,0,-2.0),1.02,4.6,'acciaio',n=12); m.cil((0,0,.0),1.3,.8,'acciaio_nero',n=12); [m.cil((0,0,-1.2-i*.6),1.2,.24,'acciaio_medio',n=12) for i in range(4)]; m.cil((0,0,-4.1),1.25,.7,'acciaio_nero',n=12); bocca(m,0,-4.46,.5); punta(m,-4.5,3.8)
def a_sup(m): m.cil((0,0,-3.2),1.65,7.8,'polimero_sabbia',n=12); m.cil((0,0,.5),1.78,1.0,'acciaio_nero',n=12); [m.cil((0,0,-5.2-i*.42),1.72,.16,'acciaio_nero',n=12) for i in range(4)]; m.cil((0,0,-7.0),1.72,.3,'acciaio_nero',n=12); bocca(m,0,-7.16,.5); punta(m,-7.2,vampa=False)
def a_brake(m):
    m.b((0,0,-.9),(1.35,1.35,3.2),'acciaio_nero')
    for i in range(3): [m.b((s*.95,0,-.6-i*.75),(.75,1.2,.18),'acciaio',(0,s*-38,0)) for s in(1,-1)]
    m.b((0,.72,-.9),(.6,.14,2.6),'acciaio'); bocca(m,0,-2.52,.6); punta(m,-2.55,4.6)
def n_sup(m): m.cil((0,0,-3.4),2.15,9.2,'tela',n=12); m.cil((0,0,1.0),2.25,.8,'cuoio_nero',n=12); [m.cil((0,0,z),2.28,.5,'cuoio_nero',n=12) for z in(-1.6,-5.0)]; m.cil((0,0,-8.0),2.0,.3,'acciaio_nero',n=12); bocca(m,0,-8.16,.7); punta(m,-8.2,vampa=False)
def n_brake(m):
    m.b((0,0,-1.0),(1.7,1.4,3.8),'acciaio'); [m.b((s*1.15,0,-.3-i*1.15),(1.1,1.35,.34),'acciaio',(0,s*-36,0)) for i in range(3) for s in(1,-1)]; [m.b((s*.86,0,-.9-i*1.1),(.02,.9,.5),'nero',facce=['east' if s>0 else 'west'],bordo=False) for i in range(2) for s in(1,-1)]; bocca(m,0,-2.92,.8); punta(m,-2.95,6)
def g_choke(m): m.cil((0,0,-.9),1.35,2.6,'acciaio_medio',n=12); [m.cil((0,0,-.4-i*.4),1.45,.16,'ottone',n=12) for i in range(3)]; m.cil((0,0,-2.1),1.22,.3,'acciaio',n=12); bocca(m,0,-2.27,.62); punta(m,-2.3,5)
def g_duck(m): m.b((0,0,-.4),(1.5,1.5,1.4),'acciaio_nero'); m.b((0,.5,-1.8),(2.4,.3,2.0),'acciaio_nero',(8,0,0)); m.b((0,-.5,-1.8),(2.4,.3,2.0),'acciaio_nero',(-8,0,0)); [m.b((s*1.15,0,-1.6),(.24,.9,1.8),'acciaio') for s in(1,-1)]; m.b((0,0,-1.16),(2.0,.7,.04),'nero',facce=['north'],bordo=False); punta(m,-2.8,7)
def v_barrel(m):
    m.tubo((0,0,2.0),2.0,5.4,.26,'acciaio_nero','z',12)
    for i in range(3): [m.b((.99*math.sin(a*D),.99*math.cos(a*D),.4+i*1.6),(.34,.05,.9),'nero',(0,0,-a),facce=['up'],bordo=False) for a in range(0,360,60)]
    m.cil((0,0,4.7),2.2,.5,'acciaio',n=12); m.cil((0,0,-.8),2.2,.6,'acciaio',n=12); m.cil((0,0,-1.6),1.6,1.4,'acciaio_nero',n=12); bocca(m,0,-2.31,.8); punta(m,-2.35,6)
# ---- binario: origine sul punto di attacco (sotto o sul fianco destro)
def laser(m,w,h,l,mat):
    m.b((0,-h/2-.12,0),(w,h,l),mat); m.b((0,-.08,0),(w*.75,.2,l*.8),'acciaio_nero'); m.cil((0,-h/2-.12,-l/2-.06),h*.62,.18,'acciaio_medio',n=12); m.cil((0,-h/2-.12,-l/2-.17),h*.40,.04,'lente_rossa',n=12); m.b((w/2+.03,-h/2-.12,l*.18),(.06,h*.36,.3),'rosso')
def h_laser(m): laser(m,.86,.72,1.7,'polimero')
def s_laser(m): laser(m,.9,.95,2.4,'polimero_grigio'); m.b((0,-.6,1.5),(.5,.4,.7),'gomma')
def a_grip(m): m.b((0,-.12,0),(.95,.3,2.6),'acciaio_nero'); m.b((0,-1.25,.35),(.95,2.2,1.15),'polimero_sabbia',(-16,0,0)); m.b((0,-.75,-.75),(.85,.5,1.9),'polimero_sabbia',(34,0,0)); [m.b((0,-.8-i*.42,-.28+i*.12),(.98,.12,.9),'gomma',(-16,0,0)) for i in range(4)]; m.b((0,-2.4,.7),(1.05,.3,1.3),'polimero',(-16,0,0))
def n_bipod(m):
    m.bb((-.7,-.45,-.8),(.7,.0,.8),'acciaio_nero'); m.cil((0,-.3,0),.6,1.9,'acciaio','x',8)
    for s in(1,-1): m.b((s*1.55,-2.5,-.4),(.42,4.8,.42),'acciaio_nero',(6,0,s*22)); m.b((s*2.4,-4.7,-.6),(.32,1.4,.32),'acciaio_medio',(6,0,s*22)); m.b((s*2.7,-5.45,-.7),(.8,.4,1.0),'gomma')
def g_grip(m): m.b((0,-.12,0),(1.0,.3,2.0),'acciaio_nero'); m.b((0,-1.5,.1),(1.05,2.7,1.2),'legno',(-10,0,0)); [m.b((0,-.8-i*.5,-.5+i*.1),(.8,.16,.2),'legno_scuro',(-10,0,0)) for i in range(4)]; m.b((0,-2.85,.35),(1.15,.35,1.4),'acciaio',(-10,0,0))
def v_he(m): m.b((0,-.75,0),(.5,1.3,2.6),'arancio'); m.b((0,-.75,-1.45),(.42,1.0,.3),'nero'); [m.b((.27,-.75,-.8+i*.55),(.05,.9,.24),'nero',(24,0,0)) for i in range(4)]; m.b((0,-.75,1.45),(.42,.9,.3),'acciaio_nero')
def v_guid(m): m.b((0,-.85,0),(.7,1.5,3.0),'polimero'); m.cil((0,-.85,-1.7),1.0,.5,'acciaio_nero',n=12); m.cil((0,-.85,-1.97),.76,.04,'lente',n=12); m.b((.38,-.65,.4),(.06,.7,1.2),'blu_o'); m.b((.38,-1.25,.4),(.06,.18,.18),'verde'); m.b((0,.5,1.2),(.12,1.5,.12),'gomma')
# ---- caricatore: prolunga di misura standard (1.2 x 1.94), adattata a ogni arma. Origine sul fondo
def prolunga(l,mat,base,segni='ottone'):
    def f(m):
        m.b((0,-l/2,0),(1.1,l,1.72),mat); m.b((0,-l-.14,.02),(1.26,.32,1.98),base); m.b((0,-.06,0),(1.2,.2,1.84),'acciaio_nero')
        for s in(1,-1): [m.b((s*.56,-.55-i*.62,.3),(.03,.24,.24),segni,bordo=False) for i in range(int(l/.62))]
    return f
h_mag=prolunga(1.7,'acciaio','arancio'); s_mag=prolunga(2.8,'polimero_grigio','polimero'); n_mag=prolunga(2.0,'acciaio','polimero_sabbia'); g_box=prolunga(2.3,'polimero','polimero_grigio','rosso')
def a_mag(m):
    m.b((0,1.2,0),(1.3,4.2,2.0),'polimero')
    for s in(1,-1): m.cil((s*1.5,-.3,0),2.7,2.3,'polimero',n=12); m.cil((s*1.5,-.3,-1.2),2.0,.1,'polimero_grigio',n=12); m.cil((s*1.5,-.3,-1.27),.7,.1,'acciaio',n=8); m.cil((s*1.5,-.3,1.2),2.0,.1,'polimero_grigio',n=12)
def g_tube(m): m.cil((0,0,-1.6),1.06,3.2,'acciaio_nero',n=12); m.cil((0,0,-.1),1.16,.4,'ottone',n=12); m.cil((0,0,-3.2),1.14,.4,'acciaio',n=12); m.b((0,.6,-2.6),(1.1,1.3,.4),'acciaio')
def v_belt(m): m.b((0,-.9,0),(3.0,1.9,4.2),'oliva_s'); m.b((0,.12,0),(3.1,.3,4.3),'acciaio_nero'); m.b((0,-.9,-2.14),(2.0,.9,.06),'ottone'); [m.b((s*1.54,-.9,0),(.08,1.4,.5),'cuoio_nero') for s in(1,-1)]
# id: nome, gruppo, posto, cifra, disegno, effetti (moltiplicatori), descrizione, costo
SI="silenced"
MODS={
 'h_dot':("Pistol Micro Dot",'pistole',0,1,h_dot,{'aimSpread':.6,'fov':-6},"Tiny red dot for the slide. Steadier aim.",{GL:1,CB:1}),
 'h_sup':("Pistol Suppressor",'pistole',1,1,h_sup,{SI:1,'damage':.95},"Quiet shots, no muzzle flash.",{I:2,NU:2}),
 'h_comp':("Pistol Compensator",'pistole',1,2,h_comp,{'recoil':.55,'spread':.85},"Vents push the muzzle down: much less recoil.",{I:2,CU:1}),
 'h_laser':("Pistol Laser",'pistole',2,1,h_laser,{'hipSpread':.5,'laser':1},"Shows where you hit. Accurate from the hip.",{CB:1,GL:1}),
 'h_mag':("Extended Pistol Magazine",'pistole',3,1,h_mag,{'magazine':1.6},"60% more rounds.",{PM:1,NU:3}),
 's_holo':("SMG Holo Sight",'mitragliette',0,1,s_holo,{'aimSpread':.6,'fov':-6},"Compact holographic sight.",{GL:1,CB:1,I:1}),
 's_sup':("SMG Suppressor",'mitragliette',1,1,s_sup,{SI:1,'damage':.95},"Quiet shots, no muzzle flash.",{I:3,NU:2}),
 's_barrel':("SMG Extended Barrel",'mitragliette',1,2,s_barrel,{'range':1.4,'damage':1.1},"More range and damage.",{ST:2}),
 's_laser':("SMG Laser",'mitragliette',2,1,s_laser,{'hipSpread':.5,'laser':1},"Shows where you hit. Accurate from the hip.",{CB:1,GL:1}),
 's_mag':("SMG Extended Magazine",'mitragliette',3,1,s_mag,{'magazine':1.7},"70% more rounds.",{PM:2,NU:3}),
 'a_holo':("Rifle Holo Sight",'assalto',0,1,a_holo,{'aimSpread':.55,'fov':-6},"Wide holographic sight.",{GL:1,CB:1,I:1}),
 'a_scope':("Rifle 4x Scope",'assalto',0,2,a_scope,{'aimSpread':.25,'scope':1,'fovSet':32,'range':1.2},"Combat scope for long shots.",{GL:3,I:2,CU:1}),
 'a_sup':("Rifle Suppressor",'assalto',1,1,a_sup,{SI:1,'damage':.95},"Quiet shots, no muzzle flash.",{ST:2,NU:2}),
 'a_brake':("Rifle Muzzle Brake",'assalto',1,2,a_brake,{'recoil':.5,'spread':.85},"Much less recoil in long bursts.",{ST:2}),
 'a_grip':("Rifle Angled Grip",'assalto',2,1,a_grip,{'recoil':.7,'hipSpread':.65},"Better control, also from the hip.",{I:1,CO:2,LE:1}),
 'a_mag':("Rifle Drum Magazine",'assalto',3,1,a_mag,{'magazine':2},"Twice as many rounds.",{PM:2,ST:1,NU:4}),
 'n_thermal':("Sniper Thermal Scope",'precisione',0,1,n_thermal,{'aimSpread':.8,'scope':1,'fovSet':30,'thermal':1},"Marks living targets while you aim, even in the dark.",{GL:2,CB:2,QZ:2}),
 'n_sup':("Sniper Suppressor",'precisione',1,1,n_sup,{SI:1,'damage':.95},"Quiet shots, no muzzle flash.",{ST:2,LE:1}),
 'n_brake':("Sniper Muzzle Brake",'precisione',1,2,n_brake,{'recoil':.5,'damage':1.05},"Halves the kick.",{TI:1,ST:1}),
 'n_bipod':("Sniper Bipod",'precisione',2,1,n_bipod,{'bipod':1},"Crouch on the ground for perfect accuracy and less recoil.",{CF:1,I:2}),
 'n_mag':("Extended Sniper Magazine",'precisione',3,1,n_mag,{'magazine':1.6},"60% more rounds.",{PM:1,ST:1,NU:3}),
 'g_reflex':("Shotgun Reflex Sight",'pompa',0,1,g_reflex,{'aimSpread':.75,'fov':-5},"Open sight for quick shots.",{GL:1,RE:1,I:1}),
 'g_choke':("Shotgun Choke",'pompa',1,1,g_choke,{'spread':.55,'range':1.35},"Tighter pattern, more range.",{I:2,CU:2}),
 'g_duck':("Shotgun Duckbill",'pompa',1,2,g_duck,{'pellets':1.5,'spread':1.35},"50% more pellets over a wider area.",{I:3,RE:1}),
 'g_grip':("Shotgun Foregrip",'pompa',2,1,g_grip,{'recoil':.55},"Solid grip against the kick.",{PL:2,I:1}),
 'g_mag':("Shotgun Extended Tube",'pompa',3,1,g_tube,{'magazine':1.5},"50% more shells. A longer magazine on the KS-12.",{I:2,CU:1}),
 'v_sight':("Heavy Reflex Sight",'pesanti',0,1,v_sight,{'aimSpread':.6,'fov':-6},"Large window for heavy weapons.",{GL:2,CB:1,I:2}),
 'v_barrel':("Heavy Cooled Barrel",'pesanti',1,1,v_barrel,{'spread':.55,'recoil':.8},"Vented shroud: much more accurate long bursts.",{TI:1,ST:2}),
 'v_he':("High-Explosive Loader",'pesanti',2,1,v_he,{'blast':1.4},"40% wider explosions.",{I:2,RE:3,'gunpowder':4}),
 'v_guid':("Rocket Guidance Unit",'pesanti',2,2,v_guid,{'guided':1},"Rockets follow your crosshair in flight.",{ST:1,CB:3,QZ:2}),
 'v_belt':("Heavy Ammo Box",'pesanti',3,1,v_belt,{'magazine':1.5},"50% more rounds.",{I:4,LE:1}),
}
_V=lambda p,L:' '.join(p+x for x in L.split())
ESCLUSI={'flint':_V('h_','dot sup comp laser mag'),'musket':_V('n_','thermal sup brake bipod mag'),'tromb':_V('g_','reflex choke duck grip mag'),'tri12':'g_choke g_duck g_mag','hx64':'s_mag','p57':'h_laser','sp12':'h_dot h_sup h_comp h_laser h_mag','ombra':'h_sup h_comp h_laser','sceriffo':'h_sup h_mag','mastino':'h_sup h_mag','scorpione':'h_mag','gangster':'s_mag','mantide':'s_mag','spettro':'a_sup a_brake','av9':'a_sup a_brake','tuono':'n_bipod','cacciatore':'n_mag n_bipod','bufalo':'g_mag','doppietta':'g_choke g_duck g_mag',
 'tempesta':'v_sight v_he v_guid','martello_mg':'v_he v_guid','gl6':'v_barrel v_belt v_guid','ft2':'v_barrel v_he v_guid v_belt','xb4':'n_sup n_brake n_mag n_bipod','stub12':'g_choke g_duck g_mag g_grip','p9b':'h_laser h_comp','lmg7':'v_he v_guid v_belt','rg1':'v_barrel v_he v_guid v_belt','rl7':'v_barrel v_belt'}
def adatti(id): return [k for k,v in MODS.items() if v[1]==ARMI_FUOCO[id][1] and k not in ESCLUSI.get(id,'').split()]
def combinazioni(id):
    """tutti i codici montabili, senza quello vuoto"""
    P=[[0]+[MODS[k][3] for k in adatti(id) if MODS[k][2]==s] for s in range(4)]; return [f"{a}{b}{c}{d}" for a in P[0] for b in P[1] for c in P[2] for d in P[3] if a+b+c+d]
def montati(id,cod): return [next(k for k in adatti(id) if MODS[k][2]==s and MODS[k][3]==int(c)) for s,c in enumerate(cod) if c!='0']
_M={}
def modello_mod(k):
    if k not in _M:
        m=Modello(k); m.info['classe']='parte'; MODS[k][4](m); smussa(m); cuoci(m,16,256); _M[k]=m
    return _M[k]
_box=[None]
def cassa_ks():
    if _box[0] is None: m=Modello('g_box'); m.info['classe']='parte'; g_box(m); smussa(m); cuoci(m,16,256); _box[0]=m
    return _box[0]
# ---- punti di attacco
OTT_Z={'tri12':-1.6,'titano':-4.6,'sceriffo':-1.4,'mastino':-1.4,'orso':-.2,'veterano':-1.4,'cobra':-1.0,'gangster':-1.4,'cacciatore':-1.6,'rinoceronte':-1.4,'doppietta':-5.6,'martello_mg':-1.8,'rl7':1.2,'ft2':-.6,'stub12':-.6}
def scatole(m,ossa=('corpo','carrello','canne','pompa')):
    for q in m.cubi:
        if q.bone in ossa: h=np.abs(q.R)@(q.s/2); yield q,q.c-h,q.c+h
def cima(m,z,l=.6):
    c=[(b[1],q.bone) for q,a,b in scatole(m) if a[2]<z+l and b[2]>z-l and b[0]-a[0]>=.5 and a[0]<0<b[0]]; return max(c)
def fondo(m,z,l=.4):
    c=[(a[1],q.bone) for q,a,b in scatole(m) if a[2]<z+l and b[2]>z-l and b[0]-a[0]>=.55 and a[0]<0<b[0]]; return min(c)
def fianco(m,y,z,l=.5):
    c=[(a[0],q.bone) for q,a,b in scatole(m) if a[2]<z+l and b[2]>z-l and a[1]<y<b[1] and a[0]>-2.6]; return min(c)
def attacco(m,k):
    """modello cotto, osso, trasformazione, scala"""
    id=m.info['id']; g,s=MODS[k][1],MODS[k][2]; mm=modello_mod(k); un=(1,1,1); mano=m.pivot['mano_s']; bx,by,bz=m.info['bocca'] if 'bocca' in m.info else (0,0,0)
    if s==0:
        if id in OTT_Z: y,o=cima(m,OTT_Z[id]); return mm,o,M4(None,(0,y,OTT_Z[id])),un
        if g=='pistole': y,o=cima(m,.35); return mm,o,M4(None,(0,y,.35)),un
        y,z=m.info['ott']; return mm,'corpo',M4(None,(0,y,z)),un
    if s==1:
        if id=='tempesta': return mm,'canne_rot',M4(None,(0,-3.4,-20.6)),(2.55,2.55,1)
        return mm,'corpo',M4(None,(0,by,bz+(.1 if g=='pistole' else .5))),un
    if s==2:
        if g=='pistole': z=bz+(2.2 if id in('sceriffo','mastino','titano') else 3.4 if id=='falco' else 2.6 if id=='scorpione' else 1.9); y,o=fondo(m,z); return mm,'corpo',M4(None,(0,y,z)),un
        if g=='mitragliette': z=mano[2]-.4 if id!='mantide' else -2.0; y=by+.05; x,o=fianco(m,y,z); return mm,'corpo',M4(euler(0,0,-90),(x+.05,y,z)),un
        if k in('v_he','v_guid'): z=-9.6 if id=='gl6' else -8.4; y=by+(.0 if id=='rl7' else 1.0); x,o=fianco(m,y,-13.6 if id=='gl6' else z); return mm,'corpo',M4(euler(0,0,-90),(x+.05,y,-14.2 if id=='gl6' else z)),un
        if 'imp0' in m.info and k!='n_bipod': y,z=m.info['imp0']; y,o=fondo(m,z); return mm,'corpo',M4(None,(0,y,z)),un
        z=mano[2]-(3.0 if k=='n_bipod' else 2.0); y,o=fondo(m,z); return mm,('pompa' if id=='rinoceronte' else 'canne' if id in('doppietta','tri12') else 'corpo'),M4(None,(0,y,z)),un
    if id=='rinoceronte': return mm,'corpo',M4(None,(0,.55,-16.4)),un
    if id=='martello_mg': return mm,'caricatore',M4(None,(-.15,-4.0,-3.4)),un
    if id=='tempesta': return mm,'corpo',M4(euler(0,0,-90),(-3.4,-3.8,-6.2)),(1.1,1,1)
    if id=='ks12': mm=cassa_ks()
    c=[q for q in m.cubi if q.bone=='caricatore' and q.s[0]>.75 and q.s[2]>1.2]; q=min(c,key=lambda q:q.c[1]); R=q.R if abs(np.linalg.det(q.R)-1)<.01 else np.eye(3); giu=R@np.array([0,-1,0])
    if k=='a_mag':   # prende il posto del caricatore di serie (nascosto) e sta sempre dritto, anche dove quello e' curvo
        alto=max(c,key=lambda q:q.c[1]); z=alto.c[2]; y=next(fondo(m,z+d)[0] for d in(0,-.6,.6,-1.2,1.2) if any(a[2]<z+d+.4 and b[2]>z+d-.4 and b[0]-a[0]>=.55 and a[0]<0<b[0] for _,a,b in scatole(m))); return mm,'caricatore',M4(None,(0,y-1.9,z)),un
    return mm,'caricatore',M4(R,q.c+giu*(q.s[1]/2-.02)),(q.s[0]/1.2,1,q.s[2]/1.94)
def monta(m,k):
    """copia dei cubi del modificatore nello spazio dell'arma, con gli ossi dell'arma"""
    mm,osso,T,sc=attacco(m,k); o=Modello(f"{m.nome}_{k}"); o.W=mm.W; o.tex=mm.tex; o.pivot=dict(m.pivot); o.genitore=dict(m.genitore); o.info=dict(mm.info); o.info['id']=m.info['id']; R=T[:3,:3]; sc=np.array(sc,float)
    for q in mm.cubi:
        n=Cubo(); n.facce=list(q.facce); n.uv=dict(q.uv); n.mat=q.mat; n.bordo=q.bordo; n.lum=q.lum; n.dec=None; n.lungo=None
        if q.bone=='ottica': n.R,n.s,n.c,n.bone=q.R,q.s.copy(),q.c.copy(),'ottica'
        else: n.R=R@q.R; n.s=q.s*np.sqrt((q.R.T**2)@(sc**2)); n.c=R@(q.c*sc)+T[:3,3]; n.bone=q.bone if q.bone in('punto','fiamma') else osso
        o.cubi.append(n)
    for b in('punto','fiamma'):
        if b in mm.pivot: p=np.array(mm.pivot[b])*sc; o.pivot[b]=tuple(R@p+T[:3,3])
    if 'asse' in o.info: o.info['asse']+=T[1,3]
    if 'punto' in mm.pivot: o.genitore['punto']=osso   # il punto rosso segue il pezzo su cui sta il mirino
    return o
NASCOSTI=lambda id,mods: (['ott0','punto','ottica'] if any(MODS[k][2]==0 for k in mods) else [])+(['imp0'] if any(k in('a_grip','g_grip') for k in mods) else [])+(['fiamma'] if any(MODS[k][2]==1 for k in mods) else [])+(['caricatore'] if 'a_mag' in mods else [])
# ---- file del pacchetto
def rivestita(BP,RP,J,id,cod,r,a,t):
    """la stessa arma (attachable a, oggetto t) con le texture del rivestimento r; vale anche per i modificatori montati"""
    a=json.loads(json.dumps(a)); d=a['minecraft:attachable']['description']; v=f"{id}{cod}_s{r}"; d['identifier']="arsenale:"+v; d['textures']={k:(x+f"_s{r}" if 'arsenale' in x else x) for k,x in d['textures'].items()}; J(f"{RP}/attachables/varianti/{v}.json",a)
    t=json.loads(json.dumps(t)); q=t['minecraft:item']; q['description']={"identifier":"arsenale:"+v,"menu_category":{"category":"none","is_hidden_in_commands":True}}; c=q['components']; c['minecraft:icon']={"textures":{"default":f"arsenale_{id}{'_mod' if cod else ''}_s{r}"}}; c['minecraft:display_name']={"value":f"item.arsenale.{id}_s{r}.name"}; J(f"{BP}/items/varianti/{v}.json",t)
USO_="query.main_hand_item_use_duration > 0.0"
def nome_rc(n): return "controller.render.arsenale.base_"+("_".join(sorted(n)) or 'intera')
def scrivi_mod(BP,RP,J,PNG,icona,lang,oggetto,item_tex,modelli,giocatore_extra,ATT,SKIN=()):
    """un oggetto nascosto e un attachable per ogni combinazione: niente variabili lette dal gioco, quindi si vedono sempre"""
    import addosso as AD
    rc={}; base_rc={}; n=0; OTT=f"q.is_sneaking && !({ATT})"; R=euler(0,0,-14)@euler(14,0,0)@euler(0,118,0)
    for k,(nome,_g,_s,_i,_f,_e,_d,_c) in MODS.items():
        mm=modello_mod(k); PNG(f"{RP}/textures/entity/arsenale/mod/{k}.png",mm.tex); PNG(f"{RP}/textures/items/arsenale/{k}.png",icona(mm,R)); oggetto(k,{"minecraft:max_stack_size":16},'items'); lang.append((f"item.arsenale.{k}.name",nome))
        rc[f"controller.render.arsenale.mod_{k}"]={"geometry":f"Geometry.g_{k}","materials":[{"*":"Material.default"},{"fiamma":"Material.luce"},{"punto":"Material.luce"}],"textures":[f"Texture.t_{k}"],"part_visibility":[{"*":True},{"fiamma":USO_},{"ottica":OTT}]}
    PNG(f"{RP}/textures/entity/arsenale/mod/g_box.png",cassa_ks().tex)
    for r in SKIN:
        from rivestimenti import rivesti
        for k in MODS: PNG(f"{RP}/textures/entity/arsenale/mod/{k}_s{r}.png",rivesti(modello_mod(k),r))
        PNG(f"{RP}/textures/entity/arsenale/mod/g_box_s{r}.png",rivesti(cassa_ks(),r))
    for id in ARMI_FUOCO:
        m=modelli[id]; mira=None
        for k in adatti(id):
            o=monta(m,k); J(f"{RP}/models/entity/arsenale/mod/{id}.{k}.geo.json",esporta_geo(o,f"geometry.arsenale.mod.{id}.{k}",AD.aggancio(id)))
            if MODS[k][2]==0 and not o.info.get('zoom'): mira=o.info['asse']
        if mira is not None: giocatore_extra(id,m,mira)
        A=json.load(open(f"{RP}/attachables/armi/{id}.json")); IT=json.load(open(f"{BP}/items/{id}.json"))
        for cod in combinazioni(id):
            mods=montati(id,cod); nasc=set(NASCOSTI(id,mods)); zoom_m=any(MODS[k][5].get('scope') for k in mods); ottica_m=any(MODS[k][2]==0 for k in mods); zoom=zoom_m if ottica_m else bool(m.info.get('zoom')); v=f"arsenale:{id}_m{cod}"
            a=json.loads(json.dumps(A)); d=a['minecraft:attachable']['description']; d['identifier']=v
            for k in mods: d['geometry'][f'g_{k}']=f"geometry.arsenale.mod.{id}.{k}"; d['textures'][f't_{k}']="textures/entity/arsenale/mod/"+('g_box' if id=='ks12' and k=='g_mag' else k)
            anim=[x for x in d['scripts']['animate'] if not(isinstance(x,dict) and 'ottica' in x)]
            if zoom: d['animations']['ottica']=f"animation.arsenale.{id}.ottica"; anim.insert(2,{"ottica":f"c.is_first_person && {OTT}"+(" && c.item_slot != 'off_hand'" if AD.osso_di(id) else '')})
            else: d['animations'].pop('ottica',None)
            d['scripts']['animate']=anim; nr=nome_rc(nasc); base_rc[nr]=nasc; d['render_controllers']=[nr]+[f"controller.render.arsenale.mod_{k}" for k in mods]+([AD.RC_ADDOSSO] if AD.osso_di(id) else [])
            J(f"{RP}/attachables/varianti/{id}_m{cod}.json",a)
            t=json.loads(json.dumps(IT)); q=t['minecraft:item']; q['description']={"identifier":v,"menu_category":{"category":"none","is_hidden_in_commands":True}}; q['components']['minecraft:tags']={"tags":["arsenale:braccia"]+(["arsenale:ottica"] if zoom else [])}; q['components']['minecraft:icon']={"textures":{"default":f"arsenale_{id}_mod"}}; J(f"{BP}/items/varianti/{id}_m{cod}.json",t); n+=1
            for r in SKIN: rivestita(BP,RP,J,id,f"_m{cod}",r,a,t); n+=1
    for nr,nasc in base_rc.items(): rc[nr]={"geometry":"Geometry.default","materials":[{"*":"Material.default"},{"fiamma":"Material.luce"},{"punto":"Material.luce"}],"textures":["Texture.default"],"part_visibility":[{"*":True}]+([] if 'fiamma' in nasc else [{"fiamma":USO_}])+([] if 'ottica' in nasc else [{"ottica":OTT}])+[{b:False} for b in sorted(nasc)]}
    J(f"{RP}/render_controllers/arsenale_mod.render_controllers.json",{"format_version":"1.8.0","render_controllers":rc}); return n
SLOT_NOMI=['optic','muzzle','rail','magazine']
def config_mod():
    return {k:{"name":v[0],"slot":v[2],"index":v[3],**v[5],**({"view":OT.numero(k)} if v[5].get('scope') else {})} for k,v in MODS.items()}
if __name__=='__main__':
    import sys
    ids=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='tutte' else list(ARMI_FUOCO); T=[]; tot=0
    for i in ids:
        m=arma_modello(i); cuoci(m,14); n=len(combinazioni(i)); tot+=n; A=adatti(i); prove=[[k for k in A if MODS[k][3]==1]]+([[next((q for q in A if MODS[q][2]==s and MODS[q][3]==2),next((q for q in A if MODS[q][2]==s),None)) for s in range(4)]] if any(MODS[k][3]==2 for k in A) else [])
        for pr in prove:
            pr=[k for k in pr if k]; MM=[monta(m,k) for k in pr]; nas=tuple(NASCOSTI(i,pr))+('fiamma','ottica','mano_d','mano_s'); R=euler(10,0,0)@euler(0,112,0)
            P=np.array([q.R@(np.array(s)*q.s/2)+q.c for x in [m]+MM for q in x.cubi if q.bone not in nas for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1))])@R.T; a,b=P.min(0),P.max(0); W,H=560,320; k_=min((W-30)/(b[0]-a[0]),(H-90)/(b[1]-a[1]),34); c=(a+b)/2; V=M4(R,(-c[0],-c[1]-24/k_,0))
            t=Tela(W,H,2); t.disegna(m,V,orto=k_,salta=nas); [t.disegna(x,V,orto=k_,salta=('fiamma','ottica')) for x in MM]; im=t.fine((58,64,72))[...,::-1].copy(); [cv2.putText(im,r_,(10,20+18*j),0,.46 if j else .56,(235,235,235) if not j else (120,190,250),1,cv2.LINE_AA) for j,r_ in enumerate([ARMI_FUOCO[i][0],', '.join(MODS[k][0] for k in pr[:2]),', '.join(MODS[k][0] for k in pr[2:])])]; T.append(im)
    print('varianti',tot); 
    while len(T)%4: T.append(np.full((320,560,3),(72,64,58),np.uint8))
    cv2.imwrite(sys.argv[2] if len(sys.argv)>2 else '/tmp/mod.png',np.vstack([np.hstack(T[r:r+4]) for r in range(0,len(T),4)]))
