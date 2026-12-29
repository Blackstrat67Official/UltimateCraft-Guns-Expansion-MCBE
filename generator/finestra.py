"""Finestra dei due banchi (ui/server_form.json), fatta con i pezzi dell'interfaccia di Minecraft: pannelli, linguette, caselle e pulsanti vanilla.
Cosi' segue anche i pacchetti di texture dell'utente. Le posizioni (SLOT) devono coincidere con quelle di banchi.js"""
from componenti import *; from equipaggiamento import EQUIP, PROIETTILI; import equip_nuovi as EN; from granate import GRANATE; from esplosivi import TELECOMANDO; from mediche import MEDICHE; from hud import hud_id, figura; import modificatori as MO; import uniche as UN; import munizioni_speciali as MS; from binocoli import BINOCOLI; from rivestimenti import RIVESTIMENTI, vestito
L_,A_=318,188; SEGNO='§u§c§g§e'; SCELTO='§0§1'; PRONTO='§0§2'; CHIUSO='§0§3'
TEMI={'parts':dict(segno=SEGNO+'§1',titolo='Gunsmith Parts Bench'),'assembly':dict(segno=SEGNO+'§2',titolo='Weapon Assembly Bench'),'mods':dict(segno=SEGNO+'§4',titolo='Weapon Mod Bench')}; MONTA=SEGNO+'§3'
S=dict(tab=0,cell=8,craft=28,craftMany=29,result=30,name=31,statNames=32,statValues=33,about=34,category=35,cost=36,message=44,total=45)
CN="form_buttons"; TX={"binding_name":"#form_button_text","binding_type":"collection","binding_collection_name":CN}; DET={"binding_type":"collection_details","binding_collection_name":CN}
vista=lambda e,t="#visible":{"binding_type":"view","source_property_name":e,"target_property_name":t}
ha=lambda s:f"(not ((#form_button_text - '{s}') = #form_button_text))"; manca=lambda s:f"((#form_button_text - '{s}') = #form_button_text)"
pieno="(not (#form_button_text = ''))"
AN=lambda x,y,**k:{"anchor_from":"top_left","anchor_to":"top_left","offset":[x,y],**k}
img=lambda t,w,h,x,y,l,b=None:{"type":"image","texture":t,"size":[w,h],"layer":l,**AN(x,y),**({"bindings":b} if b else {})}
TEXB=[{"binding_name":"#form_button_texture","binding_name_override":"#texture","binding_type":"collection","binding_collection_name":CN},{"binding_name":"#form_button_texture_file_system","binding_name_override":"#texture_file_system","binding_type":"collection","binding_collection_name":CN}]
def icona_ui(w,h,x,y,l): return {"type":"image","size":[w,h],"layer":l,**AN(x,y),"bindings":TEXB+[vista("(not ((#texture = '') or (#texture = 'loading')))")]}
def testo(w,x,y,l,scala=1.0,al='left',segno=None):
    o={"type":"label","size":[w,"default"],"layer":l,**AN(x,y),"text":"#form_button_text","localize":False,"shadow":False,"color":"$title_text_color","text_alignment":al,"font_scale_factor":scala,"bindings":[TX]}
    if segno: o["text"]="#etichetta"; o["bindings"]=[TX,vista(f"(#form_button_text - '{segno}')","#etichetta")]
    return o
def tasto(w,h,off,sopra,press,l=3):
    f=lambda t:{"type":"image","texture":t,"size":["100%","100%"],"layer":1}
    return {"$pressed_button_name":"button.form_button_click","size":[w,h],"layer":l,**AN(0,0),"bindings":[DET,TX,vista(pieno)],"controls":[{"default":f(off)},{"hover":f(sopra)},{"pressed":f(press)}]}
def fila(nome,w,h,x,y,figli,l=2): return {nome:{"type":"stack_panel","orientation":"horizontal","size":[w,h],"layer":l,**AN(x,y),"collection_name":CN,"controls":figli}}
def posto(n,i,w,h,controlli): return {f"{n}{i}":{"type":"panel","size":[w,h],"collection_index":i,"controls":controlli}}
V="textures/ui/"
def linguette(n=7):   # il banco dei modificatori ne ha otto, un po' piu' strette
    w=20 if n<8 else 17; return fila('linguette',w*n,25,4,0,[posto('l',S['tab']+i,w,25,[{"tasto@common.button":tasto(w,25,V+"TabTopBack",V+"TabTopBackHover",V+"TabTopBackHover",1)},{"scelta":img(V+"TabTopFront",w,26,0,0,4,[TX,vista(ha(SCELTO))])},{"icona":icona_ui(14 if n<8 else 13,14 if n<8 else 13,3 if n<8 else 2,5 if n<8 else 6,6)}]) for i in range(n)],1)
def casella(i,n='c'): return posto(n,i,26,26,[{"tasto@common.button":tasto(26,26,V+"cell_image",V+"cell_image_normal",V+"recipe_book_touch_cell_selected",1)},{"scelta":img(V+"recipe_book_touch_cell_selected",26,26,0,0,4,[TX,vista(ha(SCELTO))])},{"icona":icona_ui(22,22,2,2,6)}])
def officina():
    """scheda di montaggio: a sinistra le armi e i pezzi che si hanno, a destra l'arma con i suoi quattro attacchi e il rivestimento"""
    c=[{"libro":img(V+"dialog_background_opaque",148,166,0,22,4)},{"banco":img(V+"dialog_background_opaque",168,166,150,22,4)},
     {"titolo":{"type":"label","text":"Weapon Mod Bench","localize":False,"shadow":False,"color":"$title_text_color","layer":6,"size":["default","default"],**AN(158,29)}},{"chiudi@common.close_button":{"$close_button_offset":[-1,23],"layer":20}},linguette(8)]
    uno=lambda n,i,w,h,x,y,k: c.append(fila('f_'+n,w,h,x,y,[posto(n,i,w,h,k)],6))
    uno('armi',S['category'],132,9,8,29,[{"t":testo(132,0,0,2)}]); uno('pezzi',S['about'],132,9,8,95,[{"t":testo(132,0,0,2)}])
    for r in range(4): c.append(fila(f'riga{r}',130,26,9,(40,66,106,132)[r],[casella(S['cell']+r*5+k) for k in range(5)],6))
    uno('messaggio',S['message'],132,22,8,161,[{"t":testo(132,0,0,2,.8)}])
    uno('arma',S['result'],152,56,158,40,[{"cella":img(V+"cell_image",152,56,0,0,1,[TX,vista(pieno)])},{"icona":icona_ui(108,54,22,1,3)}]); uno('nome',S['name'],152,9,158,99,[{"t":testo(152,0,0,2)}])
    c.append(fila('attacchi',152,32,158,110,[posto('a',S['cost']+k,30,32,[{"tasto@common.button":tasto(22,22,V+"cell_image",V+"cell_image_normal",V+"recipe_book_touch_cell_selected",1)|{"offset":[4,0]}},{"no":img(V+"cell_image_red",22,22,4,0,3,[TX,vista(ha(CHIUSO))])},{"icona":icona_ui(18,18,6,2,5)},{"t":testo(30,0,23,4,.7,'center')}]) for k in range(5)],6))
    uno('voci',S['statNames'],48,30,158,146,[{"t":testo(48,0,0,2,.8)}]); uno('barre',S['statValues'],100,30,208,146,[{"t":testo(100,0,0,2,.8)}])
    return {"type":"panel","size":[L_,A_],"layer":40,"bindings":[{"binding_name":"#title_text"},vista(f"(not ((#title_text - '{MONTA}') = #title_text))")],"controls":c}
def finestra(t):
    c=[{"libro":img(V+"dialog_background_opaque",148,166,0,22,4)},{"banco":img(V+"dialog_background_opaque",168,166,150,22,4)},
     {"titolo":{"type":"label","text":TEMI[t]['titolo'],"localize":False,"shadow":False,"color":"$title_text_color","layer":6,"size":["default","default"],**AN(158,29)}},
     {"freccia":img(V+"arrow_large",22,15,244,61,6)},{"chiudi@common.close_button":{"$close_button_offset":[-1,23],"layer":20}}]
    # linguette: quelle dietro stanno sotto il pannello, quella scelta sopra
    c.append(linguette(8))
    uno=lambda n,i,w,h,x,y,k: c.append(fila('f_'+n,w,h,x,y,[posto(n,i,w,h,k)],6))
    uno('categoria',S['category'],132,9,8,29,[{"t":testo(132,0,0,2)}])
    for r in range(4):
        c.append(fila(f'riga{r}',130,26,9,41+r*26,[posto('c',S['cell']+r*5+k,26,26,[{"tasto@common.button":tasto(26,26,V+"cell_image",V+"cell_image_normal",V+"recipe_book_touch_cell_selected",1)},{"manca":img(V+"cell_image_red",26,26,0,0,3,[TX,vista(f"({pieno} and {manca(PRONTO)})")])},{"scelta":img(V+"recipe_book_touch_cell_selected",26,26,0,0,4,[TX,vista(ha(SCELTO))])},{"icona":icona_ui(22,22,2,2,6)}]) for k in range(5)],6))
    uno('messaggio',S['message'],132,34,8,149,[{"t":testo(132,0,0,2,.8)}])
    # come sul tavolo da lavoro: ingredienti, freccia, risultato
    for r in range(2):
        c.append(fila(f'costi{r}',84,27,158,42+r*28,[posto('m',S['cost']+r*4+k,21,27,[{"tasto@common.button":tasto(18,18,V+"cell_image",V+"cell_image_normal",V+"recipe_book_touch_cell_selected",1)},{"icona":icona_ui(16,16,1,1,4)},{"t":testo(24,-3,19,4,.75,'center')}]) for k in range(4)],6))
    uno('risultato',S['result'],42,42,268,47,[{"cella":img(V+"cell_image",42,42,0,0,1,[TX,vista(ha(PRONTO))])},{"rossa":img(V+"cell_image_red",42,42,0,0,1,[TX,vista(manca(PRONTO))])},{"icona":icona_ui(38,38,2,2,3)}])
    uno('nome',S['name'],152,9,158,101,[{"t":testo(152,0,0,2)}]); uno('testo',S['about'],152,15,158,112,[{"t":testo(152,0,0,2,.8)}])
    uno('voci',S['statNames'],48,30,158,128,[{"t":testo(48,0,0,2,.8)}]); uno('barre',S['statValues'],100,30,208,128,[{"t":testo(100,0,0,2,.8)}])
    def crea(w,segno):
        b={"$pressed_button_name":"button.form_button_click",**AN(0,0),"size":[w,20],"layer":3,"$button_text":"#form_button_text","$button_text_binding_type":"collection","$button_text_grid_collection_name":CN,"$button_text_max_size":["100%",10],"bindings":[DET,TX,vista(f"({pieno} and {manca(CHIUSO)})")]}
        o=[{"tasto@common_buttons.light_text_button":b}]
        if segno: o+=[{"spento@common.button":{**tasto(w,20,V+"cell_image",V+"cell_image",V+"cell_image",3),"bindings":[DET,TX,vista(ha(CHIUSO))]}},{"t":{**testo("default",0,0,7,1.0,'center',CHIUSO),"anchor_from":"center","anchor_to":"center"}}]; o[-1]["t"]["bindings"]=o[-1]["t"]["bindings"]+[vista(ha(CHIUSO))]
        return o
    c.append(fila('crea',152,20,158,161,[posto('crea',S['craft'],115,20,crea(113,True)),posto('tanti',S['craftMany'],37,20,crea(37,False))],6))
    return {"type":"panel","size":[L_,A_],"layer":40,"bindings":[{"binding_name":"#title_text"},vista(f"(not ((#title_text - '{TEMI[t]['segno']}') = #title_text))")],"controls":c}
def statistiche(i):
    d=ARMI_FUOCO[i]; es=i in ESPLOSIVI; danno=d[2]*d[10]; f=lambda v:round(max(.05,min(1,v)),2)
    if d[1]=='archi': tiri=SPECIALI[i]['tensione']+d[6]*20; return [["Damage",f((danno/44)**.5)],["Fire rate",f((1/tiri)**.5*1.6)],["Range",f(d[8]/160)],["Control",f(1-d[13]/3)]]
    return [["Damage",f(1 if es else (danno/44)**.5)],["Fire rate",f((1/d[3])**.5 if d[5]>1 else .08)],["Range",f(d[8]/220)],["Control",f(1-d[13]/5)]]
def scrivi_finestra(BP,RP,J,PNG,nomi_armi,gruppi,mod):
    J(f"{RP}/ui/server_form.json",{"namespace":"server_form",**{f"ucge_{t}":finestra(t) for t in TEMI},"ucge_install":officina(),
      "ucge_benches":{"type":"panel","size":[L_,A_],"controls":[{f"{t}@server_form.ucge_{t}":{}} for t in [*TEMI,"install"]]},
      "long_form":{"modifications":[{"array_name":"bindings","operation":"insert_back","value":[{"binding_name":"#title_text"},vista(f"((#title_text - '{SEGNO}') = #title_text)")]}]},
      "main_screen_content":{"modifications":[{"array_name":"controls","operation":"insert_back","value":[{"ucge_form_factory":{"type":"panel","factory":{"name":"server_form_factory","control_ids":{"long_form":"@server_form.ucge_benches"}}}}]}]}})
    def centrale(m,**k): f=figura(m,256,128,**k); xs=np.where(f[...,3].any(0))[0]; ys=np.where(f[...,3].any(1))[0]; return np.roll(f,((128-ys[0]-ys[-1]-1)//2,(256-xs[0]-xs[-1]-1)//2),(0,1))
    for i in mod.keys() & {*ARMI_FUOCO,*ARMI_MISCHIA}:   # arma al centro del riquadro, piu' definita di quella del contatore
        PNG(f"{RP}/textures/ui/ucge/{i}.png",centrale(mod[i]))
        for r in RIVESTIMENTI:
            with vestito(mod[i],r) as m: PNG(f"{RP}/textures/ui/ucge/{i}_s{r}.png",centrale(m))
    for n,u in UN.UNICHE.items(): PNG(f"{RP}/textures/ui/ucge/{u['base']}_u{n}.png",centrale(mod[f"{u['base']}_u{n}"]))
    # ricette per lo script
    ic=lambda i:f"textures/items/arsenale/{i}"; mat={k:{"name":n,"icon":"textures/"+t,**({"suffix":v[1:]} if v[0]=='*' else {"items":["minecraft:"+x for x in v.split('|')]})} for k,(n,t,v) in MATERIALI.items()}
    mat.update({k:{"name":v[0],"icon":ic(k),"items":["arsenale:"+k]} for k,v in COMPONENTI.items()}); mat.update({k:{"name":v[0],"icon":ic(k),"items":["arsenale:"+k]} for k,v in MEDICHE.items()})
    parti=lambda i:{"id":i,"name":COMPONENTI[i][0],"icon":ic(i),"count":RESA.get(i,1),"about":COMPONENTI[i][3],"cost":[[k,n] for k,n in COMPONENTI[i][4].items()]} if i in COMPONENTI else {"id":i,"name":MUNI[i[5:]][0],"icon":ic(i),"count":MUNI[i[5:]][1],"about":f"Makes {MUNI[i[5:]][1]} rounds at a time.","cost":[[k,n] for k,n in COSTO_MUNI[i[5:]].items()]}
    arma=lambda i:{"id":i,"name":nomi_armi[i],"icon":ic(i),"count":1,"about":f"Full draw in {SPECIALI[i]['tensione']/20:.1f} seconds. Hold to draw, let go to shoot." if ARMI_FUOCO[i][1]=='archi' else f"{ARMI_FUOCO[i][5]} round{'s' if ARMI_FUOCO[i][5]>1 else ''}, {MUNI[ARMI_FUOCO[i][7]][0]}","stats":statistiche(i),"cost":[[k,n] for k,n in ASSEMBLAGGIO[i].items()]}
    veste=lambda i:{"id":i,"name":EQUIP[i][0],"icon":ic(i),"count":1,"about":EQUIP[i][5],"stats":[["Armor",round(EQUIP[i][3]/8,2)],["Durability",round(EQUIP[i][4]/740,2)]],"cost":[[k,n] for k,n in EQUIP[i][6].items()]}
    pezzo=lambda k:{"id":k,"name":MO.MODS[k][0],"icon":ic(k),"count":1,"about":MO.MODS[k][6],"cost":[[a,n] for a,n in MO.MODS[k][7].items()]}
    B={'parts_bench':{"name":"Gunsmith Parts Bench","theme":TEMI['parts']['segno'][len(SEGNO):],"hint":"Red means that something is missing. Tap an ingredient to see its name. Steel and titanium come from a furnace.","sounds":["arsenale.otturatore","arsenale.selettore"],"tabs":[{"name":n,"icon":ic(i),"recipes":[parti(x) for x in L]+([{"id":k,"name":v[0],"icon":ic(k),"count":MS.RESA_AMO,"about":v[3],"cost":[[a,n_] for a,n_ in v[4].items()]} for k,v in MS.AMO.items()]+[{"id":k,"name":v[0],"icon":ic(k),"count":v[4],"about":v[2],"cost":[[a,n_] for a,n_ in v[3].items()]} for k,v in MS.COLPI.items()] if n=="Special Ammo" else [])} for n,i,L in SCHEDE_PARTI]+[{"name":"Explosives","icon":ic('gr_frag'),"recipes":[{"id":k,"name":v[0],"icon":ic(k),"count":2,"about":v[2],"cost":[[a,n] for a,n in v[3].items()]} for k,v in GRANATE.items()]+[{"id":"detonator","name":TELECOMANDO[0],"icon":ic('detonator'),"count":1,"about":TELECOMANDO[2],"cost":[[a,n] for a,n in TELECOMANDO[3].items()]}]},{"name":"Medical Supplies","icon":ic('med_kit'),"recipes":[{"id":k,"name":v[0],"icon":ic(k),"count":v[4],"about":v[2],"cost":[[a,n] for a,n in v[3].items()]} for k,v in MEDICHE.items()]}]},
       'assembly_bench':{"name":"Weapon Assembly Bench","theme":TEMI['assembly']['segno'][len(SEGNO):],"hint":"Make the parts at the Gunsmith Parts Bench, then put them together here.","sounds":["arsenale.dentro_fucile","arsenale.arma_fucile"],"tabs":[{"name":n,"icon":ic(i),"recipes":[arma(x) for x in ARMI_FUOCO if ARMI_FUOCO[x][1] in g]} for g,n,i in [(('pistole','mitragliette'),"Handguns & SMGs",'vipera')]+[((g,),n,i) for g,n,i in gruppi if g not in('mischia','munizioni','pistole','mitragliette')]]+[{"name":"Body Gear","icon":ic('plate_carrier'),"recipes":[veste(x) for x in EQUIP if x not in EN.NUOVI]+[{"id":k,"name":v[0],"icon":ic(k),"count":1,"about":v[2],"cost":[[a,n] for a,n in v[3].items()]} for k,v in BINOCOLI.items()]},{"name":"Special Gear","icon":ic('mastiff_helmet'),"recipes":[veste(x) for x in EN.NUOVI]}]},
       'mod_bench':{"name":"Weapon Mod Bench","theme":TEMI['mods']['segno'][len(SEGNO):],"install":MONTA[len(SEGNO):],"hint":"Attachments fit only their own kind of weapon.","sounds":["arsenale.via_bolt","arsenale.dentro_bolt"],"tabs":[{"name":"Your weapons","icon":"textures/ui/anvil_icon","install":True,"recipes":[]}]+[{"name":n,"icon":ic(i),"recipes":[pezzo(k) for k in MO.MODS if MO.MODS[k][1]==g]} for g,n,i in (('pistole',"Handgun Attachments",'h_sup'),('mitragliette',"SMG Attachments",'s_holo'),('assalto',"Rifle Attachments",'a_scope'),('precisione',"Sniper Attachments",'n_thermal'),('pompa',"Shotgun Attachments",'g_choke'),('pesanti',"Heavy Attachments",'v_barrel'))]+[{"name":"Coatings & Modules","icon":ic(RIVESTIMENTI[1]['oggetto']),"recipes":[{"id":u['modulo'],"name":u['modulo_nome'],"icon":ic(u['modulo']),"count":1,"about":u['testo']+" Put it on in the first tab.","cost":[[a,n] for a,n in u['costo'].items()]} for u in UN.UNICHE.values()]+[{"id":r['oggetto'],"name":r['oggetto_nome'],"icon":ic(r['oggetto']),"count":1,"about":r['testo'],"cost":[[a,n] for a,n in r['costo'].items()]} for r in RIVESTIMENTI.values()]}]}}
    for b in B.values(): assert len(b['tabs'])<=8 and all(len(t['recipes'])<=20 and all(len(r['cost'])<=8 for r in t['recipes']) for t in b['tabs'])
    righe=lambda o:json.dumps(o,ensure_ascii=False)
    s="// Workbench recipes. cost = [material or part, amount]\nexport const MATERIALS = {\n"+"".join(f"  {k}: {righe(v)},\n" for k,v in mat.items())+"};\n\nexport const BENCHES = {\n"
    for k,b in B.items():
        s+=f"  {k}: {{ install: {righe(b.get('install'))}, name: {righe(b['name'])}, theme: {righe(b['theme'])}, hint: {righe(b['hint'])}, sounds: {righe(b['sounds'])}, tabs: [\n"
        for t in b['tabs']: s+=f"    {{ name: {righe(t['name'])}, icon: {righe(t['icon'])}, install: {righe(bool(t.get('install')))}, recipes: [\n"+"".join(f"      {righe(r)},\n" for r in t['recipes'])+"    ] },\n"
        s+="  ] },\n"
    open(BP+'/scripts/recipes.js','w').write(s+"};\n")
