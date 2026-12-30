"""Pezzi specifici di ogni arma (4.0): si ricavano tagliando il modello dell'arma, cosi canna, castello, calcio... sono proprio i suoi.
Il taglio usa il gruppo segnato da chi disegna (pezzi.py), poi l'osso, poi la posizione. Prova: python3 parti_arma.py uscita.png [armi]"""
import sys,copy
from componenti import *; import anim; from braccia import *; from oggetti3d import copia
# gruppo -> (chiave dell'oggetto, nome, casella sul banco: colonna, riga)
GRUPPI_P={'canna':('barrel',"Barrel",0,1),'carrello':('slide',"Slide",1,0),'castello':('receiver',"Receiver",1,1),'calcio':('stock',"Stock",2,1),'impugnatura':('grip',"Grip",2,2),'caricatore':('mag',"Magazine",1,2),'astina':('pump',"Pump",0,2),'ottica':('sight',"Sight",1,0),
 'riser':('riser',"Riser",1,1),'flettenti':('limbs',"Limbs",1,0),'camme':('cams',"Cams & String",1,2),'lama':('blade',"Blade",1,0),'testa':('head',"Head",1,0),'manico':('handle',"Handle",1,1),'motore':('motor',"Motor",1,2),'catena':('chain',"Bar & Chain",0,1)}
def nome_pezzo(id,g):
    d=ARMI_FUOCO.get(id); S={('tempesta','canna'):"Barrel Cluster",('tempesta','castello'):"Control Frame",('xb4','canna'):"Bow Assembly",('rg1','canna'):"Rail Assembly",('ombra','canna'):"Suppressor",('ft2','canna'):"Flame Tube",('gl6','caricatore'):"Drum Cylinder",('martello_mg','caricatore'):"Belt Box",('ft2','caricatore'):"Fuel Tank",('rg1','caricatore'):"Cell Housing",('rl7','castello'):"Launch Tube",('motosega','motore'):"Engine",('flint','canna'):"Barrel & Lock",('flint','castello'):"Grip",('hx64','caricatore'):"Helical Magazine",('sciabola','manico'):"Hilt",('alabarda','manico'):"Shaft",('falce','manico'):"Shaft"}
    if (id,g) in S: return S[id,g]
    if g=='canna' and id in('doppietta','stub12','tri12'): return "Barrels"
    if g=='caricatore' and id in('sceriffo','mastino'): return "Cylinder"
    if g=='caricatore' and id in('gangster','bufalo','lmg7'): return "Drum Magazine"
    if g=='castello' and d and d[1]=='pistole': return "Frame"
    if g=='ottica' and id in('drago','aquila','artico','tuono','svk63','xb4','rg1'): return "Scope"
    return GRUPPI_P[g][1]
OSSI={'caricatore':'caricatore','tamburo':'caricatore','ott0':'ottica','punto':'ottica','canne':'canna','canne_rot':'canna','pompa':'astina','leva':'castello','cane':'castello','grilletto':'castello','bacchetta':'canna','imp0':'astina',
 'limbo_a':'flettenti','limbo_b':'flettenti','camma_a':'camme','camma_b':'camme','corda_a':'camme','corda_b':'camme','catena':'catena','corda':'corda'}
# armi bianche: altezza del taglio fra impugnatura e lama (o testa)
TAGLIO={'coltello':1.6,'artiglio':1.6,'machete':1.6,'katana':2.6,'templare':2.4,'ascia':8.0,'mazza_ferrata':8.0,'maglio':9.0,'alabarda':14.2,'mazza_chiodata':6.0,'piede_di_porco':8.5,'falce':14.0,'sciabola':1.9}
TESTE=('ascia','mazza_ferrata','maglio','alabarda','mazza_chiodata','piede_di_porco')
def ext(L): P=np.array([q.R@(np.array(s)*q.s/2)+q.c for q in L for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1),(1,1,-1),(-1,-1,1),(1,-1,-1),(-1,1,1))]); return P.min(0),P.max(0)
def taglia(id,m):
    """{gruppo: cubi}"""
    C=[q for q in m.cubi if q.bone not in('mano_d','mano_s','fiamma','ottica','freccia')]; G={}
    if id in TAGLIO:
        lato=id in('ascia','mazza_ferrata','falce')   # punte e lame che scendono accanto al manico
        for q in C: G.setdefault('manico' if q.c[1]<TAGLIO[id] and not (lato and q.c[1]>2 and math.hypot(q.c[0],q.c[2])>1.2) else 'testa' if id in TESTE else 'lama',[]).append(q)
        return G
    if id=='motosega':
        for q in C: G.setdefault('catena' if q.bone=='catena' or q.c[2]<-9 else 'motore',[]).append(q)
        return G
    pist=m.info['classe']=='pistola'; car=[q for q in C if OSSI.get(q.bone)=='caricatore' or q.gr=='caricatore']; calcio=[q for q in C if q.gr=='calcio']; slitta=any(q.bone=='carrello' for q in C) and pist
    alti=[q for q in car if id!='xb4' and q.c[1]>max(x.c[1] for x in car)-1.6]
    z_cal=ext(calcio)[0][2] if calcio else 99; z_cas=min(-3.4,ext(alti)[0][2]-.6 if alti and ext(alti)[0][2]<-2 else -3.4)
    if pist and car and not slitta: z_cas=ext(car)[0][2]
    z_cas=FRONTE.get(id,z_cas); vol=lambda q:float(np.prod(np.maximum(q.s,.05))); fissi=[]; piccoli=[]
    for q in C:
        g=OSSI.get(q.bone) or (q.gr if q.gr!='castello' else None)
        if q.bone=='carrello' and pist: g='carrello'
        if g=='astina' and q.bone!='pompa': g='canna'   # l'astina sta con la canna, la pompa no
        if id in CORTE and q.bone=='imp0': g='castello'
        if id=='tempesta' and q.bone!='canne_rot': g='castello' if q.c[2]>-8.2 and q.c[1]>-1.2 or q.gr=='impugnatura' or q.bone=='grilletto' else 'motore'
        if id=='tempesta' and q.c[2]>-3.5: g='castello'
        if id=='rl7' and g=='canna': g='castello'
        if id in('rl7','xb4') and g=='caricatore': continue   # il proiettile montato non e' un pezzo
        if id=='xb4' and g=='corda': g='canna'
        if g is None and vol(q)<.55 and q.bone!='grilletto' and not m.info.get('arco'): piccoli.append(q); continue
        if id=='flint' and q.bone in('cane','grilletto'): g='canna'
        if g is None:
            if m.info.get('arco'): g='camme' if max(q.s)>10 else 'riser'
            elif slitta and q.c[1]>.62: g='carrello'
            elif q.c[2]>z_cal-.2 and q.c[1]>-3.5: g='calcio'
            elif q.c[2]<z_cas and not slitta: g='canna'
            else: g='castello'
        fissi+=[(q,g)] if q.bone=='corpo' and g!='impugnatura' else []; G.setdefault(g,[]).append(q)
    # viti, feritoie, tacche: seguono il pezzo che toccano
    Pc=np.array([q.c for q,_g in fissi]); Ph=np.array([q.s/2 for q,_g in fissi]); Pr=np.array([q.R for q,_g in fissi]); Pv=np.array([vol(q) for q,_g in fissi])
    for q in piccoli:
        d=np.einsum('nij,ni->nj',Pr,q.c-Pc); f=np.linalg.norm(np.maximum(np.abs(d)-Ph,0),axis=1); k=int(np.lexsort((-Pv,np.round(np.maximum(f-.12,0),1)))[0]); G.setdefault(fissi[k][1],[]).append(q)
    return G
CORTE=('vespa','mantide'); FRONTE={'vespa':-99,'mantide':-99,'ft2':-5.5,'xb4':-7.5,'rl7':-99}
def ordina(id,m,G):
    """accorpa i pezzi troppo piccoli e sceglie i nomi"""
    pist=m.info['classe']=='pistola'; n=lambda k:sum(np.prod(q.s) for q in G.get(k,[]))
    def in_(a,b):
        if a in G: G.setdefault(b,[]).extend(G.pop(a))
    if 'carrello' in G:   # pistole: la canna sta nel carrello, a meno che non ci sia un silenziatore
        L=ext(G['canna'])[1][2]-ext(G['canna'])[0][2] if 'canna' in G else 0
        if 'canna' in G and id!='ombra': in_('canna','carrello')
        in_('impugnatura','castello'); in_('calcio','castello')
    return G
nome_arma=lambda id:(ARMI_FUOCO.get(id) or ARMI_MISCHIA[id])[0]
def pezzi_di(id):
    """{chiave oggetto: (gruppo, nome, colonna, riga)}, senza disegnare: serve a ricette e manuale"""
    if id not in _pz: _pz[id]={f"p_{id}_{GRUPPI_P[g][0]}":(g,nome_pezzo(id,g),*GRUPPI_P[g][2:]) for g in _gruppi(id)}
    return _pz[id]
_pz={}; _mod={}
def _gruppi(id):
    if id not in _mod: m=arma_modello(id); _mod[id]=(m,ordina(id,m,taglia(id,m)))
    return sorted(_mod[id][1],key=lambda g:(GRUPPI_P[g][3],GRUPPI_P[g][2]))
def modello_pezzo(id,g):
    _gruppi(id); m,G=_mod[id]; n=copy.copy(m); n.cubi=[copy.copy(q) for q in G[g]]; n.info={k:v for k,v in m.info.items() if k not in('marchi','marchi_corti')}
    for q in n.cubi: q.facce=list(q.facce); q.bone='corpo'
    return n
# ---------------------------------------------------------------- quanto costa ogni pezzo: le parti generiche di ASSEMBLAGGIO divise fra i pezzi che le usano
DOVE={'short_barrel':('barrel','slide','chain'),'canna':('barrel','slide','chain','receiver'),'heavy_barrel':('barrel','slide','receiver'),'polymer_frame':('receiver','barrel'),'steel_receiver':('receiver',),'meccanismo':('receiver','motor'),'bolt_carrier':('receiver','slide'),'revolver_cylinder':('mag',),'box_magazine':('mag',),'drum_magazine':('mag','motor'),'rotary_motor':('motor','mag','receiver'),
 'impugnatura':('grip','handle','riser','receiver','motor'),'wood_stock':('stock','receiver'),'tactical_stock':('stock','receiver'),'reflex_sight':('sight','slide','receiver','barrel'),'rifle_scope':('sight','receiver'),'suppressor':('barrel','slide'),
 'string':('cams','barrel','handle'),CF:('limbs','barrel','slide','stock'),TI:('barrel','slide','limbs','receiver'),BR:('barrel','mag'),ST:('riser','barrel'),CB:('barrel','receiver'),GL:('riser',),PM:('riser',),'planks':('riser','stock','handle','head'),'orange_dye':('barrel',),'flint':('blade','head','receiver'),
 'iron':('blade','head','chain'),'iron_block':('head',),'gold':('blade','head'),'stick':('handle',),'leather':('handle',),'coal':('blade',),'nugget':('head',),'red_dye':('handle',)}
SPECIALE={'tempesta':{'barrel':{'canna':6,TI:2},'motor':{'rotary_motor':1,'drum_magazine':2,TI:1},'receiver':{'steel_receiver':2,'meccanismo':1,'impugnatura':2}},'piede_di_porco':{'handle':{'iron':2,'red_dye':1},'head':{'iron':1,'nugget':1}},'mazza_chiodata':{'handle':{'planks':2},'head':{'planks':1,'nugget':2}},'motosega':{'chain':{'canna':1,'iron':1,CU:1},'motor':{'meccanismo':1,'impugnatura':1,'iron':1,'orange_dye':1}},
 'katana':{'blade':{ST:2,'gold':1},'handle':{'stick':1,'string':1,CO:1}}}
BASE={'pump':{'planks':2,NU:1},'sight':{GL:1,NU:2},'stock':{'planks':2,NU:1},'grip':{'planks':1,NU:1},'mag':{I:1,NU:1},'barrel':{ST:1},'slide':{ST:2},'receiver':{ST:2},'cams':{I:1,'string':1},'limbs':{PM:1,'stick':2},'riser':{PM:2},'handle':{'stick':1},'blade':{I:1},'head':{I:1}}   # cio' che ogni pezzo vuole in piu', se gli tocca poco
def costi(id):
    """{oggetto del pezzo: {materiale: quanti}}"""
    P=pezzi_di(id); ch={k.split('_')[-1]:k for k in P}; o={k:{} for k in P}
    if id in SPECIALE: assert set(SPECIALE[id])==set(ch),(id,ch); return {ch[k]:dict(v) for k,v in SPECIALE[id].items()}
    tot=ASSEMBLAGGIO[id] if id in ARMI_FUOCO else conta(ARMI_MISCHIA[id][5])
    for x,n in tot.items():
        posti=[ch[d] for d in (('mag',) if (id,x)==('ft2',BR) else DOVE[x]) if d in ch]; assert posti,(id,x,list(ch))
        for i in range(n):
            k=posti[0] if sum(o[posti[0]].values())<7 else next((p for p in posti if sum(o[p].values())<7),None)
            if k: o[k][x]=o[k].get(x,0)+1
    for k in o:
        b=BASE.get(k.split('_')[-1],{ST:1})
        if not o[k]: o[k]=dict(b)
    visti={}
    for k in o:   # due pezzi della stessa arma non possono costare uguale
        while tuple(sorted(o[k].items())) in visti: o[k][NU]=o[k].get(NU,0)+1
        visti[tuple(sorted(o[k].items()))]=k; assert sum(o[k].values())<=8,(id,k,o[k])
    return o
LETTERE={'I':'iron','W':'planks','Q':'gold','l':'leather','U':'string','S':'stick','F':'flint','K':CO,'n':NU,'r':'red_dye','B':'iron_block','C':'canna','M':'meccanismo','G':'impugnatura','O':'orange_dye'}
def conta(r): o={}; [o.__setitem__(LETTERE[c],o.get(LETTERE[c],0)+1) for c in r]; return o
# ---------------------------------------------------------------- progetti: uno per arma, si usano per fare i pezzi e tornano indietro
SEGNO_G={'pistole':CU,'mitragliette':RE,'assalto':I,'precisione':GL,'pompa':PL,'pesanti':'gunpowder','archi':LE,'mischia':'bone'}
def costi_progetti():
    import itertools; pool=['stick',CO,NU,'flint','string']; codici=[(a,) for a in pool]+list(itertools.combinations_with_replacement(pool,2)); o={}; n={}
    for id in ARMI:
        g=ARMI_FUOCO[id][1] if id in ARMI_FUOCO else 'mischia'; c=codici[n.get(g,0)]; n[g]=n.get(g,0)+1; k={'paper':2,'lapis':1,SEGNO_G[g]:1}
        for x in c: k[x]=k.get(x,0)+1
        o[id]=k
    return o
def scrivi_pezzi(RP,J,PNG,oggetto,icona,lang,viste):
    """oggetti, icone e modelli in mano (questi ultimi da oggetti3d.py, come per ogni altra icona) di pezzi e progetti; restituisce gli elenchi per il catalogo"""
    P={g:[] for g in('pistole','mitragliette','assalto','precisione','pompa','pesanti','archi','mischia')}; B=[]
    for id in ARMI:
        m0=arma_modello(id); c=m0.info['classe']; rot=viste['mischia' if c=='mischia' else 'pistola' if c=='pistola' else 'lunga']; gr=ARMI_FUOCO[id][1] if id in ARMI_FUOCO else 'mischia'
        for k,(g,nm,x,y) in pezzi_di(id).items():
            m=modello_pezzo(id,g); m.info['classe']='parte'; cuoci(m,10,256); PNG(f"{RP}/textures/items/arsenale/{k}.png",icona(m,rot)); oggetto(k,{"minecraft:max_stack_size":16},'items'); lang.append((f"item.arsenale.{k}.name",f"{nome_arma(id)} {nm}")); P[gr].append(k)
        k=f'bp_{id}'; PNG(f"{RP}/textures/items/arsenale/{k}.png",progetto(cv2.imread(f"{RP}/textures/items/arsenale/{id}.png",-1))); oggetto(k,{"minecraft:max_stack_size":16},'items'); lang.append((f"item.arsenale.{k}.name",f"{nome_arma(id)} Blueprint")); B.append(k)
        J(f"{RP}/attachables/oggetti/{k}.json",{"format_version":"1.10.0","minecraft:attachable":{"description":{"identifier":f"arsenale:{k}","materials":{"default":"entity_alphatest","enchanted":"entity_alphatest_glint"},"textures":{"default":f"textures/items/arsenale/{k}","enchanted":"textures/misc/enchanted_item_glint"},"geometry":{"default":"geometry.arsenale.progetto"},"animations":{"fp":"animation.arsenale.oggetto.fp","tp":"animation.arsenale.oggetto.tp"},"scripts":{"animate":[{"fp":"c.is_first_person"},{"tp":"!c.is_first_person"}]},"render_controllers":["controller.render.item_default"]}}})
    # un foglio solo per tutti i progetti: la sua texture e' l'icona
    uv={"north":{"uv":[0,0],"uv_size":[64,64]},"south":{"uv":[64,0],"uv_size":[-64,64]}}
    J(f"{RP}/models/entity/arsenale/progetto.geo.json",{"format_version":"1.16.0","minecraft:geometry":[{"description":{"identifier":"geometry.arsenale.progetto","texture_width":64,"texture_height":64,"visible_bounds_width":4,"visible_bounds_height":4,"visible_bounds_offset":[0,1,0]},"bones":[{"name":"radice","binding":"q.item_slot_to_bone_name(c.item_slot)","pivot":[0,24,0]},{"name":"foglio","parent":"radice","pivot":[0,24,0],"cubes":[{"origin":[-4.4,19.6,-.02],"size":[8.8,8.8,.04],"uv":uv}]}]}]})
    return P,B
def progetto(ic):
    """foglio blu con la sagoma dell'arma a linee bianche"""
    N=64; a=np.zeros((N,N,4),np.uint8); a[4:60,2:62]=(34,78,146,255); yy,xx=np.mgrid[0:N,0:N]; dentro=a[...,3]>0
    a[dentro&((xx%6==2)|(yy%6==4))]=(50,98,170,255); a[4:60,2]=a[4:60,61]=a[4,2:62]=a[59,2:62]=(20,50,104,255); a[6,5:59]=a[57,5:59]=(150,186,226,255); a[6:58,4]=a[6:58,59]=(150,186,226,255)
    s=ic[...,3]>0; col=ic[...,:3].astype(int); y,x=np.where(s); s2=cv2.resize(ic[y.min():y.max()+1,x.min():x.max()+1],None,fx=.74,fy=.74,interpolation=cv2.INTER_AREA); al=s2[...,3]>110; h,w=al.shape; k=np.ones((3,3),np.uint8)
    bordo=al&~(cv2.erode(np.pad(al,1).astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))[1:-1,1:-1]>0); g=cv2.cvtColor(s2[...,:3],cv2.COLOR_BGR2GRAY).astype(int); inc=al&~bordo&(np.abs(g-np.roll(g,1,1))+np.abs(g-np.roll(g,1,0))>46)
    oy,ox=(N-h)//2,(N-w)//2; r=a[oy:oy+h,ox:ox+w]; r[al]=(44,92,164,255); r[inc]=(140,180,226,255); r[bordo]=(238,246,255,255)
    for x_ in range(40,57): a[54,x_]=(238,246,255,255) if x_%5<3 else a[54,x_]
    a[4:9,57:62]=np.where((xx[4:9,57:62]-57+0>yy[4:9,57:62]-4)[...,None],0,(96,140,200,255)).astype(np.uint8); return a
if __name__=='__main__':
    import cv2; T=[]; ids=sys.argv[2].split(',') if len(sys.argv)>2 else list(ARMI)
    for id in ids:
        m=arma_modello(id); G=ordina(id,m,taglia(id,m)); cuoci(m,8,256); r=[]; mis=m.info['classe']=='mischia'; R=euler(0,0,-90)@euler(0,70,0) if mis else euler(8,0,0)@euler(0,112,0)
        G=ordina(id,m,taglia(id,m)); tutti=[('',m.cubi)]+list(G.items())
        for k,L in tutti:
            n=copy.copy(m); n.cubi=[q for q in L if q.bone not in('fiamma','ottica','freccia')]; P=ext(n.cubi); a,b=P; V=np.array([[x,y,z] for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])])@R.T; a,b=V.min(0),V.max(0); z=min(190/(b[0]-a[0]),120/(b[1]-a[1])); c=(a+b)/2
            t=Tela(200,130,2); t.disegna(n,M4(R,(-c[0],-c[1],0)),orto=z); im=t.fine((104,112,122))[...,2::-1].copy() if False else np.ascontiguousarray(t.fine((104,112,122))[...,[2,1,0]]); cv2.putText(im,f'{id if not k else nome_pezzo(id,k)} {len(n.cubi)}',(4,124),0,.42,(255,255,255),1,16); r.append(im)
        while len(r)<9: r.append(np.full((130,200,3),60,np.uint8))
        T.append(np.hstack(r[:9])); print(id,{k:len(v) for k,v in G.items()},flush=True)
    cv2.imwrite(sys.argv[1],np.vstack(T))
