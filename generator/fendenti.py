"""Colpi delle armi bianche, disegnati nello spazio della camera (x destra, y su, z negativo = avanti).
Ogni chiave: (tempo, mano, direzione della lama, direzione del filo). La rotazione e' interpolata per quaternioni, le braccia seguono la mano da una spalla fissa."""
from braccia import *
DUE_MANI={'katana':-3.5,'templare':-3.2,'ascia':-4.4,'maglio':-5.2,'alabarda':-7.0,'mazza_chiodata':-2.6,'falce':-6.6}
def orto(lama,filo):
    y=nrm(lama); z=-nrm(np.array(filo,float)-np.dot(filo,y)*y); return np.stack([np.cross(y,z),y,z],1)
def quat(R):
    w=math.sqrt(max(0,1+R[0,0]+R[1,1]+R[2,2]))/2
    if w>1e-3: return np.array([w,(R[2,1]-R[1,2])/(4*w),(R[0,2]-R[2,0])/(4*w),(R[1,0]-R[0,1])/(4*w)])
    i=int(np.argmax(np.diag(R))); j,k=(i+1)%3,(i+2)%3; s=math.sqrt(max(1e-9,1+R[i,i]-R[j,j]-R[k,k]))*2; q=np.zeros(4); q[1+i]=s/4; q[0]=(R[k,j]-R[j,k])/s; q[1+j]=(R[j,i]+R[i,j])/s; q[1+k]=(R[k,i]+R[i,k])/s; return q
def dqua(q): w,x,y,z=q/np.linalg.norm(q); return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def slerp(a,b,u):
    d=np.dot(a,b)
    if d<0: b=-b;d=-d
    if d>.9995: return a*(1-u)+b*u
    t=math.acos(d); return (math.sin((1-u)*t)*a+math.sin(u*t)*b)/math.sin(t)
# ritmo: 'c' carica (rallenta alla fine), 'f' fendente (accelera), 's' seguito (frena), 'r' rientro
EAS={'c':lambda u:1-(1-u)**2.2,'f':lambda u:u**1.7,'s':lambda u:1-(1-u)**2.4,'r':lambda u:u*u*(3-2*u)}
COLPI={
 # spade: diagonale da destra, rovescio da sinistra, montante sopra la testa
 'spada1':(.46,[(.16,(6.8,-1.40,-10.2),(.55,.78,.30),(-.55,.10,-.83),'c'),(.32,(0.6,-3.60,-13),(-.50,.22,-.84),(-.80,-.52,.28),'f'),(.46,(-5.6,-5.50,-10.8),(-.93,-.28,-.22),(-.28,-.92,.20),'s'),(.60,(-6.2,-6.10,-10.4),(-.96,-.22,.02),(-.2,-.95,.2),'s'),(1,None,None,None,'r')]),
 'spada2':(.46,[(.18,(-5.4,-3.40,-10),(-.88,.44,.16),(.42,.20,-.88),'c'),(.34,(2.2,-3.40,-13.2),(.18,.32,-.93),(.97,.02,.22),'f'),(.48,(8.2,-4.60,-10.2),(.93,.26,-.24),(.30,-.30,.90),'s'),(.62,(8.4,-4.20,-10),(.95,.20,-.10),(.2,-.3,.93),'s'),(1,None,None,None,'r')]),
 'spada3':(.52,[(.24,(3.4,0.57,-9.6),(.10,.62,.78),(.0,.78,-.62),'c'),(.40,(1.6,-2.60,-13.4),(-.05,.42,-.90),(0,-.90,-.42),'f'),(.52,(0.6,-6.30,-12),(-.10,-.42,-.90),(0,-.90,.42),'s'),(.66,(0.6,-6.70,-11.6),(-.12,-.46,-.88),(0,-.88,.46),'s'),(1,None,None,None,'r')]),
 # coltelli: taglio corto, rovescio, stoccata
 'lama1':(.30,[(.18,(6.6,-1.80,-9),(.35,.80,.10),(-.60,.10,-.80),'c'),(.42,(-1,-3.60,-11.5),(-.70,.30,-.64),(-.70,-.50,.50),'f'),(.58,(-4.6,-4.80,-9.8),(-.94,-.10,-.30),(-.2,-.9,.3),'s'),(1,None,None,None,'r')]),
 'lama2':(.30,[(.20,(-4.4,-3.40,-9),(-.85,.50,.05),(.40,.20,-.88),'c'),(.44,(3,-3.20,-11.8),(.30,.30,-.90),(.94,-.05,.32),'f'),(.60,(7,-4.20,-9.6),(.92,.25,-.28),(.3,-.3,.9),'s'),(1,None,None,None,'r')]),
 'lama3':(.34,[(.24,(5.8,-4.20,-6.8),(-.10,.12,-.98),(0,-.99,-.12),'c'),(.46,(1.2,-3.00,-15.4),(-.12,.14,-.98),(0,-.99,-.14),'f'),(.60,(1.3,-3.10,-15),(-.12,.14,-.98),(0,-.99,-.14),'s'),(1,None,None,None,'r')]),
 # pesanti: spallata, rovescio largo, mazzata dall'alto
 'pesante1':(.62,[(.28,(8.6,-0.80,-9.4),(.72,.60,.34),(-.60,.20,-.78),'c'),(.46,(1,-4.40,-13.2),(-.42,.16,-.89),(-.88,-.30,.36),'f'),(.58,(-6.4,-6.30,-11),(-.95,-.20,-.24),(-.24,-.60,.76),'s'),(.70,(-7,-6.70,-10.6),(-.98,-.14,.10),(-.1,-.7,.7),'s'),(1,None,None,None,'r')]),
 'pesante2':(.62,[(.28,(-6.4,-4.00,-9.6),(-.86,.40,.32),(.50,.24,-.83),'c'),(.46,(2.6,-4.00,-13.4),(.20,.20,-.96),(.97,-.10,.20),'f'),(.58,(9,-4.80,-10.4),(.95,.12,-.28),(.28,-.40,.87),'s'),(.70,(9.2,-5.20,-10.2),(.97,.08,-.12),(.2,-.4,.9),'s'),(1,None,None,None,'r')]),
 'pesante3':(.70,[(.32,(3,0.99,-9.2),(.04,.50,.86),(0,.86,-.50),'c'),(.48,(1.4,-2.40,-13.6),(-.04,.40,-.92),(0,-.92,-.40),'f'),(.56,(0.6,-7.50,-12.6),(-.06,-.30,-.95),(0,-.95,.30),'s'),(.72,(0.6,-7.30,-12.6),(-.06,-.24,-.97),(0,-.97,.24),'s'),(1,None,None,None,'r')]),
 # aste: due affondi e una falciata
 'asta1':(.50,[(.24,(6.4,-4.60,-6.4),(-.16,.20,-.97),(0,-.97,-.20),'c'),(.42,(1.8,-3.80,-15),(-.14,.16,-.98),(0,-.98,-.16),'f'),(.56,(2,-3.90,-14.6),(-.14,.16,-.98),(0,-.98,-.16),'s'),(1,None,None,None,'r')]),
 'asta2':(.62,[(.28,(8.4,-3.20,-9),(.80,.44,-.10),(-.40,.10,-.90),'c'),(.48,(1.2,-4.40,-12.6),(-.40,.10,-.91),(-.90,-.20,.38),'f'),(.60,(-5.4,-5.50,-10.8),(-.94,-.06,-.32),(-.3,-.4,.86),'s'),(1,None,None,None,'r')]),
 # mosse speciali
 'scatto':(.70,[(.26,(7.8,-4.20,-7.8),(.80,.10,.60),(-.55,-.30,-.78),'c'),(.40,(0.4,-3.40,-14),(-.46,.20,-.86),(-.86,-.24,.42),'f'),(.50,(-7.6,-1.60,-11),(-.95,.28,-.10),(-.1,.3,.95),'s'),(.72,(-8,-1.40,-10.6),(-.92,.36,.10),(0,.3,.95),'s'),(1,None,None,None,'r')]),
 'giro':(.85,[(.20,(9,-3.60,-8.8),(.88,.34,.34),(-.40,.10,-.90),'c'),(.36,(0.6,-4.60,-13),(-.30,.14,-.94),(-.94,-.12,.30),'f'),(.46,(-7.6,-5.20,-10),(-.98,.04,-.18),(-.18,-.20,.96),'f'),(.60,(8.6,-4.50,-10),(.94,.10,-.32),(-.30,-.10,-.94),'r'),(.72,(-1,-4.60,-12.8),(-.52,.06,-.85),(-.84,-.20,.50),'f'),(.82,(-7,-5.50,-10.4),(-.96,-.16,-.22),(-.2,-.5,.84),'s'),(1,None,None,None,'r')]),
 'onda':(.95,[(.36,(2.4,1.41,-9),(0,.30,.95),(0,.95,-.30),'c'),(.46,(1.2,-1.60,-13.6),(-.03,.46,-.89),(0,-.89,-.46),'f'),(.52,(0.4,-8.70,-13),(-.04,-.46,-.88),(0,-.88,.46),'f'),(.56,(0.4,-7.90,-13),(-.04,-.38,-.92),(0,-.92,.38),'s'),(.74,(0.4,-8.10,-12.8),(-.04,-.40,-.91),(0,-.91,.40),'s'),(1,None,None,None,'r')]),
 'affondo':(.72,[(.28,(7.4,-4.80,-4.8),(-.16,.18,-.97),(0,-.97,-.18),'c'),(.42,(1,-3.20,-17),(-.10,.14,-.98),(0,-.98,-.14),'f'),(.62,(1,-3.30,-16.8),(-.10,.14,-.98),(.98,0,-.10),'s'),(1,None,None,None,'r')]),
 'fuoricampo':(.80,[(.34,(9.6,-0.60,-8),(.62,.62,.48),(-.60,.10,-.80),'c'),(.48,(1.6,-4.20,-13.6),(-.20,.10,-.97),(-.97,.0,.20),'f'),(.60,(-7.4,-1.00,-10.4),(-.86,.48,-.14),(-.2,.0,.98),'s'),(.74,(-7.8,-0.40,-10),(-.74,.62,.24),(.2,.0,.97),'s'),(1,None,None,None,'r')]),
 'sanguina':(.60,[(.14,(6.8,-1.60,-8.8),(.40,.80,.10),(-.60,.10,-.80),'c'),(.30,(-2.4,-4.00,-11.8),(-.78,.24,-.58),(-.62,-.50,.60),'f'),(.40,(-4.8,-4.20,-10),(-.94,.10,-.30),(.30,.10,-.95),'s'),(.56,(4.4,-2.60,-12),(.52,.36,-.77),(.84,-.10,.52),'f'),(.68,(7.6,-2.00,-10),(.90,.40,-.14),(.2,-.2,.96),'s'),(1,None,None,None,'r')]),
}
# il danno arriva al tocco: nei colpi normali il caricamento e' breve
for _n,(_L,_K) in list(COLPI.items()):
    if _n[-1].isdigit(): _a=_K[0][0]; _f=lambda t,a=_a:t*.5 if t<=a else a*.5+(t-a)*(1-a*.5)/(1-a); COLPI[_n]=(_L,[(round(_f(k[0]),4),)+k[1:] for k in _K])
COLPI['mietitura']=(.95,COLPI['giro'][1])
SERIE={'coltello':'lama','artiglio':'lama','machete':'spada','katana':'spada','templare':'spada','ascia':'pesante','mazza_ferrata':'pesante','maglio':'pesante','alabarda':'asta','mazza_chiodata':'pesante','piede_di_porco':'spada','falce':'asta','sciabola':'spada'}
def combo(id):
    s=SERIE[id]
    return ['asta1','asta2','asta1'] if id=='alabarda' else ['asta2','pesante2','asta2'] if id=='falce' else [s+str(i) for i in(1,2,3)]
def presa_mischia(m):
    pr=presa(m); id=m.info['id']
    if id in DUE_MANI: pr=dict(pr,s=(0,DUE_MANI[id],0),ds=(.50,.36,-.79))
    return pr
def braccia_mischia(m,G,G0,pr):
    """le braccia girano attorno a una spalla che segue solo in parte la mano"""
    o=[]
    for k,dk,lato in(('d','dd',1),('s','ds',-1)):
        if pr[k] is None: o.append(None); continue
        h0=(G0@np.append(pr[k],1.))[:3]; h=(G@np.append(pr[k],1.))[:3]; d0=nrm(pr[dk]); sp=h0-d0*11; d=nrm(h-(sp+(h-h0)*.35)); o.append(braccio(h,d,lato))
    return o
def fotogrammi(m,P,nome,passo=.028):
    L,K=COLPI[nome]; G0=G_cam(P['fp']); pr=presa_mischia(m); R0,s0,t0=sR(G0); q0=quat(R0); chiavi=[(0.,np.array(t0),q0,'r')]
    for t,h,b,e,ea in K: chiavi.append((t*L,np.array(t0),q0,ea) if h is None else (t*L,np.array(h,float),quat(orto(b,e)),ea))
    Fd,Fs=braccia_mischia(m,G0,G0,pr); C0=canali(G0,Fd,Fs,P['fp']); prev=C0; out=[]
    T=[]
    for a,b in zip(chiavi,chiavi[1:]): n=max(1,math.ceil((b[0]-a[0])/passo)); T+=[(a,b,i/n) for i in range(n)]
    T.append((chiavi[-2],chiavi[-1],1.))
    def posa_a(a,b,u):
        w=EAS[b[3]](u); G=M4v(dqua(slerp(a[2],b[2],w)),a[1]*(1-w)+b[1]*w,s0); Fd,Fs=braccia_mischia(m,G,G0,pr); return G,Fd,Fs,canali(G,Fd,Fs,P['fp'])
    def rif(C,prev):
        for k in C: C[k]['rot']=vicino(C[k]['rot'],prev[k]['rot'])
        return C
    prove=np.array([[0,0,0,1],[0,12,0,1.]]).T; Q0=inv(T_di(P['fp']))
    def da_canali(C): 
        F=M4v(euler(*(C['rightarm']['rot']+BASE_ROT)),C['rightarm']['pos']+PIV_D+BASE_POS,C0['rightarm']['scala']); I=F@M4v(euler(*C['rightitem']['rot']),C['rightitem']['pos']+REL+np.array([0,0,-1.]),C0['rightitem']['scala']); return VISTA@I@T_di(P['fp'])
    lista=[(a,b,u) for a,b,u in T]; tt=lambda e:e[0][0]+(e[1][0]-e[0][0])*e[2]; i=0; giri=0
    G,Fd,Fs,C=posa_a(*lista[0]); C=rif(C,C0); buoni=[(tt(lista[0]),C,G,Fd,Fs)]
    for e in lista[1:]:
        pila=[e]
        while pila:
            e1=pila[-1]; t0_,Cp,*_=buoni[-1]; G,Fd,Fs,C=posa_a(*e1); C=rif(C,Cp); t1_=tt(e1); med=None
            if t1_-t0_>.0075 and len(pila)<4:
                tm=(t0_+t1_)/2; k=next(k for k in range(len(chiavi)-1) if chiavi[k][0]<=tm<=chiavi[k+1][0]+1e-9); em=(chiavi[k],chiavi[k+1],(tm-chiavi[k][0])/(chiavi[k+1][0]-chiavi[k][0])); Gm=posa_a(*em)[0]
                Cm={b_:{c:(C[b_][c]+Cp[b_][c])/2 for c in('pos','rot')} for b_ in C}
                if np.abs((da_canali(Cm)-Gm)@prove).max()>.45: med=em
            if med: pila.append(med)
            else: buoni.append((t1_,C,G,Fd,Fs)); pila.pop()
    out=[(t,{k:{'pos':C[k]['pos']-C0[k]['pos'],'rot':C[k]['rot']-C0[k]['rot']} for k in C},G,Fd,Fs) for t,C,G,Fd,Fs in buoni]
    # l'ultimo fotogramma torna alla posa base: niente giri interi residui
    for k in out[-1][1]:
        res=out[-1][1][k]['rot']
        m.info.setdefault('giri',{})[nome]=m.info.get('giri',{}).get(nome,0) or bool(np.abs(res).max()>1)
    return out,L
def base_mischia(m,P): G0=G_cam(P['fp']); Fd,Fs=braccia_mischia(m,G0,G0,presa_mischia(m)); return G0,Fd,Fs,canali(G0,Fd,Fs,P['fp'])
# terza persona: rotazioni dei due bracci e del busto (formato Bedrock), tempi in frazione della durata
_d=lambda *k:[(t,v) for t,v in k]
TPM={'spada1':{'rightarm':_d((0,(0,0,0)),(.18,(-120,30,10)),(.36,(-62,-46,0)),(.56,(-16,-62,0)),(1,(0,0,0))),'body':_d((0,(0,0,0)),(.18,(0,16,0)),(.42,(0,-22,0)),(1,(0,0,0)))},
 'spada2':{'rightarm':_d((0,(0,0,0)),(.18,(-74,-62,0)),(.36,(-72,20,0)),(.54,(-58,58,0)),(1,(0,0,0))),'body':_d((0,(0,0,0)),(.18,(0,-18,0)),(.42,(0,20,0)),(1,(0,0,0)))},
 'spada3':{'rightarm':_d((0,(0,0,0)),(.25,(-168,0,6)),(.42,(-70,-8,0)),(.56,(-18,-12,0)),(1,(0,0,0))),'body':_d((0,(0,0,0)),(.25,(-6,6,0)),(.48,(12,-6,0)),(1,(0,0,0)))},
 'asta1':{'rightarm':_d((0,(0,0,0)),(.24,(-10,24,0)),(.42,(-66,-10,0)),(.58,(-64,-10,0)),(1,(0,0,0))),'body':_d((0,(0,0,0)),(.24,(0,24,0)),(.42,(0,-20,0)),(1,(0,0,0)))}}
def tp_di(n):
    if n in('scatto','sanguina'): return TPM['spada1']
    if n in('giro','mietitura'): return {'rightarm':_d((0,(0,0,0)),(.18,(-84,60,0)),(.42,(-80,-70,0)),(.60,(-80,60,0)),(.82,(-70,-66,0)),(1,(0,0,0))),'body':_d((0,(0,0,0)),(.18,(0,30,0)),(.42,(0,-40,0)),(.6,(0,34,0)),(.82,(0,-34,0)),(1,(0,0,0)))}
    if n in('onda','pesante3'): return TPM['spada3']
    if n in('affondo','lama3'): return TPM['asta1']
    if n=='fuoricampo': return TPM['spada1']
    return TPM[{'lama1':'spada1','lama2':'spada2','pesante1':'spada1','pesante2':'spada2','asta2':'spada1'}.get(n,n)]
# polso in terza persona: senza, l'arma resta ad angolo retto col braccio e gli affondi sembrano colpi dati di piatto
POLSO={'spada1':((0,0),(.18,-12),(.36,58),(.56,56),(1,0)),'spada2':((0,0),(.18,74),(.36,84),(.54,78),(1,0)),'spada3':((0,0),(.25,-14),(.42,66),(.56,60),(1,0)),'asta1':((0,0),(.24,46),(.42,98),(.58,96),(1,0)),'giro':((0,0),(.18,84),(.82,84),(1,0))}
def polso_di(n,due):
    tp=tp_di(n); k=next((q for q in TPM if TPM[q] is tp),'giro'); g=0 if due else 20
    return [(t,(v-g if v>30 else v,0,0)) for t,v in POLSO[k]]
def anim_colpo(m,P,nome):
    S,L=fotogrammi(m,P,nome); tp=dict(tp_di(nome)); due=m.info['id'] in DUE_MANI; tp['rightitem']=polso_di(nome,due)
    if due: tp['leftarm']=[(t,(v[0],v[1]*.8+(26 if 0<t<1 else 0),0)) for t,v in tp['rightarm']]
    S=[(t,{**C,**({} if due else {'leftarm':{'pos':np.zeros(3),'rot':np.zeros(3)}}),'body':{'pos':np.zeros(3),'rot':np.zeros(3)}}) for t,C,*_ in S]
    return anim_delta(S,L,False,tp)
