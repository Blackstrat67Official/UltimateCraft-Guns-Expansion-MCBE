"""Armi aggiunte nella 1.9.0"""
from armi_nuove import *
MAT.update({'rosso_f':((158,46,34),.10,.35,.28,'polimero'),'carbonio':((40,42,46),.10,.35,.30,'zigrino'),'rame_l':((188,108,62),.10,.35,.75,'metallo'),'luce_b':((90,190,255),.0,.0,.6,'piatto'),'bianco_p':((198,202,206),.07,.25,.25,'polimero'),'tan_c':((150,122,84),.09,.22,.16,'polimero')})
@arma('ft2','lunga')
def _(m):
    # lanciafiamme: due bombole sotto e dietro, tubo, lancia con fiamma pilota
    y=1.5; impugnatura(m,3.9,1.25,2.0,-14,'polimero')
    m.bb((-.8,-.1,-4.6),(.8,2.5,3.6),'acciaio'); m.bb((-.62,2.4,-4.4),(.62,2.8,3.4),'acciaio_nero'); [m.vite(.8,yy,zz,.36) for yy,zz in((.5,-4.0),(2.0,-4.0),(.5,3.0),(2.0,3.0))]; guardia(m,-3.0,-.6,0,1.65,.6,'acciaio'); grilletto(m,-1.6); m.bb((.8,.8,-2.6),(.95,1.8,1.4),'rosso_f'); m.b((.98,1.3,-.6),(.05,.5,2.4),'nero',bordo=False)
    # lancia
    m.cil((0,y,-9.4),1.5,9.8,'acciaio_nero',n=12); [m.cil((0,y,z_),1.72,.4,'acciaio_medio',n=12) for z_ in(-5.2,-8.2,-11.2,-14.0)]; m.tubo((0,y,-12.6),2.3,4.6,.24,'acciaio','z',12)
    for i in range(3): [m.b((1.16*math.sin(a*D),y+1.16*math.cos(a*D),-11.2-i*1.4),(.4,.05,.8),'nero',(0,0,-a),facce=['up'],bordo=False) for a in range(0,360,60)]
    m.cil((0,y,-15.6),1.9,1.2,'acciaio_medio',n=12); m.cil((0,y,-16.4),2.3,.6,'acciaio_nero',n=12); bocca(m,y,-16.72,1.3)
    m.cil((0,y+1.42,-10.0),.42,11.6,'rame_l',n=8); [m.b((0,y+1.2,z_),(.46,.7,.4),'acciaio') for z_ in(-14.6,-8.2)]; m.cil((0,y+1.5,-16.2),.72,1.4,'acciaio_nero',n=8); m.b((0,y+1.52,-17.05),(.3,.3,.3),'arancio',(0,0,45),bordo=False)
    # impugnatura anteriore e tubo flessibile
    m.b((0,-.9,-8.6),(1.1,3.2,1.3),'polimero',(-8,0,0)); m.bb((-.7,.2,-9.6),(.7,.9,-7.4),'acciaio_nero')
    # bombole: ruotano via con la ricarica
    with m.osso('caricatore',(0,-1.0,3.0)):
        for s in(1,-1):
            m.cil((s*1.35,-1.6,1.9),2.3,8.0,'rosso_f',n=12); m.cil((s*1.35,-1.6,-2.3),1.7,.6,'rosso_f',n=12); m.cil((s*1.35,-1.6,-2.8),.8,.6,'acciaio_medio',n=8); m.cil((s*1.35,-1.6,6.1),1.7,.6,'acciaio_nero',n=12); [m.cil((s*1.35,-1.6,z_),2.42,.4,'acciaio_nero',n=12) for z_ in(-.6,4.2)]
        m.b((0,-.4,1.9),(1.0,.5,5.4),'acciaio'); m.b((0,-1.6,-1.0),(1.2,.6,.6),'acciaio_medio'); m.b((-2.52,-1.6,1.8),(.06,1.0,1.0),'giallo_g' if 'giallo_g' in MAT else 'arancio',(45,0,0),bordo=False)
    m.b((0,-1.0,-4.2),(.6,.6,3.4),'gomma',(-34,0,0)); m.b((0,.1,-5.6),(.6,.6,1.4),'gomma')
    # calcio
    m.cil((0,1.5,5.4),1.0,3.8,'acciaio_nero',n=8); m.bb((-.6,-1.6,7.2),(.6,2.6,9.0),'polimero'); m.bb((-.7,-1.8,9.0),(.7,2.8,9.6),'gomma')
    m.cil((-1.05,2.3,-3.2),1.5,.3,'acciaio_chiaro','x',12); m.cil((-1.22,2.3,-3.2),1.2,.06,'bianco','x',12); m.b((-1.26,2.45,-3.2),(.03,.55,.1),'rosso',(35,0,0),bordo=False)
    m.slitta(0,2.8,-3.4,2.6,1.0); mirino_ant(m,2.55,4.0,-13.4,'acciaio'); mirino_post(m,3.0,4.0,1.6,'acciaio_nero'); m.info['mira']=4.0
    fiamma(m,y,-16.9,6.5); mano_destra(m,-14,1.25,2.0); mano_sinistra(m,-1.0,-8.6,1.2,(34,-28))
@arma('xb4','lunga')
def _(m):
    y=1.7; impugnatura(m,3.9,1.15,1.9,-18,'polimero','zigrino')
    m.bb((-.72,-.1,-4.8),(.72,1.5,3.6),'polimero'); m.bb((-.5,1.4,-14.6),(.5,1.75,3.4),'acciaio_nero'); [m.bb((sx*.22,1.7,-14.6),(sx*.5,1.95,1.2),'acciaio_medio') for sx in(1,-1)]; guardia(m,-2.8,-.6,0,1.5,.5,'polimero'); grilletto(m,-1.5); [m.vite(.72,yy,zz,.34) for yy,zz in((.4,-4.2),(.4,3.0),(1.0,.4))]
    m.bb((-.62,.2,-13.4),(.62,1.4,-4.6),'polimero'); feritoie(m,.62,.85,-12.8,-5.2,4,.4); zigrinature(m,.62,.3,.4,-9.8,8,.4)
    # archi compositi con carrucole e corda tesa
    m.bb((-1.0,.3,-15.6),(1.0,1.7,-13.8),'acciaio'); m.bb((-1.15,.6,-15.9),(1.15,1.4,-15.4),'acciaio_nero')
    for s in(1,-1):
        for x0,z0,x1,z1,h in((1.0,-14.9,3.4,-15.3,1.1),(3.4,-15.3,5.6,-14.4,.95),(5.6,-14.4,7.0,-12.6,.8)):
            L=math.hypot(x1-x0,z1-z0); m.b((s*(x0+x1)/2,1.0,(z0+z1)/2),(L+.25,h,.42),'carbonio',(0,s*-math.atan2(z1-z0,x1-x0)/D,0))
        m.cil((s*7.0,1.0,-12.3),1.5,.4,'acciaio_medio','y',12); m.cil((s*7.0,1.0,-12.3),.5,.6,'acciaio_nero','y',8); m.b((s*6.6,1.0,-12.5),(.5,.5,.9),'acciaio_nero')
        a=math.atan2(-1.6+11.9,-.25+7.0)/D
    with m.osso('corda',(0,1.0,-6)):
        for s in(1,-1):
            x0,z0,x1,z1=7.0,-12.0,.2,-1.4; L=math.hypot(x1-x0,z1-z0); m.b((s*(x0+x1)/2,1.86,(z0+z1)/2),(.12,.12,L),'corda',(0,math.atan2(s*(x1-x0),z1-z0)/D,0),bordo=False)
        m.b((0,1.86,-1.35),(.7,.24,.24),'rosso',bordo=False)
    with m.osso('caricatore',(0,1.95,-8)):
        m.cil((0,1.98,-8.0),.34,12.8,'carbonio',n=8); m.cil((0,1.98,-14.7),.42,.7,'acciaio_chiaro',n=8); m.b((0,1.98,-15.4),(.2,.2,.8),'filo',(0,0,45),bordo=False); m.b((0,1.98,-15.1),(.62,.06,.7),'acciaio_chiaro',bordo=False)
        for a in(0,120,240):
            with m.tr((0,0,a),(0,1.98,0)): m.b((0,2.38,-2.6),(.06,.6,1.7),'arancio' if a==0 else 'bianco',bordo=False)
    # calcio scheletrico
    m.b((0,1.0,6.0),(.95,.9,5.2),'polimero'); m.b((0,-.8,6.4),(.85,.7,5.8),'polimero',(22,0,0)); m.bb((-.6,-2.8,8.6),(.6,1.7,9.4),'polimero'); m.bb((-.68,-2.9,9.4),(.68,1.8,9.9),'gomma')
    m.bb((-.42,2.0,-.8),(.42,2.75,-.2),'acciaio_nero'); m.bb((-.42,2.0,2.4),(.42,2.75,3.0),'acciaio_nero'); m.slitta(0,2.7,-1.6,3.4,1.0); m.info['mira']=cannocchiale(m,3.1,.6,7.6,1.0,campana=1.45); m.info['zoom']=2
    fiamma(m,1.95,-15.9,1.2); mano_destra(m,-18,1.15,1.9); mano_sinistra(m,.2,-8.2,1.4)
@arma('stub12','pistola')
def _(m):
    y=1.35; m.info.update(mira=2.55)
    # impugnatura da pistola in legno, senza calcio
    m.b((0,.3,1.9),(1.1,1.7,2.2),'legno',(-22,0,0)); m.b((0,-1.2,2.5),(1.1,2.6,1.7),'legno',(-34,0,0)); m.b((0,-2.7,3.4),(1.15,1.4,1.8),'legno',(-44,0,0)); [m.b((s*.57,-1.3,2.55),(.06,2.0,1.1),'legno_zigrino',(-34,0,0)) for s in(1,-1)]; m.b((0,-3.35,3.85),(1.25,.3,1.9),'acciaio',(-44,0,0))
    m.bb((-.72,-.2,-3.6),(.72,1.9,1.4),'acciaio'); m.bb((-.5,1.8,-2.2),(.5,2.1,1.2),'acciaio'); [m.vite(.72,yy,zz,.36,'ottone') for yy,zz in((.5,-3.0),(1.2,.6),(.1,-.4))]; m.b((.74,.8,-1.4),(.04,1.0,2.6),'acciaio_chiaro',facce=['east'],bordo=False); m.b((-.74,.8,-1.4),(.04,1.0,2.6),'acciaio_chiaro',facce=['west'],bordo=False)
    guardia(m,-3.2,-.5,-.1,1.4,.46,'acciaio'); grilletto(m,-1.4,-.15); m.b((0,-.75,-2.0),(.24,.7,.22),'acciaio',(-14,0,0)); m.b((0,2.2,.9),(.5,.24,1.0),'acciaio_nero')
    for s in(1,-1): m.b((s*.36,2.1,1.5),(.3,.8,.34),'acciaio_nero',(-34,0,0))
    with m.osso('canne',(0,-.1,-3.4)):
        for s in(1,-1): m.cil((s*.62,y,-7.6),1.22,8.6,'acciaio_nero',n=12); bocca(m,y,-11.92,.92,s*.62); m.cil((s*.62,y,-3.25),1.06,.1,'ottone',n=12)
        m.bb((-.2,y+.3,-11.6),(.2,y+.72,-3.4),'acciaio_nero'); m.bb((-.2,y-.75,-11.4),(.2,y-.3,-3.4),'acciaio_nero'); m.cil((0,y+.86,-11.2),.3,.3,'ottone',n=8); m.bb((-1.25,y-.75,-11.7),(1.25,y+.75,-11.3),'acciaio')
        m.bb((-.95,-.55,-8.6),(.95,.75,-3.9),'legno'); [m.b((s*.96,.1,-6.3),(.05,.7,3.6),'legno_zigrino') for s in(1,-1)]; m.bb((-.8,-.75,-8.9),(.8,.7,-8.5),'acciaio')
    for q in m.cubi: q.c[2]-=2.3   # l'impugnatura deve cadere nella mano
    m.pivot={k:(v[0],v[1],v[2]-2.3) for k,v in m.pivot.items()}
    fiamma(m,y,-14.3,6.5); mano_destra(m,-24,1.15,1.8); mano_sinistra_pistola(m,-24,1.15,1.8)
@arma('p9b','pistola')
def _(m):
    z=pistola(m,L=7.9,h=1.2,carr='acciaio_nero',telaio='polimero_grigio',zig='zigrino',rail=True,lg=3.8); z=freno(m,1.03,z,1.2,1.6,'acciaio',w=.95)
    with m.osso('carrello'): [m.b((s*.55,1.05,-2.6-i*.62),(.03,.5,.34),'nero',(-14,0,0),facce=['east' if s>0 else 'west'],bordo=False) for i in range(5) for s in(1,-1)]; [m.b((s*.548,1.38,.9),(.03,.16,.6),'rosso',bordo=False) for s in(1,-1)]
    with m.osso('caricatore'):
        with m.tr((-16,0,0)): m.bb((-.44,-6.0,-.74),(.44,-4.0,.72),'acciaio'); m.bb((-.58,-6.4,-.9),(.58,-5.95,.92),'polimero_grigio'); [m.b((s*.45,-5.6+i*.6,.32),(.03,.24,.24),'ottone') for i in range(3) for s in(1,-1)]
    # impugnatura anteriore pieghevole e calciolo corto
    m.b((0,-.95,-4.3),(.7,1.9,.75),'polimero_grigio',(10,0,0)); m.b((0,-1.95,-4.1),(.8,.24,.9),'polimero',(10,0,0)); m.b((.62,.32,-.05),(.14,.3,.34),'rosso')
@arma('c9','lunga')
def _(m):
    y=1.5
    # caricatore nell'impugnatura, come le carabine per calibro da pistola
    with m.tr((-14,0,0)): m.bb((-.62,-4.0,-1.0),(.62,.3,1.0),'polimero'); [m.bb((s*.6,-3.5,-.7),(s*.7,-.5,.7),'zigrino') for s in(1,-1)]
    with m.osso('caricatore',(0,-4.0,0)):
        with m.tr((-14,0,0)): m.bb((-.42,-7.6,-.72),(.42,-.6,.72),'acciaio'); m.bb((-.56,-8.0,-.88),(.56,-7.55,.86),'polimero_grigio'); [m.b((s*.43,-7.0+i*.7,.3),(.03,.26,.26),'ottone') for i in range(4) for s in(1,-1)]
    m.bb((-.78,-.1,-4.8),(.78,2.3,4.4),'polimero_grigio'); m.bb((-.6,2.2,-4.6),(.6,2.55,4.2),'polimero'); guardia(m,-3.1,-.9,0,1.55,.5,'polimero_grigio'); grilletto(m,-1.8); m.b((.8,1.6,-1.0),(.05,.7,2.0),'acciaio_chiaro'); [m.vite(.78,yy,zz,.34) for yy,zz in((.4,-4.2),(.5,3.6),(1.9,3.6),(1.9,-4.2))]
    with m.osso('carrello',(0,1.9,0)): m.b((-.95,1.95,-3.4),(.5,.36,.6),'acciaio_nero'); m.b((-.8,1.95,-1.6),(.05,.3,3.6),'nero',facce=['west'],bordo=False)
    m.info['corsa']=1.4
    astina_scanalata(m,1.3,-12.8,-4.7,1.75,2.0,'polimero',5); m.slitta(0,2.35,-12.2,-5.0,.9,'polimero'); canna(m,y,-17.2,-12.8,.72,'acciaio'); m.cil((0,y,-15.8),1.3,3.2,'acciaio_nero',n=12); [m.cil((0,y,-14.8-i*.62),1.36,.2,'acciaio',n=12) for i in range(4)]; bocca(m,y,-17.44,.5)
    m.slitta(0,2.55,-4.4,3.8,1.0); m.info['mira']=punto_rosso(m,2.95,-.8); m.b((0,-.6,-10.6),(.9,2.2,1.0),'polimero',(-14,0,0))
    # calcio scorrevole a due aste
    [m.cil((s*.55,1.9,7.0),.36,5.6,'acciaio_medio',n=8) for s in(1,-1)]; m.bb((-.7,-1.4,9.2),(.7,2.4,9.9),'polimero'); m.bb((-.76,-1.6,9.9),(.76,2.6,10.3),'gomma'); m.b((0,1.5,8.2),(1.5,.5,1.8),'polimero')
    fiamma(m,y,-17.6,3.8); mano_destra(m,-14,1.2,1.9); mano_sinistra(m,.1,-8.2,1.7)
@arma('hr50','lunga')
def _(m):
    y=1.55; impugnatura(m,4.0,1.25,2.05,-16,'polimero','zigrino')
    m.bb((-.86,-.1,-5.6),(.86,1.0,3.8),'tan_c'); m.bb((-.82,.9,-5.8),(.82,2.5,3.9),'acciaio_nero'); m.bb((-.86,-1.2,-5.7),(.86,.1,-2.5),'tan_c'); guardia(m,-2.6,-.6,0,1.6,.6,'tan_c'); grilletto(m,-1.5); m.b((.84,1.75,-1.6),(.06,.8,2.6),'acciaio_chiaro'); m.b((.9,1.3,.8),(.3,.5,.8),'acciaio'); [m.vite(.86,yy,zz,.4) for yy,zz in((.4,3.2),(.4,-.2),(-.6,-5.0),(.4,-5.0))]; m.b((-.88,.4,-.2),(.08,.3,1.0),'acciaio_chiaro',(-18,0,0))
    # astina larga con corazza termica e canna pesante
    astina_scanalata(m,1.55,-14.2,-5.6,2.3,2.5,'tan_c',5); m.slitta(0,2.8,-14.0,-5.8,1.0,'acciaio_nero'); canna(m,y,-19.4,-14.2,1.2,'acciaio_nero'); [m.b((.62*math.sin(a*D),y+.62*math.cos(a*D),-16.6),(.2,.08,3.6),'nero',(0,0,-a),facce=['up'],bordo=False) for a in range(0,360,45)]; freno(m,y,-19.0,1.7,3.0,'acciaio',1.15)
    [m.b((s*1.18,1.55,-9.6),(.1,.5,2.4),'acciaio_nero') for s in(1,-1)]
    m.slitta(0,2.5,-5.4,3.6,1.05); m.info['mira']=olografico(m,2.9,-1.2); m.b((0,-.5,-11.0),(1.1,2.6,1.3),'polimero',(-10,0,0))
    caricatore_dritto(m,-4.1,-1.1,3.9,1.2,2.5,2,'acciaio',3,'polimero')
    with m.osso('caricatore'): [m.b((s*.62,-2.2-i*.85,-4.1),(.03,.5,1.6),'ottone',bordo=False) for i in range(3) for s in(1,-1)]
    calcio_telescopico(m,1.6,3.9,7.2,'tan_c'); fiamma(m,y,-22.2,6.5); mano_destra(m,-16,1.25,2.05); mano_sinistra(m,.15,-9.0,2.1)
@arma('lmg7','lunga')
def _(m):
    y=1.55; impugnatura(m,3.9,1.2,2.0,-14,'polimero','zigrino')
    m.bb((-.84,-.1,-6.4),(.84,2.1,4.0),'acciaio_nero'); m.bb((-.74,2.0,-6.2),(.74,2.9,2.6),'acciaio_nero'); m.b((0,2.95,-1.8),(1.2,.16,7.0),'acciaio'); guardia(m,-3.0,-.6,0,1.55,.5,'acciaio_nero'); grilletto(m,-1.6); [m.vite(.84,yy,zz,.36) for yy,zz in((.5,3.4),(1.6,3.4),(.5,-5.8),(1.6,-5.8),(.4,-.2))]; m.b((.86,1.5,-1.8),(.05,.8,2.4),'acciaio_chiaro')
    with m.osso('carrello',(0,1.6,0)): m.b((1.1,1.9,-3.4),(.9,.34,.5),'acciaio_chiaro')
    m.info['corsa']=1.6
    m.bb((-.9,.1,-10.6),(.9,1.9,-6.4),'polimero'); feritoie(m,.9,1.1,-10.2,-6.8,3,.4)
    # canna con alette e maniglia di trasporto
    canna(m,y,-20.4,-10.6,.92,'acciaio'); [m.cil((0,y,-11.4-i*.62),1.5,.26,'acciaio_nero',n=12) for i in range(9)]; spegnifiamma(m,y,-20.0,1.2,2.2); m.bb((-.4,2.0,-11.2),(.4,2.6,-10.4),'acciaio'); mirino_ant(m,1.9,3.5,-18.4,'acciaio'); m.bb((-.4,.9,-18.9),(.4,2.0,-17.9),'acciaio')
    m.b((-.95,3.0,-8.0),(.4,1.3,.5),'acciaio_nero',(0,0,40)); m.b((-1.45,3.45,-7.0),(.75,.75,3.6),'polimero',(0,0,40)); 
    # tamburo laterale grande
    with m.osso('caricatore',(0,-.4,-4.0)):
        m.bb((-.7,-1.6,-5.2),(.7,.2,-2.8),'polimero'); m.cil((0,-3.4,-4.0),5.4,1.9,'polimero_grigio','x',12); m.cil((0,-3.4,-4.0),4.4,2.1,'polimero','x',12); m.cil((0,-3.4,-4.0),1.4,2.3,'acciaio_medio','x',12)
        for a in range(0,360,45): [m.b((s*1.06,-3.4+1.7*math.cos(a*D),-4.0+1.7*math.sin(a*D)),(.04,.5,.5),'ottone',(a,0,0),bordo=False) for s in(1,-1)]
    # bipiede chiuso, calcio
    for s in(1,-1): m.b((s*.7,.1,-14.2),(.36,.36,6.6),'acciaio_medio',(2,s*2,0)); m.b((s*.8,.2,-10.9),(.5,.5,.8),'gomma')
    m.cil((0,1.5,5.2),1.05,2.8,'acciaio_nero',n=8); m.bb((-.62,-.2,5.4),(.62,2.4,10.0),'polimero'); m.b((0,-.6,8.6),(1.1,2.2,2.8),'polimero',(18,0,0)); m.bb((-.68,-2.0,10.0),(.68,2.5,10.5),'gomma'); m.b((0,-.6,-9.0),(.95,2.4,1.1),'polimero',(-8,0,0))
    m.slitta(0,3.05,-4.6,1.8,1.0); m.info['mira']=olografico(m,3.45,-.8); fiamma(m,y,-22.3,5.2); mano_destra(m,-14,1.2,2.0); mano_sinistra(m,.0,-8.6,1.8)
@arma('rg1','lunga')
def _(m):
    # cannone elettrico: due rotaie, bobine di rame, celle di energia
    y=1.7; impugnatura(m,3.9,1.25,2.0,-14,'polimero','zigrino')
    m.bb((-.9,-.1,-6.2),(.9,2.6,4.4),'bianco_p'); m.bb((-.7,2.5,-6.0),(.7,3.0,4.0),'polimero'); m.bb((-.96,.3,-5.6),(.96,.9,3.8),'polimero_grigio'); guardia(m,-3.0,-.6,0,1.6,.6,'polimero'); grilletto(m,-1.6); [m.vite(.9,yy,zz,.4,'acciaio') for yy,zz in((2.1,-5.4),(2.1,3.6),(1.3,3.6))]
    [m.bb((s*.9,1.2,-4.6),(s*.98,1.9,1.4),'nero') for s in(1,-1)]; [m.b((s*1.0,1.55,-4.2+i*1.1),(.03,.44,.7),'luce_b',facce=['east' if s>0 else 'west'],bordo=False) for i in range(5) for s in(1,-1)]
    # rotaie con bobine
    for yy,h in((2.75,.8),(.65,.8)): m.b((0,yy,-14.4),(1.3,h,16.6),'acciaio_nero'); m.b((0,yy+(-.42 if yy>2 else .42),-14.4),(.7,.08,16.4),'rame_l')
    for i in range(6): z_=-7.6-i*2.3; m.bb((-1.05,.1,z_-.45),(1.05,3.3,z_+.45),'polimero_grigio'); m.bb((-1.12,.7,z_-.28),(1.12,2.7,z_+.28),'rame_l'); m.b((0,3.34,z_),(.7,.06,.5),'luce_b',bordo=False)
    [m.b((s*.72,y,-14.4),(.1,.34,15.8),'luce_b',bordo=False) for s in(1,-1)]; m.bb((-1.0,.0,-23.2),(1.0,3.4,-22.2),'acciaio'); m.bb((-.42,1.2,-23.24),(.42,2.2,-23.2),'nero',facce=['north']); m.info['bocca']=(0,y,-23.3)
    m.b((0,.0,-10.4),(1.2,1.0,4.6),'polimero'); m.b((0,-1.5,-10.0),(1.05,2.4,1.2),'polimero',(-8,0,0))
    with m.osso('caricatore',(0,-.6,-4.4)):
        m.bb((-.95,-3.4,-5.9),(.95,.2,-3.0),'polimero_grigio'); m.bb((-1.05,-3.8,-6.0),(1.05,-3.35,-2.9),'polimero')
        for i in range(3):
            for s in(1,-1): m.b((s*.97,-.8-i*.95,-4.45),(.05,.6,1.9),'luce_b',bordo=False)
    [m.tubo((s*1.15,.0,3.0),1.0,.3,.2,'gomma','x',8) for s in(1,-1)]; m.b((1.12,.4,-1.0),(.34,.34,7.4),'gomma',(-4,0,0)); m.b((-1.12,.4,-1.0),(.34,.34,7.4),'gomma',(-4,0,0))
    m.bb((-.7,.4,4.4),(.7,2.4,6.4),'polimero_grigio'); m.bb((-.72,-1.6,6.4),(.72,2.7,9.8),'bianco_p'); m.b((0,-.5,7.6),(1.2,1.0,4.6),'polimero',(20,0,0)); m.bb((-.78,-1.9,9.8),(.78,2.8,10.4),'gomma')
    m.slitta(0,3.0,-5.2,3.4,1.05); m.info['mira']=cannocchiale(m,3.4,-.6,8.0,1.15,campana=1.6); m.info['zoom']=2
    with m.osso('fiamma',(0,y,-23.4)): m.b((0,y,-23.6),(3.0,3.0,.02),'fiamma',facce=['south','north'],bordo=False)
    mano_destra(m,-14,1.25,2.0); mano_sinistra(m,-.6,-10.0,1.4)
