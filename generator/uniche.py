"""Varianti uniche: un'arma di base trasformata da un Modulo Unico al banco dei modificatori. Ha modello, colori, suono, valori e un dono suoi; non si personalizza.
Oggetto dell'arma: arsenale:<base>_u<numero>; modulo: arsenale:<modulo>. Restano dell'arma di base: animazioni, munizioni, maestria.
Il modello deve tenere mani, linea di mira (info['mira']), bocca e ossa mobili dove le ha la base, cosi' valgono le sue animazioni.
Anteprima: python3 uniche.py uscita.png"""
import json; from modificatori import *; from armi import base_ar; from lib import MOTIVO, CHIARO
MAT.update({'u_avorio':((232,224,208),.05,.10,.22,'polimero'),'u_terra':((190,98,66),.08,.16,.16,'polimero'),'u_terra_z':((176,88,58),.08,.16,.12,'zigrino'),'u_ardesia':((58,62,72),.10,.55,.42,'metallo'),'u_ardesia_c':((84,89,101),.09,.45,.5,'metallo'),
 'u_oro':((222,170,74),.06,.25,.85,'metallo'),'u_ambra':((255,176,70),0,0,0,'luce'),'u_schermo':((24,20,20),0,.02,.5,'piatto'),'u_segno':((255,178,84),0,0,.2,'piatto')})
def _celle(P,f,seme=0):
    """distanza dalla crepa piu' vicina: bordi delle celle di Voronoi"""
    Q=P*np.array(f); C=np.floor(Q); d=np.full((len(P),27),9.); v=np.zeros((len(P),27,3)); n=0
    for a in(-1,0,1):
        for b in(-1,0,1):
            for c in(-1,0,1):
                K=C+(a,b,c); h=np.stack([np.abs(np.sin(K@np.array(w)+seme)*43758.5453)%1 for w in((127.1,311.7,74.7),(269.5,183.3,246.1),(113.5,271.9,124.6))],1); v[:,n]=K+.12+.76*h-Q; d[:,n]=(v[:,n]**2).sum(1); n+=1
    i=d.argmin(1); v0=v[np.arange(len(P)),i][:,None]; e=v-v0; l=np.sqrt((e**2).sum(2)); m=np.where(l>1e-6,((v0+v)*.5*e).sum(2)/np.maximum(l,1e-6),9.); return m.min(1)/np.mean(f)
AVORIO,ORO,ORO_S=np.array([232,224,208.]),np.array([222,168,72.]),np.array([176,124,52.])
def kintsugi(P):
    """ceramica color avorio riparata con l'oro: le crepe non si nascondono, diventano il disegno"""
    W=P+np.stack([rumore(P+k,1.3,1.3,1.3)-.5 for k in(0,31,67)],1)*.38; d=_celle(W,(.30,.36,.26)); s=rumore(P+9,.35,.35,.35); g=.030+.022*rumore(P,2.2,2.2,2.2); vivo=s>.34
    c=AVORIO*(1+.05*(rumore(P,.7,.7,.7)-.5))[:,None]; c=np.where(((d<g*1.9)&vivo)[:,None],c*.90,c); c=np.where(((d<g)&vivo)[:,None],ORO,c); return np.where(((d<g*.45)&vivo)[:,None],ORO*1.08,c).clip(0,255)
def opus(m):
    """Arden CR-556 'Opus'. Una carabina calma e precisa: ardesia, avorio e terracotta, oro dove si e' rotta"""
    y=1.5; base_ar(m,'u_ardesia','u_terra','u_terra_z',car=False)
    # astina: anima di ardesia, due gusci di ceramica con lo spigolo smussato e una fessura da cui si vede il tubo dorato
    m.bb((-.66,.62,-13.3),(.66,2.4,-4.9),'u_ardesia'); m.slitta(0,2.42,-13.1,-5.0,.95,'u_ardesia')
    for s in(1,-1):
        m.bb((s*.66,1.62,-13.1),(s*.98,2.2,-5.15),'u_avorio'); m.bb((s*.66,.62,-13.1),(s*.98,1.32,-5.15),'u_avorio'); m.b((s*.80,2.25,-9.12),(.34,.34,7.9),'u_avorio',(0,0,45)); m.b((s*.80,.60,-9.12),(.34,.34,7.9),'u_avorio',(0,0,45))
        for z0,z1 in((-13.1,-12.3),(-8.3,-7.6),(-5.8,-5.15)): m.bb((s*.66,1.3,z0),(s*.97,1.64,z1),'u_avorio')
        m.bb((s*.62,1.36,-12.4),(s*.74,1.58,-5.6),'u_oro')
    m.bb((-.70,.55,-13.42),(.70,2.45,-13.2),'u_oro'); m.bb((-.7,.58,-5.1),(.7,2.42,-4.88),'u_oro')
    # canna, anello e freno di bocca
    canna(m,y,-17.0,-13.2,.62,'u_ardesia_c'); m.cil((0,y,-14.6),.8,.5,'u_oro',n=12); m.cil((0,y,-15.3),.76,.22,'u_ardesia',n=12); freno(m,y,-16.2,1.12,2.0,'u_ardesia'); m.b((0,y,-16.22),(1.2,1.2,.16),'u_oro'); m.b((0,y,-18.18),(1.18,1.18,.14),'u_oro')
    # calcio aperto: un ponte di ceramica, una costola inclinata, il tallone di terracotta
    m.cil((0,1.4,5.6),.95,6.0,'u_ardesia',n=8); m.cil((0,1.4,2.95),1.25,.4,'u_oro',n=8); m.bb((-.60,.92,5.4),(.60,2.12,10.1),'u_avorio'); m.b((0,2.14,7.8),(.86,.3,4.4),'u_avorio',(1.5,0,0))
    m.b((0,-.42,7.35),(.8,.62,5.1),'u_avorio',(27,0,0)); m.bb((-.56,-1.9,9.15),(.56,1.0,10.1),'u_avorio'); m.b((0,.60,5.9),(.7,.7,.9),'u_ardesia'); m.bb((-.64,-2.05,10.05),(.64,2.2,10.4),'u_terra'); [m.b((0,-1.7+i*.62,10.42),(1.2,.16,.06),'u_terra_z') for i in range(7)]; m.vite(.60,1.35,8.9,.42,'u_oro')
    # ottica a prisma: finestra larga, cappuccio di ceramica
    y0,z=2.42,-.8; Y=y0+1.15; m.info['ott']=(y0,z); m.bb((-.62,y0,z-1.4),(.62,y0+.36,z+1.5),'u_ardesia'); m.bb((-.70,y0+.34,z-.2),(.70,y0+.62,z+1.4),'u_ardesia'); [m.vite(.62,y0+.18,z+k,.28,'u_oro') for k in(-.9,.9)]
    for s in(1,-1): m.bb((s*.60,y0+.3,z-1.35),(s*.78,Y+.70,z-.55),'u_ardesia'); m.b((s*.69,Y-.02,z+.05),(.16,.34,1.5),'u_ardesia',(-34,0,0)); m.bb((s*.76,Y-.45,z-1.2),(s*.84,Y+.45,z-.72),'u_oro')
    m.bb((-.78,Y+.62,z-1.35),(.78,Y+.80,z-.55),'u_ardesia'); m.bb((-.84,Y+.76,z-1.45),(.84,Y+.96,z-.45),'u_avorio')
    with m.osso('punto',(0,Y,z-1)): m.b((0,Y,z-1.0),(.07,.07,.02),'u_ambra',(0,0,45),bordo=False); [m.b((.34*sx,Y+.34*sy,z-1.0),(.16 if k else .035,.035 if k else .16,.02),'u_ambra',bordo=False) for sx in(1,-1) for sy in(1,-1) for k in(0,1)]
    m.info['mira']=Y
    # impugnatura anteriore inclinata
    m.b((0,.40,-9.6),(.9,.36,3.6),'u_ardesia'); m.b((0,-.42,-9.0),(.88,1.75,1.05),'u_terra',(-22,0,0)); m.b((0,-.10,-10.2),(.84,.55,2.0),'u_terra',(30,0,0)); [m.b((0,-.95+i*.36,-8.62-i*.14),(.92,.10,.9),'u_terra_z',(-22,0,0)) for i in range(4)]
    # caricatore piu' lungo, fondello dorato
    caricatore_polimero(m,-3.5,-.7,7,.92,.92,1.78,1,2.9,'u_ardesia')
    b=[q for q in m.cubi if q.bone=='caricatore']; u=min(b,key=lambda q:q.c[1]); 
    with m.osso('caricatore'): m.b(tuple(u.c+u.R@np.array([0,-.30,0])),(1.12,.24,2.02),'u_oro',(math.degrees(math.atan2(u.R[2,1],u.R[1,1])),0,0))
    # il modulo, sul fianco sinistro (quello che vede chi spara): guscio, vetro scuro e il segno di un pensiero che prende forma
    x=-.60; m.bb((x-.36,.98,-4.75),(x+.02,2.02,-1.0),'u_ardesia'); m.bb((x-.44,1.10,-4.55),(x-.34,1.90,-1.25),'u_avorio'); m.bb((x-.475,1.24,-4.25),(x-.43,1.76,-1.95),'u_schermo',bordo=False)
    for i,h in enumerate((.06,.10,.20,.34,.16,.40,.26,.12,.30,.18,.08,.05)): m.b((x-.48,1.50,-4.08+i*.182),(.02,h,.085),'u_segno',facce=['west'],bordo=False)
    m.cil((x-.46,1.50,-1.60),.34,.08,'u_oro','x',8); [m.cil((x-.42,yy,zz),.16,.08,'u_oro','x',8) for yy in(1.2,1.8) for zz in(-4.42,-1.36)]
    m.cil((x-.18,2.18,-1.5),.17,.5,'gomma','y',8); m.b((x-.05,2.42,-1.5),(.42,.17,.17),'gomma')
    fiamma(m,y,-18.3,3.8); mano_destra(m,-20,1.12,1.8); mano_sinistra(m,.55,-8.2,1.85)
    # viti, leve e otturatore dorati; il resto dell'acciaio in ardesia chiara
    for q in m.cubi:
        if q.bone=='grilletto' or q.mat=='acciaio_chiaro': q.mat='u_oro'
        elif q.mat in('acciaio','acciaio_medio'): q.mat='u_oro' if max(q.s)<.5 else 'u_ardesia_c'
        elif q.mat in('polimero','polimero_grigio','acciaio_nero'): q.mat='u_ardesia'
# numero: arma di base, disegno, incisioni, valori (moltiplicatori come nei modificatori, piu' i doni), modulo (oggetto, nome, costo), testi
UNICHE={1:{'base':'lupo','nome':"Opus",'crea':opus,'hud':901,'motivo':({'u_avorio'},kintsugi),'marchi':{'west':['OPUS'],'east':['No. 001']},'corti':{'west':'OPUS','east':'No. 001'},
  'valori':{'damage':1.1,'spread':.7,'aimSpread':.55,'hipSpread':.8,'recoil':.6,'range':1.2,'magazine':4/3,'fov':-6,'aimDot':14,'sound':'opus','streak':{'step':.05,'max':8,'seconds':3},'refund':.5},
  'modulo':'um_opus','modulo_nome':"Opus Unique Module",'costo':{'gold':8,'titanium_ingot':2,'circuit_board':4,'optic_tube':1,'quartz':8,'diamond':2},
  'testo':"Turns an Arden CR-556 into the Opus.",'corto':"Hits in a row hurt more, misses can come back.",'righe':["Iteration: +5% damage per hit in a row, up to +40%","Half of the missed rounds come back"],'dono':"Iteration: every hit in a row on the same target does 5% more damage, up to 40%. Half of the missed rounds go back into the magazine.",
  'dettagli':"40 rounds, lighter recoil, tighter shots and more range than the CR-556. Its own sight, brake and grip are already on.",
  'storia':"A CR-556 that broke and was mended with gold. Calm, precise, and it learns from every miss."}}
_U={}
def modello_unica(n):
    if n in _U: return _U[n]
    u=UNICHE[n]; m=Modello(f"{u['base']}_u{n}"); m.info.update(id=u['base'],classe='lunga',corsa=0); u['crea'](m); b=ARMI[u['base']]()
    assert abs(m.info['mira']-b.info['mira'])<1e-6 and all(np.allclose(m.pivot[k],b.pivot[k]) for k in('mano_d','mano_s','caricatore','grilletto','fiamma')),'la base ha altre misure'
    m.cubi=[q for q in m.cubi if not q.bone.startswith('mano')]; smussa(m); m.info['marchi']=u['marchi']; m.info['marchi_corti']=u['corti']; v=MOTIVO[0]; MOTIVO[0]=u['motivo']
    try: cuoci(m,20,512)
    finally: MOTIVO[0]=v
    _U[n]=m; return m
def statistiche_u(n):
    d=ARMI_FUOCO[UNICHE[n]['base']]; v=UNICHE[n]['valori']; f=lambda x:round(max(.05,min(1,x)),2); return [["Damage",f((d[2]*v['damage']*d[10]/44)**.5)],["Fire rate",f((1/d[3])**.5)],["Range",f(d[8]*v['range']/220)],["Control",f(1-d[13]*v['recoil']/5)]]
def config_uniche(): return {n:{"name":u['nome'],"weapon":u['base'],"hud":u['hud'],"module":u['modulo'],"moduleName":u['modulo_nome'],"short":u['corto'],"lore":u['righe'],"stats":u['valori']} for n,u in UNICHE.items()}
def scrivi_uniche(BP,RP,J,PNG,oggetto,icona,lang,item_tex,modelli,aggancio,RG):
    """arma: attachable e oggetto della base con modello e texture propri; modulo: oggetto semplice"""
    armi=[]; moduli=[]
    for n,u in UNICHE.items():
        i=u['base']; v=f"{i}_u{n}"; m=modello_unica(n); modelli[v]=m; armi.append(v); J(f"{RP}/models/entity/arsenale/{v}.geo.json",esporta_geo(m,f"geometry.arsenale.{v}",aggancio(i))); PNG(f"{RP}/textures/entity/arsenale/{v}.png",m.tex); PNG(f"{RP}/textures/items/arsenale/{v}.png",icona(m,RG))
        a=json.load(open(f"{RP}/attachables/armi/{i}.json")); d=a['minecraft:attachable']['description']; d['identifier']='arsenale:'+v; d['textures']['default']=f"textures/entity/arsenale/{v}"; d['geometry']['default']=f"geometry.arsenale.{v}"; J(f"{RP}/attachables/armi/{v}.json",a)
        t=json.load(open(f"{BP}/items/{i}.json"))['minecraft:item']; t['description']['identifier']='arsenale:'+v; c=t['components']; c['minecraft:icon']={"textures":{"default":f"arsenale_{v}"}}; c['minecraft:display_name']={"value":f"item.arsenale.{v}.name"}; J(f"{BP}/items/{v}.json",{"format_version":"1.21.100","minecraft:item":t})
        item_tex[f"arsenale_{v}"]={"textures":f"textures/items/arsenale/{v}"}; lang.append((f"item.arsenale.{v}.name","§6"+u['nome'])); q=modulo(n); modelli[u['modulo']]=q; moduli.append(u['modulo']); PNG(f"{RP}/textures/items/arsenale/{u['modulo']}.png",icona(q,euler(0,0,-8)@euler(14,0,0)@euler(0,152,0))); oggetto(u['modulo'],{"minecraft:max_stack_size":1}); lang.append((f"item.arsenale.{u['modulo']}.name","§6"+u['modulo_nome']))
    return armi+moduli
def modulo(n):
    """l'oggetto da montare al banco: la piastra di ceramica con il suo schermo, dentro una cornice di metallo"""
    m=Modello(UNICHE[n]['modulo']); m.info['classe']='parte'; m.bb((-3.6,-2.3,-.5),(3.6,2.3,.3),'u_ardesia'); m.bb((-3.3,-2.0,-.8),(3.3,2.0,-.45),'u_avorio'); m.bb((-2.5,-.2,-.9),(2.5,1.4,-.78),'u_schermo',bordo=False)
    for i,h in enumerate((.2,.45,.9,.55,1.2,.75,.35,.6,.25)): m.b((-2.0+i*.5,.6,-.92),(.24,h,.04),'u_segno',bordo=False)
    m.cil((-2.3,-1.2,-.8),.9,.2,'u_oro',n=12); m.b((.9,-1.2,-.85),(3.4,.5,.12),'u_terra'); [m.cil((sx*3.0,sy*1.7,-.8),.42,.2,'u_oro',n=8) for sx in(1,-1) for sy in(1,-1)]; [m.b((-2.4+i*.8,-2.5,-.1),(.45,.6,.4),'u_oro') for i in range(7)]
    smussa(m); v=MOTIVO[0]; MOTIVO[0]=UNICHE[n]['motivo']
    try: cuoci(m,16,256)
    finally: MOTIVO[0]=v
    return m
if __name__=='__main__':
    import sys; from vedi_skin import scena; import vedi_braccia as VB; from anim import pose; from corsa import corsa; nas=('fiamma','ottica','mano_d','mano_s'); T=[]
    for n in UNICHE:
        m=modello_unica(n); b=arma_modello(UNICHE[n]['base']); cuoci(b,16); W=1500; L=scena(m,[],nas,W=W,H=560,R=euler(8,0,0)@euler(0,-68,0)); D_=scena(m,[],nas,W=W,H=560,R=euler(10,0,0)@euler(0,112,0)); T+=[L,D_]; print(len(m.cubi),m.W)
        P=pose(m); G0,Fd,Fs,_=VB.posa_base(m,P); G=VB.G_cam(P['mira']); r=[VB.scena(m,G0,Fd,Fs,lab=''),VB.scena(m,G,*VB.stato(m,G),lab='')]; mm=modulo(n); t=Tela(220,295,3); t.disegna(mm,M4(euler(0,0,-8)@euler(14,0,0)@euler(0,152,0)),orto=24); r.append(t.fine((104,112,122))[...,::-1]); T.append(np.hstack(r))
    cv2.imwrite(sys.argv[1],np.vstack(T))
