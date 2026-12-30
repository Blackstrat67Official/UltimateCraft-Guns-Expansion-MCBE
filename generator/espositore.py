"""Espositore (4.0): un blocco che mostra l'arma vera, a muro o su un appoggio.
L'arma sta nel contenitore del blocco (una casella); a mostrarla e' un'entita' che ha gia' la forma di quell'arma: una per ogni arma, con modificatori e rivestimenti scelti da proprieta'.
Nella 4.0.0 un'entita' unica teneva l'arma in mano, ma in gioco non si vedeva. Anteprima: python3 espositore.py uscita.png [armi]; dai file del pacchetto: verifica_espositore.py"""
import sys,copy; import anim; from anim import pose; from braccia import *; from banchi import espositore; from componenti import *
B_='weapon_display'; GANCI=4.6; MURO=(7.4,4.65); APPOGGIO=(9.4,0.0); LUNGA=27.0; CORTA=10.5   # altezza e profondita' dei ganci, lunghezza massima
def modello(muro): m=Modello(B_); m.info['classe']='banco'; espositore(m,muro); smussa(m); cuoci(m,12,128); return m
P8=((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1),(1,1,-1),(-1,-1,1),(1,-1,-1),(-1,1,1))
def posa_in_mostra(id,m):
    """{muro/appoggio: trasformazione dell'osso della mano}, piu' quella dell'arma"""
    P=pose(m); T=T_di(P['tp']); s=P['tp']['scala']; mis=m.info['classe']=='mischia'; arco=bool(m.info.get('arco')); C=[q for q in m.cubi if q.bone not in('mano_d','mano_s','fiamma','ottica','freccia')]
    R=np.array([[0,-1.,0],[0,0,1.],[-1.,0,0]]) if mis else euler(0,90,0); assert abs(np.linalg.det(R)-1)<1e-6   # canna o punta a sinistra di chi guarda
    V=np.concatenate([(q.R@(np.array(P8)*q.s/2).T).T+q.c for q in C])@R.T; a,b=V.min(0),V.max(0); k=max(min(1.0,LUNGA/((b[0]-a[0])*s)),min(1.55,CORTA/((b[0]-a[0])*s)) if not arco else 0); u=s*k; cx=(a[0]+b[0])/2; o={}
    basso=[]
    for x in(-GANCI,GANCI):   # punto piu' basso dell'arma sopra ogni gancio
        y=[]
        for q in C:
            Q=((q.R@(np.array(P8)*q.s/2).T).T+q.c)@R.T; 
            if (Q[:,0].min()-cx)*u<x+.4 and (Q[:,0].max()-cx)*u>x-.4: y.append(Q[:,1].min()*u)
        basso.append(min(y) if y else 0)
    h=max(-.9*u,min(1.3*u,min(basso))) if not mis else max(basso); cz=(a[2]+b[2])/2*u if mis or arco else 0
    for n,(yg,z) in(('muro',MURO),('appoggio',APPOGGIO)):
        W=M4(R,(-cx*u,yg-h if not arco else (8 if n=='muro' else 9.8)-(a[1]+b[1])/2*u,z-cz),u); o[n]=(W@np.linalg.inv(T),W)
    return o
def scrivi_espositore(BP,RP,J,PNG,icona,lang,oggetti_js,modelli):
    import json as js; terr=js.load(open(f"{RP}/textures/terrain_texture.json")); suoni=js.load(open(f"{RP}/blocks.json"))
    from banchi import geo_banco
    for n,w in(('muro',True),('appoggio',False)):
        m=modello(w); g=geo_banco(m,f"{B_}_{n}"); J(f"{RP}/models/blocks/{B_}_{n}.geo.json",g); t=m.tex; piena=t[...,3]>0; rgb=np.where(piena[...,None],t[...,:3],0).astype(np.uint8); pr=piena.astype(np.uint8)
        for _i in range(6): k3=np.ones((3,3),np.uint8); nuova=cv2.dilate(pr,k3); q=cv2.dilate(rgb,k3); rgb=np.where(pr[...,None]>0,rgb,np.where(nuova[...,None]>0,q,0)); pr=nuova
        PNG(f"{RP}/textures/blocks/arsenale/{B_}_{n}.png",np.dstack([np.where(pr[...,None]>0,rgb,t[piena][:,:3].mean(0)),np.full(piena.shape,255)]).astype(np.uint8)); terr['texture_data'][f"arsenale_{B_}_{n}"]={"textures":f"textures/blocks/arsenale/{B_}_{n}"}
        if w: PNG(f"{RP}/textures/items/arsenale/{B_}.png",icona(m,euler(14,0,0)@euler(0,150,0)))
    suoni[f"arsenale:{B_}"]={"sound":"wood"}; J(f"{RP}/textures/terrain_texture.json",terr); J(f"{RP}/blocks.json",suoni); lang.append((f"tile.arsenale:{B_}.name","Weapon Display"))
    faccia="q.block_state('minecraft:block_face')"; car="q.block_state('minecraft:cardinal_direction')"; giri=(('north',0),('west',90),('south',180),('east',-90)); mat=lambda n:{"*":{"texture":f"arsenale_{B_}_{n}","render_method":"opaque","ambient_occlusion":0.0}}
    J(f"{BP}/blocks/{B_}.json",{"format_version":"1.26.40","minecraft:block":{"description":{"identifier":f"arsenale:{B_}","menu_category":{"category":"items"},"traits":{"minecraft:placement_position":{"enabled_states":["minecraft:block_face"]},"minecraft:placement_direction":{"enabled_states":["minecraft:cardinal_direction"],"y_rotation_offset":180}}},
      "components":{"minecraft:geometry":f"geometry.arsenale.{B_}_appoggio","minecraft:material_instances":mat('appoggio'),"minecraft:collision_box":False,"minecraft:selection_box":{"origin":[-7.5,0,-3.5],"size":[15,11,7]},"minecraft:placement_filter":{"conditions":[{"allowed_faces":["up","north","south","east","west"]}]},
        "minecraft:destructible_by_mining":{"seconds_to_destroy":.6},"minecraft:destructible_by_explosion":{"explosion_resistance":3},"minecraft:light_dampening":0,"minecraft:map_color":"#5E4128","minecraft:block_entity":{"container":{"slot_count":1,"title":"Weapon Display"}},"minecraft:tick":{"interval_range":[60,80],"looping":True},"arsenale:display":{}},
      "permutations":[{"condition":f"{faccia} == '{d}'","components":{"minecraft:geometry":f"geometry.arsenale.{B_}_muro","minecraft:material_instances":mat('muro'),"minecraft:selection_box":{"origin":[-7.6,3.5,2.4],"size":[15.2,9,5.6]},"minecraft:transformation":{"rotation":[0,r,0]}}} for d,r in giri]+[{"condition":f"({faccia} == 'up' || {faccia} == 'down') && {car} == '{d}'","components":{"minecraft:transformation":{"rotation":[0,r,0]}}} for d,r in giri]}})
    J(f"{BP}/recipes/{B_}.json",{"format_version":"1.20.10","minecraft:recipe_shaped":{"description":{"identifier":f"arsenale:{B_}"},"tags":["crafting_table"],"pattern":["I I","PPP"],"key":{"I":{"item":"minecraft:iron_ingot"},"P":{"tag":"minecraft:planks"}},"unlock":[{"item":"minecraft:iron_ingot"}],"result":{"item":f"arsenale:{B_}","count":1}}})
    scrivi_mostre(BP,RP,J,lang,oggetti_js,modelli)
NASC={'ott0':'arsenale:no_sight','punto':'arsenale:no_sight','imp0':'arsenale:no_grip','caricatore':'arsenale:no_mag'}   # pezzi di serie tolti da un modificatore
def geo_mostra(m,W,ident,salta=('fiamma','ottica','freccia','mano_d','mano_s')):
    """i cubi gia' al loro posto sul blocco, con le stesse UV: nessuna animazione, nessun aggancio"""
    o=Modello(m.nome); o.W=m.W; o.info=m.info; R=W[:3,:3]; u=float(np.cbrt(np.linalg.det(R))); R=R/u
    for q in m.cubi:
        if q.bone in salta: continue
        n=copy.copy(q); n.R=R@q.R; n.c=(W@np.append(q.c,1))[:3]; n.s=np.asarray(q.s,float)*u; o.cubi.append(n)
    g=esporta_geo(o,ident); G=g['minecraft:geometry'][0]; B=[]
    for x in G['bones']:
        if not x.get('cubes'): continue
        for c in x['cubes']:
            for f in('origin','pivot'):
                if f in c: c[f][1]=r4(c[f][1]-ALT)
        B.append({"name":x['name'],"parent":"mostra","pivot":[0,0,0],"cubes":x['cubes']})
    G['bones']=[{"name":"mostra","pivot":[0,0,0]}]+B; G['description'].update(visible_bounds_width=4,visible_bounds_height=4,visible_bounds_offset=[0,.5,0]); return g
def scrivi_mostre(BP,RP,J,lang,oggetti_js,modelli):
    import json as js; import modificatori as MO; from rivestimenti import RIVESTIMENTI; from uniche import UNICHE
    rc={}; S=sorted(RIVESTIMENTI); POSTI={}; vis=lambda uni:[{"*":True}]+([] if uni else [{b:f"!q.property('{p}')"} for b,p in NASC.items()]); PEL="q.property('arsenale:skin')"; MATE=[{"*":"Material.default"}]
    rc["controller.render.arsenale.mostra_unica"]={"geometry":"Geometry.default","materials":MATE,"textures":["Texture.default"]}
    rc["controller.render.arsenale.mostra"]={"arrays":{"textures":{"Array.pelli":["Texture.default"]+[f"Texture.s{r}" for r in S]}},"geometry":"Geometry.default","materials":MATE,"textures":[f"Array.pelli[{PEL}]"],"part_visibility":vis(False)}
    for k in MO.MODS: rc[f"controller.render.arsenale.mostra_{k}"]={"arrays":{"textures":{"Array.pelli":[f"Texture.t_{k}"]+[f"Texture.t_{k}_s{r}" for r in S]}},"geometry":f"Geometry.g_{k}","materials":MATE,"textures":[f"Array.pelli[{PEL}]"]}
    J(f"{RP}/render_controllers/arsenale_mostra.render_controllers.json",{"format_version":"1.8.0","render_controllers":rc})
    I=lambda a,b:{"type":"int","range":[a,b],"default":0,"client_sync":True}; Z={"type":"bool","default":False,"client_sync":True}
    def entita(e,geo,tex,controlli):
        J(f"{BP}/entities/mostra/{e}.json",{"format_version":"1.21.0","minecraft:entity":{"description":{"identifier":f"arsenale:{e}","is_spawnable":False,"is_summonable":True,"properties":{"arsenale:skin":I(0,len(S)),**{f"arsenale:m{i}":I(0,9) for i in range(4)},**{p:dict(Z) for p in dict.fromkeys(NASC.values())}}},
          "components":{"minecraft:type_family":{"family":["inanimate","arsenale_mostra"]},"minecraft:collision_box":{"width":.05,"height":.05},"minecraft:physics":{"has_gravity":False,"has_collision":False},"minecraft:pushable":{"is_pushable":False,"is_pushable_by_piston":False},"minecraft:persistent":{},"minecraft:knockback_resistance":{"value":1.0},"minecraft:damage_sensor":{"triggers":[{"cause":"all","deals_damage":"no"}]},"minecraft:fire_immune":{}}}})
        J(f"{RP}/entity/mostra/{e}.entity.json",{"format_version":"1.10.0","minecraft:client_entity":{"description":{"identifier":f"arsenale:{e}","materials":{"default":"entity_alphatest"},"textures":tex,"geometry":geo,"render_controllers":controlli}}}); lang.append((f"entity.arsenale:{e}.name","Weapon Display"))
    def posto(m):   # la forma parte dal punto di appoggio al centro dei ganci; muro e appoggio cambiano solo il punto in cui nasce l'entita'
        o=posa_in_mostra(m.info['id'],m); A,B=o['muro'][1],o['appoggio'][1]; W=A.copy(); W[:3,3]-=(0,A[1,3],MURO[1]); y1,y2=A[1,3],B[1,3]; assert np.allclose(A[:3,:3],B[:3,:3]) and abs((A[2,3]-MURO[1])-(B[2,3]-APPOGGIO[1]))<1e-6
        return W,[[round(float(y1)/16,4),round(MURO[1]/16,4)],[round(float(y2)/16,4),round(APPOGGIO[1]/16,4)]]
    for id in ARMI:
        m=modelli[id]; W,p=posto(m); e=f"shown_{id}"; J(f"{RP}/models/entity/arsenale/mostra/{id}.geo.json",geo_mostra(m,W,f"geometry.arsenale.mostra.{id}")); geo={"default":f"geometry.arsenale.mostra.{id}"}; tex={"default":f"textures/entity/arsenale/{id}",**{f"s{r}":f"textures/entity/arsenale/{id}_s{r}" for r in S}}; con=["controller.render.arsenale.mostra"]; via={}
        for k in MO.adatti(id) if id in ARMI_FUOCO else []:
            o=MO.monta(m,k); J(f"{RP}/models/entity/arsenale/mostra/{id}.{k}.geo.json",geo_mostra(o,W,f"geometry.arsenale.mostra.{id}.{k}")); t='g_box' if id=='ks12' and k=='g_mag' else k; geo[f"g_{k}"]=f"geometry.arsenale.mostra.{id}.{k}"; tex[f"t_{k}"]=f"textures/entity/arsenale/mod/{t}"; tex.update({f"t_{k}_s{r}":f"textures/entity/arsenale/mod/{t}_s{r}" for r in S})
            con.append({f"controller.render.arsenale.mostra_{k}":f"q.property('arsenale:m{MO.MODS[k][2]}') == {MO.MODS[k][3]}"}); n=sorted({NASC[b][9:] for b in MO.NASCOSTI(id,[k]) if b in NASC}); assert all(b in NASC or b in('fiamma','ottica') for b in MO.NASCOSTI(id,[k])),(id,k)
            if n: via[k]=n
        for cod in MO.combinazioni(id) if id in ARMI_FUOCO else []: q=MO.montati(id,cod); assert {b for b in MO.NASCOSTI(id,q) if b in NASC}=={b for k in q for b in MO.NASCOSTI(id,[k]) if b in NASC},(id,cod)
        entita(e,geo,tex,con); POSTI[id]={"at":p,**({"hides":via} if via else {})}
    for n,u in UNICHE.items():
        v=f"{u['base']}_u{n}"; m=modelli[v]; W,p=posto(m); J(f"{RP}/models/entity/arsenale/mostra/{v}.geo.json",geo_mostra(m,W,f"geometry.arsenale.mostra.{v}")); entita(f"shown_{v}",{"default":f"geometry.arsenale.mostra.{v}"},{"default":f"textures/entity/arsenale/{v}"},["controller.render.arsenale.mostra_unica"]); POSTI[v]={"at":p}
    oggetti_js("// Where a weapon sits on the Weapon Display. at = [on a wall, on a block], each = [height, distance from the middle of the block];\n// hides = factory pieces that an attachment takes the place of\nexport const POSES = {\n"+"".join(f"  {k}: {js.dumps(v)},\n" for k,v in POSTI.items())+"};\n"); return POSTI
if __name__=='__main__':
    T=[]; ids=sys.argv[2].split(',') if len(sys.argv)>2 else ['lupo','artico','vipera','sceriffo','tempesta','gangster','rl7','katana','ascia','alabarda','bow55','motosega','coltello','falce']
    es={n:modello(n=='muro') for n in('muro','appoggio')}; muro=Modello('w'); muro.info['classe']='banco'; muro.b((0,8,12),(34,34,8),'roccia'); cuoci(muro,3,256); terra=Modello('t'); terra.info['classe']='banco'; terra.b((0,-4,0),(34,8,34),'roccia'); cuoci(terra,3,256)
    for id in ids:
        m=arma_modello(id); cuoci(m,8,256); m.cubi=[q for q in m.cubi if q.bone!='freccia']; o=posa_in_mostra(id,m); Tp=T_di(pose(m)['tp']); r=[]
        for n,(g,el) in(('muro',(168,8)),('appoggio',(155,18))):
            t=Tela(440,330,2); V=M4(euler(el,0,0)@euler(0,g,0))@M4(None,(0,-8,0)); t.disegna(muro if n=='muro' else terra,V,orto=13); t.disegna(es[n],V,orto=13); assert np.allclose(o[n][0]@Tp,o[n][1]); t.disegna(m,V@o[n][0]@Tp,orto=13,salta=('fiamma','ottica')); im=t.fine((150,176,206))[...,::-1].copy(); cv2.putText(im,f'{id} {n}',(6,322),0,.5,(0,0,0),1,16); r.append(im)
        T.append(np.hstack(r))
    c=2; T+=[np.zeros_like(T[0])]*(-len(T)%c); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]))
