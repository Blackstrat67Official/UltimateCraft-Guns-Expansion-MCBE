"""Rivestimenti (skin). Ogni rivestimento ha i suoi colori per ogni materiale: la texture viene ridipinta con quelli, sulle stesse UV,
quindi grana, occlusione, usura e incisioni restano. Vale per le armi e per i modificatori montati.
Un'arma rivestita e' un oggetto a parte: arsenale:<arma>[_m<4 cifre>]_s<numero>."""
import contextlib, numpy as np
from lib import MAT, CHIARO, SETA, MOTIVO, rumore
from componenti import I, CO, NU, DI, RE, QZ
def _nero():
    # scuri che tendono al nero, ma diversi tra loro: acciaio brunito, polimero opaco, ebano, cuoio nero
    C={'acciaio':(47,49,54),'acciaio_nero':(36,38,42),'acciaio_medio':(55,58,63),'acciaio_chiaro':(66,69,75),'cromo':(62,65,71),'ottone':(53,50,46),'rame':(60,49,43),'bronzo':(50,45,40),
     'polimero':(33,34,36),'polimero_grigio':(42,44,47),'polimero_sabbia':(46,47,50),'polimero_verde':(39,41,41),'zigrino':(31,32,34),'zigrino_sabbia':(40,41,43),'zigrino_verde':(35,37,37),
     'legno':(46,42,43),'legno_scuro':(37,33,34),'legno_chiaro':(53,49,49),'legno_zigrino':(40,36,37),'gomma':(29,29,31),'rosso':(96,27,26),'verde':(40,92,52),'arancio':(74,53,42),'bianco':(98,99,102),
     'lama_katana':(70,73,80),'ambra':(45,41,40),'lama':(64,67,73),'lama_scura':(45,47,51),'filo':(116,121,129),'cuoio':(41,37,35),'cuoio_nero':(33,30,29),'corda':(52,48,44),'seta':(24,25,29),'ruggine':(56,49,45),
     'tela':(44,44,46),'tan_c':(45,45,48),'bianco_p':(54,56,60),'rame_l':(58,50,46),'giallo_g':(58,54,46),'verde_g':(40,43,40),'carbonio':(32,33,36),'oliva_s':(41,43,40),'blu_o':(36,42,52),'oliva_a':(42,44,42),'camo_a':(50,48,46),'anod_b':(40,46,58),'anod_t':(40,52,54),'corda_a':(74,72,68),'corda_s':(36,35,34),'noce':(44,40,41),'acciaio_an':(52,54,58),'verde_t':(38,40,41),'pietra_f':(34,33,34),'rosso_f':(74,30,28)}
    F={'filo':1.0}; out={}
    for k,c in C.items():
        if k not in MAT: continue   # materiali dei modificatori, se non sono caricati
        b=MAT[k]; out[k]=(c,b[1],min(1.3,b[2]*F.get(k,1.45)),b[3],b[4])
    return out
# ---- motivi: colore in base alla posizione sul modello, cosi' il disegno continua da un pezzo all'altro
hexa=lambda L:np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in L.split()],float)
DISEGNATI={'acciaio','acciaio_medio','polimero','polimero_grigio','polimero_sabbia','polimero_verde','legno','legno_scuro','legno_chiaro','tela','oliva_s','lama','lama_scura','lama_katana','cuoio','cuoio_nero','corda','tan_c','bianco_p','rosso_f','ruggine','oliva_a','camo_a','anod_b','anod_t','noce','acciaio_an','verde_t'}
P_T,P_E,P_W=hexa('a51c20 7d1418 1b181a'),hexa('150e22 2c1948 4c2878 35d6b0 d468e0'),hexa('24261d 48502f 6d683f 583e28')
def tigre(P):   # strisce nere che si assottigliano, con un'ombra rosso scuro sul bordo
    w=rumore(P,.42,.42,.30)*2-1; s=np.sin(P[:,2]*1.55+np.abs(P[:,1])*.9+np.abs(P[:,0])*.5+w*3.4); t=.38+.55*(rumore(P,.55,.9,.55)-.5); return P_T[np.where(s>t+.0,2,np.where(s>t-.24,1,0))]
def ender(P):   # viola profondo a macchie, crepe turchesi interrotte e qualche scintilla
    k=rumore(P,.55,.55,.55)+.35*(rumore(P,2.2,2.2,2.2)-.5); c=P_E[np.digitize(k,(.42,.6))]; e=.05; n=rumore(P,.8,.8,.8); g=np.abs(rumore(P+e,.8,.8,.8)-n)/e+.12
    v=(np.abs(n-.5)/g<.046)&(rumore(P,.38,.38,.38)>.42); c=np.where(v[:,None],P_E[3],c); return np.where((rumore(P,5.5,5.5,5.5)>.905)[:,None],P_E[4],c)
def bosco(P): k=rumore(P,.42,.6,.34)+.3*(rumore(P,1.1,1.1,1.1)-.5); q=rumore(P+40,.52,.7,.46); return np.where((q>.645)[:,None],P_W[3],P_W[np.digitize(k,(.40,.58))])
def neon(P):   # circuito: nero blu con piste ciano e magenta che girano ad angolo retto, e qualche piazzola
    u,v=P[:,2]*1.15+P[:,0]*.21,P[:,1]*1.35+P[:,0]*1.1; c=P_N[(rumore(P,.7,.7,.7)>.56).astype(int)]; L=.075
    ru,rv=np.round(u),np.round(v); h=lambda a,b,s:_caso(np.stack([a,b,a*0+s],1))
    o=(np.abs(v-rv)<L)&(h(np.floor(u/2.0),rv,3.)>.44); w=(np.abs(u-ru)<L)&(h(ru,np.floor(v/1.0),7.)>.60); d=np.hypot(u-ru,v-rv); pz=(d<.20)&(h(ru,rv,11.)>.72); m=h(rv,rv*0,5.)>.62
    vicino_=((np.abs(v-rv)<L*2.6)&(h(np.floor(u/2.0),rv,3.)>.44))|((np.abs(u-ru)<L*2.6)&(h(ru,np.floor(v/1.0),7.)>.60)); c=np.where(vicino_[:,None],c*.6+np.where(m[:,None],P_N[3],P_N[2])*.22,c); acc=o|w|pz; return np.where(acc[:,None],np.where((m&o)[:,None],P_N[3],P_N[2]),c)
def koi(P):   # porcellana bianca con macchie arancio e nere, come la carpa; un filo d'oro attorno all'arancio
    k=rumore(P,.36,.44,.27)+.16*(rumore(P,1.3,1.3,1.3)-.5); q=rumore(P+57,.42,.5,.34)+.14*(rumore(P+9,1.5,1.5,1.5)-.5); s=np.floor(P[:,2]*2.2+.5*(np.floor(P[:,1]*2.2)%2)); c=np.repeat(P_K[:1],len(P),0)*(1-.035*(s%2))[:,None]
    c=np.where((k>.535)[:,None],P_K[2],c); c=np.where((k>.555)[:,None],P_K[1]*(.93+.14*np.clip((k-.555)*6,0,1))[:,None],c); return np.where((q>.655)[:,None],P_K[3],c)
P_N,P_K=hexa('11131d 191c2a 2ee6ee f03cc0'),hexa('ece7dc e4551f d9ab52 20212a')
_caso=lambda K:(lambda x:x-np.floor(x))(np.sin(K@np.array([127.1,311.7,74.7]))*43758.5453)
def _tinta(c1,c2,c3,filo,cromo=None):
    """colori dei materiali senza disegno, che fanno da contorno: c1 dettagli, c2 parti scure, c3 metalli chiari"""
    C={'acciaio_nero':c2,'acciaio_chiaro':c3,'cromo':cromo or c1,'ottone':c3,'rame':c3,'rame_l':c3,'bronzo':c3,'zigrino':c2,'zigrino_sabbia':c2,'zigrino_verde':c2,'legno_zigrino':c2,'gomma':(29,29,31),'arancio':c1,'verde_g':c1,'ambra':c1,'filo':filo,'seta':c2,'carbonio':c2}
    out={k:(c,*MAT[k][1:]) for k,c in C.items() if k in MAT}
    for k in DISEGNATI:
        if k in MAT: b=MAT[k]; out[k]=(c1,b[1],b[2],b[3],b[4])
    return out
# numero: nome, colori, incisioni, rombi dell'impugnatura, disegno, scura (icone schiarite), bomboletta (corpo, fascia), oggetto (nome, descrizione, costo)
MAT.update({'vern_r':((165,28,32),.08,.2,.4,'polimero'),'vern_v':((76,40,120),.08,.2,.4,'polimero'),'vern_t':((53,214,176),.0,.1,.3,'piatto'),'vern_b':((72,80,47),.08,.2,.3,'polimero'),'vern_m':((88,62,40),.08,.2,.3,'polimero'),'vern_n':((22,24,36),.05,.2,.4,'polimero'),'vern_c':((46,230,238),.0,.0,.3,'piatto'),'vern_k':((236,231,220),.05,.15,.4,'polimero'),'vern_o':((228,85,31),.05,.15,.4,'polimero')})
RIVESTIMENTI={1:{'nome':"All Black",'mat':_nero,'chiaro':.62,'seta':(72,73,78),'grandi':{'rosso':(50,38,38),'arancio':(46,45,46),'bianco':(70,71,74),'verde':(38,46,40),'rosso_f':(48,38,38)},'scura':True,'latta':('polimero','rosso'),'oggetto':'coat_black','oggetto_nome':"All Black Coating",'testo':"Blued steel, matte polymer and ebony. Covers the attachments too.",'costo':{'black_dye':2,CO:1,NU:2}},
 2:{'nome':"Crimson Tiger",'mat':lambda:_tinta((112,24,28),(37,34,36),(84,80,84),(196,176,178),(150,40,44)),'chiaro':.9,'seta':(176,40,44),'grandi':{'rosso':(150,30,34),'bianco':(60,56,58)},'motivo':tigre,'latta':('vern_r','nero'),'oggetto':'coat_crimson','oggetto_nome':"Crimson Tiger Coating",'testo':"Deep red with black stripes. Covers the attachments too.",'costo':{'red_dye':2,'black_dye':1,NU:2}},
 3:{'nome':"Ender",'mat':lambda:_tinta((58,34,88),(28,22,38),(86,66,118),(150,232,212),(74,46,112)),'chiaro':.9,'seta':(53,190,160),'grandi':{'rosso':(150,60,170),'bianco':(96,80,124),'arancio':(60,36,92)},'motivo':ender,'latta':('vern_v','vern_t'),'oggetto':'coat_ender','oggetto_nome':"Ender Coating",'testo':"Dark purple with bright teal cracks. Covers the attachments too.",'costo':{'ender_pearl':1,'black_dye':1,NU:2}},
 4:{'nome':"Woodland",'mat':lambda:_tinta((72,76,48),(45,46,40),(84,86,76),(176,180,170)),'chiaro':.85,'seta':(112,108,72),'grandi':{'rosso':(88,62,40),'bianco':(112,112,96),'arancio':(88,62,40)},'motivo':bosco,'latta':('vern_b','vern_m'),'oggetto':'coat_woodland','oggetto_nome':"Woodland Coating",'testo':"Classic forest camouflage. Covers the attachments too.",'costo':{'green_dye':2,CO:1,NU:2}},
 5:{'nome':"Neon Circuit",'mat':lambda:_tinta((30,33,48),(20,22,32),(62,70,96),(120,240,246),(44,50,72)),'chiaro':.95,'seta':(46,200,210),'grandi':{'rosso':(200,44,160),'bianco':(70,76,100),'arancio':(40,46,66)},'motivo':neon,'latta':('vern_n','vern_c'),'oggetto':'coat_neon','oggetto_nome':"Neon Circuit Coating",'testo':"Midnight black with cyan and magenta circuit lines. Covers the attachments too.",'costo':{RE:2,'black_dye':1,NU:2}},
 6:{'nome':"Koi",'mat':lambda:_tinta((214,205,188),(46,42,46),(212,172,92),(244,240,232),(206,198,182)),'chiaro':.9,'seta':(206,84,40),'grandi':{'rosso':(206,72,32),'bianco':(232,227,216),'arancio':(222,88,36)},'motivo':koi,'latta':('vern_k','vern_o'),'oggetto':'coat_koi','oggetto_nome':"Koi Coating",'testo':"White porcelain with orange and ink patches and a thread of gold. Covers the attachments too.",'costo':{'orange_dye':2,QZ:1,NU:2}}}
@contextlib.contextmanager
def colori(n,m=None):
    r=RIVESTIMENTI[n]; vecchi=dict(MAT); c,s=CHIARO[0],SETA[0]; MAT.update(r['mat']())
    if m is not None:   # un accento di colore resta se e' piccolo; se e' il colore principale di un pezzo grande si scurisce anche quello
        A={}
        for q in m.cubi: a=q.s[0]*q.s[1]+q.s[1]*q.s[2]+q.s[0]*q.s[2]; A[q.mat]=A.get(q.mat,0)+a
        tot=sum(A.values()); MAT.update({k:(v,*MAT[k][1:]) for k,v in r['grandi'].items() if A.get(k,0)>tot*.04})
    CHIARO[0]=r['chiaro']; SETA[0]=r['seta']; MOTIVO[0]=(DISEGNATI|{k for k in('cromo','arancio','acciaio_chiaro','rosso','bianco','verde_g','lama_katana') if m is not None and A.get(k,0)>tot*.09},r['motivo']) if 'motivo' in r else None
    try: yield
    finally: MAT.clear(); MAT.update(vecchi); CHIARO[0],SETA[0]=c,s; MOTIVO[0]=None
def rivesti(m,n):
    """texture del modello gia' cotto, ridipinta; si conserva perche' serve piu' volte"""
    if n in m.info.setdefault('rivestite',{}): return m.info['rivestite'][n]
    uv=[dict(q.uv) for q in m.cubi]
    with colori(n,m): t=m.pittura()
    assert uv==[dict(q.uv) for q in m.cubi]; m.info['rivestite'][n]=t; return t
@contextlib.contextmanager
def vestito(m,n):
    t=m.tex; m.tex=rivesti(m,n)
    try: yield m
    finally: m.tex=t

# ---- oggetto: bomboletta di vernice per armi
def bomboletta(m,corpo='polimero',fascia='rosso'):
    m.cil((0,3.1,0),3.0,6.2,corpo,'y',12); m.cil((0,.15,0),3.16,.3,'acciaio_medio','y',12); m.cil((0,6.3,0),3.16,.3,'acciaio_medio','y',12); m.cil((0,6.75,0),2.3,.6,'acciaio','y',12); m.cil((0,7.5,0),1.5,1.0,'nero','y',12); m.cil((0,7.55,0),1.46,1.0,'polimero_grigio','y',12); m.b((0,7.7,.76),(.5,.36,.12),'bianco')
    m.cil((0,3.5,0),3.06,2.6,'zigrino','y',12); m.cil((0,2.05,0),3.08,.22,fascia,'y',12); m.cil((0,4.95,0),3.08,.22,fascia,'y',12)
