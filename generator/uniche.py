"""Varianti uniche: un'arma di base trasformata da un Modulo Unico al banco dei modificatori. Ha modello, colori, suono, valori e un dono suoi; non si personalizza.
Oggetto dell'arma: arsenale:<base>_u<numero>; modulo: arsenale:<modulo>. Restano dell'arma di base: animazioni, munizioni, maestria.
Il modello deve tenere mani, linea di mira (info['mira']), bocca e ossa mobili dove le ha la base, cosi' valgono le sue animazioni.
Anteprima: python3 uniche.py uscita.png"""
import json; from uniche_arte import *; from lib import MOTIVO, SETA; from dati import ARMI_MISCHIA
# numero: arma di base, disegno, incisioni, valori (moltiplicatori come nei modificatori, piu' i doni), modulo (oggetto, nome, costo), testi
UNICHE={1:{'base':'lupo','nome':"Opus",'crea':opus,'hud':901,'motivo':({'u_avorio'},kintsugi),'marchi':{'west':['OPUS'],'east':['No. 001']},'corti':{'west':'OPUS','east':'No. 001'},
  'valori':{'damage':1.1,'spread':.7,'aimSpread':.55,'hipSpread':.8,'recoil':.6,'range':1.2,'magazine':4/3,'fov':-6,'aimDot':14,'sound':'opus','streak':{'step':.05,'max':8,'seconds':3},'refund':.5},
  'modulo':'um_opus','modulo_nome':"Opus Unique Module",'costo':{'gold':8,'titanium_ingot':2,'circuit_board':4,'optic_tube':1,'quartz':8,'diamond':2},
  'testo':"Turns an Arden CR-556 into the Opus.",'corto':"Hits in a row hurt more, misses can come back.",'righe':["Iteration: +5% damage per hit in a row, up to +40%","Half of the missed rounds come back"],'dono':"Iteration: every hit in a row on the same target does 5% more damage, up to 40%. Half of the missed rounds go back into the magazine.",
  'dettagli':"40 rounds, lighter recoil, tighter shots and more range than the CR-556. Its own sight, brake and grip are already on.",
  'segno':s_opus,'piastra':('u_ardesia','u_avorio','u_oro','u_terra'),
  'storia':"A CR-556 that broke and was mended with gold. Calm, precise, and it learns from every miss."},
 2:{'base':'sceriffo','nome':"Last Word",'crea':last_word,'hud':902,'motivo':({'l_blu','l_perla'},{'l_blu':filigrana,'l_perla':perla}),'marchi':{'west':['LAST WORD'],'east':['No. 002']},'corti':{'west':'No. 002','east':'No. 002'},
  'valori':{'damage':1.15,'spread':.65,'aimSpread':.7,'recoil':.8,'range':1.2,'reload':.8,'aimDot':13,'sound':'last_word','lastRound':3},
  'modulo':'um_last_word','modulo_nome':"Last Word Unique Module",'costo':{'iron':8,'steel_ingot':4,'quartz':6,'gold':2,'redstone':8,'diamond':2},
  'testo':"Turns a Cordell Ranger .357 into the Last Word.",'corto':"The last round in the cylinder does triple damage.",'righe':["Final Say: the last round does triple damage"],'dono':"Final Say: the last round in the cylinder does three times the damage. The counter tells you when it is up.",
  'dettagli':"Heavier hits, tighter shots and a faster reload than the Ranger.",'segno':s_last,'piastra':('l_arg','l_blu','l_arg','l_rubino'),
  'storia':"Silver scrolls, mother-of-pearl, one ruby. It lets the others talk, then ends the conversation."},
 3:{'base':'aquila','nome':"Polaris",'crea':polaris,'hud':903,'motivo':({'p_notte'},aurora),'marchi':{'west':['POLARIS'],'east':['No. 003']},'corti':{'west':'No. 003','east':'No. 003'},
  'valori':{'damage':1.1,'spread':.8,'recoil':.65,'range':1.25,'reload':.85,'magazine':1.4,'view':7,'sound':'polaris','frost':{'seconds':4,'head':2.5}},
  'modulo':'um_polaris','modulo_nome':"Polaris Unique Module",'costo':{'titanium_ingot':3,'optic_tube':2,'quartz':8,'ender_pearl':2,'gold':4,'diamond':2},
  'testo':"Turns a Brenner Alpine .308 into the Polaris.",'corto':"Hits slow the target, headshots freeze it.",'righe':["Deep Freeze: hits slow the target for 4 seconds","Headshots freeze it in place"],'dono':"Deep Freeze: every hit slows the target for 4 seconds. A headshot that does not kill freezes it in place for two and a half.",
  'dettagli':"7 rounds, less recoil and more range than the Alpine, and its own reticle: the north star always shows the way.",'segno':s_polaris,'piastra':('p_ghiaccio','p_notte','p_ghiaccio','u_oro'),
  'storia':"The northern sky painted on a hunting rifle. Point it at the star, breathe out, wait."},
 4:{'base':'rinoceronte','nome':"Cinder",'crea':cinder,'hud':904,'motivo':({'c_basalto'},lava),'marchi':{'west':['CINDER'],'east':['No. 004']},'corti':{'west':'No. 004','east':'No. 004'},
  'valori':{'damage':1.1,'spread':.9,'recoil':.75,'magazine':4/3,'aimDot':14,'sound':'cinder','ember':{'seconds':5,'radius':4}},
  'modulo':'um_cinder','modulo_nome':"Cinder Unique Module",'costo':{'iron_block':1,'copper':8,'coal':16,'gunpowder':12,'steel_ingot':4,'diamond':2},
  'testo':"Turns a Harlan PG-12 into the Cinder.",'corto':"Sets targets on fire. The fallen spread the flames.",'righe':["Embers: pellets set targets on fire","Enemies that fall spread the flames"],'dono':"Embers: its pellets set the target on fire. An enemy that falls to it bursts into flames and lights up everyone within 4 blocks.",
  'dettagli':"8 shells and less kick than the PG-12.",'segno':s_cinder,'piastra':('c_ferro','c_basalto','c_rame','c_brace_s'),
  'storia':"Basalt that never cooled down. Keep your gloves on, and other people at a distance."},
 5:{'base':'katana','nome':"Hanami",'crea':hanami,'hud':905,'motivo':({'h_lama'},petali),'seta':(240,164,186),'marchi':{},'corti':{},
  'valori':{'damage':1.2,'cooldown':.85,'durability':1.5,'bloom':{'heal':3}},
  'modulo':'um_hanami','modulo_nome':"Hanami Unique Module",'costo':{'steel_ingot':6,'string':8,'gold':4,'red_dye':4,'quartz':4,'diamond':2},
  'testo':"Turns a Tamahagane Katana into the Hanami.",'corto':"A kill heals you and recharges the dash.",'righe':["Petal Storm: a kill gives back 1.5 hearts","and recharges the dash at once"],'dono':"Petal Storm: every kill gives back a heart and a half and recharges the dash at once. One enemy to the next, like petals in the wind.",
  'dettagli':"Sharper and tougher than the katana, with a shorter wait for the dash.",'segno':s_hanami,'piastra':('h_oro','h_lama','h_oro','h_seta'),
  'storia':"Named after the days when the cherry trees bloom. They never last long. Neither do the enemies."},
 6:{'base':'orso','nome':"Fiend",'crea':fiend,'hud':906,'motivo':({'f_pietra','f_cappa','f_fuoco','f_braccia'},{'f_pietra':pietra,'f_cappa':cappa,'f_fuoco':fuoco_piedi,'f_braccia':braccia_f}),'marchi':{'west':['FIEND'],'east':['BLACKSTRAT67']},'corti':{'west':'FIEND','east':'No. 67'},
  'valori':{'damage':1.1,'spread':.75,'recoil':.7,'magazine':4/3,'reload':.9,'aimDot':14,'sound':'fiend','core':{'hits':12,'seconds':5,'radius':3}},
  'modulo':'um_fiend','modulo_nome':"Fiend Unique Module",'costo':{'coal':16,'gunpowder':16,'titanium_ingot':2,'steel_ingot':4,'redstone_block':1,'diamond':2},
  'testo':"Turns a Volkov VK-62 into the Fiend.",'corto':"12 hits fill the core: then every shot erupts.",'righe':["Meltdown: 12 hits fill the core. Then, for 5 seconds,","shots burn everything around and use no ammo"],'dono':"Meltdown: every hit warms the core. After 12 it melts: for 5 seconds your shots burn whoever stands near the target and use no ammo.",
  'dettagli':"40 rounds, harder hits and much less kick than the VK-62.",'segno':s_fiend,'piastra':('f_scuro','f_pietra','f_viola','f_arancio'),
  'storia':"Stone skin, a hood of embers, a furnace for a heart. It belongs to the one who dreamed up all of this."},
 7:{'base':'vespa','nome':"Stormglass",'crea':stormglass,'hud':907,'motivo':({'t_vetro'},temporale),'marchi':{'west':['STORMGLASS'],'east':['No. 007']},'corti':{'west':'No. 007','east':'No. 007'},
  'valori':{'damage':1.1,'spread':.8,'recoil':.7,'range':1.2,'magazine':1.25,'aimDot':14,'sound':'stormglass','storm':{'every':5,'jumps':3,'reach':6,'share':2}},
  'modulo':'um_stormglass','modulo_nome':"Stormglass Unique Module",'costo':{'copper':12,'glass':6,'circuit_board':3,'gold':4,'redstone':12,'diamond':2},
  'testo':"Turns a Varga PDW-9 into the Stormglass.",'corto':"Every fifth hit throws lightning at three enemies nearby.",'righe':["Chain Lightning: every fifth hit jumps","to three enemies within 6 blocks"],'dono':"Chain Lightning: every fifth hit throws a bolt that jumps to three enemies within 6 blocks. Best served to a crowd.",
  'dettagli':"40 rounds, less recoil and more range than the PDW-9.",'segno':s_storm,'piastra':('t_ott','t_blu','t_ott','t_lampo'),
  'storia':"Somebody bottled a thunderstorm and put a trigger on it. Do not shake."},
 8:{'base':'rg1','nome':"Event Horizon",'crea':event_horizon,'hud':908,'motivo':({'e_vuoto'},spazio),'marchi':{'west':['EVENT HORIZON'],'east':['No. 008']},'corti':{'west':'No. 008','east':'No. 008'},
  'valori':{'damage':1.1,'recoil':.7,'reload':.85,'magazine':1.5,'collapse':{'radius':8,'damage':14}},
  'modulo':'um_event_horizon','modulo_nome':"Event Horizon Unique Module",'costo':{'titanium_ingot':4,'circuit_board':4,'obsidian':4,'ender_pearl':4,'gold':4,'diamond':3},
  'testo':"Turns a Norden RG-1 Railgun into the Event Horizon.",'corto':"Whoever falls to it collapses and drags the others in.",'righe':["Collapse: a kill pulls every enemy within","8 blocks to that spot and crushes them"],'dono':"Collapse: an enemy that falls to it becomes a black hole for a moment. Everyone within 8 blocks is pulled in and crushed.",
  'dettagli':"6 charges, a quicker reload and less kick than the RG-1.",'segno':s_event,'piastra':('e_nero','e_vuoto','e_grigio','e_disco'),
  'storia':"There is a very small black hole in the barrel. The manual says it is safe. The manual was pulled in."},
 9:{'base':'bufalo','nome':"Leviathan",'crea':leviathan,'hud':909,'motivo':({'v_scaglia'},scaglie),'marchi':{'west':['LEVIATHAN'],'east':['No. 009']},'corti':{'west':'No. 009','east':'No. 009'},
  'valori':{'damage':1.1,'spread':.85,'recoil':.7,'range':1.25,'magazine':1.25,'aimDot':14,'sound':'leviathan','undertow':{'force':.9,'shells':2}},
  'modulo':'um_leviathan','modulo_nome':"Leviathan Unique Module",'costo':{'prismarine_shard':12,'steel_ingot':4,'polymer':4,'quartz':4,'slime':4,'diamond':2},
  'testo':"Turns a Varga XS-12 into the Leviathan.",'corto':"Hits drag the target to you, kills give shells back.",'righe':["Undertow: hits drag the target to you","A kill puts 2 shells back in the shell"],'dono':"Undertow: whoever is hit gets dragged towards you. Every kill puts two shells back into the magazine.",
  'dettagli':"15 shells, tighter pattern and less kick than the XS-12.",'segno':s_leviathan,'piastra':('v_mare','v_scaglia','v_osso','v_luce'),
  'storia':"It came up with the nets one night, already loaded. The magazine is a nautilus. Nobody has asked it to leave."},
 10:{'base':'falce','nome':"Eclipse",'crea':eclipse,'hud':910,'motivo':({'n_lama'},eclissi),'seta':(236,186,84),'marchi':{},'corti':{},
  'valori':{'damage':1.15,'cooldown':.8,'durability':1.5,'reap':{'step':.15,'max':4,'seconds':12}},
  'modulo':'um_eclipse','modulo_nome':"Eclipse Unique Module",'costo':{'obsidian':6,'gold':8,'steel_ingot':4,'ender_pearl':2,'quartz':4,'diamond':3},
  'testo':"Turns a Reaper War Scythe into the Eclipse.",'corto':"Every kill makes the next blows stronger.",'righe':["Totality: each kill gives +15% damage","up to +60%, for 12 seconds"],'dono':"Totality: every kill gives 15% more damage, up to 60%. Twelve seconds without a kill and the light comes back.",
  'dettagli':"Sharper and tougher than the war scythe, with a shorter wait for the special move.",'segno':s_eclipse,'piastra':('n_oro','n_lama','n_oro','n_viola'),
  'storia':"The moon stands in front of the sun, and somebody made a handle for it. It gets darker with every swing."}}
_U={}
import contextlib
@contextlib.contextmanager
def colori_di(u,piano=False):
    """motivi e colore dei rombi della seta validi solo mentre si dipinge; con due motivi decide il materiale"""
    v,s=MOTIVO[0],SETA[0]; I,f=u['motivo']; F=f if isinstance(f,dict) else {k:f for k in I}; gira=lambda g:(lambda P:g(P[:,[2,1,0]]))   # sul modulo il disegno sta nel piano x-y
    MOTIVO[0]=(I,{k:gira(g) for k,g in F.items()} if piano else F); SETA[0]=u.get('seta',s)
    try: yield
    finally: MOTIVO[0]=v; SETA[0]=s
def modello_unica(n):
    if n in _U: return _U[n]
    u=UNICHE[n]; m=Modello(f"{u['base']}_u{n}"); b=ARMI[u['base']](); m.info.update(id=u['base'],classe=b.info['classe'],corsa=0); u['crea'](m)
    for k in('mira','bocca','corsa','zoom','pompa','girevole','punta','presa'): assert np.allclose(m.info.get(k,0),b.info.get(k,0)),(u['nome'],k,m.info.get(k),b.info.get(k))
    for k in b.pivot: assert k in('punto','ott0') or np.allclose(m.pivot[k],b.pivot[k]),(u['nome'],k)
    assert {q.bone for q in b.cubi}-{q.bone for q in m.cubi}<={'punto','ott0','imp0'},u['nome']
    m.cubi=[q for q in m.cubi if not q.bone.startswith('mano')]; smussa(m); m.info['marchi']=u['marchi']; m.info['marchi_corti']=u['corti']
    with colori_di(u): cuoci(m,20,512)
    _U[n]=m; return m
def statistiche_u(n):
    if UNICHE[n]['base'] in ARMI_MISCHIA: d=ARMI_MISCHIA[UNICHE[n]['base']]; v=UNICHE[n]['valori']; return [["Damage",round(min(1,d[1]*v['damage']/14),2)],["Durability",round(min(1,d[2]*v['durability']/1200),2)],["Recharge",round(max(.08,1-d[4]*v['cooldown']/9),2)]]
    d=ARMI_FUOCO[UNICHE[n]['base']]; v=UNICHE[n]['valori']; f=lambda x:round(max(.05,min(1,x)),2); return [["Damage",f((d[2]*v['damage']*d[10]/44)**.5)],["Fire rate",f((1/d[3])**.5)],["Range",f(d[8]*v.get('range',1)/220)],["Control",f(1-d[13]*v.get('recoil',1)/5)]]
def config_uniche(): return {n:{"name":u['nome'],"weapon":u['base'],"hud":u['hud'],"module":u['modulo'],"moduleName":u['modulo_nome'],"short":u['corto'],"lore":u['righe'],"stats":u['valori']} for n,u in UNICHE.items()}
def scrivi_uniche(BP,RP,J,PNG,oggetto,icona,lang,item_tex,modelli,aggancio,RG):
    """arma: attachable e oggetto della base con modello e texture propri; modulo: oggetto semplice"""
    armi=[]; moduli=[]
    for n,u in UNICHE.items():
        i=u['base']; v=f"{i}_u{n}"; m=modello_unica(n); modelli[v]=m; armi.append(v); J(f"{RP}/models/entity/arsenale/{v}.geo.json",esporta_geo(m,f"geometry.arsenale.{v}",aggancio(i))); PNG(f"{RP}/textures/entity/arsenale/{v}.png",m.tex); PNG(f"{RP}/textures/items/arsenale/{v}.png",icona(m,RG[m.info['classe']]))
        a=json.load(open(f"{RP}/attachables/armi/{i}.json")); d=a['minecraft:attachable']['description']; d['identifier']='arsenale:'+v; d['textures']['default']=f"textures/entity/arsenale/{v}"; d['geometry']['default']=f"geometry.arsenale.{v}"; J(f"{RP}/attachables/armi/{v}.json",a)
        t=json.load(open(f"{BP}/items/{i}.json"))['minecraft:item']; t['description']['identifier']='arsenale:'+v; c=t['components']; b_=u['valori']
        if 'minecraft:damage' in c: c['minecraft:damage']=round(c['minecraft:damage']*b_['damage']); c['minecraft:durability']['max_durability']=round(c['minecraft:durability']['max_durability']*b_['durability'])
        c['minecraft:icon']={"textures":{"default":f"arsenale_{v}"}}; c['minecraft:display_name']={"value":f"item.arsenale.{v}.name"}; J(f"{BP}/items/{v}.json",{"format_version":"1.21.100","minecraft:item":t})
        item_tex[f"arsenale_{v}"]={"textures":f"textures/items/arsenale/{v}"}; lang.append((f"item.arsenale.{v}.name","§6"+u['nome'])); q=modulo(n); modelli[u['modulo']]=q; moduli.append(u['modulo']); PNG(f"{RP}/textures/items/arsenale/{u['modulo']}.png",icona(q,euler(0,0,-8)@euler(14,0,0)@euler(0,152,0))); oggetto(u['modulo'],{"minecraft:max_stack_size":1}); lang.append((f"item.arsenale.{u['modulo']}.name","§6"+u['modulo_nome']))
    return armi+moduli
def modulo(n):
    """l'oggetto da montare al banco: la piastra di ceramica con il suo schermo, dentro una cornice di metallo"""
    cor,pia,det,acc=UNICHE[n]['piastra']; m=Modello(UNICHE[n]['modulo']); m.info['classe']='parte'; m.bb((-3.6,-2.3,-.5),(3.6,2.3,.3),cor); m.bb((-3.3,-2.0,-.8),(3.3,2.0,-.45),pia); m.bb((-2.5,-.2,-.9),(2.5,1.4,-.78),'u_schermo',bordo=False)
    UNICHE[n]['segno'](m); m.cil((-2.3,-1.2,-.8),.9,.2,det,n=12); m.b((.9,-1.2,-.85),(3.4,.5,.12),acc); [m.cil((sx*3.0,sy*1.7,-.8),.42,.2,det,n=8) for sx in(1,-1) for sy in(1,-1)]; [m.b((-2.4+i*.8,-2.5,-.1),(.45,.6,.4),det) for i in range(7)]
    smussa(m)
    with colori_di(UNICHE[n],True): cuoci(m,16,256)
    return m
if __name__=='__main__':
    import sys; from vedi_skin import scena; import vedi_braccia as VB; from fendenti import base_mischia; nas=('fiamma','ottica','mano_d','mano_s'); T=[]
    for n in ([int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else UNICHE):
        m=modello_unica(n); mis=m.info['classe']=='mischia'; W,H=1100,330; V=[euler(0,0,-90)@euler(0,g,0) for g in(70,-70)] if mis else [euler(10,0,0)@euler(0,112,0),euler(8,0,0)@euler(0,-68,0)]; r=[scena(m,[],nas,W=W//2,H=H,R=R) for R in V]
        P=pose(m); VB.W,VB.H=640,295
        if mis: G0,Fd,Fs,_=base_mischia(m,P)
        else: G0,Fd,Fs,_=VB.posa_base(m,P)
        q=[VB.scena(m,G0,Fd,Fs,lab='')]
        if 'mira' in P and not m.info.get('zoom') and not mis: G=VB.G_cam(P['mira']); q.append(VB.scena(m,G,*VB.stato(m,G),lab=''))
        mm=modulo(n); t=Tela(300,H,3); t.disegna(mm,M4(euler(0,0,-8)@euler(14,0,0)@euler(0,152,0)),orto=30); r.append(t.fine((104,112,122))[...,::-1]); q=[cv2.resize(x,(round(640*H/295),H),interpolation=cv2.INTER_AREA) for x in q[:1]]; riga=np.hstack(r+q); T.append(riga); print(UNICHE[n]['nome'],len(m.cubi),m.W,round(m.dens,1))
    cv2.imwrite(sys.argv[1],np.vstack(T))
