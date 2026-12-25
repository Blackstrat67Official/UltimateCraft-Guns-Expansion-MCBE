"""Oggetti curativi: modelli, posa in mano, animazione d'uso con le due braccia del giocatore, oggetti e ricette.
L'animazione e' disegnata nello spazio della camera (x destra, y su, -z avanti): chiavi dell'oggetto, chiavi della mano sinistra e pezzi che passano da una all'altra."""
from corsa import *; from contextlib import contextmanager; from granate import SIN
from componenti import I,CU,AU,NU,RE,CO,GL,QZ,LE,WO
MAT.update({'garza':((226,218,198),.10,.10,.10,'stoffa'),'garza_o':((198,188,164),.10,.10,.10,'stoffa'),'verde_m':((38,128,84),.08,.25,.25,'polimero'),'borsa':((92,100,66),.16,.15,.10,'polimero'),'borsa_s':((60,66,46),.16,.15,.10,'polimero'),'arancio_m':((214,96,30),.10,.30,.30,'polimero'),
 'ambra_m':((176,92,26),.04,.10,.75,'polimero'),'bianco_m':((232,234,232),.05,.20,.30,'polimero'),'giallo_m':((232,186,40),.06,.25,.35,'polimero'),'blu_m':((52,104,190),.06,.25,.35,'polimero'),'vetro_m':((176,204,212),0,0,.2,'piatto'),'siero':((92,206,96),.03,.05,.8,'piatto'),'rosso_m':((186,36,34),.06,.2,.3,'polimero')})
def croce(m,x,y,z,s,mat='bianco_m',asse='z'):
    a=(s,s*.34,.06); b=(s*.34,s,.06); m.b((x,y,z),a if asse=='z' else (a[0],.06,a[1]),mat,bordo=False); m.b((x,y,z),b if asse=='z' else (b[0],.06,b[1]),mat,bordo=False)
AV=2.95   # lato del giro di benda attorno al braccio, in unita' della camera
@contextmanager
def parte(m,nome,piv,via=(0,0,0)):
    """pezzo nascosto a riposo, modellato lontano dal resto (cosi' l'occlusione non lo scurisce) e riportato a posto dall'animazione"""
    m.info.setdefault('sposta',{})[nome]=np.array(via,float)
    with m.osso(nome,tuple(np.array(piv,float)+np.array(via,float))):
        with m.tr(sposta=via): yield
def girato(f):
    """il lato con lo stemma guarda il giocatore"""
    def g(m):
        with m.tr(rot=(0,180,0)): f(m)
        for b in m.pivot: x,y,z=m.pivot[b]; m.pivot[b]=(-x,y,-z)
        for b,v in m.info.get('sposta',{}).items(): m.info['sposta'][b]=v*[-1,1,-1]
    return g
def m_benda(m):
    m.cil((0,0,0),2.7,2.3,'garza','x',12); m.cil((0,0,0),2.0,2.36,'garza_o','x',12); m.cil((0,0,0),1.3,2.42,'garza','x',12); m.cil((0,0,0),.6,2.48,'garza_o','x',12); m.b((0,-.2,1.35),(2.2,1.9,.12),'garza',(-10,0,0)); m.b((0,-1.2,1.52),(2.2,.12,.2),'garza_o',bordo=False)
    for i in range(4):
        with parte(m,f'giro{i}',(0,0,0),(0,14+5*i,0)): m.b((0,0,0),(AV+.02*i,1.22,AV+.02*i),'garza' if i%2==0 else 'garza_o',(0,0,(-1)**i*3)); 
@girato
def m_kit(m):
    m.bb((-2.7,-2.0,-1.0),(2.7,1.7,1.0),'borsa'); m.bb((-2.78,-2.08,-.7),(2.78,-1.7,.7),'borsa_s'); m.bb((-2.78,1.45,-1.06),(2.78,1.68,1.06),'nero'); m.bb((-1.2,-1.6,-1.32),(1.2,.6,-.96),'borsa_s'); m.b((0,-.45,-1.36),(1.75,1.75,.1),'verde_m'); croce(m,0,-.45,-1.43,1.25); m.b((2.0,-.6,-1.06),(.5,2.2,.14),'borsa_s'); m.b((-2.0,-.6,-1.06),(.5,2.2,.14),'borsa_s')
    m.bb((-2.3,1.0,-.75),(2.3,1.5,.75),'nero')
    with m.osso('coperchio',(0,1.7,1.0)): m.bb((-2.7,1.7,-1.0),(2.7,2.3,1.0),'borsa'); m.bb((-2.76,1.72,-1.1),(2.76,1.95,1.06),'nero'); m.b((0,2.34,0),(2.6,.2,.6),'borsa_s'); m.b((2.4,1.84,-1.18),(.22,.7,.12),'ottone')
    with parte(m,'garza',(-.9,2.0,0),(-6,12,0)): m.b((-.9,1.9,0),(1.7,1.5,.8),'garza'); m.b((-.9,1.9,-.42),(.9,.9,.06),'verde_m',bordo=False)
    with parte(m,'nastro',(1.0,2.0,0),(6,12,0)): m.cil((1.0,1.8,0),1.7,.7,'bianco_m','z',12); m.cil((1.0,1.8,0),.9,.74,'rosso_m','z',12)
@girato
def m_trauma(m):
    m.bb((-3.6,-2.2,-1.2),(3.6,1.5,1.2),'arancio_m'); m.bb((-3.7,-2.3,-1.28),(-3.0,1.5,1.28),'nero_g' if 'nero_g' in MAT else 'nero'); m.bb((3.0,-2.3,-1.28),(3.7,1.5,1.28),'nero_g'); m.b((0,-.45,-1.24),(2.6,2.4,.12),'bianco_m'); croce(m,0,-.45,-1.32,1.8,'verde_m'); m.b((-2.1,-.4,-1.24),(.7,.35,.1),'bianco_m',bordo=False); m.b((2.1,-.4,-1.24),(.7,.35,.1),'bianco_m',bordo=False); m.bb((-3.0,1.0,-1.0),(3.0,1.35,1.0),'nero')
    with m.osso('coperchio',(0,1.5,1.2)): m.bb((-3.6,1.5,-1.2),(3.6,2.5,1.2),'arancio_m'); m.bb((-3.7,1.5,-1.28),(-3.0,2.55,1.28),'nero_g'); m.bb((3.0,1.5,-1.28),(3.7,2.55,1.28),'nero_g'); m.b((0,3.35,0),(3.2,.4,.6),'nero_g'); m.b((-1.5,2.95,0),(.4,.9,.6),'nero_g'); m.b((1.5,2.95,0),(.4,.9,.6),'nero_g'); [m.b((x,1.6,-1.3),(.7,.9,.2),'acciaio_medio') for x in(-1.9,1.9)]
    with parte(m,'sacca',(-1.6,1.6,0),(-8,12,0)): m.b((-1.6,1.7,0),(1.9,2.4,.8),'rosso_m'); m.b((-1.6,1.7,-.43),(1.1,1.2,.06),'bianco_m',bordo=False); m.cil((-1.6,3.1,0),.4,.6,'bianco_m','y',8)
    with parte(m,'penna',(.2,1.6,0),(0,12,0)): m.cil((.2,1.8,0),.7,2.6,'giallo_m','y',12); m.cil((.2,3.2,0),.5,.5,'blu_m','y',12)
    with parte(m,'garza',(1.8,1.6,0),(8,12,0)): m.b((1.8,1.7,0),(1.5,1.7,.9),'garza'); m.b((1.8,1.7,-.47),(.9,.9,.06),'verde_m',bordo=False)
@girato
def m_pillole(m):
    m.cil((0,-.2,0),2.3,3.3,'ambra_m','y',12); m.cil((0,1.6,0),1.7,.6,'ambra_m','y',12); m.cil((0,-.35,0),2.38,1.9,'bianco_m','y',12); m.b((0,-.1,-1.2),(1.3,.35,.06),'rosso_m',bordo=False); [m.b((-.1,-.55-.28*i,-1.2),(1.1,.1,.06),'nero',bordo=False) for i in range(3)]
    with m.osso('tappo',(0,1.9,0)): m.cil((0,2.05,0),2.1,.95,'bianco_m','y',12); [m.b((math.sin(a*D)*1.03,2.05,math.cos(a*D)*1.03),(.16,.8,.1),'garza_o',(0,a,0),bordo=False) for a in range(0,360,30)]
    with parte(m,'pasticca',(0,2.0,0),(0,10,0)): m.b((0,2.1,0),(.55,.3,.3),'bianco_m',(0,20,14)); m.b((.3,2.5,.2),(.5,.3,.3),'rosso_m',(0,-30,-20))
@girato
def m_adrenalina(m):
    m.cil((0,0,0),1.15,4.6,'giallo_m','y',12); m.cil((0,-.2,0),1.2,2.0,'bianco_m','y',12); [m.b((0,-.6+.45*i,-.61),(.6,.14,.05),'nero',bordo=False) for i in range(3)]; m.cil((0,-2.45,0),1.25,.4,'nero_g','y',12); m.cil((0,2.3,0),.9,.5,'arancio_m','y',12); m.b((.62,.6,0),(.12,1.8,.3),'nero_g')
    with parte(m,'ago',(0,2.5,0),(0,10,0)): m.cil((0,2.95,0),.16,1.0,'acciaio_chiaro','y',8)
    with m.osso('tappo',(0,2.2,0)): m.cil((0,3.0,0),1.2,1.5,'blu_m','y',12); m.cil((0,3.85,0),.9,.2,'blu_m','y',12); [m.b((math.sin(a*D)*.6,3.0,math.cos(a*D)*.6),(.12,1.2,.1),'nero_g',(0,a,0),bordo=False) for a in range(0,360,45)]
@girato
def m_siringa(m):
    m.cil((0,.6,0),1.0,3.3,'vetro_m','y',12); m.cil((0,2.45,0),.6,.45,'bianco_m','y',12); m.cil((0,3.3,0),.16,1.4,'acciaio_chiaro','y',8); m.b((0,-1.05,0),(2.0,.2,.8),'bianco_m'); [m.b((0,-.3+.5*i,-.53),(.45,.08,.04),'nero',bordo=False) for i in range(5)]
    with m.osso('liquido',(0,2.1,0)): m.cil((0,.9,0),1.06,2.3,'siero','y',12)
    with m.osso('stantuffo',(0,-1,0)): m.cil((0,-1.6,0),.36,2.2,'bianco_m','y',8); m.cil((0,-2.75,0),1.1,.22,'bianco_m','y',12); m.cil((0,-.45,0),.92,.35,'nero_g','y',12)
SCALA_M=1.0; I_=lambda x,y,z:('i',(-x,y,-z))   # punto dell'oggetto, nelle coordinate del disegno (prima di girarlo)
B0=dict(pos=(4.3,-3.5,-9.6),rot=(8,24,-6))
# id: nome, disegno, descrizione, costo, quanti se ne fanno, pila, effetto, voci del libro, suoni (istante, nome)
MEDICHE={
 'med_bandage':("Field Bandage",m_benda,"Wraps a wound in 3 seconds. Heals 2 hearts.",{'paper':2,'string':1},2,16,{'time':3.0,'heal':4},[["Healing",.25],["Speed",.6]],[[.06,'med_strappo'],[.22,'med_benda'],[.44,'med_benda'],[.66,'med_benda'],[.86,'med_strappo']]),
 'med_kit':("First Aid Kit",m_kit,"Gauze and tape in a belt pouch. Heals 5 hearts in 4 seconds.",{LE:1,'med_bandage':2,'string':1},1,8,{'time':4.0,'heal':10},[["Healing",.55],["Speed",.45]],[[.13,'med_zip'],[.36,'med_strappo'],[.62,'med_benda'],[.88,'med_zip']]),
 'med_trauma':("Trauma Kit",m_trauma,"A field surgery in a case. Full health and 2 extra hearts, but it takes 6 seconds.",{'polymer':2,'med_kit':1,'med_adrenaline':1,AU:1},1,4,{'time':6.0,'heal':40,'absorb':0,'absorbTime':60},[["Healing",1.0],["Speed",.2]],[[.09,'med_scatto'],[.27,'med_strappo'],[.51,'med_iniezione'],[.72,'med_benda'],[.92,'med_scatto']]),
 'med_pills':("Painkillers",m_pillole,"4 extra hearts for a minute and a slow recovery. Good before a fight.",{'polymer':1,'paper':1,'sugar':1,RE:1},2,16,{'time':2.4,'absorb':1,'absorbTime':60,'regen':8},[["Healing",.3],["Speed",.7]],[[.14,'med_tappo'],[.42,'med_pillole'],[.56,'med_pillole'],[.84,'med_tappo']]),
 'med_adrenaline':("Adrenaline Injector",m_adrenalina,"One quick stab: 2 hearts at once, then speed and strong legs for 12 seconds.",{'polymer':1,'steel_ingot':1,'sugar':2,RE:1},2,8,{'time':1.6,'heal':4,'rush':12},[["Healing",.25],["Speed",.95]],[[.16,'med_tappo'],[.5,'med_iniezione']]),
 'med_antitoxin':("Antitoxin Syringe",m_siringa,"Cures poison, wither, blindness and nausea, and keeps poison away for 30 seconds.",{GL:1,NU:2,'brown_mushroom':1,'sugar':1},2,8,{'time':2.8,'heal':2,'cure':30},[["Healing",.15],["Speed",.6]],[[.42,'med_iniezione']]),
}
# ---------------------------------------------------------------- animazioni
FUORI=((-7.0,-12.5,-5.5),(.80,.36,-.48)); V_=np.array
class Uso:
    """k: oggetto (t,pos,rot); s: mano sinistra (t,pos,direzione), pos con 'i' davanti = punto dell'oggetto; pezzi: osso -> passaggi (t, 'fermo'|'mano'|'via'|'braccio'|funzione)"""
    def __init__(u,m,L,k,s,pezzi=None,d=(.05,-1.15,.35),dd=(-.30,.42,-.86),segue=.35,gomito=None):
        u.m,u.L,u.s,u.pezzi,u.d,u.segue=m,L,s,pezzi or {},d,segue; u.gomito=None if gomito is None else V_(gomito,float); u.k=[(0,B0['pos'],B0['rot'],'s')]+[(x+('s',))[:4] for x in k]+[(1,B0['pos'],B0['rot'],'s')]; u.dd=V_(dd); u.G0=u.G(0)
    @staticmethod
    def tratto(K,x):
        for a,b in zip(K,K[1:]):
            if x<=b[0]: w=(x-a[0])/max(b[0]-a[0],1e-6); return a,b,(w if b[-1]=='l' else w*w*(3-2*w))
        return K[-2],K[-1],1.
    def G(u,x):
        a,b,w=u.tratto(u.k,x); q=lambda r:quat(euler(*r)); return M4v(dqua(slerp(q(a[2]),q(b[2]),w)),V_(a[1],float)*(1-w)+V_(b[1],float)*w,[SCALA_M]*3)
    def mani(u,x):
        G=u.G(x); h=(G@np.append(u.d,1.))[:3]; h0=(u.G0@np.append(u.d,1.))[:3]; d0=nrm(u.dd); sp=h0-d0*11; Fd=braccio(h,nrm(h-(sp+(h-h0)*u.segue)+(u.gomito*morbido(x,.05,.2)*morbido(1-x,.03,.15) if u.gomito is not None else 0)),1)
        K=[(0,*FUORI,'s')]+[(z+('s',))[:4] for z in u.s]+[(1,*FUORI,'s')]; a,b,w=u.tratto(K,x); p=lambda c:(G@np.append(c[1],1.))[:3] if c[0]=='i' else V_(c,float)
        return G,Fd,braccio(p(a[1])*(1-w)+p(b[1])*w,nrm(V_(a[2],float)*(1-w)+V_(b[2],float)*w),-1)
    def ossi(u,x):
        """posa di ogni pezzo nello spazio dell'oggetto, None = nascosto"""
        G,_,Fs=u.mani(x); SP=u.m.info.get('sposta',{}); rig=lambda F:M4(sR(F)[0],sR(F)[2]); o={}
        for b,P in u.pezzi.items():
            T=np.eye(4); vis=True
            for i,(t0,modo) in enumerate(P):
                if x<t0-1e-9: break
                fin=min(x,P[i+1][0]) if i+1<len(P) else x; vis=True
                if modo=='fermo': T=np.eye(4)
                elif modo=='via': vis=False
                elif modo=='mano': G1,_,F1=u.mani(t0); G2,_,F2=u.mani(fin); T=inv(G2)@rig(F2)@inv(rig(F1))@G1@T
                elif isinstance(modo,tuple): T=inv(G)@rig(Fs)@M4(None,V_([-1.0,modo[0],0])*SCS)      # sul braccio sinistro, a quell'altezza
                else: T=modo(fin)
            o[b]=T@M4(None,-SP.get(b,np.zeros(3))) if vis else None
        return o
def rot_piv(m,b,r,sp=(0,0,0)): p=V_(m.pivot[b],float); R=euler(*r); return M4(R,p+V_(sp,float)-R@p)
def morbido(x,a,b): w=min(1,max(0,(x-a)/(b-a))); return w*w*(3-2*w)
def uso(k,m):
    L=MEDICHE[k][6]['time']
    if k=='med_bandage':
        A=(.90,.26,-.35); arm=(2.6,-2.4,-10.2); c=V_((-1.0,-3.9,-9.0)); K=[(.10,(3.2,-2.2,-9.4),(6,10,0))]; n=3
        for i in range(n*8+1): a=2*math.pi*i/8; K.append((.18+.60*i/(n*8),tuple(c+V_([1.6-1.5*i/(n*8),2.9*math.cos(a),2.5*math.sin(a)+.2])),(-40*math.cos(a)-15,12,0),'l'))
        K+=[(.84,(1.2,-1.2,-9.2),(-10,10,20)),(.90,(3.4,-1.0,-9.0),(-10,20,34))]
        return Uso(m,L,K,[(.14,arm,A),(.90,arm,A)],{f'giro{i}':[(0,'via'),(.22+.16*i,(-7.4+1.05*i,)),(.93,'via')] for i in range(4)},d=(.6,-1.0,.5),segue=.35)
    if k=='med_kit':
        a=(1.0,-2.7,-9.6); q=(20,-4,-2); S=(.86,.20,-.46); V=(.70,.52,-.50); petto=(-3.4,-9.5,-4.6); P=(.80,.1,-.6)
        cop=lambda x:rot_piv(m,'coperchio',(-104*(morbido(x,.20,.28)-morbido(x,.80,.87)),0,0))
        return Uso(m,L,[(.08,a,q),(.17,(1.0,-2.6,-9.6),(20,-4,3),'s'),(.21,a,q),(.92,a,q)],[(.09,I_(4.1,1.5,-.4),S),(.19,I_(-.6,1.6,-1.3),S),(.26,I_(2.6,4.2,.6),V),(.33,I_(1.6,2.9,-.6),V),(.42,petto,P),(.53,petto,P),(.60,I_(.6,3.1,-.6),V),(.68,petto,P),(.75,petto,P),(.80,I_(2.6,4.4,.6),V),(.86,I_(2.4,2.9,0),S),(.92,I_(4.1,1.5,-.4),S)],
          {'coperchio':[(0,cop)],'garza':[(0,'via'),(.20,'fermo'),(.33,'mano'),(.42,'via')],'nastro':[(0,'via'),(.20,'fermo'),(.60,'mano'),(.68,'via')]},d=(1.9,-1.9,1.2),segue=.2)
    if k=='med_trauma':
        a=(.8,-3.3,-10.6); q=(20,-3,-1); S=(.86,.20,-.46); V=(.70,.52,-.50); petto=(-3.4,-9.5,-4.6); P=(.80,.1,-.6); alto=(-5.2,.4,-10)
        cop=lambda x:rot_piv(m,'coperchio',(-112*(morbido(x,.12,.19)-morbido(x,.87,.93)),0,0))
        return Uso(m,L,[(.05,a,q),(.95,a,q)],[(.06,I_(3.0,1.7,-1.9),S),(.10,I_(-.4,1.7,-2.1),S),(.17,I_(3.2,4.6,.4),V),(.23,I_(2.4,3.4,-.7),V),(.29,alto,(.50,.72,-.48)),(.40,(-5.2,.7,-10),(.50,.72,-.48)),(.45,petto,P),(.50,I_(.8,3.6,-.7),V),(.55,petto,P),(.61,petto,P),(.67,I_(-.6,3.3,-.7),V),(.73,petto,P),(.82,petto,P),(.87,I_(3.2,4.8,.4),V),(.93,I_(-.4,1.7,-2.1),S)],
          {'coperchio':[(0,cop)],'sacca':[(0,'via'),(.12,'fermo'),(.23,'mano'),(.45,'via')],'penna':[(0,'via'),(.12,'fermo'),(.50,'mano'),(.55,'via')],'garza':[(0,'via'),(.12,'fermo'),(.67,'mano'),(.73,'via')]},d=(2.7,-2.1,1.4),segue=.2)
    if k=='med_pills':
        a=(2.0,-2.7,-9.6); S=(.90,.18,-.40); T_=I_(1.7,1.7,-.3); K=[(.08,a,(10,8,0)),(.13,a,(10,8,7)),(.17,a,(10,8,-4)),(.24,a,(10,8,0)),(.34,(.9,-1.9,-6.6),(96,0,6))]
        for i in range(6): K.append((.38+.04*i,(.9,-1.9+(.5 if i%2 else -.1),-6.4),(104 if i%2 else 92,0,6)))
        K+=[(.68,a,(10,8,0)),(.90,a,(10,8,0))]
        return Uso(m,L,K,[(.08,T_,S),(.13,T_,(.84,-.12,-.52)),(.17,T_,(.84,.40,-.36)),(.24,(-3.8,-4.0,-9.6),(.78,.34,-.52)),(.64,(-3.8,-4.2,-9.6),(.78,.34,-.52)),(.74,T_,(.84,.40,-.36)),(.82,T_,(.84,-.12,-.52)),(.86,T_,S)],
          {'tappo':[(0,'fermo'),(.17,'mano'),(.74,'fermo')],'pasticca':[(0,'via'),(.30,lambda x:M4(None,(0,1.2*max(0,math.sin((x-.36)*60)),0))),(.58,'via')]},d=(.2,-.9,1.0))
    if k=='med_adrenaline':
        a=(2.0,-2.6,-9.6); S=(.90,.14,-.42); T_=I_(1.4,3.0,-.2); giu=(2.6,-3.6,-9.2)
        return Uso(m,L,[(.10,a,(10,6,6)),(.18,a,(10,6,6)),(.34,(3.0,1.4,-8.8),(10,0,168)),(.44,giu,(4,0,172)),(.47,(2.6,-3.3,-9.2),(4,0,172)),(.70,(2.6,-3.4,-9.2),(4,0,170)),(.80,(3.4,-2.4,-9.2),(6,4,90))],
          [(.11,T_,S),(.18,T_,S),(.27,(-3.6,-2.4,-9.8),(.80,.30,-.52)),(.40,(-7,-10,-7),(.80,.30,-.52))],{'tappo':[(0,'fermo'),(.18,'mano'),(.40,'via'),(.985,'fermo')],'ago':[(0,'via'),(.44,'fermo'),(.985,'via')]},d=(.1,-.6,1.0),segue=.15)
    A=(.94,.12,-.32); arm=(4.0,-4.0,-10.4); pt=V_((-.2,-3.1,-9.0)); giu=(-14,0,146); ax=euler(*giu)@V_([0,1.,0]); su=pt-ax*4.1; via=pt-ax*6.6
    st=lambda x:M4(None,(0,1.9*morbido(x,.46,.68),0))
    return Uso(m,L,[(.12,(2.6,-1.8,-9.4),(6,0,8)),(.20,(2.6,-1.6,-9.4),(6,0,8)),(.34,tuple(via),giu),(.42,tuple(su),giu),(.72,tuple(su),giu),(.80,tuple(via),giu)],[(.30,arm,A),(.80,arm,A)],{'stantuffo':[(0,st)],'liquido':[(0,'fermo')]},d=(.1,-1.2,.9),segue=.1)
def prepara(k): m=Modello(k); MEDICHE[k][1](m); m.info.update(classe='medica',id=k); m.pivot.setdefault('mano_s',(0,0,0)); smussa(m,.12,.4); return m
def pose_m(): return {'fp':cam2arma(B0['rot'],B0['pos'],SCALA_M),'tp':tp((0,-1.6,-1.2),s=1.0)}
def istanti(u,passo=.055):
    t={0.,1.}|{x[0] for x in u.k}|{x[0] for x in u.s}|{x[0] for P in u.pezzi.values() for x in P if x[0]<1}; t=sorted(t); o=[]
    for a,b in zip(t,t[1:]): n=max(1,math.ceil((b-a)*u.L/passo)); o+=[a+(b-a)*i/n for i in range(n)]
    return o+[1.]
TP_M={'med_bandage':{'rightarm':[(0,(0,0,0)),(.15,(-50,-38,0)),(.3,(-68,-44,0)),(.45,(-48,-34,0)),(.6,(-68,-44,0)),(.8,(-48,-34,0)),(1,(0,0,0))],'leftarm':[(0,(0,0,0)),(.15,(-62,34,0)),(.88,(-62,34,0)),(1,(0,0,0))]},
 'borsa':{'rightarm':[(0,(0,0,0)),(.1,(-48,-28,0)),(.92,(-48,-28,0)),(1,(0,0,0))],'leftarm':[(0,(0,0,0)),(.1,(-58,30,0)),(.3,(-58,30,0)),(.42,(-30,44,0)),(.54,(-58,30,0)),(.68,(-30,44,0)),(.86,(-58,30,0)),(1,(0,0,0))]},
 'med_pills':{'rightarm':[(0,(0,0,0)),(.1,(-52,-30,0)),(.24,(-52,-30,0)),(.36,(-104,-34,0)),(.6,(-108,-34,0)),(.7,(-52,-30,0)),(.9,(-52,-30,0)),(1,(0,0,0))],'leftarm':[(0,(0,0,0)),(.1,(-56,34,0)),(.26,(-40,10,0)),(.66,(-40,10,0)),(.76,(-56,34,0)),(.9,(-56,34,0)),(1,(0,0,0))]},
 'med_adrenaline':{'rightarm':[(0,(0,0,0)),(.14,(-60,-24,0)),(.34,(-92,-6,0)),(.46,(-26,-14,0)),(.7,(-26,-14,0)),(1,(0,0,0))],'leftarm':[(0,(0,0,0)),(.12,(-58,34,0)),(.3,(-30,0,0)),(1,(0,0,0))]},
 'med_antitoxin':{'rightarm':[(0,(0,0,0)),(.2,(-70,-20,0)),(.42,(-58,-40,0)),(.75,(-58,-40,0)),(1,(0,0,0))],'leftarm':[(0,(0,0,0)),(.3,(-60,32,0)),(.8,(-60,32,0)),(1,(0,0,0))]}}
def anima(k,m,u=None,TPk=None):
    """posa base delle braccia, animazione del giocatore, animazione dei pezzi in prima e terza persona"""
    u=u or uso(k,m); P=pose_m(); G0,Fd,Fs=u.mani(0); C0=canali(G0,Fd,Fs,P['fp']); S=[]; X=[]; B={}
    def a_(x,prev):
        G,Fd,Fs=u.mani(x); C=canali(G,Fd,Fs,P['fp'])
        for b in C: C[b]['rot']=vicino(C[b]['rot'],prev[b]['rot'])
        return C,G,Fd,Fs
    def mondo(C):   # dai canali alle tre matrici, come fa il gioco
        F=M4v(euler(*(C['rightarm']['rot']+BASE_ROT)),C['rightarm']['pos']+PIV_D+BASE_POS,C0['rightarm']['scala']); return F,F@M4v(euler(*C['rightitem']['rot']),C['rightitem']['pos']+REL+V_([0,0,-1.]),C0['rightitem']['scala']),M4v(euler(*C['leftarm']['rot']),C['leftarm']['pos']+PIV_S,C0['leftarm']['scala'])
    prove=V_([[0,0,0,1],[0,-9,0,1.],[3,0,0,1]]).T; pila=istanti(u)[::-1]; prev=C0; ult=None
    while pila:   # dove l'interpolazione fra due fotogrammi staccherebbe una mano, se ne aggiunge uno in mezzo
        x=pila[-1]; q=a_(x,prev)
        if ult is not None and (x-ult)*u.L>.0022:
            xm=(x+ult)/2; M=mondo(a_(xm,prev)[0]); N=mondo({b:{c:(q[0][b][c]+prev[b][c])/2 for c in('pos','rot')} for b in q[0]})
            if max(np.abs((i-j)@prove).max() for i,j in zip(M,N))>(.22 if (x-ult)*u.L>.009 else 3): pila.append(xm); continue
        pila.pop(); prev=q[0]; ult=x; X.append(x); S.append((x*u.L,{b:{c:q[0][b][c]-C0[b][c] for c in('pos','rot')} for b in C0},*q[1:]))
    f=lambda t:f"{t:.3f}" if t else "0.0"; salti={b:{x[0] for x in Q if 0<x[0]<1 and not callable(x[1])} for b,Q in u.pezzi.items()}
    for b,Q in u.pezzi.items():
        o={'position':{},'rotation':{},'scale':{}}; pv=V_(m.pivot[b],float); pr=np.zeros(3); O=[(x,u.ossi(x)[b]) for x in X]; ult=None
        for i,(x,T) in enumerate(O):
            vis=T is not None; T=T if vis else (ult if ult is not None else np.eye(4)); r=vicino(deuler(T[:3,:3]),pr); pr=r; p=T[:3,:3]@pv+T[:3,3]-pv; t=f(x*u.L)
            if x in salti[b]:   # passaggio: tiene la posa di prima fino a un attimo prima
                tp0=f(x*u.L-.004); v0=O[i-1][1] is not None; T1=O[i-1][1] if v0 else np.eye(4)
                if vis!=v0:
                    r1=vicino(deuler(T1[:3,:3]),pr); p1=T1[:3,:3]@pv+T1[:3,3]-pv
                    if v0: o['position'][tp0]=[r4(-p[0]),r4(p[1]),r4(p[2])]; o['rotation'][tp0]=[r4(-r[0]),r4(-r[1]),r4(r[2])]; o['scale'][tp0]=[1.,1.,1.]
                    else: o['scale'][tp0]=[0.,0.,0.]
            if vis or i in(0,len(O)-1): o['position'][t]=[r4(-p[0]),r4(p[1]),r4(p[2])]; o['rotation'][t]=[r4(-r[0]),r4(-r[1]),r4(r[2])]
            o['scale'][t]=[1.,1.,1.] if vis else [0.,0.,0.]
            if vis: ult=T
        for c in o: o[c]=dict(sorted(o[c].items(),key=lambda z:float(z[0])))
        if k=='med_antitoxin' and b=='liquido': o={'scale':{f(x*u.L):[1.,r4(1-.96*morbido(x,.46,.68)),1.] for x in X}}
        B[b]=o
    TPk=TPk or TP_M.get(k,TP_M['borsa']); parti={'uso_fp':{"loop":"hold_on_last_frame","animation_length":u.L,"bones":B},'uso_tp':{"loop":"hold_on_last_frame","animation_length":u.L,"bones":{b:{"scale":[0.,0.,0.]} for b,Q in u.pezzi.items() if Q[0][1]=='via'} or {"corpo":{"rotation":[0.,0.,0.]}}}}
    return C0,anim_delta(S,u.L,False,TPk),parti,S,u
def visibile(m):
    """copia senza i pezzi nascosti a riposo, per icone e riquadro"""
    n=Modello(m.nome); n.__dict__.update(m.__dict__); n.cubi=[q for q in m.cubi if q.bone not in m.info.get('sposta',{})]; return n
def scrivi_mediche(BP,RP,J,PNG,oggetto,icona,lang,attaccabile,presa_anim,giocatore,A_):
    mod={}; P=pose_m()
    for k,(nome,_d,_t,_c,_n,pila,cfg,_v,_s) in MEDICHE.items():
        m=prepara(k); cuoci(m,22,256); C,an,parti,_S,u=anima(k,m); g={'presa':presa_anim(m,P,C),'uso':an}
        giocatore(k,{**g,**corsa(m,P,dict(d=u.d,dd=tuple(u.dd),s=SIN['s'],ds=SIN['ds']))[0]})
        attaccabile(k,m,{'fp':{"loop":True,"bones":{"radice":A_(P['fp'])}},'tp':{"loop":True,"bones":{"radice":A_(P['tp'])}}},{'riposo':fermo_m(u),**parti},'medica'); mod[k]=visibile(m)
        lang.append((f"item.arsenale.{k}.name",nome)); PNG(f"{RP}/textures/items/arsenale/{k}.png",icona(mod[k],euler(0,0,-20 if k in('med_adrenaline','med_antitoxin','med_pills') else 0)@euler(18,0,0)@euler(0,-28,0)))
        oggetto(k,{"minecraft:max_stack_size":pila,"minecraft:hand_equipped":True,"minecraft:tags":{"tags":["arsenale:braccia"]},"minecraft:interact_button":"action.arsenale.cura","minecraft:use_modifiers":{"use_duration":72000,"movement_modifier":1.0,"emit_vibrations":False},"minecraft:cooldown":{"category":"arsenale:cura","duration":0.01,"type":"use"}})
    return mod
def fermo_m(u):   # a riposo: solo i pezzi nascosti in partenza
    return {"loop":True,"bones":{b:{"scale":[0.,0.,0.]} for b,Q in u.pezzi.items() if Q[0][1]=='via'} or {"rinculo":{"scale":[1.,1.,1.]}}}
def immagine(m,u,x,lab=''):
    import vedi_braccia as VB; G,Fd,Fs=u.mani(x); O=ossi_T(m,np.eye(4),{},0); q=u.ossi(x); O.update({b:(T if T is not None else M4(None,(0,0,80))) for b,T in q.items()})
    if u.m.info['id']=='med_antitoxin': pv=V_(m.pivot['liquido'],float); S_=np.diag([1,1-.96*morbido(x,.46,.68),1.]); O['liquido']=M4(S_,pv-S_@pv)
    tl=Tela(VB.W,VB.H,2); tl.disegna(m,G,fov=70.25,ossi=O); tl.disegna(VB.PEL,np.eye(4),fov=70.25,ossi={'d':Fd,'s':Fs}); a=tl.fine(); al=a[...,3:]/255.; bg=np.zeros((VB.H,VB.W,3)); bg[:VB.H//2]=(140,190,235); bg[VB.H//2:]=(105,150,90); im=(a[...,:3]*al+bg*(1-al)).astype(np.uint8)[...,::-1].copy(); cv2.putText(im,lab,(6,16),0,.45,(20,20,20),1,cv2.LINE_AA); return im
if __name__=='__main__':
    import sys; from vedi_braccia import griglia
    if sys.argv[1]=='modelli':
        T=[]
        for k in MEDICHE:
            m=prepara(k); cuoci(m,26,256); u=uso(k,m); O=ossi_T(m,np.eye(4),{},0); O.update({b:(t if t is not None else M4(None,(0,0,-900))) for b,t in u.ossi(0).items()}); t=Tela(366,300,3); t.disegna(m,M4(euler(16,0,0)@euler(0,-26,0),(0,-.2,0)),orto=38,ossi=O); im=t.fine((104,112,122))[...,::-1].copy(); n=MEDICHE[k][0]; (w,_h),_b=cv2.getTextSize(n,0,.5,1); cv2.putText(im,n,((366-w)//2,284),0,.5,(245,245,245),1,cv2.LINE_AA); T.append(im)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[:3]),np.hstack(T[3:])]))
    else:
        T=[]
        for k in sys.argv[1].split(','):
            m=prepara(k); cuoci(m,14,256); u=uso(k,m); xs=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else (0,.1,.18,.28,.36,.46,.56,.66,.76,.84,.9,.96); T+=[immagine(m,u,x,f'{k} {x}') for x in xs]
        griglia(T,4,sys.argv[2]); a=cv2.imread(sys.argv[2]); cv2.imwrite(sys.argv[2],cv2.resize(a,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
