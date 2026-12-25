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
