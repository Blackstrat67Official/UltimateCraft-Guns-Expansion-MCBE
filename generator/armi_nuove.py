"""Armi aggiunte nella 1.5.0"""
from armi import *
@arma('tk30','pistola')
def _(m):
    z=pistola(m,L=7.6,w=.98,h=1.02,carr='acciaio',telaio='acciaio',zig='zigrino',cane=True,rail=False,lg=3.9,pg=1.65,wg=.96,cal=.44)
    with m.tr((-16,0,0)):
        for s in(1,-1): m.b((s*.55,-2.1,.05),(.06,.62,.62),'rosso',(45,0,0),bordo=False); m.vite(.5,-3.5,.05,.26,'acciaio_chiaro')
    m.cil((0,.42,z+.1),.4,.5,'acciaio_medio',n=8); m.tubo((0,-4.15,1.75),.62,.24,.12,'acciaio_medio','x')
@arma('um45','lunga')
def _(m):
    y=1.55; impugnatura(m,3.8,1.2,2.0,-12,'polimero')
    m.bb((-.78,-.1,-6.6),(.78,1.1,3.8),'polimero'); m.bb((-.74,1.0,-6.8),(.74,2.45,3.9),'polimero'); m.bb((-.5,2.4,-6.6),(.5,2.62,3.6),'polimero_grigio'); [m.b((s*.79,1.02,-1.4),(.03,.08,10.2),'nero',facce=['east' if s>0 else 'west'],bordo=False) for s in(1,-1)]
    guardia(m,-3.1,-.7,0,1.6,.5,'polimero'); grilletto(m,-1.7); m.b((.76,1.75,-1.6),(.06,.7,2.0),'acciaio_chiaro'); m.b((-.86,2.0,-4.6),(.35,.35,.7),'acciaio_nero'); [m.vite(.78,yy,zz,.32) for yy,zz in((.4,1.0),(.4,3.2),(1.8,3.2),(.4,-5.8))]
    m.b((-.8,.35,-.3),(.08,.3,.9),'acciaio_chiaro',(-18,0,0)); m.b((-.81,.2,.25),(.05,.18,.18),'rosso',bordo=False)
    m.bb((-.86,.15,-10.4),(.86,2.35,-6.5),'polimero'); feritoie(m,.86,1.75,-10.0,-6.9,3,.34); zigrinature(m,.86,.75,.7,-10.0,8,.42); m.slitta(0,-.12,-10.0,-7.2,1.0,'polimero')
    canna(m,y,-12.4,-10.4,.78,'acciaio'); m.cil((0,y,-11.0),1.05,.7,'acciaio_nero',n=8); m.slitta(0,2.6,-6.4,3.2,1.0); m.info['mira']=olografico(m,2.98,-1.2)
    m.bb((-.62,-1.2,-5.4),(.62,.1,-3.2),'polimero'); caricatore_dritto(m,-4.3,-1.0,5.6,.92,1.5,3,'polimero_grigio',3)
    # calcio pieghevole
    m.bb((-.6,.7,3.8),(.6,2.2,4.6),'acciaio_nero'); m.b((0,1.75,7.0),(.8,.6,5.0),'polimero'); m.b((0,.1,7.4),(.7,.55,5.4),'polimero',(24,0,0)); m.bb((-.7,-2.0,9.4),(.7,2.2,10.1),'polimero'); m.bb((-.74,-2.1,10.1),(.74,2.3,10.5),'gomma')
    m.b((0,-1.4,-8.8),(.95,2.4,1.1),'polimero',(-8,0,0)); fiamma(m,y,-12.5,4); mano_destra(m,-12,1.2,2.0); mano_sinistra(m,-.3,-8.2,1.7)
@arma('gx36','lunga')
def _(m):
    y=1.35; impugnatura(m,3.9,1.15,1.9,-18,'polimero','zigrino')
    m.bb((-.78,-.1,-5.4),(.78,1.7,3.6),'polimero'); m.bb((-.66,1.6,-5.2),(.66,2.1,3.4),'polimero'); m.bb((-.7,-.9,-5.3),(.7,.1,-2.7),'polimero'); guardia(m,-2.7,-.6,0,1.5,.5,'polimero'); grilletto(m,-1.5)
    m.b((.79,1.05,-1.2),(.05,.8,2.3),'acciaio_chiaro'); m.b((-.82,.35,.4),(.1,.28,.85),'acciaio_chiaro',(-20,0,0)); [m.vite(.78,yy,zz,.34) for yy,zz in((.35,3.0),(1.2,3.0),(-.35,-4.6),(.35,-.2))]
    # maniglia con ottica integrata
    m.b((0,2.6,2.6),(.9,1.4,.9),'polimero',(24,0,0)); m.b((0,2.7,-4.4),(.9,1.3,.9),'polimero',(-20,0,0)); m.bb((-.5,3.1,-6.6),(.5,3.7,3.6),'polimero'); m.slitta(0,3.65,-6.4,1.2,1.0,'polimero'); m.bb((-.75,2.9,1.4),(.75,4.35,4.2),'polimero'); m.cil((0,3.75,4.25),1.0,.3,'gomma',n=12); m.cil((0,3.75,4.42),.8,.03,'lente',n=12); m.cil((0,3.75,1.35),1.0,.2,'acciaio_nero',n=12)
    m.b((0,2.95,-1.0),(.35,.5,1.0),'acciaio_nero'); m.info['mira']=punto_rosso(m,4.0,-2.6)
    # astina affusolata con feritoie
    m.bb((-.85,.0,-12.4),(.85,1.9,-5.3),'polimero'); m.bb((-.6,1.8,-12.2),(.6,2.3,-5.2),'polimero'); feritoie(m,.85,1.25,-12.0,-6.0,5,.42); m.bb((-.7,-.1,-12.7),(.7,2.2,-12.3),'acciaio_nero')
    canna(m,y,-17.6,-12.6,.64); m.cil((0,y,-13.6),1.0,1.0,'acciaio',n=8); spegnifiamma(m,y,-17.0,.95,1.9); m.b((0,.1,-10.4),(.9,2.2,1.0),'polimero',(-10,0,0)) if False else None
    caricatore_curvo(m,-4.0,-.7,6,.95,.95,1.85,1,4.5,'ambra',True,'polimero')
    with m.osso('caricatore'): [m.cil((0,-1.3-i*.72,-4.05-i*i*.045),.5,1.45,'ottone','z',8) for i in range(5)]
    # calcio scheletrico
    m.bb((-.6,-.1,3.5),(.6,1.7,4.4),'acciaio_nero'); m.b((0,1.3,7.0),(.9,.7,5.6),'polimero'); m.b((0,-.7,7.2),(.8,.6,5.6),'polimero',(20,0,0)); m.bb((-.65,-2.5,9.4),(.65,1.8,10.1),'polimero'); m.bb((-.7,-2.6,10.1),(.7,1.9,10.5),'gomma')
    fiamma(m,y,-19.0,3.8); mano_destra(m,-18,1.15,1.9); mano_sinistra(m,.0,-8.6,1.7)
@arma('av9','lunga')
def _(m):
    y=1.35
    with m.tr((-18,0,0)): m.bb((-.55,-3.8,-.85),(.55,.3,.85),'polimero'); m.bb((-.62,-3.5,-.6),(.62,-.6,.6),'zigrino')
    m.bb((-.68,-.05,-5.0),(.68,1.7,4.0),'acciaio'); m.bb((-.58,1.65,-4.8),(.58,2.2,3.9),'acciaio'); [m.b((0,2.24,-3.4+i*1.1),(.86,.08,.3),'acciaio_medio') for i in range(6)]; [m.vite(.68,yy,zz,.26,'acciaio_medio') for yy,zz in((.7,-4.4),(.3,-4.4),(.4,3.4),(1.2,3.4),(.3,-.8))]
    guardia(m,-2.8,-.6,0,1.5,.5,'acciaio'); grilletto(m,-1.5); m.b((.72,1.0,.3),(.1,.25,3.2),'acciaio_nero',(5,0,0))
    with m.osso('carrello',(0,1.5,0)): m.b((.66,1.6,-1.6),(.1,.5,2.6),'acciaio_chiaro'); m.b((1.0,1.6,-2.7),(.75,.28,.36),'acciaio_chiaro')
    m.info['corsa']=1.5
    m.bb((-.88,.0,-9.4),(.88,1.6,-5.0),'polimero'); feritoie(m,.88,1.0,-9.1,-5.3,4,.32); m.bb((-.6,1.5,-9.2),(.6,2.2,-5.0),'polimero')
    # canna silenziata integrale
    m.cil((0,y,-14.4),1.75,10.4,'acciaio_nero',n=12); [m.cil((0,y,z_),1.83,.22,'acciaio',n=12) for z_ in(-9.6,-12.2,-16.8,-19.3)]; bocca(m,y,-19.62,.6); mirino_ant(m,2.2,3.0,-17.8,'acciaio')
    m.bb((-.42,2.2,-4.8),(.42,2.55,-3.6),'acciaio_nero'); m.slitta(0,2.25,-3.2,2.6,.95); m.info['mira']=punto_rosso(m,2.62,-.4)
    caricatore_curvo(m,-3.9,-.1,5,.95,.92,1.9,0,3.5,'polimero_grigio')
    # calcio in legno scheletrico
    m.b((0,1.2,5.4),(.95,1.0,3.0),'legno'); m.b((0,1.05,8.2),(1.0,.85,4.6),'legno',(3,0,0)); m.b((0,-.9,7.6),(1.0,.85,6.2),'legno',(24,0,0)); m.bb((-.55,-2.6,10.0),(.55,1.4,10.9),'legno'); m.bb((-.6,-2.7,10.9),(.6,1.5,11.3),'gomma')
    fiamma(m,y,-19.7,1.6); mano_destra(m,-18,1.1,1.7); mano_sinistra(m,.0,-7.4,1.75)
@arma('svk63','lunga')
def _(m):
    y=1.35; z0=-24.5
    m.bb((-.66,-.05,-5.4),(.66,1.75,3.6),'acciaio'); m.bb((-.56,1.7,-5.2),(.56,2.2,3.5),'acciaio'); [m.vite(.66,yy,zz,.26,'acciaio_medio') for yy,zz in((.8,-4.9),(.3,-4.9),(.4,3.0),(1.2,3.0),(.3,-.6))]; guardia(m,-2.9,-.6,0,1.5,.5,'acciaio'); grilletto(m,-1.5); m.b((.7,1.0,.2),(.1,.25,3.4),'acciaio_nero',(5,0,0))
    with m.osso('carrello',(0,1.5,0)): m.b((.64,1.6,-1.8),(.1,.5,2.8),'acciaio_chiaro'); m.b((1.0,1.6,-3.0),(.75,.28,.36),'acciaio_chiaro')
    m.info['corsa']=1.6
    m.bb((-.85,.1,-13.4),(.85,1.45,-5.3),'legno_scuro'); m.bb((-.62,1.4,-13.2),(.62,2.35,-5.3),'legno_scuro'); [m.b((s*.63,1.85,-6.6-i*1.35),(.03,.42,.9),'nero',facce=['east' if s>0 else 'west'],bordo=False) for i in range(5) for s in(1,-1)]; [m.b((s*.86,.75,-9.4),(.05,.4,6.6),'legno') for s in(1,-1)]; m.bb((-.78,.0,-13.8),(.78,2.3,-13.3),'acciaio')
    canna(m,y,z0,-13.6,.64,'acciaio'); m.cil((0,2.0,-15.4),.55,3.4,'acciaio',n=8); m.bb((-.42,.8,-18.4),(.42,2.3,-17.3),'acciaio'); mirino_ant(m,2.2,3.1,-22.4,'acciaio'); m.bb((-.4,.8,-22.9),(.4,2.3,-21.9),'acciaio'); spegnifiamma(m,y,z0+.4,.92,2.6,'acciaio')
    # calcio a scheletro con impugnatura
    with m.tr((-20,0,0)): m.bb((-.55,-3.9,-.75),(.55,.4,.9),'legno_scuro'); m.bb((-.6,-3.3,-.5),(.6,-1.0,.6),'legno_zigrino')
    m.b((0,.75,5.0),(1.1,1.5,3.2),'legno_scuro',(-6,0,0)); m.b((0,.9,8.4),(1.15,1.0,6.0),'legno_scuro',(5,0,0)); m.b((0,-1.95,6.3),(1.05,.9,9.2),'legno_scuro',(13.5,0,0)); m.bb((-.6,-3.4,10.4),(.6,1.2,11.6),'legno_scuro'); m.bb((-.65,-3.5,11.6),(.65,1.3,12.05),'gomma'); m.b((0,1.75,7.6),(1.0,.7,3.0),'cuoio')
    caricatore_dritto(m,-3.8,-.05,2.8,.95,2.5,2,'acciaio',3,'acciaio'); m.bb((-.72,1.0,-2.4),(-.6,2.6,.6),'acciaio_nero'); m.info['mira']=cannocchiale(m,2.5,-1.4,9.5,1.05,campana=1.6); m.info['zoom']=2
    fiamma(m,y,z0-2.4,4.8); mano_destra(m,-20,1.1,1.8); mano_sinistra(m,.1,-9.2,1.7)
@arma('ks12','lunga')
def _(m):
    y=1.35
    with m.tr((-18,0,0)): m.bb((-.55,-3.9,-.85),(.55,.3,.85),'polimero'); m.bb((-.62,-3.5,-.6),(.62,-.6,.6),'zigrino')
    m.bb((-.78,-.05,-5.4),(.78,1.8,4.0),'acciaio_nero'); m.bb((-.68,1.7,-5.2),(.68,2.3,3.9),'acciaio_nero'); m.slitta(0,2.3,-4.8,3.4,1.0); [m.vite(.78,yy,zz,.3,'acciaio_medio') for yy,zz in((.8,-4.9),(.3,-4.9),(.4,3.4),(1.3,3.4),(.3,-.6))]; guardia(m,-2.9,-.6,0,1.55,.55,'acciaio_nero'); grilletto(m,-1.5); m.b((.82,1.0,.3),(.1,.25,3.4),'acciaio',(5,0,0))
    with m.osso('carrello',(0,1.5,0)): m.b((.76,1.6,-1.8),(.1,.7,3.0),'acciaio_chiaro'); m.b((1.15,1.6,-3.1),(.8,.32,.4),'acciaio_chiaro')
    m.info['corsa']=1.7
    astina_scanalata(m,1.35,-12.2,-5.3,2.1,2.2,'polimero',5); canna(m,y,-18.2,-12.2,1.1,'acciaio_nero',foro=.76); m.cil((0,2.05,-13.4),.7,2.2,'acciaio',n=8); m.bb((-.45,.9,-15.0),(.45,2.5,-14.2),'acciaio'); mirino_ant(m,1.9,3.2,-17.2,'acciaio'); freno(m,y,-17.8,1.5,2.0)
    m.info['mira']=punto_rosso(m,2.68,-.6)
    with m.osso('caricatore',(0,-.5,-4.0)):
        m.bb((-.72,-5.4,-5.4),(.72,.2,-2.6),'polimero'); m.bb((-.82,-5.8,-5.55),(.82,-5.35,-2.45),'polimero_grigio')
        for i in range(4):
            for s in(1,-1): m.cil((s*.73,-1.2-i*1.05,-4.0),.62,.06,'rosso','x',12); m.cil((s*.75,-1.2-i*1.05,-4.0),.26,.06,'ottone','x',8)
    calcio_telescopico(m,1.2,4.0,7.4); m.b((0,-.6,-10.0),(.95,2.3,1.1),'polimero',(-8,0,0)); fiamma(m,y,-19.9,6); mano_destra(m,-18,1.1,1.7); mano_sinistra(m,.25,-8.4,1.95)
@arma('gl6','lunga')
def _(m):
    y=1.4; impugnatura(m,3.9,1.25,2.0,-14,'polimero')
    m.bb((-.7,-.1,-3.0),(.7,1.4,3.6),'polimero_verde'); m.bb((-.75,2.6,-13.0),(.75,3.3,3.2),'polimero_verde'); m.bb((-.9,.2,1.4),(.9,3.2,3.4),'polimero_verde'); m.bb((-.9,-1.0,-12.4),(.9,3.2,-11.6),'polimero_verde'); m.bb((-1.0,-.8,-3.6),(1.0,3.0,-2.8),'polimero_verde'); guardia(m,-2.9,-.6,0,1.6,.6,'polimero'); grilletto(m,-1.6); [m.vite(.9,yy,2.4,.4) for yy in(.8,2.6)]
    m.pivot['tamburo']=(0,.4,-7.6)
    with m.osso('tamburo'):
        yc=.4; m.cil((0,yc,-7.6),5.2,7.2,'polimero_verde',n=12); [m.cil((0,yc,z_),5.35,.5,'acciaio_nero',n=12) for z_ in(-11.0,-4.2)]; m.cil((0,yc,-7.6),1.2,8.4,'acciaio',n=12)
        for a in range(0,360,60):
            x,yy=1.62*math.sin(a*D),yc+1.62*math.cos(a*D); m.cil((x,yy,-11.3),1.5,.12,'nero',n=12); m.cil((x,yy,-11.33),1.1,.12,'ottone',n=12); m.cil((x,yy,-3.92),1.35,.14,'ottone',n=12); m.cil((x,yy,-3.86),.5,.14,'acciaio_medio',n=8); m.b((2.62*math.sin((a+30)*D),yc+2.62*math.cos((a+30)*D),-7.6),(.5,.16,5.2),'acciaio_nero',(0,0,-a-30))
    canna(m,y+.62,-18.6,-12.2,2.0,'acciaio_nero',foro=1.5); [m.cil((0,y+.62,z_),2.2,.4,'acciaio',n=12) for z_ in(-12.8,-15.4,-18.2)]; m.bb((-.8,2.9,-17.2),(.8,3.4,-12.8),'polimero_verde')
    m.slitta(0,3.3,-11.8,2.8,1.05); m.info['mira']=olografico(m,3.7,-1.4); m.b((0,-.6,-15.0),(1.1,3.2,1.3),'polimero',(-6,0,0)); m.bb((-.7,.6,-16.0),(.7,1.4,-13.8),'polimero')
    m.cil((0,1.5,6.0),1.0,5.2,'acciaio_nero',n=8); m.bb((-.65,-2.6,7.6),(.65,2.4,9.4),'polimero'); m.b((0,-.3,6.4),(1.0,.7,4.2),'polimero',(26,0,0)); m.bb((-.72,-2.8,9.4),(.72,2.6,10.1),'gomma')
    fiamma(m,y+.62,-18.7,5); mano_destra(m,-14,1.25,2.0); mano_sinistra(m,-1.4,-15.0,1.2,(34,-28))
@arma('rl7','lunga')
def _(m):
    y=2.0
    impugnatura(m,3.7,1.15,1.8,-14,'legno','legno_zigrino',base=False); m.bb((-.55,-.1,-3.2),(.55,1.0,1.4),'acciaio'); guardia(m,-2.8,-.6,0,1.5,.5,'acciaio'); grilletto(m,-1.5); m.b((0,-.9,5.0),(1.0,2.6,1.4),'legno',(-10,0,0)); m.bb((-.5,.2,4.2),(.5,1.0,5.8),'acciaio')
    # tubo, protezione in legno, cono posteriore
    m.cil((0,y,-1.0),1.9,22.0,'acciaio_nero',n=12); m.cil((0,y,1.0),2.6,9.6,'legno',n=12); [m.cil((0,y,z_),2.75,.45,'acciaio',n=12) for z_ in(-3.9,5.9)]; m.cil((0,y,-11.6),2.2,1.2,'acciaio',n=12); bocca(m,y,-12.23,1.5)
    for i in range(6): m.cil((0,y,10.2+i*.55),2.0+i*.32,.58,'acciaio_nero',n=12)
    m.cil((0,y,13.35),3.7,.4,'acciaio',n=12); m.cil((0,y,13.58),2.9,.05,'nero',n=12)
    mirino_ant(m,2.9,4.6,-9.6,'acciaio'); m.bb((-.4,2.8,-10.1),(.4,3.4,-9.1),'acciaio'); m.bb((-.35,2.9,-.6),(.35,3.4,.4),'acciaio'); mirino_post(m,3.3,4.6,-.1,'acciaio',w=1.0); m.info['mira']=4.6
    # ottica laterale
    m.bb((-1.9,2.4,-3.4),(-.9,3.2,-1.6),'acciaio'); m.bb((-2.4,3.0,-4.2),(-1.2,4.6,-.6),'polimero'); m.cil((-1.8,3.9,-4.6),1.1,.9,'acciaio_nero',n=12); m.cil((-1.8,3.9,-5.07),.9,.03,'lente',n=12); m.cil((-1.8,3.9,-.2),1.0,.9,'gomma',n=12)
    with m.osso('caricatore',(0,y,-12)):
        m.cil((0,y,-13.0),1.3,2.4,'polimero_verde',n=12)
        for d,z_,l in((1.9,-14.4,.6),(2.6,-14.9,.6),(3.1,-15.8,1.4),(3.0,-17.0,1.2),(2.6,-18.0,1.0),(2.1,-18.9,.9),(1.55,-19.7,.8),(1.0,-20.4,.8)): m.cil((0,y,z_),d,l,'polimero_verde',n=12)
        m.cil((0,y,-15.8),3.16,.3,'arancio',n=12); m.cil((0,y,-21.0),.6,.8,'ottone',n=8)
    m.b((0,-.6,-6.4),(1.0,2.8,1.2),'legno',(-4,0,0)); m.bb((-.5,.6,-7.2),(.5,1.3,-5.6),'acciaio'); fiamma(m,y,-12.3,7); mano_destra(m,-14,1.15,1.8); mano_sinistra(m,-1.2,-6.4,1.2,(34,-28))
