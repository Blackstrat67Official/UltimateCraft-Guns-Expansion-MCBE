"""Corsa in prima persona: l'arma si abbassa di traverso davanti al petto e dondola col passo; le mani restano sull'impugnatura.
Tre animazioni per ogni oggetto in mano: corsa_su (entrata), corsa (ciclo di due passi), corsa_via (uscita)."""
from fendenti import *
CICLO=.60; SU,VIA=.22,.16
# spostamento e rotazione rispetto alla posa normale (spazio dell'arma: x destra, y su, -z avanti), ampiezza del dondolio
POSE_C={'arco':((-.8,-1.8,1.4),(-16,18,30),.9),'lunga':((-1.6,-1.7,1.2),(16,50,-12),1.0),'corta':((-1.2,-1.3,.6),(20,44,-10),1.0),'pistola':((-1.6,-.7,2.0),(44,16,6),.9),'pesante':((-1.0,-1.6,1.4),(-12,24,-6),.8),
 'canna':((-1.2,-2.2,1.2),(24,34,-10),1.0),'spalla':((-.6,-1.6,1.0),(12,16,-4),.8),'lama':((1.0,-1.8,1.8),(-24,0,-16),1.15),'due_mani':((.6,-1.6,1.4),(-10,8,14),1.0),'coltello':((.6,-1.4,1.6),(-30,10,-10),1.2),'mano':((.4,-1.5,1.6),(-10,0,-8),1.3)}
STILE={'bow35':'arco','bow55':'arco','bow70':'arco','bow90':'arco','rl7':'spalla','gl6':'canna','stub12':'canna','ft2':'pesante','lmg7':'pesante','motosega':'pesante','coltello':'coltello','artiglio':'coltello'}
def stile(m):
    I=m.info; id=I['id']; c=I['classe']
    if id in STILE: return STILE[id]
    if c=='pistola' or c=='pesante': return c
    if c=='lunga': return 'corta' if id in ARMI_FUOCO and ARMI_FUOCO[id][1]=='mitragliette' else 'lunga'
    return 'due_mani' if id in DUE_MANI else 'lama' if c=='mischia' else 'mano'
def onda(k,u):   # un ciclo = due passi: il busto oscilla di lato una volta, su e giu' due
    s,c2=math.sin(2*math.pi*u),math.cos(4*math.pi*u); return np.array([.95*s,-.55*c2,.35*c2])*k,np.array([2.6*c2,5.0*s,-5.5*s])*k
def corsa(m,P,pr=None):
    """{nome: animazione}; pr: punti di presa diversi (granate e oggetti curativi)"""
    p,r,k=POSE_C[stile(m)]; G0=G_cam(P['fp']); lama=pr is None and m.info['classe']=='mischia' and m.info['id']!='motosega'
    if lama: q=presa_mischia(m); mani=lambda G:braccia_mischia(m,G,G0,q)
    else: mani=lambda G:stato(m,G,pr=pr)
    C0=canali(G0,*mani(G0),P['fp']); passo_=lambda G,prev:_rif(canali(G,*mani(G),P['fp']),prev)
    def _rif(C,prev):
        for b in C: C[b]['rot']=vicino(C[b]['rot'],prev[b]['rot'])
        return C
    def giro(L,n,f):
        prev=C0; out=[]
        for i in range(n+1): u=i/n; w,(dp,dr)=f(u); G=G0@T_di(dict(pos=(np.array(p)+dp)*w,rot=(np.array(r)+dr)*w)); prev=passo_(G,prev); out.append((L*u,{b:{c:prev[b][c]-C0[b][c] for c in('pos','rot')} for b in prev},G,*mani(G)))
        return out
    m_=lambda u:u*u*(3-2*u); S1=giro(SU,6,lambda u:(m_(u),onda(k,0))); S2=giro(CICLO,12,lambda u:(1,onda(k,u))); S3=[(VIA*i/5,x) for i,x in enumerate([S1[round(6*(1-i/5))][1] for i in range(6)])]
    return {'corsa_su':anim_delta(S1,SU,"hold_on_last_frame"),'corsa':anim_delta(S2,CICLO,True),'corsa_via':anim_delta(S3,VIA,False)},S1,S2
if __name__=='__main__':
    from vedi_braccia import *; T=[]
    for i in sys.argv[1].split(','):
        m=arma_modello(i); cuoci(m,8); P=pose(m); _,S1,S2=corsa(m,P)
        for S,j in((S1,3),(S2,0),(S2,3),(S2,9)): x=S[j]; T.append(scena(m,x[2],x[3],x[4],lab=f'{i} {x[0]:.2f}'))
    griglia(T,4,sys.argv[2])
