"""Finestra dei due banchi: sfondi, pulsanti e ui/server_form.json. Le posizioni (SLOT) devono coincidere con quelle di banchi.js"""
import cairocffi as cairo, math, random, numpy as np
from hud import hud_id, figura
from componenti import *
L_,A_=320,200; K=4; SEGNO='§u§c§g§e'; SCELTO='§0§1'; PRONTO='§0§2'; CHIUSO='§0§3'; LARGO='§0§4'
TEMI={'parts':dict(segno=SEGNO+'§1',acc=(.96,.55,.16),titolo='GUNSMITH PARTS BENCH'),'assembly':dict(segno=SEGNO+'§2',acc=(.24,.78,.80),titolo='WEAPON ASSEMBLY BENCH')}
S=dict(tab=0,cell=6,craft=18,craftMany=19,preview=20,name=21,statNames=22,statValues=23,about=24,category=25,cost=26,message=34,total=35)
def tela(w,h): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w*K,h*K); c=cairo.Context(s); c.scale(K,K); return s,c
def array(s): b=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(s.get_height(),s.get_stride()//4,4).astype(float); a=b[...,3:]; rgb=np.where(a>0,b[...,2::-1]*255/np.maximum(a,1),0); return np.dstack([rgb,a]).clip(0,255).astype(np.uint8)
def taglio(c,x,y,w,h,t):
    c.move_to(x+t,y); c.line_to(x+w,y); c.line_to(x+w,y+h-t); c.line_to(x+w-t,y+h); c.line_to(x,y+h); c.line_to(x,y+t); c.close_path()
def grad(y0,y1,a,b): g=cairo.LinearGradient(0,y0,0,y1); g.add_color_stop_rgba(0,*a); g.add_color_stop_rgba(1,*b); return g
def incasso(c,x,y,w,h,t=3,scuro=(.055,.065,.075,1)):
    taglio(c,x,y,w,h,t); c.set_source_rgba(*scuro); c.fill_preserve(); c.set_line_width(.75); c.set_source_rgba(.33,.37,.41,1); c.stroke()
    c.move_to(x+t,y+.8); c.line_to(x+w-.8,y+.8); c.set_source_rgba(0,0,0,.6); c.stroke()
def sfondo(tema):
    acc=TEMI[tema]['acc']; s,c=tela(L_,A_); rn=random.Random(4)
    taglio(c,.8,.8,L_-1.6,A_-1.6,8); c.set_source(grad(0,A_,(.185,.205,.23,1),(.105,.118,.135,1))); c.fill_preserve(); c.save(); c.clip()
    c.set_line_width(.25)
    for _i in range(520): y=rn.random()*A_; x=rn.random()*L_; l=10+rn.random()*60; c.set_source_rgba(1,1,1,.012+.02*rn.random()); c.move_to(x,y); c.line_to(x+l,y); c.stroke()
    c.rectangle(0,0,L_,20); c.set_source(grad(0,20,(.09,.10,.115,1),(.055,.062,.072,1))); c.fill()
    for i in range(12): x=232+i*6; c.move_to(x,20); c.line_to(x+5,0); c.line_to(x+8,0); c.line_to(x+3,20); c.close_path(); c.set_source_rgba(*acc,.05+.022*i if i<9 else .25); c.fill()
    c.rectangle(0,20,L_,1.1); c.set_source_rgba(*acc,1); c.fill(); c.restore()
    taglio(c,.8,.8,L_-1.6,A_-1.6,8); c.set_line_width(1.5); c.set_source_rgba(.42,.46,.51,1); c.stroke()
    # simbolo nella barra del titolo
    c.save(); c.translate(14,10.4); c.set_source_rgba(*acc,1)
    if tema=='parts':
        for i in range(8): c.save(); c.rotate(i*math.pi/4); c.rectangle(-1.2,-6.6,2.4,3); c.fill(); c.restore()
        c.arc(0,0,4.7,0,7); c.fill(); c.set_source_rgba(.07,.08,.09,1); c.arc(0,0,2,0,7); c.fill()
    else:
        c.set_line_width(1.2); c.arc(0,0,5,0,7); c.stroke(); c.arc(0,0,1.1,0,7); c.fill()
        for i in range(4): c.save(); c.rotate(i*math.pi/2); c.rectangle(-.6,-7,1.2,3.6); c.fill(); c.restore()
    c.restore()
    incasso(c,4.5,56.5,152,113); incasso(c,4.5,172,152,23.5,2)
    # riquadro dell'anteprima: carta millimetrata
    x,y,w,h=162.5,24.5,152.5,58; incasso(c,x,y,w,h,4,(.045,.085,.115,1) if tema=='assembly' else (.105,.075,.05,1)); c.save(); taglio(c,x,y,w,h,4); c.clip(); c.set_line_width(.3)
    for i in range(0,40): c.set_source_rgba(*acc,.22 if i%4==0 else .09); c.move_to(x+i*4,y); c.line_to(x+i*4,y+h); c.move_to(x,y+i*4); c.line_to(x+w,y+i*4); c.stroke()
    g=cairo.RadialGradient(x+w/2,y+h/2,4,x+w/2,y+h/2,80); g.add_color_stop_rgba(0,*acc,.20); g.add_color_stop_rgba(1,0,0,0,.35); c.set_source(g); c.paint(); c.restore()
    c.set_line_width(.9); c.set_source_rgba(*acc,.9)
    for sx,sy,dx,dy in((x+w-3,y+3,-1,1),(x+3,y+h-3,1,-1)): c.move_to(sx+dx*7,sy); c.line_to(sx,sy); c.line_to(sx,sy+dy*7); c.stroke()
    c.rectangle(163,136.3,151,.7); c.set_source_rgba(*acc,.55); c.fill()
    for vx,vy in((314.5,190.5),(5.2,51)):
        pass
    for vx,vy in((7,193.7),(313,26)): pass
    return array(s)
def pezzo(w,h,f): s,c=tela(w,h); f(c); return array(s)
def scheda(st,acc):
    def f(c):
        taglio(c,.5,.5,23,19,3); a={'off':((.17,.19,.215,1),(.12,.135,.15,1)),'press':((.26,.29,.32,1),(.2,.22,.25,1)),'on':((acc[0]*.42,acc[1]*.42,acc[2]*.42,1),(acc[0]*.2,acc[1]*.2,acc[2]*.2,1))}[st]
        c.set_source(grad(0,20,*a)); c.fill_preserve(); c.set_line_width(.8); c.set_source_rgba(*(acc if st=='on' else (.36,.40,.44)),1); c.stroke()
        if st=='on': c.rectangle(1,17.8,21.5,1.6); c.set_source_rgba(*acc,1); c.fill()
    return pezzo(24,20,f)
def casella(st,acc):
    def f(c):
        taglio(c,.5,.5,35,35,3.5); a={'off':((.21,.232,.258,1),(.145,.16,.18,1)),'press':((.27,.30,.33,1),(.2,.22,.25,1))}.get(st)
        if a: c.set_source(grad(0,36,*a)); c.fill_preserve(); c.set_line_width(.7); c.set_source_rgba(.31,.345,.38,1); c.stroke()
        else:
            g=cairo.RadialGradient(18,18,2,18,18,24); g.add_color_stop_rgba(0,*acc,.10); g.add_color_stop_rgba(1,*acc,.42); c.set_source(g); c.fill_preserve(); c.set_line_width(1.4); c.set_source_rgba(*acc,1); c.stroke()
    return pezzo(36,36,f)
def bottone(w,st,acc):
    def f(c):
        taglio(c,.5,.5,w-1,19,4); k={'off':1,'press':.72}.get(st,0)
        if k: c.set_source(grad(0,20,(*[min(1,x*k*1.08) for x in acc],1),(*[x*k*.62 for x in acc],1)))
        else: c.set_source(grad(0,20,(.20,.215,.235,1),(.14,.15,.165,1)))
        c.fill_preserve(); c.set_line_width(.9); c.set_source_rgba(*([min(1,x*1.2+.12) for x in acc] if k else (.33,.36,.39)),1); c.stroke()
        if k==1: c.move_to(5,1.6); c.line_to(w-2,1.6); c.set_source_rgba(1,1,1,.35); c.set_line_width(.7); c.stroke()
    return pezzo(w,20,f)
def tacca(c): c.set_source_rgba(.07,.09,.08,1); c.arc(3,3,3,0,7); c.fill(); c.set_source_rgba(.36,.90,.42,1); c.arc(3,3,2.1,0,7); c.fill()
def croce(c):
    c.set_line_width(1.6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(.86,.89,.92,1); c.move_to(4.5,4.5); c.line_to(10.5,10.5); c.move_to(10.5,4.5); c.line_to(4.5,10.5); c.stroke()
def costo(c,fondo=(.055,.065,.075,1)): taglio(c,.4,.4,35.2,15.2,2); c.set_source_rgba(*fondo); c.fill_preserve(); c.set_line_width(.6); c.set_source_rgba(.29,.325,.36,1); c.stroke()
# ---------------------------------------------------------------- JSON UI
CN="form_buttons"; TX={"binding_name":"#form_button_text","binding_type":"collection","binding_collection_name":CN}; DET={"binding_type":"collection_details","binding_collection_name":CN}
vista=lambda e,t="#visible":{"binding_type":"view","source_property_name":e,"target_property_name":t}
ha=lambda s:f"(not ((#form_button_text - '{s}') = #form_button_text))"; manca=lambda s:f"((#form_button_text - '{s}') = #form_button_text)"
pieno="(not (#form_button_text = ''))"
AN=lambda x,y,**k:{"anchor_from":"top_left","anchor_to":"top_left","offset":[x,y],**k}
img=lambda t,w,h,x,y,l,b=None:{"type":"image","texture":t,"size":[w,h],"layer":l,**AN(x,y),**({"bindings":b} if b else {})}
TEXB=[{"binding_name":"#form_button_texture","binding_name_override":"#texture","binding_type":"collection","binding_collection_name":CN},{"binding_name":"#form_button_texture_file_system","binding_name_override":"#texture_file_system","binding_type":"collection","binding_collection_name":CN}]
def icona_ui(w,h,x,y,l,cond=None): return {"type":"image","size":[w,h],"layer":l,**AN(x,y),"bindings":TEXB+([TX] if cond else [])+[vista("((not ((#texture = '') or (#texture = 'loading')))"+(f" and {cond})" if cond else ")"))]}
def testo(w,x,y,l,scala=1.0,colore=(1,1,1),al='left',segno=None,h='default'):
    o={"type":"label","size":[w,h],"layer":l,**AN(x,y),"text":"#form_button_text","localize":False,"shadow":True,"color":list(colore),"text_alignment":al,"font_scale_factor":scala,"bindings":[TX]}
    if segno: o["text"]="#etichetta"; o["bindings"]=[TX,vista(f"(#form_button_text - '{segno}')","#etichetta")]
    return o
def tasto(w,h,off,press,l=3):
    f=lambda t:{"type":"image","texture":t,"size":["100%","100%"],"layer":1}
    return {"$pressed_button_name":"button.form_button_click","size":[w,h],"layer":l,**AN(0,0),"bindings":[DET,TX,vista(pieno)],"controls":[{"default":f(off)},{"hover":f(press)},{"pressed":f(press)}]}
def fila(nome,w,h,x,y,figli,l=2): return {nome:{"type":"stack_panel","orientation":"horizontal","size":[w,h],"layer":l,**AN(x,y),"collection_name":CN,"controls":figli}}
def posto(n,i,w,h,controlli): return {f"{n}{i}":{"type":"panel","size":[w,h],"collection_index":i,"controls":controlli}}
U="textures/ui/ucge/"
def finestra(t):
    acc=TEMI[t]['acc']; c=[{"sfondo":{"type":"image","texture":U+f"window_{t}","size":[L_,A_],"layer":1}},
     {"titolo":{"type":"label","text":TEMI[t]['titolo'],"localize":False,"shadow":True,"color":[1,1,1],"layer":3,"size":["default","default"],**AN(27,6.5)}},
     {"chiudi@common.close_button":{"$close_button_offset":[-1,0],"$close_button_default_texture":U+"close","layer":20}}]
    c.append(fila('schede',150,20,6,26,[posto('s',S['tab']+i,25,20,[{"tasto@common.button":tasto(24,20,U+"tab_off",U+"tab_press")},{"scelta":img(U+f"tab_on_{t}",24,20,0,0,5,[TX,vista(ha(SCELTO))])},{"icona":icona_ui(16,16,4,1,6)}]) for i in range(6)]))
    uno=lambda n,i,w,h,x,y,k: c.append(fila('f_'+n,w,h,x,y,[posto(n,i,w,h,k)]))
    uno('categoria',S['category'],148,9,8,47.5,[{"t":testo(148,0,0,2,.8)}])
    for r in range(3):
        c.append(fila(f'riga{r}',148,37,7,58.5+r*37,[posto('c',S['cell']+r*4+k,37,37,[{"tasto@common.button":tasto(36,36,U+"cell_off",U+"cell_press")},{"scelta":img(U+f"cell_on_{t}",36,36,0,0,5,[TX,vista(ha(SCELTO))])},{"icona":icona_ui(30,30,3,3,6)},{"pronto":img(U+"ready",6,6,28,28,8,[TX,vista(ha(PRONTO))])}]) for k in range(4)]))
    uno('messaggio',S['message'],146,20,8,175,[{"t":testo(146,0,0,2,.8)}])
    uno('anteprima',S['preview'],150,56,164,25.5,[{"larga":icona_ui(108,54,21,1,3,ha(LARGO))},{"quadra":icona_ui(50,50,50,3,3,manca(LARGO))}])
    uno('nome',S['name'],150,10,164,85.5,[{"t":testo(150,0,0,2,1.0,[min(1,a*.85+.25) for a in acc])}])
    uno('testo',S['about'],150,30,164,96,[{"t":testo(150,0,0,2,.8)}])
    uno('voci',S['statNames'],50,32,164,104.5,[{"t":testo(50,0,0,2,.8)}]); uno('barre',S['statValues'],100,32,214,104.5,[{"t":testo(100,0,0,2,.8)}])
    for r in range(2):
        c.append(fila(f'costi{r}',150,17,164,139+r*17,[posto('m',S['cost']+r*4+k,37.5,17,[{"tasto@common.button":tasto(36,16,U+"cost",U+"cost_press",1)},{"icona":icona_ui(13,13,1.5,1.5,3)},{"t":testo(22,14.5,4.8,3,.75)}]) for k in range(4)]))
    et={"anchor_from":"center","anchor_to":"center","offset":[0,0]}
    crea=lambda w,segno,spento:[{"tasto@common.button":tasto(w,20,U+f"craft{w}_{t}",U+f"craft{w}_press_{t}")}]+([{"spento":img(U+"craft112_locked",w,20,0,0,5,[TX,vista(ha(CHIUSO))])}] if spento else [])+[{"t":{**testo("default",0,0,7,1.0,(1,1,1),'center',segno),**et}}]
    c.append(fila('crea',152,20,163,175,[posto('crea',S['craft'],113,20,crea(112,CHIUSO,True)),posto('tanti',S['craftMany'],37,20,crea(36,None,False))]))
    return {"type":"panel","size":[L_,A_],"layer":40,"bindings":[{"binding_name":"#title_text"},vista(f"(not ((#title_text - '{TEMI[t]['segno']}') = #title_text))")],"controls":c}
def scrivi_finestra(BP,RP,J,PNG,nomi_armi,gruppi,mod):
    for t,d in TEMI.items():
        PNG(f"{RP}/{U}window_{t}.png",sfondo(t)); PNG(f"{RP}/{U}tab_on_{t}.png",scheda('on',d['acc'])); PNG(f"{RP}/{U}cell_on_{t}.png",casella('on',d['acc']))
        for w in(112,36): PNG(f"{RP}/{U}craft{w}_{t}.png",bottone(w,'off',d['acc'])); PNG(f"{RP}/{U}craft{w}_press_{t}.png",bottone(w,'press',d['acc']))
    for n,a in(('tab_off',scheda('off',(.5,)*3)),('tab_press',scheda('press',(.5,)*3)),('cell_off',casella('off',(.5,)*3)),('cell_press',casella('press',(.5,)*3)),('craft112_locked',bottone(112,'chiuso',(.5,)*3)),('ready',pezzo(6,6,tacca)),('cost',pezzo(36,16,costo)),('cost_press',pezzo(36,16,lambda c:costo(c,(.2,.225,.25,1)))),('close',pezzo(15,15,croce))): PNG(f"{RP}/{U}{n}.png",a)
    J(f"{RP}/ui/server_form.json",{"namespace":"server_form",**{f"ucge_{t}":finestra(t) for t in TEMI},
      "ucge_benches":{"type":"panel","size":[L_,A_],"controls":[{f"{t}@server_form.ucge_{t}":{}} for t in TEMI]},
      "long_form":{"modifications":[{"array_name":"bindings","operation":"insert_back","value":[{"binding_name":"#title_text"},vista(f"((#title_text - '{SEGNO}') = #title_text)")]}]},
      "main_screen_content":{"modifications":[{"array_name":"controls","operation":"insert_back","value":[{"ucge_form_factory":{"type":"panel","factory":{"name":"server_form_factory","control_ids":{"long_form":"@server_form.ucge_benches"}}}}]}]}})
    for i in ARMI_FUOCO:
        f=figura(mod[i],256,128); xs=np.where(f[...,3].any(0))[0]; ys=np.where(f[...,3].any(1))[0]; f=np.roll(f,((128-ys[0]-ys[-1]-1)//2,(256-xs[0]-xs[-1]-1)//2),(0,1)); PNG(f"{RP}/{U}weapon_{hud_id(i)}.png",f)
    # ricette per lo script
    ic=lambda i:f"textures/items/arsenale/{i}"; mat={k:{"name":n,"icon":"textures/"+t,**({"suffix":v[1:]} if v[0]=='*' else {"items":["minecraft:"+x for x in v.split('|')]})} for k,(n,t,v) in MATERIALI.items()}
    mat.update({k:{"name":v[0],"icon":ic(k),"items":["arsenale:"+k]} for k,v in COMPONENTI.items()})
    parti=lambda i:{"id":i,"name":COMPONENTI[i][0],"icon":ic(i),"picture":ic(i),"count":1,"about":COMPONENTI[i][3],"cost":[[k,n] for k,n in COMPONENTI[i][4].items()]} if i in COMPONENTI else {"id":i,"name":MUNI[i[5:]][0],"icon":ic(i),"picture":ic(i),"count":MUNI[i[5:]][1],"about":f"Makes {MUNI[i[5:]][1]} rounds at a time.","cost":[[k,n] for k,n in COSTO_MUNI[i[5:]].items()]}
    arma=lambda i:{"id":i,"name":nomi_armi[i],"icon":ic(i),"picture":f"{U}weapon_{hud_id(i)}","wide":True,"count":1,"cost":[[k,n] for k,n in ASSEMBLAGGIO[i].items()]}
    B={'parts_bench':{"name":"Gunsmith Parts Bench","theme":TEMI['parts']['segno'][len(SEGNO):],"hint":"Green dot: you have all the materials.","sounds":["arsenale.motosega_taglio","arsenale.cartuccia"],"tabs":[{"name":n,"icon":ic(i),"recipes":[parti(x) for x in L]} for n,i,L in SCHEDE_PARTI]},
       'assembly_bench':{"name":"Weapon Assembly Bench","theme":TEMI['assembly']['segno'][len(SEGNO):],"hint":"Make the parts at the Gunsmith Parts Bench.","sounds":["arsenale.caricatore_dentro","arsenale.carrello"],"tabs":[{"name":n,"icon":ic(i),"recipes":[arma(x) for x in ARMI_FUOCO if ARMI_FUOCO[x][1]==g]} for g,n,i in gruppi if g not in('mischia','munizioni')]}}
    for b in B.values(): assert len(b['tabs'])<=6 and all(len(t['recipes'])<=12 and all(len(r['cost'])<=8 for r in t['recipes']) for t in b['tabs'])
    righe=lambda o:json.dumps(o,ensure_ascii=False)
    s="// Workbench recipes. cost = [material or part, amount]\nexport const MATERIALS = {\n"+"".join(f"  {k}: {righe(v)},\n" for k,v in mat.items())+"};\n\nexport const BENCHES = {\n"
    for k,b in B.items():
        s+=f"  {k}: {{ name: {righe(b['name'])}, theme: {righe(b['theme'])}, hint: {righe(b['hint'])}, sounds: {righe(b['sounds'])}, tabs: [\n"
        for t in b['tabs']: s+=f"    {{ name: {righe(t['name'])}, icon: {righe(t['icon'])}, recipes: [\n"+"".join(f"      {righe(r)},\n" for r in t['recipes'])+"    ] },\n"
        s+="  ] },\n"
    open(BP+'/scripts/recipes.js','w').write(s+"};\n")
