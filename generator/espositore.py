"""Espositore (4.0): un blocco che mostra l'arma vera, a muro o su un appoggio.
L'arma sta nel contenitore del blocco (una casella); a mostrarla e' un'entita' senza corpo che la tiene in mano: cosi si vedono da soli modificatori, rivestimenti e armi uniche.
L'osso della mano dell'entita' e' girato e spostato in modo da annullare la posa in mano e mettere l'arma sui ganci. Anteprima: python3 espositore.py uscita.png [armi]"""
import sys; import anim; from anim import pose; from braccia import *; from banchi import espositore; from componenti import *
B_='weapon_display'; E_='shown_weapon'; GANCI=4.6; MURO=(7.4,4.65); APPOGGIO=(9.4,0.0); LUNGA=27.0; CORTA=13.0   # altezza e profondita' dei ganci, lunghezza massima
def modello(muro): m=Modello(B_); m.info['classe']='banco'; espositore(m,muro); smussa(m); cuoci(m,12,128); return m
P8=((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1),(1,1,-1),(-1,-1,1),(1,-1,-1),(-1,1,1))
def posa_in_mostra(id,m):
    """{muro/appoggio: trasformazione dell'osso della mano}, piu' quella dell'arma"""
    P=pose(m); T=T_di(P['tp']); s=P['tp']['scala']; mis=m.info['classe']=='mischia'; arco=bool(m.info.get('arco')); C=[q for q in m.cubi if q.bone not in('mano_d','mano_s','fiamma','ottica','freccia')]
    R=np.array([[0,-1.,0],[0,0,1.],[-1.,0,0]]) if mis else euler(0,90,0); assert abs(np.linalg.det(R)-1)<1e-6   # canna o punta a sinistra di chi guarda
    V=np.concatenate([(q.R@(np.array(P8)*q.s/2).T).T+q.c for q in C])@R.T; a,b=V.min(0),V.max(0); k=max(min(1.0,LUNGA/((b[0]-a[0])*s)),CORTA/((b[0]-a[0])*s) if not arco else 0); u=s*k; cx=(a[0]+b[0])/2; o={}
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
def scrivi_espositore(BP,RP,J,PNG,icona,lang,oggetti_js):
    import json as js; terr=js.load(open(f"{RP}/textures/terrain_texture.json")); suoni=js.load(open(f"{RP}/blocks.json"))
    from banchi import geo_banco
    for n,w in(('muro',True),('appoggio',False)):
        m=modello(w); g=geo_banco(m,f"{B_}_{n}"); J(f"{RP}/models/blocks/{B_}_{n}.geo.json",g); t=m.tex; piena=t[...,3]>0; rgb=np.where(piena[...,None],t[...,:3],0).astype(np.uint8); pr=piena.astype(np.uint8)
        for _i in range(6): k3=np.ones((3,3),np.uint8); nuova=cv2.dilate(pr,k3); q=cv2.dilate(rgb,k3); rgb=np.where(pr[...,None]>0,rgb,np.where(nuova[...,None]>0,q,0)); pr=nuova
        PNG(f"{RP}/textures/blocks/arsenale/{B_}_{n}.png",np.dstack([np.where(pr[...,None]>0,rgb,t[piena][:,:3].mean(0)),np.full(piena.shape,255)]).astype(np.uint8)); terr['texture_data'][f"arsenale_{B_}_{n}"]={"textures":f"textures/blocks/arsenale/{B_}_{n}"}
        if w: PNG(f"{RP}/textures/items/arsenale/{B_}.png",icona(m,euler(14,0,0)@euler(0,150,0)))
    suoni[f"arsenale:{B_}"]={"sound":"wood"}; J(f"{RP}/textures/terrain_texture.json",terr); J(f"{RP}/blocks.json",suoni); lang.append((f"tile.arsenale:{B_}.name","Weapon Display")); lang.append((f"entity.arsenale:{E_}.name","Weapon Display"))
    faccia="q.block_state('minecraft:block_face')"; car="q.block_state('minecraft:cardinal_direction')"; giri=(('north',0),('west',90),('south',180),('east',-90)); mat=lambda n:{"*":{"texture":f"arsenale_{B_}_{n}","render_method":"opaque","ambient_occlusion":0.0}}
    J(f"{BP}/blocks/{B_}.json",{"format_version":"1.26.40","minecraft:block":{"description":{"identifier":f"arsenale:{B_}","menu_category":{"category":"items"},"traits":{"minecraft:placement_position":{"enabled_states":["minecraft:block_face"]},"minecraft:placement_direction":{"enabled_states":["minecraft:cardinal_direction"],"y_rotation_offset":180}}},
      "components":{"minecraft:geometry":f"geometry.arsenale.{B_}_appoggio","minecraft:material_instances":mat('appoggio'),"minecraft:collision_box":False,"minecraft:selection_box":{"origin":[-7.5,0,-3.5],"size":[15,11,7]},"minecraft:placement_filter":{"conditions":[{"allowed_faces":["up","north","south","east","west"]}]},
        "minecraft:destructible_by_mining":{"seconds_to_destroy":.6},"minecraft:destructible_by_explosion":{"explosion_resistance":3},"minecraft:light_dampening":0,"minecraft:map_color":"#5E4128","minecraft:block_entity":{"container":{"slot_count":1,"title":"Weapon Display"}},"minecraft:tick":{"interval_range":[60,80],"looping":True},"arsenale:display":{}},
      "permutations":[{"condition":f"{faccia} == '{d}'","components":{"minecraft:geometry":f"geometry.arsenale.{B_}_muro","minecraft:material_instances":mat('muro'),"minecraft:selection_box":{"origin":[-7.6,3.5,2.4],"size":[15.2,9,5.6]},"minecraft:transformation":{"rotation":[0,r,0]}}} for d,r in giri]+[{"condition":f"({faccia} == 'up' || {faccia} == 'down') && {car} == '{d}'","components":{"minecraft:transformation":{"rotation":[0,r,0]}}} for d,r in giri]}})
    J(f"{BP}/recipes/{B_}.json",{"format_version":"1.20.10","minecraft:recipe_shaped":{"description":{"identifier":f"arsenale:{B_}"},"tags":["crafting_table"],"pattern":["I I","PPP"],"key":{"I":{"item":"minecraft:iron_ingot"},"P":{"tag":"minecraft:planks"}},"unlock":[{"item":"minecraft:iron_ingot"}],"result":{"item":f"arsenale:{B_}","count":1}}})
    # entita' che mostra l'arma
    F={"type":"float","range":[-400.0,400.0],"default":0.0,"client_sync":True}
    J(f"{BP}/entities/{E_}.json",{"format_version":"1.21.0","minecraft:entity":{"description":{"identifier":f"arsenale:{E_}","is_spawnable":False,"is_summonable":True,"properties":{**{f"arsenale:{k}":dict(F) for k in('rx','ry','rz','px','py','pz')},"arsenale:size":{"type":"float","range":[0.0,4.0],"default":0.0,"client_sync":True}}},
      "components":{"minecraft:type_family":{"family":["inanimate","arsenale_mostra"]},"minecraft:collision_box":{"width":0.0,"height":0.0},"minecraft:health":{"value":1,"max":1},"minecraft:physics":{"has_gravity":False,"has_collision":False},"minecraft:pushable":{"is_pushable":False,"is_pushable_by_piston":False},"minecraft:persistent":{},"minecraft:knockback_resistance":{"value":1.0},"minecraft:damage_sensor":{"triggers":[{"cause":"all","deals_damage":"no"}]},"minecraft:fire_immune":{},"minecraft:breathable":{"breathes_water":True,"breathes_air":True,"breathes_lava":True,"breathes_solids":True}}}})
    J(f"{RP}/entity/{E_}.entity.json",{"format_version":"1.10.0","minecraft:client_entity":{"description":{"identifier":f"arsenale:{E_}","materials":{"default":"entity_alphatest"},"textures":{"default":"textures/entity/arsenale/shown_weapon"},"geometry":{"default":f"geometry.arsenale.{E_}"},"render_controllers":["controller.render.default"],"enable_attachables":True,
      "animations":{"posa":f"animation.arsenale.{E_}.posa"},"scripts":{"initialize":["v.fp_melee_spear_use_attachable_rotation_z = 300.0;"],"variables":{"v.fp_melee_spear_use_attachable_rotation_z":"public"},"animate":["posa"]}}}})
    q=lambda k:f"q.property('arsenale:{k}')"
    J(f"{RP}/animations/arsenale_mostra.animation.json",{"format_version":"1.8.0","animations":{f"animation.arsenale.{E_}.posa":{"loop":True,"bones":{"rightItem":{"position":[q('px'),q('py'),q('pz')],"rotation":[q('rx'),q('ry'),q('rz')],"scale":[q('size')]*3}}}}})
    vuoto={f:{"uv":[0,0],"uv_size":[1,1]} for f in("north","south","east","west","up","down")}
    J(f"{RP}/models/entity/arsenale/{E_}.geo.json",{"format_version":"1.16.0","minecraft:geometry":[{"description":{"identifier":f"geometry.arsenale.{E_}","texture_width":16,"texture_height":16,"visible_bounds_width":4,"visible_bounds_height":4,"visible_bounds_offset":[0,.5,0]},"bones":[{"name":"root","pivot":[0,0,0],"cubes":[{"origin":[-.01,6,-.01],"size":[.02,.02,.02],"uv":vuoto}]},{"name":"rightItem","parent":"root","pivot":[0,0,0]}]}]}); PNG(f"{RP}/textures/entity/arsenale/shown_weapon.png",np.zeros((16,16,4),np.uint8))
    T={}
    for id in ARMI:
        o=posa_in_mostra(id,arma_modello(id)); v=[]
        for n in('muro','appoggio'): d=dec(o[n][0]); r,p=d['rot'],d['pos']; v.append([round(float(x),3) for x in(-r[0],-r[1],r[2],-p[0],p[1],p[2],d['scala'])])
        T[id]=v
    oggetti_js("// Where a weapon sits on the Weapon Display: [on a wall, on a block], each = rotation x y z, position x y z, size of the hand that holds it\nexport const POSES = {\n"+"".join(f"  {k}: {js.dumps(v)},\n" for k,v in T.items())+"};\n"); return T
if __name__=='__main__':
    T=[]; ids=sys.argv[2].split(',') if len(sys.argv)>2 else ['lupo','artico','vipera','sceriffo','tempesta','gangster','rl7','katana','ascia','alabarda','bow55','motosega','coltello','falce']
    es={n:modello(n=='muro') for n in('muro','appoggio')}; muro=Modello('w'); muro.info['classe']='banco'; muro.b((0,8,12),(34,34,8),'roccia'); cuoci(muro,3,256); terra=Modello('t'); terra.info['classe']='banco'; terra.b((0,-4,0),(34,8,34),'roccia'); cuoci(terra,3,256)
    for id in ids:
        m=arma_modello(id); cuoci(m,8,256); m.cubi=[q for q in m.cubi if q.bone!='freccia']; o=posa_in_mostra(id,m); Tp=T_di(pose(m)['tp']); r=[]
        for n,(g,el) in(('muro',(168,8)),('appoggio',(155,18))):
            t=Tela(440,330,2); V=M4(euler(el,0,0)@euler(0,g,0))@M4(None,(0,-8,0)); t.disegna(muro if n=='muro' else terra,V,orto=13); t.disegna(es[n],V,orto=13); assert np.allclose(o[n][0]@Tp,o[n][1]); t.disegna(m,V@o[n][0]@Tp,orto=13,salta=('fiamma','ottica')); im=t.fine((150,176,206))[...,::-1].copy(); cv2.putText(im,f'{id} {n}',(6,322),0,.5,(0,0,0),1,16); r.append(im)
        T.append(np.hstack(r))
    c=2; T+=[np.zeros_like(T[0])]*(-len(T)%c); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]))
