import re, os, glob, shutil, uuid, zipfile, sys
from fendenti import *; import ricette as RIC, parti_arma as PA, espositore as ESP; from banchi_ui import scrivi_ui_banchi, ombra; import suoni; from hud import scrivi_hud, hud_id, hud_granata, hud_medica, hud_detonatore, hud_binocolo, tipo_mirino; from binocoli import BINOCOLI, scrivi_binocoli; import rifornimenti as RIF; from granate import GRANATE, scrivi_granate; from corsa import corsa; import addosso as AD; import uniche as UNI; import munizioni_speciali as MS; from esplosivi import scrivi_esplosivi, PORTATA; from mediche import MEDICHE, scrivi_mediche; import equip_nuovi as EN; from componenti import *; from banchi import scrivi_banchi, modello_banco; from finestra import scrivi_finestra; from equipaggiamento import scrivi_equip, EQUIP, PROIETTILI; from manuale import scrivi_manuale; import modificatori as MO; import ottiche as OT; from rivestimenti import RIVESTIMENTI, rivesti, vestito, bomboletta
TAGM="q.equipped_item_any_tag('slot.weapon.mainhand', '%s')"; ATT="q.cooldown_time_remaining('slot.weapon.mainhand') > 0.06"; USO="query.main_hand_item_use_duration > 0.0"; SEGN="c.owning_entity->v.fp_melee_spear_use_attachable_rotation_z"; TESO=f"({USO} || {SEGN} > 500.0)"; VUOTO=f"(!({USO}) && {SEGN} > 200.0 && {SEGN} < 500.0)"   # la corda e' tesa: uso dell'oggetto, oppure il segnale dello script in una variabile pubblica del giocatore che il gioco scrive solo con la lancia in mano
QUI=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(os.path.dirname(QUI),'build'); [shutil.rmtree(f'{OUT}/UltimateCraft_Guns_{k}',ignore_errors=True) for k in('BP','RP')]   # i pacchetti [Compressed] li scrive comprimi.py, da lanciare dopo
BP=OUT+'/UltimateCraft_Guns_BP'; RP=OUT+'/UltimateCraft_Guns_RP'; NS='arsenale:'; VER=[4,0,1]; NOME='UltimateCraft: Guns Expansion'; ETICHETTA='4.0.1'
def J(p,o): stretto='models' in p or 'varianti' in p; os.makedirs(os.path.dirname(p),exist_ok=True); json.dump(o,open(p,'w'),ensure_ascii=False,indent=None if stretto else 1,separators=(',',':') if stretto else None)
def PNG(p,a):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if '/entity/' in p: k=5 if re.search(r'_s\d\.png$',p) else 3; a=np.where(a[...,3:]>0,np.dstack([(a[...,:3].astype(int)+k//2)//k*k,a[...,3:]]),0).clip(0,255).astype(np.uint8)   # passi di 3: a occhio non cambia, il file pesa un terzo in meno
    cv2.imwrite(p,a[...,[2,1,0,3]],[cv2.IMWRITE_PNG_COMPRESSION,9])
def icona(m,rot,N=64,salta=('mano_d','mano_s','fiamma','ottica'),marg=2,luce=1.28):
    P=np.array([q.R@(np.array(s)*q.s/2)+q.c for q in m.cubi if q.bone not in salta for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1),(1,1,-1),(-1,-1,1),(1,-1,-1),(-1,1,1))])
    Q=P@rot.T; a,b=Q.min(0),Q.max(0); k=(N-2*marg)/max(b[0]-a[0],b[1]-a[1]); c=(a+b)/2
    t=Tela(N,N,8); t.disegna(m,M4(rot,(-c[0],-c[1],0)),orto=k,salta=salta); im=t.fine().astype(float); im[...,:3]=np.clip(im[...,:3]*luce+8,0,255)
    al=im[...,3]; im[...,3]=np.where(al>90,255,0); im[im[...,3]==0]=0
    return im.astype(np.uint8)
import oggetti3d as O3; PNG_=PNG; icona,PNG=O3.ascolta(icona,PNG)   # si ricorda i modelli delle icone
RG=euler(0,0,-32)@euler(12,0,0)@euler(0,112,0); RGp=euler(0,0,-8)@euler(12,0,0)@euler(0,112,0); RM=euler(0,0,-45)@euler(0,70,0)
item_tex={}; lang=[]; cat_items={g[0]:[] for g in GRUPPI}; snd={}; cfgA={};cfgM={}; modelli={}
def oggetto(id,comp,cat='equipment'):
    c={"minecraft:icon":{"textures":{"default":f"arsenale_{id}"}},"minecraft:display_name":{"value":f"item.arsenale.{id}.name"}}; c.update(comp)
    if AD.osso_di(id): c["minecraft:allow_off_hand"]=True
    J(f"{BP}/items/{id}.json",{"format_version":"1.21.100","minecraft:item":{"description":{"identifier":NS+id,"menu_category":{"category":cat}},"components":c}})
    item_tex[f"arsenale_{id}"]={"textures":f"textures/items/arsenale/{id}"}
A_=lambda P:{"rotation":[r4(-P['rot'][0]),r4(-P['rot'][1]),r4(P['rot'][2])],"position":[r4(-P['pos'][0]),r4(P['pos'][1]),r4(P['pos'][2])],"scale":[r4(P['scala'])]*3}
ZERO={"scale":[0.0,0.0,0.0]}; FODERI=set()
def attaccabile(id,m,pose_,parti,azione,ottica=None):
    """pose_: fp/tp statiche in un file a parte, accese direttamente; parti: animazioni dei pezzi mobili guidate dal controller"""
    n=lambda k:f"animation.arsenale.{id}.{k}"; porta=AD.osso_di(id)
    if porta: T=AD.posa_addosso(id,m,pose_['tp']['bones']['radice']['scale'][0]); [pose_[k]['bones'].update(fodero=ZERO) for k in('fp','tp')]; pose_={**pose_,**AD.anim_addosso(id,T,A_)}
    J(f"{RP}/animations/armi/{id}.pose.animation.json",{"format_version":"1.8.0","animations":{n(k):v for k,v in pose_.items()}})
    J(f"{RP}/animations/armi/{id}.parti.animation.json",{"format_version":"1.8.0","animations":{n(k):v for k,v in parti.items()}})
    al={k:n(k) for k in list(pose_)+list(parti)}; al['azione']=f"controller.animation.arsenale.{azione}"
    anim=[{"fp":"c.is_first_person"},{"tp":"!c.is_first_person"}]
    if ottica: anim.append({"ottica":f"c.is_first_person && q.is_sneaking && !({ATT})"})
    anim.append("azione"); fuoco=id in ARMI_FUOCO
    if porta:   # nella seconda mano l'arma sta addosso: niente posa in mano, sparo o ricarica
        M_="c.item_slot != 'off_hand'"; S_="c.item_slot == 'off_hand'"; anim=[{k:f"{v} && {M_}" for k,v in x.items()} if isinstance(x,dict) else {x:M_} for x in anim]+[{"addosso":f"!c.is_first_person && {S_}"},{"via":f"c.is_first_person && {S_}"}]
    mt={"default":"entity_alphatest","enchanted":"entity_alphatest_glint"}
    if fuoco: mt["luce"]="entity_emissive_alpha"
    a_={"format_version":"1.10.0","minecraft:attachable":{"description":{"identifier":NS+id,"materials":mt,"textures":{"default":f"textures/entity/arsenale/{id}","enchanted":"textures/misc/enchanted_item_glint"},"geometry":{"default":f"geometry.arsenale.{id}"},"animations":al,
      "scripts":{"animate":anim},"render_controllers":["controller.render.arsenale.ottica" if ottica else "controller.render.arsenale.fuoco" if fuoco else "controller.render.item_default"]}}}
    if porta:
        d_=a_['minecraft:attachable']['description']; k=id if id in AD.FIANCO else 'cinghia'; d_['geometry']['fodero']=f"geometry.arsenale.fodero.{k}"; d_['textures']['fodero']=f"textures/entity/ucge_addosso/{k}"; d_['render_controllers'].append(AD.RC_ADDOSSO)
        if k not in FODERI: o=AD.accessorio(id,m,pose_['tp']['bones']['radice']['scale'][0]); cuoci(o,12,256); FODERI.add(k); J(f"{RP}/models/entity/arsenale/fodero_{k}.geo.json",AD.geo_accessorio(o,id,f"geometry.arsenale.fodero.{k}")); PNG(f"{RP}/textures/entity/ucge_addosso/{k}.png",o.tex)
    J(f"{RP}/attachables/armi/{id}.json",a_)
    J(f"{RP}/models/entity/arsenale/{id}.geo.json",esporta_geo(m,f"geometry.arsenale.{id}",AD.aggancio(id))); PNG(f"{RP}/textures/entity/arsenale/{id}.png",m.tex)
# ---- animazioni del giocatore
N2="q.is_swimming || q.is_sleeping || q.is_gliding"; MF=f"({FPV} && q.is_sneaking && (v.bob_animation ?? 0.0))"
def presa_anim(m,P,C=None):
    """solo numeri: braccia e compensazione dell'oggetto in prima persona"""
    C=C or posa_base(m,P)[3]
    return {"loop":True,"bones":{b:{"position":canale('pos',c['pos']),"rotation":canale('rot',c['rot']),"scale":[f"{FPV} ? {x:.4f} : 1.0" for x in c['scala']]} for b,c in C.items()}}
def VOCE(id):
    """suono dello sparo, coda dell'ambiente, classe con il silenziatore, famiglia dei suoni di ricarica"""
    d=ARMI_FUOCO[id]; g=d[1]; muta=id in('ombra','spettro','av9','xb4'); q={'pistole':'pistola','mitragliette':'mitra','assalto':'fucile','precisione':'grosso','pompa':'pompa','pesanti':'grosso','archi':'pistola'}[g]
    if g=='archi': return 'arco','silenziata','pistola','bolt'
    if id=='av9': q='grosso'
    coda='silenziata' if muta else 'pompa' if g=='pompa' or id=='gl6' else 'pesante' if g=='precisione' or id=='rl7' else 'pesante' if id=='rg1' else 'fucile' if g=='assalto' or g=='pesanti' or id in('titano','sceriffo','mastino') else 'pistola'
    fol={'pistole':'pistola','mitragliette':'mitra','assalto':'fucile','precisione':'bolt','pompa':'grande','pesanti':'grande'}[g]
    fol={'orso':'ak','av9':'ak','svk63':'ak','cacciatore':'bolt','spettro':'fucile','veterano':'ak','tuono':'grande','gx36':'fucile'}.get(id,fol)
    return ('sil_'+q if muta and id!='xb4' else id),coda,q,fol
def PASSI(id,tipo):
    """suoni della ricarica: [istante 0..1, suono]; l'istante e' quello del colpo secco, che nel file arriva dopo un po' (ANTICIPO)"""
    f=VOCE(id)[3]
    if id in('doppietta','stub12'): return [[.15,'canne_apri'],[.42,'cartuccia'],[.6,'cartuccia'],[.86,'canne_chiudi']]
    if ARMI_FUOCO[id][1]=='archi': return [[.46,'freccia_via'],[.88,'freccia_dentro']]
    if id in('flint','musket','tromb'): return [[.24,'med_strappo'],[.33,'cartuccia'],[.47,'estrai_lama'],[.58,'cartuccia'],[.67,'cartuccia'],[.80,'via_ak'],[.88,'leva_azione']]
    if id=='tri12': return [[.15,'canne_apri'],[.38,'cartuccia'],[.5,'cartuccia'],[.62,'cartuccia'],[.86,'canne_chiudi']]
    if id=='sp12': return [[.2,'canne_apri'],[.52,'cartuccia'],[.86,'canne_chiudi']]
    if id=='xb4': return [[.42,'balestra_tendi'],[.8,'cartuccia_leva']]
    if id=='ft2': return [[.2,'via_grande'],[.62,'dentro_grande'],[.84,'selettore']]
    if id=='rg1': return [[.2,'via_grande'],[.62,'dentro_grande'],[.86,'rail_pronto']]
    if id=='lmg7': return [[.2,'via_grande'],[.62,'nastro_dentro'],[.84,'arma_grande']]
    if id=='rl7': return [[.3,'via_grande'],[.72,'razzo_dentro']]
    if id=='gl6': return [[.14,'canne_apri'],[.3,'cartuccia'],[.42,'cartuccia'],[.54,'cartuccia'],[.66,'cartuccia'],[.86,'canne_chiudi']]
    if tipo=='colpi': c='cartuccia' if id=='rinoceronte' else 'cartuccia_leva'; return [[t,c] for t in(.2,.32,.44,.56,.68)]+[[.9,'pompa_azione' if id=='rinoceronte' else 'leva_azione']]
    if tipo=='tamburo': return [[.13,'tamburo_apri'],[.32,'tamburo_espelli'],[.56,'tamburo_colpi'],[.7,'tamburo_colpi'],[.86,'tamburo_chiudi']]
    if id in('martello_mg','tempesta'): return [[.2,'via_grande'],[.62,'nastro_dentro'],[.84,'arma_grande']]
    return [[.2,'via_'+f],[.62,'dentro_'+f],[.84,'otturatore' if id in('aquila','artico') else 'arma_'+f]]
# comune a tutte le armi da fuoco: via il dondolio in mira e l'oscillazione vanilla del colpo a vuoto (in prima persona)
AT_="(v.attack_time ?? 0.0)"; F_="(v.first_person_item_rotation_factor ?? 0.0)"; Q_=f"(1.0 - {AT_}) * (1.0 - {AT_})"; S1_=f"math.sin({F_} * {AT_} * 112.0)"; R1_=f"math.sin({F_} * {Q_} * 280.0)"
no=lambda e:f"(({FPV} && {AT_} > 0.0) ? ({e}) : 0.0)"
BX=f"({MF} ? -math.sin(-q.walk_distance * 180.0) * (v.hand_bob ?? 0.0) * 9.75 : 0.0)"; BY=f"({MF} ? math.abs(math.cos(-q.walk_distance * 180.0)) * (v.hand_bob ?? 0.0) * 15.0 : 0.0)"
CALMA={"loop":True,"bones":{"rightarm":{"position":[BX+" - "+no(f"math.clamp(-15.5 * {S1_}, -7.0, 999.0) * {S1_}"),BY+" - "+no(f"math.sin({F_} * {Q_} * 200.0) * 7.5 - {F_} * {AT_} * 15.0"),"-1.0 * "+no(f"math.sin({F_} * {AT_} * 120.0) * 1.75")],
  "rotation":["-1.0 * "+no(f"{R1_} * {k}") for k in("-60.0","40.0","20.0")]},"leftarm":{"position":[BX,BY,0.0]},"rightitem":{"position":[0.0,f"{MF} ? -math.sin(q.life_time * 45.0) * 0.5 : 0.0",0.0]}}}
VT="(math.sin((1.0 - math.pow((1.0 - {AT_}), 4.0)) * 180.0))".replace("{AT_}",AT_); nt=lambda e:f"((!{FPV} && {AT_} > 0.0) ? ({e}) : 0.0)"; VX=f"({VT} * 1.2 + math.sin({AT_} * 180.0))"
CALMA_M=json.loads(json.dumps(CALMA)); CALMA_M["bones"]["rightarm"]["rotation"]=[CALMA["bones"]["rightarm"]["rotation"][0]+" + "+nt(f"{VX} * 30.0"),CALMA["bones"]["rightarm"]["rotation"][1]+" + "+nt(f"{VT} != 0.0 ? (-90.0 * {VT} + 30.0) : 0.0"),CALMA["bones"]["rightarm"]["rotation"][2]]
CALMA_M["bones"]["leftarm"]["rotation"]=[nt(f"{VX} * 10.0"),0.0,0.0]; CALMA_M["bones"]["body"]={"rotation":[0.0,"-1.0 * "+nt("(v.attack_body_rot_y ?? 0.0)"),0.0]}
def terza(rx,ry,lx,ly):
    r=lambda x,y,a,b:[f"({FPV} || {N2}) ? 0.0 : ({e})" for e in(f"{x} + q.target_x_rotation - q.is_sneaking * 27.0 - this",f"{y} + math.clamp(q.target_y_rotation, {a}, {b}) - this","-this")]
    return {"loop":True,"bones":{"rightarm":{"rotation":r(rx,ry,-60.0,45.0)},"leftarm":{"rotation":r(lx,ly,-45.0,5.0)}}}
def mira_seq(m,P):
    G0,_,_,C0=posa_base(m,P); G1=G_cam(P['mira']); r0,s0,t0=sR(G0); r1,s1,t1=sR(G1); e0=np.array(deuler(r0)); e1=vicino(deuler(r1),e0); S=[]; prev=C0
    for i in range(5):
        u=i/4; w=u*u*(3-2*u); g=M4v(euler(*(e0*(1-w)+e1*w)),t0*(1-w)+t1*w,s0); Fd,Fs=stato(m,g); C=canali(g,Fd,Fs,P['fp'])
        for b in C: C[b]['rot']=vicino(C[b]['rot'],prev[b]['rot'])
        prev=C; S.append((.15*u,{b:{'pos':C[b]['pos']-C0[b]['pos'],'rot':C[b]['rot']-C0[b]['rot']} for b in C}))
    return S
def rinculo_g(m,d):
    A,L=sparo(m,d); r=A['rinculo']
    if d[4]:
        i=max(v[2] for _,v in r['pos']); s=max(v[0] for _,v in r['rot']); L=.2
        A={'rinculo':{'pos':[(0,(0,0,0)),(.03,(0,0,i)),(.09,(.05,0,i*.4)),(.13,(-.04,0,i*.95)),(.2,(0,0,0))],'rot':[(0,(0,0,0)),(.03,(s,.5,0)),(.09,(s*.4,-.4,0)),(.13,(s,.3,0)),(.2,(0,0,0))]}}
    return A,L
def giocatore(id,an): J(f"{RP}/animations/giocatore/{id}.animation.json",{"format_version":"1.8.0","animations":{f"animation.arsenale.g.{id}.{k}":v for k,v in an.items()}})
GIOC={}
for id in ARMI:
    m=arma_modello(id); cuoci(m,20,512); ossi={q.bone for q in m.cubi}; P=pose(m); nas={"ottica":ZERO} if m.info.get('zoom') or (id in ARMI_FUOCO and any(MO.MODS[k][5].get('scope') for k in MO.adatti(id))) else {}
    ps={'fp':{"loop":True,"bones":{"radice":A_(P['fp'])}},'tp':{"loop":True,"bones":{"radice":A_(P['tp']),**nas}}}; modelli[id]=m; pz={}
    solo=lambda A:{k:v for k,v in A.items() if k in ossi}
    if id in ARMI_FUOCO:
        d=ARMI_FUOCO[id]; z=m.info.get('zoom')
        if z or nas: ps['ottica']={"loop":True,"bones":{"rinculo":ZERO}}   # guardando nel cannocchiale l'arma sparisce: la vista la disegna il riquadro (ottiche.py)
        arco='arco' in m.info; pz['riposo']={"loop":True,"bones":{"rinculo":{"position":[0,0,0]}} if arco else {"fiamma":ZERO}}
        A,L=sparo(m,d); pz['sparo']=in_file(solo(A),L,True if d[4] else "hold_on_last_frame")
        A,L=ricarica(m,d); assert L==d[6]; pz['ricarica']=in_file({k:v for k,v in A.items() if k in ossi or arco and k=='rinculo'},L,"hold_on_last_frame")
        if not arco: pz['ricarica']["bones"]["fiamma"]=ZERO
        g={'presa':presa_anim(m,P),'ricarica':anim_delta(seq(m,P,A,L),L,False,TP_RIC)}
        A,L=rinculo_g(m,d); g['sparo']=anim_delta(seq(m,P,A,L,passo=.08),L,False,TP_COLPO,'' if arco else ' * (q.is_sneaking ? 0.35 : 1.0)')
        if arco: A,L=tendi(m,d); pz.pop('sparo',None); pz['vuoto']={"loop":True,"bones":{"freccia":{"scale":[0.0,0.0,0.0]}}}; pz['tendi']=in_file({k:v for k,v in A.items() if k in ossi},L,"hold_on_last_frame"); g['tendi']=anim_delta(seq(m,P,A,L,passo=.07,morbido=False),L,"hold_on_last_frame",TP_TENDI)
        if not z:
            S=mira_seq(m,P); g['mira']=anim_delta(S,.15,"hold_on_last_frame"); g['mira_via']=anim_delta([(.15-t,x) for t,x in S[::-1]],.15,False)
        g.update(corsa(m,P)[0]); GIOC[id]=g; giocatore(id,g); attaccabile(id,m,ps,pz,'arco' if arco else 'automatica' if d[4] else 'singola',ottica=z)
        tag=["arsenale:braccia"]+(["arsenale:ottica"] if z else [])
        oggetto(id,{"minecraft:max_stack_size":1,"minecraft:hand_equipped":True,"minecraft:can_destroy_in_creative":False,**({"minecraft:damage":7} if id=="musket" else {}),"minecraft:tags":{"tags":tag},"minecraft:interact_button":"action.arsenale.spara",
          "minecraft:use_modifiers":{"use_duration":72000,"movement_modifier":d[14],"emit_vibrations":False},"minecraft:cooldown":{"category":f"arsenale:ric_{id}","duration":0.01,"type":"use"}})
        cfgA[id]={"nome":d[0],"gruppo":d[1],"danno":d[2],"cadenza":d[3],"auto":bool(d[4]),"caricatore":d[5],"ricarica":d[6],"munizione":d[7],"gittata":d[8],"dispersione":d[9],"pallini":d[10],"fov":d[11],"suono":VOCE(id)[0],"coda":VOCE(id)[1],"zitta":VOCE(id)[2],"rinculo":d[13],"perfora":6 if id=='rg1' else 1 if id=='xb4' else 3 if d[1]=='precisione' else 1,"ottica":bool(z),"hud":int(hud_id(id))}
        if id in('rinoceronte','cacciatore'): cfgA[id].update(azione='pompa_azione' if id=='rinoceronte' else 'leva_azione',tipoRicarica='colpi')
        elif 'tamburo' in ossi or id in('doppietta','stub12','sp12','tri12'): cfgA[id]['tipoRicarica']='tamburo'
        cfgA[id]['mirino']=tipo_mirino(id); cfgA[id]['puntino']=13 if 'punto' in ossi else 12
        if z: cfgA[id]['vista']=OT.numero(id)
        if not arco and P['mira']['pos'] is not None and abs(np.array((VISTA@ITEM_FP@T_di(P['mira']))[:3,3])[0])>1: cfgA[id]['miraLibera']=True   # in mira l'arma resta di lato: il puntatore serve ancora
        cfgA[id]['passi']=PASSI(id,cfgA[id].get('tipoRicarica'))
        if id in('aquila','artico'): cfgA[id]['azione']='otturatore'
        if id=='tempesta': cfgA[id]['avvio']=12
        cfgA[id].update(SPECIALI.get(id,{}))
        if id in ESPLOSIVI: r_,v_,g_=ESPLOSIVI[id]; cfgA[id]['esplosivo']={"radius":r_,"speed":v_,"gravity":g_}
        cat_items[d[1]].append(id); nome=d[0]
    else:
        nome,dan,dur,mossa,att,ric=ARMI_MISCHIA[id]
        if id=='motosega':
            A,L=MOTOSEGA; pz={'riposo':{"loop":True,"bones":{"catena":{"position":[0,0,0]}}},'taglio':in_file(solo(A),L,True)}; az='motosega'
            g={'presa':presa_anim(m,P),'taglio':anim_delta(seq(m,P,{'rinculo':{'pos':[(0,(0,0,0)),(.05,(.07,.06,0)),(.1,(-.06,-.05,.05)),(.15,(.05,-.05,0)),(.2,(0,0,0))]}},.2),.2,False)}
        else:
            pz={'riposo':{"loop":True,"bones":{"rinculo":{"position":[0,0,0]}}}}; az='mischia'
            g={'presa':presa_anim(m,P,base_mischia(m,P)[3]),'mossa':anim_colpo(m,P,mossa),**{f'colpo{k+1}':anim_colpo(m,P,n) for k,n in enumerate(combo(id))}}; giri=any(m.info.get('giri',{}).values())
        g.update(corsa(m,P)[0]); giocatore(id,g); attaccabile(id,m,ps,pz,az); pes=id in('ascia','mazza_ferrata','maglio','mazza_chiodata','piede_di_porco')
        c={"minecraft:max_stack_size":1,"minecraft:hand_equipped":True,"minecraft:damage":dan,"minecraft:can_destroy_in_creative":id in('ascia','motosega')}
        if id=='motosega':
            c.update({"minecraft:tags":{"tags":["arsenale:braccia"]},"minecraft:interact_button":"action.arsenale.taglia","minecraft:use_modifiers":{"use_duration":72000,"movement_modifier":.85,"emit_vibrations":False}})
        else:
            c.update({"minecraft:durability":{"max_durability":dur},"minecraft:enchantable":{"slot":"axe" if id=='ascia' else "sword","value":14},"minecraft:repairable":{"repair_items":[{"items":["minecraft:iron_ingot"],"repair_amount":"q.max_durability * 0.25"}]},"minecraft:interact_button":"action.arsenale.mossa","minecraft:cooldown":{"category":f"arsenale:mossa_{id}","duration":float(att),"type":"use"},
              "minecraft:tags":{"tags":["minecraft:is_axe" if id=='ascia' else "minecraft:is_sword","arsenale:braccia" if id in DUE_MANI else "arsenale:braccio"]},"minecraft:swing_duration":{"value":round(min(COLPI[combo(id)[0]][0],.5),2)}})
        if id in('ascia','motosega'): c["minecraft:digger"]={"use_efficiency":True,"destroy_speeds":[{"block":{"tags":"q.any_tag('wood', 'log', 'minecraft:is_axe_item_destructible')"},"speed":8 if id=='ascia' else 14}]}
        oggetto(id,c); cfgM[id]={"danno":dan,"mossa":mossa,"attesa":att,"pesante":pes,"hud":int(hud_id(id))}; cat_items['mischia'].append(id)
    lang.append((f"item.arsenale.{id}.name",nome)); PNG(f"{RP}/textures/items/arsenale/{id}.png",icona(m,RM if m.info['classe']=='mischia' else RGp if m.info['classe']=='pistola' else RG)[...,[0,1,2,3]]); print(id,len(m.cubi),m.W,round(m.dens,1),flush=True)
# ------- munizioni e componenti
def proiettile(m,x,z,d,h,punta,boss='ottone'):
    m.cil((x,h*.32,z),d,h*.62,boss,'y',12); m.cil((x,.05*h,z),d*1.12,h*.05,boss,'y',12); m.cil((x,h*.66,z),d*.82,h*.1,boss,'y',12)
    for i in range(6): m.cil((x,h*(.72+.047*i),z),d*.78*(1-(i/6.3)**2.1),h*.05,punta,'y',12)
def cartuccia(m,x,z,d,h): m.cil((x,h*.12,z),d,h*.24,'ottone','y',12); m.cil((x,.02*h,z),d*1.12,h*.05,'ottone','y',12); m.cil((x,h*.6,z),d*.94,h*.74,'rosso','y',12); m.cil((x,h*.975,z),d*.5,h*.02,'nero','y',8)
def fai(id,nome,dis,rot,cat,ing=None,n=1,tab=None,stack=64):
    m=Modello(id); m.info['classe']='mischia' if ing else 'parte'; dis(m); ing or smussa(m); cuoci(m,10,512); PNG(f"{RP}/textures/items/arsenale/{id}.png",icona(m,rot)); oggetto(id,{"minecraft:max_stack_size":stack},cat); lang.append((f"item.arsenale.{id}.name",nome)); cat_items['munizioni'].append(id); modelli[id]=m
MAT['oliva_g']=((86,92,62),.10,.35,.20,'polimero'); RI=euler(20,0,0)@euler(0,-35,0); par={'9mm':(1.5,3.6,'rame'),'magnum':(1.7,4.4,'acciaio_medio'),'556':(1.0,6.2,'rame'),'762':(1.3,7.4,'rame'),'50':(1.9,10.5,'acciaio')}
for k,(nome,n,ing) in MUNI.items():
    def dis(m,k=k):
        for x,z in((-1.15,0),(0,1.0),(1.15,0)): 
            if k=='40mm': m.cil((x*2.6,1.3,z*2.4),2.5,2.6,'ottone','y',12); m.cil((x*2.6,.1,z*2.4),2.75,.25,'ottone','y',12); [m.cil((x*2.6,2.6+i*.42,z*2.4),2.4*(1-(i/5.2)**2.2),.44,'oliva_g','y',12) for i in range(5)]
            elif k=='rocket':
                if x<0:
                    m.cil((0,1.6,0),1.2,3.4,'oliva_g','y',12); [m.cil((0,y_,0),d_,.72,'oliva_g','y',12) for y_,d_ in((3.5,2.0),(4.1,2.8),(4.8,3.2),(5.5,3.1),(6.2,2.8),(6.9,2.3),(7.5,1.7))]; m.cil((0,4.8,0),3.26,.3,'arancio','y',12); m.cil((0,8.1,0),.8,.7,'ottone','y',12); [m.b((0,.5,0),(3.2,1.4,.16),'acciaio_medio',(0,a_,0)) for a_ in(0,90)]
            elif k=='fuel':
                if x<0: m.cil((0,2.6,0),4.2,5.0,'rosso_f','y',12); m.cil((0,.2,0),4.4,.4,'acciaio_nero','y',12); m.cil((0,5.2,0),4.4,.4,'acciaio_nero','y',12); m.cil((0,5.9,0),1.6,1.0,'acciaio_medio','y',12); m.b((0,6.5,0),(3.2,.4,.6),'acciaio'); m.b((0,2.7,-2.15),(1.7,1.7,.1),'arancio',(0,0,45),bordo=False); m.b((0,2.7,-2.22),(.7,.7,.1),'nero',(0,0,45),bordo=False)
            elif k=='bolt':
                m.cil((x*1.1,4.0,z*1.1),.5,7.4,'carbonio','y',8); m.cil((x*1.1,8.0,z*1.1),.62,.8,'acciaio_chiaro','y',8); m.b((x*1.1,8.8,z*1.1),(.34,1.1,.34),'filo',(0,45,0),bordo=False); [m.b((x*1.1,1.5,z*1.1),(1.7,1.9,.08),'arancio' if a_ else 'bianco',(0,a_,0),bordo=False) for a_ in(0,90)]
            elif k=='cell':
                if x<0: m.b((0,2.8,0),(3.4,5.4,2.4),'polimero_grigio'); m.b((0,.2,0),(3.8,.6,2.8),'polimero'); m.b((0,5.6,0),(3.8,.6,2.8),'polimero'); [m.b((0,1.5+i_*1.3,z_*1.24),(2.4,.8,.08),'luce_b',bordo=False) for i_ in range(3) for z_ in(1,-1)]; [m.b((s_*.9,6.3,0),(.7,.9,.7),'rame_l') for s_ in(1,-1)]
            elif k=='arrow':
                if x<0: MS.fascio(m,MS._lama)
            elif k=='ball':
                m.cil((x*1.5,2.4,z*1.5),1.7,4.6,'carta_p','y',10); m.cil((x*1.5,.1,z*1.5),1.8,.3,'carta_p','y',10); m.cil((x*1.5,4.9,z*1.5),1.5,.5,'acciaio_an','y',10); m.cil((x*1.5,5.3,z*1.5),1.0,.5,'acciaio_an','y',10); m.cil((x*1.5,3.9,z*1.5),1.78,.24,'corda','y',10); m.cil((x*1.5,1.2,z*1.5),1.78,.24,'corda','y',10)
            elif k=='flare':
                if x<0: MS.razzo(m,'bianco','arancio')
            elif k=='cal12': cartuccia(m,x*1.55,z*1.4,2.1,6.2)
            else: d,h,p=par[k]; proiettile(m,x*d,z*d,d,h,p)
    fai('muni_'+k,nome,dis,RI,'items',ing,n,ING_MUNI)
for k,(n_,f,R_,_d,_c) in COMPONENTI.items(): fai(k,n_,f,R_,'items')
cat_items['materie']=list(MATERIE); cat_items['munizioni']=[x for x in cat_items['munizioni'] if x not in MATERIE]
for a,b in FORNACE.items(): J(f"{BP}/recipes/{a}.json",{"format_version":"1.20.10","minecraft:recipe_furnace":{"description":{"identifier":NS+a},"tags":["furnace","blast_furnace"],"input":NS+b,"output":NS+a}})
os.makedirs(BP+'/scripts',exist_ok=True); scrivi_banchi(BP,RP,J,PNG,lang); cat_items['mod']=list(MO.MODS)
def mira_extra(id,m,asse):
    # seconda serie di pose di mira, all'altezza del mirino montato
    v=(m.info['mira'],m.info.get('zoom')); m.info['mira']=asse; m.info['zoom']=None; P=pose(m); S=mira_seq(m,P); g=GIOC[id]; g['mira_o']=anim_delta(S,.15,"hold_on_last_frame"); g['mira_via_o']=anim_delta([(.15-t,x) for t,x in S[::-1]],.15,False); m.info['mira'],m.info['zoom']=v; giocatore(id,g)
for id in [x for x in ARMI_FUOCO if MO.adatti(x)]:
    t=icona(modelli[id],RGp if modelli[id].info['classe']=='pistola' else RG); cv2.circle(t,(55,9),6,(20,24,30,255),-1); cv2.circle(t,(55,9),4,(250,150,40,255),-1); PNG(f"{RP}/textures/items/arsenale/{id}_mod.png",t); item_tex[f"arsenale_{id}_mod"]={"textures":f"textures/items/arsenale/{id}_mod"}
print('varianti',MO.scrivi_mod(BP,RP,J,PNG,icona,lang,oggetto,item_tex,modelli,mira_extra,ATT,tuple(RIVESTIMENTI)))
for r,c in RIVESTIMENTI.items():   # rivestimenti: texture, icone e oggetti di tutte le armi, anche da mischia
    for id in ARMI:
        m=modelli[id]
        with vestito(m,r):
            PNG(f"{RP}/textures/entity/arsenale/{id}_s{r}.png",m.tex); t=icona(m,RM if m.info['classe']=='mischia' else RGp if m.info['classe']=='pistola' else RG,luce=1.55 if c.get('scura') else 1.3); al=t[...,3]>0; k=np.ones((3,3),np.uint8); giro=(cv2.dilate(al.astype(np.uint8),k)>0)&~al; t[giro]=(96,101,110,255) if c.get('scura') else t[giro]
        PNG(f"{RP}/textures/items/arsenale/{id}_s{r}.png",t); item_tex[f"arsenale_{id}_s{r}"]={"textures":f"textures/items/arsenale/{id}_s{r}"}; lang.append((f"item.arsenale.{id}_s{r}.name",f"{(ARMI_FUOCO.get(id) or ARMI_MISCHIA[id])[0]} {c['nome']}"))
        if id in ARMI_FUOCO and MO.adatti(id): t=t.copy(); cv2.circle(t,(55,9),6,(20,24,30,255),-1); cv2.circle(t,(55,9),4,(250,150,40,255),-1); PNG(f"{RP}/textures/items/arsenale/{id}_mod_s{r}.png",t); item_tex[f"arsenale_{id}_mod_s{r}"]={"textures":f"textures/items/arsenale/{id}_mod_s{r}"}
        MO.rivestita(BP,RP,J,id,'',r,json.load(open(f"{RP}/attachables/armi/{id}.json")),json.load(open(f"{BP}/items/{id}.json")))
    m=Modello(c['oggetto']); m.info['classe']='parte'; bomboletta(m,*c['latta']); smussa(m); cuoci(m,16,256); PNG(f"{RP}/textures/items/arsenale/{c['oggetto']}.png",icona(m,euler(0,0,-16)@euler(16,0,0)@euler(0,28,0))); oggetto(c['oggetto'],{"minecraft:max_stack_size":16},'items'); lang.append((f"item.arsenale.{c['oggetto']}.name",c['oggetto_nome'])); cat_items['mod'].append(c['oggetto'])
MS.scrivi_amo(PNG,RP,oggetto,icona,lang,modelli); MS.scrivi_colpi(PNG,RP,oggetto,icona,lang,modelli); cat_items['munizioni']+=list(MS.AMO)+list(MS.COLPI); modelli.update(scrivi_binocoli(BP,RP,J,PNG,oggetto,icona,lang,attaccabile,presa_anim,giocatore,A_,ATT)); RIF.scrivi_cassa(BP,RP,J,PNG,lang); cat_items['uniche']=UNI.scrivi_uniche(BP,RP,J,PNG,oggetto,icona,lang,item_tex,modelli,AD.aggancio,{'lunga':RG,'pistola':RGp,'mischia':RM}); cat_items['equip']=list(EQUIP); modelli_e=scrivi_equip(BP,RP,J,PNG,oggetto,icona,lang); EN.scrivi_vela(RP,J,PNG); modelli.update(scrivi_granate(BP,RP,J,PNG,oggetto,icona,lang,attaccabile,presa_anim,giocatore,A_,ZERO)); modelli.update(scrivi_esplosivi(BP,RP,J,PNG,oggetto,icona,lang,attaccabile,presa_anim,giocatore,A_)); cat_items['granate']=[*GRANATE,'detonator']; modelli.update(scrivi_mediche(BP,RP,J,PNG,oggetto,icona,lang,attaccabile,presa_anim,giocatore,A_)); cat_items['mediche']=list(MEDICHE); scrivi_finestra(BP,RP,J,PNG,{k:v[0] for k,v in ARMI_FUOCO.items()},GRUPPI,modelli); cat_items['banchi']=['parts_bench','ammo_bench','assembly_bench','mod_bench','weapon_display','range_target','field_manual']; m=modello_banco('range_target'); m.info['classe']='banco'; PNG(f"{RP}/textures/items/arsenale/range_target.png",icona(m,euler(16,0,0)@euler(0,150,0))); m=modello_banco('ammo_bench'); PNG(f"{RP}/textures/items/arsenale/ammo_bench.png",icona(m,euler(20,0,0)@euler(0,150,0)))
import esplosivi as ES_; ES_.scrivi_blocco_carica(BP,RP,J,PNG,lang,modelli['gr_sticky'])
# ------- pezzi di ogni arma, progetti, ricette, espositore, finestre dei banchi (4.0)
PEZZI_C,PROG_C=PA.scrivi_pezzi(RP,J,PNG,oggetto,icona,lang,{'lunga':RG,'pistola':RGp,'mischia':RM}); print('pezzi',sum(map(len,PEZZI_C.values())),'progetti',len(PROG_C),'ricette',RIC.scrivi_ricette(BP,J))
os.makedirs(BP+'/scripts',exist_ok=True); ESP.scrivi_espositore(BP,RP,J,PNG,icona,lang,lambda t:open(BP+'/scripts/poses.js','w').write(t),modelli)
_ic=lambda k:cv2.imread(f"{RP}/textures/items/arsenale/{k}.png",-1); SAG={'sight':'p_lupo_sight','barrel':'p_lupo_barrel','receiver':'p_lupo_receiver','stock':'p_lupo_stock','pump':'p_rinoceronte_pump','mag':'p_lupo_mag','grip':'p_lupo_grip','progetto':'bp_lupo','muzzle':'a_sup','rail':'a_grip','latta':'coat_black','modulo':'um_opus','arma':'lupo'}; SAG={a:next(x for x in(b,'a_brake','a_scope') if os.path.exists(f"{RP}/textures/items/arsenale/{x}.png")) for a,b in SAG.items()}; print('sagome',SAG)
scrivi_ui_banchi(RP,J,PNG,{a:ombra(_ic(b)) for a,b in SAG.items()})
scrivi_manuale(BP,RP,J,PNG,oggetto,icona,lang,lambda i,L:J(f"{BP}/recipes/{i}.json",{"format_version":"1.20.10","minecraft:recipe_shapeless":{"description":{"identifier":NS+i},"tags":["crafting_table"],"ingredients":[{"item":x} for x in L],"unlock":[{"item":L[0]}],"result":{"item":NS+i,"count":1}}}),modelli,GRUPPI,{k:v[0] for k,v in ARMI_FUOCO.items()})
# ------- catalogo, lingue, texture
J(f"{BP}/item_catalog/crafting_item_catalog.json",{"format_version":"1.21.60","minecraft:crafting_items_catalog":{"categories":[
 {"category_name":"equipment","groups":[{"group_identifier":{"icon":NS+i,"name":f"arsenale:itemGroup.name.{g}"},"items":[NS+x for x in cat_items[g]]} for g,_,i in GRUPPI[:-1]]+[{"group_identifier":{"icon":NS+cat_items['uniche'][0],"name":"arsenale:itemGroup.name.uniche"},"items":[NS+x for x in cat_items['uniche']]}]+[{"group_identifier":{"icon":NS+"bino_field","name":"arsenale:itemGroup.name.binocoli"},"items":[NS+x for x in BINOCOLI]},{"group_identifier":{"icon":NS+"plate_carrier","name":"arsenale:itemGroup.name.equip"},"items":[NS+x for x in cat_items['equip']]},{"group_identifier":{"icon":NS+"gr_frag","name":"arsenale:itemGroup.name.granate"},"items":[NS+x for x in cat_items['granate']]},{"group_identifier":{"icon":NS+"med_kit","name":"arsenale:itemGroup.name.mediche"},"items":[NS+x for x in cat_items['mediche']]}]},
 {"category_name":"items","groups":[{"group_identifier":{"icon":NS+"steel_ingot","name":"arsenale:itemGroup.name.materie"},"items":[NS+x for x in cat_items['materie']]},{"group_identifier":{"icon":NS+"bp_lupo","name":"arsenale:itemGroup.name.progetti"},"items":[NS+x for x in PROG_C]},*[{"group_identifier":{"icon":NS+PEZZI_C[g][0],"name":f"arsenale:itemGroup.name.pezzi_{g}"},"items":[NS+x for x in PEZZI_C[g]]} for g in PEZZI_C],{"group_identifier":{"icon":NS+GRUPPI[-1][2],"name":"arsenale:itemGroup.name.munizioni"},"items":[NS+x for x in cat_items['munizioni']]},{"group_identifier":{"icon":NS+"a_scope","name":"arsenale:itemGroup.name.mod"},"items":[NS+x for x in cat_items['mod']]},{"group_identifier":{"icon":NS+"assembly_bench","name":"arsenale:itemGroup.name.banchi"},"items":[NS+x for x in cat_items['banchi']]}]}]}})
lang+=[("arsenale:itemGroup.name.progetti","Weapon Blueprints")]+[(f"arsenale:itemGroup.name.pezzi_{g}",f"Parts: {n}") for g,n,_ in GRUPPI if g in PEZZI_C]
lang+= [("arsenale:itemGroup.name.binocoli","Binoculars"),("action.arsenale.guarda","Use"),("arsenale:itemGroup.name.banchi","Workbenches & Manual"),("arsenale:itemGroup.name.granate","Explosives"),("arsenale:itemGroup.name.uniche","Unique Weapons"),("arsenale:itemGroup.name.mediche","Medical Supplies"),("arsenale:itemGroup.name.materie","Gunsmith Materials"),("arsenale:itemGroup.name.equip","Body Gear"),("arsenale:itemGroup.name.mod","Attachments & Coatings")]+[(f"arsenale:itemGroup.name.{g}",n) for g,n,_ in GRUPPI]+[("action.arsenale.spara","Fire"),("action.arsenale.mossa","Special"),("action.arsenale.taglia","Cut"),("action.arsenale.lancia","Throw"),("action.arsenale.leggi","Read"),("action.arsenale.cura","Heal"),("action.arsenale.piazza","Place"),("action.arsenale.detona","Detonate"),("action.arsenale.scegli","Choose")]
for p,descr in((BP,"Behavior pack: items, recipes and scripts. Requires the resource pack."),(RP,"Resource pack: 3D models, textures, animations and sounds.")):
    os.makedirs(p+'/texts',exist_ok=True); J(p+'/texts/languages.json',["en_US","it_IT"])
    for l in("en_US","it_IT"): open(f"{p}/texts/{l}.lang",'w').write(f"pack.name={NOME}\npack.description={descr} v{ETICHETTA}\n"+"".join(f"{a}={b}\n" for a,b in(lang if p==RP else [])))
J(f"{RP}/textures/item_texture.json",{"resource_pack_name":"ultimatecraft_guns","texture_name":"atlas.items","texture_data":item_tex})
# ------- controller
st=lambda an,tr,**k:{"animations":an,"transitions":[{a:x} for a,x in tr],**k}
fz=lambda loop:{"initial_state":"riposo","states":{"riposo":st(["riposo"],[("ricarica",ATT),("sparo",USO)]),"sparo":st(["sparo"],[("ricarica",ATT),("riposo",f"!({USO})" if loop else f"q.all_animations_finished && !({USO})")]),"ricarica":st(["ricarica"],[("riposo",f"!({ATT})")])}}
J(f"{RP}/animation_controllers/arsenale.animation_controllers.json",{"format_version":"1.10.0","animation_controllers":{
 "controller.animation.arsenale.singola":fz(0),"controller.animation.arsenale.automatica":fz(1),
 "controller.animation.arsenale.arco":{"initial_state":"riposo","states":{"riposo":st(["riposo"],[("ricarica",ATT),("vuoto",VUOTO),("tendi",TESO)]),"vuoto":st(["vuoto"],[("ricarica",ATT),("riposo",f"!{VUOTO}")]),"tendi":st(["tendi"],[("ricarica",ATT),("vuoto",VUOTO),("riposo",f"!{TESO}")]),"ricarica":st(["ricarica"],[("riposo",f"!({ATT})")])}},
 "controller.animation.arsenale.granata":{"initial_state":"riposo","states":{"riposo":st(["riposo"],[("ricarica",ATT)]),"ricarica":st(["ricarica"],[("riposo",f"!({ATT})")])}},
 "controller.animation.arsenale.medica":{"initial_state":"riposo","states":{"riposo":st(["riposo"],[("uso",ATT)]),"uso":st([{"uso_fp":"c.is_first_person"},{"uso_tp":"!c.is_first_person"}],[("riposo",f"!({ATT})")])}},
 "controller.animation.arsenale.motosega":{"initial_state":"riposo","states":{"riposo":st(["riposo"],[("taglio",USO)]),"taglio":st(["taglio"],[("riposo",f"!({USO})")])}},
 "controller.animation.arsenale.mischia":{"initial_state":"riposo","states":{"riposo":{"animations":["riposo"]}}}}})
rc=lambda vis:{"geometry":"Geometry.default","materials":[{"*":"Material.default"},{"fiamma":"Material.luce"},{"punto":"Material.luce"}],"textures":["Texture.default"],"part_visibility":[{"*":True},{"fiamma":USO}]+vis}
J(f"{RP}/render_controllers/arsenale.render_controllers.json",{"format_version":"1.8.0","render_controllers":{"controller.render.arsenale.fuoco":rc([]),AD.RC_ADDOSSO:{"geometry":"Geometry.fodero","materials":[{"*":"Material.default"}],"textures":["Texture.fodero"]},"controller.render.arsenale.ottica":rc([{"ottica":f"q.is_sneaking && !({ATT})"}])}})
# braccia della skin visibili in prima persona. Percorso proprio: con lo stesso nome del file vanilla ne nasconderebbe gli altri controller.
nomi=lambda L:"q.is_item_name_any('slot.weapon.mainhand', "+", ".join(f"'{NS}{x}'" for x in L)+")"
due=[x for x in ARMI if x in ARMI_FUOCO or x=='motosega' or x in DUE_MANI]; una=[x for x in ARMI if x not in due]; ott=[x for x in ARMI_FUOCO if modelli[x].info.get('zoom')]+list(BINOCOLI); due+=list(BINOCOLI)
MIRA=f"(q.is_sneaking && ({nomi(ott)} || {TAGM%'arsenale:ottica'} || (v.ucge_zoom ?? 0.0) > 0.5) && !({ATT}))"
DUE=f"(((v.ucge_mani ?? 0.0) > 1.5 || {nomi(due)} || {TAGM%'arsenale:braccia'}) && !{MIRA})"; UNA=f"(((v.ucge_mani ?? 0.0) > 0.5 && (v.ucge_mani ?? 0.0) < 1.5) || {nomi(una)} || {TAGM%'arsenale:braccio'})"
# Niente v.two_handed_map / v.mainhand_map_or_photo: esistono solo da Minecraft 1.26.70 e, dove mancano, l'errore annulla tutta l'espressione.
NM="query.get_equipped_item_name(0, 1)"; NO_="query.get_equipped_item_name('off_hand')"; MP=lambda n:f"({n} == 'filled_map' || {n} == 'photo_item')"; UN="(variable.item_use_normalized ?? 0.0)"
VD=f"{NM} == '' || {MP(NM)}"; VS=f"({MP(NM)} && {NO_} == '') || (!query.item_is_charged && !{MIRA} && ({MP(NO_)} || ({UN} > 0.0 && {UN} < 1.0)))"
J(f"{RP}/render_controllers/ucge_braccia.render_controllers.json",{"format_version":"1.8.0","render_controllers":{"controller.render.player.first_person":{"geometry":"Geometry.default","materials":[{"*":"Material.default"}],"textures":["Texture.default"],
  "part_visibility":[{"*":False}]+[{k:f"{VD} || {DUE} || {UNA}"} for k in("rightArm","rightSleeve")]+[{k:f"({VS}) || {DUE}"} for k in("leftArm","leftSleeve")]}}})
giu=lambda b:{"position":{"0.0":[0,f"-9.0 * {FPV}",0],"0.12":[0,f"-4.0 * {FPV}",0],"0.24":[0,f"0.6 * {FPV}",0],"0.34":[0,0,0]}}
J(f"{RP}/animations/giocatore/comuni.animation.json",{"format_version":"1.8.0","animations":{"animation.arsenale.g.vuota":{"loop":False,"animation_length":.05,"bones":{"rightitem":{"position":[0,0,0]}}},"animation.arsenale.g.braccio_libero":AD.BRACCIO(FPV),"animation.arsenale.g.calma":CALMA,"animation.arsenale.g.calma_mischia":CALMA_M,"animation.arsenale.g.terza_due_mani":terza(-42.0,-14.0,-60.0,36.0),
 "animation.arsenale.g.terza_arma":terza(-93.0,0.0,-93.0,42.0),"animation.arsenale.g.terza_binocolo":{"loop":True,"bones":{b:{"rotation":[f"({FPV} || {N2}) ? 0.0 : ((q.is_sneaking ? {a1} + q.target_x_rotation - 27.0 : {a0}) - this)",f"({FPV} || {N2}) ? 0.0 : ((q.is_sneaking ? {y1} + math.clamp(q.target_y_rotation, -45.0, 45.0) : {y0}) - this)",f"({FPV} || {N2}) ? 0.0 : (-this)"]} for b,a0,y0,a1,y1 in(("rightarm",-48.0,-26.0,-116.0,-27.0),("leftarm",-48.0,26.0,-116.0,27.0))}},"animation.arsenale.g.terza_pesante":terza(-48.0,-8.0,-66.0,38.0),"animation.arsenale.g.terza_motosega":terza(-60.0,-6.0,-72.0,34.0),"animation.arsenale.g.estrai":{"loop":False,"animation_length":.34,"bones":{"rightarm":giu(0),"leftarm":giu(0)}}}})
# ------- particelle
a=np.zeros((64,64,4),np.uint8); yy,xx=np.mgrid[0:16,0:16]+.5; r=np.hypot(xx-8,yy-8)
def cella(x,y,rgb,al): c=np.zeros((16,16,4)); c[...,:3]=rgb; c[...,3]=np.clip(al,0,255); a[y:y+16,x:x+16]=c
rn=np.random.default_rng(3)
cella(0,0,np.stack([np.full((16,16),255),215+40*(np.abs(yy-8)<2),120+135*(np.abs(yy-8)<2)],2),255*np.clip(xx/12,0,1)*np.clip(1-np.abs(yy-8)/7,0,1)**1.3)
cella(16,0,np.where(r[...,None]<3,(8,8,8),(60,56,52)),np.where(r<3,255,np.where(r+rn.random((16,16))*2.5<7.5,130,0)))
cella(32,0,(255,214,110),255*np.clip(1-r/6,0,1)); cella(48,0,(205,205,205),150*np.clip(1-r/8,0,1)*(.7+.3*rn.random((16,16))))
cella(0,16,np.stack([(196+40*(yy<7)),(150+40*(yy<7)),(66+30*(yy<7))],2),np.where((np.abs(yy-8)<2.6)&(np.abs(xx-8)<6),255,0)); cella(16,16,np.where((xx<5)[...,None],(200,156,70),(196,36,32)),np.where((np.abs(yy-8)<3.6)&(np.abs(xx-8)<7),255,0))
cella(0,32,np.where(r[...,None]<3,(255,190,180),(255,20,16)),255*np.clip(1-r/7,0,1)); cella(16,32,(255,120,30),np.where((np.maximum(np.abs(xx-8),np.abs(yy-8))>5.2)&(np.maximum(np.abs(xx-8),np.abs(yy-8))<7)&(np.minimum(np.abs(xx-8),np.abs(yy-8))>2),235,np.where(r<1.6,200,0))); cella(32,16,(168,16,14),np.where(r<5.5,255,0)); cella(48,16,np.where((np.abs(xx-9)<1)[...,None],(230,120,40),(86+30*(yy<7)[...,None]*1,94+30*(yy<7)[...,None]*1,60+20*(yy<7)[...,None]*1) if False else np.stack([86+30*(yy<7),94+30*(yy<7),60+20*(yy<7)],2)),np.where((np.abs(yy-8)<np.clip((xx-1)*.9,0,4.5))&(xx<14),255,0)); cella(32,32,np.stack([np.where(np.abs(yy-8)<2,225,70),np.where(np.abs(yy-8)<2,248,170),np.full((16,16),255)],2),255*np.clip(1-np.abs(yy-8)/6,0,1)); cella(48,32,np.where((xx>13)[...,None],(210,214,220),np.where((xx<4)[...,None],(222,112,28),(52,54,60))),np.where((np.abs(yy-8)<1.3)|((xx<4)&(np.abs(yy-8)<4)),255,0)); PNG(f"{RP}/textures/particle/arsenale.png",a)
# petalo, cristallo di ghiaccio, brace: doni delle armi uniche
px,py=xx-8,yy-8; cella(0,48,np.where((np.abs(py)<.8)[...,None],(226,110,146),(246,170,192)),np.where(((px/6.6)**2+(py/(4.4-px*.18))**2<1)&~((px>3.4)&(np.abs(py)<(px-3.4)*.9)),255,0))
cella(16,48,(196,240,255),np.where(((np.minimum(np.abs(px),np.abs(py))<.8)&(r<7.5))|((np.abs(np.abs(px)-np.abs(py))<.9)&(r<6))|((np.abs(np.abs(px)+np.abs(py)-5)<.7)&(np.minimum(np.abs(px),np.abs(py))<2.2)),255,0)); cella(32,48,np.where(r[...,None]<2.6,(255,236,150),(255,120,30)),255*np.clip(1.15-r/6,0,1))
UV=lambda x,y:{"texture_width":64,"texture_height":64,"uv":[x,y],"uv_size":[16,16]}; DIR=["v.dx","v.dy","v.dz"]
def part(id,mat,n,comp,tex="arsenale"): J(f"{RP}/particles/arsenale_{id}.json",{"format_version":"1.10.0","particle_effect":{"description":{"identifier":NS+id,"basic_render_parameters":{"material":mat,"texture":"textures/particle/"+tex}},"components":{"minecraft:emitter_rate_instant":{"num_particles":n},"minecraft:emitter_lifetime_once":{"active_time":.1},**comp}}})
FA="minecraft:particle_appearance_billboard"; SH="minecraft:emitter_shape_point"; rnd=lambda k:[f"{d} + math.random(-{k}, {k})" for d in DIR]
part('tracciante','particles_add',1,{SH:{"direction":DIR},"minecraft:particle_initial_speed":"v.vel","minecraft:particle_lifetime_expression":{"max_lifetime":"v.vita"},"minecraft:particle_motion_dynamic":{},FA:{"size":[.9,.022],"facing_camera_mode":"lookat_direction","direction":{"mode":"derive_from_velocity","min_speed_threshold":.01},"uv":UV(0,0)}})
part('tracciante_c','particles_add',1,{SH:{"direction":DIR},"minecraft:particle_initial_speed":"v.vel","minecraft:particle_lifetime_expression":{"max_lifetime":"v.vita"},"minecraft:particle_motion_dynamic":{},FA:{"size":[1.1,.034],"facing_camera_mode":"lookat_direction","direction":{"mode":"derive_from_velocity","min_speed_threshold":.01},"uv":UV(0,0)},"minecraft:particle_appearance_tinting":{"color":["v.r","v.g","v.b",1]}})
part('foro','particles_blend',1,{SH:{},"minecraft:particle_initial_speed":0,"minecraft:particle_lifetime_expression":{"max_lifetime":12},FA:{"size":[.07,.07],"facing_camera_mode":"direction_z","direction":{"mode":"custom","custom_direction":DIR},"uv":UV(16,0)},"minecraft:particle_appearance_lighting":{}})
part('scintille','particles_add',7,{SH:{"direction":rnd(.7)},"minecraft:particle_initial_speed":"math.random(2, 5)","minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.1, 0.35)"},"minecraft:particle_motion_dynamic":{"linear_acceleration":[0,-12,0]},FA:{"size":[.09,.02],"facing_camera_mode":"lookat_direction","direction":{"mode":"derive_from_velocity","min_speed_threshold":.01},"uv":UV(32,0)}})
part('colpito','particles_alpha',9,{SH:{"direction":rnd(.8)},"minecraft:particle_initial_speed":"math.random(1, 3.2)","minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.2, 0.5)"},"minecraft:particle_motion_dynamic":{"linear_acceleration":[0,-11,0]},FA:{"size":["0.035 + v.particle_random_1 * 0.03","0.035 + v.particle_random_1 * 0.03"],"facing_camera_mode":"lookat_xyz","uv":UV(32,16)},"minecraft:particle_appearance_lighting":{}})
part('fumo','particles_blend',2,{SH:{"direction":rnd(.25)},"minecraft:particle_initial_speed":"math.random(0.5, 1.6)","minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.35, 0.7)"},"minecraft:particle_motion_dynamic":{"linear_acceleration":[0,.5,0],"linear_drag_coefficient":2.5},FA:{"size":["0.05 + v.particle_age * 0.22","0.05 + v.particle_age * 0.22"],"facing_camera_mode":"lookat_xyz","uv":UV(48,0)},"minecraft:particle_appearance_tinting":{"color":[1,1,1,"0.55 * (1.0 - v.particle_age / v.particle_lifetime)"]},"minecraft:particle_appearance_lighting":{}})
part('scia','particles_blend',3,{SH:{"direction":rnd(.5)},"minecraft:particle_initial_speed":"math.random(0.1, 0.6)","minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.6, 1.3)"},"minecraft:particle_motion_dynamic":{"linear_acceleration":[0,.6,0],"linear_drag_coefficient":2},FA:{"size":["0.12 + v.particle_age * 0.35","0.12 + v.particle_age * 0.35"],"facing_camera_mode":"lookat_xyz","uv":UV(48,0)},"minecraft:particle_appearance_tinting":{"color":[1,1,1,"0.7 * (1.0 - v.particle_age / v.particle_lifetime)"]},"minecraft:particle_appearance_lighting":{}})
part('proiettile','particles_alpha',1,{SH:{"direction":DIR},"minecraft:particle_initial_speed":"v.vel","minecraft:particle_lifetime_expression":{"max_lifetime":.075},"minecraft:particle_motion_dynamic":{},FA:{"size":["v.largo","v.alto"],"facing_camera_mode":"lookat_direction","direction":{"mode":"derive_from_velocity","min_speed_threshold":.01},"uv":UV(48,16)},"minecraft:particle_appearance_lighting":{}})
part('vampa','particles_add',2,{SH:{"direction":rnd(.3)},"minecraft:particle_initial_speed":"math.random(0.5, 2)","minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.06, 0.16)"},"minecraft:particle_motion_dynamic":{},FA:{"size":[.22,.22],"facing_camera_mode":"lookat_xyz","uv":UV(32,0)}})
part('fiammone','particles_add',2,{SH:{"direction":rnd(.09)},"minecraft:particle_initial_speed":"math.random(13, 19)","minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.35, 0.62)"},"minecraft:particle_motion_dynamic":{"linear_acceleration":[0,1.5,0],"linear_drag_coefficient":1.1},FA:{"size":["0.10 + v.particle_age * 1.5","0.12 + v.particle_age * 1.7"],"facing_camera_mode":"lookat_xyz","uv":{"texture_width":96,"texture_height":32,"uv":[64,0],"uv_size":[32,32]}},"minecraft:particle_appearance_tinting":{"color":[1,"1.0 - v.particle_age * 0.7","1.0 - v.particle_age * 1.3","1.0 - math.pow(v.particle_age / v.particle_lifetime, 3.0)"]}},"arsenale_nubi")
part('raggio','particles_add',1,{SH:{"direction":DIR},"minecraft:particle_initial_speed":.01,"minecraft:particle_lifetime_expression":{"max_lifetime":.32},FA:{"size":[1.05,"0.07 * (1.0 - v.particle_age / 0.32)"],"facing_camera_mode":"lookat_direction","direction":{"mode":"custom","custom_direction":DIR},"uv":UV(32,32)}})
part('scossa','particles_add',2,{SH:{"direction":rnd(1.0)},"minecraft:particle_initial_speed":"math.random(0.4, 1.6)","minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.08, 0.2)"},"minecraft:particle_motion_dynamic":{},FA:{"size":["0.04 + v.particle_random_1 * 0.05"]*2,"facing_camera_mode":"lookat_xyz","uv":UV(32,32)}})
part('fulmine','particles_add',1,{SH:{"direction":DIR},"minecraft:particle_initial_speed":.01,"minecraft:particle_lifetime_expression":{"max_lifetime":.2},FA:{"size":["v.lungo","0.09 * (1.0 - v.particle_age * 3.5)"],"facing_camera_mode":"lookat_direction","direction":{"mode":"custom","custom_direction":DIR},"uv":UV(32,32)}})
part('spruzzo','particles_alpha',6,{SH:{"direction":rnd(1.0)},"minecraft:particle_initial_speed":"math.random(1, 3)","minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.3, 0.6)"},"minecraft:particle_motion_dynamic":{"linear_acceleration":[0,-10,0]},FA:{"size":["0.05 + v.particle_random_1 * 0.04"]*2,"facing_camera_mode":"lookat_xyz","uv":UV(16,48)},"minecraft:particle_appearance_tinting":{"color":[.3,.95,.85,1]}})
part('buco_nero','particles_blend',1,{SH:{},"minecraft:particle_initial_speed":0,"minecraft:particle_lifetime_expression":{"max_lifetime":.8},FA:{"size":["1.15 * math.min(1.0, v.particle_age * 6.0) * math.min(1.0, (0.8 - v.particle_age) * 8.0)"]*2,"facing_camera_mode":"lookat_xyz","uv":{"texture_width":32,"texture_height":32,"uv":[0,0],"uv_size":[32,32]}}},"arsenale_buco")
part('gorgo','particles_add',46,{"minecraft:emitter_shape_sphere":{"radius":"v.raggio","surface_only":True,"direction":"inwards"},"minecraft:particle_initial_speed":"v.raggio * 1.5","minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.45, 0.66)"},"minecraft:particle_motion_dynamic":{},FA:{"size":[.26,.03],"facing_camera_mode":"lookat_direction","direction":{"mode":"derive_from_velocity","min_speed_threshold":.01},"uv":UV(32,0)}})
_y,_x=np.mgrid[0:32,0:32]-15.5; _r=np.hypot(_x,_y); _b=np.zeros((32,32,4),np.uint8); _b[_r<15.4]=(206,70,30,150); _b[_r<14]=(255,164,58,255); _b[_r<12.4]=(255,232,170,255); _b[_r<11.2]=(2,2,4,255); PNG(f"{RP}/textures/particle/arsenale_buco.png",_b)
part('petalo','particles_alpha',4,{SH:{"direction":rnd(1.0)},"minecraft:particle_initial_speed":"math.random(0.5, 1.6)","minecraft:particle_initial_spin":{"rotation":"math.random(0, 360)","rotation_rate":"math.random(-160, 160)"},"minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(1.2, 2.4)"},"minecraft:particle_motion_dynamic":{"linear_acceleration":["math.cos(v.particle_age * 200) * 0.6",-1.1,"math.sin(v.particle_age * 160) * 0.6"],"linear_drag_coefficient":1.4},FA:{"size":["0.05 + v.particle_random_1 * 0.03"]*2,"facing_camera_mode":"lookat_xyz","uv":UV(0,48)},"minecraft:particle_appearance_lighting":{}})
part('gelo','particles_alpha',5,{SH:{"direction":rnd(1.0)},"minecraft:particle_initial_speed":"math.random(0.4, 1.4)","minecraft:particle_initial_spin":{"rotation":"math.random(0, 360)","rotation_rate":"math.random(-90, 90)"},"minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.5, 1.1)"},"minecraft:particle_motion_dynamic":{"linear_acceleration":[0,-1.4,0],"linear_drag_coefficient":1.5},FA:{"size":["0.05 + v.particle_random_1 * 0.04"]*2,"facing_camera_mode":"lookat_xyz","uv":UV(16,48)}})
part('brace','particles_add',4,{SH:{"direction":rnd(.8)},"minecraft:particle_initial_speed":"math.random(0.6, 2)","minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.4, 1.0)"},"minecraft:particle_motion_dynamic":{"linear_acceleration":[0,1.2,0],"linear_drag_coefficient":1.6},FA:{"size":["0.05 * (1.0 - v.particle_age / v.particle_lifetime * 0.7)"]*2,"facing_camera_mode":"lookat_xyz","uv":UV(32,48)}})
fr=np.zeros((32,64,4),np.uint8); yy,xx=np.mgrid[0:16,0:64]+.5; ay=np.abs(yy-8)
def fr_(m,c): fr[:16][m]=(*c,255)
fr_(ay<1.1,(44,46,50)); fr_((yy>6.9)&(yy<8),(92,96,104)); fr_((xx>4)&(xx<17)&(ay<np.clip((17-xx)*.9,0,5))&(yy<8),(240,126,40)); fr_((xx>4)&(xx<17)&(ay<np.clip((17-xx)*.9,0,5))&(yy>8),(240,240,236)); fr_((xx<3.5)&(ay<1.6),(80,255,120)); fr_((xx>54)&(ay<np.clip((64-xx)*.62,0,4.2)),(206,212,220)); fr_((xx>54)&(ay<.7),(120,126,134))
yy,xx=np.mgrid[0:16,0:16]+.5; qx,qy=xx-8,yy-8; rr=np.hypot(qx,qy)   # da dietro: tre alette e la cocca
for g_,c_ in((-90,(240,126,40)),(30,(240,240,236)),(150,(240,240,236))): ux,uy=math.cos(g_*D),math.sin(g_*D); t_=qx*ux+qy*uy; fr[16:,:16][(t_>0)&(t_<7.6)&(np.abs(qx*uy-qy*ux)<1.0)]=(*c_,255)
fr[16:,:16][rr<2.2]=(80,255,120,255); PNG(f"{RP}/textures/particle/arsenale_freccia.png",fr); VOLO={SH:{"direction":DIR},"minecraft:particle_initial_speed":"v.vel","minecraft:particle_lifetime_expression":{"max_lifetime":"v.vita"},"minecraft:particle_motion_dynamic":{"linear_acceleration":[0,"v.g",0]},"minecraft:particle_motion_collision":{"collision_radius":.05,"coefficient_of_restitution":0,"collision_drag":0,"expire_on_contact":True},"minecraft:particle_appearance_lighting":{}}
part('freccia','particles_alpha',1,{**VOLO,FA:{"size":[.52,.13],"facing_camera_mode":"lookat_direction","direction":{"mode":"derive_from_velocity","min_speed_threshold":.01},"uv":{"texture_width":64,"texture_height":32,"uv":[0,0],"uv_size":[64,16]}}},'arsenale_freccia')
part('freccia_coda','particles_alpha',1,{**VOLO,FA:{"size":[.10,.10],"facing_camera_mode":"lookat_xyz","uv":{"texture_width":64,"texture_height":32,"uv":[0,16],"uv_size":[16,16]}}},'arsenale_freccia')
part('dardo','particles_alpha',1,{SH:{"direction":DIR},"minecraft:particle_initial_speed":"v.vel","minecraft:particle_lifetime_expression":{"max_lifetime":.075},"minecraft:particle_motion_dynamic":{},FA:{"size":[.36,.07],"facing_camera_mode":"lookat_direction","direction":{"mode":"derive_from_velocity","min_speed_threshold":.01},"uv":UV(48,32)},"minecraft:particle_appearance_lighting":{}})
part('laser','particles_add',1,{SH:{},"minecraft:particle_initial_speed":0,"minecraft:particle_lifetime_expression":{"max_lifetime":.09},FA:{"size":[.045,.045],"facing_camera_mode":"lookat_xyz","uv":UV(0,32)}})
part('termico','particles_add',1,{SH:{},"minecraft:particle_initial_speed":0,"minecraft:particle_lifetime_expression":{"max_lifetime":.3},FA:{"size":[.34,.34],"facing_camera_mode":"lookat_xyz","uv":UV(16,32)}})
part('bossolo','particles_alpha',1,{SH:{"direction":rnd(.2)},"minecraft:particle_initial_speed":"math.random(1.8, 2.8)","minecraft:particle_initial_spin":{"rotation":"math.random(0, 360)","rotation_rate":"math.random(400, 1100)"},"minecraft:particle_lifetime_expression":{"max_lifetime":1.6},"minecraft:particle_motion_dynamic":{"linear_acceleration":[0,-9.8,0]},"minecraft:particle_motion_collision":{"collision_drag":4,"coefficient_of_restitution":.35,"collision_radius":.03},FA:{"size":["0.035 + v.cal * 0.02","0.035 + v.cal * 0.02"],"facing_camera_mode":"lookat_xyz","uv":{"texture_width":64,"texture_height":64,"uv":["v.cal * 16",16],"uv_size":[16,16]}},"minecraft:particle_appearance_lighting":{}})
# nubi delle granate: due sbuffi morbidi da 32 pixel, colorati dalla particella
nb=np.zeros((32,96,4),np.uint8); yy,xx=np.mgrid[0:32,0:32]+.5
for k in range(3):
    f=np.zeros((32,32)); rn=np.random.default_rng(20+k)
    for _ in range(11): a_=rn.random()*6.28; d_=rn.random()**.6*7.5; r_=rn.uniform(5,8.5); f=np.maximum(f,np.clip(1.25-np.hypot(xx-16-np.cos(a_)*d_,yy-16-np.sin(a_)*d_)/r_,0,1))
    if k<2: l=205+50*np.clip((22-yy)/22,0,1)+rn.integers(-8,8,(32,32)); nb[:,k*32:k*32+32]=np.dstack([l,l,l,np.round(f*7)/7*255]).clip(0,255)
    else:   # fiamma
        g=np.clip(1.2-np.hypot((xx-16)*(1.25-.45*np.clip((yy-4)/24,0,1)*0+.6*np.clip((14-yy)/14,0,1)),(yy-20)*.72)/9.5,0,1)*(.75+.25*f); q=np.round(g*6)/6; nb[:,64:96]=np.dstack([np.full((32,32),255),70+185*np.clip(q*1.25-.1,0,1),20+190*np.clip(q*1.6-.85,0,1),np.where(q>.12,255*np.clip(q*1.5,0,1),0)]).clip(0,255)
PNG(f"{RP}/textures/particle/arsenale_nubi.png",nb); UN=lambda x:{"texture_width":96,"texture_height":32,"uv":[x,0],"uv_size":[32,32]}; NUBI="arsenale_nubi"
def nube(id,colore,vita,mis):
    part(id,'particles_blend',1,{SH:{"direction":["math.random(-1, 1)","math.random(-0.1, 0.6)","math.random(-1, 1)"]},"minecraft:particle_initial_speed":"math.random(0.1, 0.5)","minecraft:particle_initial_spin":{"rotation":"math.random(0, 360)","rotation_rate":"math.random(-14, 14)"},"minecraft:particle_lifetime_expression":{"max_lifetime":vita},"minecraft:particle_motion_dynamic":{"linear_drag_coefficient":.7},
      FA:{"size":[f"({mis} + v.particle_random_1 * 0.5) * math.min(1.0, 0.35 + v.particle_age * 0.9)"]*2,"facing_camera_mode":"lookat_xyz","uv":{"texture_width":96,"texture_height":32,"uv":["v.particle_random_2 > 0.5 ? 32 : 0",0],"uv_size":[32,32]}},"minecraft:particle_appearance_tinting":{"color":[*colore,"math.min(1.0, v.particle_age * 3.0) * math.min(1.0, (v.particle_lifetime - v.particle_age) * 1.1) * 0.9"]},"minecraft:particle_appearance_lighting":{}},NUBI)
def nuvola(id,colore,vita,mis):
    """una nuvola intera con un solo emettitore: pochi sbuffi grandi che durano (raggio, ritmo al secondo e durata arrivano dallo script)"""
    J(f"{RP}/particles/arsenale_{id}.json",{"format_version":"1.10.0","particle_effect":{"description":{"identifier":NS+id,"basic_render_parameters":{"material":"particles_blend","texture":"textures/particle/"+NUBI}},"components":{"minecraft:emitter_rate_steady":{"spawn_rate":"v.ritmo","max_particles":40},"minecraft:emitter_lifetime_once":{"active_time":"v.durata"},
      "minecraft:emitter_shape_disc":{"plane_normal":[0,1,0],"offset":[0,"math.random(0.2, v.raggio * 0.55)",0],"radius":"v.raggio","direction":["math.random(-1, 1)","math.random(-0.1, 0.4)","math.random(-1, 1)"]},"minecraft:particle_initial_speed":"math.random(0.05, 0.3)","minecraft:particle_initial_spin":{"rotation":"math.random(0, 360)","rotation_rate":"math.random(-8, 8)"},"minecraft:particle_lifetime_expression":{"max_lifetime":vita},"minecraft:particle_motion_dynamic":{},
      FA:{"size":[f"({mis} + v.particle_random_1 * 0.6) * math.min(1.0, 0.45 + v.particle_age * 0.7)"]*2,"facing_camera_mode":"lookat_xyz","uv":{"texture_width":96,"texture_height":32,"uv":["v.particle_random_2 > 0.5 ? 32 : 0",0],"uv_size":[32,32]}},"minecraft:particle_appearance_tinting":{"color":[*colore,"math.min(1.0, v.particle_age * 2.5) * math.min(1.0, (v.particle_lifetime - v.particle_age) * 0.9) * 0.94"]},"minecraft:particle_appearance_lighting":{}}}})
nuvola('nube_fumo',(.86,.87,.88),"math.random(4.0, 5.2)",2.0); nuvola('nube_gas',(.66,.74,.22),"math.random(3.4, 4.4)",1.6)
nube('fumo_rosso',(.92,.16,.12),"math.random(4.0, 6.0)",1.0); nube('fumogeno',(.86,.87,.88),"math.random(3.2, 4.4)",1.5);
part('bagliore','particles_add',1,{SH:{},"minecraft:particle_initial_speed":0,"minecraft:particle_lifetime_expression":{"max_lifetime":.16},FA:{"size":["v.grande * (0.85 + v.particle_random_1 * 0.3)"]*2,"facing_camera_mode":"lookat_xyz","uv":UV(32,0)},"minecraft:particle_appearance_tinting":{"color":["v.r","v.g","v.b",1]}})
part('fiammata','particles_add',1,{SH:{"direction":["math.random(-0.3, 0.3)",1,"math.random(-0.3, 0.3)"]},"minecraft:particle_initial_speed":"math.random(0.6, 1.8)","minecraft:particle_lifetime_expression":{"max_lifetime":"math.random(0.45, 0.95)"},"minecraft:particle_motion_dynamic":{},FA:{"size":["(0.24 + v.particle_random_1 * 0.22) * (1.0 - v.particle_age / v.particle_lifetime * 0.75)","(0.32 + v.particle_random_1 * 0.3) * (1.0 - v.particle_age / v.particle_lifetime * 0.75)"],"facing_camera_mode":"lookat_xyz","uv":UN(64)}},NUBI)
part('lampo','particles_add',1,{SH:{},"minecraft:particle_initial_speed":0,"minecraft:particle_lifetime_expression":{"max_lifetime":.22},FA:{"size":["3.2 * (1.0 - v.particle_age * 3.0)"]*2,"facing_camera_mode":"lookat_xyz","uv":UV(32,0)}})
# numeri del danno sul bersaglio: cifre disegnate, una particella per cifra
cf=np.zeros((16,132,4),np.uint8)
for i,c_ in enumerate("0123456789."):
    g_=np.zeros((64,48),np.uint8); (w_,h_),_b=cv2.getTextSize(c_,cv2.FONT_HERSHEY_DUPLEX,1.7,5); cv2.putText(g_,c_,((48-w_)//2,54),cv2.FONT_HERSHEY_DUPLEX,1.7,255,5); g_=cv2.resize(g_,(12,16),interpolation=cv2.INTER_AREA)>105; b_=cv2.dilate(g_.astype(np.uint8),np.ones((3,3),np.uint8))>0; q_=cf[:,i*12:i*12+12]; q_[b_]=(18,18,20,255); q_[g_]=(255,255,255,255)
PNG(f"{RP}/textures/particle/arsenale_cifre.png",cf)
sg=np.zeros((32,32,4),np.uint8)
for sx in(0,1):
    for sy in(0,1):
        for a_,b_ in(((2,2),(11,5)),((2,2),(5,11))):
            X=sorted((a_[0] if not sx else 31-a_[0],b_[0]-1 if not sx else 32-b_[0])); Y=sorted((a_[1] if not sy else 31-a_[1],b_[1]-1 if not sy else 32-b_[1])); sg[Y[0]:Y[1]+1,X[0]:X[1]+1]=(255,120,40,255)
sg[13:19,13:19]=(255,70,40,255)
PNG(f"{RP}/textures/particle/arsenale_segnale.png",sg)
part('segnale','particles_alpha',1,{SH:{},"minecraft:particle_initial_speed":0,"minecraft:particle_lifetime_expression":{"max_lifetime":.14},FA:{"size":["v.grande","v.grande"],"facing_camera_mode":"lookat_xyz","uv":{"texture_width":32,"texture_height":32,"uv":[0,0],"uv_size":[32,32]}}},"arsenale_segnale")
part('cifra','particles_alpha',1,{SH:{"direction":[0,1,0]},"minecraft:particle_initial_speed":.55,"minecraft:particle_lifetime_expression":{"max_lifetime":.95},"minecraft:particle_motion_dynamic":{"linear_drag_coefficient":1.6},FA:{"size":["v.grande * 0.75","v.grande"],"facing_camera_mode":"lookat_xyz","uv":{"texture_width":132,"texture_height":16,"uv":["v.n * 12",0],"uv_size":[12,16]}},"minecraft:particle_appearance_tinting":{"color":[1,"v.g","v.b",1]}},"arsenale_cifre")
# ------- suoni
EVENTI=suoni.tutti(RP+'/sounds/arsenale'); ANTICIPO=suoni.anticipi(EVENTI,RP+'/sounds/arsenale')
def portata(n):   # distanza piena e distanza massima, in blocchi
    if n.startswith('sparo_sil') or n=='coda_aperto_silenziata': return 4.0,28.0
    if n.startswith(('sparo','esplosione')) and n!='esplosione_lontana': return 10.0,72.0
    if n.startswith('lontano') or n=='esplosione_lontana': return 16.0,64.0
    if n.startswith('coda'): return 8.0,56.0
    if n=='gran_lampo': return 10.0,72.0
    if n in('bersaglio','razzo_scoppio','cassa_atterra'): return 6.0,48.0
    if n in('sparo_sp12','aereo'): return 10.0,72.0
    if n=='sparo_arco': return 4.0,28.0
    return (3.0,24.0) if n in('gran_fumo','gran_vampata','gran_fuoco','paracadute','impatto_pesante','motosega_taglio','otturatore','pompa_azione','leva_azione') else (2.0,16.0)
for n,F in EVENTI.items(): v,w=portata(n); snd['arsenale.'+n]={"category":"player","min_distance":v,"max_distance":w,"sounds":[{"name":"sounds/arsenale/"+f,"volume":1.0,"load_on_low_memory":True} for f in F]}
J(RP+'/sounds/sound_definitions.json',{"format_version":"1.20.20","sound_definitions":snd})
# ------- script e manifest
os.makedirs(BP+'/scripts',exist_ok=True); shutil.copy(QUI+'/script.js',BP+'/scripts/main.js'); shutil.copy(QUI+'/officina.js',BP+'/scripts/benches.js'); shutil.copy(QUI+'/espositore.js',BP+'/scripts/displays.js'); shutil.copy(QUI+'/equip.js',BP+'/scripts/gear.js'); shutil.copy(QUI+'/granate.js',BP+'/scripts/grenades.js'); shutil.copy(QUI+'/cariche.js',BP+'/scripts/charges.js'); shutil.copy(QUI+'/maestria.js',BP+'/scripts/mastery.js'); shutil.copy(QUI+'/medicine.js',BP+'/scripts/medicine.js'); shutil.copy(QUI+'/manuale.js',BP+'/scripts/manual.js'); shutil.copy(QUI+'/impostazioni.js',BP+'/scripts/settings.js'); shutil.copy(QUI+'/modifiche.js',BP+'/scripts/mods.js'); shutil.copy(QUI+'/binocoli.js',BP+'/scripts/binoculars.js'); shutil.copy(QUI+'/rifornimenti.js',BP+'/scripts/supply.js')
jl=lambda o:"{\n"+"".join(f"  {k}: {json.dumps(v,ensure_ascii=False)},\n" for k,v in o.items())+"}"
EK={'nome':'name','gruppo':'group','danno':'damage','cadenza':'fireDelay','auto':'auto','caricatore':'magazine','ricarica':'reload','munizione':'ammo','gittata':'range','dispersione':'spread','pallini':'pellets','fov':'fov','suono':'sound','coda':'tail','zitta':'quiet','rinculo':'recoil','perfora':'pierce','ottica':'scope','hud':'hud','mirino':'crosshair','puntino':'aimDot','vista':'view','miraLibera':'openAim','azione':'action','passi':'reloadSounds','avvio':'spinUp','raffica':'burst','carica':'charge','fiamme':'flames','dardo':'arrow','mod':'mods','esplosivo':'blast','tensione':'draw','fumata':'smoke','razzo':'flare','mossa':'special','attesa':'cooldown','pesante':'heavy','due':'twoHanded'}
EV={'archi':'bows','pistole':'handguns','mitragliette':'smgs','assalto':'rifles','precisione':'snipers','pompa':'shotguns','pesanti':'heavy','colpi':'shells','tamburo':'cylinder','sanguina':'bleed','giro':'spin','scatto':'dash','onda':'slam','affondo':'thrust','fuoricampo':'homerun','mietitura':'reap','motosega':'chainsaw'}
ing=lambda o:{k:{EK[a]:(EV.get(v,v) if a in('gruppo','mossa') else v) for a,v in d.items() if a in EK} for k,d in o.items()}
for k in cfgA: cfgA[k]['mod']=MO.adatti(k)
for k in cfgM: cfgM[k]['nome']=ARMI_MISCHIA[k][0]; cfgM[k]['due']=k in DUE_MANI or k=='motosega'
open(BP+'/scripts/config.js','w').write("// Weapon ids are kept from the first release so existing worlds do not lose items; 'name' is what players see (see also texts/*.lang).\n// fireDelay = ticks between shots (20 ticks = 1 second); reload in seconds (the animation keeps its original length);\n// spread in degrees; fov = zoom while aiming (30 minimum, 110 maximum)\nexport const GUNS = "+jl(ing(cfgA))+";\n\n// cooldown = seconds between two special moves\nexport const MELEE = "+jl(ing(cfgM))+";\n\nexport const AMMO = "+json.dumps({k:v[0] for k,v in MUNI.items()},ensure_ascii=False)+";\n\n// Grenades and rockets: set breakBlocks to true to let them destroy the terrain\nexport const EXPLOSIONS = { breakBlocks: false, causeFire: false };\n\n// The flamethrower sets blocks on fire; false keeps only the flames that hurt\nexport const FLAMES = { burnBlocks: true };\n\n// Hand grenades: fuse, stuck and lasts in seconds, radius and reach in blocks\nexport const GRENADES = "+jl({k:{"name":v[0],"hud":int(hud_granata(k)),**v[4]} for k,v in GRANATE.items()})+";\n\n// Remote Detonator: range in blocks. Plastic explosive opens walls; set breaks to false in gr_sticky to stop it\nexport const DETONATOR = "+json.dumps({"hud":int(hud_detonatore()),"range":PORTATA})+";\n\n// Healing items: time = seconds to use it, heal = health points (2 = one heart), absorb = level of the extra hearts (4 points each), absorbTime, regen, rush and cure in seconds\nexport const MEDICINE = "+jl({k:{"name":v[0],"hud":int(hud_medica(k)),**v[6],"sounds":v[8]} for k,v in MEDICHE.items()})+";\n\n// Kills needed for each rank of a weapon (monsters and players), and what every rank gives: 0.03 = 3% less\nexport const MASTERY = { kills: [10, 30, 75, 150, 300], names: [\"Trained\", \"Skilled\", \"Veteran\", \"Elite\", \"Legend\"], reload: .03, recoil: .04, spread: .04, cooldown: .05 };\n\nexport const MATERIALS = "+json.dumps(MATERIE)+";\n\n// Chance to find Raw Titanium in a block of ore mined without Silk Touch\nexport const TITANIUM = "+json.dumps({"minecraft:iron_ore":.15,"minecraft:deepslate_iron_ore":.3})+";\n\nexport const GEAR = "+json.dumps(list(EQUIP))+";\n\n// Part of the bullet damage stopped by each vest\nexport const VESTS = "+json.dumps(PROIETTILI)+";\n\n// Coatings (skins): the number is the last digit of the item id, 'item' is what the Weapon Mod Bench uses up\nexport const SKINS = "+json.dumps({r:{"name":c['nome'],"item":c['oggetto']} for r,c in RIVESTIMENTI.items()})+";\n\n// Unique weapons: made from a plain weapon with a unique module, on the Weapon Mod Bench. stats multiplies the values of the weapon, fov is added;\n// gifts: streak = every hit in a row on the same target adds step to the damage, max times, until seconds pass; refund = chance that a missed round comes back\nexport const UNIQUES = "+jl(UNI.config_uniche())+";\n\n// Special ammo: one box fills one magazine of any gun that fires bullets or shells. burn and trace in seconds, pierce = more enemies hit in a line\nexport const SPECIAL_AMMO = "+jl(MS.config_amo())+";\n\n// Special arrows and flares: they take the place of the normal ones. pierce = more enemies in a line, blast = radius, shock: stun in seconds\nexport const SPECIAL_ROUNDS = "+jl(MS.config_colpi())+";\n\n// Binoculars: zoom = fields of view (30 minimum), reach in blocks, mark in seconds\nexport const BINOCULARS = "+jl({k:{"name":v[0],"hud":int(hud_binocolo(k)),"view":OT.numero_b(v[5]),**v[4]} for k,v in BINOCOLI.items()})+";\n\n// Supply crates called with a Supply Flare: minutes between two calls, chance of a weapon and of a unique module, loot = [item, least, most, weight]\nexport const SUPPLY = "+json.dumps(RIF.CASSA)+";\n\n// Ticks between the start of a recording and its loudest click, so that the reload sounds match the animation\nexport const SOUND_LEAD = "+json.dumps(ANTICIPO)+";\n\n// Attachments: slot 0 optic, 1 muzzle, 2 rail, 3 magazine. The numbers multiply the values of the gun; fov is added, fovSet replaces it\nexport const MODS = "+jl(MO.config_mod())+";\n")
u=lambda n:str(uuid.uuid5(uuid.NAMESPACE_URL,'arsenale-realistico/'+n)); ME=[1,26,70]
J(BP+'/manifest.json',{"format_version":2,"header":{"name":"pack.name","description":"pack.description","uuid":u('bp'),"version":VER,"min_engine_version":ME},"modules":[{"type":"data","uuid":u('bpd'),"version":VER},{"type":"script","language":"javascript","entry":"scripts/main.js","uuid":u('bps'),"version":VER}],"dependencies":[{"uuid":u('rp'),"version":VER},{"module_name":"@minecraft/server","version":"2.8.0"},{"module_name":"@minecraft/server-ui","version":"2.0.0"}],"metadata":{"product_type":"addon"}})
J(RP+'/manifest.json',{"format_version":2,"header":{"name":"pack.name","description":"pack.description","uuid":u('rp'),"version":VER,"min_engine_version":ME},"modules":[{"type":"resources","uuid":u('rpr'),"version":VER}],"dependencies":[{"uuid":u('bp'),"version":VER}],"capabilities":["pbr"],"metadata":{"product_type":"addon"}})
# ------- icona del pacchetto
ic=[icona(modelli['orso'],euler(0,0,-38)@euler(10,0,0)@euler(0,118,0),232),icona(modelli['katana'],euler(0,0,-52)@euler(0,75,0),232)]
im=np.zeros((256,256,4))
for k in(1,0):
    c=np.pad(ic[k].astype(float),((12,12),(12,12),(0,0))); q=c[...,3:]/255; im=np.dstack([c[...,:3]*q+im[...,:3]*(1-q),np.maximum(im[...,3],c[...,3])])
g=np.linspace(0,1,256)[:,None,None]; bg=np.array([58,66,74])*(1-g)+np.array([24,27,31])*g; bg=np.broadcast_to(bg,(256,256,3)); al=im[...,3:]/255; o=(im[...,:3]*1.15*al+bg*(1-al)).clip(0,255)
for p in(BP,RP): PNG(p+'/pack_icon.png',np.dstack([o,np.full((256,256),255)]).astype(np.uint8))
_gia={json.load(open(f))['minecraft:attachable']['description']['identifier'][9:] for x in('armi','varianti') for f in glob.glob(f'{RP}/attachables/{x}/*.json')}; _i=[os.path.basename(f)[:-5] for f in glob.glob(BP+'/items/*.json')]; [O3.REG.pop(k) for k in list(O3.REG) if k not in _i]; o3=O3.scrivi_3d(RP,J,PNG_,_gia,EQUIP,A_); print('oggetti 3D in mano',len(o3),'senza modello',[k for k in _i if k not in o3 and k not in _gia])
scrivi_hud(RP,modelli,J,PNG,tuple(RIVESTIMENTI)); OT.scrivi_ottiche(RP,PNG)
ARC=f"{OUT}/uncompressed-v{ETICHETTA}.mcaddon"   # solo per prove: la versione ufficiale la scrive comprimi.py
with zipfile.ZipFile(ARC,'w',zipfile.ZIP_DEFLATED) as z:
    for r,_,ff in [x for q in(BP,RP) for x in os.walk(q)]:
        for f in sorted(ff): p=os.path.join(r,f); z.write(p,os.path.relpath(p,OUT))
print(ARC,os.path.getsize(ARC)/1e6,'MB',len(ARMI),'armi')
