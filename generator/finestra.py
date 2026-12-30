"""Pezzi comuni delle finestre a pagine (il libro, ui/server_form.json), fatti con caselle e pulsanti vanilla, piu le barre dei valori delle armi.
I banchi dalla 4.0 hanno caselle vere: vedi banchi_ui.py"""
from componenti import *; from equipaggiamento import EQUIP, PROIETTILI; import equip_nuovi as EN; from granate import GRANATE; from esplosivi import TELECOMANDO; from mediche import MEDICHE; from hud import hud_id, figura; import modificatori as MO; import uniche as UN; import munizioni_speciali as MS; from binocoli import BINOCOLI; from rivestimenti import RIVESTIMENTI, vestito
L_,A_=318,188; SEGNO='§u§c§g§e'; SCELTO='§0§1'; PRONTO='§0§2'; CHIUSO='§0§3'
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
def statistiche(i):
    d=ARMI_FUOCO[i]; es=i in ESPLOSIVI; danno=d[2]*d[10]; f=lambda v:round(max(.05,min(1,v)),2)
    if d[1]=='archi': tiri=SPECIALI[i]['tensione']+d[6]*20; return [["Damage",f((danno/44)**.5)],["Fire rate",f((1/tiri)**.5*1.6)],["Range",f(d[8]/160)],["Control",f(1-d[13]/3)]]
    return [["Damage",f(1 if es else (danno/44)**.5)],["Fire rate",f((1/d[3])**.5 if d[5]>1 else .08)],["Range",f(d[8]/220)],["Control",f(1-d[13]/5)]]
def scrivi_finestra(BP,RP,J,PNG,nomi_armi,gruppi,mod):
    J(f"{RP}/ui/server_form.json",{"namespace":"server_form","ucge_pagine":{"type":"panel","size":[L_,A_],"controls":[]},
      "long_form":{"modifications":[{"array_name":"bindings","operation":"insert_back","value":[{"binding_name":"#title_text"},vista(f"((#title_text - '{SEGNO}') = #title_text)")]}]},
      "main_screen_content":{"modifications":[{"array_name":"controls","operation":"insert_back","value":[{"ucge_form_factory":{"type":"panel","factory":{"name":"server_form_factory","control_ids":{"long_form":"@server_form.ucge_pagine"}}}}]}]}})
    def centrale(m,**k): f=figura(m,256,128,**k); xs=np.where(f[...,3].any(0))[0]; ys=np.where(f[...,3].any(1))[0]; return np.roll(f,((128-ys[0]-ys[-1]-1)//2,(256-xs[0]-xs[-1]-1)//2),(0,1))
    for i in mod.keys() & {*ARMI_FUOCO,*ARMI_MISCHIA}:   # arma al centro del riquadro, piu' definita di quella del contatore
        PNG(f"{RP}/textures/ui/ucge/{i}.png",centrale(mod[i]))
        for r in RIVESTIMENTI:
            with vestito(mod[i],r) as m: PNG(f"{RP}/textures/ui/ucge/{i}_s{r}.png",centrale(m))
    for n,u in UN.UNICHE.items(): PNG(f"{RP}/textures/ui/ucge/{u['base']}_u{n}.png",centrale(mod[f"{u['base']}_u{n}"]))
