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
# ---- puntatori: uno per tipo di arma. Lo script aggiunge in fondo al testo un segno invisibile (codici di colore senza lettere)
MIRINI=['pistola','mitraglietta','fucile','cecchino','pompa','pesante','lancio','mischia','fiamme','balestra','railgun']
segno_mirino=lambda n:f"§0§{n:x}§0§r"
def tipo_mirino(id):
    if id in ARMI_MISCHIA: return 8
    return {'ft2':9,'xb4':10,'rg1':11,'gl6':7,'rl7':7}.get(id) or {'pistole':1,'mitragliette':2,'assalto':3,'precisione':4,'pompa':5,'pesanti':6}[ARMI_FUOCO[id][1]]
def mirino(n):
    """64 pixel per 32 unita' dello schermo: linee bianche da una unita' con contorno scuro, si vedono su ogni sfondo"""
    y,x=np.mgrid[0:64,0:64]-31.5; ax,ay,r=abs(x),abs(y),np.hypot(x,y); ang=np.abs(np.degrees(np.arctan2(y,x))); L=lambda a,b,s=1:((ax<s)&(ay>a)&(ay<b))|((ay<s)&(ax>a)&(ax<b)); P=(ax<1)&(ay<1); PP=r<2.2; anello=lambda q,s=1:abs(r-q)<s
    m={1:PP|L(6,11),2:P|(L(8,15)&(y>-4)),3:P|L(7,17),4:P|L(5,16,.6)|L(16,28,1.6),5:P|(anello(17,1.05)&(abs(ax-ay)>5)),
       6:P|((abs(np.maximum(ax,ay)-16)<1)&(np.minimum(ax,ay)>8.5))|((ay<1)&(ax>19)&(ax<25)),7:P|(anello(20,1)&(y<0)&(ax<13))|((abs(y-8)<1)&(ax<9))|((abs(y-15)<1)&(ax<6))|((abs(y-22)<1)&(ax<3.2)),
       8:P|((abs(ax-ay)<1.5)&(ax>5)&(ax<12)),9:P|(anello(19,1.05)&((ang<48)|(ang>132)))|(anello(11,1)&((ang<26)|(ang>154))),10:P|((abs(ay-ax)<1.5)&(y>2)&(ax<12))|((ax<1)&(y>14)&(y<28))|((abs(y-20)<1)&(ax<4.5)),
       11:P|((abs(ax+ay-19)<1.45)&(np.minimum(ax,ay)>4))|((ay<1)&(ax>21)&(ax<29))}[n]
    m=(m|m[:,::-1]).astype(np.uint8); b=cv2.dilate(m,np.ones((3,3),np.uint8)); o=np.zeros((64,64,4),np.uint8); o[b>0]=(14,16,20,150); o[m>0]=(250,250,250,240); return o
def scrivi_hud(RP,modelli,J,PNG,SKIN=()):
    from rivestimenti import vestito, RIVESTIMENTI
    TUTTI=[hud_id(i,r) for r in(0,*SKIN) for i in IDS]+[hud_granata(k) for k in GRANATE]+[hud_medica(k) for k in MEDICHE]
    for k in GRANATE: PNG(f"{RP}/textures/ui/arsenale/{hud_granata(k)}.png",figura(modelli[k]))
    for k in MEDICHE: PNG(f"{RP}/textures/ui/arsenale/{hud_medica(k)}.png",figura(modelli[k]))
    for i in IDS:
        PNG(f"{RP}/textures/ui/arsenale/{hud_id(i)}.png",figura(modelli[i]))
        for r in SKIN:
            with vestito(modelli[i],r) as m: PNG(f"{RP}/textures/ui/arsenale/{hud_id(i,r)}.png",figura(m,chiara=bool(RIVESTIMENTI[r].get('scura'))))
    for n in range(1,len(MIRINI)+1): PNG(f"{RP}/textures/ui/arsenale/mirino_{n}.png",mirino(n))
    J(f"{RP}/ui/hud_screen.json",{"namespace":"hud",
     "hud_actionbar_text":{"$atext":"$actionbar_text","visible":"(($atext - 'ars:') = $atext)"},
     "ars_svanisci":{"anim_type":"alpha","easing":"in_expo","duration":3,"from":1.0,"to":0,"destroy_at_end":"hud_actionbar_text","end_event":"hud_actionbar_text_complete"},
     "ars_arma":{"type":"panel","size":["100%","100%"],"$id|default":"ars:000","$tex|default":"textures/ui/arsenale/001","visible":"(not (($atext - $id) = $atext))","controls":[
        {"icona":{"type":"image","texture":"$tex","size":[88,44],"anchor_from":"top_right","anchor_to":"top_right","layer":1}},
        {"colpi":{"type":"label","text":"($atext - $id)","localize":False,"shadow":True,"font_scale_factor":1.5,"text_alignment":"right","color":[1.0,1.0,1.0],"anchor_from":"top_right","anchor_to":"top_right","offset":[-2,44],"layer":2}}]},
     "ars_mirino":{"type":"image","size":[32,32],"$segno|default":"§0§1§0§r","$tex|default":"textures/ui/arsenale/mirino_1","texture":"$tex","visible":"(not (($atext - $segno) = $atext))"},
     "ars_hud":{"type":"panel","size":["100%","100%"],"layer":31,"alpha":"@hud.ars_svanisci","propagate_alpha":True,"$atext":"$actionbar_text","controls":[
        {"riquadro":{"type":"panel","size":[120,90],"anchor_from":"top_right","anchor_to":"top_right","offset":[-6,6],"propagate_alpha":True,"controls":[{f"a{n}@hud.ars_arma":{"$id":"ars:"+n,"$tex":"textures/ui/arsenale/"+n}} for n in TUTTI]}},
        {"mirini":{"type":"panel","size":[32,32],"anchor_from":"center","anchor_to":"center","propagate_alpha":True,"controls":[{f"m{n}@hud.ars_mirino":{"$segno":segno_mirino(n),"$tex":f"textures/ui/arsenale/mirino_{n}"}} for n in range(1,len(MIRINI)+1)]}}]},
     "ars_fabbrica":{"type":"panel","factory":{"name":"hud_actionbar_text_factory","control_ids":{"hud_actionbar_text":"hud_actionbar_text@hud.ars_hud"}}},
     "root_panel":{"modifications":[{"array_name":"controls","operation":"insert_front","value":[{"ars_fabbrica@hud.ars_fabbrica":{}}]}]}})
