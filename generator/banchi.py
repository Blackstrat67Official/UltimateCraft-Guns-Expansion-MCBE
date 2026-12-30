"""I due banchi da lavoro: modelli dei blocchi, file del blocco e texture."""
from componenti import *
MAT['blu']=((36,82,138),.05,.1,.15,'piatto'); MAT['carta']=((214,206,184),.06,.1,.1,'piatto'); MAT['luce_lampada']=((255,226,150),.0,.0,.0,'piatto'); MAT['tappeto']=((44,92,78),.06,.15,.1,'polimero')
def lampada(m,x,y,z,verso):
    m.cil((x,y+.3,z),2.2,.6,'acciaio_nero','y',12); m.b((x,y+2.6,z),(.5,4.6,.5),'acciaio_medio'); m.b((x+verso*1.5,y+5.4,z-.9),(3.6,.5,.5),'acciaio_medio',(0,verso*28,verso*18)); m.cil((x,y+4.9,z),1.0,.8,'acciaio_nero','z',12)
    m.b((x+verso*3.4,y+5.6,z-2.0),(2.6,.9,2.2),'arancio',(0,verso*28,0)); m.b((x+verso*3.4,y+5.05,z-2.0),(2.0,.3,1.7),'luce_lampada',(0,verso*28,0))
def cassetto(m,x0,x1,y0,y1,z,mat):
    m.bb((x0,y0,z-.45),(x1,y1,z),mat); c=(x0+x1)/2; m.bb((c-1.1,(y0+y1)/2-.18,z-.95),(c+1.1,(y0+y1)/2+.18,z-.6),'acciaio_chiaro'); m.bb((c-1.1,(y0+y1)/2-.18,z-.6),(c-.8,(y0+y1)/2+.18,z-.4),'acciaio_chiaro'); m.bb((c+.8,(y0+y1)/2-.18,z-.6),(c+1.1,(y0+y1)/2+.18,z-.4),'acciaio_chiaro')
def banco_parti(m):
    m.bb((-7.6,0,-6.8),(7.6,.9,7.6),'acciaio_nero'); m.bb((1.4,.9,-6.6),(7.4,12.3,7.4),'polimero_grigio')
    for a,b in((1.3,4.6),(4.9,8.2),(8.5,11.9)): cassetto(m,1.8,7.0,a,b,-6.6,'arancio')
    for z in(-6.6,5.9): m.bb((-7.4,.9,z),(-5.9,12.3,z+1.5),'acciaio')
    m.bb((-7.2,4.2,-6.2),(1.4,4.8,7.2),'acciaio_medio'); m.bb((-7.0,.9,6.6),(1.4,12.3,7.2),'acciaio_nero')
    # ripiano: barre grezze e cassa
    for x,y in((-6.2,5.5),(-5.0,5.5),(-3.8,5.5),(-5.6,6.55),(-4.4,6.55)): m.cil((x,y,.2),1.1,11.6,'acciaio_medio',n=8)
    m.bb((-2.5,4.8,-5.4),(1.0,7.9,-.4),'legno'); m.bb((-2.6,5.9,-5.5),(1.1,6.5,-.3),'acciaio_nero'); m.bb((-6.6,.9,-5.2),(.4,3.4,2.2),'legno_scuro'); m.bb((-6.7,1.7,-5.3),(.5,2.2,2.3),'acciaio_nero')
    # piano
    m.bb((-8,12.3,-8),(8,14,8),'legno_chiaro'); m.bb((-7.98,12.6,-8.07),(7.98,13.5,-7.9),'acciaio'); m.bb((-7.2,14,-7.3),(7.2,14.12,-.8),'polimero')
    # tornio
    m.bb((-7.2,14,.2),(7.0,15.2,3.8),'polimero_verde'); m.bb((2.6,15.2,-.2),(7.0,19.4,4.2),'polimero_verde'); m.bb((3.2,19.4,.4),(6.4,19.8,3.6),'acciaio_nero')
    m.cil((2.2,17.2,2),3.2,1.2,'acciaio_medio','x',12); m.cil((1.3,17.2,2),2.2,.8,'cromo','x',12); m.cil((-2.3,17.2,2),1.15,6.6,'cromo','x',12); m.cil((-5.0,17.2,2),.7,1.4,'acciaio_nero','x',12)
    m.bb((-7.0,15.2,.8),(-5.4,18.4,3.2),'polimero_verde'); m.bb((-2.8,15.2,-.4),(-1.0,16.0,3.6),'acciaio'); m.bb((-2.4,16.0,-.4),(-1.4,17.4,.9),'acciaio_nero')
    m.cil((-1.9,15.6,-.9),1.6,.4,'acciaio_chiaro','z',12); m.bb((3.4,17.6,-.32),(4.4,18.6,-.2),'rosso'); m.bb((5.0,17.6,-.32),(6.0,18.6,-.2),'verde')
    # morsa
    m.bb((-6.8,14.1,-6.8),(-3.6,14.9,-3.4),'acciaio'); m.bb((-6.6,14.9,-4.6),(-3.8,17.0,-3.6),'acciaio'); m.bb((-6.6,14.9,-6.8),(-3.8,17.0,-5.9),'acciaio'); m.cil((-5.2,15.7,-7.2),.7,1.6,'acciaio_chiaro',n=8); m.b((-5.2,15.7,-7.8),(2.6,.36,.36),'acciaio_chiaro',(0,0,28)); m.cil((-5.2,16.9,-5.25),.9,1.3,'acciaio_medio',n=8)
    # pezzi finiti e trucioli
    for i,x in enumerate((.2,1.9,3.6)): m.cil((x,14.7,-5.6),1.1,3.0,'acciaio_medio',n=12); m.cil((x,14.7,-7.0),1.3,.4,'cromo',n=12)
    for x,z,a in((-1.2,-2.6,20),(-.4,-1.8,70),(-2.0,-1.6,110),(.7,-2.7,40)): m.b((x,14.2,z),(.9,.14,.2),'cromo',(0,a,0))
    m.b((5.8,14.35,-3.6),(3.0,.5,1.5),'cuoio',(0,-18,0))
    # pannello con gli attrezzi
    m.bb((-7.8,14,6.9),(7.8,26,7.7),'acciaio_nero'); m.bb((-7.3,20.2,6.75),(7.3,25.5,6.95),'polimero_grigio')
    m.b((-5.6,23.0,6.5),(.8,3.8,.4),'cromo',(0,0,12)); m.b((-5.95,24.9,6.5),(1.7,.9,.45),'cromo',(0,0,12)); m.b((-3.3,22.6,6.5),(.6,3.6,.5),'legno'); m.b((-3.3,24.7,6.4),(2.4,1.1,.9),'acciaio')
    for x,c in((-1.2,'rosso'),(.0,'arancio'),(1.2,'blu')): m.b((x,24.4,6.45),(.7,1.7,.7),c); m.b((x,22.6,6.45),(.26,2.0,.26),'cromo')
    m.b((4.4,24.7,6.5),(4.4,.45,.4),'acciaio_medio'); m.b((4.4,23.4,6.5),(4.0,.7,.12),'cromo'); m.b((6.5,24.1,6.5),(.4,1.5,.4),'acciaio_medio'); m.b((2.3,24.0,6.5),(.8,1.9,.6),'legno')
def fucilino(m,legno=False,ottica=True,cassa=True):
    """arma in miniatura nel piano XY, canna verso -x"""
    c='legno' if legno else 'polimero'; m.bb((-6.6,-.2,-.2),(-2.4,.2,.2),'acciaio_medio'); m.bb((-6.9,-.32,-.32),(-6.0,.32,.32),'acciaio_nero'); m.bb((-4.8,-.5,-.42),(-1.5,.5,.42),c); m.bb((-1.5,-.62,-.48),(2.0,.62,.48),'acciaio')
    m.b((1.3,-1.3,0),(.8,1.7,.62),c,(0,0,16)); m.bb((2.0,-.3,-.35),(3.2,.35,.35),'acciaio_nero' if not legno else c); m.bb((3.2,-.9,-.42),(6.2,.5,.42),c); m.bb((6.2,-1.1,-.42),(6.5,.55,.42),'gomma')
    if cassa: m.b((-.5,-1.55,0),(1.0,2.2,.55),'acciaio_nero',(0,0,-10))
    if ottica: m.bb((-1.0,.62,-.2),(1.4,.85,.2),'acciaio_nero'); m.bb((-1.3,.85,-.38),(1.7,1.55,.38),'acciaio_nero'); m.bb((-1.42,.95,-.28),(-1.3,1.45,.28),'lente')
def banco_assemblaggio(m):
    for x in(-7.4,5.4):
        for z in(-7.2,5.2): m.bb((x,0,z),(x+2,12.2,z+2),'legno_scuro'); m.bb((x-.1,0,z-.1),(x+2.1,1.4,z+2.1),'acciaio_nero')
    m.bb((-7.0,3.4,-6.6),(7.0,4.2,6.6),'legno_scuro'); m.bb((-5.6,9.4,-6.9),(5.6,12.2,-6.3),'legno'); cassetto(m,-4.9,-.3,9.8,11.8,-6.9,'legno_scuro'); cassetto(m,.3,4.9,9.8,11.8,-6.9,'legno_scuro'); m.bb((-6.2,4.2,6.0),(6.2,12.2,6.6),'legno_scuro')
    # ripiano: casse di munizioni
    m.bb((-6.0,4.2,-5.2),(-1.0,7.9,.6),'polimero_verde'); m.bb((-6.1,7.0,-5.3),(-.9,8.2,.7),'polimero_verde'); m.bb((-4.2,8.2,-2.6),(-2.8,8.7,-2.0),'acciaio_nero'); m.bb((-4.4,5.6,-5.42),(-2.6,6.4,-5.2),'ottone')
    m.bb((.6,4.2,-5.0),(5.8,6.9,1.0),'legno'); m.bb((.5,5.0,-5.1),(5.9,5.5,1.1),'acciaio_nero'); [m.cil((1.4+i*.85,7.4,-2.2),.6,1.2,'ottone','y',8) for i in range(5)]
    # piano, tappetino con quadrettatura, arma smontata
    m.bb((-8,12.2,-8),(8,14,8),'legno'); m.bb((-7.98,12.5,-8.07),(7.98,13.1,-7.9),'acciaio_nero'); m.bb((-7.3,14,-7.4),(5.2,14.14,1.4),'tappeto')
    for i in range(6): m.bb((-6.6+i*2.2,14.14,-7.0),(-6.52+i*2.2,14.17,1.0),'bianco',facce=['up'],bordo=False)
    for i in range(4): m.bb((-7.0,14.14,-6.4+i*2.2),(4.9,14.17,-6.32+i*2.2),'bianco',facce=['up'],bordo=False)
    with m.tr(rot=(-90,0,0)),m.tr(sposta=(-.6,2.6,14.72)): fucilino(m,cassa=False)
    m.b((-2.4,14.45,-5.8),(1.0,.55,2.2),'acciaio_nero',(0,12,0)); m.cil((.4,14.42,-6.2),.56,2.6,'cromo','x',8); m.cil((3.0,14.42,-6.4),.7,1.5,'acciaio_medio','x',8); [m.cil((-5.6+i*.7,14.5,-6.2),.45,.7,'ottone','y',8) for i in range(4)]
    # cassetta degli attrezzi, lattina d'olio, straccio
    m.bb((5.6,14,-6.6),(7.7,16.2,-.6),'rosso'); m.bb((5.5,15.7,-6.7),(7.8,16.0,-.5),'acciaio_chiaro'); m.bb((6.4,16.2,-4.9),(6.9,17.2,-4.5),'acciaio_nero'); m.bb((6.4,16.2,-2.7),(6.9,17.2,-2.3),'acciaio_nero'); m.bb((6.4,17.0,-4.9),(6.9,17.4,-2.3),'acciaio_nero')
    m.cil((6.4,15.0,1.2),1.7,2.0,'arancio','y',12); m.cil((6.4,16.5,1.2),.6,1.1,'acciaio_chiaro','y',8); m.b((3.2,14.2,3.0),(3.0,.35,2.2),'cuoio',(0,24,0))
    # rastrelliera con due armi e progetto appeso
    m.bb((-7.9,14,6.9),(7.9,27,7.7),'legno_scuro'); m.bb((-7.9,26.2,6.5),(7.9,27,7.8),'legno'); m.bb((-7.9,14,6.5),(-7.1,27,7.8),'legno'); m.bb((7.1,14,6.5),(7.9,27,7.8),'legno')
    for y,l in((23.9,True),(20.0,False)):
        with m.tr(sposta=(0,y,5.95)): fucilino(m,legno=l,ottica=not l)
        for x in(-3.6,4.4): m.bb((x,y-1.2 if x>0 else y-.8,5.3),(x+.5,y-.5 if x<0 else y-.9,7.0),'ottone')
    m.bb((-5.8,14.6,6.75),(-.6,17.9,6.9),'blu'); [m.bb((-5.2,15.4+i*.7,6.7),(-1.4-i*.7,15.5+i*.7,6.76),'bianco',facce=['north'],bordo=False) for i in range(3)]; m.bb((-4.4,17.0,6.7),(-1.2,17.4,6.76),'bianco',facce=['north'],bordo=False)
    m.bb((.4,14.6,6.75),(3.2,18.0,6.9),'carta'); [m.bb((.8,15.2+i*.6,6.7),(2.8-(i%2)*.6,15.32+i*.6,6.76),'nero',facce=['north'],bordo=False) for i in range(4)]
    lampada(m,5.4,14,4.8,-1)
def banco_modifiche(m):
    # telaio in acciaio, cassettiera rossa a destra, ripiano con valigette
    m.bb((-7.7,0,-7.0),(7.7,.8,7.6),'acciaio_nero')
    for x in(-7.6,6.1):
        for z in(-6.9,6.0): m.bb((x,.8,z),(x+1.5,12.3,z+1.5),'acciaio_medio')
    m.bb((-7.0,.8,-6.4),(-1.2,12.3,7.2),'blu_m'); [cassetto(m,-6.7,-1.5,a,b,-6.4,'blu_m') for a,b in((1.2,3.7),(4.0,6.5),(6.8,9.3),(9.6,11.9))]
    m.bb((-1.2,5.0,-6.2),(6.4,5.6,7.0),'acciaio'); m.bb((-1.0,.8,6.6),(6.4,12.3,7.1),'acciaio_nero')
    m.bb((-.4,5.6,-5.0),(5.6,8.3,.2),'polimero'); m.bb((-.5,7.0,-5.1),(5.7,7.3,.3),'acciaio_nero'); m.bb((1.8,7.6,-5.4),(3.4,8.0,-4.9),'arancio'); m.bb((-.2,.8,-4.6),(5.4,3.6,1.4),'polimero_verde'); m.bb((-.3,2.6,-4.7),(5.5,2.9,1.5),'acciaio_nero')
    m.bb((-8,12.3,-8),(8,14,8),'polimero_grigio'); m.bb((-7.98,12.5,-8.07),(7.98,13.6,-7.9),'arancio'); m.bb((-7.4,14,-7.4),(7.4,14.1,2.0),'gomma')
    # culla con l'arma bloccata, mirino e silenziatore pronti da montare
    for x in(-3.6,2.8): m.bb((x-.5,14.1,-3.2),(x+.5,15.9,-.6),'acciaio_medio'); m.bb((x-.6,15.9,-3.3),(x+.6,16.7,-2.6),'gomma'); m.bb((x-.6,15.9,-1.2),(x+.6,16.7,-.5),'gomma')
    with m.tr(sposta=(-.2,16.9,-1.9)): fucilino(m,ottica=False,cassa=True)
    m.cil((-5.0,14.7,-5.6),1.2,4.2,'acciaio_nero','x',12); m.cil((-7.0,14.7,-5.6),1.3,.4,'acciaio_medio','x',12); m.cil((-.6,14.75,-5.6),1.25,2.6,'polimero','x',12); m.cil((-2.0,14.75,-5.6),1.5,.7,'acciaio_nero','x',12); m.cil((-2.38,14.75,-5.6),1.2,.05,'lente','x',12); m.cil((.9,14.75,-5.6),1.4,.6,'acciaio_nero','x',12)
    m.bb((2.4,14.1,-6.6),(4.0,14.9,-4.8),'polimero_sabbia'); m.cil((2.3,14.5,-5.7),.5,.2,'lente_rossa','x',8); m.b((5.8,14.3,-5.2),(2.2,.4,1.2),'arancio',(0,24,0)); m.cil((6.2,14.35,-3.0),.4,2.4,'cromo','z',8); m.cil((6.2,14.35,-1.4),.7,1.2,'rosso','z',8)
    # pannello: silenziatori, mirini e caricatori in ordine di grandezza
    m.bb((-7.9,14,6.9),(7.9,27,7.7),'acciaio_nero'); m.bb((-7.4,18.2,6.7),(7.4,26.4,6.95),'blu_m'); m.bb((-7.4,14.8,6.7),(7.4,17.6,6.95),'polimero')
    for i,(l,d) in enumerate(((3.0,.9),(3.8,1.1),(4.6,1.3),(5.4,1.5))): m.cil((-6.4+i*1.8,25.6-l/2,6.1),d,l,('acciaio_nero','polimero','polimero_sabbia','corda')[i],'y',12); m.bb((-6.7+i*1.8,25.6,5.6),(-6.1+i*1.8,25.9,6.8),'acciaio_chiaro')
    for y,w,mt in((24.9,1.8,'polimero'),(23.0,2.4,'polimero_sabbia'),(20.8,3.2,'acciaio_nero')): m.bb((2.0,y-.5,5.7),(2.0+w,y+.2,6.8),mt); m.bb((2.0,y+.2,5.9),(2.25,y+1.0,6.4),mt); m.bb((1.8+w,y+.2,5.9),(2.0+w,y+1.0,6.4),mt); m.bb((2.0,y+.9,5.9),(2.0+w,y+1.1,6.4),mt)
    for i,(h,c) in enumerate(((2.4,'acciaio'),(3.4,'ambra'),(4.4,'polimero'))): m.b((6.0+i*.0,0,0),(.02,.02,.02),'nero') if False else m.bb((5.9 if i<2 else 5.9,25.4-h-(0 if i==0 else 0),5.8),(6.9,25.4,6.7),c) if i==1 else None
    for i in range(6): m.b((-6.4+i*2.5,16.2,6.5),(1.7,1.9,.7),('arancio','polimero_grigio','rosso','polimero_grigio','arancio','polimero_grigio')[i]); m.b((-6.4+i*2.5,16.6,6.1),(1.1,.5,.1),'bianco',bordo=False)
    m.bb((-3.0,26.9,4.6),(3.0,27.5,7.6),'acciaio_medio'); m.bb((-2.6,26.75,4.8),(2.6,26.95,7.0),'luce_lampada')
MAT['blu_m']=((44,74,108),.10,.40,.25,'polimero')
def banco_munizioni(m):
    """laboratorio: pressa per ricaricare, bossoli, polvere, scatole di cartucce"""
    MAT.setdefault('vetro_p',((150,176,170),.04,.05,.6,'piatto')); MAT.setdefault('polvere_n',((40,38,36),.3,.1,.05,'piatto'))
    m.bb((-7.6,0,-7.0),(-5.4,12.2,7.4),'legno_scuro'); m.bb((5.4,0,-7.0),(7.6,12.2,7.4),'legno_scuro'); m.bb((-5.4,.6,6.2),(5.4,12.2,7.0),'legno_scuro'); m.bb((-5.4,1.0,-6.4),(5.4,1.8,6.2),'legno')
    m.bb((-5.4,9.2,-6.9),(5.4,12.2,-6.3),'legno'); cassetto(m,-5.0,-.2,9.6,11.9,-6.9,'legno_scuro'); cassetto(m,.2,5.0,9.6,11.9,-6.9,'legno_scuro')
    # sotto: fusti di polvere e cassa di munizioni
    m.cil((-2.9,4.4,-1.6),4.6,5.2,'rosso_f' if 'rosso_f' in MAT else 'rosso','y',12); m.cil((-2.9,7.1,-1.6),4.8,.4,'acciaio_nero','y',12); m.cil((-2.9,2.0,-1.6),4.8,.4,'acciaio_nero','y',12); m.b((-2.9,4.5,-4.0),(1.7,1.7,.1),'arancio',(0,0,45),bordo=False)
    m.bb((.4,1.8,-5.0),(5.0,5.6,2.6),'polimero_verde'); m.bb((.3,4.8,-5.1),(5.1,5.9,2.7),'polimero_verde'); m.bb((1.6,3.0,-5.16),(3.8,4.0,-5.0),'ottone',bordo=False); m.bb((2.2,5.9,-2.0),(3.2,6.5,-.4),'acciaio_nero')
    # piano
    m.bb((-8,12.2,-8),(8,14,8),'legno_chiaro'); m.bb((-7.98,12.5,-8.07),(7.98,13.4,-7.9),'ottone'); m.bb((-2.2,14,-7.2),(7.2,14.12,-1.4),'tappeto')
    # pressa a leva
    m.bb((-7.0,14,-2.6),(-2.8,14.8,3.2),'rosso'); m.bb((-6.4,14.8,1.2),(-3.4,22.6,2.8),'rosso'); m.bb((-6.4,20.8,-2.4),(-3.4,22.8,2.8),'rosso'); m.cil((-4.9,20.2,-.9),1.5,1.4,'cromo','y',12); m.cil((-4.9,19.2,-.9),.9,1.0,'acciaio_medio','y',12)
    m.cil((-4.9,16.0,-.9),1.2,2.4,'cromo','y',12); m.cil((-4.9,17.3,-.9),2.0,.4,'acciaio','y',12); m.cil((-4.9,18.0,-.9),.62,1.1,'ottone','y',10); m.cil((-4.9,18.7,-.9),.5,.5,'rame_l','y',10)
    m.b((-2.6,18.4,.2),(.5,6.6,.5),'acciaio_medio',(0,0,-24)); m.cil((-1.25,21.6,.2),1.3,1.3,'polimero','y',10); m.b((-3.4,15.6,.2),(1.6,.6,.6),'acciaio_medio')
    # tramoggia di polvere sopra la pressa
    m.cil((-4.9,24.2,-.6),2.2,2.8,'vetro_p','y',12); m.cil((-4.9,23.7,-.6),1.9,1.7,'polvere_n','y',12); m.cil((-4.9,25.8,-.6),2.4,.5,'acciaio_nero','y',12)
    # vassoio con bossoli, uno pieno e uno da riempire; cartucce finite in fila
    m.bb((-1.6,14.12,-6.6),(2.6,14.9,-3.6),'legno')
    for i in range(4):
        for j in range(3): m.cil((-1.0+i*1.02,15.3,-6.0+j*1.0),.66,1.3,'ottone','y',8); (i+j)%3 and m.cil((-1.0+i*1.02,16.15,-6.0+j*1.0),.5,.5,'rame_l','y',8)
    for i in range(5): m.cil((3.7+i*.75,15.1,-6.2),.62,1.9,'ottone','y',8); m.cil((3.7+i*.75,16.3,-6.2),.46,.7,'rame_l','y',8)
    for i in range(4): m.cil((3.9+i*.9,14.95,-4.2),.8,1.6,'rosso','y',8); m.cil((3.9+i*.9,14.3,-4.2),.86,.4,'ottone','y',8)
    # scatole impilate, bilancia
    m.bb((3.0,14,1.2),(7.4,16.4,4.0),'carta'); m.bb((3.2,16.4,1.4),(7.2,18.6,3.8),'polimero_verde'); m.bb((3.0,14.7,1.12),(7.4,15.5,1.2),'rosso',bordo=False); m.bb((3.8,17.1,1.32),(6.6,17.9,1.4),'ottone',bordo=False)
    m.bb((-1.2,14,-.6),(2.0,14.9,2.0),'acciaio_nero'); m.cil((.4,15.3,.7),.4,.8,'acciaio_medio','y',8); m.cil((.4,15.8,.7),2.4,.2,'cromo','y',12); m.cil((.4,15.98,.7),1.5,.24,'polvere_n','y',10); m.bb((-.6,14.25,-.68),(1.4,14.7,-.6),'verde',bordo=False)
    # pannello con le tabelle dei calibri
    m.bb((-7.9,14,6.9),(7.9,26,7.7),'legno_scuro'); m.bb((-7.9,25.4,6.6),(7.9,26,7.8),'legno'); m.bb((-.4,17.6,6.72),(7.0,24.8,6.9),'carta')
    for i,(h,d) in enumerate(((2.0,.62),(2.6,.7),(3.6,.6),(4.4,.8),(5.4,1.0))): x=.6+i*1.36; m.b((x,18.4+h*.36,6.66),(d,h*.72,.1),'ottone',bordo=False); m.b((x,18.4+h*.72+h*.14,6.66),(d*.72,h*.28,.1),'rame_l',bordo=False)
    for y in(18.0,24.2): m.bb((.0,y,6.68),(6.6,y+.14,6.72),'nero',facce=['north'],bordo=False)
def espositore(m,muro):
    """tavola con due ganci (muro) o basetta con due forcelle: l'arma vera la mostra un'entita' (espositore.py)"""
    if muro:
        m.bb((-7.6,3.6,6.9),(7.6,12.4,8),'legno_scuro'); m.bb((-7.0,4.2,6.5),(7.0,11.8,6.95),'legno'); m.bb((-2.0,4.6,6.38),(2.0,5.5,6.5),'ottone',bordo=False)
        for x in(-4.6,4.6): m.bb((x-.75,5.9,6.2),(x+.75,9.4,6.55),'acciaio_nero'); m.bb((x-.4,6.5,2.9),(x+.4,7.2,6.4),'acciaio_nero'); m.bb((x-.4,6.5,2.5),(x+.4,8.4,3.0),'acciaio_nero'); m.bb((x-.5,7.2,3.0),(x+.5,7.4,6.2),'cuoio'); m.vite(x,8.8,6.2,.5) if False else m.cil((x,8.7,6.14),.55,.12,'acciaio_chiaro','z',8)
    else:
        m.bb((-7.2,0,-3.2),(7.2,1.3,3.2),'legno_scuro'); m.bb((-6.7,1.3,-2.7),(6.7,1.8,2.7),'legno'); m.bb((-2.0,.35,-3.32),(2.0,1.0,-3.2),'ottone',bordo=False)
        for x in(-4.6,4.6):
            m.bb((x-.8,1.8,-1.2),(x+.8,2.3,1.2),'acciaio_nero'); m.bb((x-.4,2.2,-.45),(x+.4,8.6,.45),'acciaio_nero'); m.bb((x-.4,8.5,-1.9),(x+.4,9.2,1.9),'acciaio_nero')
            for s in(1,-1): m.bb((x-.4,8.6,s*1.9-.25),(x+.4,10.4,s*1.9+.25),'acciaio_nero')
            m.bb((x-.5,9.2,-1.6),(x+.5,9.4,1.6),'cuoio')
def bersaglio(m):
    """bersaglio tondo su un telaio di legno; il centro del disco sta a 8.6 pixel da terra"""
    MAT.setdefault('bianco_t',((226,222,210),.10,.15,.10,'polimero')); MAT.setdefault('rosso_t',((186,40,34),.10,.15,.12,'polimero')); MAT.setdefault('giallo_t',((240,196,60),.06,.15,.15,'polimero'))
    for s in(1,-1):
        m.b((s*5.2,7.4,1.6),(1.3,14.9,1.2),'legno_chiaro'); m.b((s*5.2,4.1,3.5),(1.1,8.2,1.0),'legno_chiaro',(26,0,0)); m.bb((s*5.2-.9,0,-1.6),(s*5.2+.9,.9,6.4),'legno'); m.vite(s*5.2+(.65 if s>0 else -.65),2.0,1.6,.5)
    m.bb((-6.4,13.4,.9),(6.4,14.7,2.3),'legno_chiaro'); m.bb((-6.0,2.0,1.0),(6.0,3.1,2.2),'legno_chiaro'); m.cil((0,8.6,.55),13.6,.7,'acciaio_medio','z',16)
    for i,(d,c) in enumerate(((12.9,'bianco_t'),(10.4,'rosso_t'),(7.9,'bianco_t'),(5.4,'rosso_t'),(2.9,'giallo_t'))): m.cil((0,8.6,.16-i*.07),d,.12,c,'z',16)
    for x,y in((-3.6,11.0),(2.1,5.2),(4.2,9.3),(-1.9,8.0)): m.cil((x,y,-.22),.55,.06,'nero','z',8)
BANCHI={'range_target':("Range Target",bersaglio,'metal','#C8C4B8',0,(["PRP","PWP","S S"],{'P':'#planks','R':'minecraft:red_dye','W':'minecraft:iron_ingot','S':'minecraft:stick'})),
 'parts_bench':("Gunsmith Parts Bench",banco_parti,'metal','#5A6470',4,(["III","WTW","WRW"],{'I':'minecraft:iron_ingot','W':'#planks','T':'minecraft:crafting_table','R':'minecraft:redstone'})),
 'assembly_bench':("Weapon Assembly Bench",banco_assemblaggio,'wood','#6B4A30',7,(["ILI","WTW","WCW"],{'I':'minecraft:iron_ingot','L':'minecraft:leather','W':'#planks','T':'minecraft:crafting_table','C':'minecraft:chest'})),
 'mod_bench':("Weapon Mod Bench",banco_modifiche,'metal','#2C4A6C',8,(["IRI","ITI","WCW"],{'I':'minecraft:iron_ingot','R':'minecraft:redstone','W':'#planks','T':'minecraft:crafting_table','C':'minecraft:chest'})),
 'ammo_bench':("Ammunition Lab",banco_munizioni,'wood','#8A6A3C',5,(["CIC","WTW","WGW"],{'C':'minecraft:copper_ingot','I':'minecraft:iron_ingot','W':'#planks','T':'minecraft:crafting_table','G':'minecraft:gunpowder'}))}
# banchi con la finestra di lavoro del gioco: etichetta delle ricette (ricette.py)
DI_LAVORO={'parts_bench':'ucge_parts','ammo_bench':'ucge_ammo','assembly_bench':'ucge_assembly'}; CASELLE_MODS=7; NUOVO="1.26.40"   # formato dei blocchi con un contenitore (dalla 26.70)
def modello_banco(k):
    m=Modello(k); m.info['classe']='banco'; BANCHI[k][1](m); cuoci(m,9,256)
    # i vuoti dell'atlante prendono il colore vicino: da lontano il gioco sfuma la texture e i bordi diventerebbero neri
    t=m.tex; piena=t[...,3]>0; med=t[piena][:,:3].mean(0); rgb=np.where(piena[...,None],t[...,:3],0).astype(np.uint8); pr=piena.astype(np.uint8)
    for _i in range(6):
        k3=np.ones((3,3),np.uint8); nuova=cv2.dilate(pr,k3); g=cv2.dilate(rgb,k3); rgb=np.where(pr[...,None]>0,rgb,np.where(nuova[...,None]>0,g,0)); pr=nuova
    rgb=np.where(pr[...,None]>0,rgb,med); m.tex=np.dstack([rgb,np.full(piena.shape,255)]).astype(np.uint8); return m
def geo_banco(m,k):
    g=esporta_geo(m,f"geometry.arsenale.{k}"); G=g['minecraft:geometry'][0]; cubi=[c for b in G['bones'] for c in b.get('cubes',[])]
    for c in cubi:
        for f in('origin','pivot'):
            if f in c: c[f][1]=r4(c[f][1]-ALT)
    G['bones']=[{"name":"banco","pivot":[0,0,0],"cubes":cubi}]; G['description'].update(visible_bounds_width=3,visible_bounds_height=3,visible_bounds_offset=[0,.9,0]); return g
def scrivi_banchi(BP,RP,J,PNG,lang):
    terr={}; suoni={"format_version":[1,1,0]}; out={}
    for k,(nome,_f,suono,colore,luce,(forma,chiavi)) in BANCHI.items():
        m=modello_banco(k); out[k]=m; J(f"{RP}/models/blocks/{k}.geo.json",geo_banco(m,k)); PNG(f"{RP}/textures/blocks/arsenale/{k}.png",m.tex); terr[f"arsenale_{k}"]={"textures":f"textures/blocks/arsenale/{k}"}; suoni[f"arsenale:{k}"]={"sound":suono}; lang.append((f"tile.arsenale:{k}.name",nome))
        J(f"{BP}/blocks/{k}.json",{"format_version":"1.21.100","minecraft:block":{"description":{"identifier":f"arsenale:{k}","menu_category":{"category":"items"},"traits":{"minecraft:placement_direction":{"enabled_states":["minecraft:cardinal_direction"],"y_rotation_offset":180}}},
          "components":{"minecraft:geometry":f"geometry.arsenale.{k}","minecraft:material_instances":{"*":{"texture":f"arsenale_{k}","render_method":"opaque","ambient_occlusion":0.0}},"minecraft:collision_box":{"origin":[-8,0,-8],"size":[16,14,16]},"minecraft:selection_box":{"origin":[-8,0,-8],"size":[16,16,16]},
            "minecraft:destructible_by_mining":{"seconds_to_destroy":1.5},"minecraft:destructible_by_explosion":{"explosion_resistance":6},"minecraft:light_dampening":0,"minecraft:light_emission":luce,"minecraft:map_color":colore},
          "permutations":[{"condition":f"q.block_state('minecraft:cardinal_direction') == '{d}'","components":{"minecraft:transformation":{"rotation":[0,r,0]}}} for d,r in(('north',0),('west',90),('south',180),('east',-90))]}})
        if k in DI_LAVORO: p=f"{BP}/blocks/{k}.json"; j=json.load(open(p)); j['minecraft:block']['components']["minecraft:crafting_table"]={"table_name":nome,"crafting_tags":[DI_LAVORO[k]]}; J(p,j)
        if k=='mod_bench':
            p=f"{BP}/blocks/{k}.json"; j=json.load(open(p)); j['format_version']=NUOVO; c=j['minecraft:block']['components']; c['minecraft:collision_box']=[c['minecraft:collision_box']]; c['minecraft:block_entity']={"container":{"slot_count":CASELLE_MODS,"title":nome}}; J(p,j)
        if k=='range_target':
            p=f"{BP}/blocks/{k}.json"; b=json.load(open(p)); c=b['minecraft:block']['components']; c['minecraft:collision_box']=c['minecraft:selection_box']={"origin":[-7,0,-7],"size":[14,16,14]}; c['minecraft:destructible_by_mining']={"seconds_to_destroy":.8}; J(p,b)
        J(f"{BP}/recipes/{k}.json",{"format_version":"1.20.10","minecraft:recipe_shaped":{"description":{"identifier":f"arsenale:{k}"},"tags":["crafting_table"],"pattern":forma,"key":{c:({"tag":"minecraft:planks"} if v=='#planks' else {"item":v}) for c,v in chiavi.items()},"unlock":[{"item":"minecraft:iron_ingot"}],"result":{"item":f"arsenale:{k}","count":1}}})
    J(f"{RP}/textures/terrain_texture.json",{"resource_pack_name":"ultimatecraft_guns","texture_name":"atlas.terrain","padding":8,"num_mip_levels":4,"texture_data":terr}); J(f"{RP}/blocks.json",suoni); return out
if __name__=='__main__':
    T=[]
    for k in BANCHI:
        m=modello_banco(k); P=np.array([q.R@(np.array(s)*q.s/2)+q.c for q in m.cubi for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1),(1,1,-1),(-1,-1,1),(1,-1,-1),(-1,1,1))]); print(k,len(m.cubi),'cubi, densita',round(m.dens,2),m.W,P.min(0).round(2),P.max(0).round(2))
        for g in(148,200,20):
            t=Tela(620,700,2); t.disegna(m,M4(euler(24,0,0)@euler(0,g,0),(0,0,0))@M4(None,(0,-13.5,0)),orto=21); T.append(t.fine((196,206,214))[...,::-1])
    cv2.imwrite('/tmp/banchi.png',np.vstack([np.hstack(T[r:r+3]) for r in range(0,len(T),3)]))
