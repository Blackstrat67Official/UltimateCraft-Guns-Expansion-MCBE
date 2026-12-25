"""Tre binocoli della 2.8.0: classico, telemetro e termico. Si tengono con due mani; accovacciandosi si guarda dentro (la vista e' un'immagine del riquadro, ottiche.py). Logica in binocoli.js"""
from mediche import *; from ottiche import numero_t
MAT.update({'nero_b':((40,42,45),.10,.28,.16,'zigrino'),'pelle_b':((52,48,44),.16,.30,.12,'polimero'),'tan_b':((158,134,98),.09,.24,.18,'polimero'),'tan_s':((118,98,70),.09,.24,.18,'polimero'),'vetro_b':((70,112,176),.0,.0,.9,'piatto'),'vetro_r':((160,52,78),.0,.0,.9,'piatto'),'vetro_o':((240,140,50),.0,.0,.9,'piatto'),'grigio_t':((74,80,86),.08,.3,.3,'polimero'),'ottone_b':((186,150,84),.08,.35,.6,'metallo')})
def b_campo(m):
    for s in(1,-1):
        m.cil((s*1.65,0,-1.6),2.3,2.6,'pelle_b',n=16); m.cil((s*1.65,0,-3.0),2.5,.5,'nero_b',n=16); m.cil((s*1.65,0,-3.27),2.0,.06,'vetro_b',n=16); m.cil((s*1.65,0,-.2),2.4,.35,'ottone_b',n=16)
        m.b((s*1.45,.05,.55),(1.9,2.1,1.6),'pelle_b'); m.b((s*1.45,.05,1.38),(1.7,1.9,.2),'nero_b'); m.cil((s*1.15,.1,1.95),1.25,1.3,'nero_b',n=12); m.cil((s*1.15,.1,2.6),1.5,.45,'gomma',n=12); m.cil((s*1.15,.1,2.84),.8,.05,'vetro_b',n=12); m.vite(s*2.4,.6,.6,.3,'ottone_b',s)
    m.b((0,.35,.5),(1.3,.5,1.0),'nero_b'); m.b((0,.3,-1.0),(1.2,.4,.5),'nero_b'); m.cil((0,.55,-.2),.5,2.6,'acciaio_medio',n=8); m.cil((0,.6,1.35),1.0,.7,'nero_b',n=12); [m.b((.5*math.sin(a*D),.6+.5*math.cos(a*D),1.35),(.1,.08,.72),'acciaio_medio',(0,0,-a),bordo=False) for a in range(0,360,45)]
def b_telemetro(m):
    m.bb((-3.0,-.95,-1.9),(3.0,.95,1.2),'tan_b'); m.bb((-2.2,.9,-1.7),(2.2,1.25,.9),'tan_s'); m.bb((-1.1,-1.25,-1.6),(1.1,-.9,.9),'tan_s')
    for s in(1,-1):
        m.cil((s*1.85,0,-2.4),2.4,1.1,'tan_s',n=16); m.cil((s*1.85,0,-2.96),1.9,.06,'vetro_r',n=16); m.cil((s*1.35,.1,1.7),1.45,1.1,'nero_b',n=12); m.cil((s*1.35,.1,2.3),1.65,.4,'gomma',n=12); m.cil((s*1.35,.1,2.52),.9,.05,'vetro_r',n=12); m.bb((s*2.95,-.7,-1.5),(s*3.15,.7,.8),'nero_b')
    m.cil((0,.15,-2.1),1.0,.5,'nero_b',n=12); m.cil((0,.15,-2.37),.6,.05,'rosso',n=12); m.b((1.3,1.35,-.3),(.9,.26,.6),'rosso'); m.b((-1.3,1.35,-.3),(.9,.26,.6),'nero_b'); m.b((0,1.3,-.9),(.9,.12,.4),'bianco',bordo=False)
def b_termico(m):
    m.bb((-3.1,-1.15,-1.4),(3.1,1.25,1.5),'grigio_t'); m.bb((-2.5,1.2,-1.1),(2.5,1.6,1.1),'nero_b'); m.slitta(0,1.75,-1.0,1.0,.8); m.bb((-1.6,-1.45,-1.2),(1.6,-1.1,1.2),'nero_b')
    m.cil((1.25,0,-2.2),2.9,1.8,'nero_b',n=16); m.cil((1.25,0,-3.0),3.1,.4,'grigio_t',n=16); m.cil((1.25,0,-3.22),2.3,.06,'vetro_o',n=16); m.b((-1.75,.1,-1.75),(1.7,1.7,.8),'nero_b'); m.cil((-1.75,.1,-2.2),1.1,.12,'vetro_r',n=12); m.b((-1.75,-.75,-2.15),(.5,.3,.1),'fibra_v' if 'fibra_v' in MAT else 'verde',bordo=False)
    for s in(1,-1): m.cil((s*1.4,.05,1.9),1.6,.9,'nero_b',n=12); m.cil((s*1.4,.05,2.45),1.85,.45,'gomma',n=12); m.cil((s*1.4,.05,2.69),.9,.05,'vetro_o',n=12); m.bb((s*3.05,-.8,-1.1),(s*3.25,.8,1.1),'nero_b'); [m.b((s*3.14,-.5+i*.5,0),(.1,.2,1.6),'grigio_t',bordo=False) for i in range(3)]
    [m.b((1.2+i*.7,1.68,.9),(.42,.16,.4),c) for i,c in enumerate(('arancio','nero_b'))]
# id: nome, disegno, descrizione, costo, valori per config.js (zoom = campo visivo dopo ogni tocco), vista
BINOCOLI={
 'bino_field':("Brenner 8x30 Binoculars",b_campo,"Clear glass and a compass. Crouch to look, use to change the zoom.",{'glass':4,'brass_ingot':2,'leather':2},{'zoom':[42,30],'kind':'compass'},'binocolo'),
 'bino_range':("Norden RF-10 Rangefinder",b_telemetro,"Reads the distance. Use marks a target for 20 seconds, for you and the players around you.",{'glass':4,'polymer':3,'circuit_board':1,'redstone':2},{'zoom':[30],'kind':'range','reach':160,'mark':20},'telemetro'),
 'bino_thermal':("Norden TH-7 Thermal Binoculars",b_termico,"Shows every living thing in front of you, even in the dark. Use changes the zoom.",{'optic_tube':2,'glass':2,'titanium_ingot':1,'circuit_board':2},{'zoom':[42,30],'kind':'thermal','reach':96},'termobinocolo')}
PR_B=dict(d=(2.9,-1.2,.5),dd=(-.36,.44,-.82),s=(-2.9,-1.2,.5),ds=(.36,.44,-.82))
def pose_b(): return {'fp':cam2arma((20,0,0),(0,-5.0,-11.6),1.0),'tp':tp((-1.6,-1.0,-2.6),(-90,0,0),s=.72)}
def modello_b(k): m=Modello(k); BINOCOLI[k][1](m); m.info.update(classe='medica',id=k); m.pivot.setdefault('mano_s',(0,0,0)); smussa(m,.12,.4); return m
def scrivi_binocoli(BP,RP,J,PNG,oggetto,icona,lang,attaccabile,presa_anim,giocatore,A_,ATT):
    mod={}; P=pose_b()
    for k,(nome,_d,_t,_c,_v,_o) in BINOCOLI.items():
        m=modello_b(k); cuoci(m,22,256); mod[k]=m; G0=G_cam(P['fp']); C=canali(G0,*stato(m,G0,pr=PR_B),P['fp']); giocatore(k,{'presa':presa_anim(m,P,C),**corsa(m,P,PR_B)[0]})
        attaccabile(k,m,{'fp':{"loop":True,"bones":{"radice":A_(P['fp'])}},'tp':{"loop":True,"bones":{"radice":A_(P['tp'])}},'ottica':{"loop":True,"bones":{"rinculo":{"scale":[0.0,0.0,0.0]}}}},{'riposo':{"loop":True,"bones":{"rinculo":{"position":[0,0,0]}}}},'mischia')
        f=f"{RP}/attachables/armi/{k}.json"; a=json.load(open(f)); d=a['minecraft:attachable']['description']; d['scripts']['animate'].append({"ottica":"c.is_first_person && q.is_sneaking"}); J(f,a)
        lang.append((f"item.arsenale.{k}.name",nome)); PNG(f"{RP}/textures/items/arsenale/{k}.png",icona(m,euler(24,0,0)@euler(0,-32,0)))
        oggetto(k,{"minecraft:max_stack_size":1,"minecraft:hand_equipped":True,"minecraft:tags":{"tags":["arsenale:braccia"]},"minecraft:interact_button":"action.arsenale.guarda"})
    return mod
if __name__=='__main__':
    import sys, vedi_braccia as VB; T=[]
    for k in BINOCOLI:
        m=modello_b(k); cuoci(m,22,256); P=pose_b(); G=G_cam(P['fp']); T.append(VB.scena(m,G,*stato(m,G,pr=PR_B),lab=k)); t=Tela(640,295,3); [t.disegna(m,M4(euler(18,0,0)@euler(0,g,0),(x,0,0)),orto=30) for g,x in((-28,-5),(152,5))]; T.append(t.fine((104,112,122))[...,::-1].copy())
    VB.griglia(T,2,sys.argv[1])
