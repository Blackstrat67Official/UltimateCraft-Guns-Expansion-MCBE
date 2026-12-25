"""Archi compound della 2.8.0: quattro modelli con camme, cavi, corda che si tende davvero e freccia incoccata.
Come per l'arco del gioco la mano destra tiene l'impugnatura e la sinistra tira la corda. Misure in info['arco'], usate da moto.py per la tensione."""
from armi_19 import *
MAT.update({'oliva_a':((92,98,64),.10,.30,.22,'polimero'),'camo_a':((112,96,66),.16,.25,.16,'polimero'),'anod_b':((30,92,168),.05,.40,.55,'metallo'),'anod_t':((24,150,150),.05,.40,.50,'metallo'),'corda_a':((214,206,184),.05,.05,.10,'stoffa'),'corda_s':((60,58,54),.05,.05,.10,'stoffa'),'fibra_v':((70,255,110),.0,.0,.6,'piatto'),'fibra_r':((255,60,48),.0,.0,.6,'piatto'),'fibra_g':((255,214,60),.0,.0,.6,'piatto'),'penna_a':((236,120,36),.05,.05,.05,'stoffa'),'penna_b':((240,240,236),.05,.05,.05,'stoffa')})
def seg(m,a,b,w,p,mat,x=0,**k):
    """barra nel piano yz da a a b: w larga, p profonda"""
    (y0,z0),(y1,z1)=a,b; m.b((x,(y0+y1)/2,(z0+z1)/2),(w,math.hypot(y1-y0,z1-z0)+.12,p),mat,(math.atan2(z1-z0,y1-y0)/D,0,0),**k)
def cat(m,P,w,p,mat,x=0,**k): [seg(m,a,b,w if not isinstance(w,(list,tuple)) else w[i],p if not isinstance(p,(list,tuple)) else p[i],mat,x,**k) for i,(a,b) in enumerate(zip(P,P[1:]))]
def freccia(m,y,zn,l=21.0,asta='carbonio',punta='lama'):
    """zn = z della cocca; la punta guarda avanti"""
    m.cil((0,y,zn-l/2),.36,l,asta,n=8); m.cil((0,y,zn+.1),.44,.7,'fibra_v',n=8); m.cil((0,y,zn-l-.2),.44,.8,'acciaio_medio',n=8)
    for a in(0,90): m.b((0,y,zn-l-1.25),(1.15,.08,1.5),punta,(0,0,a+45),bordo=False); m.b((0,y,zn-l-2.0),(.62,.08,.8),punta,(0,0,a+45),bordo=False)
    m.b((0,y,zn-l-2.55),(.2,.2,.7),punta,(0,0,45),bordo=False)
    for a in(0,120,240):
        with m.tr((0,0,a),(0,y,0)): m.b((0,y+.48,zn-2.0),(.07,.62,2.1),'penna_a' if a==0 else 'penna_b',bordo=False); m.b((0,y+.36,zn-3.3),(.07,.38,.7),'penna_a' if a==0 else 'penna_b',bordo=False)
def camme(m,A,r,mat,mat2,sp=.42):
    """due camme eccentriche con i raggi, sugli assi in punta ai flettenti"""
    ya,za=A
    for n,s in(('a',1),('b',-1)):
        with m.osso('camma_'+n,(0,s*ya,za)):
            m.tubo((0,s*ya,za),r*2,sp,r*.30,mat,'x',12); m.cil((0,s*ya,za),r*.62,sp+.10,mat2,'x',12); m.cil((0,s*ya,za),r*.26,1.5,'acciaio_chiaro','x',8)
            for a in(20,140,260): m.b((0,s*ya+r*.5*math.cos(a*D),za+r*.5*math.sin(a*D)),(sp*.8,r*.8,r*.20),mat,(a,0,0))
            m.b((0,s*(ya+r*.25),za-r*.62),(sp+.16,r*.7,r*.42),mat2,(s*-30,0,0))
def corde(m,A,r,y0,zd,mat='corda_a',cav='corda_s'):
    """corda in due meta' che ruotano attorno alle camme (la tensione le allunga), i due cavi e la loro guida"""
    ya,za=A; zs=za+r*.92; yt=ya-.1; m.info['arco']=dict(yt=yt,zs=zs,y0=y0,zd=zd)
    for n,s in(('a',1),('b',-1)):
        with m.osso('corda_'+n,(0,s*yt,zs)): L=s*yt-y0; m.b((0,y0+L/2,zs),(.15,abs(L),.15),mat,bordo=False); m.b((0,s*yt-s*1.6,zs),(.24,2.0,.24),cav,bordo=False); m.b((0,y0+s*.45,zs),(.22,.9,.22),'fibra_r' if s>0 else cav,bordo=False)
    for x in(.34,-.34): m.b((x,0,za-.1),(.10,2*ya-.6,.10),cav,(0,0,math.atan2(2*x,2*ya)/D*.5),bordo=False)
def flettenti(m,P,w,p,mat,doppi=True,punta='acciaio'):
    """P: punti dal braccio alla camma, lato alto. Doppi = due lame affiancate, come gli archi moderni"""
    for n,s in(('a',1),('b',-1)):
        with m.osso('limbo_'+n,(0,s*P[0][0],P[0][1])):
            Q=[(s*y,z) for y,z in P]
            for x in((w*.62,-w*.62) if doppi else (0,)): cat(m,Q,w*(.78 if doppi else 1.6),p,mat,x)
            y,z=Q[-1]; m.b((0,y,z),(w*2.1,.7,.62),punta,(0,0,0)); m.cil((0,y,z),.42,w*2.3,'acciaio_chiaro','x',8)
def tasche(m,y,z,ang,w,mat,vite='acciaio_chiaro'):
    for s in(1,-1): m.b((0,s*y,z),(w,2.3,1.5),mat,(s*ang,0,0)); m.b((0,s*y,z+.05),(w+.14,.5,1.62),'acciaio_nero',(s*ang,0,0)); m.b((0,s*(y-.1),z-.9),(.72,.72,.5),vite,(s*ang,45,0))
def mirino_arco(m,x,y,z,r=1.15,mat='acciaio_nero',lente=False,spilli=3,y0=None):
    """anello con gli spilli in fibra, tenuto da una staffa: l'occhio passa di qui quando si mira"""
    m.info['mira']=y; m.info['mira_x']=x; m.tubo((x,y,z),r*2,.55,.17,mat,'z',16); m.tubo((x,y,z-.3),r*2+.14,.12,.10,'arancio' if not lente else 'anod_t','z',16)
    if lente: m.b((x,y,z),(r*1.9,.03,.03),'nero',bordo=False); m.b((x,y-r*.5,z),(.03,r*.9,.03),'nero',bordo=False)
    else: [(m.b((x,y-.42-i*.36,z),(.05,.05,.05),c,bordo=False),m.b((x+.52,y-.42-i*.36,z),(.95,.05,.05),'acciaio_medio',bordo=False)) for i,c in enumerate(('fibra_g','fibra_r')[:spilli-1])]
    b=y if y0 is None else y0; m.b((x+r+.35,y,z+.1),(.7,.42,.5),mat); m.bb((-.16,b-.35,z-.1),(.16,b+.35,-1.2),mat); m.bb((x+r+.4,b-.3,z-.25),(.2,b+.3,z+.35),mat); m.bb((x+r+.5,min(b,y)-.3,z-.15),(x+r+.85,max(b,y)+.3,z+.3),mat); m.vite(.16,b,z+1.0,.3)
def impugna(m,mat='legno',base='acciaio_nero'):
    m.b((0,-1.6,.1),(1.05,3.4,1.75),mat,(-6,0,0)); m.b((0,-3.35,.1),(1.2,.4,1.95),base,(-6,0,0)); m.b((0,.15,.05),(1.2,.36,1.95),base); [m.b((s*.54,-1.6,.12),(.05,2.6,1.1),'zigrino',(-6,0,0)) for s in(1,-1)]
def appoggio(m,y0,z=-1.6): m.b((.5,y0-.62,z),(1.0,.30,1.3),'gomma'); m.b((0,y0-.44,z),(.3,.4,.5),'acciaio_nero'); [m.b((s*.26,y0-.26,z),(.08,.6,.3),'arancio',(0,0,s*-26),bordo=False) for s in(1,-1)]
def stabilizzatore(m,y,z,l,mat='carbonio',d=.62,punta='gomma'): m.cil((0,y,z-l/2),d,l,mat,n=8); m.cil((0,y,z-.4),d+.34,.8,'acciaio_nero',n=8); m.cil((0,y,z-l),d+.46,1.2,punta,n=12); m.cil((0,y,z-l-.75),d+.2,.5,'acciaio_medio',n=12)
def faretra(m,x,y,z,n=4):
    """frecce di scorta agganciate al lato destro"""
    m.b((x,y+4.6,z),(1.0,2.0,2.4),'polimero'); m.b((x,y+5.75,z),(1.1,.5,2.5),'gomma'); m.b((x,y-3.4,z),(.7,.55,2.3),'polimero'); m.bb((.4,y+3.6,z-.3),(x-.3,y+4.2,z+.3),'acciaio_nero'); m.bb((.4,y-3.7,z-.3),(x-.2,y-3.1,z+.3),'acciaio_nero'); m.b((x-.25,y+.4,z),(.3,8.0,.5),'acciaio_nero')
    for i in range(n): q=z-.85+i*1.7/(n-1); m.cil((x+.1,y-1.9,q),.28,12.4,'carbonio','y',8); m.b((x+.1,y-7.0,q),(.6,1.6,.07),'penna_a',bordo=False); m.b((x+.1,y-7.0,q),(.07,1.6,.6),'penna_b',(0,30,0),bordo=False); m.cil((x+.1,y-8.2,q),.34,.5,'fibra_v','y',8)
Y0=1.0   # altezza della freccia sopra l'impugnatura
def fine_arco(m): mano_destra(m,-6,1.1,1.8); mano_sinistra(m,.3,m.info['arco']['zs'],.9); m.info['corsa']=0
@arma('bow35','lunga')
def _(m):
    # leggero e corto: telaio in polimero bianco traforato, flettenti in carbonio
    impugna(m,'polimero','anod_t')
    cat(m,[(.3,-.9),(2.6,-1.9),(5.2,-1.5),(6.6,-.6)],1.0,[1.5,1.2,1.3],'bianco_p'); cat(m,[(-3.2,-.3),(-5.0,-1.4),(-6.6,-.6)],1.0,[1.4,1.3],'bianco_p'); seg(m,(1.4,-2.4),(5.0,-3.0),.8,.7,'bianco_p'); seg(m,(1.4,-2.4),(1.0,-1.0),.8,.8,'bianco_p'); seg(m,(5.0,-3.0),(6.2,-1.4),.8,.7,'bianco_p'); [m.b((s*.52,3.8,-1.75),(.05,1.7,.34),'anod_t',(8,0,0),bordo=False) for s in(1,-1)]
    tasche(m,6.9,-.2,34,1.5,'anod_t'); flettenti(m,[(7.2,.1),(8.6,1.4),(9.5,3.0),(10.0,4.7)],.62,.36,'carbonio'); camme(m,(10.0,4.7),1.25,'acciaio_medio','anod_t'); corde(m,(10.0,4.7),1.25,Y0,12.4)
    m.b((0,-5.0,2.0),(.34,.34,5.0),'carbonio'); m.b((0,-5.0,4.5),(1.1,.5,.5),'gomma'); appoggio(m,Y0); mirino_arco(m,-1.45,4.4,-4.2,1.05,y0=3.4); stabilizzatore(m,-2.6,-1.0,3.2,'anod_t',.8)
    with m.osso('freccia',(0,Y0,m.info['arco']['zs'])): freccia(m,Y0,m.info['arco']['zs'],19.5)
    fine_arco(m)
@arma('bow55','lunga')
def _(m):
    # da caccia: telaio verde e flettenti mimetici, impugnatura in legno, faretra sul lato
    impugna(m,'legno','acciaio_nero')
    cat(m,[(.3,-.8),(2.4,-2.1),(5.4,-2.2),(7.6,-.8)],1.15,[1.9,1.6,1.6],'oliva_a'); cat(m,[(-3.2,-.3),(-5.2,-1.8),(-7.6,-.8)],1.15,[1.8,1.6],'oliva_a'); [m.b((s*.59,4.0,-2.2),(.05,1.6,.8),'nero',(4,0,0),bordo=False) for s in(1,-1)]; [m.b((s*.59,-5.0,-1.6),(.05,1.0,.7),'nero',(-28,0,0),bordo=False) for s in(1,-1)]; [m.vite(.58,y,z,.34) for y,z in((2.2,-1.7),(6.0,-1.8),(-4.2,-1.0),(-6.4,-1.3))]
    tasche(m,7.9,-.3,34,1.8,'acciaio_nero'); flettenti(m,[(8.3,.0),(9.8,1.5),(10.9,3.3),(11.4,5.2)],.74,.44,'camo_a'); camme(m,(11.4,5.2),1.45,'acciaio_nero','acciaio_medio'); corde(m,(11.4,5.2),1.45,Y0,13.4)
    m.b((0,-4.6,2.4),(.36,.36,5.6),'acciaio_nero'); m.b((0,-4.6,5.1),(1.2,.5,.5),'gomma'); appoggio(m,Y0); mirino_arco(m,-1.5,4.8,-4.6,1.15,y0=3.8); stabilizzatore(m,-3.0,-1.2,4.6,'gomma',.9); faretra(m,1.95,2.2,-1.4)
    with m.osso('freccia',(0,Y0,m.info['arco']['zs'])): freccia(m,Y0,m.info['arco']['zs'],21.0)
    fine_arco(m)
@arma('bow70','lunga')
def _(m):
    # da tiro: telaio lungo anodizzato blu, lente al posto degli spilli, stabilizzatori lunghi
    impugna(m,'gomma','anod_b')
    cat(m,[(.3,-.8),(2.6,-2.0),(5.0,-2.6),(7.8,-2.1),(9.4,-.9)],1.0,[1.6,1.3,1.3,1.5],'anod_b'); cat(m,[(-3.2,-.2),(-5.4,-1.7),(-7.6,-1.9),(-9.4,-.9)],1.0,[1.6,1.3,1.5],'anod_b'); seg(m,(2.2,-3.4),(7.4,-3.7),.7,.6,'anod_b'); seg(m,(2.0,-1.9),(2.4,-3.4),.7,.6,'anod_b'); seg(m,(7.2,-3.7),(8.2,-2.0),.7,.6,'anod_b'); seg(m,(4.7,-2.6),(4.9,-3.6),.6,.5,'anod_b'); [m.b((s*.52,-6.5,-1.8),(.05,1.8,.4),'bianco',(6,0,0),bordo=False) for s in(1,-1)]
    tasche(m,9.6,-.4,30,1.6,'acciaio_medio'); flettenti(m,[(10.0,-.1),(11.6,1.3),(12.7,3.0),(13.2,4.9)],.66,.40,'bianco_p'); camme(m,(13.2,4.9),1.35,'anod_b','acciaio_medio'); corde(m,(13.2,4.9),1.35,Y0,13.8)
    m.cil((0,-5.4,2.4),.36,5.8,'carbonio',n=8); m.b((0,-5.4,5.1),(1.2,.5,.5),'gomma'); appoggio(m,Y0); mirino_arco(m,-1.6,5.4,-6.6,1.35,'acciaio_medio',lente=True,y0=4.0); stabilizzatore(m,-3.6,-1.2,12.0,'carbonio',.56,'anod_b')
    with m.tr((0,-38,0),(0,-3.6,-1.2)): m.cil((0,-3.6,3.4),.5,8.0,'carbonio',n=8); m.cil((0,-3.6,7.8),1.05,1.5,'anod_b',n=12)
    with m.osso('freccia',(0,Y0,m.info['arco']['zs'])): freccia(m,Y0,m.info['arco']['zs'],22.0)
    fine_arco(m)
@arma('bow90','lunga')
def _(m):
    # pesante: acciaio nero squadrato, flettenti tripli e corni sopra le tasche
    impugna(m,'cuoio_nero','acciaio')
    cat(m,[(.3,-.8),(2.4,-2.4),(5.6,-2.8),(7.8,-1.2)],1.5,[2.3,2.1,2.1],'acciaio_nero'); cat(m,[(-3.2,-.3),(-5.2,-2.2),(-7.8,-1.2)],1.5,[2.2,2.1],'acciaio_nero'); [m.b((s*.77,y,z),(.06,2.4,.9),'acciaio_medio',(r,0,0)) for s in(1,-1) for y,z,r in((4.0,-2.6,6),(-5.4,-2.0,-20))]; [m.b((s*.81,4.0,-2.6),(.05,1.5,.34),'rosso',(6,0,0),bordo=False) for s in(1,-1)]; [m.vite(.76,y,z,.46) for y,z in((2.2,-1.9),(6.6,-2.0),(-3.9,-1.0),(-6.9,-1.6))]
    tasche(m,8.2,-.6,32,2.4,'acciaio'); flettenti(m,[(8.7,-.3),(10.2,1.3),(11.3,3.2),(11.8,5.2)],.98,.56,'acciaio_nero'); 
    for s in(1,-1):
        with m.osso('limbo_'+('a' if s>0 else 'b')): cat(m,[(s*8.9,-.9),(s*10.7,.9),(s*11.7,2.8)],.8,.36,'rosso')
        for x in(.95,-.95): seg(m,(s*8.6,-1.0),(s*10.6,-2.5),.34,.62,'acciaio_medio',x); seg(m,(s*10.6,-2.5),(s*11.9,-2.7),.26,.40,'acciaio_chiaro',x)
    camme(m,(11.8,5.2),1.75,'acciaio','rosso',.6); corde(m,(11.8,5.2),1.75,Y0,14.0,'corda_s','gomma')
    m.b((0,-4.8,2.4),(.5,.5,5.6),'acciaio'); m.b((0,-4.8,5.1),(1.4,.6,.6),'gomma'); appoggio(m,Y0); mirino_arco(m,-1.75,4.9,-5.0,1.2,'acciaio',y0=3.8); stabilizzatore(m,-3.0,-1.4,3.6,'acciaio',1.3,'rosso')
    with m.osso('freccia',(0,Y0,m.info['arco']['zs'])): freccia(m,Y0,m.info['arco']['zs'],21.5,'acciaio_nero')
    fine_arco(m)
ARCHI=['bow35','bow55','bow70','bow90']
@arma('sp12','pistola')
def _(m):
    # pistola lanciarazzi: canna larga arancione che si apre in avanti, telaio in polimero
    y=1.25; m.info.update(mira=2.45); impugnatura(m,3.9,1.15,1.9,-16,'polimero','zigrino'); m.bb((-.66,-.2,-3.0),(.66,1.75,1.5),'polimero'); m.bb((-.5,1.7,-1.4),(.5,2.0,1.2),'polimero'); guardia(m,-3.0,-.6,0,1.5,.46,'polimero'); grilletto(m,-1.4,-.15); [m.vite(.66,yy,zz,.36) for yy,zz in((.4,-2.4),(1.2,1.0),(.3,.6))]
    m.b((.68,.9,-.8),(.05,.8,1.5),'arancio',bordo=False); m.b((-.68,.9,-.8),(.05,.8,1.5),'arancio',bordo=False); m.b((0,2.1,1.45),(.42,.9,.4),'acciaio_nero',(-30,0,0)); m.b((0,2.15,.6),(.7,.3,.3),'acciaio_nero')
    with m.osso('canne',(0,-.1,-2.8)):
        m.cil((0,y,-5.6),2.05,5.6,'arancio',n=16); m.cil((0,y,-8.2),2.35,.7,'arancio',n=16); m.cil((0,y,-2.95),2.2,.6,'acciaio_nero',n=16); bocca(m,y,-8.57,1.5); [m.cil((0,y,-3.9-i*.55),2.14,.22,'polimero',n=16) for i in range(4)]; m.bb((-.5,-.35,-6.6),(.5,.5,-3.0),'polimero'); m.b((0,y+1.15,-7.9),(.26,.55,.5),'polimero'); m.b((0,y+1.5,-7.9),(.12,.12,.3),'bianco',bordo=False)
        m.cil((0,y,-2.62),1.3,.06,'ottone',n=12); m.b((0,y-1.03,-6.2),(1.1,.06,1.5),'bianco',bordo=False)
    fiamma(m,y,-9.4,6.0); mano_destra(m,-16,1.15,1.9); mano_sinistra_pistola(m,-16,1.15,1.9)
