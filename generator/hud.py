"""Riquadro in alto a destra: icona dell'arma e colpi, via JSON UI + testo actionbar 'ars:NNN...' (centinaia = rivestimento, 0 = nessuno)"""
from braccia import *
IDS=list(ARMI); hud_id=lambda i,r=0:f"{r*100+IDS.index(i)+1:03d}"
def figura(m,W=128,H=64,chiara=False):   # chiara: contorno e luce in piu' per le armi rivestite di scuro
    mis=m.info['classe']=='mischia'; R=euler(0,0,-68)@euler(0,75,0) if mis else euler(6,0,0)@euler(0,98,0)
    P=np.array([q.R@(np.array(s)*q.s/2)+q.c for q in m.cubi if q.bone not in('fiamma','ottica') for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1),(1,1,-1),(-1,-1,1))])@R.T; a,b=P.min(0),P.max(0); c=(a+b)/2
    k=min((W-8)/(b[0]-a[0]),(H-8)/(b[1]-a[1])); t=Tela(W,H,6); t.disegna(m,M4(R,(W/2/k-4/k-b[0],-c[1],0)),orto=k,salta=('fiamma','ottica')); im=t.fine().astype(float)
    im[...,:3]=np.clip(im[...,:3]*(1.5 if chiara else 1.35)+(20 if chiara else 14),0,255); al=np.where(im[...,3]>80,255,0).astype(np.uint8); bordo=cv2.dilate(al,np.ones((3,3),np.uint8))
    o=np.zeros((H,W,4),np.uint8); o[bordo>0]=(136,142,150,235) if chiara else (12,12,14,215); o[al>0]=np.dstack([im[...,:3],np.full((H,W),255)])[al>0]; return o
from granate import GRANATE; from ottiche import OTTICHE, BINO, LARGO
from mediche import MEDICHE
hud_detonatore=lambda:f"{len(IDS)+len(GRANATE)+len(MEDICHE)+1:03d}"
hud_binocolo=lambda k:f"{len(IDS)+len(GRANATE)+len(MEDICHE)+2+('bino_field','bino_range','bino_thermal').index(k):03d}"
hud_medica=lambda k:f"{len(IDS)+len(GRANATE)+list(MEDICHE).index(k)+1:03d}"
hud_granata=lambda k:f"{len(IDS)+list(GRANATE).index(k)+1:03d}"
# ---- puntatori: uno per tipo di arma. Lo script aggiunge in fondo al testo un segno invisibile (codici di colore senza lettere)
MIRINI=['pistola','mitraglietta','fucile','cecchino','pompa','pesante','lancio','mischia','fiamme','balestra','railgun','mira','mira_rossa','mira_ambra','arco']
segno_mirino=lambda n,l=0:f"§0§{n:x}§{l}§r"; segno_colpo=lambda k:f"§1§{k}§1§r"; segno_vista=lambda k:f"§2§{k:x}§2§r"; APERTURE=4
def tipo_mirino(id):
    if id in ARMI_MISCHIA: return 8
    return {'ft2':9,'xb4':10,'rg1':11,'gl6':7,'rl7':7,'sp12':7,'tromb':5}.get(id) or {'archi':15,'pistole':1,'mitragliette':2,'assalto':3,'precisione':4,'pompa':5,'pesanti':6}[ARMI_FUOCO[id][1]]
def mirino(n,l=0):
    """96 pixel per 48 unita' dello schermo: linee bianche da una unita' con contorno scuro. l = quanto e' aperto (0 fermo, 3 in corsa o a raffica)"""
    if 11<n<15:   # in mira: solo un puntino, bianco con le tacche dell'arma e rosso con i mirini a punto
        y,x=np.mgrid[0:96,0:96]-47.5; r=np.hypot(x,y); s=lambda q:np.clip(q-r+.5,0,1); a=np.maximum(s(3.6)*.55,s(2.3)); c=s(2.3)[...,None]
        if n==14: t=(np.minimum(abs(x),abs(y))<.95)&(np.maximum(abs(x),abs(y))>7)&(np.maximum(abs(x),abs(y))<11.5); c=np.maximum(c,t[...,None]); a=np.maximum(a,np.maximum(t,cv2.dilate(t.astype(np.uint8),np.ones((3,3),np.uint8))*.55))
        return np.dstack([(np.array([14,16,20])*(1-c)+np.array([250,250,250] if n==12 else [255,40,32] if n==13 else [255,176,70])*c),a*250]).astype(np.uint8)
    e=[0,3,6,10][l]; y,x=np.mgrid[0:96,0:96]-47.5; ax,ay=abs(x),abs(y); r=np.hypot(x,y); ang=np.abs(np.degrees(np.arctan2(y,x))); L=lambda a,b,s=1:((ax<s)&(ay>a+e)&(ay<b+e))|((ay<s)&(ax>a+e)&(ax<b+e)); P=(ax<1)&(ay<1); PP=r<2.2; anello=lambda q,s=1:abs(r-q-e)<s
    k=e*.7; m={1:PP|L(6,11),2:P|(L(8,15)&(y>-4)),3:P|L(7,17),4:P|L(5,16,.6)|L(16,28,1.6),5:P|(anello(17,1.05)&(abs(ax-ay)>5+e*.3)),
       6:P|((abs(np.maximum(ax,ay)-16-e)<1)&(np.minimum(ax,ay)>8.5+e))|((ay<1)&(ax>19+e)&(ax<25+e)),7:P|(anello(20,1)&(y<0)&(ax<13+k))|((abs(y-8-e)<1)&(ax<9))|((abs(y-15-e)<1)&(ax<6))|((abs(y-22-e)<1)&(ax<3.2)),
       8:P|((abs(ax-ay)<1.5)&(ax>5+k)&(ax<12+k)),9:P|(anello(19,1.05)&((ang<48)|(ang>132)))|(anello(11,1)&((ang<26)|(ang>154))),10:P|((abs(ay-ax)<1.5)&(y>2+k)&(ax<12+k)&(ax>=k))|((ax<1)&(y>14+e)&(y<28+e))|((abs(y-20-e)<1)&(ax<4.5)),
       15:P|(anello(9,1)&(abs(ax-ay)>3.2+e*.35))|((ax<1)&(y>13+e*.5)&(y<21+e*.5)),
       11:P|((abs(ax+ay-19-e*1.4)<1.45)&(np.minimum(ax,ay)>4))|((ay<1)&(ax>21+e)&(ax<29+e))}[n]
    m=(m|m[:,::-1]).astype(np.uint8); b=cv2.dilate(m,np.ones((3,3),np.uint8)); o=np.zeros((96,96,4),np.uint8); o[b>0]=(14,16,20,150); o[m>0]=(250,250,250,240); return o
def segno(k):
    """X del colpo a segno: 1 bianca, 2 rossa (testa), 3 piu' grande e piena con il teschio (ucciso)"""
    y,x=np.mgrid[0:96,0:96]-47.5; ax,ay=abs(x),abs(y); a,b,s={1:(9,19,1.5),2:(9,20,1.9),3:(9,24,2.6)}[k]; m=(abs(ax-ay)<s)&(ax>a)&(ax<b); col=[(250,250,250),(255,64,50),(255,46,36)][k-1]
    o=np.zeros((96,96,4),np.uint8); t=np.zeros((96,96),bool)
    if k==3:
        T=["..#####..",".#######.","#########","#..###..#","#..###..#","####.####",".#######.","..#.#.#..","..#.#.#.."]
        for i,q in enumerate(T):
            for j,c in enumerate(q):
                if c=='#': t[76+i*2:78+i*2,39+j*2:41+j*2]=True
        t=t[:,::1]
    for q,c in((m,col),(t,(250,250,250))): bb=cv2.dilate(q.astype(np.uint8),np.ones((3,3),np.uint8)); o[bb>0]=(16,10,10,170); o[q]=(*c,250)
    return o
# ---- riquadro regolabile: i segni invisibili li scrive displayMarks() in impostazioni.js. Senza segni valgono i valori di partenza
DIM=[.5,.75,1,1.25,1.5,1.75,2]; DISPOSIZIONI=5; ANGOLI=['top_right','bottom_right','top_left','bottom_left']; PASSO_X,PASSO_Y=8,10
segno_forma=lambda i:f"§4§{i>>4:x}§{i&15:x}§4§r"; segno_disp=lambda n,c:f"§{n}§{c:x}§{n}§r"
def forma(s,d,sin):
    """variabili del riquadro per grandezza, disposizione (sotto, di lato, solo colpi, solo arma, niente) e lato dello schermo"""
    v=1 if sin else -1; r=lambda x:int(x) if float(x).is_integer() else round(x,2); L='top_left' if sin else 'top_right'
    return {"$icona":[r(88*s),r(44*s)],"$icona_si":d in(0,1,3),"$colpi_si":d in(0,1,2),"$lato":L,"$allinea":'left' if sin else 'right',"$carattere":r(1.5*s),
      "$colpi_off":[r(2*v),r(44*s)] if d==0 else [r(92*s*v),r(12*s)] if d==1 else [r(2*v),0],"$quadro":[r(120*s),r(74*s)] if d==0 else [r(160*s),r(44*s)] if d in(1,3) else [r(70*s),r(30*s)]}
def regole():
    ha=lambda g:f"(not (($atext - '{g}') = $atext))"; F=[{"requires":ha(segno_forma(i+7*(d+DISPOSIZIONI*l))),**forma(s,d,l)} for l in(0,1) for d in range(DISPOSIZIONI) for i,s in enumerate(DIM) if (i,d,l)!=(2,0,0)]
    A=[{"requires":ha(segno_disp(5,k)),"$dove":a,"$bordo":[6 if 'left' in a else -6,-6 if 'bottom' in a else 6]} for k,a in enumerate(ANGOLI) if k]
    return F+A,[{"requires":ha(segno_disp(n,k)),"$sx":[k*PASSO_X*v,0]} for n,v in((6,-1),(7,1)) for k in range(1,16)],[{"requires":ha(segno_disp(n,k)),"$sy":[0,k*PASSO_Y*v]} for n,v in((8,1),(9,-1)) for k in range(1,16)],[{"requires":ha(segno_disp('a',i)),"$mira":[round(48*s),round(48*s)]} for i,s in enumerate(DIM) if s!=1]
VISORE='§3§1§3§r'   # lo stesso segno sta in equip.js (GREEN)
def visore(H=400,A=2.4):
    """verde fosforo, righe sottili, grana e bordo scuro come dentro a un tubo"""
    W=round(H*A); y,x=np.mgrid[0:H,0:W]; X=np.abs(x-W/2+.5)/(H/2)/2.0; Y=np.abs(y-H/2+.5)/(H/2); S=lambda a,b,t:(lambda q:q*q*(3-2*q))(np.clip((t-a)/(b-a),0,1)); v=np.maximum(S(.42,1.55,(X/1.05)**2.6+(Y/1.08)**2.6),S(1.09,1.19,X)); g=np.random.default_rng(4).random((H//2,W//2)).repeat(2,0).repeat(2,1); r=(y%4<2)*1.
    c=np.array([44,250,96.])*(1-v)[...,None]*(.90+.10*r)[...,None]+np.array([0,22,8.])*v[...,None]; a=.30+.56*v+(1-v)*(.05*(1-r)+.07*(g-.5)); return np.dstack([c,a*255]).clip(0,255).astype(np.uint8),np.full((4,4,4),(0,22,8,round(.86*255)),np.uint8)
def scrivi_hud(RP,modelli,J,PNG,SKIN=()):
    from rivestimenti import vestito, RIVESTIMENTI; from uniche import UNICHE; from binocoli import BINOCOLI
    TUTTI=[hud_id(i,r) for r in(0,*SKIN) for i in IDS]+[hud_granata(k) for k in GRANATE]+[hud_medica(k) for k in MEDICHE]+[hud_detonatore()]+[hud_binocolo(k) for k in BINOCOLI]+[str(u['hud']) for u in UNICHE.values()]
    for n,u in UNICHE.items(): PNG(f"{RP}/textures/ui/arsenale/{u['hud']}.png",figura(modelli[f"{u['base']}_u{n}"]))
    for k in GRANATE: PNG(f"{RP}/textures/ui/arsenale/{hud_granata(k)}.png",figura(modelli[k]))
    PNG(f"{RP}/textures/ui/arsenale/{hud_detonatore()}.png",figura(modelli['detonator']))
    for k in BINOCOLI: PNG(f"{RP}/textures/ui/arsenale/{hud_binocolo(k)}.png",figura(modelli[k]))
    for k in MEDICHE: PNG(f"{RP}/textures/ui/arsenale/{hud_medica(k)}.png",figura(modelli[k]))
    for i in IDS:
        PNG(f"{RP}/textures/ui/arsenale/{hud_id(i)}.png",figura(modelli[i]))
        for r in SKIN:
            with vestito(modelli[i],r) as m: PNG(f"{RP}/textures/ui/arsenale/{hud_id(i,r)}.png",figura(m,chiara=bool(RIVESTIMENTI[r].get('scura'))))
    MM=[(n,l) for n in range(1,len(MIRINI)+1) for l in range(1 if n in(8,12,13,14) else APERTURE)]
    for n,l in MM: PNG(f"{RP}/textures/ui/arsenale/mirino_{n}_{l}.png",mirino(n,l))
    for k in(1,2,3): PNG(f"{RP}/textures/ui/arsenale/colpo_{k}.png",segno(k))
    v,l=visore(); PNG(f"{RP}/textures/ui/arsenale/visore.png",v); PNG(f"{RP}/textures/ui/arsenale/visore_lato.png",l)
    R_F,R_X,R_Y,R_M=regole()
    J(f"{RP}/ui/hud_screen.json",{"namespace":"hud",
     "hud_actionbar_text":{"$atext":"$actionbar_text","visible":"(($atext - 'ars:') = $atext)"},
     "ars_svanisci":{"anim_type":"alpha","easing":"in_expo","duration":3,"from":1.0,"to":0,"destroy_at_end":"hud_actionbar_text","end_event":"hud_actionbar_text_complete"},
     "ars_arma":{"type":"panel","size":["100%","100%"],"$id|default":"ars:000","$tex|default":"textures/ui/arsenale/001","visible":"(not (($atext - $id) = $atext))","controls":[
        {"icona":{"type":"image","texture":"$tex","size":"$icona","visible":"$icona_si","anchor_from":"$lato","anchor_to":"$lato","layer":1}},
        {"colpi":{"type":"label","text":"($atext - $id)","localize":False,"shadow":True,"font_scale_factor":"$carattere","visible":"$colpi_si","text_alignment":"$allinea","color":[1.0,1.0,1.0],"anchor_from":"$lato","anchor_to":"$lato","offset":"$colpi_off","layer":2}}]},
     "ars_mirino":{"type":"image","size":"$mira","$segno|default":"§0§1§0§r","$tex|default":"textures/ui/arsenale/mirino_1_0","texture":"$tex","visible":"(not (($atext - $segno) = $atext))"},
     # vista del cannocchiale: quadrata, alta quanto lo schermo, con il nero tutto attorno (quadrati anche quelli: il gioco non deforma le immagini, le tiene in proporzione). Sta sotto a cuori e barra degli oggetti
     "ars_vista":{"type":"image","size":["100%","100%"],"$segno|default":"§2§1§2§r","$tex|default":"textures/ui/arsenale/ottica_1","texture":"$tex","bilinear":True,"propagate_alpha":True,"visible":"(not (($atext - $segno) = $atext))","controls":[
        {k:{"type":"image","size":s,"texture":"textures/ui/arsenale/nero","anchor_from":a,"anchor_to":b,"offset":o}} for k,s,a,b,o in(("sinistra",["300%","300%"],"left_middle","right_middle",[1,0]),("destra",["300%","300%"],"right_middle","left_middle",[-1,0]),("sopra",["300%","300%"],"top_middle","bottom_middle",[0,0]),("sotto",["300%","300%"],"bottom_middle","top_middle",[0,0]))]},
     "ars_vista_larga":{"type":"image","size":[f"{round(LARGO*100)}%","100%"],"$segno|default":"§2§1§2§r","$tex|default":"textures/ui/arsenale/ottica_1","texture":"$tex","bilinear":True,"propagate_alpha":True,"visible":"(not (($atext - $segno) = $atext))","controls":[
        {k:{"type":"image","size":[f"{round(300/LARGO)}%","300%"],"texture":"textures/ui/arsenale/nero","anchor_from":a,"anchor_to":b,"offset":o}} for k,a,b,o in(("sinistra","left_middle","right_middle",[1,0]),("destra","right_middle","left_middle",[-1,0]))]},   # binocoli: i quadrati neri restano quadrati
     # schermo verde del visore notturno: largo 2,4 volte l'altezza, oltre e' tinta unita. Sta sotto alle viste dei cannocchiali
     "ars_visore":{"type":"image","size":["240%","100%"],"anchor_from":"center","anchor_to":"center","texture":"textures/ui/arsenale/visore","bilinear":True,"propagate_alpha":True,"visible":f"(not (($atext - '{VISORE}') = $atext))","controls":[
        {k:{"type":"image","size":["125%","300%"],"texture":"textures/ui/arsenale/visore_lato","anchor_from":a,"anchor_to":b,"offset":[0,0]}} for k,a,b in(("sinistra","left_middle","right_middle"),("destra","right_middle","left_middle"))]},
     "ars_viste":{"type":"panel","size":["100%y","100%"],"anchor_from":"center","anchor_to":"center","layer":0,"alpha":"@hud.ars_svanisci","propagate_alpha":True,"$atext":"$actionbar_text","controls":[{"visore@hud.ars_visore":{}}]+[{f"v{k}@hud.ars_vista":{"$segno":segno_vista(k),"$tex":f"textures/ui/arsenale/ottica_{k}"}} for k in range(1,len(OTTICHE)+1)]+[{f"v{k}@hud.ars_vista_larga":{"$segno":segno_vista(k),"$tex":f"textures/ui/arsenale/ottica_{k}"}} for k in range(len(OTTICHE)+1,len(OTTICHE)+len(BINO)+1)]},
     "ars_fabbrica_viste":{"type":"panel","layer":0,"factory":{"name":"hud_actionbar_text_factory","control_ids":{"hud_actionbar_text":"hud_actionbar_text@hud.ars_viste"}}},
     "ars_hud":{"type":"panel","size":["100%","100%"],"layer":31,"alpha":"@hud.ars_svanisci","propagate_alpha":True,"$atext":"$actionbar_text","controls":[
        {"riquadro":{"type":"panel","size":"$quadro","anchor_from":"$dove","anchor_to":"$dove","offset":"$bordo","propagate_alpha":True,"$dove|default":"top_right","$bordo|default":[-6,6],**{k+"|default":v for k,v in forma(1,0,0).items()},"variables":R_F,"controls":[
          {"di_lato":{"type":"panel","size":["100%","100%"],"offset":"$sx","$sx|default":[0,0],"variables":R_X,"propagate_alpha":True,"controls":[{"in_altezza":{"type":"panel","size":["100%","100%"],"offset":"$sy","$sy|default":[0,0],"variables":R_Y,"propagate_alpha":True,"controls":[{f"a{n}@hud.ars_arma":{"$id":"ars:"+n,"$tex":"textures/ui/arsenale/"+n}} for n in TUTTI]}}]}}]}},
        {"mirini":{"type":"panel","size":[96,96],"$mira|default":[48,48],"variables":R_M,"anchor_from":"center","anchor_to":"center","propagate_alpha":True,"controls":[{f"m{n}_{l}@hud.ars_mirino":{"$segno":segno_mirino(n,l),"$tex":f"textures/ui/arsenale/mirino_{n}_{l}"}} for n,l in MM]+[{f"c{k}@hud.ars_mirino":{"$segno":segno_colpo(k),"$tex":f"textures/ui/arsenale/colpo_{k}"}} for k in(1,2,3)]}}]},
     "ars_fabbrica":{"type":"panel","factory":{"name":"hud_actionbar_text_factory","control_ids":{"hud_actionbar_text":"hud_actionbar_text@hud.ars_hud"}}},
     "root_panel":{"modifications":[{"array_name":"controls","operation":"insert_front","value":[{"ars_fabbrica_viste@hud.ars_fabbrica_viste":{}},{"ars_fabbrica@hud.ars_fabbrica":{}}]}]}})
