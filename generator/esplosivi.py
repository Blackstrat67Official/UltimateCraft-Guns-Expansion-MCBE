"""Esplosivo al plastico e telecomando: animazioni con le due braccia (come le cure), oggetti, entita' della carica attaccata alle superfici."""
from mediche import *; from granate import GRANATE, g_carica, modello_granata
CARICA='gr_sticky'   # identificativo della vecchia granata appiccicosa: nei mondi che la contengono diventa plastico
SC_C=1.35; ALTO_M,ALTO_S=.2,.4      # l'entita' sta un po' sotto il punto di contatto su muri e soffitti, cosi' la si puo' colpire
def m_telecomando(m):
    MAT.setdefault('schermo',((92,168,120),.02,.05,.3,'piatto')); MAT.setdefault('spia_v',((70,240,110),.02,.05,.3,'piatto'))
    m.b((0,-.3,0),(2.5,4.6,1.5),'verde_g'); m.b((0,-2.7,0),(2.3,.35,1.35),'nero_g'); [m.b((s*1.27,-.6,0),(.14,3.2,1.2),'nero_g') for s in(1,-1)]
    m.b((0,1.15,.80),(1.9,1.0,.12),'nero_g'); m.b((0,1.15,.87),(1.6,.72,.06),'schermo',bordo=False); [m.b((-.45+i*.45,1.05,.91),(.16,.3+.12*i,.04),'nero',bordo=False) for i in range(3)]
    m.b((0,-1.25,.82),(1.7,1.5,.16),'nero_g'); [m.b((0,-1.25+s*.62,.92),(1.5,.12,.06),'giallo_g',bordo=False) for s in(1,-1)]
    m.cil((.85,3.1,-.2),.34,2.2,'nero_g','y',8); m.cil((.85,4.9,-.2),.18,1.6,'acciaio_medio','y',8); m.b((.85,5.75,-.2),(.3,.2,.3),'rosso_g'); m.cil((-.7,2.25,0),.8,.5,'acciaio_medio','y',12)
    with m.osso('pulsante',(0,-1.25,1.0)): MAT.setdefault('tasto',((214,40,34),.03,.1,.3,'piatto')); m.cil((0,-1.25,1.08),.95,.42,'tasto','z',12)
    with m.osso('coperchio',(0,-.45,.95)): m.b((0,-.48,1.22),(1.5,.16,.5),'rosso_g'); m.b((0,-1.2,1.50),(1.5,1.55,.12),'rosso_g'); [m.b((s*.7,-1.2,1.25),(.12,1.5,.45),'rosso_g') for s in(1,-1)]
    with m.osso('spia',(-.85,.35,.86)): m.b((-.85,.35,.86),(.28,.28,.12),'spia_v',bordo=False)
TELECOMANDO=("Norden RD-2 Remote Detonator",m_telecomando,"Finds your plastic explosives within 64 blocks and sets them off. Crouch to fire only the one you are facing.",{'circuit_board':1,'polymer':2,'steel_ingot':1,'redstone':2})
PORTATA=64; DUR={CARICA:1.1,'detonator':.9}; TOCCO={CARICA:.46,'detonator':.52}   # istante in cui la carica si stacca, o il pulsante scende
def prepara_e(k):
    if k==CARICA: return modello_granata(k)
    m=Modello(k); m_telecomando(m); m.info.update(classe='medica',id=k); m.pivot.setdefault('mano_s',(0,0,0)); smussa(m,.12,.4); return m
def uso_e(k,m):
    L=DUR[k]; i=lambda x,y,z:('i',(x,y,z)); S=(.80,.24,-.55)
    if k==CARICA:
        t=TOCCO[k]
        return Uso(m,L,[(.20,(1.6,-2.4,-8.4),(6,6,0)),(.40,(.4,-1.4,-13.0),(0,0,0)),(t,(.4,-1.4,-13.2),(0,0,0)),(.58,(.6,-1.6,-11.6),(4,0,0)),(.76,(3.6,-8.6,-8.8),(20,10,0)),(.86,(4.0,-8.0,-9.0),(14,18,0))],
          [(.20,i(-2.9,-.6,.7),S),(.40,i(-2.6,-.3,1.0),S),(t,i(-2.6,-.3,1.0),S),(.60,(-3.6,-4.4,-10.4),S)],{b:[(0,'fermo'),(t,'via'),(.84,'fermo')] for b in('carica','spia')},d=(1.7,-1.5,.9),segue=.2)
    a=(1.5,-2.3,-8.6); q=(14,-6,2); t=TOCCO[k]; giu=lambda x:M4(None,(0,0,-.30*(morbido(x,t-.05,t)-morbido(x,t+.08,t+.14)))); cop=lambda x:rot_piv(m,'coperchio',(-122*(morbido(x,.26,.36)-morbido(x,.76,.86)),0,0))
    return Uso(m,L,[(.18,a,q),(t-.03,a,q),(t,(1.5,-2.4,-8.75),(16,-6,2)),(t+.08,a,q),(.84,a,q)],
      [(.20,i(-1.9,-2.2,1.7),S),(.27,i(-1.7,-2.0,1.9),S),(.37,i(-1.7,-.2,2.5),(.74,.40,-.54)),(.45,i(-1.75,-1.45,2.3),S),(t,i(-1.6,-1.35,1.75),S),(t+.08,i(-1.75,-1.45,2.3),S),(.70,(-3.8,-4.8,-9.0),S)],{'pulsante':[(0,giu)],'coperchio':[(0,cop)]},d=(.6,-1.9,-.2),segue=.25)
TP_E={CARICA:{'rightarm':[(0,(0,0,0)),(.2,(-40,-14,0)),(.42,(-82,-10,0)),(.48,(-84,-10,0)),(.7,(-10,0,0)),(1,(0,0,0))],'leftarm':[(0,(0,0,0)),(.2,(-52,26,0)),(.42,(-80,18,0)),(.48,(-80,18,0)),(.65,(-10,0,0)),(1,(0,0,0))]},
 'detonator':{'rightarm':[(0,(0,0,0)),(.18,(-54,-26,0)),(.84,(-54,-26,0)),(1,(0,0,0))],'leftarm':[(0,(0,0,0)),(.2,(-60,34,0)),(.36,(-68,36,0)),(.52,(-60,34,0)),(.7,(-30,10,0)),(1,(0,0,0))]}}
RC_E="controller.render.arsenale.carica"
def scrivi_esplosivi(BP,RP,J,PNG,oggetto,icona,lang,attaccabile,presa_anim,giocatore,A_):
    mod={}; P=pose_m()
    for k in(CARICA,'detonator'):
        m=prepara_e(k); cuoci(m,24,256); u=uso_e(k,m); C,an,parti,_S,_u=anima(k,m,u,TP_E[k])
        if k==CARICA: parti['uso_tp']['bones']={"carica":{"scale":{"0.0":[1.,1.,1.],f"{TOCCO[k]*DUR[k]-.01:.3f}":[1.,1.,1.],f"{TOCCO[k]*DUR[k]:.3f}":[0.,0.,0.],f"{.84*DUR[k]:.3f}":[0.,0.,0.],f"{.9*DUR[k]:.3f}":[1.,1.,1.]}}}
        giocatore(k,{'presa':presa_anim(m,P,C),'uso':an,**corsa(m,P,dict(d=u.d,dd=tuple(u.dd),s=SIN['s'],ds=SIN['ds']))[0]})
        attaccabile(k,m,{'fp':{"loop":True,"bones":{"radice":A_(P['fp'])}},'tp':{"loop":True,"bones":{"radice":A_(P['tp'])}}},{'riposo':{"loop":True,"bones":{"rinculo":{"scale":[1.,1.,1.]}}},**parti},'medica'); mod[k]=m
        nome=GRANATE[k][0] if k==CARICA else TELECOMANDO[0]; lang.append((f"item.arsenale.{k}.name",nome)); PNG(f"{RP}/textures/items/arsenale/{k}.png",icona(m,euler(0,0,-14)@euler(18,0,0)@euler(0,-28,0)))
        oggetto(k,{"minecraft:max_stack_size":16 if k==CARICA else 1,"minecraft:hand_equipped":True,"minecraft:tags":{"tags":["arsenale:braccia"]},"minecraft:interact_button":"action.arsenale.piazza" if k==CARICA else "action.arsenale.detona","minecraft:use_modifiers":{"use_duration":72000,"movement_modifier":1.0,"emit_vibrations":False},"minecraft:cooldown":{"category":f"arsenale:{'carica' if k==CARICA else 'detonatore'}","duration":0.01,"type":"use"}})
    # ---- carica piazzata
    m=mod[CARICA]; n=Modello('charge'); n.__dict__.update(m.__dict__); g=esporta_geo(n,"geometry.arsenale.charge"); G=g['minecraft:geometry'][0]; B={'carica':[],'spia':[]}
    for b in G['bones']:
        if b['name'] in B: B[b['name']]+=b.get('cubes',[])
    # mezzo giro attorno a y: il lato con la spia (+z) diventa il davanti (-z); il retro finisce a z=0
    def gira(c):
        o,s=c['origin'],c['size']; c['origin']=[r4(-(o[0]+s[0])),r4(o[1]-ALT),r4(-(o[2]+s[2])-FONDO)]
        if 'pivot' in c: p=c['pivot']; c['pivot']=[r4(-p[0]),r4(p[1]-ALT),r4(-p[2]-FONDO)]
        if 'rotation' in c: r=c['rotation']; c['rotation']=[r4(-r[0]),r[1],r4(-r[2])]
        if isinstance(c.get('uv'),dict): U=c['uv']; c['uv']={{'north':'south','south':'north','east':'west','west':'east'}.get(f,f):({**v,'uv':[v['uv'][0]+v['uv_size'][0],v['uv'][1]+v['uv_size'][1]],'uv_size':[-v['uv_size'][0],-v['uv_size'][1]]} if f in('up','down') else v) for f,v in U.items()}
        return c
    FONDO=.83
    G['bones']=[{"name":"base","pivot":[0,0,0]},{"name":"carica","parent":"base","pivot":[0,0,0],"cubes":[gira(c) for c in B['carica']]},{"name":"spia","parent":"base","pivot":[1.12,-.45,-1.46-FONDO],"cubes":[gira(c) for c in B['spia']]}]
    G['description'].update(visible_bounds_width=1.5,visible_bounds_height=1.5,visible_bounds_offset=[0,.2,0]); J(f"{RP}/models/entity/arsenale/charge.geo.json",g)
    tx=m.tex.copy()   # copia con la spia luminosa: alfa bassa = luce propria
    for q in m.cubi:
        if q.bone=='spia':
            for x,y_,w,h in q.uv.values(): tx[y_:y_+h,x:x+w,3]=26
    PNG(f"{RP}/textures/entity/arsenale/charge.png",tx)
    e="arsenale:charge"; lang.append((f"entity.{e}.name",GRANATE[CARICA][0]))
    J(f"{BP}/entities/charge.json",{"format_version":"1.21.0","minecraft:entity":{"description":{"identifier":e,"is_spawnable":False,"is_summonable":True,"properties":{"arsenale:face":{"type":"int","range":[0,2],"default":0,"client_sync":True}}},
      "components":{"minecraft:type_family":{"family":["inanimate","arsenale_carica"]},"minecraft:collision_box":{"width":.4,"height":.4},"minecraft:physics":{"has_gravity":False,"has_collision":False},"minecraft:pushable":{"is_pushable":False,"is_pushable_by_piston":False},"minecraft:persistent":{},"minecraft:knockback_resistance":{"value":1.0},
        "minecraft:damage_sensor":{"triggers":[{"cause":"all","deals_damage":"no"}]},"minecraft:fire_immune":{},"minecraft:conditional_bandwidth_optimization":{}}}})
    J(f"{RP}/entity/charge.entity.json",{"format_version":"1.10.0","minecraft:client_entity":{"description":{"identifier":e,"materials":{"default":"entity_alphatest","luce":"entity_emissive_alpha"},"textures":{"default":"textures/entity/arsenale/charge"},"geometry":{"default":"geometry.arsenale.charge"},"render_controllers":[RC_E],"animations":{"posa":"animation.arsenale.charge.posa"},"scripts":{"animate":["posa"],"scale":str(SC_C)}}}})
    J(f"{RP}/render_controllers/arsenale_carica.render_controllers.json",{"format_version":"1.8.0","render_controllers":{RC_E:{"geometry":"Geometry.default","materials":[{"*":"Material.default"},{"spia":"Material.luce"}],"textures":["Texture.default"]}}})
    F="q.property('arsenale:face')"; y=lambda b:r4(b*16/SC_C)
    J(f"{RP}/animations/arsenale_carica.animation.json",{"format_version":"1.8.0","animations":{"animation.arsenale.charge.posa":{"loop":True,"bones":{"base":{"rotation":[f"{F} == 1 ? -90.0 : ({F} == 2 ? 90.0 : 0.0)",0.0,0.0],"position":[0.0,f"{F} == 0 ? {y(ALTO_M)} : ({F} == 2 ? {y(ALTO_S)} : 0.0)",0.0]},"spia":{"scale":"math.mod(q.life_time, 1.0) < 0.15 ? 1.0 : 0.0"}}}}})
    return mod
BLOCCO='plastic_charge'
def scrivi_blocco_carica(BP,RP,J,PNG,lang,m):
    """la carica piazzata: un blocco con tre modelli (muro, pavimento, soffitto) girati nelle quattro direzioni. La spia lampeggia con una texture animata"""
    import copy; from banchi import json as js
    C=[q for q in m.cubi if q.bone in('carica','spia')]; sc=1.62; G=np.diag([-1.,1.,-1.])   # mezzo giro: la spia guarda a nord, verso -z
    # le due di piatto partono dal modello che guarda a nord: davanti (-z) -> alto (+y) o basso (-y)
    VERSI={'wall':G,'floor':np.array([[-1.,0,0],[0,0,-1.],[0,-1.,0]])@G,'ceiling':np.array([[-1.,0,0],[0,0,1.],[0,1.,0]])@G}
    ang=lambda L:np.array([q.R@(np.array(s)*q.s/2)+q.c for q in L for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1),(1,1,-1),(-1,-1,1),(1,-1,-1),(-1,1,1))]); box={}
    for n,M in VERSI.items():
        assert abs(np.linalg.det(M)-1)<1e-6; L=[]
        for q in C: k=copy.copy(q); k.R=M@q.R; k.c=M@q.c*sc; k.s=q.s*sc; L.append(k)
        P=ang(L); a,b=P.min(0),P.max(0); c=(a+b)/2; sposta=np.array([-c[0],8-c[1],-c[2]]); sposta={'wall':lambda v:(v[0],v[1],8-b[2]),'floor':lambda v:(v[0],-a[1],v[2]),'ceiling':lambda v:(v[0],16-b[1],v[2])}[n](sposta)
        for k in L: k.c=k.c+np.array(sposta)
        a,b=a+sposta,b+sposta; h=np.array([max(-a[0],b[0]),0,0]); box[n]={"origin":[r4(max(-8,-h[0])),r4(max(0,a[1])),r4(max(-8,a[2]))],"size":[r4(min(16,2*h[0])),r4(min(16,b[1])-max(0,a[1])),r4(min(8,b[2])-max(-8,a[2]))]}
        o=Modello(BLOCCO); o.__dict__.update(m.__dict__); o.cubi=L; g=esporta_geo(o,f"geometry.arsenale.{BLOCCO}_{n}"); cubi=[]
        for B in g['minecraft:geometry'][0]['bones']:
            for q in B.get('cubes',[]):
                for f in('origin','pivot'):
                    if f in q: q[f][1]=r4(q[f][1]-ALT)
                if B['name']=='spia': q['uv']={f:{"uv":[0,0],"uv_size":[m.W,m.W],"material_instance":"led"} for f in q['uv']}
                cubi.append(q)
        g['minecraft:geometry'][0]['bones']=[{"name":"charge","pivot":[0,0,0],"cubes":cubi}]; g['minecraft:geometry'][0]['description'].update(visible_bounds_width=2,visible_bounds_height=2,visible_bounds_offset=[0,.5,0]); J(f"{RP}/models/blocks/{BLOCCO}_{n}.geo.json",g)
    t=m.tex; piena=t[...,3]>0; rgb=np.where(piena[...,None],t[...,:3],0).astype(np.uint8); pr=piena.astype(np.uint8)
    for _i in range(6): k3=np.ones((3,3),np.uint8); nuova=cv2.dilate(pr,k3); g_=cv2.dilate(rgb,k3); rgb=np.where(pr[...,None]>0,rgb,np.where(nuova[...,None]>0,g_,0)); pr=nuova
    rgb=np.where(pr[...,None]>0,rgb,t[piena][:,:3].mean(0)); PNG(f"{RP}/textures/blocks/arsenale/{BLOCCO}.png",np.dstack([rgb,np.full(piena.shape,255)]).astype(np.uint8))
    led=np.zeros((32,16,4),np.uint8); led[...,3]=255; led[:16,:,:3]=(74,12,12); led[16:,:,:3]=(255,46,34); led[20:28,4:12,:3]=(255,150,120); PNG(f"{RP}/textures/blocks/arsenale/{BLOCCO}_led.png",led)
    p=f"{RP}/textures/terrain_texture.json"; j=js.load(open(p)); j['texture_data'].update({f"arsenale_{BLOCCO}":{"textures":f"textures/blocks/arsenale/{BLOCCO}"},f"arsenale_{BLOCCO}_led":{"textures":f"textures/blocks/arsenale/{BLOCCO}_led"}}); J(p,j)
    J(f"{RP}/textures/flipbook_textures.json",[{"flipbook_texture":f"textures/blocks/arsenale/{BLOCCO}_led","atlas_tile":f"arsenale_{BLOCCO}_led","ticks_per_frame":3,"frames":[1,0,0,0,0,0],"blend_frames":False}])
    p=f"{RP}/blocks.json"; j=js.load(open(p)); j[f"arsenale:{BLOCCO}"]={"sound":"stone"}; J(p,j); lang.append((f"tile.arsenale:{BLOCCO}.name",GRANATE[CARICA][0]))
    S="q.block_state('arsenale:side')"; T="q.block_state('arsenale:turn')"
    J(f"{BP}/blocks/{BLOCCO}.json",{"format_version":"1.21.100","minecraft:block":{"description":{"identifier":f"arsenale:{BLOCCO}","menu_category":{"category":"none"},"states":{"arsenale:side":["wall","floor","ceiling"],"arsenale:turn":[0,1,2,3]}},
      "components":{"minecraft:geometry":f"geometry.arsenale.{BLOCCO}_wall","minecraft:material_instances":{"*":{"texture":f"arsenale_{BLOCCO}","render_method":"opaque","ambient_occlusion":0.0},"led":{"texture":f"arsenale_{BLOCCO}_led","render_method":"opaque","ambient_occlusion":0.0,"face_dimming":False}},
        "minecraft:collision_box":False,"minecraft:selection_box":box['wall'],"minecraft:destructible_by_mining":{"seconds_to_destroy":.35},"minecraft:destructible_by_explosion":False,"minecraft:light_dampening":0,"minecraft:map_color":"#5E5A3C","minecraft:loot":f"loot_tables/blocks/{BLOCCO}.json"},
      "permutations":[{"condition":f"{S} == '{n}'","components":{"minecraft:geometry":f"geometry.arsenale.{BLOCCO}_{n}","minecraft:selection_box":box[n]}} for n in('floor','ceiling')]+[{"condition":f"{T} == {i}","components":{"minecraft:transformation":{"rotation":[0,r,0]}}} for i,r in((1,90),(2,180),(3,-90))]}})
    J(f"{BP}/loot_tables/blocks/{BLOCCO}.json",{"pools":[{"rolls":1,"entries":[{"type":"item","name":f"arsenale:{CARICA}","weight":1}]}]}); print('blocco carica',box); return box
if __name__=='__main__':
    import sys; from vedi_braccia import griglia; T=[]
    for k,xs in((CARICA,(0,.2,.42,.5,.62,.8)),('detonator',(0,.2,.34,.44,.52,.8))):
        m=prepara_e(k); cuoci(m,24,256); u=uso_e(k,m); T+=[immagine(m,u,x,f'{k} {x}') for x in xs]
        t=Tela(640,295,3); [t.disegna(m,M4(euler(14,0,0)@euler(0,g_,0),(x_,-.2,0)),orto=34) for g_,x_ in((-26,-8),(154,8))]; T+=[t.fine((104,112,122))[...,::-1].copy()]+[np.zeros((295,640,3),np.uint8)]
    griglia(T,4,sys.argv[1]); a=cv2.imread(sys.argv[1]); cv2.imwrite(sys.argv[1],cv2.resize(a,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
