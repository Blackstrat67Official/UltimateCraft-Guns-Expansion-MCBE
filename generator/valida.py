import json,os,glob,re,sys
from braccia import *
O=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'packs');BP=O+'/UltimateCraft_Guns_BP';RP=O+'/UltimateCraft_Guns_RP'; err=[]
J=lambda p:json.load(open(p)); tutti=[p for p in glob.glob(O+'/**/*.json',recursive=True)]; [J(p) for p in tutti]; print(len(tutti),'json ok')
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
cat=[i for c in J(BP+'/item_catalog/crafting_item_catalog.json')['minecraft:crafting_items_catalog']['categories'] for g in c['groups'] for i in g['items']]
if set(cat)!=ids or len(cat)!=len(ids): err.append(('catalogo',set(cat)^ids))
van=set()
for p in glob.glob(os.environ.get('SAMPLES','/home/claude/ref/bs')+'/behavior_pack/recipes/*.json'):
    van|=set(re.findall(r'"(minecraft:[a-z_0-9]+)"',open(p).read()))
for p in glob.glob(BP+'/recipes/*.json'):
    r=J(p)['minecraft:recipe_shapeless']
    for i in r['ingredients']:
        if i['item'] not in ids and i['item'] not in van: err.append((p,i))
tx=J(RP+'/textures/item_texture.json')['texture_data']; lang=open(RP+'/texts/it_IT.lang').read()
for i in ids:
    n=i.split(':')[1]
    if not os.path.exists(f"{RP}/{tx['arsenale_'+n]['textures']}.png"): err.append(('icona',i))
    if f"item.arsenale.{n}.name=" not in lang: err.append(('lang',i))
geo={g['description']['identifier']:g for p in glob.glob(RP+'/models/**/*.json',recursive=True) for g in J(p)['minecraft:geometry']}
ani={k:v for p in glob.glob(RP+'/animations/**/*.json',recursive=True) for k,v in J(p)['animations'].items()}
con=J(RP+'/animation_controllers/arsenale.animation_controllers.json')['animation_controllers']; rc=J(RP+'/render_controllers/arsenale.render_controllers.json')['render_controllers']
for p in glob.glob(RP+'/attachables/**/*.json',recursive=True):
    d=J(p)['minecraft:attachable']['description']; g=geo[d['geometry']['default']]; b={x['name'] for x in g['bones']}
    if d['identifier'] not in ids: err.append((p,'id'))
    if not os.path.exists(f"{RP}/{d['textures']['default']}.png"): err.append((p,'tex'))
    for k,a in d['animations'].items():
        if a.startswith('controller'):
            for s in con[a]['states'].values():
                for x in s.get('animations',[]):
                    if x not in d['animations']: err.append((p,a,x))
        else:
            if not set(ani[a]['bones'])<=b: err.append((p,a,set(ani[a]['bones'])-b))
sd=J(RP+'/sounds/sound_definitions.json')['sound_definitions']; js=open(BP+'/scripts/main.js').read()
from dati import *
usa={'arsenale.sparo_'+d[12] for d in ARMI_FUOCO.values()}|set(re.findall(r'"(arsenale\.[a-z_]+)"',js))-{'arsenale.'}|{'arsenale.'+x for x in('cartuccia','carrello','caricatore_via','caricatore_dentro','bossolo','pompa_azione','otturatore')}
print('suoni mancanti',usa-set(sd)); part={J(p)['particle_effect']['description']['identifier'] for p in glob.glob(RP+'/particles/*.json')}; print('particelle mancanti',{'arsenale:'+x for x in re.findall(r'particle\([^"]*"([a-z]+)"',js)}-part)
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
print('icone riquadro',all(os.path.exists(f"{RP}/textures/ui/arsenale/{hud_id(i)}.png") for i in ARMI))

# variabili del giocatore: tutte protette con "??" (in alcune versioni del gioco non esistono), tranne v.is_first_person che fornisce il motore
for p in glob.glob(RP+'/animations/**/*.json',recursive=True)+glob.glob(RP+'/render_controllers/*.json')+glob.glob(RP+'/animation_controllers/*.json')+glob.glob(RP+'/attachables/**/*.json',recursive=True):
    for m_ in re.finditer(r'(?<![\w.])(?:v|variable)\.(\w+)(?!\w)(\s*\?\?)?',open(p).read()):
        if m_[1]!='is_first_person' and not m_[2]: print('variabile non protetta',os.path.basename(p),m_[0]); break

# niente italiano nei testi visibili
IT=re.compile(r"\b(Munizioni|Canna|Fucil|Pistol[ae]|Spara|Mossa|Taglia|Ascia|Falce|Mazza|Spada|Armi|Corpo|Cartucce|Impugnatura|pesanti|calibro|versione|animazioni|Modelli)",re.I)
for f in glob.glob(O+'/**/*.lang',recursive=True)+[BP+'/scripts/config.js']:
    for r_ in open(f):
        t_=r_.split('=',1)[-1] if f.endswith('.lang') else r_
        t_=re.sub(r"^\s*\w+: |//.*|arsenale\S*|\"(sound|action)\": \"[^\"]*\"","",t_)
        if IT.search(t_): print('testo italiano',os.path.basename(f),r_.strip()[:90])
