"""Parti dei fucili: modelli delle icone, costi e ricette dei due banchi."""
from pezzi import *; from dati import *
RGx=lambda y=112,x=12,z=-32: euler(0,0,z)@euler(x,0,0)@euler(0,y,0)
def d_canna(m): canna(m,0,-7,7,1.6); m.cil((0,0,5.5),2.3,2.4,'acciaio',n=12); m.cil((0,0,-6),2.0,.8,'acciaio_medio',n=12)
def d_corta(m): canna(m,0,-3.4,3.2,1.5); m.cil((0,0,2.3),2.4,1.8,'acciaio',n=12); m.b((0,-1.3,1.6),(.9,1.0,1.4),'acciaio'); m.cil((0,0,-2.9),1.9,.6,'acciaio_medio',n=12)
def d_pesante(m):
    canna(m,0,-8,8,2.3); m.cil((0,0,6.3),3.1,3.2,'acciaio',n=12)
    for z in(-3.6,-2.4,-1.2,0,1.2,2.4): m.cil((0,0,z),2.75,.34,'acciaio_medio',n=12)
    freno(m,0,-8.4,3.0,3.2)
def d_castello(m):
    m.bb((-1.1,-1.2,-5),(1.1,1.5,5),'acciaio'); m.bb((-1.2,-3.0,-4.4),(1.2,-1.2,-1.4),'acciaio'); m.bb((-1.0,-1.9,-1.4),(1.0,-1.2,4.6),'acciaio_medio')
    m.slitta(0,1.5,-5,5,1.5,'acciaio_nero'); m.bb((1.1,.1,-3.4),(1.14,1.0,.4),'nero',facce=['east']); m.bb((-1.14,.1,-3.4),(-1.1,1.0,.4),'nero',facce=['west']); guardia(m,-1.2,2.2,-1.7,2.0,.8,'acciaio_medio')
    for z in(-4.3,1.4,4.1): m.vite(1.1,-.4,z,.7)
def d_telaio(m):
    m.bb((-1.0,-.2,-5),(1.0,1.3,3.6),'polimero'); m.bb((-.7,1.3,-4.7),(.7,1.6,3.2),'acciaio_medio'); guardia(m,-2.8,.8,-.1,2.1,.8,'polimero'); impugnatura(m,4.6,1.6,2.5,-16,'polimero','zigrino',o=(0,.1,1.5))
    m.slitta(0,-.65,-4.8,-2.8,1.3,'polimero'); m.vite(1.0,.5,.8,.6); m.vite(1.0,.5,-3.6,.5)
def d_mec(m): m.bb((-1,-.3,-3.6),(1,2,3.2),'acciaio_medio'); m.vite(1,.9,2.2,.7); m.vite(1,.9,-2.6,.7); guardia(m,-2.4,1.4,-.2,2.4,.8,'acciaio'); m.b((0,-1.1,-.4),(.5,1.8,.5),'ottone',(-14,0,0)); [m.cil((0,2.5,-2+i*.5),1.0,.25,'cromo',n=8) for i in range(8)]
def d_otturatore(m):
    m.cil((0,0,.6),2.4,8.2,'acciaio_medio',n=12); m.cil((0,0,-4.3),1.7,1.8,'cromo',n=12); m.bb((-.5,1.0,-2.2),(.5,1.75,2.2),'acciaio'); m.bb((-1.24,-.4,-1.6),(1.24,.5,2.2),'nero',facce=['east','west'])
    for a in range(0,360,60): r=euler(0,0,a)@np.array([0,.9,0]); m.b((r[0],r[1],-5.0),(.42,.5,.7),'cromo',(0,0,a))
    m.b((2.0,.2,2.6),(1.9,.5,.5),'acciaio_nero'); m.cil((3.1,.2,2.6),1.0,1.0,'acciaio_nero',n=12); m.cil((0,0,5.1),1.5,1.0,'acciaio_nero',n=12)
def d_cilindro(m):
    m.cil((0,0,0),4.8,4.6,'acciaio_chiaro',n=12); m.cil((0,0,-2.6),1.3,.7,'acciaio_medio',n=12)
    for i in range(6): r=euler(0,0,60*i)@np.array([0,1.45,0]); m.cil((r[0],r[1],-2.33),1.15,.06,'nero',n=12); m.cil((r[0],r[1],2.4),1.25,.3,'ottone',n=12); q=euler(0,0,60*i+30)@np.array([0,2.36,0]); m.b((q[0],q[1],-.7),(.7,.14,2.6),'nero',(0,0,60*i+30))
def d_caricatore(m):
    caricatore_polimero(m,0,3.4,n=6,l=1.15,w=1.6,p=2.9)
    for i,y in enumerate((3.75,)): m.cil((0,y,.05),.72,2.5,'ottone',n=12); m.cil((0,y,-1.35),.5,.7,'rame',n=8)
def d_tamburo(m):
    m.cil((0,-1.2,0),6.6,2.6,'acciaio_nero','x',12); m.cil((0,-1.2,0),5.2,2.9,'acciaio_medio','x',12); m.cil((0,-1.2,0),1.5,3.2,'acciaio','x',12); m.bb((-.8,1.6,-1.6),(.8,4.0,1.6),'acciaio_nero')
    for i in range(8): r=euler(45*i,0,0)@np.array([0,2.05,0]); m.cil((0,r[1]-1.2,r[2]),.7,3.0,'ottone','x',8)
    m.cil((0,4.25,0),.66,2.6,'ottone',n=12)
def d_motore(m):
    m.cil((0,0,1.0),5.4,6.4,'acciaio_nero',n=12); m.cil((0,0,-2.6),4.4,1.0,'acciaio_medio',n=12); m.cil((0,0,-4.0),1.5,2.2,'cromo',n=12); m.cil((0,0,4.5),4.2,.8,'acciaio_medio',n=12)
    for i in range(10): r=euler(0,0,36*i)@np.array([0,2.72,0]); m.b((r[0],r[1],1.0),(.42,.3,4.6),'rame',(0,0,36*i))
    for i in range(8): r=euler(0,0,45*i)@np.array([0,1.5,0]); m.b((r[0],r[1],-4.5),(.55,.8,.8),'ottone',(0,0,45*i))
    m.cil((0,0,-4.5),2.6,.7,'ottone',n=12); m.bb((-1.2,2.5,1.6),(1.2,3.7,3.8),'arancio'); m.bb((-1.6,-3.4,-.8),(1.6,-2.4,3.2),'acciaio')
def d_imp(m): impugnatura(m,5.2,1.7,2.8,-16,'legno','legno_zigrino'); m.vite(.9,-1.2,.3,.5,'ottone')
def d_calcio_l(m): calcio_legno(m,1,0,11,'legno')
def d_calcio_t(m): calcio_telescopico(m,1,0,8,'polimero'); m.cil((0,1,-1.4),1.35,3.0,'acciaio_medio',n=12)
def d_reflex(m): m.slitta(0,-1.0,-2.4,2.4,1.3,'acciaio_nero'); punto_rosso(m,-.55,0)
def d_scope(m): cannocchiale(m,0,0,11,1.5,'acciaio_nero',2.4); m.cubi=[q for q in m.cubi if q.bone!='ottica']
def d_silenz(m): silenziatore(m,0,4.5,2.4,9.5); m.cil((0,0,5.1),1.5,1.4,'acciaio_medio',n=12)
def d_kevlar(m):
    for i in range(4): m.b((0,-1.5+i*.9,0),(7.4-i*.3,.8,5.2-i*.2),'stoffa_kevlar',(0,(-1)**i*2,0))
    m.cil((0,2.6,0),1.7,6.8,'stoffa_kevlar','x',12); m.b((0,.1,-2.75),(1.4,3.4,.12),'corda')
def d_piastra(m): m.b((0,1.2,0),(6.6,6.4,1.5),'acciaio_medio'); m.b((0,-3.0,0),(5.2,2.4,1.5),'acciaio_medio'); m.b((0,.4,-.85),(4.6,5.2,.3),'polimero_verde'); [m.b((x,y,-.95),(.7,.7,.3),'acciaio_chiaro',(0,0,45)) for x in(-2.7,2.7) for y in(3.6,-1.4)]; m.b((0,.4,-1.02),(2.6,.9,.08),'arancio')
def d_tubo(m): m.cil((0,0,0),2.6,5.0,'polimero',n=12); m.cil((0,0,-2.9),3.1,1.0,'acciaio_nero',n=12); m.cil((0,0,-3.42),2.4,.08,'lente_nv',n=12); m.cil((0,0,2.8),2.2,.8,'gomma',n=12); m.b((0,1.5,.2),(1.0,.7,1.6),'polimero'); m.cil((0,2.0,.2),.7,.4,'rame','y',12)
MAT['stoffa_kevlar']=((176,150,70),.12,.10,.08,'stoffa'); MAT['lente_nv']=((70,190,110),0,0,.9,'lente')
# ---- materiali: si lavorano prima delle parti
MAT.update({'acciaio_l':((120,128,140),.10,.45,.55,'metallo'),'ottone_l':((172,124,58),.10,.35,.65,'metallo'),'titanio':((158,170,190),.08,.40,.70,'metallo'),'titanio_g':((128,120,132),.30,.50,.30,'metallo'),'polvere_f':((44,44,48),.34,.10,.08,'polimero'),'polimero_l':((50,52,58),.10,.20,.45,'polimero'),'pcb':((34,104,62),.10,.10,.35,'polimero'),'oro_l':((226,184,74),.05,.2,.7,'metallo'),'roccia':((112,104,100),.34,.10,.05,'polimero')})
def lingotto(m,mat,y=0,x=0,z=0,k=1.0):
    m.b((x,y,z),(7.2*k,1.0,3.2*k),mat); m.b((x,y+.85,z),(6.6*k,.8,2.6*k),mat); m.b((x,y+1.5,z),(6.0*k,.6,2.0*k),mat); m.b((x,y+1.8,z),(3.4*k,.08,.95*k),'acciaio_nero' if mat=='acciaio_l' else mat)
def d_mescola(m):
    rn=np.random.default_rng(4)
    for i in range(46): a=rn.random()*6.28; q=rn.random()**.7*3.1; h=max(0,2.6-q*.85); m.b((math.cos(a)*q,rn.random()*h,math.sin(a)*q),tuple(rn.uniform(.7,1.5,3)),'polvere_f' if i%3 else 'acciaio_l',tuple(rn.uniform(-40,40,3)))
    m.b((0,0,0),(5.4,.8,5.4),'polvere_f',(0,20,0)); m.b((0,.5,0),(4.0,1.4,4.0),'polvere_f',(0,50,0))
def d_acciaio(m): lingotto(m,'acciaio_l',0,0,1.4); lingotto(m,'acciaio_l',0,0,-2.1); lingotto(m,'acciaio_l',2.3,.3,-.3)
def d_ottone_l(m): lingotto(m,'ottone_l',0,0,1.4); lingotto(m,'ottone_l',0,.5,-2.1)
def d_titanio(m): lingotto(m,'titanio',0,0,0,1.15); m.b((0,2.02,0),(1.5,.1,.5),'acciaio_nero',bordo=False); m.b((0,2.02,0),(.45,.1,1.3),'acciaio_nero',bordo=False)
def d_titanio_g(m):
    rn=np.random.default_rng(9); m.b((0,0,0),(4.4,3.2,3.8),'roccia',(12,30,8)); m.b((1.5,.6,-.6),(2.8,2.6,3.0),'roccia',(-18,12,24)); m.b((-1.6,-.4,.5),(2.6,2.4,3.0),'roccia',(20,-24,-14)); m.b((.2,1.4,.2),(2.8,1.8,2.6),'titanio_g',(8,44,-16))
    for p,q,a in(((-1.9,.7,-1.6),1.5,(20,30,40)),((.6,.3,-2.2),1.7,(-24,14,30)),((2.6,.9,-1.7),1.3,(30,50,10)),((-.6,1.9,-.9),1.4,(14,-30,24)),((1.6,2.0,.2),1.2,(40,10,-30)),((-1.0,-1.0,-1.9),1.2,(10,44,20))): m.b(p,(q,q*.8,q*.9),'titanio',a)
def d_polimero(m):
    for i,(x,a) in enumerate(((0,0),(.4,5),(-.3,-4),(.2,3))): m.b((x,i*.85,0),(6.8,.62,5.2),'polimero_l',(0,a,0))
    m.b((.2,2.92,0),(2.6,.06,1.0),'bianco',(0,3,0),bordo=False)
def d_carbonio(m):
    m.b((0,0,0),(7.0,.5,5.4),'polimero_l')
    for i in range(7):
        for j in range(5): m.b((-3+i,.32,-2.16+j*1.08),(1.0,.2,1.08),'carbonio' if (i+j)%2 else 'acciaio_nero',bordo=True)
    m.cil((-3.4,.95,0),1.5,5.5,'carbonio','z',12); m.cil((-3.4,.95,0),.8,5.6,'polimero','z',12)
def d_scheda(m):
    m.b((0,0,0),(7.0,.35,5.0),'pcb'); m.b((.6,.42,.2),(2.3,.5,2.3),'nero'); m.b((.6,.70,.2),(1.5,.06,.4),'bianco',bordo=False)
    for i in range(5): [m.b((-.3+i*.45,.27,.2+s*1.35),(.2,.2,.5),'oro_l',bordo=False) for s in(1,-1)]
    m.b((-2.3,.5,1.2),(1.3,.7,.9),'nero'); m.cil((-2.4,.75,-1.3),1.0,1.2,'blu_o' if 'blu_o' in MAT else 'nero','y',12); m.cil((-2.4,1.38,-1.3),.9,.06,'acciaio_chiaro','y',12); m.b((2.8,.42,-1.4),(.6,.5,1.2),'rosso'); m.b((2.7,.36,1.3),(.8,.4,.8),'arancio')
    [m.b((-2.9+i*.72,.2,-2.42),(.42,.1,.5),'oro_l',bordo=False) for i in range(9)]; [m.b((x,.2,z),(l,.06,.14),'oro_l',bordo=False) for x,z,l in((-1.2,.9,1.6),(-1.3,-.5,1.8),(2.2,.4,1.0),(1.8,-1.9,2.2))]
def d_bossoli(m):
    for i,(x,z) in enumerate(((-2.2,-.8),(0,-1.4),(2.2,-.8),(-1.1,1.0),(1.1,1.0))): m.cil((x,1.7,z),1.7,3.4,'ottone_l','y',12); m.cil((x,.1,z),1.95,.36,'ottone_l','y',12); m.cil((x,3.44,z),1.2,.1,'nero','y',12)
def d_nuclei(m):
    for x,z in((-2.0,-.7),(0,-1.3),(2.0,-.7),(-1.0,1.0),(1.0,1.0)):
        m.cil((x,.9,z),1.6,1.8,'rame_l','y',12)
        for i in range(6): m.cil((x,2.0+i*.34,z),1.55*(1-(i/6.4)**2),.36,'rame_l','y',12)
def d_inneschi(m):
    m.b((0,0,0),(7.2,.8,5.2),'polimero_l'); m.b((0,.5,0),(6.6,.3,4.6),'nero',bordo=False)
    for i in range(5):
        for j in range(3): x,z=-2.5+i*1.25,-1.5+j*1.5; m.cil((x,.85,z),.95,.5,'cromo' if (i+j)%4 else 'ottone_l','y',12); m.cil((x,1.14,z),.42,.1,'rosso','y',8)
MAT.setdefault('rame_l',((190,104,66),.08,.3,.6,'metallo'))
RM_=euler(24,0,0)@euler(0,-34,0)
# id: nome, disegno, vista, descrizione, costo
I,CU,AU,NU,RE,CO,PL,GL,QZ,LE,WO,IB,RB,DI='iron','copper','gold','nugget','redstone','coal','planks','glass','quartz','leather','wool','iron_block','redstone_block','diamond'
ST,BR,PM,CF,TI,CB='steel_ingot','brass_ingot','polymer','carbon_fiber','titanium_ingot','circuit_board'
COMPONENTI={
 'steel_blend':("Steel Blend",d_mescola,RM_,"Iron and carbon. Smelt it in a furnace to get steel.",{I:2,CO:2}),
 ST:("Steel Ingot",d_acciaio,RM_,"The base of every firearm. Smelted from Steel Blend.",{'steel_blend':1}),
 BR:("Brass Ingot",d_ottone_l,RM_,"Copper alloy for cylinders, drums and fittings.",{CU:2,NU:1}),
 PM:("Polymer Sheet",d_polimero,RM_,"Light and tough. For frames, magazines and grips.",{'dried_kelp':2,CO:1}),
 CF:("Carbon Fiber",d_carbonio,RM_,"Woven sheet, stronger than steel and far lighter.",{CO:3,'string':2,PM:1}),
 'raw_titanium':("Raw Titanium",d_titanio_g,euler(14,0,0)@euler(0,150,0),"Sometimes found while mining iron ore, more often in deepslate.",{}),
 TI:("Titanium Ingot",d_titanio,RM_,"For the parts that take the most stress. Smelted from Raw Titanium.",{'raw_titanium':1}),
 CB:("Circuit Board",d_scheda,RM_,"Drives electronic sights, lasers and motors.",{RE:2,AU:1,CU:1,PM:1}),
 'short_barrel':("Short Barrel",d_corta,RGx(),"Machined tube for handguns and compact weapons.",{ST:1}),
 'canna':("Steel Barrel",d_canna,RGx(),"Rifled barrel, the heart of most weapons.",{ST:2}),
 'heavy_barrel':("Heavy Barrel",d_pesante,RGx(),"Thick barrel with a muzzle brake for powerful rounds.",{ST:3,TI:1}),
 'polymer_frame':("Polymer Frame",d_telaio,RGx(z=-8),"Light frame for modern handguns and PDWs.",{PM:2,ST:1}),
 'steel_receiver':("Steel Receiver",d_castello,RGx(z=-14),"Solid body that holds every other part together.",{ST:3,RE:1}),
 'meccanismo':("Trigger Assembly",d_mec,RGx(z=-8),"Trigger, spring and hammer.",{I:1,RE:1,NU:1}),
 'bolt_carrier':("Bolt Carrier Group",d_otturatore,RGx(),"Loads and locks each round.",{ST:2,NU:2}),
 'revolver_cylinder':("Revolver Cylinder",d_cilindro,RGx(140,14,-10),"Six chambers, perfectly aligned.",{ST:2,BR:1}),
 'box_magazine':("Box Magazine",d_caricatore,RGx(z=-10),"Spring-fed magazine.",{PM:1,NU:2}),
 'drum_magazine':("Drum Magazine",d_tamburo,RGx(128,14,-6),"High capacity for heavy fire.",{ST:2,BR:1,NU:3}),
 'rotary_motor':("Rotary Motor",d_motore,RGx(130,14,-10),"Spins the barrels of a minigun.",{TI:2,CB:1,RB:1,CU:4}),
 'impugnatura':("Weapon Grip",d_imp,RGx(z=-8),"Checkered grip for a firm hold.",{PL:2,CO:1,NU:1}),
 'wood_stock':("Wooden Stock",d_calcio_l,RGx(),"Classic walnut stock.",{PL:4,NU:2}),
 'tactical_stock':("Tactical Stock",d_calcio_t,RGx(),"Adjustable polymer stock.",{PM:2,I:1}),
 'reflex_sight':("Reflex Sight",d_reflex,RGx(140,14,-6),"Red dot for quick aiming.",{GL:1,CB:1,I:1}),
 'rifle_scope':("Rifle Scope",d_scope,RGx(),"Magnified optic for long range.",{GL:3,ST:1,BR:1,QZ:1}),
 'suppressor':("Suppressor",d_silenz,RGx(),"Quiets the shot.",{ST:2,WO:1}),
 'kevlar_fabric':("Kevlar Fabric",d_kevlar,RGx(150,24,0),"Tough woven cloth for body gear.",{WO:1,'string':2,PM:1}),
 'ballistic_plate':("Ballistic Plate",d_piastra,RGx(150,10,-8),"Stops bullets. Goes inside vests and helmets.",{ST:2,QZ:1}),
 'optic_tube':("Night Vision Tube",d_tubo,RGx(140,14,-10),"Turns faint light into a clear picture.",{GL:1,CB:1,CU:1}),

 'casings':("Brass Casings",d_bossoli,RM_,"Empty cases for every cartridge. Made in the Ammunition Lab.",{BR:1}),
 'bullet_cores':("Bullet Cores",d_nuclei,RM_,"Copper jacketed bullets, ready to be loaded. Made in the Ammunition Lab.",{I:1,CU:1}),
 'primers':("Primers",d_inneschi,RM_,"They light the powder. Made in the Ammunition Lab.",{RE:1,'gunpowder':1,NU:1}),
}
LABORATORIO=['casings','bullet_cores','primers']
MATERIE=['steel_blend',ST,BR,PM,CF,'raw_titanium',TI,CB]; RESA={'steel_blend':2,BR:2,PM:2,CF:2,CB:2,'casings':4,'bullet_cores':4,'primers':8}   # quanti se ne fanno alla volta
FORNACE={ST:'steel_blend',TI:'raw_titanium'}; TROVATI=['raw_titanium']
# materiali: nome, icona nel gioco, oggetti accettati (o finale del nome per le famiglie)
MATERIALI={I:("Iron Ingot","items/iron_ingot","iron_ingot"),CU:("Copper Ingot","items/copper_ingot","copper_ingot"),AU:("Gold Ingot","items/gold_ingot","gold_ingot"),NU:("Iron Nugget","items/iron_nugget","iron_nugget"),RE:("Redstone Dust","items/redstone_dust","redstone"),
 CO:("Coal","items/coal","coal|charcoal"),PL:("Planks","blocks/planks_oak","*_planks"),GL:("Glass","blocks/glass","glass"),QZ:("Nether Quartz","items/quartz","quartz"),'string':("String","items/string","string"),LE:("Leather","items/leather","leather"),WO:("Wool","blocks/wool_colored_white","*_wool"),
 IB:("Block of Iron","blocks/iron_block","iron_block"),RB:("Block of Redstone","blocks/redstone_block","redstone_block"),DI:("Diamond","items/diamond","diamond"),'gunpowder':("Gunpowder","items/gunpowder","gunpowder"),'paper':("Paper","items/paper","paper"),'red_dye':("Red Dye","items/dye_powder_red","red_dye"),'stick':("Stick","items/stick","stick"),'flint':("Flint","items/flint","flint"),'slime':("Slimeball","items/slimeball","slime_ball"),'rotten_flesh':("Rotten Flesh","items/rotten_flesh","rotten_flesh"),'green_dye':("Green Dye","items/dye_powder_green","green_dye"),'orange_dye':("Orange Dye","items/dye_powder_orange","orange_dye"),'yellow_dye':("Yellow Dye","items/dye_powder_yellow","yellow_dye"),'wheat':("Wheat","items/wheat","wheat"),'ender_pearl':("Ender Pearl","items/ender_pearl","ender_pearl"),'sugar':("Sugar","items/sugar","sugar"),'dried_kelp':("Dried Kelp","items/dried_kelp","dried_kelp"),'brown_mushroom':("Brown Mushroom","blocks/mushroom_brown","brown_mushroom"),'black_dye':("Black Dye","items/dye_powder_black_new","black_dye|ink_sac"),'obsidian':("Obsidian","blocks/obsidian","obsidian"),'prismarine_shard':("Prismarine Shard","items/prismarine_shard","prismarine_shard"),
 'lapis':("Lapis Lazuli","items/dye_powder_blue","lapis_lazuli"),'bone':("Bone","items/bone","bone"),'gold_block':("Block of Gold","blocks/gold_block","gold_block"),'copper_block':("Block of Copper","blocks/copper_block","copper_block"),'coal_block':("Block of Coal","blocks/coal_block","coal_block"),'quartz_block':("Block of Quartz","blocks/quartz_block_side","quartz_block"),'hay_block':("Hay Bale","blocks/hay_block_side","hay_block"),'prismarine':("Prismarine","blocks/prismarine_rough","prismarine"),'tnt':("TNT","blocks/tnt_side","tnt")}
SCHEDE_PARTI_VECCHIE=[("Materials",ST,[k for k in MATERIE if k not in FORNACE and k not in TROVATI]),("Barrels & Mechanisms",'canna',['short_barrel','canna','heavy_barrel','polymer_frame','steel_receiver','meccanismo','bolt_carrier','revolver_cylinder','box_magazine','drum_magazine','rotary_motor']),
 ("Grips & Stocks",'wood_stock',['impugnatura','wood_stock','tactical_stock']),("Optics & Gear Parts",'rifle_scope',['reflex_sight','rifle_scope','suppressor','kevlar_fabric','ballistic_plate','optic_tube']),("Ammunition",'muni_556',['muni_'+k for k in MUNI]),("Special Ammo",'amo_inc',[])]
C_,S_,H_,P_,R_,T_,B_,Y_,X_,D_,O_,G_,W_,K_,F_,Z_,Q_='canna','short_barrel','heavy_barrel','polymer_frame','steel_receiver','meccanismo','bolt_carrier','revolver_cylinder','box_magazine','drum_magazine','rotary_motor','impugnatura','wood_stock','tactical_stock','reflex_sight','rifle_scope','suppressor'
def _(*a): o={}; [o.__setitem__(x,o.get(x,0)+1) if isinstance(x,str) else o.update({x[0]:x[1]}) for x in a]; return o
ASSEMBLAGGIO={
 'flint':_(S_,T_,(W_,1),(BR,2),('flint',1)),'musket':_(H_,T_,(W_,2),(BR,2),(ST,1),('flint',1)),'tromb':_(C_,T_,W_,(BR,5),('flint',1)),'tri12':_((C_,3),R_,T_,G_,K_),'p57':_(C_,P_,T_,B_,G_,X_,CF),'hx64':_(C_,(P_,2),B_,T_,G_,D_,F_,O_),
 'bow35':_((PM,3),(CF,2),('string',3),G_),'bow55':_((ST,2),(CF,2),('string',3),G_,(PL,2)),'bow70':_(TI,(CF,4),('string',4),G_,(GL,2),(ST,1)),'bow90':_((ST,4),(TI,2),(CF,3),('string',4),G_),'sp12':_(S_,P_,T_,G_,('orange_dye',1)),
 'vipera':_(S_,P_,T_,G_,X_),'centurione':_(S_,R_,T_,G_,X_),'falco':_(C_,P_,T_,G_,X_,CF),'scorpione':_(S_,P_,T_,B_,G_,(X_,2)),'ombra':_(S_,P_,T_,G_,X_,Q_),'titano':_(H_,R_,T_,G_,X_,TI),'sceriffo':_(C_,R_,Y_,T_,G_),'mastino':_(S_,R_,Y_,T_,G_),
 'vespa':_(S_,P_,B_,T_,X_,F_),'cobra':_(C_,R_,B_,T_,G_,K_,X_),'gangster':_(C_,R_,B_,T_,G_,W_,D_),'mantide':_(S_,(P_,2),B_,T_,(X_,2),F_,CF),
 'lupo':_(C_,R_,B_,T_,G_,K_,X_,F_),'orso':_(C_,R_,B_,T_,G_,W_,X_),'grifone':_(C_,(P_,2),B_,T_,G_,X_,F_,CF),'drago':_(H_,R_,B_,T_,G_,K_,X_,Z_),'spettro':_(S_,R_,B_,T_,CF,K_,X_,Q_),'veterano':_(C_,R_,B_,T_,W_,X_),
 'aquila':_(H_,R_,B_,T_,W_,Z_),'artico':_(H_,R_,B_,T_,K_,X_,Z_,(CF,2)),'tuono':_((H_,2),(R_,2),B_,T_,(TI,2),K_,X_,Z_),'cacciatore':_(C_,R_,B_,T_,W_),
 'rinoceronte':_(C_,R_,B_,T_,G_,W_),'doppietta':_((C_,2),R_,T_,W_),'bufalo':_(C_,R_,B_,T_,G_,K_,D_,F_),
 'ft2':_((C_,2),R_,T_,(G_,2),(BR,2),(ST,3)),'xb4':_(P_,R_,T_,K_,Z_,(CF,3),('string',4)),'stub12':_((S_,2),R_,T_,G_),'p9b':_(S_,P_,T_,B_,G_,(X_,2)),'c9':_(C_,P_,B_,T_,(X_,2),K_,F_),'hr50':_((H_,2),R_,B_,T_,TI,K_,X_,F_),'lmg7':_(H_,(R_,2),B_,T_,G_,K_,D_,F_),'rg1':_((H_,2),(R_,2),O_,T_,(CB,3),K_,Z_,(TI,3)),
 'martello_mg':_((H_,2),(R_,2),B_,T_,G_,K_,D_),'tk30':_(S_,R_,T_,G_,X_),'um45':_(C_,(P_,2),B_,T_,G_,K_,X_,F_),'gx36':_(C_,(P_,2),B_,T_,G_,K_,X_,F_),'av9':_(H_,R_,B_,T_,W_,X_,Q_,F_),'svk63':_(H_,R_,B_,T_,G_,W_,X_,Z_),'ks12':_(H_,R_,B_,T_,G_,K_,X_,F_),
 'gl6':_(H_,(R_,2),(Y_,2),T_,(G_,2),K_,F_),'rl7':_((H_,2),R_,T_,(G_,2),W_,Z_,CB),'tempesta':_((C_,6),(R_,2),O_,T_,(G_,2),(D_,2),(TI,4))}
assert set(ASSEMBLAGGIO)==set(ARMI_FUOCO) and all(len(v)<=8 for v in ASSEMBLAGGIO.values())
_M={'K':CO,'S':'stick','F':'flint','d':QZ,'R':RE,'n':NU,'Q':CU,'P':'gunpowder','I':I,'H':'paper','r':'red_dye'}
COSTO_MUNI={k:_(*[_M[c] for c in ing]) for k,(_n,_q,ing) in MUNI.items()}
_c,_n,_p,_g='casings','bullet_cores','primers','gunpowder'
COSTO_MUNI.update({'9mm':_(_n,_g,_c,_p),'magnum':_((_n,2),_g,_c,_p),'556':_(_n,_g,(_c,2),_p),'762':_((_n,2),(_g,2),(_c,2),_p),'50':_((_n,3),(_g,2),(_c,3),_p),'cal12':_((NU,2),'paper',_g,_c,_p),'40mm':_((I,2),(_g,3),(_c,2),_p),'rocket':_((ST,2),(_g,3),_p,RE)})
