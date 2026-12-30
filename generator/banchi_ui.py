"""Finestre dei banchi (4.0): caselle vere, dove si trascinano gli oggetti.
Parti, munizioni e assemblaggio usano la finestra di lavoro del gioco (minecraft:crafting_table): qui si aggiungono solo la cornice e le sagome nelle caselle, riconoscendo il titolo.
Il banco dei modificatori e' un contenitore del blocco (dalla 26.70): caselle sistemate attorno all'arma. Le caselle 0-6 devono coincidere con SLOT in officina.js.
Se il gioco cambiasse queste finestre, resterebbero quelle normali di Minecraft e i banchi funzionerebbero lo stesso."""
from componenti import *
TITOLI={'parti':"Gunsmith Parts Bench",'lab':"Ammunition Lab",'montaggio':"Weapon Assembly Bench"}; MODS_T="Weapon Mod Bench"
U="textures/ui/ucge/banchi/"
# casella -> sagoma, per colonna e riga
SAGOME={'montaggio':{(1,0):'sight',(0,1):'barrel',(1,1):'receiver',(2,1):'stock',(0,2):'pump',(1,2):'mag',(2,2):'grip'},'parti':{(0,0):'progetto'},'lab':{}}
# banco dei modificatori: indice, nome, sagoma, x, y (caselle da 22, finestra 176x216; l'arma ne occupa 56)
MODI=[(1,"Optic",'sight',77,13),(2,"Muzzle",'muzzle',27,46),(3,"Rail",'rail',27,84),(4,"Magazine",'mag',77,98),(5,"Coating",'latta',127,46),(6,"Module",'modulo',127,84)]
ARMA_=(60,38,56)
AN=lambda x,y,**k:{"anchor_from":"top_left","anchor_to":"top_left","offset":[x,y],**k}
def velo(t):
    tit=TITOLI[t]; c=[{"cornice":{"type":"image","texture":U+"cornice_"+t,"size":["100% + 5px","100% + 5px"],"layer":0,"anchor_from":"center","anchor_to":"center"}}]
    c+=[{f"s{x}{y}":{"type":"image","texture":U+"s_"+s,"size":["33.33%","33.33%"],"layer":4,"anchor_from":"top_left","anchor_to":"top_left","offset":[f"{x*33.33:.2f}%",f"{y*33.33:.2f}%"]}} for (x,y),s in SAGOME[t].items()]
    return {"type":"panel","size":["100%","100%"],"bindings":[{"binding_name":"#crafting_label_text"},{"binding_type":"view","source_property_name":f"(not ((#crafting_label_text - '{tit}') = #crafting_label_text))","target_property_name":"#visible"}],"controls":c}
def pannello(k,cella):
    """le sette caselle, a scala k: 1 nella finestra classica, piu' grande in quella da telefono"""
    q=lambda v:round(v*k,1); c=[]
    def posto(i,x,y,l,s,nome):
        i_=round(l*.82); return {nome:{"type":"stack_panel","size":[l,l],"collection_name":"container_items",**AN(x,y),"layer":2,"controls":[{"item@data_driven_container.container_grid_item":{"size":[l,l],"collection_index":i,"$cell_image_size":[l,l],"$item_renderer_panel_size":[l,l],"$item_renderer_size":[i_,i_],"$durability_bar_size":[round(l*.65),1],"$durability_bar_offset":[0,round(l*.3)],"$cell_overlay_ref":"data_driven_container.ucge_"+s}}]}}
    ax,ay,al=ARMA_; c.append(posto(0,q(ax),q(ay),round(al*k),'arma','arma'))
    for i,n,s,x,y in MODI:
        c.append(posto(i,q(x),q(y),round(22*k),s,f'c{i}')); sotto=y<90 or True
        c.append({f't{i}':{"type":"label","text":n,"localize":False,"color":"$title_text_color","layer":3,"font_scale_factor":.75,"size":[q(50),10],"text_alignment":"center",**AN(q(x-14),q(y+22)+1 if i not in(1,) else q(y)-8)}})
    for n,x,y,w,h in(('l1',49,56,11,1),('l2',49,94,11,1),('l3',116,56,11,1),('l4',116,94,11,1),('l5',87.5,35,1,3),('l6',87.5,94,1,4)): c.append({n:{"type":"image","texture":U+"linea","size":[max(1,q(w)),max(1,q(h))],"layer":1,**AN(q(x),q(y))}})
    return c
def scrivi_ui_banchi(RP,J,PNG,sagome):
    """sagome: nome -> immagine 32x32"""
    V={f"ucge_velo_{t}":velo(t) for t in TITOLI}; tutti=lambda ns,off,size,l:{"ucge_velo":{"type":"panel","size":size,"offset":off,"anchor_from":"top_left","anchor_to":"top_left","layer":l,"controls":[{f"{t}@{ns}.ucge_velo_{t}":{}} for t in TITOLI]}}
    for f,ns,size,l in(('inventory_screen','crafting',[54,54],0),('inventory_screen_pocket','crafting_pocket',[84,84],10)):
        J(f"{RP}/ui/{f}.json",{"namespace":ns,**V,"crafting_grid_3x3_with_label":{"modifications":[{"array_name":"controls","operation":"insert_back","value":[tutti(ns,[0,11],size,l)]}]}})
    D="data_driven_container."; som={f"ucge_{s}":{"type":"image","texture":U+"s_"+s,"size":["100%","100%"]} for _i,_n,s,_x,_y in MODI}|{"ucge_arma":{"type":"image","texture":U+"s_arma","size":["100%","100%"]}}
    etich=lambda **k:{"type":"label","text":MODS_T,"localize":False,"color":"$title_text_color","layer":3,"size":["default","default"],**k}
    classica={"type":"panel","controls":[{"container_gamepad_helpers@common.container_gamepad_helpers":{}},{"selected_item_details_factory@common.selected_item_details_factory":{"control_name":"@data_driven_container.selected_item_details"}},{"item_lock_notification_factory@common.item_lock_notification_factory":{"control_name":"@common.item_lock_notification"}},
      {"root_panel@common.root_panel":{"size":[176,226],"layer":1,"controls":[{"common_panel@common.common_panel":{}},{"container_panel":{"type":"panel","layer":5,"controls":[{"titolo":etich(**AN(7,6))},{"posti":{"type":"panel","size":["100%",132],**AN(0,4),"controls":pannello(1,22)}},{"inventory_panel_bottom_half_with_label@common.inventory_panel_bottom_half_with_label":{}},{"hotbar_grid@common.hotbar_grid_template":{}},{"inventory_take_progress_icon_button@common.inventory_take_progress_icon_button":{}},{"flying_item_renderer@common.flying_item_renderer":{"layer":15}}]}},{"inventory_selected_icon_button@common.inventory_selected_icon_button":{}},{"gamepad_cursor@common.gamepad_cursor_button":{}}]}}]}
    k=1.25; tasca={"type":"panel","controls":[{"container_gamepad_helpers@common.container_gamepad_helpers":{"layer":3}},{"header@data_driven_container.pocket_header_area":{"layer":2}},{"bg@data_driven_container.pocket_background_panel":{"layer":0}},{"inventory@data_driven_container.pocket_half_screen":{"$container_size":36,"$pane_collection":"combined_hotbar_and_inventory_items"}},
      {"posti":{"type":"panel","size":["50%","100% - 27px"],"offset":[0,27],"anchor_from":"top_middle","anchor_to":"top_left","layer":3,"controls":[{"centro":{"type":"panel","size":[176*k,132*k],"offset":[0,0],"anchor_from":"center","anchor_to":"center","controls":pannello(k,28)}}]}},
      {"selected_item_details_factory@common.selected_item_details_factory":{}},{"item_lock_notification_factory@common.item_lock_notification_factory":{"$offset":[0,"85%"]}},{"gamepad_cursor@common.gamepad_cursor_button":{}},{"inventory_selected_icon_button@common.inventory_selected_icon_button":{}},{"hold_icon@common.inventory_take_progress_icon_button":{}},{"flying_item_renderer@common.flying_item_renderer":{"layer":12}}]}
    c=f"($ucge_titolo = '{MODS_T}')"
    J(f"{RP}/ui/data_driven_container_screen.json",{"namespace":"data_driven_container",**som,"ucge_officina":classica,"ucge_officina_tasca":tasca,"screen":{"$ucge_titolo|default":"$container_title","modifications":[{"array_name":"variables","operation":"insert_back","value":[{"requires":f"($desktop_screen and {c})","$screen_content":D+"ucge_officina","$screen_bg_content":"common.screen_background","$screen_background_alpha":.4},{"requires":f"($pocket_screen and {c})","$screen_content":D+"ucge_officina_tasca"}]}]}})
    for n,a in sagome.items(): PNG(f"{RP}/{U}s_{n}.png",a)
    # cornici: lamiera, ottone, legno; un quadro vuoto al centro
    rn=np.random.default_rng(3)
    for t,(a,b,s) in {'parti':((86,94,108),(58,64,76),(150,158,172)),'lab':((156,118,62),(110,80,40),(206,166,96)),'montaggio':((120,82,50),(84,56,34),(160,114,72))}.items():
        im=np.zeros((24,24,4),np.uint8); im[...,3]=255; im[...,:3]=np.clip(np.array(a)+rn.integers(-5,6,(24,24,1)),0,255); im[0,:,:3]=im[:,0,:3]=s; im[-1,:,:3]=im[:,-1,:3]=b; im[2,2:22,:3]=im[2:22,2,:3]=b; im[21,2:22,:3]=im[2:22,21,:3]=s
        PNG(f"{RP}/{U}cornice_{t}.png",im); J(f"{RP}/{U}cornice_{t}.json",{"nineslice_size":3,"base_size":[24,24]})
    PNG(f"{RP}/{U}linea.png",np.full((2,2,4),(96,96,96,255),np.uint8))
def ombra(ic,k=26):
    """da un'icona a una sagoma scura e leggera, come quelle vuote dell'armatura"""
    al=ic[...,3]>100; y,x=np.where(al); s=al[y.min():y.max()+1,x.min():x.max()+1].astype(np.float32); f=k/max(s.shape); s=cv2.resize(s,(max(1,round(s.shape[1]*f)),max(1,round(s.shape[0]*f))),interpolation=cv2.INTER_AREA)>.5
    o=np.zeros((32,32,4),np.uint8); h,w=s.shape; oy,ox=(32-h)//2,(32-w)//2; q=np.zeros((32,32),bool); q[oy:oy+h,ox:ox+w]=s; e=q&~(cv2.erode(q.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0); o[q]=(60,60,60,70); o[e]=(60,60,60,150); return o
