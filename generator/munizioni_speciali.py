"""Munizioni speciali: una scatola per caricatore, per ogni calibro. Si sceglie il tipo usando la scatola in mano; la logica sta in script.js (chooseAmmo, loadedAmmo)."""
from pezzi import *
MAT.update({'ms_ap':((70,196,232),.03,.3,.6,'metallo'),'ms_inc':((236,92,30),.03,.2,.4,'metallo'),'ms_tra':((92,224,84),.03,.2,.4,'metallo'),'ms_latta':((74,80,62),.10,.35,.25,'metallo')})
# id: nome, materiale delle punte, valori per config.js, descrizione, costo (ne fa 4), testo lungo del libro
AMO={
 'amo_ap':("Armor-Piercing Rounds",'ms_ap',{'short':"AP",'color':"§b",'damage':1.15,'pierce':2,'piercesVests':True,'trail':[.45,.85,1]},"Go through two more enemies and through every vest. 15% more damage.",{'steel_ingot':2,'brass_ingot':1,'gunpowder':2}),
 'amo_inc':("Incendiary Rounds",'ms_inc',{'short':"INC",'color':"§6",'damage':.95,'burn':4,'trail':[1,.45,.12]},"Set the target on fire for 4 seconds.",{'coal':2,'gunpowder':4,'brass_ingot':1}),
 'amo_tra':("Tracer Rounds",'ms_tra',{'short':"TRC",'color':"§a",'spread':.7,'trace':5,'trail':[.35,1,.35]},"30% tighter shots. Marks whoever you hit, even behind walls.",{'redstone':3,'quartz':1,'gunpowder':2,'brass_ingot':1})}
RESA_AMO=4
def scatola(m,punta):
    m.bb((-3.0,-2.4,-1.7),(3.0,1.6,1.7),'ms_latta'); m.bb((-3.15,-2.55,-1.85),(3.15,-2.1,1.85),'acciaio_nero'); m.bb((-3.1,1.2,-1.8),(3.1,1.7,1.8),'acciaio_nero'); m.bb((-2.9,-1.0,-1.82),(2.9,.2,-1.66),punta); m.bb((-2.2,-.72,-1.90),(2.2,-.08,-1.80),'nero',bordo=False); [m.b((-1.65+i*.66,-.4,-1.93),(.30,.34,.04),punta,bordo=False) for i in range(6)]
    for s in(1,-1): m.b((s*3.12,.2,0),(.2,1.5,1.0),'acciaio')
    for i in range(5):
        for j in(0,1): x,z=-2.2+i*1.1,-.75+j*1.5; m.cil((x,2.1,z),.86,1.2,'ottone','y',12); m.cil((x,2.95,z),.72,.6,punta,'y',12); m.cil((x,3.40,z),.50,.36,punta,'y',12); m.cil((x,3.68,z),.26,.24,punta,'y',8)
def scrivi_amo(PNG,RP,oggetto,icona,lang,modelli):
    for k,v in AMO.items():
        m=Modello(k); m.info['classe']='parte'; scatola(m,v[1]); smussa(m); cuoci(m,14,256); modelli[k]=m; PNG(f"{RP}/textures/items/arsenale/{k}.png",icona(m,euler(18,0,0)@euler(0,148,0))); oggetto(k,{"minecraft:max_stack_size":16,"minecraft:interact_button":"action.arsenale.scegli"},'items'); lang.append((f"item.arsenale.{k}.name",v[0]))
def config_amo(): return {k:{"name":v[0],**v[2]} for k,v in AMO.items()}
# ---- 2.8.0: frecce e razzi speciali. Prendono il posto di quelli normali, uno per tiro. Logica in script.js (nextAmmo, strike) e rifornimenti.js
# id: nome, valori per config.js, descrizione, costo, quanti se ne fanno, testo del libro
COLPI={
 'arr_bodkin':("Bodkin Arrows",{'for':"arrow",'short':"BDK",'color':"§b",'damage':1.1,'pierce':2,'piercesVests':True},"Narrow steel tips: through two more enemies and through every vest.",{'steel_ingot':1,'stick':4,'flint':2},6),
 'arr_shock':("Shock Arrows",{'for':"arrow",'short':"SHK",'color':"§9",'damage':.8,'shock':{'radius':5,'targets':4,'damage':7,'stun':2.5}},"Stops the target and jumps to four enemies nearby.",{'circuit_board':1,'copper':2,'stick':4,'redstone':2},4),
 'arr_blast':("Explosive Arrows",{'for':"arrow",'short':"EXP",'color':"§6",'damage':.6,'blast':2.4},"Burst where they land.",{'gunpowder':4,'stick':4,'nugget':2},4),
 'fl_supply':("Supply Flares",{'for':"flare",'short':"SUPPLY",'color':"§c",'supply':True},"Red smoke that calls a crate from the sky. Outdoors only.",{'gunpowder':3,'red_dye':1,'gold':1,'diamond':1},1)}
def fascio(m,punta,asta='carbonio',penne='penna_a',y=0):
    """tre frecce in piedi, con la punta in alto"""
    for x,z,h in((-1.5,.3,0),(.1,-.9,.7),(1.6,.4,-.4)):
        m.cil((x,4.2+h,z),.42,9.6,asta,'y',8); [m.b((x,1.0+h,z),(1.7,2.3,.10),penne if a==0 else 'penna_b',(0,a+20,0),bordo=False) for a in(0,90)]; m.cil((x,-.6+h,z),.52,.5,'fibra_v','y',8); punta(m,x,9.0+h,z)
def _lama(m,x,y,z): m.cil((x,y,z),.6,.6,'acciaio_medio','y',8); [m.b((x,y+1.2,z),(1.7,1.5,.12),'lama',(0,a+20,0),bordo=False) for a in(0,90)]; [m.b((x,y+2.2,z),(.9,.8,.12),'lama',(0,a+20,0),bordo=False) for a in(0,90)]
def _bodkin(m,x,y,z): m.cil((x,y,z),.7,.7,'ms_ap','y',8); m.b((x,y+1.2,z),(.55,2.0,.55),'lama',(0,45,0)); m.b((x,y+2.5,z),(.28,.8,.28),'lama',(0,45,0),bordo=False)
def _scossa(m,x,y,z): m.cil((x,y+.6,z),1.1,1.9,'nero','y',12); m.cil((x,y+.6,z),1.18,.4,'luce_b','y',12); m.cil((x,y+1.2,z),1.18,.25,'rame_l','y',12); [m.b((x+s*.3,y+2.1,z),(.16,1.3,.16),'acciaio_chiaro') for s in(1,-1)]
def _botto(m,x,y,z): m.cil((x,y+.9,z),1.3,2.4,'rosso_f','y',12); m.cil((x,y+.6,z),1.36,.4,'giallo_g' if 'giallo_g' in MAT else 'arancio','y',12); m.cil((x,y+2.3,z),.9,.5,'acciaio_medio','y',12); m.b((x,y+2.8,z),(.3,.6,.3),'acciaio_chiaro',(0,45,0))
def razzo(m,col,anello):
    for x,z in((-1.5,.6),(1.5,-.5)): m.cil((x,1.0,z),2.6,2.0,'ottone','y',16); m.cil((x,.1,z),2.85,.3,'ottone','y',16); m.cil((x,4.0,z),2.5,4.2,col,'y',16); m.cil((x,3.4,z),2.56,.7,anello,'y',16); m.cil((x,6.15,z),1.9,.2,'nero','y',12)
PUNTE={'arr_bodkin':(_bodkin,'penna_b'),'arr_shock':(_scossa,'penna_a'),'arr_blast':(_botto,'penna_a')}
def scrivi_colpi(PNG,RP,oggetto,icona,lang,modelli):
    for k,v in COLPI.items():
        m=Modello(k); m.info['classe']='parte'; razzo(m,'rosso_f','bianco') if k=='fl_supply' else fascio(m,PUNTE[k][0],penne=PUNTE[k][1]); smussa(m); cuoci(m,14,256); modelli[k]=m; PNG(f"{RP}/textures/items/arsenale/{k}.png",icona(m,euler(12,0,0)@euler(0,-30,0) if k=='fl_supply' else euler(0,0,-38)@euler(8,0,0))); oggetto(k,{"minecraft:max_stack_size":16 if k=='fl_supply' else 64,"minecraft:interact_button":"action.arsenale.scegli"},'items'); lang.append((f"item.arsenale.{k}.name",v[0]))
def config_colpi(): return {k:{"name":v[0],**v[1]} for k,v in COLPI.items()}
