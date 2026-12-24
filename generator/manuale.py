"""Il libro guida: testi, pagine per lo script e finestra a forma di libro aperto (pezzi del libro vanilla). Le posizioni P devono coincidere con PLACE di manuale.js"""
from finestra import *; from granate import GRANATE; import equip_nuovi as EN
MARCA=SEGNO+'§5'
P=dict(home=0,prev=1,next=2,cell=3,chapter=23,title=35,number=36,cover=37,intro=38,picture=39,square=40,name=41,text=42,statNames=43,statValues=44,listTitle=45,item=46,moreTitle=54,more=55,long=63,longName=64,total=65)
DESCR={
'vipera':"Light polymer sidearm. Cheap to make, easy to control: a good first gun.",'centurione':"Steel frame and .45 rounds. Slow and heavy, but every hit counts.",'falco':"Competition slide and trigger. The most precise of the 9mm handguns.",'scorpione':"A handgun that fires full auto. Devastating close up, wild beyond that.",
'ombra':"Built around its suppressor: monsters fall before they hear anything.",'titano':"Huge .50 handgun. Seven shots that hit like a rifle, with a kick to match.",'sceriffo':"Long-barreled revolver from another age. Accurate and very powerful.",'tk30':"Old army sidearm. Fast rounds that carry further than most handguns.",'mastino':"Pocket revolver. Five strong rounds for when things get too close.",
'vespa':"Tiny and folding, with a fast bolt. Made for corridors.",'cobra':"The balanced submachine gun: steady, reliable, good at everything.",'gangster':"Drum magazine and walnut grips. Heavy, but fifty rounds are fifty rounds.",'mantide':"Magazine on top, 20 rounds a second. Small bullets, lots of them.",'um45':"Slow, hard-hitting .45 bursts that stay on target.",
'lupo':"The standard rifle: light, precise and ready for every attachment.",'orso':"Rough and unstoppable. Hits harder than the others and kicks harder too.",'grifone':"Magazine behind the grip: a long barrel in a short rifle.",'drago':"One precise shot at a time, with a scope. Between a rifle and a sniper.",'spettro':"Suppressed carbine for quiet work at medium range.",'veterano':"Wooden wartime rifle. No tricks: strong rounds, one per pull.",'gx36':"Low recoil and a clear sight picture. The easiest rifle to keep on target.",'av9':"Heavy subsonic rounds through a built-in suppressor. Quiet and deadly.",
'aquila':"Bolt-action hunter with a wooden stock. Clean, cheap long shots.",'artico':"Cold weather precision rifle. More power and more reach than the Alpine.",'tuono':".50 caliber anti-materiel rifle. Nothing survives twice. Brace yourself.",'cacciatore':"Lever-action from the frontier. Fast second shot, no scope needed.",'svk63':"Semi-automatic marksman rifle: ten strong rounds without losing sight.",
'rinoceronte':"Classic pump shotgun. Eight pellets that clear a room.",'doppietta':"Two barrels, two shells, very little left standing.",'bufalo':"Automatic shotgun with a drum. Empties a doorway in seconds.",'ks12':"Shotgun on a rifle body, with a box magazine for quick reloads.",
'martello_mg':"Belt-fed machine gun. Pins down anything as long as the belt lasts.",'tempesta':"Six spinning barrels. Needs a moment to start, then nothing stops it.",'gl6':"Revolving launcher: six grenades that fall in an arc.",'p9b':"Three shots for every pull of the trigger. Light, quick, hungry for ammo.",'c9':"Between a submachine gun and a rifle: 9mm rounds that reach far and stay on target.",'hr50':"Slow and brutal .50 rounds from a rifle. Few enemies need a second one.",'xb4':"Silent and scoped. Bolts drop a little with distance: pick them up and use them again.",'stub12':"Sawed-off double barrel, fired with one hand. Two shells, very close, very final.",'lmg7':"Drum-fed light machine gun. Almost a rifle to carry, 75 rounds to spend.",'ft2':"Hold to spray burning fuel. Leaves fire on the ground, useless under water.",'rg1':"Charges for a moment, then goes through six enemies in a line.",'rl7':"One rocket, one very large explosion. Mind what is behind you.",
'coltello':"Fast stabs. Special: a cut that keeps bleeding.",'artiglio':"Curved claw, quicker than the eye. Special: a cut that keeps bleeding.",'machete':"Clears vines and zombies alike. Special: a full spin.",'katana':"Folded steel, held with both hands. Special: a dash through the enemies.",'templare':"Knightly sword with long reach. Special: a full spin.",'ascia':"Two edges, one idea. Also cuts trees. Special: a full spin.",'mazza_ferrata':"Steel spikes that ignore armor. Special: a ground slam.",'maglio':"The heaviest blow of all. Special: a ground slam that throws enemies.",
'alabarda':"Keeps trouble at a distance. Special: a long thrust.",'mazza_chiodata':"A bat, some nails, bad intentions. Special: a home run.",'piede_di_porco':"Opens crates and skulls. Special: a home run.",'falce':"Wide sweeps for crowds. Special: a harvest that heals you.",'motosega':"Hold to cut. Also fells trees quickly. Loud."}
COME=[("Shooting",'lupo',"Use (or the Fire button) shoots. Hold it with automatic weapons.\n\nCrouch to aim: shots are much tighter and scoped rifles zoom in.\n\nSwing at the air to reload, or just run out of rounds. Heads take 60% more damage.\n\nThe counter at the top right shows the rounds in the gun and the ones you carry."),
("Making weapons",'steel_receiver',"1. Craft the Gunsmith Parts Bench and turn iron, copper, wood and redstone into parts and ammo.\n\n2. Craft the Weapon Assembly Bench and put the parts together.\n\nA red slot means that something is missing. Tap an ingredient to read its name.\n\nMelee weapons and ammo can also be made on a crafting table."),
("Attachments",'a_scope',"The Weapon Mod Bench makes attachments and mounts them.\n\nIn its first tab, tap an attachment to put it on and tap a slot to take it off. You always get it back.\n\nEvery kind of gun has its own parts: optic, muzzle, rail and magazine."),
("Coatings",'coat_black',"A coating repaints the whole weapon, attachments included, also those you mount later.\n\nMake it in the Coatings tab of the Weapon Mod Bench and tap it in the first tab: it goes in the Skin slot.\n\nIt works on melee weapons too."),
("Grenades",'gr_frag',"Use throws the grenade: the left hand pulls the ring, the right one throws.\n\nCrouch for a short, low toss.\n\nGrenades bounce on walls and floors. Smoke, gas and fire stay where they burst, so keep moving.\n\nA gas mask stops gas. Turn away from flashbangs."),
("Melee",'katana',"Attack several times in a row for a chain of three different blows.\n\nUse is the special move of the weapon: a dash, a spin, a slam, a thrust... It needs a few seconds to recharge.\n\nMelee weapons can be enchanted and repaired like swords."),
("Armor sets",'plate_carrier',"Vests stop part of every bullet, on top of the normal armor.\n\nWear a complete set to unlock its bonus: speed, resistance, steadier aim, protection from explosions, fire or falls.\n\nHeavy sets slow you down."),
("Commands",'field_manual',"With cheats on:\n\n/ucge:kit <group>\n\nGroups: handguns, smgs, rifles, snipers, shotguns, heavy, melee, grenades, gear, attachments, coatings, benches, manual.\n\nIn scripts/config.js you can change every number, and let explosions break blocks.")]
VAN={'I':'iron','W':'planks','Q':'gold','R':'redstone','L':'glass','D':'diamond','d':'quartz','K':'coal','B':'iron_block','S':'stick','F':'flint','l':'leather','U':'string','n':'nugget','r':'red_dye','P':'gunpowder','c':'copper','C':'canna','M':'meccanismo','G':'impugnatura','O':'orange_dye'}
def capitoli(gruppi,nomi,cat):
    ic=lambda i:f"textures/items/arsenale/{i}"; nome=lambda k:MATERIALI[k][0] if k in MATERIALI else COMPONENTI[k][0]; fig=lambda k:"textures/"+MATERIALI[k][1] if k in MATERIALI else ic(k)
    L=lambda t,c:[t,[[nome(k),n,fig(k)] for k,n in c.items()]]; pic=lambda i:f"textures/ui/ucge/{i}"; o=[]
    TIT={'pistole':"Handguns",'mitragliette':"Submachine Guns",'assalto':"Assault Rifles",'precisione':"Sniper Rifles",'pompa':"Shotguns",'pesanti':"Heavy Weapons"}
    for g,n,i in gruppi:
        if g in TIT: o.append({"name":TIT[g],"icon":ic(i),"entries":[{"name":nomi[x],"icon":ic(x),"picture":pic(x),"text":DESCR[x]+f" {ARMI_FUOCO[x][5]} round{'s' if ARMI_FUOCO[x][5]>1 else ''}, {MUNI[ARMI_FUOCO[x][7]][0]}.","stats":statistiche(x),"list":L("Weapon Assembly Bench",ASSEMBLAGGIO[x]),"more":["Attachments",[[MO.MODS[k][0],1,ic(k)] for k in MO.adatti(x)][:8]]} for x in ARMI_FUOCO if ARMI_FUOCO[x][1]==g]})
    conta=lambda r:{VAN[c]:r.count(c) for c in dict.fromkeys(r)}
    o.append({"name":"Melee Weapons","icon":ic('katana'),"entries":[{"name":v[0],"icon":ic(k),"picture":pic(k),"text":DESCR[k],"stats":[["Damage",round(v[1]/14,2)],["Durability",round((v[2] or 1200)/1200,2)],["Recharge",round(max(.08,1-v[4]/9),2)]],"list":L("Crafting table",conta(v[5]))} for k,v in ARMI_MISCHIA.items()]})
    o.append({"name":"Grenades","icon":ic('gr_frag'),"entries":[{"name":v[0],"icon":ic(k),"text":v[2],"stats":v[5],"list":L("Gunsmith Parts Bench: makes 2",v[3])} for k,v in GRANATE.items()]})
    import rivestimenti as RI
    o.append({"name":"Attachments","icon":ic('a_scope'),"entries":[{"name":r['oggetto_nome'],"icon":ic(r['oggetto']),"text":r['testo'],"list":L("Weapon Mod Bench",r['costo'])} for r in RI.RIVESTIMENTI.values()]+[{"name":v[0],"icon":ic(k),"text":v[6],"list":L("Weapon Mod Bench",v[7])} for k,v in MO.MODS.items()]})
    o.append({"name":"Body Gear","icon":ic('plate_carrier'),"entries":[{"name":v[0],"icon":ic(k),"text":v[5]+(f" Stops {round(PROIETTILI[k]*100)}% of bullet damage." if k in PROIETTILI and 'bullet' not in v[5] else ''),"stats":[["Armor",round(v[3]/8,2)],["Durability",round(v[4]/760,2)]],"list":L("Weapon Assembly Bench",v[6])} for k,v in EQUIP.items()]})
    o.append({"name":"Parts & Ammo","icon":ic('bolt_carrier'),"entries":[{"name":v[0],"icon":ic(k),"text":v[3],"list":L("Gunsmith Parts Bench",v[4])} for k,v in COMPONENTI.items()]+[{"name":v[0],"icon":ic('muni_'+k),"text":f"Makes {v[1]} at a time.","list":L("Gunsmith Parts Bench",COSTO_MUNI[k])} for k,v in MUNI.items()]})
    o.append({"name":"How to Play","icon":ic('field_manual'),"entries":[{"name":n,"icon":ic(i),"long":t} for n,i,t in COME]}); return o
MATERIALI.update({'orange_dye':("Orange Dye","items/dye_powder_orange","orange_dye")})
# ---------------------------------------------------------------- finestra
INCH=[.27,.19,.11]
def scritta(w,x,y,scala=1.0,al='left',col=INCH,segno=None,l=2):
    o=testo(w,x,y,l,scala,al,segno); o['color']=col; return o
def libro():
    U="textures/ui/ucge/"
    im=lambda t,w,h,x,y,l:img(V+t,w,h,x,y,l)
    c=[{"copertina":img(U+"copertina",318,188,0,0,1)},{"pag_s":im("book_pageedge_left",40,174,7,7,2)},{"pag_d":im("book_pageedge_right",40,174,271,7,2)},{"piega_s":im("book_pagecrease_left",112,174,47,7,2)},{"piega_d":im("book_pagecrease_right",112,174,159,7,2)},{"chiudi@common.close_button":{"$close_button_offset":[-3,3],"layer":20}}]
    uno=lambda n,i,w,h,x,y,k: c.append(fila('m_'+n,w,h,x,y,[posto(n,i,w,h,k)],6)); bot=lambda w,h,a,b,p:{"tasto@common.button":tasto(w,h,a,b,p,1)}
    X=16; D=172
    uno('titolo',P['title'],112,10,X,15,[{"t":scritta(112,0,0,1.0)}]); uno('numero',P['number'],30,10,X+48,160,[{"t":scritta(30,0,0,.8,'center')}])
    cel=lambda n,i,w=25:posto(n,i,w,w,[bot(w,w,U+"carta",U+"carta_sopra",U+"carta_sopra")|{},{"scelta":{**img(U+"carta_scelta",w,w,0,0,4),"bindings":[TX,vista(ha(SCELTO))]}},{"icona":icona_ui(20,20,2.5,2.5,6)}])
    for r in range(5): c.append(fila(f'm_riga{r}',100,25,X+12,28+r*26,[cel('c',P['cell']+r*4+k) for k in range(4)],6))
    uno('casa',P['home'],18,16,X+114,12,[bot(17,15,U+"carta",U+"carta_sopra",U+"carta_sopra"),{"segno":img(U+"indice",11,11,3,2,5,[TX,vista(pieno)])}])
    uno('prima',P['prev'],16,16,X+2,158,[bot(16,16,V+"book_arrowleft_default",V+"book_arrowleft_hover",V+"book_arrowleft_pressed")]); uno('dopo',P['next'],16,16,X+108,158,[bot(16,16,V+"book_arrowright_default",V+"book_arrowright_hover",V+"book_arrowright_pressed")])
    # copertina e indice
    uno('copertina',P['cover'],130,20,X,26,[{"t":scritta(126,0,0,1.6,'center')}])
    uno('intro',P['intro'],130,130,X,48,[{"stemma":img(U+"stemma",112,40,9,0,3,[TX,vista(pieno)])},{"t":scritta(130,0,46,.8)}])
    for r in range(4): c.append(fila(f'm_cap{r}',129,38,D,14+r*39,[posto('cap',P['chapter']+r*3+k,43,38,[bot(41,37,U+"carta",U+"carta_sopra",U+"carta_sopra"),{"icona":icona_ui(20,20,10.5,2,6)},{"t":scritta(39,1,22.5,.55,'center',l=5)}]) for k in range(3)],6))
    # scheda
    uno('figura',P['picture'],100,50,D+14,8,[{"icona":icona_ui(100,50,0,0,3)}]); uno('quadro',P['square'],46,46,D+42,10,[{"cella":img(U+"carta",46,46,0,0,1,[TX,vista(pieno)])},{"icona":icona_ui(40,40,3,3,3)}])
    uno('nome',P['name'],130,9,D,59,[{"t":scritta(130,0,0,1.0,'left',[.45,.12,.08])}]); uno('testo',P['text'],130,30,D,69,[{"t":scritta(130,0,0,.75)}]); uno('voci',P['statNames'],40,28,D,99,[{"t":scritta(40,0,0,.7)}]); uno('barre',P['statValues'],88,28,D+42,99,[{"t":scritta(88,0,0,.7)}])
    pz=lambda n,i:posto(n,i,16,16,[bot(16,16,U+"carta",U+"carta_sopra",U+"carta_sopra"),{"icona":icona_ui(13,13,1.5,1.5,5)},{"t":{**scritta(14,1.5,9.5,.65,'right',[.16,.07,.02],l=7)}}])
    uno('lista',P['listTitle'],130,8,D,126,[{"t":scritta(130,0,0,.7)}]); c.append(fila('m_pezzi',130,16,D,133,[pz('p',P['item']+k) for k in range(8)],6)); uno('altri',P['moreTitle'],130,8,D,151,[{"t":scritta(130,0,0,.7)}]); c.append(fila('m_altri',130,16,D,158,[pz('q',P['more']+k) for k in range(8)],6))
    uno('lungo',P['long'],130,100,D,28,[{"t":scritta(130,0,0,.8)}])
    uno('lungo_t',P['longName'],130,12,D,14,[{"t":scritta(130,0,0,1.1,'left',[.45,.12,.08])}])
    return {"type":"panel","size":[L_,A_],"layer":40,"bindings":[{"binding_name":"#title_text"},vista(f"(not ((#title_text - '{MARCA}') = #title_text))")],"controls":c}
def libretto(m):
    """oggetto: manuale da campo con la copertina di tela"""
    MAT.setdefault('tela_l',((74,84,54),.12,.2,.1,'stoffa')); m.bb((-2.9,-4.0,-.75),(3.0,4.0,.75),'carta'); m.bb((-3.1,-4.25,-1.0),(3.2,4.25,-.72),'tela_l'); m.bb((-3.1,-4.25,.72),(3.2,4.25,1.0),'tela_l'); m.bb((-3.25,-4.25,-1.0),(-2.85,4.25,1.0),'tela_l')
    m.b((.2,1.5,-1.05),(3.6,1.5,.12),'carta',bordo=False); m.b((.2,1.7,-1.12),(2.8,.3,.05),'nero',bordo=False); m.b((.2,1.2,-1.12),(2.0,.25,.05),'nero',bordo=False); m.cil((.2,-1.4,-1.02),2.2,.14,'ottone',n=12); m.b((.2,-1.4,-1.12),(.4,1.5,.08),'nero',(0,0,0),bordo=False); m.b((.2,-1.4,-1.12),(1.5,.4,.08),'nero',bordo=False); m.bb((1.9,-4.6,-.3),(2.4,-3.6,.3),'rosso')
def scrivi_manuale(BP,RP,J,PNG,oggetto,icona,lang,ricetta_van,mod,gruppi,nomi):
    m=Modello('field_manual'); m.info['classe']='banco'; libretto(m); smussa(m); cuoci(m,12,256); mod['field_manual']=m
    PNG(f"{RP}/textures/items/arsenale/field_manual.png",icona(m,euler(0,0,-12)@euler(14,0,0)@euler(0,150,0))); lang.append(("item.arsenale.field_manual.name","Field Manual")); oggetto('field_manual',{"minecraft:max_stack_size":1,"minecraft:interact_button":"action.arsenale.leggi"},'items'); ricetta_van('field_manual',["minecraft:book","minecraft:iron_nugget"])
    # caselle di carta, nello stile del libro
    def carta(n,bordo,fondo): a=np.zeros((8,8,4),np.uint8); a[:]=(*bordo,255); a[1:7,1:7]=(*fondo,255); a[1,1:7,:3]=np.clip(np.array(fondo)-14,0,255); a[1:7,1,:3]=np.clip(np.array(fondo)-14,0,255); [a.__setitem__((y,x),0) for y in(0,7) for x in(0,7)]; PNG(f"{RP}/textures/ui/ucge/{n}.png",a); J(f"{RP}/textures/ui/ucge/{n}.json",{"nineslice_size":2,"base_size":[8,8]})
    carta('carta',(176,152,112),(232,217,184)); carta('carta_sopra',(150,96,44),(246,233,200)); carta('carta_scelta',(172,58,30),(247,226,170))
    a=np.zeros((32,32,4),np.uint8); yy,xx=np.mgrid[0:32,0:32]; d=np.minimum(np.minimum(xx,31-xx),np.minimum(yy,31-yy)); ang=np.minimum(xx,31-xx)+np.minimum(yy,31-yy); rn=np.random.default_rng(5).integers(-5,6,(32,32,1))
    a[...,:3]=np.where((d<1)[...,None],(30,17,8),np.where((d<2)[...,None],(128,78,46),np.where((d<8)[...,None],(104,62,36),(92,54,31)))).clip(0,255); a[...,:3]=(a[...,:3].astype(int)+rn).clip(0,255); a[...,3]=255; a[((d==4)&((xx+yy)%4<2)&(ang>9))]=(176,132,84,255); a[ang<3]=0; a[(ang>=3)&(ang<5)]=(30,17,8,255); PNG(f"{RP}/textures/ui/ucge/copertina.png",a); J(f"{RP}/textures/ui/ucge/copertina.json",{"nineslice_size":10,"base_size":[32,32]})
    a=np.zeros((11,11,4),np.uint8)
    for y in(1,5,9): a[y,0:2]=(150,52,28,255); a[y,3:11]=(82,56,32,255)
    PNG(f"{RP}/textures/ui/ucge/indice.png",a)
    # stemma dell'indice: due fucili incrociati a inchiostro
    A=[]
    for i,s in(('lupo',1),('orso',-1)):
        f=figura(mod[i],256,128); al=(f[...,3]==255).astype(np.uint8)*255; y,x=np.where(al); al=al[y.min():y.max()+1,x.min():x.max()+1]; g=f[y.min():y.max()+1,x.min():x.max()+1,:3].mean(2); h,w=al.shape; q=np.zeros((160,448,2),np.float32); oy,ox=80-h//2,224-w//2; q[oy:oy+h,ox:ox+w,0]=al; q[oy:oy+h,ox:ox+w,1]=g; q=q[:,::s] if s<0 else q
        M=cv2.getRotationMatrix2D((224,80),27*s,.86); A.append(cv2.warpAffine(np.ascontiguousarray(q),M,(448,160),flags=cv2.INTER_AREA))
    o=np.zeros((160,448,4),np.uint8)
    for q in A: k=q[...,0]>110; l=np.clip(q[...,1]/140,0,1)[...,None]; o[k]=np.dstack([np.array([58,40,24])*(1-l)+np.array([150,118,78])*l,np.full(k.shape,255)])[k]
    PNG(f"{RP}/textures/ui/ucge/stemma.png",cv2.resize(o,(224,80),interpolation=cv2.INTER_NEAREST))
    p=f"{RP}/ui/server_form.json"; u=json.load(open(p)); u['ucge_manual']=libro(); u['ucge_benches']['controls'].append({"manual@server_form.ucge_manual":{}}); J(p,u)
    C=capitoli(gruppi,nomi,None); assert len(C)<=12 and all(len(e.get('list',[0,[]])[1])<=8 and len(e['name'])<=30 for c in C for e in c['entries']),[(e['name']) for c in C for e in c['entries'] if len(e['name'])>30 or len(e.get('list',[0,[]])[1])>8]
    riga=lambda o:json.dumps(o,ensure_ascii=False); open(BP+'/scripts/pages.js','w').write("// Pages of the Field Manual. list and more = [title, [name, amount, icon]]\nexport const CHAPTERS = [\n"+"".join(f"  {{ name: {riga(c['name'])}, icon: {riga(c['icon'])}, entries: [\n"+"".join(f"    {riga(e)},\n" for e in c['entries'])+"  ] },\n" for c in C)+"];\n"); return C
