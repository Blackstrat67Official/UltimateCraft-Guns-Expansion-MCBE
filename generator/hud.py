"""Riquadro in alto a destra: icona dell'arma e colpi, via JSON UI + testo actionbar 'ars:NNN...' (centinaia = rivestimento, 0 = nessuno)"""
from braccia import *
IDS=list(ARMI); hud_id=lambda i,r=0:f"{r*100+IDS.index(i)+1:03d}"
def figura(m,W=128,H=64,chiara=False):   # chiara: contorno e luce in piu' per le armi rivestite di scuro
    mis=m.info['classe']=='mischia'; R=euler(0,0,-68)@euler(0,75,0) if mis else euler(6,0,0)@euler(0,98,0)
    P=np.array([q.R@(np.array(s)*q.s/2)+q.c for q in m.cubi if q.bone not in('fiamma','ottica') for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1),(1,1,-1),(-1,-1,1))])@R.T; a,b=P.min(0),P.max(0); c=(a+b)/2
    k=min((W-8)/(b[0]-a[0]),(H-8)/(b[1]-a[1])); t=Tela(W,H,6); t.disegna(m,M4(R,(W/2/k-4/k-b[0],-c[1],0)),orto=k,salta=('fiamma','ottica')); im=t.fine().astype(float)
    im[...,:3]=np.clip(im[...,:3]*(1.5 if chiara else 1.35)+(20 if chiara else 14),0,255); al=np.where(im[...,3]>80,255,0).astype(np.uint8); bordo=cv2.dilate(al,np.ones((3,3),np.uint8))
    o=np.zeros((H,W,4),np.uint8); o[bordo>0]=(136,142,150,235) if chiara else (12,12,14,215); o[al>0]=np.dstack([im[...,:3],np.full((H,W),255)])[al>0]; return o
from granate import GRANATE
from mediche import MEDICHE
hud_medica=lambda k:f"{len(IDS)+len(GRANATE)+list(MEDICHE).index(k)+1:03d}"
hud_granata=lambda k:f"{len(IDS)+list(GRANATE).index(k)+1:03d}"
def scrivi_hud(RP,modelli,J,PNG,SKIN=()):
    from rivestimenti import vestito, RIVESTIMENTI
    TUTTI=[hud_id(i,r) for r in(0,*SKIN) for i in IDS]+[hud_granata(k) for k in GRANATE]+[hud_medica(k) for k in MEDICHE]
    for k in GRANATE: PNG(f"{RP}/textures/ui/arsenale/{hud_granata(k)}.png",figura(modelli[k]))
    for k in MEDICHE: PNG(f"{RP}/textures/ui/arsenale/{hud_medica(k)}.png",figura(modelli[k]))
    for i in IDS:
        PNG(f"{RP}/textures/ui/arsenale/{hud_id(i)}.png",figura(modelli[i]))
        for r in SKIN:
            with vestito(modelli[i],r) as m: PNG(f"{RP}/textures/ui/arsenale/{hud_id(i,r)}.png",figura(m,chiara=bool(RIVESTIMENTI[r].get('scura'))))
    J(f"{RP}/ui/hud_screen.json",{"namespace":"hud",
     "hud_actionbar_text":{"$atext":"$actionbar_text","visible":"(($atext - 'ars:') = $atext)"},
     "ars_svanisci":{"anim_type":"alpha","easing":"in_expo","duration":3,"from":1.0,"to":0,"destroy_at_end":"hud_actionbar_text","end_event":"hud_actionbar_text_complete"},
     "ars_arma":{"type":"panel","size":["100%","100%"],"$id|default":"ars:000","$tex|default":"textures/ui/arsenale/001","visible":"(not (($atext - $id) = $atext))","controls":[
        {"icona":{"type":"image","texture":"$tex","size":[88,44],"anchor_from":"top_right","anchor_to":"top_right","layer":1}},
        {"colpi":{"type":"label","text":"($atext - $id)","localize":False,"shadow":True,"font_scale_factor":1.5,"text_alignment":"right","color":[1.0,1.0,1.0],"anchor_from":"top_right","anchor_to":"top_right","offset":[-2,44],"layer":2}}]},
     "ars_hud":{"type":"panel","size":[120,90],"anchor_from":"top_right","anchor_to":"top_right","offset":[-6,6],"layer":31,"alpha":"@hud.ars_svanisci","propagate_alpha":True,"$atext":"$actionbar_text",
        "controls":[{f"a{n}@hud.ars_arma":{"$id":"ars:"+n,"$tex":"textures/ui/arsenale/"+n}} for n in TUTTI]},
     "ars_fabbrica":{"type":"panel","factory":{"name":"hud_actionbar_text_factory","control_ids":{"hud_actionbar_text":"hud_actionbar_text@hud.ars_hud"}}},
     "root_panel":{"modifications":[{"array_name":"controls","operation":"insert_front","value":[{"ars_fabbrica@hud.ars_fabbrica":{}}]}]}})
