"""Ricostruisce dai file del pacchetto (entita', modelli, texture, blocco) le armi sull'espositore e le disegna, girate nelle quattro direzioni.
Uso: python3 verifica_espositore.py cartella_pacchetti uscita.png arma[_m1111][_s6][_u1]:direzione:muro|appoggio ..."""
import sys,json,re,glob,os; A=sys.argv; sys.argv=A[:1]
from lib import *; import modificatori as MO; import cv2
BASE,FUORI,VOCI=A[1],A[2],A[3:]; RP=BASE+'/UltimateCraft_Guns_RP/'; BP=BASE+'/UltimateCraft_Guns_BP/'; J=lambda p:json.load(open(p)); GEO={g['description']['identifier']:g for p in glob.glob(RP+'models/**/*.json',recursive=True) for g in J(p)['minecraft:geometry']}
RC=J(RP+'render_controllers/arsenale_mostra.render_controllers.json')['render_controllers']; POSE={k:json.loads(v) for k,v in re.findall(r'^  (\w+): (\{.*\}),$',open(BP+'scripts/poses.js').read(),re.M)}; YAW={'south':0,'west':90,'north':180,'east':-90}; FR={'south':(0,1),'west':(-1,0),'north':(0,-1),'east':(1,0)}; GIRO={'north':0,'west':90,'south':180,'east':-90}
def pezzo(g,tex,nas=()):
    t=cv2.imread(RP+tex+'.png',-1); t=t if t.shape[2]==4 else np.dstack([t,np.full(t.shape[:2],255,np.uint8)]); assert t.shape[:2]==(g['description']['texture_height'],g['description']['texture_width']),(tex,t.shape,g['description']); L=max(t.shape[:2]); q0=np.zeros((L,L,4),np.uint8); q0[:t.shape[0],:t.shape[1]]=t; m=Modello('x'); m.W=L; m.tex=q0[...,[2,1,0,3]].copy()
    for b in g['bones']:
        if b['name'] in nas: continue
        for c in b.get('cubes',[]):
            o,s=np.array(c['origin'],float),np.array(c['size'],float); ce=o+s/2; ce[0]*=-1; R=np.eye(3)
            if 'rotation' in c: r=c['rotation']; R=euler(-r[0],-r[1],r[2]); pv=np.array(c['pivot'])*[-1,1,1]; ce=R@(ce-pv)+pv
            q=m.b(tuple(ce),tuple(s),'nero',bordo=False); q.R=R; q.uv={f:((v['uv'][0]+v['uv_size'][0],v['uv'][1]+v['uv_size'][1],-v['uv_size'][0],-v['uv_size'][1]) if f in('up','down') else (*v['uv'],*v['uv_size'])) for f,v in c['uv'].items()}; q.facce=[f for f in q.facce if f in q.uv]
    return m
def scena(voce):
    n,d,dove=voce.split(':'); id,cod,sk,un=re.fullmatch(r'(.+?)(?:_m(\d{4}))?(?:_s(\d))?(?:_u(\d+))?',n).groups(); cod=cod or '0000'; sk=int(sk or 0); nome=id+(f'_u{un}' if un else ''); e=J(f'{RP}entity/mostra/shown_{nome}.entity.json')['minecraft:client_entity']['description']; assert os.path.exists(f'{BP}entities/mostra/shown_{nome}.json'); P=POSE[nome]; nas=set(); out=[]
    prop={**{f'arsenale:m{i}':int(c) for i,c in enumerate(cod)}}; mods=[k for k in MO.MODS if any(isinstance(r,dict) and r.get(f'controller.render.arsenale.mostra_{k}')==f"q.property('arsenale:m{MO.MODS[k][2]}') == {cod[MO.MODS[k][2]]}" for r in e['render_controllers'])]; falsi={x for k in mods for x in P.get('hides',{}).get(k,[])}
    for r in e['render_controllers']:
        k=r if isinstance(r,str) else next(iter(r)); 
        if isinstance(r,dict) and k.rsplit('mostra_',1)[1] not in mods: continue
        c=RC[k]; t=c['textures'][0]; t=c['arrays']['textures']['Array.pelli'][sk] if t.startswith('Array') else t; nas={b for v in c.get('part_visibility',[]) for b,x in v.items() if isinstance(x,str) and x.split("arsenale:")[1][:-2] in falsi}; out.append(pezzo(GEO[e['geometry'][c['geometry'].split('.',1)[1]]],e['textures'][t.split('.',1)[1]],nas))
    su,ind=P['at'][0 if dove=='muro' else 1]; fx,fz=FR[d]; at=np.array([fx*ind*16,su*16,-fz*ind*16])   # x a specchio
    E=M4(euler(0,-GIRO[d],0)); E=M4(None,at)@E; B=M4(euler(0,-GIRO[d],0))   # nei file la rotazione y ha segno opposto
    return [(pezzo(GEO[f'geometry.arsenale.weapon_display_{dove}'],f'textures/blocks/arsenale/weapon_display_{dove}'),B)]+[(m,E) for m in out]
T=[]
for v in VOCI:
    d=v.split(':')[1]; t=Tela(440,320,2); V=M4(euler(14,0,0)@euler(0,160+GIRO[d],0))@M4(None,(0,-8,0)); [t.disegna(m,V@M,orto=12.5) for m,M in scena(v)]; im=t.fine((150,176,206))[...,[2,1,0]].copy(); cv2.putText(im,v,(6,312),0,.48,(0,0,0),1,16); T.append(im)
T+=[np.zeros_like(T[0])]*(-len(T)%3); cv2.imwrite(FUORI,np.vstack([np.hstack(T[i:i+3]) for i in range(0,len(T),3)]))
