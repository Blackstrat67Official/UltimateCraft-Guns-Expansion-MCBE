from lib import *
CAMY=27.41
BRACCIO_FP=M4(euler(-95,45,115),(-8.5,12,12)); ITEM_FP=BRACCIO_FP@M4(None,(1,-7,0))
CAM=M4(np.array([[-1,0,0],[0,1,0],[0,0,-1.]]),(0,CAMY,0)); VISTA=np.linalg.inv(CAM)
def cam2arma(rot,pos,s,gira=0):
    """posa dell'arma nello spazio camera (x destra,y su,-z avanti) -> trasf. locale del bone 'arma'"""
    L=np.linalg.inv(ITEM_FP)@CAM@M4(euler(*rot)@euler(0,gira,0),pos,s); return dec(L)
def dec(L):
    s=np.cbrt(np.linalg.det(L[:3,:3])); return dict(rot=deuler(L[:3,:3]/s),pos=tuple(L[:3,3]),scala=float(s))
def M4v(R,t,s):
    m=np.eye(4); m[:3,:3]=R*np.asarray(s,float)[None,:]; m[:3,3]=t; return m   # scala per asse
def tp(pos=(0,-2,-1),rot=(-90,0,0),s=.55): return dict(rot=rot,pos=pos,scala=s)
def T_di(p):
    if hasattr(p.get('scala',1),'__len__'): return M4(euler(*p.get('rot',(0,0,0))),p.get('pos',(0,0,0)))@np.diag([*p['scala'],1.])
    return M4(euler(*p.get('rot',(0,0,0))),p.get('pos',(0,0,0)),p.get('scala',1) or 1e-6)
def osso_T(piv,p): 
    v=np.array(piv,float); return M4(None,v)@T_di(p)@M4(None,-v)
def val(kf,t):
    """kf: lista [(t,(x,y,z)|num)]"""
    if not isinstance(kf,list): return kf
    if t<=kf[0][0]: return kf[0][1]
    for (a,va),(b,vb) in zip(kf,kf[1:]):
        if t<=b:
            u=(t-a)/(b-a); return tuple(np.array(va)*(1-u)+np.array(vb)*u) if hasattr(va,'__len__') else va*(1-u)+vb*u
    return kf[-1][1]
def ossi_T(m,armaT,anim=None,t=0,scala0=()):
    """trasformazioni finali in spazio modello di ogni bone"""
    anim=anim or {}
    def loc(b):
        a=anim.get(b,{}); p={k:val(v,t) for k,v in a.items()}
        if b in scala0 and b not in anim: p['scala']=1e-6
        return osso_T(m.pivot.get(b,(0,0,0)),p)
    out={}
    nomi={q.bone for q in m.cubi}
    A=armaT; Rn=A@loc('rinculo')
    for b in nomi:
        g=m.genitore.get(b,'arma' if b=='ottica' else 'rinculo'); M=loc(b); k=b
        while g not in('arma','rinculo'): M=loc(g)@M; g=m.genitore.get(g,'rinculo')
        out[b]=(A if g=='arma' else Rn)@M
    return out
