"""Rivestimenti (skin). Ogni rivestimento ha i suoi colori per ogni materiale: la texture viene ridipinta con quelli, sulle stesse UV,
quindi grana, occlusione, usura e incisioni restano. Vale per le armi e per i modificatori montati.
Un'arma rivestita e' un oggetto a parte: arsenale:<arma>[_m<4 cifre>]_s<numero>."""
import contextlib
from lib import MAT, CHIARO, SETA
from componenti import I, CO, NU
def _nero():
    # scuri che tendono al nero, ma diversi tra loro: acciaio brunito, polimero opaco, ebano, cuoio nero
    C={'acciaio':(47,49,54),'acciaio_nero':(36,38,42),'acciaio_medio':(55,58,63),'acciaio_chiaro':(66,69,75),'cromo':(62,65,71),'ottone':(53,50,46),'rame':(60,49,43),'bronzo':(50,45,40),
     'polimero':(33,34,36),'polimero_grigio':(42,44,47),'polimero_sabbia':(46,47,50),'polimero_verde':(39,41,41),'zigrino':(31,32,34),'zigrino_sabbia':(40,41,43),'zigrino_verde':(35,37,37),
     'legno':(46,42,43),'legno_scuro':(37,33,34),'legno_chiaro':(53,49,49),'legno_zigrino':(40,36,37),'gomma':(29,29,31),'rosso':(96,27,26),'verde':(40,92,52),'arancio':(74,53,42),'bianco':(98,99,102),
     'lama_katana':(70,73,80),'ambra':(45,41,40),'lama':(64,67,73),'lama_scura':(45,47,51),'filo':(116,121,129),'cuoio':(41,37,35),'cuoio_nero':(33,30,29),'corda':(52,48,44),'seta':(24,25,29),'ruggine':(56,49,45),
     'tela':(44,44,46),'oliva_s':(41,43,40),'blu_o':(36,42,52)}
    F={'filo':1.0}; out={}
    for k,c in C.items():
        if k not in MAT: continue   # materiali dei modificatori, se non sono caricati
        b=MAT[k]; out[k]=(c,b[1],min(1.3,b[2]*F.get(k,1.45)),b[3],b[4])
    return out
# numero: nome, colori, incisioni, rombi dell'impugnatura, oggetto (nome, descrizione, costo)
RIVESTIMENTI={1:{'nome':"All Black",'mat':_nero,'chiaro':.62,'grandi':{'rosso':(50,38,38),'arancio':(46,45,46),'bianco':(70,71,74),'verde':(38,46,40)},'seta':(72,73,78),'oggetto':'coat_black','oggetto_nome':"All Black Coating",'testo':"Blued steel, matte polymer and ebony. Covers the attachments too.",'costo':{'black_dye':2,CO:1,NU:2}}}
@contextlib.contextmanager
def colori(n,m=None):
    r=RIVESTIMENTI[n]; vecchi=dict(MAT); c,s=CHIARO[0],SETA[0]; MAT.update(r['mat']())
    if m is not None:   # un accento di colore resta se e' piccolo; se e' il colore principale di un pezzo grande si scurisce anche quello
        A={}
        for q in m.cubi: a=q.s[0]*q.s[1]+q.s[1]*q.s[2]+q.s[0]*q.s[2]; A[q.mat]=A.get(q.mat,0)+a
        tot=sum(A.values()); MAT.update({k:(v,*MAT[k][1:]) for k,v in r['grandi'].items() if A.get(k,0)>tot*.04})
    CHIARO[0]=r['chiaro']; SETA[0]=r['seta']
    try: yield
    finally: MAT.clear(); MAT.update(vecchi); CHIARO[0],SETA[0]=c,s
def rivesti(m,n):
    """texture del modello gia' cotto, ridipinta"""
    uv=[dict(q.uv) for q in m.cubi]
    with colori(n,m): t=m.pittura()
    assert uv==[dict(q.uv) for q in m.cubi]; return t
@contextlib.contextmanager
def vestito(m,n):
    t=m.tex; m.tex=rivesti(m,n)
    try: yield m
    finally: m.tex=t

# ---- oggetto: bomboletta di vernice per armi
def bomboletta(m):
    m.cil((0,3.1,0),3.0,6.2,'polimero','y',12); m.cil((0,.15,0),3.16,.3,'acciaio_medio','y',12); m.cil((0,6.3,0),3.16,.3,'acciaio_medio','y',12); m.cil((0,6.75,0),2.3,.6,'acciaio','y',12); m.cil((0,7.5,0),1.5,1.0,'nero','y',12); m.cil((0,7.55,0),1.46,1.0,'polimero_grigio','y',12); m.b((0,7.7,.76),(.5,.36,.12),'bianco')
    m.cil((0,3.5,0),3.06,2.6,'zigrino','y',12); m.cil((0,2.05,0),3.08,.22,'rosso','y',12); m.cil((0,4.95,0),3.08,.22,'rosso','y',12)
