"""Ricostruisce dai file del pacchetto (geometria, aggancio, posa, texture) le armi portate addosso e le disegna sul manichino, anche con equipaggiamento.
Uso: python3 verifica_addosso.py uscita.png oggetto[+equip] ..."""
import sys, re, json, glob; sys.argv,A=sys.argv[:1],sys.argv[1:]
from equipaggiamento import *; import equip_nuovi; import addosso as AD
MAT.setdefault('pelle',((196,150,122),.05,.0,.05,'polimero')); MAT.setdefault('maglia',((58,74,96),.08,0,.05,'polimero'))
RP='../packs/UltimateCraft_Guns_RP/'; J=lambda p:json.load(open(p)); GEO={g['description']['identifier']:g for p in glob.glob(RP+'models/**/*.json',recursive=True) for g in J(p)['minecraft:geometry']}; RC={k:v for p in glob.glob(RP+'render_controllers/*.json') for k,v in J(p)['render_controllers'].items()}
def molang(e,ind):
    if not isinstance(e,str): return e
    e=re.sub(r"q\.is_item_name_any\('([^']*)', ([^)]*)\)",lambda m:str(any(x.strip(" '") in ind for x in m.group(2).split(','))),e)
    while '?' in e: e=re.sub(r'\((True|False) \? ([^()?:]*) : ([^()?:]*)\)',lambda m:m.group(2) if m.group(1)=='True' else m.group(3),e)
    return eval(e)
def TB(v,piv,ind):
    p,r,s=[[molang(x,ind) for x in v.get(k,d)] for k,d in(('position',(0,0,0)),('rotation',(0,0,0)),('scale',(1,1,1)))]; q=np.array([-piv[0],piv[1],piv[2]],float); L=np.eye(4); L[:3,:3]=euler(-r[0],-r[1],r[2])@np.diag(s); return M4(None,q+[-p[0],p[1],p[2]])@L@M4(None,-q)
def disegni(nome,ind):
    p=next(x for x in(f"{RP}attachables/armi/{nome}.json",f"{RP}attachables/varianti/{nome}.json") if os.path.exists(x)); d=J(p)['minecraft:attachable']['description']; an=J(next(x for x in glob.glob(RP+'animations/armi/*.pose.animation.json') if d['animations']['addosso'] in open(x).read()))['animations'][d['animations']['addosso']]['bones']; o=[]
    for r in d['render_controllers']:
        c=RC.get(r) or {'geometry':'Geometry.default','textures':['Texture.default']}; k=c['geometry'].split('.')[1]; g=GEO[d['geometry'][k]]; nas={b for x in c.get('part_visibility',[]) for b,v in x.items() if v is False}
        t=cv2.imread(RP+d['textures'][c['textures'][0].split('.')[1]]+'.png',-1)[...,[2,1,0,3]].copy(); m=Modello('x'); m.W=t.shape[0]; m.tex=t; rad=g['bones'][0]; osso=re.search(r"== 'off_hand' \? '(\w+)'",rad['binding']).group(1); base=M4(None,AD.PERNO[osso])@M4(None,(0,-24,0))@TB(an.get(rad['name'],{}),rad['pivot'],ind)
        for b in g['bones']:
            if b['name'] in nas or b['name']=='fiamma': continue
            for q_ in b.get('cubes',[]):
                a,s=np.array(q_['origin'],float),np.array(q_['size'],float); ce=a+s/2; ce[0]*=-1; R=np.eye(3)
                if 'rotation' in q_: r_=q_['rotation']; R=euler(-r_[0],-r_[1],r_[2]); pv=np.array(q_['pivot'])*[-1,1,1]; ce=R@(ce-pv)+pv
                q=m.b(tuple(ce),tuple(s),'nero',bordo=False); q.R=R; q.uv={f:((v['uv'][0]+v['uv_size'][0],v['uv'][1]+v['uv_size'][1],-v['uv_size'][0],-v['uv_size'][1]) if f in('up','down') else (*v['uv'],*v['uv_size'])) for f,v in q_['uv'].items()}
        o.append((m,base))
    return o
import os; T=[]
for a in A[1:]:
    n,*eq=a.split('+'); W,H=300,460; r=[]; ind=['arsenale:'+x for x in eq]; D_=disegni(n,ind); om=omino(); E=[modello_equip(x) for x in eq]
    for rx,ry in(((8,232),(6,310)) if re.sub(r'_[msu]\d+.*','',n) in AD.FIANCO else ((8,28),(6,205))):
        V=M4(euler(rx,0,0)@euler(0,ry,0))@M4(None,(0,-16,0)); t=Tela(W,H,2); [t.disegna(x,V,orto=12.5) for x in [om]+E]; [t.disegna(m,V@b,orto=12.5) for m,b in D_]; r.append(t.fine((118,134,150))[...,::-1].copy())
    T.append(np.hstack(r))
c=min(4,len(T)); T+=[np.full_like(T[0],(150,134,118))]*(-len(T)%c); cv2.imwrite(A[0],np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]))
