"""animazioni: dict bone->{pos,rot,scala}, spazio modello, tempi in secondi. Le stringhe 'k*' vengono scalate con la mira."""
from anim import *
from dati import *
def tesa(m,u):
    """pezzi dell'arco con la corda tesa di u (0 ferma, 1 piena): i flettenti si piegano, le camme girano, le due meta' della corda si allungano fino alla cocca"""
    a=m.info['arco']; z=a['zs']+(a['zd']-a['zs'])*u; A={}; g=4.5*max(u,0)
    for n,s in(('a',1),('b',-1)):
        A['limbo_'+n]={'rot':(s*g,0,0)}; p=np.array(m.pivot['camma_'+n]); q=np.array(m.pivot['limbo_'+n]); dd=euler(s*g,0,0)@(p-q)+q-p; A['camma_'+n]={'rot':(s*155*u,0,0),'pos':tuple(dd)}
        L0=abs(s*a['yt']-a['y0']); dy=L0+s*dd[1]; dz=z-a['zs']-dd[2]; A['corda_'+n]={'rot':(-s*math.degrees(math.atan2(dz,dy)),0,0),'pos':tuple(dd),'scala':(1.0,math.hypot(dy,dz)/L0,1.0)}
    A['freccia']={'pos':(0,0,z-a['zs'])}; return A
def chiavi_arco(m,K):
    """K: [(istante, tensione)] -> canali dei pezzi"""
    A={}
    for t,u in K:
        for b,ch in tesa(m,u).items():
            for c,v in ch.items(): A.setdefault(b,{}).setdefault(c,[]).append((round(t,4),v))
    return A
def tendi(m,d):
    L=SPECIALI[m.info['id']]['tensione']*.05; a=m.info['arco']; K=[(L*x,u) for x,u in((0,0),(.12,.05),(.3,.24),(.5,.52),(.68,.78),(.84,.94),(1,1))]; A=chiavi_arco(m,K); dz=a['zd']-a['zs']
    A['mano_s']={'pos':[(t,(0,0,dz*u)) for t,u in K]}; A['rinculo']={'rot':[(0,(0,0,0)),(L*.5,(1.2,0,1.0)),(L,(0,0,0))],'pos':[(0,(0,0,0)),(L,(0,0,-.5))]}; return A,L
def scocca(m,d):   # solo le braccia: la corda se n'e' andata e la mano torna avanti
    a=m.info['arco']; dz=a['zd']-a['zs']; return {'mano_s':{'pos':[(0,(0,0,dz)),(.05,(-.6,.3,dz+1.2)),(.16,(-.5,-.2,dz*.8)),(.34,(0,0,0))]},'rinculo':{'rot':[(0,(0,0,0)),(.05,(2.2,0,-1)),(.16,(-3.4,0,2)),(.34,(0,0,0))],'pos':[(0,(0,0,-.5)),(.05,(0,0,.9)),(.34,(0,0,0))]}},.34
def sparo(m,d):
    if m.info.get('arco'): return {'mano_s':scocca(m,d)[0]['mano_s'],'rinculo':scocca(m,d)[0]['rinculo'],'fiamma':{'scala':[(0,0.0),(.05,0.0)]}},.34
    I=m.info; k=d[13]; cad=d[3]*.05; auto=d[4]; pist=I['classe']=='pistola'
    dur=max(cad,.05) if auto else min(max(.22,cad*.95),1.3); q=min(.04,dur*.35)
    ind=(1.5 if pist else 1.1)*k**.5; su=(5.0 if pist else 2.0)*k**.75
    A={'rinculo':{'pos':[(0,(0,0,0)),(q,(0,.12*k,ind)),(min(dur,.2 if not auto else dur),(0,0,0))],'rot':[(0,(0,0,0)),(q,(su,0,0)),(min(dur,.24 if not auto else dur),(0,0,0))]},
       'fiamma':{'scala':[(0,1.0),(min(.05,dur*.5),.75),(min(.055,dur*.6),0.0)],'rot':[(0,(0,0,0)),(.05,(0,0,40))]},
       'grilletto':{'rot':[(0,(-14,0,0)),(dur*.8,(0,0,0))]}}
    if auto: A['rinculo']['rot']=[(0,(su*.35,.0,0)),(q,(su,.5,0)),(dur,(su*.35,0,0))]; A['rinculo']['pos']=[(0,(0,0,ind*.3)),(q,(0,0,ind)),(dur,(0,0,ind*.3))]
    ossi={x.bone for x in m.cubi}
    if I.get('girevole'):
        c=I['corsa']; A['carrello']={'rot':[(0,(0,0,0)),(.35,(0,0,0)),(.45,(0,0,50)),(.85,(0,0,50)),(.95,(0,0,0))],'pos':[(0,(0,0,0)),(.45,(0,0,0)),(.6,(0,0,c)),(.7,(0,0,c)),(.85,(0,0,0))]}
        A['rinculo']['rot']+= [(.4,(3,0,-4)),(.8,(3,0,-4)),(1.0,(0,0,0))]; A['mano_d']={'pos':[(0,(0,0,0)),(.3,(0,0,0)),(.42,(1.4,2.2,1.6)),(.6,(1.4,2.2,1.6+c)),(.7,(1.4,2.2,1.6+c)),(.85,(1.4,2.2,1.6)),(1.0,(0,0,0))]}; dur=max(dur,1.1)
    elif 'pompa' in ossi:
        c=I['pompa']; A['pompa']={'pos':[(0,(0,0,0)),(.25,(0,0,0)),(.4,(0,0,c)),(.5,(0,0,c)),(.65,(0,0,0))]}; A['rinculo']['rot']+=[(.38,(4,0,0)),(.6,(1,0,0)),(.75,(0,0,0))]; dur=.85
    elif 'leva' in ossi:
        A['leva']={'rot':[(0,(0,0,0)),(.16,(0,0,0)),(.32,(-62,0,0)),(.4,(-62,0,0)),(.55,(0,0,0))]}; A['mano_d']={'pos':[(.16,(0,0,0)),(.32,(0,-1.6,-1.8)),(.4,(0,-1.6,-1.8)),(.55,(0,0,0))]}; A['cane']={'rot':[(0,(30,0,0)),(.3,(30,0,0)),(.36,(0,0,0))]}; dur=.65
    elif I['corsa'] and 'carrello' in ossi:
        A['carrello']={'pos':[(0,(0,0,0)),(q,(0,0,I['corsa'])),(min(dur,.12) if not auto else dur*.9,(0,0,0))]}
    if 'tamburo' in ossi: A['tamburo']={'rot':[(0,(0,0,0)),(.12,(0,0,60))]}; A['cane']={'rot':[(0,(-30,0,0)),(.05,(30,0,0)),(.2,(0,0,0))]}; 
    if I['id']=='xb4': dur=.3; A['caricatore']={'pos':[(0,(0,0,0)),(.03,(0,0,-30)),(.031,(0,-60,0)),(dur,(0,-60,0))]}; A['corda']={'pos':[(0,(0,0,0)),(.03,(0,0,-9.6)),(.07,(0,0,-8.7)),(.11,(0,0,-9.4)),(dur,(0,0,-9.2))]}; A['rinculo']['rot']=[(0,(0,0,0)),(.04,(1.6,0,0)),(dur,(0,0,0))]; A['rinculo']['pos']=[(0,(0,0,0)),(.04,(0,0,.5)),(dur,(0,0,0))]
    if I['id']=='rl7': A['caricatore']={'pos':[(0,(0,-60,0)),(dur,(0,-60,0))]}; A['rinculo']['rot']=[(0,(0,0,0)),(.05,(5,0,0)),(dur,(0,0,0))]; A['rinculo']['pos']=[(0,(0,0,0)),(.05,(0,.3,1.6)),(dur,(0,0,0))]
    if I.get('avancarica'): dur=max(dur,.45); A['cane']={'rot':[(0,(34,0,0)),(dur,(34,0,0))]}
    if 'canne_rot' in ossi: A={k_:v for k_,v in A.items()}; A['canne_rot']={'rot':[(0,(0,0,0)),(.05,(0,0,60))]}; dur=.05
    return A,round(dur,3)
def ricarica(m,d):
    A,T=ricarica_(m,d)
    if m.info['classe']=='pistola' and 'mano_s' in A: A['mano_s']['pos']=[(t,(v[0],v[1]-.95,v[2]) if any(v) else v) for t,v in A['mano_s']['pos']]   # la mano sinistra parte da piu' in alto
    return A,T
def ricarica_(m,d):
    T=d[6]; I=m.info; ossi={x.bone for x in m.cubi}; k=lambda *L:[(round(t*T,3),v) for t,v in L]; z=(0,0,0); A={}
    if I.get('arco'):   # la corda vibra, la mano va alla faretra e torna con una freccia, che si aggancia alla corda
        a=I['arco']; dz=a['zd']-a['zs']; A=chiavi_arco(m,[(t,u) for t,u in((0,1),(.03,-.07),(.06,.05),(.09,-.03),(.13,0),(T,0))]); g=(-5.5,-9.5,5.0)
        A['freccia']={'pos':k((0,(0,0,dz)),(.03,(0,0,-9)),(.04,g),(.52,g),(.74,(-.5,.5,3.0)),(.84,(0,.12,1.0)),(.90,z),(1,z)),'scala':k((0,1.0),(.03,1.0),(.035,0.0),(.50,0.0),(.505,1.0),(1,1.0))}
        A['mano_s']={'pos':k((0,(0,0,dz)),(.05,(-.6,.3,dz+1.2)),(.18,(-1.2,-1.0,dz*.7)),(.42,g),(.52,g),(.74,(-.5,.5,3.0)),(.84,(0,.12,1.0)),(.90,z),(1,z))}
        A['rinculo']={'rot':k((0,z),(.05,(2.2,0,-1)),(.16,(-4.5,0,3)),(.42,(-6,6,8)),(.70,(-6,6,8)),(.92,(-1,0,1)),(1,z)),'pos':k((0,(0,0,-.5)),(.05,(0,0,.9)),(.3,(-.6,-.4,.4)),(.7,(-.6,-.4,.4)),(1,z))}; return A,T
    if I['id']=='xb4':   # la mano sinistra tende la corda, poi appoggia il dardo nella guida
        h=np.array(m.pivot['mano_s'])+np.array([0,.6,0]); g=lambda x,y,z:tuple(np.array([x,y,z])-h)
        A['rinculo']={'rot':k((0,z),(.1,(-16,10,8)),(.86,(-14,10,8)),(1,z)),'pos':k((0,z),(.1,(-1.2,.8,.4)),(.86,(-1.2,.8,.4)),(1,z))}
        A['corda']={'pos':k((0,(0,0,-9.2)),(.22,(0,0,-9.2)),(.44,(0,0,.5)),(.48,z),(1,z))}; A['caricatore']={'pos':k((0,(0,-60,0)),(.6,(0,-60,0)),(.601,(-3,-5,2)),(.74,(0,.5,1.4)),(.82,z),(1,z))}
        A['mano_s']={'pos':k((0,z),(.2,g(-.8,2.4,-10.6)),(.44,g(-.8,2.4,-.9)),(.5,g(-1.4,1.2,-1)),(.58,g(-4,-7,3)),(.62,g(-3,-4.5,-4)),(.74,g(-.4,1.6,-5)),(.82,g(-.4,1.1,-6)),(.94,z),(1,z))}; return A,T
    if I.get('avancarica'):   # arma dritta davanti, cartuccia nella canna, bacchetta fuori, dentro due volte e al suo posto, cane armato
        yb,zb,lb=I['bacchetta']; yc,zc=I['bocca'][1:]; pist=I['classe']=='pistola'; h=np.array([-.55,-1.40,-.1]) if pist else np.array(m.pivot['mano_s'])+np.array([0,.55,.2]); g=lambda x,y,z:tuple(np.array([x,y,z])-h)
        fu=4.2 if pist else 6.2; dy=yc-yb; dz=zc-zb   # quanto esce, e fino all'altezza della canna
        R=(15,15,-18) if pist else (13,13,-16); P_=(-.2,-2.7,7.6) if pist else (1.6,-2.6,-zc*.98-4.6)   # la bocca viene vicino, bassa: il braccio sinistro resta attaccato al bordo dello schermo
        A['rinculo']={'rot':k((0,z),(.10,R),(.82,R),(.90,(10,2,-4)),(1,z)),'pos':k((0,z),(.10,P_),(.82,P_),(.92,(0,0,.5)),(1,z))}
        b=lambda y_,z_:(0,y_,z_); B=[(0,z),(.40,z),(.48,b(0,-fu+min(0,dz))),(.51,b(dy,-fu+min(0,dz))),(.58,b(dy,-fu*.18+dz*.6)),(.62,b(dy,-fu*.60+dz)),(.67,b(dy,-fu*.12+dz*.6)),(.72,b(dy,-fu+min(0,dz))),(.75,b(0,-fu+min(0,dz))),(.82,z),(1,z)]
        A['bacchetta']={'pos':k(*B)}; su=lambda t:tuple(np.array(g(-.25,yb-.35,zb+.1))+val(B,t)); via=g(-4.5,-6.5,1.5); bc=g(-.6,yc-.5,zc-.7)
        A['mano_s']={'pos':k((0,z),(.10,z),(.18,via),(.23,via),(.29,bc),(.36,bc),(.40,su(0)),*[(t,su(t)) for t in(.48,.51,.58,.62,.67,.72,.75,.82)],(.93,z),(1,z))}
        A['cane']={'rot':k((0,(34,0,0)),(.84,(34,0,0)),(.90,(-8,0,0)),(.94,z),(1,z))}; return A,T
    if I['id']=='rl7':   # il razzo si infila dalla bocca
        A['rinculo']={'rot':k((0,z),(.14,(16,14,-10)),(.8,(16,14,-10)),(1,z)),'pos':k((0,z),(.14,(-1.5,1.6,1.5)),(.8,(-1.5,1.6,1.5)),(1,z))}
        A['caricatore']={'pos':k((0,(0,-60,0)),(.34,(0,-60,0)),(.341,(-3,-7,-9)),(.52,(0,0,-9)),(.60,(0,0,-8.4)),(.74,z),(1,z))}
        A['mano_s']={'pos':k((0,z),(.16,(0,-2,-2)),(.32,(-3,-8,-9)),(.342,(-3,-6,-11)),(.52,(0,1.4,-12)),(.60,(0,1.4,-11.4)),(.74,(0,1.4,-5)),(.9,z),(1,z))}; return A,T
    if 'canne' in ossi:
        A['rinculo']={'rot':k((0,z),(.12,(-10,8,0)),(.8,(-10,8,0)),(1,z))}; A['canne']={'rot':k((0,z),(.12,z),(.25,(-34,0,0)),(.72,(-34,0,0)),(.84,z))}
        A['mano_d']={'pos':k((0,z),(.28,z),(.4,(1.5,-4,2)),(.5,(1,2.5,-1.6)),(.6,(1.5,-4,2)),(.68,(1,2.5,-1.6)),(.82,z))}; return A,T
    if 'tamburo' in ossi:
        A['rinculo']={'rot':k((0,z),(.1,(18,0,18)),(.25,(38,0,20)),(.42,(-12,0,14)),(.8,(-8,0,14)),(1,z))}
        A['tamburo']={'pos':k((0,z),(.12,z),(.2,(-1.7,-.5,0)),(.78,(-1.7,-.5,0)),(.86,z)),'rot':k((0,z),(.45,z),(.7,(0,0,300)),(.86,(0,0,360)))}
        A['mano_s']={'pos':k((0,z),(.12,(-2,0,0)),(.4,(-3,-5,1)),(.55,(-1.5,1.6,-1)),(.7,(-1.6,1.6,-1)),(.9,z))}; return A,T
    if 'caricatore' not in ossi:  # colpo per colpo (pompa, leva)
        n=min(d[5],5); p=[(0,z),(.1,(-1,-1,0))]
        for i in range(n): a=.14+.62*i/n; p+=[(a,(-1.5,-5,3)),(a+.31/n,(.3,-.4,4.2)),(a+.45/n,(.3,-.2,3.6))]
        A['rinculo']={'rot':k((0,z),(.1,(14,6,26)),(.8,(14,6,26)),(1,z)),'pos':k((0,z),(.1,(-.5,.6,.5)),(.8,(-.5,.6,.5)),(1,z))}
        A['mano_s']={'pos':k(*p,(.92,z),(1,z))}
        if 'pompa' in ossi: A['mano_s']={'pos':k(*[(t,(v[0],v[1],v[2]+1.5)) if 0<t<.9 else (t,v) for t,v in p],(.92,z),(1,z))}
        return A,T
    c=[x for x in m.cubi if x.bone=='caricatore']; ctr=np.mean([x.c for x in c],0); basso=min(x.c[1] for x in c)
    su=I['id']=='mantide'; v=(-3,4,-7) if su else (-1.2,-9,2.5 if I['classe']=='pistola' else -1)
    A['caricatore']={'pos':k((0,z),(.18,z),(.32,v),(.33,(0,-60,0)),(.42,(0,-60,0)),(.43,v),(.6,(0,.4 if su else -1.0,0)),(.66,z))}
    if I['classe']=='pesante': A['rinculo']={'rot':k((0,z),(.12,(-14,0,-8)),(.8,(-14,0,-8)),(1,z))}
    elif I['classe']=='pistola': A['rinculo']={'rot':k((0,z),(.12,(20,16,-24)),(.6,(18,16,-24)),(.66,(24,16,-24)),(.74,(18,14,-20)),(.86,(8,0,4)),(1,z)),'pos':k((0,z),(.12,(-1.6,3.0,.2)),(.74,(-1.5,2.8,.2)),(1,z))}
    elif su: A['rinculo']={'rot':k((0,z),(.12,(-8,10,-10)),(.8,(-8,10,-10)),(1,z)),'pos':k((0,z),(.12,(-1,-1,-1)),(.8,(-1,-1,-1)),(1,z))}
    else: A['rinculo']={'rot':k((0,z),(.12,(20,18,-32)),(.6,(18,18,-32)),(.66,(24,18,-32)),(.72,(18,16,-28)),(.82,(4,-3,-8)),(.92,(3,-2,-5)),(1,z)),'pos':k((0,z),(.12,(-2.5,4.2,-1.5)),(.72,(-2.4,4.0,-1.5)),(.84,(-.5,1,0)),(1,z))}
    if 'mano_s' in m.pivot and I['classe']!='pesante' and not su:
        h=m.pivot['mano_s']; 
        t=np.array([ctr[0],(ctr[1]-.5 if not su else ctr[1]+2.6),ctr[2]])-np.array([0,h[1]+.4,h[2]])
        if I['classe']=='pistola': t=np.array([0,-3.8,.8])
        g=lambda o:tuple(np.array(t)+np.array(o)); 
        A['mano_s']={'pos':k((0,z),(.16,g((0,0,0))),(.32,g(v)),(.42,g(v)),(.6,g((0,-.8 if not su else .4,0))),(.68,g((0,0,0))),(.82,z),(1,z))}
    if 'carrello' in ossi and I['corsa']:
        A['carrello']={'pos':k((0,z),(.76,z),(.82,(0,0,I['corsa'])),(.87,(0,0,I['corsa'])),(.9,z))}
        if I.get('girevole'): A['carrello']['rot']=k((0,z),(.72,z),(.76,(0,0,50)),(.92,(0,0,50)),(.96,z))
    return A,T
MOSSE={
 'sanguina':({'rinculo':{'rot':[(0,(0,0,0)),(.08,(30,0,0)),(.2,(-70,20,0)),(.32,(-50,-40,0)),(.5,(0,0,0))],'pos':[(0,(0,0,0)),(.2,(-3,1,-5)),(.5,(0,0,0))]}},.5),
 'giro':({'rinculo':{'rot':[(0,(0,0,0)),(.12,(20,0,-40)),(.3,(-60,0,60)),(.45,(-60,0,90)),(.65,(0,0,0))],'pos':[(0,(0,0,0)),(.3,(-5,1,-4)),(.65,(0,0,0))]}},.65),
 'scatto':({'rinculo':{'rot':[(0,(0,0,0)),(.08,(35,0,-20)),(.22,(-52,0,35)),(.4,(-46,0,42)),(.6,(0,0,0))],'pos':[(0,(0,0,0)),(.22,(-6,0,-6)),(.6,(0,0,0))]}},.6),
 'onda':({'rinculo':{'rot':[(0,(0,0,0)),(.2,(50,0,0)),(.34,(-58,0,0)),(.55,(-52,0,0)),(.85,(0,0,0))],'pos':[(0,(0,0,0)),(.2,(0,5,2)),(.34,(-2,-3,-5)),(.85,(0,0,0))]}},.85),
 'affondo':({'rinculo':{'pos':[(0,(0,0,0)),(.12,(0,-5,2)),(.24,(0,8,-3)),(.38,(0,7,-2.5)),(.6,(0,0,0))],'rot':[(0,(0,0,0)),(.12,(-20,0,0)),(.38,(-30,0,0)),(.6,(0,0,0))]}},.6),
 'fuoricampo':({'rinculo':{'rot':[(0,(0,0,0)),(.15,(40,0,-60)),(.3,(-60,0,70)),(.45,(-40,0,90)),(.7,(0,0,0))],'pos':[(0,(0,0,0)),(.3,(-6,2,-3)),(.7,(0,0,0))]}},.7),
}
MOSSE['mietitura']=MOSSE['giro']
MOTOSEGA=({'catena':{'pos':[(0,(0,0,0)),(.05,(0,0,-.68))]},'rinculo':{'pos':[(0,(0,0,0)),(.0125,(.06,.05,0)),(.0375,(-.06,-.04,0)),(.05,(0,0,0))]}},.05)
def in_file(A,L,loop,mira=None,osso_mira=('rinculo',)):
    """verso il formato Bedrock (x specchiata, rotazioni x/y negate)"""
    B={}
    def conv(c,v):
        if c=='scala': return [round(float(x),4) for x in v] if hasattr(v,'__len__') else [round(float(v),4)]*3
        s=(-1,1,1) if c=='pos' else (-1,-1,1); return [r4(a*b) for a,b in zip(v,s)]
    for b,ch in A.items():
        o={}
        for c,kf in ch.items():
            n={'pos':'position','rot':'rotation','scala':'scale'}[c]
            def w(v):
                v=conv(c,v)
                if mira and b in osso_mira and c!='scala': v=[(f"{x}*(q.is_sneaking ? {mira} : 1.0)" if x else 0.0) for x in v]
                return v
            if isinstance(kf,list):
                ts=sorted({round(t,4) for t,_ in kf}); o[n]={f"{t:.4f}".rstrip('0').rstrip('.') if t else "0.0":w(val(kf,t)) for t in ts if t<=L+1e-6}
            else: o[n]=w(kf)
        B[b]=o
    return {"loop":loop,"animation_length":round(L,4),"bones":B}
