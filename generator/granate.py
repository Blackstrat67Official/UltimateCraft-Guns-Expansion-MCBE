"""Granate: modelli, posa in mano, animazione di lancio, oggetti, entita' lanciate, particelle delle nubi.
Origine al centro della granata, y verso l'alto. Osso 'anello' = spoletta di sicurezza, che la mano sinistra strappa."""
from braccia import *; from componenti import I,CU,NU,RE,CO,GL,QZ,DI
MAT.update({'verde_g':((72,82,50),.12,.35,.22,'polimero'),'grigio_g':((112,118,122),.10,.35,.3,'polimero'),'nero_g':((42,44,48),.10,.4,.25,'polimero'),'rosso_g':((150,44,36),.10,.3,.25,'polimero'),'giallo_g':((196,162,44),.10,.3,.25,'polimero'),'colla':((206,196,120),.10,.1,.7,'polimero'),'azzurro_g':((78,120,156),.10,.3,.3,'polimero')})
def tappo(m,y,leva='acciaio_medio',l=3.0):
    """innesco, leva e anello"""
    m.cil((0,y+.28,0),1.1,.56,'acciaio_nero','y',12); m.b((0,y+.75,0),(.95,.5,.9),'acciaio'); m.cil((0,y+.75,0),.36,1.25,'acciaio_medio','x',8)
    m.b((.0,y+1.05,.1),(.62,.16,1.3),leva); m.b((0,y+.72,.82),(.62,.72,.15),leva,(18,0,0)); m.b((0,y+.35-l/2,1.32),(.62,l,.15),leva,(-4,0,0))
    with m.osso('anello',(-.75,y+.75,0)):
        m.cil((-.78,y+.75,0),.16,.5,'acciaio_chiaro','x',8)
        for a in range(0,360,40): r=(math.cos(a*D)*.62,math.sin(a*D)*.62); m.b((-1.02,y+.75+r[1]-.45,r[0]),(.13,.13,.5),'acciaio_chiaro',(-a-90,0,0),bordo=False)
def sfera(m,r,mat,cy=0,k=1.0,n=7):
    for i in range(n): y=-r+(i+.5)*2*r/n; m.cil((0,cy+y*k,0),2*math.sqrt(max(.05,r*r-y*y)),2*r/n*k+.01,mat,'y',12)
def lattina(m,mat,h=3.6,d=2.1,fasce=()):
    m.cil((0,0,0),d,h,mat,'y',12); m.cil((0,h/2-.1,0),d+.1,.2,'acciaio_medio','y',12); m.cil((0,-h/2+.1,0),d+.1,.2,'acciaio_medio','y',12); [m.cil((0,y,0),d+.05,s,c,'y',12) for y,s,c in fasce]
def fori(m,y,d,n=8,s=.3): [m.b((math.sin(a)*d/2,y,math.cos(a)*d/2),(s,s,.05),'nero',(0,a/D,0),bordo=False) for a in [2*math.pi*(i+.5)/n for i in range(n)]]
def g_frag(m):
    sfera(m,1.42,'verde_g',-.2,1.12)
    for y in(-.95,-.2,.55): m.cil((0,y,0),2*math.sqrt(max(.1,1.42**2-((y+.2)/1.12)**2))+.05,.09,'nero','y',12)
    for a in range(0,360,45):
        for y,r in((-.58,1.41),(.17,1.41)): m.b((math.sin(a*D)*r,y,math.cos(a*D)*r),(.8,.55,.16),'verde_g',(0,a,0))
    m.cil((0,.95,0),1.55,.26,'giallo_g','y',12); tappo(m,1.35,'verde_g',2.6)
def g_impact(m):
    sfera(m,1.3,'nero_g',-.1); m.cil((0,-.1,0),2.72,.5,'rosso_g','y',12); [m.b((math.sin(a*D)*1.3,-.1,math.cos(a*D)*1.3),(.36,.9,.2),'acciaio_medio',(0,a,0)) for a in range(0,360,60)]; m.cil((0,-1.45,0),1.1,.4,'acciaio','y',12); m.cil((0,-1.7,0),.6,.2,'rosso','y',12); tappo(m,1.1,'acciaio',2.3)
def g_carica(m):
    """esplosivo al plastico: due panetti legati col nastro, ricevitore con antenna sul lato che guarda il giocatore (+z); il retro (-z) si appoggia"""
    MAT.setdefault('pongo',((206,190,150),.10,.12,.10,'polimero')); MAT.setdefault('involucro',((98,106,66),.12,.18,.22,'polimero')); MAT.setdefault('nastro_n',((34,35,38),.08,.10,.22,'polimero')); MAT.setdefault('schermo',((92,168,120),.02,.05,.3,'piatto')); MAT.setdefault('spia_r',((255,44,34),0,0,0,'luce') if 'luce_b' in MAT and False else ((255,44,34),.02,.05,.3,'piatto'))
    with m.osso('carica',(0,0,0)):
        for y in(.85,-.85): m.b((0,y,0),(4.7,1.55,1.5),'involucro'); [m.b((s*2.42,y,0),(.26,1.35,1.3),'pongo') for s in(1,-1)]; m.b((-1.35,y,.77),(1.2,.5,.06),'giallo_g',bordo=False)
        for x in(-2.0,1.75): m.b((x,0,0),(.55,3.5,1.66),'nastro_n')
        m.b((.35,.15,1.05),(2.1,2.0,.75),'nero_g'); m.b((.35,.62,1.44),(1.5,.62,.08),'schermo',bordo=False); [m.b((-.12+i*.32,-.22-j*.34,1.46),(.22,.22,.10),'acciaio_medio',bordo=False) for i in range(3) for j in range(2)]
        m.cil((1.22,1.75,1.05),.18,1.7,'acciaio_nero','y',8); m.b((1.22,2.62,1.05),(.28,.18,.28),'rosso_g')
        for a,b,c in(((-.95,.55,.95),(1.1,.16,.16),'rosso'),((-1.45,.05,.95),(.16,1.1,.16),'rosso'),((-.95,-.35,.98),(1.0,.16,.16),'giallo_g'),((-1.05,-.75,.95),(.16,.9,.16),'azzurro_g')): m.b(a,b,c,bordo=False)
        m.cil((-1.45,-.85,.9),.42,.9,'acciaio_medio','x',8)
    m.genitore['spia']='carica'
    with m.osso('spia',(1.12,-.45,1.46)): m.b((1.12,-.45,1.46),(.3,.3,.14),'spia_r',bordo=False)
def g_smoke(m): lattina(m,'grigio_g',3.6,2.1,((.9,.5,'bianco'),(-.9,.28,'bianco'))); fori(m,1.45,2.1); fori(m,-1.45,2.1,6); tappo(m,1.75,'acciaio_medio',3.0)
def g_flash(m):
    m.cil((0,0,0),1.5,3.2,'nero_g','y',12); [m.cil((0,y,0),2.1,.55,'acciaio_medio','y',6) for y in(1.35,-1.35)]
    for a in range(0,360,45):
        for y in(-.65,0,.65): m.b((math.sin(a*D)*.76,y,math.cos(a*D)*.76),(.32,.36,.05),'nero',(0,a,0),bordo=False)
    m.cil((0,0,0),1.56,.14,'azzurro_g','y',12); tappo(m,1.55,'acciaio',2.8)
def g_fire(m): lattina(m,'rosso_g',3.4,2.1,((.75,.35,'giallo_g'),(-.2,.9,'nero_g'))); m.b((0,-.2,-1.09),(.7,.7,.06),'arancio',(0,0,45),bordo=False); [m.b((math.sin(a*D)*1.06,-1.1,math.cos(a*D)*1.06),(.3,.8,.14),'rosso_g',(0,a,0)) for a in range(0,360,45)]; tappo(m,1.65,'acciaio_nero',2.9)
def g_gas(m): lattina(m,'verde_g',3.6,2.1,((.95,.35,'giallo_g'),(.45,.2,'giallo_g'),(-1.0,.3,'giallo_g'))); fori(m,1.45,2.1); m.b((0,-.3,-1.07),(.8,.8,.06),'giallo_g',bordo=False); m.b((0,-.3,-1.1),(.36,.36,.06),'nero',(0,0,45),bordo=False); tappo(m,1.75,'verde_g',3.0)
# id: nome, disegno, descrizione, costo, comportamento (secondi, blocchi), voci per il libro
GRANATE={
 'gr_frag':("Harlan MK-4 Frag Grenade",g_frag,"Bounces, then bursts into shrapnel after 3 seconds.",{I:2,'gunpowder':3,NU:3},{'kind':'frag','fuse':3.0,'radius':3.2,'shrapnel':9,'reach':8},[["Damage",.85],["Radius",.7],["Bounce",.6]]),
 'gr_impact':("Volkov IG-5 Impact Grenade",g_impact,"Explodes on the first thing it touches.",{I:2,'gunpowder':3,RE:2},{'kind':'impact','fuse':6.0,'radius':2.5,'shrapnel':6,'reach':5},[["Damage",.65],["Radius",.5],["Bounce",.05]]),
 'gr_sticky':("Norden PX-4 Plastic Explosive",g_carica,"Press it on a wall, floor or ceiling. It waits for a Remote Detonator, then opens a breach.",{'gunpowder':5,'slime':1,'polymer':1,'circuit_board':1},{'kind':'charge','radius':4.0,'shrapnel':14,'reach':8,'breaks':True,'limit':16},[["Damage",1.0],["Radius",.85]]),
 'gr_smoke':("Norden SM-2 Smoke Grenade",g_smoke,"Thick smoke for 14 seconds. Monsters inside lose their bearings.",{I:1,CO:3,'paper':2,'gunpowder':1},{'kind':'smoke','fuse':1.8,'radius':4.5,'lasts':14},[["Damage",.05],["Radius",.95],["Duration",.95]]),
 'gr_flash':("Kessler FB-7 Flashbang",g_flash,"Blinds whoever is looking at it, stuns monsters. Turn away!",{I:1,'gunpowder':2,GL:1,QZ:1},{'kind':'flash','fuse':1.6,'radius':14},[["Damage",.05],["Radius",.9],["Duration",.4]]),
 'gr_fire':("Ravelin IN-3 Incendiary",g_fire,"Bursts into flames that burn for 9 seconds. Water puts it out.",{I:1,CO:3,'gunpowder':2,GL:1},{'kind':'fire','fuse':2.6,'radius':3.4,'lasts':9},[["Damage",.6],["Radius",.7],["Duration",.65]]),
 'gr_gas':("Varga TG-4 Gas Grenade",g_gas,"Toxic cloud for 12 seconds. A gas mask or a hazmat hood protects you.",{I:1,'gunpowder':1,'rotten_flesh':2,'green_dye':1},{'kind':'gas','fuse':1.8,'radius':4.0,'lasts':12},[["Damage",.45],["Radius",.8],["Duration",.85]]),
}
SCALA_G=1.0
def modello_granata(k):
    m=Modello(k); GRANATE[k][1](m); m.info.update(classe='granata',id=k); m.pivot.setdefault('mano_s',(0,0,0)); smussa(m,.12,.4); return m
# la mano sinistra parte fuori campo e arriva all'anello
SIN=dict(d=(.05,-1.15,.35),dd=(-.30,.42,-.86),s=(-7.5,-8.5,2.5),ds=(.80,.36,-.48))
def pose_g(): return {'fp':cam2arma((8,24,-6),(4.3,-3.3,-9.4),SCALA_G),'tp':tp((0,-1.6,-1.2),s=1.0)}
TIRO=1.15   # durata dell'animazione; la granata parte a LASCIA secondi
LASCIA=.62
def lancio():
    z=(0,0,0); an=np.array([-1.0,2.1,.1])-np.array(SIN['s'])   # posizione dell'anello rispetto alla mano sinistra a riposo
    p=lambda a=0,b=0,c=0:tuple(an+np.array([a,b,c])+np.array([-1.75,-.55,-.15])); A={}
    A['rinculo']={'pos':[(0,z),(.12,(-2.4,1.3,.5)),(.28,(-2.4,1.3,.5)),(.44,(1.8,3.4,3.4)),(.54,(1.4,3.6,2.2)),(.64,(-1.6,1.2,-2.4)),(.78,(-2.8,-4.2,-1.8)),(.92,(-1.0,-8.0,1.0)),(1.15,z)],
                  'rot':[(0,z),(.12,(4,-10,10)),(.28,(6,-12,12)),(.44,(48,4,-6)),(.54,(40,4,-6)),(.64,(-30,-6,4)),(.78,(-62,-8,8)),(.92,(-30,0,0)),(1.15,z)]}
    A['mano_s']={'pos':[(0,z),(.13,p()),(.24,p()),(.32,p(-3.0,-.9,-1.6)),(.41,p(-6.0,-9.5,-5.0)),(.56,p(-6.5,-12.0,-3.0)),(.8,z),(1.15,z)]}; return A,TIRO
TP_LANCIO={'rightarm':[(0,(0,0,0)),(.2,(-24,-30,0)),(.38,(-95,20,20)),(.47,(-105,18,18)),(.56,(-30,-10,0)),(.68,(22,-18,0)),(1,(0,0,0))],'leftarm':[(0,(0,0,0)),(.1,(-62,38,0)),(.22,(-66,40,0)),(.36,(-40,-6,0)),(.56,(-20,-10,0)),(1,(0,0,0))]}
def stato_g(m,Gc,a=(0,0,0)): return stato(m,Gc,off_s=a,pr=SIN)
def anim_giocatore():
    """posa e lancio, uguali per tutte le granate"""
    import braccia as B; m=modello_granata('gr_frag'); P=pose_g(); vp=B.presa; B.presa=lambda _m:SIN
    try:
        C=B.posa_base(m,P)[3]; A,L=lancio(); S=B.seq(m,P,A,L,passo=.06); an=anim_delta(S,L,False,TP_LANCIO)
    finally: B.presa=vp
    return C,an,S
# ---------------------------------------------------------------- file del pacchetto
def geo_lancio(m,k):
    """modello dell'entita' in volo: senza anello, centrato sul bordo inferiore della scatola di collisione"""
    n=Modello(k); n.W=m.W; n.tex=m.tex; n.cubi=[q for q in m.cubi if q.bone!='anello']; g=esporta_geo(n,f"geometry.arsenale.{k}_lanciata"); G=g['minecraft:geometry'][0]; c=[]
    for b in G['bones']: c+=b.get('cubes',[])
    for q in c:
        for f in('origin','pivot'):
            if f in q: q[f][1]=r4(q[f][1]-ALT+2)
    G['bones']=[{"name":"gira","pivot":[0,2,0],"cubes":c}]; G['description'].update(visible_bounds_width=1.5,visible_bounds_height=1.5,visible_bounds_offset=[0,.25,0]); return g
def scrivi_granate(BP,RP,J,PNG,oggetto,icona,lang,attaccabile,presa_anim,giocatore,A_,ZERO):
    C,an,_S=anim_giocatore(); m0=modello_granata('gr_frag'); mod={}
    from corsa import corsa; giocatore('granata',{'presa':presa_anim(m0,pose_g(),C),'lancio':an,**corsa(m0,pose_g(),SIN)[0]}); f=lambda *L:{str(t) if t else "0.0":v for t,v in L}
    for k,(nome,_d,testo,_c,cfg,_v) in GRANATE.items():
        if cfg['kind']=='charge': continue   # esplosivi.py
        m=modello_granata(k); cuoci(m,26,256); mod[k]=m; P=pose_g()
        ps={'fp':{"loop":True,"bones":{"radice":A_(P['fp'])}},'tp':{"loop":True,"bones":{"radice":A_(P['tp'])}}}
        pz={'riposo':{"loop":True,"bones":{"rinculo":{"scale":[1.0,1.0,1.0]}}},'ricarica':{"loop":"hold_on_last_frame","animation_length":1.4,"bones":{
            "anello":{"position":f((0,[0,0,0]),(.24,[0,0,0]),(.33,[3.4,-.4,-.6]),(.42,[5.5,-3,-.5])),"scale":f((0,[1,1,1]),(.40,[1,1,1]),(.43,[0,0,0]),(1.4,[0,0,0]))},
            "rinculo":{"scale":f((0,[1,1,1]),(LASCIA-.02,[1,1,1]),(LASCIA,[0,0,0]),(1.02,[0,0,0]),(1.2,[1,1,1]))}}}}
        attaccabile(k,m,ps,pz,'granata'); lang.append((f"item.arsenale.{k}.name",nome)); PNG(f"{RP}/textures/items/arsenale/{k}.png",icona(m,euler(0,0,-20)@euler(16,0,0)@euler(0,150,0)))
        oggetto(k,{"minecraft:max_stack_size":16,"minecraft:hand_equipped":True,"minecraft:tags":{"tags":["arsenale:braccia"]},"minecraft:interact_button":"action.arsenale.lancia","minecraft:use_modifiers":{"use_duration":72000,"movement_modifier":1.0,"emit_vibrations":False},"minecraft:cooldown":{"category":"arsenale:granata","duration":1.3,"type":"use"}})
        e=f"arsenale:{k}_lanciata"; lang.append((f"entity.{e}.name",nome))
        J(f"{BP}/entities/{k}_lanciata.json",{"format_version":"1.21.0","minecraft:entity":{"description":{"identifier":e,"is_spawnable":False,"is_summonable":True},
          "component_groups":{"arsenale:ferma":{"minecraft:physics":{"has_gravity":False,"has_collision":False}}},
          "components":{"minecraft:type_family":{"family":["inanimate","arsenale_granata"]},"minecraft:collision_box":{"width":.24,"height":.24},"minecraft:physics":{"has_gravity":True,"has_collision":True},"minecraft:pushable":{"is_pushable":False,"is_pushable_by_piston":False},
            "minecraft:damage_sensor":{"triggers":[{"cause":"all","deals_damage":"no"}]},"minecraft:fire_immune":{},"minecraft:conditional_bandwidth_optimization":{}},
          "events":{"arsenale:ferma":{"add":{"component_groups":["arsenale:ferma"]}}}}})
        J(f"{RP}/entity/{k}_lanciata.entity.json",{"format_version":"1.10.0","minecraft:client_entity":{"description":{"identifier":e,"materials":{"default":"entity_alphatest"},"textures":{"default":f"textures/entity/arsenale/{k}"},"geometry":{"default":f"geometry.arsenale.{k}_lanciata"},"render_controllers":["controller.render.default"],
          "animations":{"gira":"animation.arsenale.granata.gira"},"scripts":{"initialize":["variable.gira = 0.0;"],"pre_animation":["variable.gira = variable.gira + math.min(q.ground_speed * 90.0 + (q.is_on_ground ? 0.0 : 260.0), 900.0) * q.delta_time;"],"animate":["gira"],"scale":"1.25"}}}})
        J(f"{RP}/models/entity/arsenale/{k}_lanciata.geo.json",geo_lancio(m,k))
    J(f"{RP}/animations/arsenale_granate.animation.json",{"format_version":"1.8.0","animations":{"animation.arsenale.granata.gira":{"loop":True,"bones":{"gira":{"rotation":["variable.gira",0.0,"variable.gira * 0.35"]}}}}})
    return mod
if __name__=='__main__':
    # immagine per il README: i sei tipi e il lancio in prima persona
    import sys; from vedi_braccia import *; T=[]
    for k in [x for x in GRANATE if GRANATE[x][4]['kind']!='charge']:
        m=modello_granata(k); cuoci(m,26,256); t=Tela(366,300,3); t.disegna(m,M4(euler(14,0,0)@euler(0,150,0),(0,-.15,0)),orto=43); im=t.fine((104,112,122))[...,::-1].copy(); n=GRANATE[k][0]; (w,_h),_b=cv2.getTextSize(n,0,.5,1); cv2.putText(im,n,((366-w)//2,284),0,.5,(245,245,245),1,cv2.LINE_AA); T.append(im)
    C,an,S=anim_giocatore(); m=modello_granata('gr_frag'); cuoci(m,26,256); F=[]
    for t0 in(0,.2,.49,.66):
        x=min(S,key=lambda q:abs(q[0]-t0)); n=Modello('n'); n.__dict__.update(m.__dict__)
        if t0>.4: n.cubi=[q for q in m.cubi if q.bone!='anello']
        F.append(scena(n if x[0]<LASCIA else m,x[2] if x[0]<LASCIA else M4(None,(0,0,50)),x[3],x[4]))
    r1=np.hstack(T); r2=np.hstack(F); r2=cv2.resize(r2,(r1.shape[1],round(r2.shape[0]*r1.shape[1]/r2.shape[1])),interpolation=cv2.INTER_AREA); cv2.imwrite(sys.argv[1] if len(sys.argv)>1 else '/tmp/gr.png',np.vstack([r1,r2]))
