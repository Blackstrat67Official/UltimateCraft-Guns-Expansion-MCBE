import json,os,glob,re,sys
from braccia import *
O=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'build');BP=O+'/UltimateCraft_Guns_BP';RP=O+'/UltimateCraft_Guns_RP'; err=[]
J=lambda p:json.load(open(p)); tutti=[p for p in glob.glob(BP+'/**/*.json',recursive=True)+glob.glob(RP+'/**/*.json',recursive=True)]; [J(p) for p in tutti]; print(len(tutti),'json ok')
# schemi ufficiali
import jsonschema; from referencing import Registry,Resource; from referencing.jsonschema import DRAFT7
S=os.environ.get('SAMPLES','/home/claude/ref/bs')+'/metadata/json_schemas'
def ret(uri):
    p=uri.replace('file://','') ; return Resource.from_contents(J(p),default_specification=DRAFT7)
def val(schema,obj,lab):
    s=J(schema); s['$id']='file://'+schema
    try:
        for e in jsonschema.Draft7Validator(s,registry=Registry(retrieve=lambda u:Resource.from_contents({**J(u.replace('file://','').replace('%20',' ')),'$id':u},default_specification=DRAFT7))).iter_errors(obj): err.append((lab,'/'.join(map(str,e.path)),e.message[:160]))
    except Exception as x: err.append((lab,'SCHEMA',repr(x)[:200]))
for p in glob.glob(BP+'/items/*.json'): val(S+'/server/item/1.20.50/Component.json',J(p)['minecraft:item']['components'],os.path.basename(p))
val(S+'/server/crafting_catalog/1.21.60/Crafting Catalog Document.json',J(BP+'/item_catalog/crafting_item_catalog.json')['minecraft:crafting_items_catalog'],'catalogo')
for p in glob.glob(RP+'/particles/*.json'): val(S+'/client/particles/1.21.10/particle_effect component.json',J(p)['particle_effect']['components'],os.path.basename(p))
# riferimenti
ids={J(p)['minecraft:item']['description']['identifier'] for p in glob.glob(BP+'/items/*.json')}
varianti={J(p)['minecraft:item']['description']['identifier'] for p in glob.glob(BP+'/items/varianti/*.json')}
cat=[i for c in J(BP+'/item_catalog/crafting_item_catalog.json')['minecraft:crafting_items_catalog']['categories'] for g in c['groups'] for i in g['items']]
blocchi={J(p)['minecraft:block']['description']['identifier'] for p in glob.glob(BP+'/blocks/*.json')}
blocchi-={'arsenale:plastic_charge'}   # si piazza con l'oggetto, non sta nel catalogo
if set(cat)!=ids|blocchi or len(cat)!=len(set(cat)): err.append(('catalogo',set(cat)^ids^blocchi))
van=set()
for p in glob.glob(os.environ.get('SAMPLES','/home/claude/ref/bs')+'/behavior_pack/recipes/*.json'):
    van|=set(re.findall(r'"(minecraft:[a-z_0-9]+)"',open(p).read()))
for p in glob.glob(BP+'/recipes/*.json'):
    r=J(p)
    if 'minecraft:recipe_furnace' in r:
        r=r['minecraft:recipe_furnace']; [err.append((p,x)) for x in(r['input'],r['output']) if x not in ids]; continue
    r=r.get('minecraft:recipe_shapeless') or r['minecraft:recipe_shaped']
    for i in r.get('ingredients') or r['key'].values():
        if 'tag' in i and i['tag'] not in('minecraft:planks','minecraft:wool','minecraft:coals'): err.append((p,i))
        if 'item' in i and i['item'] not in ids and i['item'] not in van: err.append((p,i))
    for x in r['result'] if isinstance(r['result'],list) else [r['result']]:
        if x['item'] not in ids|blocchi: err.append((p,'risultato'))
tx=J(RP+'/textures/item_texture.json')['texture_data']; lang=open(RP+'/texts/it_IT.lang').read()
for i in ids:
    n=i.split(':')[1]
    if not os.path.exists(f"{RP}/{tx['arsenale_'+n]['textures']}.png"): err.append(('icona',i))
    if f"item.arsenale.{n}.name=" not in lang: err.append(('lang',i))
geo={g['description']['identifier']:g for p in glob.glob(RP+'/models/**/*.json',recursive=True) for g in J(p)['minecraft:geometry']}
ani={k:v for p in glob.glob(RP+'/animations/**/*.json',recursive=True) for k,v in J(p)['animations'].items()}
print('animazioni vuote (il gioco scarta tutto il file)',[k for k,v in ani.items() if not v.get('bones')])
con=J(RP+'/animation_controllers/arsenale.animation_controllers.json')['animation_controllers']; rc=J(RP+'/render_controllers/arsenale.render_controllers.json')['render_controllers']
for p in glob.glob(RP+'/attachables/**/*.json',recursive=True):
    d=J(p)['minecraft:attachable']['description']; g=geo[d['geometry']['default']]; b={x['name'] for q in d['geometry'].values() for x in geo[q]['bones']}
    err+=[(p,'tex',t) for t in d['textures'].values() if t.startswith('textures/entity') and not os.path.exists(f'{RP}/{t}.png')]
    if d['identifier'] not in ids|varianti: err.append((p,'id'))
    if not os.path.exists(f"{RP}/{d['textures']['default']}.png"): err.append((p,'tex'))
    for k,a in d.get('animations',{}).items():
        if a.startswith('controller'):
            for s in con[a]['states'].values():
                for x in s.get('animations',[]):
                    x=next(iter(x)) if isinstance(x,dict) else x
                    if x not in d['animations']: err.append((p,a,x))
        else:
            if not set(ani[a]['bones'])<=b|{'ottica','fodero'}: err.append((p,a,set(ani[a]['bones'])-b))
sd=J(RP+'/sounds/sound_definitions.json')['sound_definitions']; js=open(BP+'/scripts/main.js').read()+open(BP+'/scripts/gear.js').read()
from dati import *
part={J(p)['particle_effect']['description']['identifier'] for p in glob.glob(RP+'/particles/*.json')}; print('particelle mancanti',{'arsenale:'+x for x in re.findall(r'particle\([^"]*"([a-z]+)"',js)}-part)
# andata e ritorno della geometria: file -> mondo
mx=0
for id in ARMI:
    m=arma_modello(id); cuoci(m,20,512); cubi=[c for b in geo[f'geometry.arsenale.{id}']['bones'] for c in b.get('cubes',[])]; bn=[b['name'] for b in geo[f'geometry.arsenale.{id}']['bones'] for c in b.get('cubes',[])]
    orig=[q for n in dict.fromkeys(bn) for q in m.cubi if q.bone==n]; assert len(orig)==len(cubi)
    for q,c in zip(orig,cubi):
        o,s=np.array(c['origin']),np.array(c['size']); ce=o+s/2; ce=np.array([-ce[0],ce[1]-24,ce[2]]); R=np.eye(3)
        if 'rotation' in c: r=c['rotation']; R=euler(-r[0],-r[1],r[2]); pv=np.array(c['pivot'])*[-1,1,1]-[0,24,0]; ce=R@(ce-pv)+pv
        for k in((1,1,1),(-1,1,1),(1,-1,1),(1,1,-1)): mx=max(mx,np.abs(R@(np.array(k)*s/2)+ce-(q.R@(np.array(k)*q.s/2)+q.c)).max())
        for f,uv in c['uv'].items():
            if uv['uv'][0]<0 or max(uv['uv'])>m.W: err.append((id,'uv'))
print('errore massimo geometria',round(mx,4)); print('cubi',min(len(ARMI[i]().cubi) for i in ARMI),max(len(ARMI[i]().cubi) for i in ARMI))
print(len(ids),'oggetti,',len(geo),'modelli,',len(ani),'animazioni; problemi:',len(err)); [print(e) for e in err[:25]]

# nessun numero singolo nei fotogrammi chiave, animazioni del giocatore citate dallo script presenti, icone del riquadro presenti
for k,a in ani.items():
    for b,ch in a['bones'].items():
        for c,x in ch.items():
            if isinstance(x,dict) and any(not isinstance(y,list) for y in x.values()): print('fotogramma non terna',k,b,c)
            if not isinstance(x,(dict,list)): print('canale singolo',k,b,c)
for id in ARMI:
    vuole=['presa']+(['sparo','ricarica'] if id in ARMI_FUOCO else ['taglio'] if id=='motosega' else ['mossa','colpo1','colpo2','colpo3'])+(['mira','mira_via'] if id in ARMI_FUOCO and not ARMI[id]().info.get('zoom') else [])
    for x in vuole:
        if f'animation.arsenale.g.{id}.{x}' not in ani: print('manca',id,x)
from hud import hud_id
from rivestimenti import RIVESTIMENTI
print('icone riquadro',all(os.path.exists(f"{RP}/textures/ui/arsenale/{hud_id(i,r)}.png") for i in ARMI for r in(0,*RIVESTIMENTI)))
from hud import MIRINI
uh=open(RP+'/ui/hud_screen.json').read(); [print('figura del riquadro mancante',t) for t in set(re.findall(r'"(textures/ui/arsenale/[^"]+)"',uh)) if not os.path.exists(f'{RP}/{t}.png')]
cg=open(BP+'/scripts/config.js').read(); print('puntatori usati',sorted({int(x) for x in re.findall(r'"crosshair": (\d+)',cg)}),'mira libera',re.findall(r'  (\w+): \{[^\n]*"openAim": true',cg))
# suoni: file presenti e nessun nome inesistente negli script
sd=J(RP+'/sounds/sound_definitions.json')['sound_definitions']; fs=[x['name'] for v in sd.values() for x in v['sounds']]
print('suoni',len(sd),'eventi',len(fs),'file; file senza evento',len(glob.glob(RP+'/sounds/arsenale/*.ogg'))-len(set(fs))); [print('file mancante',x) for x in fs if not os.path.exists(f'{RP}/{x}.ogg')]
sc=''.join(open(p).read() for p in glob.glob(BP+'/scripts/*.js')); cf=open(BP+'/scripts/config.js').read(); vuole={x for x in re.findall(r'(?:sound\(\w+\.?\w*, |game\.playSound\(p, "arsenale\.)"?(gran_\w+)"',sc)}|{x for x in re.findall(r'"arsenale\.(\w+)"',sc)}|set(re.findall(r'"(segno_\w+)"',sc))|{x for x in re.findall(r'\[[\d.]+, "(\w+)"\]',cf)}|set(re.findall(r'"action": "(\w+)"',cf))
vuole|=set(re.findall(r'sound\([\w.]+, "(\w+)"',open(BP+'/scripts/supply.js').read()))
vuole|={'sparo_'+x for x in re.findall(r'"stats": \{[^\n]*?"sound": "(\w+)"',cf)}
for g_ in re.findall(r'"sound": "(\w+)", "tail": "(\w+)", "quiet": "(\w+)"',cf): vuole|={'sparo_'+g_[0],'sparo_sil_'+g_[2]}|{f'coda_{a_}_{t_}' for a_ in('aperto','stanza','grotta') for t_ in(g_[1],'silenziata')}|({'lontano_'+g_[1]} if g_[1]!='silenziata' else set())
[print('suono inesistente',x) for x in sorted(vuole) if 'arsenale.'+x not in sd]; print('suoni mai usati',sorted(k[9:] for k in sd if k[9:] not in vuole))
# libro: posti uguali fra script e finestra, figure presenti; granate: entita', modelli, icone del riquadro
import manuale as LIB; from hud import hud_granata; from granate import GRANATE
pl=dict((a,int(b)) for a,b in re.findall(r'(\w+): (\d+)',re.search(r'PLACE = \{([^}]*)\}',open(BP+'/scripts/manual.js').read())[1])); print('libro: posti uguali',pl==LIB.P)
pg=open(BP+'/scripts/pages.js').read(); [print('figura del libro mancante',t) for t in set(re.findall(r'"(textures/[^"]+)"',pg)) if ('arsenale' in t or 'ucge' in t) and not os.path.exists(f'{RP}/{t}.png')]
for k in [x for x in GRANATE if GRANATE[x][4]['kind']!='charge']:
    for q in(f'{BP}/entities/{k}_lanciata.json',f'{RP}/entity/{k}_lanciata.entity.json',f'{RP}/textures/ui/arsenale/{hud_granata(k)}.png',f'{RP}/textures/entity/arsenale/{k}.png',f'{RP}/attachables/armi/{k}.json'):
        if not os.path.exists(q): print('granata: manca',q)
    if f'geometry.arsenale.{k}_lanciata' not in geo: print('granata: modello in volo mancante',k)
from mediche import MEDICHE; from hud import hud_medica
for k in MEDICHE:
    for q in(f'{RP}/textures/ui/arsenale/{hud_medica(k)}.png',f'{RP}/textures/entity/arsenale/{k}.png',f'{RP}/attachables/armi/{k}.json'):
        if not os.path.exists(q): print('oggetto curativo: manca',q)
    if f'animation.arsenale.g.{k}.uso' not in ani: print('manca',k,'uso')
from hud import hud_detonatore
for q in(f'{RP}/textures/ui/arsenale/{hud_detonatore()}.png',f'{RP}/textures/entity/arsenale/charge.png',f'{BP}/entities/charge.json',f'{RP}/entity/charge.entity.json',f'{RP}/models/entity/arsenale/charge.geo.json'):
    if not os.path.exists(q): print('carica: manca',q)
for k in [*ARMI,*MEDICHE,'granata','gr_sticky','detonator']: [print('manca',k,x) for x in('corsa_su','corsa','corsa_via') if f'animation.arsenale.g.{k}.{x}' not in ani]
# rivestimenti: icone, nomi, figure del banco
from modificatori import adatti
it=J(RP+'/textures/item_texture.json')['texture_data']
for r in RIVESTIMENTI:
    for i in ARMI:
        for n in [f'{i}_s{r}']+([f'{i}_mod_s{r}'] if i in ARMI_FUOCO and adatti(i) else []):
            if f'arsenale_{n}' not in it or not os.path.exists(f'{RP}/textures/items/arsenale/{n}.png'): print('icona mancante',n)
        if f'item.arsenale.{i}_s{r}.name=' not in lang or not os.path.exists(f'{RP}/textures/ui/ucge/{i}_s{r}.png'): print('nome o figura mancante',i,r)

# variabili del giocatore: tutte protette con "??" (in alcune versioni del gioco non esistono), tranne v.is_first_person che fornisce il motore
for p in glob.glob(RP+'/animations/**/*.json',recursive=True)+glob.glob(RP+'/render_controllers/*.json')+glob.glob(RP+'/animation_controllers/*.json')+glob.glob(RP+'/attachables/**/*.json',recursive=True):
    for m_ in re.finditer(r'(?<![\w.])(?:v|variable)\.(\w+)(?!\w)(\s*\?\?)?',open(p).read()):
        if m_[1] not in('is_first_person','gira','fp_melee_spear_use_attachable_rotation_z') and not m_[2] and not m_[1].endswith('_layer_visible'): print('variabile non protetta',os.path.basename(p),m_[0]); break

# niente italiano nei testi visibili
IT=re.compile(r"\b(Munizioni|Canna|Fucil|Pistol[ae]|Spara|Mossa|Taglia|Ascia|Falce|Mazza|Spada|Armi|Corpo|Cartucce|Impugnatura|pesanti|calibro|versione|animazioni|Modelli)",re.I)
for f in glob.glob(BP+'/**/*.lang',recursive=True)+glob.glob(RP+'/**/*.lang',recursive=True)+[BP+'/scripts/config.js']:
    for r_ in open(f):
        t_=r_.split('=',1)[-1] if f.endswith('.lang') else r_
        t_=re.sub(r"^\s*\w+: |//.*|arsenale\S*|\"(sound|action|tail|quiet)\": \"[^\"]*\"|\"reloadSounds\": \[\[.*?\]\]","",t_)
        if IT.search(t_): print('testo italiano',os.path.basename(f),r_.strip()[:90])

# banchi: blocchi, caselle e ricette
from finestra import SEGNO
from banchi_ui import MODI
js=open(BP+'/scripts/benches.js').read(); slot=dict((a,int(b)) for a,b in re.findall(r'(\w+): (\d+)',re.search(r'SLOT = \{([^}]*)\}',js)[1])); ordine=['weapon','optic','muzzle','rail','magazine','coating','module']
if [slot[k] for k in ordine]!=list(range(7)) or [m_[0] for m_ in MODI]!=list(range(1,7)) or J(BP+'/blocks/mod_bench.json')['minecraft:block']['components']['minecraft:block_entity']['container']['slot_count']!=slot['total']: print('CASELLE DIVERSE fra script, finestra e blocco',slot)
def giro(o):
    if isinstance(o,dict): [giro(x) for x in o.values()]
    elif isinstance(o,list): [giro(x) for x in o]
    elif isinstance(o,str) and o.startswith('textures/ui/ucge/') and not os.path.exists(f'{RP}/{o}.png'): print('texture finestra mancante',o)
[giro(J(f)) for f in glob.glob(RP+'/ui/*.json')]
ric=''.join(open(f).read() for f in glob.glob(BP+'/recipes/*.json')); firme={}
for f in glob.glob(BP+'/recipes/*.json'):
    for t_,r in J(f).items():
        if t_ not in('minecraft:recipe_shaped','minecraft:recipe_shapeless'): continue
        L_=[json.dumps(r['key'][c]) for x in r['pattern'] for c in x if c!=' '] if 'pattern' in r else [json.dumps({k:v for k,v in x.items() if k!='count'}) for x in r['ingredients']]
        if len(L_)>9: print('ricetta troppo grande',f)
        for g in r['tags']:
            q=(g,tuple(sorted(L_)))
            if q in firme: print('ricette uguali',f,firme[q])
            firme[q]=os.path.basename(f)
print('ricette',len(firme))
for i in set(re.findall(r'"(arsenale:\w+)"',ric)):
    if i not in ids|blocchi: print('oggetto ricetta inesistente',i)
for i in set(re.findall(r'"(minecraft:\w+)"',ric)):
    if i not in van: print('materiale non trovato nelle ricette vanilla',i)
ter=J(RP+'/textures/terrain_texture.json')['texture_data']
for p in glob.glob(BP+'/blocks/*.json'):
    b=J(p)['minecraft:block']; c=b['components']; k=b['description']['identifier'].split(':')[1]; g=geo[c['minecraft:geometry']]; t=ter[c['minecraft:material_instances']['*']['texture']]['textures']
    im=cv2.imread(f'{RP}/{t}.png'); P=[]
    for q in g['bones'][0]['cubes']:
        r=q.get('rotation',(0,0,0)); R=euler(-r[0],-r[1],r[2]); o=np.array(q['origin']); s_=np.array(q['size']); pv=np.array(q.get('pivot',(0,0,0)))
        for a in range(8): v=o+s_*[(a>>j)&1 for j in range(3)]; v=(v-pv)*[-1,1,1]; P.append(R@v*[-1,1,1]+pv)
    P=np.array(P); d=np.ptp(P,axis=0); print(k,'cubi',len(g['bones'][0]['cubes']),'ingombro',d.round(2),'minimi',P.min(0).round(2),'texture',im.shape[:2]); assert (d<=30).all() and im.shape[0]==g['description']['texture_width']
    if f'tile.arsenale:{k}.name=' not in lang: print('nome blocco mancante',k)

# espositore: ogni arma ha la sua entita', con modelli e texture che esistono
_ps=set(re.findall(r'^  (\w+): \{',open(BP+'/scripts/poses.js').read(),re.M)); _en={os.path.basename(p)[6:-5] for p in glob.glob(BP+'/entities/mostra/*.json')}; print('espositore: armi',len(_ps),'entita uguali',_ps==_en=={os.path.basename(p)[6:-12] for p in glob.glob(RP+'/entity/mostra/*.json')})
_rm=J(RP+'/render_controllers/arsenale_mostra.render_controllers.json')['render_controllers']
for p in glob.glob(RP+'/entity/mostra/*.json'):
    d=J(p)['minecraft:client_entity']['description']; [print('espositore: modello mancante',p,g) for g in d['geometry'].values() if g not in geo]; [print('espositore: texture mancante',p,t) for t in d['textures'].values() if not os.path.exists(f'{RP}/{t}.png')]
    for r in d['render_controllers']:
        c=_rm[r if isinstance(r,str) else next(iter(r))]; L_=c.get('arrays',{}).get('textures',{}).get('Array.pelli',c['textures'])
        if c['geometry'].split('.',1)[1] not in d['geometry'] or any(x.split('.',1)[1] not in d['textures'] for x in L_): print('espositore: collegamento mancante',p,r)

# modificatori: ogni variante ha oggetto, attachable, modelli, texture e controller di resa
rcs={k for p in glob.glob(RP+'/render_controllers/*.json') for k in J(p)['render_controllers']}; gia=set(); nv=0
for p in glob.glob(RP+'/attachables/varianti/*.json'):
    d=J(p)['minecraft:attachable']['description']; gia.add(d['identifier']); nv+=1
    for g in d['geometry'].values():
        if g not in geo: print('modello mancante',p,g)
    for t in d['textures'].values():
        if ('arsenale' in t or 'ucge' in t) and not os.path.exists(f'{RP}/{t}.png'): print('texture mancante',p,t)
    for r in d['render_controllers']:
        if r not in rcs and r!='controller.render.item_default': print('controller mancante',p,r)
    for a in d['animations'].values():
        if not a.startswith('controller') and a not in ani: print('animazione mancante',p,a)
print('varianti',nv,'oggetti',len(varianti),'uguali',gia==varianti)
import modificatori as MO
for id in ARMI_FUOCO:
    if any(MO.MODS[k][2]==0 and not MO.MODS[k][5].get('scope') for k in MO.adatti(id)):
        for x in('mira_o','mira_via_o'):
            if f'animation.arsenale.g.{id}.{x}' not in ani: print('manca',id,x)

# seconda mano: chi si porta addosso ha il permesso, l'aggancio, le pose e l'accessorio; gli altri niente
import addosso as AD; bad=[]
for p in glob.glob(RP+'/attachables/**/*.json',recursive=True):
    d=J(p)['minecraft:attachable']['description']; v=d['identifier'][9:]; i=re.sub(r'(_m\d{4})?(_s\d)?(_u\d+)?$','',v)
    for k in('geometry','textures'):
        for a,x in d[k].items():
            if (x not in geo if k=='geometry' else not os.path.exists(f"{RP}/{x}.png") and 'enchanted' not in x): bad.append((v,k,x))
    if 'ottica' in d['materials']: bad.append((v,'ottica rimasta'))
    if i not in ARMI: continue
    f=next(q for q in(f"{BP}/items/{v}.json",f"{BP}/items/varianti/{v}.json") if os.path.exists(q)); off=bool(J(f)['minecraft:item']['components'].get('minecraft:allow_off_hand')); w=AD.osso_di(i)
    leg=[geo[x]['bones'][0]['binding'] for x in d['geometry'].values()]; an=d['scripts']['animate']
    if off!=bool(w) or any(((f"'{w}'" in b) if w else ('off_hand' not in b))!=True for b in leg) or (AD.RC_ADDOSSO in d['render_controllers'])!=off or any(('addosso' in x) for x in an if isinstance(x,dict))!=off: bad.append((v,'addosso'))
    if off and not all(isinstance(x,dict) and 'item_slot' in next(iter(x.values())) for x in an): bad.append((v,'condizioni',an))
print('seconda mano: schiena',len(AD.SCHIENA),'fianco',len(AD.FIANCO),'solo in mano',sorted(AD.ESCLUSE),'errori',len(bad),bad[:5])

# vista del cannocchiale: il nero copre tutto lo schermo fuori dalla lente. Le immagini restano in proporzione e al centro del loro spazio, come si vede in gioco
def neri(h,W,H,px=4):
    P=lambda a:(0 if 'left' in a else 1 if 'right' in a else .5, 0 if 'top' in a else 1 if 'bottom' in a else .5); L=((W-H)/2,0,H,H); m=np.zeros((H,W),bool)
    for c in h['ars_vista']['controls']:
        for k,v in c.items():
            w,z=[float(x[:-1])/100*H for x in v['size']]; a,b=P(v['anchor_from']),P(v['anchor_to']); o=v.get('offset',[0,0]); x=L[0]+a[0]*H-b[0]*w+o[0]*px; y=L[1]+a[1]*H-b[1]*z+o[1]*px; q=min(w,z); x+=(w-q)/2; y+=(z-q)/2; m[max(0,round(y)):max(0,round(y+q)),max(0,round(x)):max(0,round(x+q))]=True
    return m
def scoperto(h,W,H): m=neri(h,W,H); l=(W-H)//2; return int((~m[:,:l]).sum()+(~m[:,l+H:]).sum())
# armature: il modello indossato non deve dipendere da c.item_slot (nella 2.8.1 le rendeva invisibili addosso)
print('armature nascoste per errore',[k for k,v in rc.items() if ('equip' in k or 'paracadute' in k) and 'item_slot' in json.dumps(v)] or [k for p in glob.glob(RP+'/render_controllers/*equip*.json')+glob.glob(RP+'/render_controllers/*paracadute*.json') for k,v in J(p)['render_controllers'].items() if 'item_slot' in json.dumps(v)])
# modificatori montati: i file ridanno la posizione voluta, e i caricatori a tamburo sono dritti
import modificatori as MO_; sb=0
for id in ARMI_FUOCO:
    m=arma_modello(id); cuoci(m,8)
    for k in MO_.adatti(id):
        o=MO_.monta(m,k); g=geo[f'geometry.arsenale.mod.{id}.{k}']; C=[(b['name'],c) for b in g['bones'] for c in b.get('cubes',[])]; Q=[q for n in dict.fromkeys(n for n,_ in C) for q in o.cubi if q.bone==n]
        if len(C)!=len(Q): sb=9; continue
        for q,(n,c) in zip(Q,C):
            r=c.get('rotation',[0,0,0]); R=euler(-r[0],-r[1],r[2]); s_=np.array(c['size']); ce=(np.array(c['origin'])+s_/2)*[-1,1,1]; pv=np.array(c.get('pivot',[0,0,0]))*[-1,1,1]; ce=R@(ce-pv)+pv-[0,24,0]; sb=max(sb,*(np.abs(R@(np.array(t)*s_/2)+ce-(q.R@(np.array(t)*q.s/2)+q.c)).max() for t in((1,1,1),(-1,1,1),(1,-1,1),(1,1,-1))))
        if k=='a_mag' and not all(abs(q.R[2,2])>.999 or abs(q.R[1,1])>.999 for q in o.cubi if min(q.s)>1): print('tamburo storto',id)
print('modificatori montati, scarto massimo',round(float(sb),4))
if __name__=='__main__':
    h=J(RP+'/ui/hud_screen.json'); print('nero attorno alla vista, pixel scoperti',{f'{w}x{a}':scoperto(h,w,a) for w,a in((2340,1080),(3120,1440),(1920,1080),(1600,1200),(3440,1440))})
