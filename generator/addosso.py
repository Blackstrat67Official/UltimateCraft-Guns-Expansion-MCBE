"""Armi nella seconda mano: si vedono addosso al giocatore, le lunghe a tracolla sulla schiena, le corte in una fondina sulla gamba destra.
Il modello dell'arma e' lo stesso di sempre: cambia solo l'osso a cui e' legato (AGGANCIO) e la posa (addosso). Cinghia e fondina sono un modello a parte.
Spazio del modello: x a specchio rispetto a Bedrock (lato destro del giocatore = +x), davanti = -z. Anteprima: python3 addosso.py uscita.png [id,id]"""
from braccia import arma_modello; from equipaggiamento import *
from foglio_util import dec
from dati import ARMI_FUOCO, ARMI_MISCHIA
# troppo grandi o scomode da portare addosso: restano solo in mano
ESCLUSE={'tempesta','ft2','motosega','tuono','alabarda','falce','artiglio'}
FIANCO=['flint','p57','vipera','centurione','falco','scorpione','ombra','titano','sceriffo','mastino','tk30','p9b','sp12','coltello']
SCHIENA=[i for i in [*ARMI_FUOCO,*ARMI_MISCHIA] if i not in ESCLUSE and i not in FIANCO]
PERNO={'body':(0,24,0),'rightleg':(1.9,12,0)}
def osso_di(id): return 'rightleg' if id in FIANCO else 'body' if id in SCHIENA else None
def aggancio(id):
    o=osso_di(id); return f"c.item_slot == 'off_hand' ? '{o}' : q.item_slot_to_bone_name(c.item_slot)" if o else None
ANGOLO=40; CENTRO=(-.3,17.9); PIANO=2.5; GAMBA=2.35
PUNTI=((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1),(1,1,-1),(-1,-1,1),(1,-1,-1),(-1,1,1))
def ingombro(m,s=1):
    P=np.array([q.R@(np.array(v)*q.s/2)+q.c for q in m.cubi if q.bone not in('mano_d','mano_s','fiamma','ottica') for v in PUNTI])*s; return P.min(0),P.max(0)
def posa_addosso(id,m,s):
    """trasformazione arma -> osso (relativa al perno dell'osso)"""
    a,b=ingombro(m,s); mischia=m.info['classe']=='mischia'
    if id in FIANCO:
        if mischia: R=np.array([[-1,0,0],[0,-1,0],[0,0,1.]]).T; alto=-a[1]; sp=max(-a[0],.35)          # lama verso il basso
        else: R=euler(-10,0,0)@np.array([[1,0,0],[0,0,-1],[0,1,0.]]).T; alto=b[2]; sp=min(b[0],.9)    # canna in basso, calcio dietro
        t=np.array([GAMBA+.42+sp,11.7-alto,-.2 if not mischia else 0])+(1.9,0,0)
    else:
        g=ANGOLO*D; s_,c_=math.sin(g),math.cos(g); giu=np.array([-s_,-c_,0]); fuori=np.array([0,0,1.])
        if mischia: R=np.stack([fuori,giu,np.cross(fuori,giu)],1); med=np.array([0,(a[1]+b[1])/2,0]); sp=min(-a[0],1.3)
        elif id.startswith('bow'): su=np.array([-c_,s_,0]); R=np.stack([fuori,-giu,np.cross(fuori,-giu)],1); med=np.array([0,0,(2.0)*s]); sp=.95
        elif id=='xb4': R=np.stack([np.cross(fuori,-giu),fuori,-giu],1); med=np.array([0,0,(a[2]+b[2])/2]); sp=1.3
        else: su=np.array([-c_,s_,0]); R=np.stack([np.cross(su,-giu),su,-giu],1); med=np.array([0,.6*s,(a[2]+b[2])/2]); sp=min(b[0],1.3)
        t=np.array([CENTRO[0],CENTRO[1],PIANO+sp])-R@med
    assert abs(np.linalg.det(R)-1)<1e-6
    return M4(R,t-np.array(PERNO[osso_di(id)]),s)
# ---- cinghia e fondine
def cinghia():
    """fascia dalla spalla destra al fianco sinistro, davanti e dietro"""
    m=Modello('cinghia'); m.info['classe']='x'; A,B=np.array([3.1,24.1]),np.array([-4.2,15.2]); d=A-B; l=float(np.hypot(*d)); g=-math.degrees(math.atan2(d[0],d[1])); c=(A+B)/2
    for z in(-2.42,2.42): m.b((c[0],c[1],z),(1.25,l+.5,.2),'cuoio_nero',(0,0,g)); [m.b((c[0]+k*.5*math.cos(g*D),c[1]+k*.5*math.sin(g*D),z*1.02),(.08,l+.3,.2),'cuoio',(0,0,g),bordo=False) for k in(1,-1)]
    m.bb((2.2,24.06,-2.5),(3.95,24.3,2.5),'cuoio_nero'); m.bb((-4.42,14.4,-2.5),(-4.2,16.0,2.5),'cuoio_nero')
    p=c+d*.16; m.b((p[0],p[1],-2.6),(1.75,1.1,.16),'acciaio',(0,0,g)); m.b((p[0],p[1],-2.66),(1.15,.55,.16),'cuoio_nero',(0,0,g)); return m
MARRONI={'centurione','sceriffo','mastino','coltello'}
def fondina(id,m,s,T):
    f=Modello('fondina_'+id); f.info['classe']='x'; mat='cuoio' if id in MARRONI else 'polimero'; cin='cuoio_nero' if id in MARRONI else 'gomma'; w=Modello('w'); w.info['classe']='x'; fuori=('mano_d','mano_s','fiamma','ottica','punto')
    if m.info['classe']=='mischia':
        P=np.array([q.R@(np.array(v)*q.s/2)+q.c for q in m.cubi if q.bone not in fuori for v in PUNTI if (q.R@(np.array(v)*q.s/2)+q.c)[1]>1.6]); a,b=P.min(0),P.max(0)
        w.bb((-.62,1.7,a[2]-.22),(.62,b[1]-1.4,b[2]+.22),mat); w.bb((-.5,b[1]-1.5,a[2]+.1),(.5,b[1]+.3,b[2]-.3),mat); w.bb((-.72,2.2,a[2]-.3),(.72,2.8,b[2]+.3),cin); w.b((-.66,4.4,(a[2]+b[2])/2),(.14,.5,.5),'ottone')
    else:
        Q=[(q,np.array([q.R@(np.array(v)*q.s/2)+q.c for v in PUNTI])) for q in m.cubi if q.bone not in fuori]; z1=-2.5; P=np.concatenate([np.clip(p,None,[9,9,z1]) for q,p in Q if p[:,2].min()<z1-.3]); a,b=P.min(0),P.max(0); a[2]=max(a[2],-8.2); h=max(.72,b[0]+.18,-a[0]+.18)
        w.bb((-h,max(a[1],-1.7)-.2,a[2]-.2),(h,b[1]-.28,z1),mat); w.bb((-h+.12,max(a[1],-1.7)-.02,a[2]-.42),(h-.12,b[1]-.5,a[2]-.1),cin)
        w.bb((-h+.04,-1.75,z1-.05),(h-.04,-.05,-.75),mat); w.bb((-h-.1,-.3,z1-1.0),(h+.1,b[1]-.2,z1-.4),cin); [w.b((h+.06,y,z1-.7),(.16,.32,.32),'ottone' if id in MARRONI else 'acciaio') for y in(.1,b[1]-.75)]
    for q in w.cubi: q.R=T[:3,:3]/s@q.R; q.c=(T@np.append(q.c,1))[:3]+PERNO['rightleg']; q.s=np.array(q.s,float)*s; f.cubi.append(q)
    for y in(9.4,6.2): f.bb((1.9-GAMBA,y-.42,-GAMBA),(1.9+GAMBA+.05,y+.42,-GAMBA+.3),cin); f.bb((1.9-GAMBA,y-.42,GAMBA-.3),(1.9+GAMBA+.05,y+.42,GAMBA),cin); f.bb((1.9-GAMBA,y-.42,-GAMBA),(1.9-GAMBA+.3,y+.42,GAMBA),cin)
    f.bb((1.9+GAMBA-.1,4.9,-1.5),(1.9+GAMBA+.3,11.0,1.5),mat); f.bb((1.9+GAMBA-.08,10.8,-.55),(1.9+GAMBA+.26,12.3,.55),cin); f.b((4.5,9.4,-1.9),(.3,1.1,.5),'acciaio'); return f
def accessorio(id,m,s):
    o=cinghia() if id in SCHIENA else fondina(id,m,s,posa_addosso(id,m,s)); p=np.array(PERNO[osso_di(id)],float)
    for q in o.cubi: q.c=np.array(q.c,float)-p
    return o
def geo_accessorio(o,id,ident):
    g=esporta_geo(o,ident); b=g['minecraft:geometry'][0]['bones']; b[0]={**b[0],'name':'fodero','binding':aggancio(id)}; g['minecraft:geometry'][0]['bones']=[b[0]]+[{**x,'parent':'fodero'} for x in b[2:]]; return g
# ---- spazio in piu' quando il giocatore indossa qualcosa: (oggetti, unita')
V_=lambda t:[f"minecraft:{x}_{t}" for x in('leather','chainmail','iron','golden','diamond','netherite','copper')]; N_=lambda *k:['arsenale:'+x for x in k]
SPESSORI={'body':('slot.armor.chest',[(V_('chestplate'),.75),(['minecraft:elytra'],2.0),(N_('vest_patrol','wraith_cloak'),.8),(N_('vest_tactical','vest_ceramic'),2.0),(N_('plate_carrier','mastiff_jacket'),2.7),(N_('bulwark_armor'),3.0),(N_('biosafe_suit'),3.7),(N_('airborne_harness','exo_frame'),4.1)]),
 'rightleg':('slot.armor.legs',[(V_('leggings'),.3),(N_('combat_pants','wraith_pants'),.35),(N_('bulwark_legs','mastiff_legs','airborne_pants'),.75),(N_('exo_legs'),1.5)])}
def spessore(o):
    slot,L=SPESSORI[o]; e="0.0"
    for k,v in L[::-1]: e=f"(q.is_item_name_any('{slot}', {', '.join(repr(x) for x in k)}) ? {v} : {e})"
    return e
def anim_addosso(id,T,A_):
    """posa e accessorio; in prima persona non si vede niente (via)"""
    o=osso_di(id); p=A_(dec(T)); e=spessore(o); x,y,z=p['position']
    p['position']=[x,y,f"{z} + {e}"] if o=='body' else [f"{x} - {e} * 1.1",y,z]
    k=f"1.0 + {e} / {2.42 if o=='body' else GAMBA}"; ZERO_={"scale":[0.0,0.0,0.0]}
    return {'addosso':{"loop":True,"bones":{"radice":p,**({"fiamma":ZERO_} if id in ARMI_FUOCO and not id.startswith('bow') else {}),**({"freccia":ZERO_} if id.startswith('bow') else {}),"fodero":{"scale":[1.0 if o=='body' else k,1.0,k]}}},'via':{"loop":True,"bones":{"radice":ZERO_,"fodero":ZERO_}}}
def BRACCIO(FPV):
    """con qualcosa nella seconda mano il gioco alza il braccio sinistro (animation.player.holding): qui torna giu', perche' l'arma e' addosso"""
    return {"loop":True,"bones":{"leftarm":{"rotation":[f"({FPV} || !(v.is_holding_left ?? 0.0)) ? 0.0 : 18.0 + (v.tcos0 ?? 0.0) * 0.5 - q.is_riding * 18.0",0.0,0.0]}}}
RC_ADDOSSO="controller.render.arsenale.addosso"
def scena(id,m,s,viste,W=360,H=430,extra=0,gear=()):
    T=posa_addosso(id,m,s); o=accessorio(id,m,s); cuoci(o,10,256); om=omino(); p=M4(None,PERNO[osso_di(id)]); spost=M4(None,(0,0,extra) if id in SCHIENA else (extra*1.1,0,0)); k=1+extra/(2.42 if id in SCHIENA else GAMBA); S=np.diag([1 if id in SCHIENA else k,1,k,1]); r=[]
    for rx,ry in viste:
        V=M4(euler(rx,0,0)@euler(0,ry,0))@M4(None,(0,-16,0)); t=Tela(W,H,2); t.disegna(om,V,orto=11.5); [t.disegna(g,V,orto=11.5) for g in gear]
        t.disegna(m,V@p@spost@T,orto=11.5,salta=('mano_d','mano_s','fiamma','ottica')); t.disegna(o,V@p@S,orto=11.5); r.append(t.fine((104,112,122))[...,::-1].copy())
    return r
if __name__=='__main__':
    import sys; from anim import pose; MAT.setdefault('pelle',((196,150,122),.05,.0,.05,'polimero')); MAT.setdefault('maglia',((40,150,150),.08,0,.05,'polimero'))
    ids=sys.argv[2].split(',') if len(sys.argv)>2 else FIANCO+SCHIENA; T=[]
    for i in ids:
        m=arma_modello(i); cuoci(m,10); r=scena(i,m,pose(m)['tp']['scala'],((8,232),(6,310)) if i in FIANCO else ((8,28),(4,205),(4,100)),W=250,H=400); im=np.hstack(r); cv2.putText(im,i,(8,20),0,.5,(255,255,255),1,cv2.LINE_AA); T.append(im)
    n=min(5,len(T)); T+=[np.full_like(T[0],104)]*(-len(T)%n); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[r:r+n]) for r in range(0,len(T),n)]))
