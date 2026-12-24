from pezzi import *
ARMI={}
def arma(id,classe):
    def deco(f):
        def crea():
            m=Modello(id); m.info.update(id=id,classe=classe,corsa=0); f(m); return m
        ARMI[id]=crea; return f
    return deco
# ------------------------------------------------------------------ PISTOLE
def pistola(m,L=6.9,w=1.08,h=1.15,carr='acciaio_nero',telaio='polimero',zig='zigrino',y=.95,ang=-16,lg=3.65,z1=1.75,tacche=True,arrot=False,rail=True,cane=False,cal=.42,pg=1.8,wg=1.12,finestra='acciaio_chiaro'):
    z0=z1-L; m.info.update(corsa=1.5,mira=y+h/2+.24)
    impugnatura(m,lg,wg,pg,ang,telaio,zig)
    # telaio
    m.bb((-w/2+.02,-.05,z0+.55),(w/2-.02,y-h/2+.12,z1-.1),telaio); m.b((0,.2,z1-.05),(w*.8,.5,.9),telaio,(-24,0,0))
    if rail:
        for i in range(3): m.b((0,-.1,z0+1.0+i*.5),(w*.72,.22,.26),telaio)
    guardia(m,-3.45,-.75,.0,1.6,.46,telaio); grilletto(m,-1.75,-.05,'acciaio_nero')
    m.b((w/2+.03,.12,-.35),(.1,.22,.8),'acciaio'); m.b((-w/2-.03,.12,-.55),(.1,.2,1.1),'acciaio'); m.vite(w/2-.02,.12,-1.75,.24); m.vite(w/2-.02,.1,.75,.2)
    m.b((-wg/2-.08,-.62,-.55),(.16,.38,.38),'acciaio')
    # caricatore
    with m.osso('caricatore',(0,-lg,0)):
        with m.tr((ang,0,0)): m.bb((-wg/2+.14,-lg-.1,-pg/2+.18),(wg/2-.14,-.6,pg/2-.2),'acciaio'); m.bb((-wg/2-.04,-lg-.45,-pg/2-.02),(wg/2+.04,-lg-.14,pg/2+.12),telaio)
    # carrello
    with m.osso('carrello',(0,y,0)):
        m.bb((-w/2,y-h/2+.12,z0),(w/2,y+h/2-.2,z1),carr); m.bb((-w/2+.2,y+h/2-.3,z0+.02),(w/2-.2,y+h/2,z1-.02),carr)
        for s in(1,-1): m.b((s*(w/2-.13),y+h/2-.13,(z0+z1)/2),(.27,.27,z1-z0-.06),carr,(0,0,45))
        if tacche: zigrinature(m,w/2,y-.03,h*.62,z1-1.55,6,ang=-6); 
        if L>6.2: zigrinature(m,w/2,y-.03,h*.62,z0+.45,4,ang=-6)
        m.b((w/2-.12,y+.24,-.95),(.28,h*.42,1.5),finestra); m.b((w/2+.004,y-.02,-.95),(.02,.06,1.6),'nero',facce=['east'],bordo=False); m.b((w/2+.03,y+.02,.02),(.08,.2,.55),'acciaio')
        m.bb((-.09,y+h/2-.04,z0+.35),(.09,y+h/2+.24,z0+.65),'acciaio_nero'); m.b((0,y+h/2+.14,z0+.655),(.11,.11,.02),'bianco',facce=['south'],bordo=False)
        m.bb((-.44,y+h/2-.04,z1-.62),(.44,y+h/2+.10,z1-.2),'acciaio_nero')
        for s in(1,-1): m.bb((s*.28-.16,y+h/2+.05,z1-.6),(s*.28+.16,y+h/2+.26,z1-.22),'acciaio_nero'); m.b((s*.28,y+h/2+.15,z1-.215),(.11,.11,.02),'bianco',facce=['south'],bordo=False)
        m.b((0,y-.1,z1+.02),(.42,.55,.06),'acciaio')
        for s in(1,-1): m.b((s*(w/2+.006),y-h*.30,(z0+z1)/2-.5),(.02,.05,L*.62),'nero',facce=['east' if s>0 else 'west'],bordo=False); m.b((s*(w/2-.02),y+h*.33,(z0+z1)/2-2.0),(.08,.10,L*.34),carr)
        m.b((w/2-.02,y+.30,-.95),(.10,.10,1.3),'ottone' if finestra!='ottone' else 'acciaio')
    m.cil((0,y+.08,z0-.02),.62,.14,'acciaio_chiaro',n=8); bocca(m,y+.08,z0-.095,cal); m.cil((0,y-.32,z0+.02),.34,.1,'acciaio',n=8)
    if cane: m.b((0,y+.12,z1+.32),(.34,.85,.34),'acciaio',(-32,0,0)); m.b((0,y+.45,z1+.55),(.36,.2,.42),'acciaio',(-32,0,0))
    fiamma(m,y+.08,z0-.15,3.4); mano_destra(m,ang,wg,pg); mano_sinistra_pistola(m,ang,wg,pg); return z0
@arma('vipera','pistola')
def _(m): pistola(m)
@arma('centurione','pistola')
def _(m):
    z=pistola(m,L=7.7,carr='acciaio_medio',telaio='acciaio_medio',zig='legno_zigrino',cane=True,rail=False,lg=4.1,pg=1.75,wg=1.0,cal=.5)
    for y in(-1.0,-3.3): 
        with m.tr((-16,0,0)): m.vite(.58,y,0,.3,'ottone')
    m.b((0,.55,2.0),(.8,.25,.9),'acciaio_medio',(22,0,0)); m.b((-.62,.42,.9),(.14,.24,.8),'acciaio_nero',(10,0,0))
@arma('falco','pistola')
def _(m):
    z=pistola(m,L=8.6,h=1.25,carr='cromo',telaio='polimero_grigio',zig='zigrino',cane=False,rail=True,finestra='ottone')
    m.b((0,.98,z-.75),(1.1,1.2,1.35),'acciaio_nero')
    for i in range(3): m.b((0,1.59,z-.35-i*.4),(.7,.02,.2),'nero',facce=['up'],bordo=False); [m.b((s*.556,1.15,z-.35-i*.4),(.02,.5,.2),'nero',facce=['east' if s>0 else 'west'],bordo=False) for s in(1,-1)]
    bocca(m,1.0,z-1.43,.46); m.b((0,-4.2,1.2),(1.35,.6,2.3),'arancio',(-16,0,0))
    for i in range(4):
        for s in(1,-1): m.b((s*.545,.98,z+2.0+i*.62),(.02,.6,.3),'arancio',(-20,0,0),facce=['east' if s>0 else 'west'],bordo=False)
    m.info['bocca']=(0,1.0,z-1.5)
@arma('scorpione','pistola')
def _(m):
    z=pistola(m,L=7.4,carr='acciaio',telaio='polimero',cane=False)
    z=freno(m,1.02,z,1.15,1.5,w=.95)
    with m.osso('caricatore'):
        with m.tr((-16,0,0)):
            m.bb((-.42,-8.1,-.74),(.42,-4.2,.72),'acciaio'); m.bb((-.52,-8.45,-.88),(.52,-8.05,.86),'polimero')
            for i in range(5):
                for s in(1,-1): m.b((s*.43,-7.4+i*.7,.35),(.03,.24,.24),'ottone')
    m.b((0,-.75,-4.0),(.5,1.5,.55),'polimero',(8,0,0))
@arma('ombra','pistola')
def _(m):
    z=pistola(m,L=7.0,carr='acciaio',telaio='polimero_sabbia',zig='zigrino_sabbia')
    z=silenziatore(m,1.03,z-.1,1.35,6.2); m.info.update(mira=1.95)
    with m.osso('carrello'):
        m.bb((-.07,1.4,-4.75),(.07,1.95,-4.5),'acciaio_nero')
        for s in(1,-1): m.bb((s*.26-.12,1.6,1.15),(s*.26+.12,1.97,1.45),'acciaio_nero')
    m.bb((-.4,-.75,-4.9),(.4,-.1,-3.1),'polimero'); m.cil((0,-.42,-4.95),.55,.2,'acciaio_chiaro',n=8); m.cil((0,-.42,-5.06),.42,.03,'lente',n=8)
@arma('titano','pistola')
def _(m):
    y=1.25; z0=-7.6; z1=2.0; m.info.update(corsa=1.7,mira=2.62)
    impugnatura(m,4.3,1.25,2.05,-14,'polimero','zigrino')
    m.bb((-.62,-.05,z0+2.2),(.62,.75,z1),'cromo'); guardia(m,-3.7,-.8,.05,1.75,.6,'cromo'); grilletto(m,-1.8)
    with m.osso('carrello',(0,y,0)):
        m.bb((-.68,.7,-2.1),(.68,2.0,z1+.05),'cromo'); m.b((0,2.02,.0),(.9,.25,4.0),'cromo'); zigrinature(m,.68,1.35,1.0,.5,6)
        m.b((.56,1.7,-1.0),(.28,.6,1.6),'acciaio_nero'); m.bb((-.5,2.05,1.3),(.5,2.34,1.85),'acciaio_nero')
        for s in(1,-1): m.bb((s*.3-.17,2.3,1.35),(s*.3+.17,2.64,1.75),'acciaio_nero')
    # canna triangolare
    m.bb((-.68,.7,z0),(.68,1.55,-2.15),'cromo'); m.b((0,1.7,(z0-2.15)/2),(1.0,.7,-z0-2.15),'cromo')
    for s in(1,-1): m.b((s*.5,1.66,(z0-2.15)/2),(.42,.62,-z0-2.2),'cromo',(0,0,s*28)); 
    m.slitta(0,2.0,z0+.5,-2.6,.9,'cromo'); bocca(m,1.35,z0-.01,.62); m.bb((-.08,2.1,z0+.2),(.08,2.62,z0+.5),'acciaio_nero')
    for s in(1,-1): m.b((s*.69,1.05,-4.8),(.03,.3,4.2),'acciaio_nero')
    m.b((0,1.5,2.35),(.42,.95,.4),'acciaio_nero',(-30,0,0)); m.vite(.63,.3,-.2,.4,'acciaio_nero'); m.vite(.63,.35,-3.0,.35,'acciaio_nero')
    with m.osso('caricatore',(0,-4,0)):
        with m.tr((-14,0,0)): m.bb((-.45,-4.4,-.8),(.45,-.6,.8),'acciaio'); m.bb((-.68,-4.8,-1.05),(.68,-4.42,1.15),'polimero')
    fiamma(m,1.35,z0-.1,5); mano_destra(m,-14,1.25,2.05); mano_sinistra_pistola(m,-14,1.25,2.05)
def revolver(m,L,mat,imp,zig,calcio_tondo=False):
    y=1.15; m.info.update(mira=2.1)
    with m.tr((-20,0,0)):
        m.bb((-.5,-3.4,-.75),(.5,.3,.85),mat); 
        for s in(1,-1):
            m.b((s*.55,-1.8,.05),(.28,3.4,1.75),imp); m.b((s*.71,-1.75,.05),(.06,2.4,1.25),zig); m.vite(.7,-1.2,0,.28,'ottone')
        m.b((0,-3.55,.15),(1.25,.55,2.1),imp,(8,0,0)); m.b((0,-.5,1.05),(.85,1.3,.5),imp,(-14,0,0))
    guardia(m,-3.3,-.7,.05,1.55,.42,mat); grilletto(m,-1.6)
    m.bb((-.52,-.05,-.75),(.52,1.75,1.15),mat); m.bb((-.46,-.05,-3.75),(.46,.3,-.7),mat); m.bb((-.4,1.72,-3.75),(.4,2.0,1.2),mat); m.bb((-.52,-.05,-4.1),(.52,2.0,-3.6),mat)
    m.b((0,.9,1.25),(.95,1.5,.6),mat,(-20,0,0)); m.vite(.5,.5,.4,.3,'acciaio_nero'); m.b((-.58,.75,.35),(.2,.45,.8),'acciaio_nero')
    with m.osso('tamburo',(0,y-.12,-2.2)):
        yc=y-.12; m.cil((0,yc,-2.2),1.72,2.55,mat,n=12); 
        for a in range(0,360,60):
            with m.tr((0,0,a+30),(0,yc,0)): m.b((0,yc+.84,-2.65),(.34,.16,1.5),'nero',bordo=False)
            with m.tr((0,0,a),(0,yc,0)): m.cil((0,yc+.52,-.9),.42,.06,'ottone',n=8); m.cil((0,yc+.52,-3.49),.36,.03,'nero',n=8)
    with m.osso('cane',(0,.9,1.1)): m.b((0,1.75,1.45),(.32,.95,.35),'acciaio_nero',(-34,0,0)); m.b((0,2.05,1.78),(.36,.18,.5),'acciaio_nero',(-20,0,0))
    z0=-4.0-L; canna(m,y+.38,z0,-4.0,.92,mat,foro=.44); m.bb((-.26,y+.72,z0+.05),(.26,y+.95,-4.0),mat); m.bb((-.32,y-.52,z0+(.05 if L<4 else .3)),(.32,y+.1,-4.0),mat); m.cil((0,y-.35,z0+.8),.42,1.4,'acciaio_nero',n=8)
    m.b((0,y+.98,z0+.55),(.16,.32,.9),'rosso' if L>3 else mat,(-10,0,0)); m.bb((-.36,1.95,.5),(.36,2.1,1.0),'acciaio_nero')
    for s in(1,-1): m.bb((s*.24-.12,2.05,.55),(s*.24+.12,2.16,.95),'acciaio_nero')
    if L>4:
        for i in range(4): m.b((0,y+.955,-4.7-i*1.0),(.2,.02,.55),'nero',facce=['up'],bordo=False)
    fiamma(m,y+.38,z0-.1,4.4); mano_destra(m,-20,1.2,1.8); mano_sinistra_pistola(m,-20,1.2,1.8)
@arma('sceriffo','pistola')
def _(m): revolver(m,5.6,'cromo','legno','legno_zigrino')
@arma('mastino','pistola')
def _(m): revolver(m,2.2,'acciaio_nero','polimero','zigrino')
# ------------------------------------------------------------------ MITRAGLIETTE
@arma('vespa','lunga')
def _(m):
    impugnatura(m,3.6,1.15,2.0,-4,'polimero'); y=1.35
    m.bb((-.72,-.1,-5.6),(.72,2.0,3.6),'acciaio_nero'); m.bb((-.6,1.9,-5.5),(.6,2.15,3.5),'acciaio_nero'); m.bb((-.78,.1,-5.65),(.78,1.0,-1.0),'polimero'); m.vite(.72,.45,1.2,.34); m.vite(.72,1.5,3.1,.3); m.vite(.72,.45,2.8,.3)
    guardia(m,-3.4,-.8,0,1.55); grilletto(m,-1.75); m.b((.73,1.5,-1.6),(.05,.65,2.0),'acciaio_chiaro'); m.b((-.8,1.6,-3.2),(.3,.35,.5),'acciaio')
    zigrinature(m,.78,.55,.7,-5.3,9,.3)
    canna(m,y,-7.4,-5.6,.75,'acciaio'); m.cil((0,y,-5.9),1.0,.5,'acciaio',n=8)
    with m.tr((0,0,0)): m.b((0,-1.2,-4.7),(.95,2.2,1.05),'polimero',(6,0,0)); zigrinature(m,.475,-1.2,1.6,-5.0,3,.3)
    m.slitta(0,2.12,-4.8,2.8,1.0); y2=punto_rosso(m,2.5,-.2); m.info.update(mira=y2)
    with m.osso('caricatore',(0,-3,0)):
        with m.tr((-4,0,0)): m.bb((-.42,-7.2,-.75),(.42,-.5,.7),'acciaio'); m.bb((-.52,-7.5,-.88),(.52,-7.15,.82),'polimero'); [m.b((s*.43,-6.6+i*.75,.3),(.03,.26,.26),'ottone') for i in range(4) for s in(1,-1)]
    # calcio a stampella
    for s in(1,-1): m.b((s*.62,.55,6.0),(.22,.42,5.2),'acciaio',(4,0,0))
    m.b((0,-.75,8.6),(1.46,3.2,.42),'acciaio'); m.b((0,-.75,8.85),(1.3,3.0,.18),'gomma')
    fiamma(m,y,-7.5,3.6); mano_destra(m,-4,1.15,2.0); mano_sinistra(m,-1.9,-4.7,.9,(34,-28)); 
@arma('cobra','lunga')
def _(m):
    impugnatura(m,3.8,1.15,1.9,-18,'polimero'); y=1.5
    m.cil((0,y,-1.2),1.5,9.4,'acciaio',n=12); m.bb((-.68,-.05,-3.2),(.68,1.3,3.4),'acciaio'); m.bb((-.62,-.15,-1.0),(.62,.35,3.2),'polimero'); m.bb((-.55,-.5,-4.9),(.55,1.0,-3.1),'acciaio')
    guardia(m,-3.0,-.8,-.05,1.55); grilletto(m,-1.7)
    for s in(1,-1): m.b((s*.7,.75,.6),(.08,.16,4.6),'acciaio_nero'); m.b((s*.7,1.15,-1.8),(.06,.14,2.2),'acciaio_nero')
    m.b((.72,1.62,-.9),(.1,.65,1.9),'acciaio_chiaro'); m.vite(.68,.4,2.6,.36); m.vite(.68,.1,-.3,.3); m.b((-.74,.1,.35),(.14,.3,.9),'acciaio_chiaro',(-25,0,0)); m.b((-.71,-.05,.85),(.05,.18,.18),'rosso',bordo=False)
    astina_scanalata(m,1.1,-10.2,-5.2,2.1,2.3,'polimero',4)
    m.cil((0,y+1.0,-8.0),.75,5.6,'acciaio',n=8); m.b((-.62,y+1.05,-8.2),(1.2,.3,.36),'acciaio_nero'); m.cil((-1.15,y+1.05,-8.2),.45,.5,'polimero','x',8)
    canna(m,y-.15,-11.9,-10.2,.72,'acciaio'); [m.b((0,y-.15,-11.3),(1.0,.18,.35),'acciaio',(0,0,a)) for a in(0,60,120)]
    m.bb((-.18,y+.6,-10.4),(.18,y+1.25,-9.9),'acciaio'); m.tubo((0,3.2,-10.2),1.1,.5,.14,'acciaio_nero'); m.bb((-.07,2.7,-10.25),(.07,3.2,-10.1),'acciaio_nero')
    m.bb((-.3,y+.7,2.2),(.3,y+1.1,3.0),'acciaio'); m.tubo((0,3.2,2.6),1.1,.5,.26,'acciaio_nero'); m.info.update(mira=3.2)
    m.info['mira']=3.22
    caricatore_curvo(m,-4.0,-.45,8,.88,.85,1.35,3,3.2,'acciaio_nero')
    m.bb((-.72,.4,3.3),(.72,2.2,4.1),'polimero'); calcio_telescopico(m,1.45,4.0,5.8)
    m.vite(.72,1.3,3.7,.34); fiamma(m,y-.15,-12,3.6); mano_destra(m,-18,1.15,1.9); mano_sinistra(m,-.05,-7.6,2.1)
@arma('gangster','lunga')
def _(m):
    y=1.35
    with m.tr((-20,0,0)): m.bb((-.52,-3.7,-.85),(.52,.4,.85),'legno'); m.b((0,-3.6,.15),(1.12,.6,1.95),'legno'); [m.b((0,-.9-i*.8,-.88),(.8,.3,.16),'legno') for i in range(3)]
    m.bb((-.68,-.05,-4.6),(.68,1.95,5.0),'acciaio'); m.bb((-.5,1.9,-4.4),(.5,2.12,4.9),'acciaio'); guardia(m,-3.0,-.7,0,1.6,.5,'acciaio'); grilletto(m,-1.6)
    m.b((.7,1.45,-1.8),(.05,.55,1.9),'acciaio_chiaro'); m.b((0,2.35,.6),(.45,.5,.6),'acciaio_chiaro'); m.cil((0,2.65,.6),.62,.2,'acciaio_chiaro','y',8); m.vite(.68,.4,1.6,.36); m.vite(.68,.4,3.6,.36); m.b((-.74,.35,.6),(.15,.25,.9),'acciaio_chiaro',(20,0,0))
    canna(m,y,-13.6,-4.6,.72,'acciaio',foro=.42)
    for i in range(11): m.cil((0,y,-5.1-i*.42),1.2,.16,'acciaio',n=8)
    m.b((0,y,-13.2),(1.05,1.05,1.3),'acciaio_nero'); [m.b((0,y+.53,-12.9-i*.35),(.6,.02,.18),'nero',facce=['up'],bordo=False) for i in range(3)]
    m.bb((-.07,y+.5,-13.3),(.07,2.75,-12.9),'acciaio_nero'); m.bb((-.4,2.1,4.0),(.4,2.4,4.7),'acciaio_nero'); [m.bb((s*.28-.14,2.35,4.1),(s*.28+.14,2.77,4.6),'acciaio_nero') for s in(1,-1)]; m.info['mira']=2.74
    with m.osso('caricatore',(0,-2,-3.9)):
        m.cil((0,-2.0,-3.9),5.2,1.9,'acciaio_nero','z',12); m.cil((0,-2.0,-3.9),4.3,2.1,'acciaio','z',12); m.cil((0,-2.0,-3.9),1.3,2.35,'acciaio_chiaro','z',12); m.bb((-.5,-.2,-4.6),(.5,.5,-3.2),'acciaio_nero')
        for a in range(0,360,45):
            with m.tr((0,0,a),(0,-2,0)): m.b((0,-.45,-3.9),(.3,.9,2.18),'acciaio')
    # impugnatura anteriore in legno
    m.b((0,-1.3,-8.6),(1.15,3.6,1.35),'legno',(-10,0,0)); [m.b((0,-.6-i*.75,-9.4+i*-.0+i*.13),(.9,.28,.16),'legno') for i in range(3)]; m.bb((-.55,.3,-9.6),(.55,.75,-6.5),'legno')
    calcio_legno(m,1.05,5.0,8.6,'legno',2.0); m.b((0,1.0,4.9),(1.36,1.7,.4),'acciaio')
    fiamma(m,y,-14,4); mano_destra(m,-20,1.05,1.7); mano_sinistra(m,-1.9,-8.4,1.1,(34,-28))
@arma('mantide','lunga')
def _(m):
    y=1.7; impugnatura(m,3.0,1.2,2.0,-10,'polimero_sabbia','zigrino_sabbia')
    m.bb((-.85,.0,-4.6),(.85,2.1,9.2),'polimero_sabbia'); m.bb((-.7,2.0,-6.4),(.7,2.7,8.8),'polimero'); m.b((0,-.6,-3.6),(1.3,1.6,2.2),'polimero_sabbia',(20,0,0)); m.bb((-.72,-1.5,-3.4),(.72,-1.15,.2),'polimero_sabbia')
    m.bb((-.8,-2.6,3.2),(.8,.2,8.9),'polimero_sabbia'); m.b((0,-.9,2.7),(1.4,2.6,1.3),'polimero_sabbia',(-28,0,0)); m.bb((-.85,-2.8,8.9),(.85,2.5,9.35),'gomma')
    grilletto(m,-1.7,-.05); [m.b((s*.86,1.0,2.6),(.04,.9,2.8),'polimero') for s in(1,-1)]; [m.b((s*.88,.6+i*.35,6.8),(.05,.16,2.6),'polimero') for s in(1,-1) for i in range(4)]
    m.b((0,.2,-5.2),(1.35,1.3,1.8),'polimero'); canna(m,1.4,-9.0,-5.5,.72); spegnifiamma(m,1.4,-8.6,.95,1.6)
    m.vite(.85,.5,.6,.4); m.vite(.85,1.6,8.2,.36); m.b((.86,-1.6,5.4),(.04,.9,1.6),'nero',facce=['east'],bordo=False)
    with m.osso('caricatore',(0,2.9,2)):
        m.bb((-.62,2.72,-2.6),(.62,3.5,7.6),'ambra'); m.bb((-.7,2.7,6.9),(.7,3.6,8.2),'polimero'); m.bb((-.66,2.7,-2.75),(.66,3.56,-2.3),'polimero')
        for i in range(17): m.cil((0,3.12,-2.0+i*.52),.44,1.262,'ottone','x',8)
    m.slitta(0,2.7,-6.0,-3.0,1.0); m.bb((-.75,3.05,-5.6),(.75,3.35,-3.4),'acciaio_nero')
    y2=olografico(m,3.62,-3.0) if False else punto_rosso(m,3.35,-4.4); m.info['mira']=y2
    fiamma(m,1.4,-10.4,3.6); mano_destra(m,-10,1.2,2.0); mano_sinistra(m,-1.0,-4.6,1.4,(36,-30))
# ------------------------------------------------------------------ FUCILI D'ASSALTO
def base_ar(m,mat='acciaio_nero',pol='polimero',zig='zigrino',ac=-12,car=True,carmat='acciaio_nero',y=1.55):
    impugnatura(m,4.0,1.12,1.8,-20,pol,zig)
    m.bb((-.62,-.05,-4.5),(.62,.95,2.6),mat); m.bb((-.68,-.75,-4.6),(.68,.4,-2.5),mat); m.b((0,-.35,-2.4),(1.0,.8,.5),mat,(30,0,0))
    m.bb((-.6,.9,-5.0),(.6,2.05,2.7),mat); [m.b((s*.5,2.0,-1.15),(.32,.32,7.6),mat,(0,0,45)) for s in(1,-1)]
    guardia(m,-2.7,-.6,-.02,1.5,.42,mat); grilletto(m,-1.45)
    m.b((.62,1.42,-1.35),(.08,.62,2.1),'acciaio_chiaro'); m.b((.68,1.05,-1.35),(.1,.16,2.2),mat); m.cil((.62,1.55,.35),.55,.7,mat,'z',8); m.b((.68,1.75,.0),(.3,.5,.6),mat,(0,30,0))
    m.vite(.62,.25,2.1,.34,'acciaio'); m.vite(.68,-.1,-4.2,.34,'acciaio'); m.vite(.62,.35,-1.1,.22,'acciaio'); m.vite(.62,.35,-.2,.22,'acciaio'); m.b((-.68,.45,.55),(.14,.22,.75),'acciaio',(0,0,0)); m.b((.68,.2,-2.2),(.12,.35,.4),'acciaio')
    m.b((0,1.95,2.75),(1.3,.25,.5),'acciaio'); m.slitta(0,2.05,-4.9,2.4,1.0,mat)
    if car: caricatore_polimero(m,-3.5,-.7,6,.9,.9,1.75,1,3.0,pol)
    m.b((0,1.0,2.75),(.5,.9,.3),'acciaio'); anello_cinghia(m,-.72,.5,2.4); m.b((-.62,1.35,-.9),(.06,.5,1.2),'acciaio_medio'); m.b((.66,.62,.45),(.1,.2,.2),'acciaio_chiaro'); m.b((-.70,.55,-1.95),(.1,.6,.3),'acciaio_medio')
    for z_ in(-3.9,-3.5,-3.1): m.b((0,-.73,z_),(1.42,.06,.12),mat)
@arma('lupo','lunga')
def _(m):
    base_ar(m); y=1.5; astina_scanalata(m,1.5,-13.2,-5.0,1.85,1.9,'polimero',6); m.slitta(0,2.45,-13.0,-5.1,.95,'polimero')
    canna(m,y,-17.0,-13.2,.62); m.bb((-.4,1.1,-14.3),(.4,1.95,-13.6),'acciaio_nero'); spegnifiamma(m,y,-16.4,.92,1.8)
    calcio_telescopico(m,1.4,2.7,7.4); m.info['mira']=punto_rosso(m,2.42,-.8)
    m.bb((-.4,2.8,-12.9),(.4,3.05,-12.2),'polimero'); m.bb((-.35,3.0,-12.9),(.35,3.15,-11.6),'polimero')
    m.b((0,-.6,-9.8),(.85,2.2,1.0),'polimero',(-10,0,0))
    fiamma(m,y,-18.3,3.8); mano_destra(m,-20,1.12,1.8); mano_sinistra(m,.55,-8.2,1.85)
@arma('orso','lunga')
def _(m):
    y=1.2; 
    with m.tr((-18,0,0)): m.bb((-.52,-3.9,-.8),(.52,.3,.8),'legno'); m.bb((-.6,-3.9,-.55),(.6,-.6,.55),'legno_zigrino'); m.bb((-.56,-4.1,-.85),(.56,-3.85,.85),'legno')
    m.bb((-.66,-.05,-4.8),(.66,1.6,4.2),'acciaio'); [m.b((s*.67,.35,-.3),(.04,.7,8.4),'acciaio') for s in(1,-1)]
    m.bb((-.6,1.55,-3.6),(.6,2.15,4.1),'acciaio'); m.b((0,2.12,.25),(.85,.35,7.5),'acciaio'); [m.b((0,2.28,-2.6+i*1.1),(.9,.06,.3),'acciaio') for i in range(6)]
    [m.vite(.68,yy,zz,.24,'acciaio_medio') for yy,zz in((.7,-4.3),(.2,-4.3),(.7,3.6),(.2,3.6),(.25,.6),(.25,-1.0),(1.2,3.6))]
    guardia(m,-2.9,-.6,0,1.5,.55,'acciaio'); grilletto(m,-1.5); m.b((.72,.9,.4),(.1,.25,3.4),'acciaio_nero',(6,0,0)); m.b((0,-.5,-2.6),(.3,1.0,.3),'acciaio')
    with m.osso('carrello',(0,1.5,0)): m.b((.66,1.55,-1.4),(.1,.5,2.6),'acciaio_chiaro'); m.b((1.0,1.6,-2.5),(.75,.28,.36),'acciaio_chiaro')
    m.info['corsa']=1.6
    # astina e tubo gas in legno
    m.bb((-.85,.0,-11.0),(.85,1.35,-5.0),'legno'); [m.b((s*.86,.65,-8.0),(.12,.5,5.2),'legno') for s in(1,-1)]; m.bb((-.6,1.75,-10.6),(.6,2.55,-5.0),'legno'); m.bb((-.72,.0,-11.4),(.72,2.45,-10.95),'acciaio'); m.bb((-.72,.0,-5.1),(.72,2.3,-4.7),'acciaio')
    [m.b((s*.606,2.15,-6.4-i*1.3),(.02,.3,.8),'nero',facce=['east' if s>0 else 'west'],bordo=False) for i in range(3) for s in(1,-1)]
    canna(m,y,-17.6,-11.0,.66,'acciaio'); m.cil((0,2.0,-12.2),.62,1.8,'acciaio',n=8); m.b((0,1.6,-13.0),(.6,1.4,.8),'acciaio',(28,0,0)); m.bb((-.4,.8,-16.4),(.4,1.75,-15.4),'acciaio'); mirino_ant(m,1.7,2.95,-15.9,'acciaio'); freno(m,y,-17.3,.95,1.3); m.cil((0,.6,-14.5),.22,6.5,'acciaio_medio',n=8)
    m.bb((-.42,2.1,-4.9),(.42,2.5,-3.4),'acciaio_nero'); mirino_post(m,2.4,2.95,-3.6,w=.9); m.info['mira']=2.95
    calcio_legno(m,.95,4.2,9.0,'legno',1.9,'acciaio'); caricatore_curvo(m,-3.9,-.1,8,.95,.9,1.9,-2,7,'ruggine' if False else 'acciaio')
    fiamma(m,y,-18.8,4.4); mano_destra(m,-18,1.05,1.6); mano_sinistra(m,.0,-8.0,1.7)
@arma('grifone','lunga')
def _(m):
    y=1.45; impugnatura(m,3.6,1.15,1.9,-14,'polimero_verde','zigrino_verde')
    m.bb((-.78,-.1,-4.4),(.78,1.9,9.8),'polimero_verde'); m.bb((-.7,-1.6,2.6),(.7,.1,9.6),'polimero_verde'); m.b((0,-1.0,9.0),(1.4,3.6,1.4),'polimero_verde',(6,0,0)); m.bb((-.8,-3.0,9.7),(.8,2.1,10.2),'gomma'); [m.b((s*.72,1.85,2.6),(.35,.35,14),'polimero_verde',(0,0,45)) for s in(1,-1)]
    m.bb((-.6,1.85,-7.6),(.6,2.3,7.5),'acciaio_nero'); m.slitta(0,2.3,-7.4,5.0,1.0); m.bb((-.72,.35,-10.6),(.72,2.0,-4.2),'polimero_verde'); zigrinature(m,.72,1.1,.9,-10.0,8,.55,'polimero')
    m.b((0,-1.35,-1.9),(.75,.3,4.0),'polimero_verde'); m.b((0,-.75,-3.9),(.75,1.6,.5),'polimero_verde',(24,0,0)); grilletto(m,-1.5)
    m.b((.79,.95,5.8),(.05,.8,2.2),'acciaio_chiaro'); m.b((-.79,.95,5.8),(.05,.8,2.2),'polimero'); [m.vite(.78,yy,zz,.34) for yy,zz in((.5,1.6),(1.4,8.8),(-.9,8.6),(.4,-3.6))]; m.b((-.95,1.6,-6.2),(.6,.4,.5),'acciaio')
    canna(m,y,-15.4,-10.6,.64); m.cil((0,y,-11.2),1.0,1.0,'acciaio',n=8); spegnifiamma(m,y,-14.8,.92,1.8)
    caricatore_polimero(m,4.3,-1.5,5,.95,.9,1.75,1,3.0,'polimero'); m.info['mira']=olografico(m,2.66,-2.0)
    m.b((0,-.9,-7.6),(.95,2.6,1.1),'polimero',(8,0,0)); fiamma(m,y,-16.7,3.8); mano_destra(m,-14,1.15,1.9); mano_sinistra(m,.35,-8.4,1.5)
@arma('drago','lunga')
def _(m):
    base_ar(m,'polimero_sabbia','polimero','zigrino',car=False); y=1.5; caricatore_dritto(m,-3.5,-.7,4.6,.98,2.0,4,'polimero_sabbia',3)
    astina_scanalata(m,1.5,-15.0,-5.0,1.95,2.0,'polimero_sabbia',7); m.slitta(0,2.5,-14.8,-5.1,.95,'polimero_sabbia'); canna(m,y,-20.0,-15,.72); freno(m,y,-19.4,1.15,2.3)
    m.info['mira']=cannocchiale(m,2.42,-1.2,7.6,1.05,campana=1.55)-.0; m.info['zoom']=1
    # calcio di precisione
    m.bb((-.55,.9,2.7),(.55,1.9,6.0),'polimero_sabbia'); m.bb((-.6,-1.9,5.4),(.6,2.1,9.4),'polimero_sabbia'); m.b((0,-.1,4.8),(1.0,.9,4.2),'polimero_sabbia',(28,0,0)); m.bb((-.5,2.05,4.6),(.5,2.55,8.4),'polimero'); m.bb((-.66,-2.1,9.4),(.66,2.3,9.95),'gomma'); m.vite(.6,1.2,7.6,.5); m.cil((0,-.4,7.6),.9,1.5,'acciaio_nero','x',8)
    # bipiede chiuso
    m.bb((-.5,.15,-14.6),(.5,.55,-13.4),'acciaio_nero'); [m.b((s*.55,.1,-11.4),(.32,.32,4.6),'acciaio_nero',(2,0,0)) for s in(1,-1)]; [m.b((s*.55,.02,-8.9),(.42,.42,.6),'gomma') for s in(1,-1)]
    fiamma(m,y,-21.8,4.4); mano_destra(m,-20,1.12,1.8); mano_sinistra(m,.5,-7.0,1.95)
@arma('spettro','lunga')
def _(m):
    base_ar(m,'polimero_grigio','polimero'); y=1.5; astina_scanalata(m,1.5,-10.4,-5.0,1.8,1.85,'polimero_grigio',4); m.slitta(0,2.42,-10.2,-5.1,.95,'polimero_grigio')
    silenziatore(m,y,-10.4,1.6,7.4); calcio_telescopico(m,1.4,2.7,6.2); m.info['mira']=olografico(m,2.42,-1.0)
    m.bb((-1.35,1.0,-9.6),(-.9,1.8,-7.4),'polimero'); m.cil((-1.12,1.4,-9.7),.55,.3,'acciaio',n=8); m.cil((-1.12,1.4,-9.87),.42,.03,'lente_rossa',n=8)
    m.b((0,-.5,-8.8),(.85,2.0,1.0),'polimero',(-14,0,0)); fiamma(m,y,-17.9,1.6); mano_destra(m,-20,1.12,1.8); mano_sinistra(m,.58,-7.2,1.8)
@arma('veterano','lunga')
def _(m):
    y=1.55; z0=-20.5
    with m.tr((-38,0,0)): m.b((0,-1.6,.3),(1.2,3.6,1.9),'legno'); m.b((0,-3.2,.4),(1.15,.8,1.7),'legno',(20,0,0))
    m.bb((-.72,.0,-5.2),(.72,1.35,3.4),'legno'); m.b((0,.65,4.0),(1.3,1.6,2.0),'legno',(-14,0,0)); calcio_legno(m,.75,3.8,9.4,'legno',1.9,'acciaio')
    m.bb((-.62,1.3,-4.6),(.62,2.1,2.6),'acciaio'); m.b((0,2.05,-.8),(.8,.3,6.6),'acciaio'); guardia(m,-3.0,-.7,0,1.5,.5,'acciaio'); grilletto(m,-1.6)
    with m.osso('carrello',(0,1.8,0)): m.b((.45,1.95,-1.4),(.5,.4,2.6),'acciaio_chiaro'); m.b((.95,1.85,-2.4),(.55,.32,.5),'acciaio_chiaro')
    m.info['corsa']=1.6
    m.bb((-.82,.05,-14.0),(.82,1.4,-5.0),'legno'); [m.b((s*.83,.75,-9.4),(.1,.35,7.4),'legno_scuro') for s in(1,-1)]; m.bb((-.55,1.4,-13.6),(.55,2.2,-5.2),'legno'); m.bb((-.88,.0,-14.4),(.88,2.1,-13.9),'acciaio'); m.bb((-.86,.02,-9.9),(.86,2.1,-9.5),'acciaio')
    canna(m,y,z0,-14,.64); m.cil((0,.85,-16.4),.5,4.6,'acciaio',n=8); m.bb((-.35,.7,-18.6),(.35,1.9,-17.9),'acciaio'); mirino_ant(m,1.85,2.95,-19.4,'acciaio'); m.bb((-.4,1.2,-19.9),(.4,1.9,-18.9),'acciaio')
    m.bb((-.42,2.1,1.3),(.42,2.5,2.2),'acciaio'); mirino_post(m,2.4,2.95,1.8,'acciaio',aperto=False); m.info['mira']=2.95; m.cil((.6,2.6,1.8),.6,.35,'acciaio','x',8); m.cil((-.6,2.6,1.8),.6,.35,'acciaio','x',8)
    caricatore_dritto(m,-3.7,.1,3.0,.95,2.2,3,'acciaio',2,'acciaio'); [m.vite(.72,.4,zz,.34,'acciaio') for zz in(-4.6,2.6)]
    fiamma(m,y,z0-.1,4.6); mano_destra(m,-30,1.2,1.9); mano_sinistra(m,.05,-8.6,1.7)
# ------------------------------------------------------------------ PRECISIONE
def otturatore(m,y,z,x=.6):
    m.pivot['carrello']=(0,y,z); m.info['corsa']=3.0; m.info['girevole']=True
    with m.osso('carrello'): m.cil((0,y,z+1.0),.72,3.4,'acciaio_chiaro',n=8); m.cil((0,y,z+2.9),.85,.7,'acciaio_nero',n=8); m.b((x+.5,y-.35,z+1.6),(1.5,.3,.3),'acciaio_chiaro',(0,0,-28)); m.b((x+1.25,y-.78,z+1.6),(.62,.62,.62),'acciaio_nero',(0,0,45)); m.b((x+1.25,y-.78,z+1.6),(.62,.62,.62),'acciaio_nero',(45,0,0))
@arma('aquila','lunga')
def _(m):
    y=1.6; z0=-22.5
    with m.tr((-36,0,0)): m.b((0,-1.7,.2),(1.2,3.8,1.9),'legno_scuro'); m.b((0,-1.9,.2),(1.28,1.9,1.4),'legno_zigrino'); m.b((0,-3.6,.35),(1.15,.8,1.7),'legno_scuro',(20,0,0))
    m.bb((-.75,-.05,-6.0),(.75,1.3,3.2),'legno_scuro'); m.b((0,.6,3.8),(1.3,1.6,2.0),'legno_scuro',(-14,0,0)); calcio_legno(m,.75,3.6,9.8,'legno_scuro',1.7,poggia=True); None
    m.bb((-.8,-.02,-12.5),(.8,1.15,-5.8),'legno_scuro'); m.b((0,.5,-12.9),(1.4,1.0,1.4),'legno_scuro',(14,0,0)); [m.b((s*.8,.5,-9.6),(.08,.6,4.2),'legno_zigrino') for s in(1,-1)]
    m.bb((-.6,1.2,-5.6),(.6,2.0,2.4),'acciaio'); m.cil((0,y,-1.6),1.25,8.0,'acciaio',n=8); m.cil((0,y,-6.6),1.15,2.4,'acciaio',n=12); canna(m,y,z0,-7.5,.72); m.cil((0,y,z0+.5),.86,1.0,'acciaio',n=12)
    otturatore(m,y+.05,1.6); guardia(m,-3.0,-.7,0,1.5,.5,'acciaio'); grilletto(m,-1.6,mat='ottone'); caricatore_dritto(m,-3.9,.1,1.5,.95,2.4,0,'acciaio',0,'acciaio')
    m.info['mira']=cannocchiale(m,2.15,-1.8,10.5); m.info['zoom']=2; m.vite(.75,.3,-5.2,.3); m.b((0,-.2,-12.0),(.2,.5,.6),'acciaio')
    fiamma(m,y,z0-.1,4.8); mano_destra(m,-32,1.2,1.9); mano_sinistra(m,-.02,-9.0,1.6)
@arma('artico','lunga')
def _(m):
    y=1.6; z0=-23; impugnatura(m,4.0,1.15,1.9,-14,'polimero','zigrino')
    m.bb((-.8,-.1,-9.5),(.8,1.35,4.2),'polimero_verde'); m.bb((-.65,-.6,-9.2),(.65,-.05,-4.8),'polimero_verde'); m.bb((-.62,.35,-14.6),(.62,1.3,-9.4),'polimero_verde'); [m.b((s*.81,.7,-7.0-i*1.1),(.03,.5,.7),'nero',(20,0,0),facce=['east' if s>0 else 'west'],bordo=False) for i in range(6) for s in(1,-1)]
    m.bb((-.68,.2,4.0),(.68,1.6,6.0),'polimero_verde'); m.bb((-.72,-2.9,8.6),(.72,1.9,11.4),'polimero_verde'); m.bb((-.7,.9,5.8),(.7,1.9,8.8),'polimero_verde'); m.b((0,-1.6,7.3),(1.2,1.0,4.0),'polimero_verde',(-14,0,0)); m.b((0,-.3,5.2),(1.2,2.4,1.0),'polimero_verde',(-20,0,0)); m.bb((-.6,1.9,6.0),(.6,2.5,9.8),'polimero'); m.bb((-.78,-3.1,11.4),(.78,2.1,12.1),'gomma'); [m.vite(.72,yy,10.2,.4) for yy in(1.2,-2.2)]; m.cil((0,.7,5.0),.7,1.42,'acciaio','x',8)
    m.cil((0,y+.05,-1.6),1.35,8.6,'acciaio_nero',n=12); canna(m,y,z0,-5.8,.88,'acciaio_nero'); [m.b((0,y,-14),(.95,.16,12),'acciaio',(0,0,a)) for a in(0,60,120)]; freno(m,y,z0+.2,1.35,2.6)
    otturatore(m,y+.05,1.9,.62); guardia(m,-3.1,-.7,-.05,1.55,.5,'polimero_verde'); grilletto(m,-1.6); caricatore_dritto(m,-4.0,-.3,3.0,.98,2.6,0,'acciaio_nero',2)
    m.slitta(0,2.2,-5.2,2.0,1.0); m.info['mira']=cannocchiale(m,2.55,-1.9,11.5,1.25,campana=2.0); m.info['zoom']=2
    m.bb((-.55,.0,-14.4),(.55,.4,-13.2),'acciaio_nero')
    for s in(1,-1): m.b((s*.72,-.05,-11.2),(.36,.36,5.0),'acciaio_nero',(1,0,0)); m.b((s*.72,-.08,-8.6),(.46,.46,.6),'gomma')
    fiamma(m,y,z0-2.6,5); mano_destra(m,-14,1.15,1.9); mano_sinistra(m,-.6,-6.4,1.4)
@arma('tuono','lunga')
def _(m):
    y=1.7; z0=-25; impugnatura(m,4.1,1.2,2.0,-16,'polimero','zigrino')
    m.bb((-.95,-.1,-6.8),(.95,1.2,4.8),'polimero_sabbia'); m.bb((-.85,1.1,-9.0),(.85,2.5,4.6),'acciaio_nero'); [m.b((s*.72,2.42,-2.2),(.42,.42,13.4),'acciaio_nero',(0,0,45)) for s in(1,-1)]
    m.bb((-.78,.6,-14.0),(.78,2.4,-8.9),'polimero_sabbia'); [m.b((s*.79,1.5,-9.8-i*1.15),(.03,.7,.7),'nero',facce=['east' if s>0 else 'west'],bordo=False) for i in range(4) for s in(1,-1)]
    canna(m,y,z0,-13.8,1.05,'acciaio_nero'); [m.b((0,y,-19),(1.12,.2,9.4),'acciaio',(0,0,a)) for a in(0,45,90,135)]
    # freno a freccia
    m.b((0,y,z0-1.3),(1.6,1.3,2.8),'acciaio'); [m.b((s*1.0,y,z0-.7-i*1.2),(.9,1.25,.35),'acciaio',(0,s*-35,0)) for i in range(2) for s in(1,-1)]; [m.b((s*.806,y,z0-1.3-i*1.1),(.02,.8,.45),'nero',facce=['east' if s>0 else 'west'],bordo=False) for i in range(2) for s in(1,-1)]; bocca(m,y,z0-2.72,.75)
    with m.osso('carrello',(0,1.8,0)): m.b((.87,1.85,-1.8),(.1,.85,3.0),'acciaio_chiaro'); m.b((1.25,1.6,-.2),(.8,.34,.45),'acciaio_chiaro')
    m.info['corsa']=2.4
    m.bb((-.7,.2,4.6),(.7,2.3,8.4),'acciaio_nero'); m.bb((-.72,-2.4,8.2),(.72,2.4,10.6),'polimero_sabbia'); m.bb((-.85,-2.7,10.6),(.85,2.6,11.5),'gomma'); m.bb((-.65,2.3,5.0),(.65,2.9,9.4),'polimero_sabbia'); m.b((0,-2.7,8.8),(.6,1.2,.8),'polimero')
    guardia(m,-3.2,-.7,-.05,1.65,.6,'polimero_sabbia'); grilletto(m,-1.7); caricatore_dritto(m,-4.9,-.05,3.8,1.25,3.1,3,'acciaio',3); [m.vite(.95,.6,zz,.42) for zz in(-6.2,-.4,2.0,4.2)]
    m.slitta(0,2.6,-8.4,3.0,1.0); m.info['mira']=cannocchiale(m,2.95,-2.4,12.5,1.3,campana=2.15); m.info['zoom']=2
    # bipiede aperto
    m.bb((-.7,.1,-13.6),(.7,.7,-12.4),'acciaio_nero')
    for s in(1,-1): m.b((s*1.9,-2.6,-13.4),(.4,6.2,.4),'acciaio_nero',(8,0,s*24)); m.b((s*3.1,-5.4,-13.8),(.8,.35,.9),'gomma')
    m.bb((-.18,2.6,-7.4),(.18,3.6,-7.0),'acciaio_nero') if False else None
    m.b((0,-.2,-8.6),(.7,.9,1.0),'polimero'); fiamma(m,y,z0-2.8,7); mano_destra(m,-16,1.2,2.0); mano_sinistra(m,.55,-10.8,1.55)
@arma('cacciatore','lunga')
def _(m):
    y=1.75; z0=-19.5
    m.bb((-.58,-.1,-4.6),(.58,2.0,2.4),'ottone'); m.b((0,1.0,2.7),(1.1,1.9,1.2),'ottone',(-12,0,0)); m.b((0,-.35,1.8),(1.15,1.2,3.4),'legno',(-32,0,0)); calcio_legno(m,.35,3.0,9.6,'legno',2.0,'ottone')
    m.b((.59,1.2,-1.0),(.04,.7,2.0),'acciaio_nero'); [m.vite(.58,yy,zz,.3,'acciaio') for yy,zz in((.3,-3.8),(.4,1.4),(1.6,1.6))]; m.b((-.59,.8,-1.0),(.03,1.0,3.2),'bronzo')
    with m.osso('leva',(0,.0,-2.6)):
        nastro(m,[(.05,-2.85),(-1.0,-2.95),(-1.5,-2.5),(-1.6,-1.6),(-1.55,-.8),(-1.9,.0),(-2.7,.6),(-4.0,1.3),(-4.75,2.2),(-4.6,3.1),(-3.6,3.35),(-2.4,2.6),(-1.6,1.7),(-1.3,.9),(-1.5,.1)],[.3]*15,.42,'acciaio')
    grilletto(m,-1.6,.0); canna(m,y,z0,-4.6,.75,'acciaio_nero'); m.cil((0,y-.85,-11.8),.62,14.6,'acciaio_nero',n=8); m.cil((0,y-.85,-19.2),.7,.3,'ottone',n=8)
    m.bb((-.72,.35,-12.0),(.72,1.75,-4.5),'legno'); m.bb((-.78,.3,-12.4),(.78,1.9,-11.9),'ottone'); [m.b((0,y-.4,zz),(.9,1.5,.35),'acciaio') for zz in(-15.0,-18.4)]
    mirino_ant(m,2.1,2.75,-18.9,alette=False,punto='ottone'); mirino_post(m,2.05,2.75,-5.6,w=.9); m.info['mira']=2.75
    with m.osso('cane',(0,1.7,2.4)): m.b((0,2.2,2.7),(.34,1.1,.36),'acciaio',(-34,0,0)); m.b((0,2.6,3.1),(.38,.2,.55),'acciaio',(-24,0,0))
    with m.tr((0,0,0)): m.cil((.7,.2,0),.7,.1,'acciaio','x',8)
    fiamma(m,y,z0-.1,4.4); mano_destra(m,-34,1.15,1.8); mano_sinistra(m,.33,-8.4,1.45)
# ------------------------------------------------------------------ FUCILI A POMPA
@arma('rinoceronte','lunga')
def _(m):
    y=1.75; z0=-17.5; impugnatura(m,3.9,1.15,1.9,-22,'legno','legno_zigrino',base=False)
    m.bb((-.68,-.05,-5.0),(.68,2.15,3.2),'acciaio'); [m.b((s*.5,2.1,-.9),(.45,.45,8.0),'acciaio',(0,0,45)) for s in(1,-1)]; m.b((.69,1.5,-1.9),(.05,.75,2.6),'acciaio_chiaro'); m.b((0,-.08,-3.9),(.8,.1,2.2),'nero')
    guardia(m,-2.9,-.6,0,1.5,.55,'acciaio'); grilletto(m,-1.5); [m.vite(.68,.4,zz,.34) for zz in(-.6,2.4)]; m.cil((0,.1,-2.6),.36,.9,'rosso','x',8) if False else m.b((.3,-.2,-.35),(.5,.22,.22),'rosso')
    canna(m,y,z0,-5,1.02,'acciaio_nero',foro=.74); m.cil((0,.55,-10.6),1.0,11.2,'acciaio_nero',n=12); m.cil((0,.55,-16.3),1.08,.5,'acciaio',n=12); m.b((0,1.2,-15.4),(1.15,1.9,.55),'acciaio')
    m.b((0,y+.56,-11),(.4,.14,12.6),'acciaio_nero'); [m.b((0,y+.45,-6+i*-1.6),(.22,.2,.3),'acciaio_nero') for i in range(7)]; m.cil((0,y+.75,z0+.4),.24,.24,'ottone',n=8); m.info['mira']=2.58
    m.pivot['pompa']=(0,.5,-9.5)
    with m.osso('pompa'):
        m.bb((-.85,-.2,-12.0),(.85,1.15,-7.2),'legno'); m.bb((-.7,-.38,-11.9),(.7,1.25,-7.3),'legno'); [m.b((s*.86,.45,-11.5+i*.55),(.06,1.1,.26),'legno_scuro') for i in range(8) for s in(1,-1)]; [m.b((s*.5,.6,-5.8),(.1,.3,3.0),'acciaio') for s in(1,-1)]
    m.info['pompa']=2.6
    m.b((0,.6,3.8),(1.3,1.9,1.8),'legno',(-10,0,0)); calcio_legno(m,.9,3.6,9.4,'legno',1.9)
    for i in range(5): m.cil((.95,1.0,-.2+i*.72),.6,2.0,'rosso','y',8); m.cil((.95,-.05,-.2+i*.72),.64,.35,'ottone','y',8)
    m.b((.72,.8,1.2),(.1,1.0,3.9),'polimero'); fiamma(m,y,z0-.1,6.2); mano_destra(m,-22,1.15,1.9); mano_sinistra(m,-.35,-9.6,1.7); m.genitore['mano_s']='pompa'
@arma('doppietta','lunga')
def _(m):
    y=1.5; z0=-16.5
    m.b((0,-.5,1.4),(1.15,1.5,4.4),'legno',(-34,0,0)); m.b((0,-.6,1.3),(1.22,1.1,2.4),'legno_zigrino',(-34,0,0)); calcio_legno(m,.1,2.8,9.8,'legno',1.6)
    m.bb((-.95,-.05,-3.4),(.95,1.4,1.6),'acciaio_chiaro'); m.b((0,1.35,1.2),(1.2,.6,1.4),'acciaio_chiaro',(-20,0,0)); [m.b((s*.96,.65,-.9),(.03,.9,3.6),'acciaio_medio') for s in(1,-1)]; [m.vite(.95,.65,zz,.4,'ottone') for zz in(-2.8,.9)]
    m.b((0,1.62,.6),(.35,.25,1.5),'acciaio'); [m.b((s*.45,1.75,1.3),(.3,.9,.34),'acciaio',(-36,0,0)) for s in(1,-1)]
    guardia(m,-2.6,-.0,0,1.5,.5,'acciaio'); grilletto(m,-1.3); m.b((0,-.5,-.7),(.24,.8,.22),'acciaio',(-10,0,0))
    m.pivot['canne']=(0,.3,-3.3)
    with m.osso('canne'):
        for s in(1,-1): m.cil((s*.52,y,(z0-3.4)/2),1.04,-z0-3.4,'acciaio_nero',n=12); bocca(m,y,z0-.01,.74,s*.52); m.cil((s*.52,y,-3.38),.8,.05,'ottone',n=8)
        m.b((0,y+.46,(z0-3.4)/2),(.45,.2,-z0-3.4),'acciaio_nero'); m.b((0,y-.4,(z0-3.4)/2),(.45,.3,-z0-3.4),'acciaio_nero'); m.cil((0,y+.68,z0+.3),.22,.22,'ottone',n=8)
        m.bb((-.95,.25,-10.2),(.95,1.3,-3.5),'legno'); m.b((0,.45,-10.4),(1.6,.8,1.2),'legno',(16,0,0)); [m.b((s*.96,.75,-6.8),(.06,.6,4.0),'legno_zigrino') for s in(1,-1)]
    m.info['mira']=2.2; m.info['canne']=True
    fiamma(m,y,z0-.1,7); mano_destra(m,-34,1.15,1.6); mano_sinistra(m,.2,-7.2,1.9); m.genitore['mano_s']='canne'
@arma('bufalo','lunga')
def _(m):
    base_ar(m,'acciaio_nero','polimero',car=False); y=1.45
    with m.osso('caricatore',(0,-1,-3.6)):
        m.bb((-.62,-1.2,-4.9),(.62,.2,-2.5),'polimero'); m.cil((0,-3.0,-3.7),4.6,2.0,'polimero','x',12); m.cil((0,-3.0,-3.7),3.6,2.2,'polimero_grigio','x',12); m.cil((0,-3.0,-3.7),1.0,2.4,'acciaio','x',12); [m.b((s*1.12,-3.0+1.35*math.sin(a*D),-3.7+1.35*math.cos(a*D)),(.05,.5,.5),'rosso',(a,0,0)) for a in range(0,360,45) for s in(1,-1)]
    astina_scanalata(m,1.45,-12.6,-5,2.05,2.1,'polimero',5); m.slitta(0,2.48,-12.4,-5.1,1.0,'polimero'); canna(m,y,-17.0,-12.6,1.05,'acciaio_nero',foro=.74); m.cil((0,.75,-13.4),.7,1.6,'acciaio',n=8)
    m.cil((0,y,-17.2),1.35,1.3,'acciaio_nero',n=8); [m.b((0,y,-17.95),(1.3,.3,.4),'acciaio_nero',(0,0,a)) for a in(0,45,90,135)]; bocca(m,y,-18.16,.8)
    m.bb((-.56,.4,2.6),(.56,1.8,9.6),'polimero'); m.b((0,-.9,6.4),(1.0,1.0,7.2),'polimero',(17,0,0)); m.bb((-.62,-2.8,9.4),(.62,2.0,10.2),'gomma'); m.info['mira']=olografico(m,2.42,-1.0); m.b((0,-.5,-10.6),(.9,2.2,1.05),'polimero',(-8,0,0))
    fiamma(m,y,-18.3,6); mano_destra(m,-20,1.12,1.8); mano_sinistra(m,.4,-8.6,2.0)
# ------------------------------------------------------------------ PESANTI
@arma('martello_mg','lunga')
def _(m):
    y=1.7; z0=-20; impugnatura(m,3.9,1.2,1.9,-16,'polimero')
    m.bb((-.9,-.1,-6.0),(.9,1.6,4.6),'acciaio_nero'); m.bb((-.82,1.55,-5.6),(.82,2.5,2.4),'acciaio'); m.b((0,2.5,-1.6),(1.3,.25,7.2),'acciaio'); m.slitta(0,2.6,-4.8,1.6,1.0); [m.vite(.9,yy,zz,.3) for yy,zz in((.4,-5.4),(1.2,-5.4),(.4,4.0),(1.2,4.0),(.3,1.0))]
    m.b((.92,1.0,-1.0),(.06,.5,4.4),'acciaio'); m.b((1.25,1.1,-2.2),(.6,.36,.5),'acciaio_chiaro'); guardia(m,-3.1,-.7,-.05,1.6,.55,'acciaio_nero'); grilletto(m,-1.6)
    # cassetta e nastro
    with m.osso('caricatore',(0,-1,-3.4)):
        m.bb((-1.5,-3.9,-5.2),(1.2,-.15,-1.6),'polimero_verde'); m.bb((-1.6,-.55,-5.3),(1.3,-.2,-1.5),'polimero_verde'); [m.b((-.15,-2.2,-5.22 if s<0 else -1.58),(1.8,2.4,.06),'polimero_verde') for s in(1,-1)]
        for i in range(7):
            a=i/6; xx=-1.35-.45*math.sin(a*math.pi); yy=.05+a*1.95; m.cil((xx,yy,-3.3),.42,1.9,'ottone','z',8); m.cil((xx,yy,-4.45),.28,.5,'rame','z',8); m.b((xx,yy,-3.1),(.5,.46,.3),'acciaio_nero')
        for i in range(2): m.cil((-1.1+i*.45,2.1,-3.3),.42,1.9,'ottone','z',8)
    m.bb((-.75,.4,-11.2),(.75,1.3,-5.8),'polimero'); zigrinature(m,.75,.85,.6,-10.6,8,.55)
    m.cil((0,y,-9.0),1.35,6.2,'acciaio_nero',n=12); [m.b((0,y,-9),(1.38,.3,.45),'nero',(0,0,a)) for a in()]
    canna(m,y,z0,-11.8,.85,'acciaio'); [m.cil((0,y,-12.4-i*.55),1.15,.2,'acciaio_nero',n=8) for i in range(6)]; m.cil((0,.75,-13.4),.6,5.4,'acciaio',n=8); m.bb((-.4,.6,-16.4),(.4,2.2,-15.6),'acciaio'); spegnifiamma(m,y,z0+.4,1.15,2.2)
    mirino_ant(m,2.2,3.45,-16.0,'acciaio'); mirino_post(m,2.9,3.45,1.0,w=1.0); m.info['mira']=3.45
    m.b((.0,3.7,-7.4),(.6,.6,3.2),'polimero') if False else m.b((1.0,3.0,-7.2),(.6,.6,3.4),'polimero'); m.b((.6,2.55,-6.2),(.4,1.0,.4),'acciaio',(0,0,-35))
    m.bb((-.72,.1,4.5),(.72,1.9,6.6),'polimero'); m.bb((-.72,-2.3,6.4),(.72,2.0,10.8),'polimero'); m.b((0,-1.4,5.6),(1.2,1.0,3.4),'polimero',(30,0,0)); m.bb((-.78,-2.5,10.8),(.78,2.2,11.4),'gomma'); m.b((.73,-.2,8.8),(.04,1.6,2.4),'polimero_grigio')
    m.bb((-.7,-.1,-16.9),(.7,.6,-16.2),'acciaio_nero')
    for s in(1,-1): m.b((s*.8,-.1,-13.6),(.36,.36,5.8),'acciaio_nero',(2,0,0)); m.b((s*.8,-.2,-10.6),(.6,.4,.6),'gomma')
    fiamma(m,y,-22,5); mano_destra(m,-16,1.2,1.9); mano_sinistra(m,.38,-8.6,1.6)
@arma('tempesta','pesante')
def _(m):
    # origine = maniglia posteriore; canne sotto
    y=-3.2
    impugnatura(m,3.4,1.2,1.9,6,'polimero'); m.bb((-.8,-.1,-2.8),(.8,.9,2.2),'acciaio_nero'); m.b((0,-3.6,.6),(1.6,.9,2.4),'acciaio_nero'); grilletto(m,-1.5)
    m.cil((0,y-.2,-6.4),4.6,6.4,'acciaio_nero',n=12); m.cil((0,y-.2,-9.8),5.0,.7,'acciaio',n=12); m.cil((0,y-.2,-3.4),3.8,.6,'acciaio',n=12); m.bb((-1.1,-1.4,-9.0),(1.1,.9,-2.4),'acciaio_nero'); m.bb((-.7,.8,-8.6),(.7,1.4,-1.0),'polimero')
    m.b((2.3,y,-6.0),(1.4,2.4,4.2),'polimero_verde'); m.b((-2.5,y-.6,-6.2),(1.8,2.8,3.4),'polimero_verde'); [m.b((-2.5,y-.6,-7.92),(1.2,1.6,.06),'acciaio') for _ in(0,)]
    for i in range(9): m.b((-1.9+.02*i,-1.6+.30*i-.018*i*i*3,-5.6),(.5,.34,2.3),'ottone',(0,0,30*i/8))
    m.pivot['canne_rot']=(0,y-.2,-14)
    with m.osso('canne_rot'):
        yc=y-.2; m.cil((0,yc,-16.0),.9,12.6,'acciaio_nero',n=8)
        for a in range(0,360,60):
            x=1.35*math.sin(a*D); yy=yc+1.35*math.cos(a*D); m.cil((x,yy,-16.4),.82,13.2,'acciaio',n=8); bocca(m,yy,-23.01,.5,x)
        for zz,d in((-11.2,4.2),(-16.0,4.0),(-21.6,4.2)): m.cil((0,yc,zz),d,.6,'acciaio_nero',n=12)
        for a in range(0,360,60): m.b((1.35*math.sin((a+30)*D)*1.25,yc+1.35*math.cos((a+30)*D)*1.25,-21.6),(.4,.4,.8),'acciaio_chiaro',(0,0,-a-30))
    m.info.update(mira=2.6,rotante=True)
    # maniglia anteriore
    m.b((0,1.9,-7.2),(.5,1.2,.5),'acciaio'); m.b((0,1.9,-3.4),(.5,1.2,.5),'acciaio'); m.cil((0,2.5,-5.3),.85,4.6,'gomma',n=8)
    fiamma(m,y+1.1,-23.2,6); mano_destra(m,6,1.2,1.9)
    with m.osso('mano_s',(0,2.5,-5.3)):
        m.b((0,3.1,-5.3),(1.5,.7,3.4),'guanto'); [m.b((.75,2.5,-6.6+i*.87),(.7,1.4,.78),'guanto') for i in range(4)]; m.b((-.75,2.5,-5.5),(.7,1.3,2.6),'guanto'); avambraccio(m,(-.9,2.6,-4.6),(44,-56),17)
