from armi import *
def mano_m(m,w=1.0,p=1.3,y=0,braccio=(62,18),oss='mano_d',lato=1):
    """pugno attorno a un manico verticale (asse Y), nocche verso -z"""
    with m.osso(oss,(0,y,0)):
        m.b((lato*(w/2+.4),y,.15),(.8,3.4,2.0),'guanto'); m.b((0,y,p/2+.4),(w+1.3,3.3,.8),'guanto')
        for i in range(4):
            yy=y+1.3-i*.87; m.b((0,yy,-p/2-.4),(w+1.3,.8,.78),'guanto'); m.b((-lato*(w/2+.4),yy,-.1),(.72,.78,1.4),'guanto'); m.b((lato*(w/2+.72),yy,-p/2-.2),(.36,.62,.7),'guanto_nocca')
        m.b((-lato*(w/2+.45),y+1.25,.2),(.8,.8,2.0),'guanto',(18,0,0))
        avambraccio(m,(lato*(w/2+.2),y-.9,1.5),braccio)
def manico(m,y0,y1,w,p,mat): 
    m.bb((-w/2,y0,-p/2+.12),(w/2,y1,p/2-.12),mat); m.bb((-w/2+.12,y0,-p/2),(w/2-.12,y1,p/2),mat)
@arma('coltello','mischia')
def _(m):
    manico(m,-2.3,2.0,.85,1.25,'polimero'); [m.b((0,-1.7+i*.62,0),(.95,.26,1.32),'gomma') for i in range(6)]; m.b((0,-2.5,.0),(.95,.5,1.4),'acciaio_nero'); m.b((0,2.15,0),(.75,.36,2.5),'acciaio_nero'); m.cil((0,2.15,.95),.6,.4,'acciaio_nero','x',8)
    nastro(m,[(2.3,0),(3.0,0),(5.5,0),(7.2,.02),(8.2,.16),(9.0,.36),(9.6,.6)],[1.25,1.35,1.35,1.3,1.0,.55,.12],.26,'lama_scura',-1,lf=.4)
    m.b((0,5.2,.36),(.30,3.8,.16),'acciaio_nero'); [m.b((0,3.0+i*.36,.72),(.2,.18,.2),'lama_scura',(45,0,0)) for i in range(7)]; m.info['punta']=9.6; mano_m(m,.85,1.25)
@arma('artiglio','mischia')
def _(m):
    m.b((0,-.2,0),(.75,3.6,1.15),'polimero'); m.b((0,1.6,-.1),(.8,1.0,1.4),'polimero',(8,0,0)); [m.b((s*.4,-1.2+i*1.1,0),(.06,.34,.34),'ottone') for i in range(3) for s in(1,-1)]
    m.tubo((0,-2.9,.1),2.0,.5,.34,'acciaio_nero','x',12)
    pt=[];la=[]
    for i in range(11):
        a=(-8+i*11.5)*D; r=5.4; pt.append((2.0+r*math.sin(a)+.7,-5.4+r*math.cos(a)+.05)); la.append(1.5*(1-(i/10)**1.7)+.1)
    nastro(m,pt,la,.24,'lama',1,lf=.36); m.info['punta']=6.5; mano_m(m,.75,1.15)
@arma('machete','mischia')
def _(m):
    manico(m,-2.4,2.2,.9,1.4,'legno'); [m.vite(.45,yy,0,.36,'ottone') for yy in(-1.6,0,1.5)]; m.b((0,-2.5,-.35),(.92,.7,1.6),'legno',(22,0,0)); m.b((0,2.3,0),(.8,.3,1.7),'acciaio_nero')
    nastro(m,[(2.4,.05),(4,.02),(7,-.05),(10,-.2),(12.5,-.38),(14,-.42),(15,-.2),(15.7,.25)],[1.35,1.6,1.9,2.3,2.7,2.6,1.9,.5],.2,'lama',-1,lf=.36); m.b((0,14.0,.55),(.26,.3,.3),'nero'); m.info['punta']=15.7; mano_m(m,.9,1.4)
@arma('katana','mischia')
def _(m):
    manico(m,-5.0,2.6,.72,1.05,'seta'); m.b((0,-5.2,0),(.86,.5,1.2),'ottone'); m.b((.38,-1.4,0),(.12,1.1,.35),'ottone'); m.b((-.38,.6,0),(.12,1.1,.35),'ottone'); m.b((0,2.75,0),(.84,.4,1.18),'ottone')
    m.cil((0,3.1,0),2.7,.26,'acciaio_nero','y',12); m.tubo((0,3.1,0),2.76,.32,.16,'ottone','y',12); m.b((0,3.45,0),(.42,.55,1.02),'ottone')
    pt=[];la=[]
    for i in range(15): t=i/14; pt.append((3.6+t*18.5,1.6*t**1.9)); la.append(.98-.22*t if i<13 else (.55 if i==13 else .08))
    nastro(m,pt,la,.22,'lama',-1,lf=.34); m.info['punta']=22; m.info['presa']=-3.4; mano_m(m,.72,1.05); mano_m(m,.72,1.05,-3.55,(50,-34),'mano_s',-1)
@arma('templare','mischia')
def _(m):
    manico(m,-4.4,2.4,.78,.95,'cuoio'); [m.b((0,yy,0),(.88,.22,1.05),'ottone') for yy in(-4.2,-1.2,2.2)]; m.cil((0,-5.3,0),1.9,.75,'ottone','x',12); m.cil((0,-5.3,0),1.1,.9,'rosso','x',8)
    m.b((0,2.8,0),(.95,.7,7.4),'ottone'); [m.b((0,2.95,s*3.8),(1.05,1.0,.9),'ottone',(s*18,0,0)) for s in(1,-1)]; m.b((0,3.1,0),(1.05,1.1,1.8),'ottone')
    nastro(m,[(3.2,0),(8,0),(13,0),(17,0),(19,0),(20.2,0),(21.2,0)],[1.95,1.85,1.65,1.45,1.15,.65,.08],.24,'lama',2,lf=.34); m.b((0,9.5,0),(.27,12,.4),'acciaio_medio',bordo=False); m.info['punta']=21; mano_m(m,.78,.95); mano_m(m,.78,.95,-3.4,(50,-34),'mano_s',-1)
def testa_ascia(m,y,ver=-1,rag=3.6,ap=52,z0=1.0,sp=.3,mat='lama_scura'):
    """lunetta con filo curvo"""
    ze=lambda a:z0+rag*math.cos(a*D)-rag*.12
    pt=[(y+rag*math.sin(a*D),ver*(ze(a)-.45)) for a in np.linspace(-ap,ap,9)]; nastro(m,pt,[.9]*9,sp,mat,ver,lf=.45)
    n=16; zf=z0+rag*.88-.35
    for i in range(n):
        t=(i+.5)/n; z=z0*.4+t*(zf-z0*.4); fl=1.5+(2*rag*math.sin(ap*D)-1.7)*t**2.6; u=(z-z0+rag*.12)/rag
        h=min(fl,2*rag*math.sqrt(max(.01,1-min(u,.999)**2))-.2); m.b((0,y,ver*z),(sp+.10*(1-t),h,(zf-z0*.4)/n+.02),mat,bordo=False)
@arma('ascia','mischia')
def _(m):
    manico(m,-6.5,12.5,.8,1.1,'legno_scuro'); [m.b((0,-2.4+i*.55,0),(.94,.5,1.22),'cuoio',(8,0,0)) for i in range(9)]; m.b((0,-6.6,0),(.95,.6,1.3),'acciaio'); m.b((0,10.4,0),(1.15,2.6,1.6),'acciaio_nero'); m.b((0,12.8,0),(.7,1.4,.7),'acciaio_nero'); m.b((0,13.6,0),(.4,.9,.4),'acciaio')
    testa_ascia(m,10.4,-1,4.0,55,.8); testa_ascia(m,10.4,1,2.6,48,.8); [m.vite(.58,10.4+s*.8,0,.35,'ottone') for s in(1,-1)]; m.info['punta']=11; mano_m(m,.85,1.15); mano_m(m,.8,1.1,-4.6,(50,-34),'mano_s',-1)
@arma('mazza_ferrata','mischia')
def _(m):
    manico(m,-3.6,8.2,.8,.8,'legno_scuro'); [m.b((0,-2.6+i*.55,0),(.95,.5,.95),'cuoio_nero',(8,0,0)) for i in range(9)]; m.cil((0,-3.8,0),1.3,.5,'acciaio','y',8); m.cil((0,7.0,0),1.15,1.6,'acciaio','y',8); m.cil((0,12.2,0),1.0,.8,'acciaio','y',8)
    m.cil((0,10,0),3.0,3.0,'acciaio_nero','y',12); m.cil((0,10,0),2.2,4.0,'acciaio_nero','y',12)
    for r,y,dy in((1.75,10,0),(1.45,11.4,28),(1.45,8.6,-28)):
        for a in range(0,360,60):
            with m.tr((0,a+(30 if dy else 0),0)):
                with m.tr((dy,0,0),(0,y,0)): 
                    m.b((0,y,-r),(.62,.62,.7),'acciaio_chiaro',(0,0,45)); m.b((0,y,-r-.5),(.38,.38,.6),'acciaio_chiaro',(0,0,45)); m.b((0,y,-r-.95),(.16,.16,.5),'filo',(0,0,45))
    m.b((0,12.8,0),(.5,.9,.5),'acciaio_chiaro',(0,45,0)); m.b((0,13.4,0),(.22,.7,.22),'filo',(0,45,0)); m.info['punta']=13; mano_m(m,.85,.9)
@arma('maglio','mischia')
def _(m):
    manico(m,-8.0,13.0,.95,1.1,'legno'); [m.b((0,-2.8+i*.6,0),(1.08,.55,1.22),'cuoio',(8,0,0)) for i in range(10)]; m.b((0,-8.1,0),(1.1,.7,1.3),'acciaio')
    m.b((0,13.2,0),(3.0,3.2,3.4),'acciaio'); 
    for s in(1,-1): m.b((0,13.2,s*2.3),(3.5,3.7,1.4),'acciaio_nero'); m.b((0,13.2,s*3.1),(3.1,3.3,.4),'acciaio_medio'); [m.b((0,13.2,s*1.6),(3.2,.5,.3),'ottone')]
    for s in(1,-1): m.b((s*1.52,13.2,0),(.1,1.8,1.8),'ottone',(45,0,0)); m.b((s*1.56,13.2,0),(.1,.9,.9),'rosso',(45,0,0))
    m.b((0,15.1,0),(1.4,.6,1.6),'acciaio_nero'); m.info['punta']=13; mano_m(m,.95,1.15); mano_m(m,.95,1.1,-5.4,(50,-34),'mano_s',-1)
@arma('alabarda','mischia')
def _(m):
    m.cil((0,4,0),.85,36,'legno_scuro','y',8); [m.cil((0,yy,0),1.05,.6,'ottone','y',8) for yy in(-13.6,-3.4,3.6,14.2)]; m.cil((0,0,0),.98,6.4,'cuoio_nero','y',8); m.b((0,-14.6,0),(.5,1.4,.5),'acciaio',(0,45,0)); m.b((0,18.6,0),(1.1,5.0,1.2),'acciaio_nero')
    testa_ascia(m,18.6,-1,3.9,50,.7,.28,'lama'); nastro(m,[(18.6,.4),(18.5,2.0),(18.1,3.4),(17.3,4.6)],[1.5,1.1,.7,.1],.3,'lama'); nastro(m,[(20.8,0),(22,0),(24,0),(26.6,0)],[.9,1.35,.9,.08],.34,'lama',2,lf=.3); [m.vite(.55,yy,0,.32,'ottone') for yy in(17,20)]
    m.info['punta']=26; mano_m(m,.98,.98); mano_m(m,.85,.85,-8.0,(50,-34),'mano_s',-1)
@arma('mazza_chiodata','mischia')
def _(m):
    for i,(y,d) in enumerate([(-3.4,1.5),(-2.4,.95),(-.4,.92),(1.6,.95),(3.6,1.08),(5.6,1.28),(7.6,1.5),(9.6,1.7),(11.6,1.82),(13.4,1.78)]): m.cil((0,y,0),d,.5 if i==0 else 2.06,'legno_chiaro','y',12)
    m.cil((0,14.6,0),1.4,.5,'legno_chiaro','y',12); [m.cil((0,-2.6+i*.6,0),1.06,.5,'bianco' if i%2 else 'cuoio_nero','y',8) for i in range(9)]
    for i in range(16):
        a=i*137.5; y=6.8+i*.45
        with m.tr((0,a,0)): m.b((0,y,-1.5),(.14,.14,1.7),'ruggine' if i%3 else 'acciaio_chiaro',((i%5-2)*7,0,0)); m.b((0,y,1.0),(.36,.36,.12),'ruggine')
    for y in(8.6,12.2): m.cil((0,y,0),2.02,.18,'ruggine','y',12)
    m.info['punta']=14; mano_m(m,1.0,1.0); mano_m(m,.95,.95,-3.0,(50,-34),'mano_s',-1) if False else None
@arma('piede_di_porco','mischia')
def _(m):
    m.cil((0,4.2,0),.72,14,'rosso','y',8); [m.cil((0,-2.2+i*.55,0),.84,.4,'gomma','y',8) for i in range(9)]
    pt=[(11.0,0),(12.0,-.15),(12.8,-.6),(13.3,-1.35),(13.4,-2.2),(13.0,-3.1),(12.4,-3.8)]; nastro(m,pt,[.72,.72,.72,.72,.7,.6,.25],.66,'rosso'); [m.b((s*.26,12.45,-3.75),(.24,1.5,.25),'acciaio_chiaro',(48,0,0)) for s in(1,-1)]
    nastro(m,[(-2.7,0),(-3.8,.12),(-4.7,.5),(-5.5,1.1)],[.72,.72,.55,.12],.75,'acciaio_medio'); m.info['punta']=13; mano_m(m,.78,.78)
@arma('falce','mischia')
def _(m):
    m.cil((0,3.5,0),.85,30,'legno_scuro','y',8); [m.cil((0,yy,0),1.05,.5,'acciaio_nero','y',8) for yy in(-11.2,-3.2,3.2,15.6)]; m.cil((0,0,0),.98,6.0,'corda','y',8); m.b((0,18.4,0),(1.2,2.6,1.4),'acciaio_nero'); m.b((0,17.6,.9),(.5,1.2,1.0),'acciaio',(30,0,0))
    pt=[];la=[]
    for i in range(14):
        t=i/13; a=(90-t*78)*D; pt.append((18.8-13.5*(1-math.sin(a))*.75, -13.5*math.cos(a)*1.02+ -0.3)); la.append(2.1*(1-t**2.2)+.08)
    nastro(m,pt,la,.24,'lama_scura',1,lf=.42); m.info['punta']=17; mano_m(m,.98,.98); mano_m(m,.85,.85,-7.4,(50,-34),'mano_s',-1)
@arma('motosega','lunga')
def _(m):
    y=.2; impugnatura(m,3.4,1.15,1.7,-10,'polimero'); m.b((0,-3.6,-.6),(1.2,.6,4.0),'polimero',(6,0,0)); grilletto(m,-1.4)
    m.bb((-1.5,-3.4,-8.2),(1.5,1.0,-2.6),'arancio'); m.bb((-1.3,.9,-7.8),(1.3,1.6,-3.0),'arancio'); m.bb((-1.0,-.1,-3.0),(1.0,.9,1.8),'arancio'); [m.b((s*1.51,-1.3+i*.5,-5.6),(.04,.2,3.0),'nero',facce=['east' if s>0 else 'west'],bordo=False) for i in range(5) for s in(1,-1)]
    m.b((1.56,-1.4,-7.2),(.16,2.6,1.8),'acciaio_medio'); [m.vite(1.6,-1.4+s*.6,-7.2,.42,'acciaio_chiaro',1) for s in(1,-1)]; m.cil((-1.6,-2.4,-3.6),1.1,.3,'polimero','x',8); m.b((-1.6,-.6,-4.2),(.3,.5,1.0),'polimero'); m.b((1.55,-2.9,-4.6),(.3,.9,1.2),'acciaio')
    # maniglia frontale
    m.cil((0,3.1,-6.4),.62,3.6,'gomma','x',8); [m.b((s*1.75,1.2,-6.4),(.6,4.2,.62),'gomma') for s in(-1,)]; m.b((1.5,2.2,-6.4),(.6,1.8,.62),'gomma'); m.b((0,2.6,-8.0),(2.6,2.2,.3),'polimero',(14,0,0))
    # barra e catena
    m.bb((-.16,-2.3,-23.0),(.16,.2,-8.0),'acciaio_chiaro'); m.cil((0,-1.05,-23.0),2.5,.32,'acciaio_chiaro','x',12); m.b((.17,-1.05,-15.5),(.02,.7,9.0),'acciaio_medio',facce=['east'],bordo=False)
    m.pivot['catena']=(0,-1.05,-15)
    with m.osso('catena'):
        for i in range(22):
            z=-8.6-i*.68
            for yy,s in((.3,1),(-2.4,-1)): m.b((0,yy,z),(.42,.26,.5),'acciaio_nero'); m.b((0,yy+s*.2,z-.1),(.3,.26,.26),'filo',(28*s,0,0))
    for i in range(7):
        a=(90-i*30)*D; m.b((0,-1.05+1.38*math.sin(a),-23.0-1.38*math.cos(a)),(.42,.3,.55),'acciaio_nero',(-90+a/D if False else (90-a/D)*-1,0,0)); 
    m.info.update(mira=3.6,motosega=True); mano_destra(m,-10,1.15,1.7)
    with m.osso('mano_s',(0,3,-6.4)):
        m.b((0,3.75,-6.4),(3.3,.8,1.6),'guanto'); [m.b((-1.25+i*.85,3.2,-7.05),(.78,1.5,.75),'guanto') for i in range(4)]; avambraccio(m,(-1.2,3.3,-5.5),(44,-54),17)
