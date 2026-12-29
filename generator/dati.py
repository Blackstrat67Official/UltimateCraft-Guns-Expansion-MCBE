# id: nome, gruppo, danno, cadenza(tick), auto, caricatore, ricarica(s), munizione, gittata, dispersione(gradi), pallini, fov mira, suono, rinculo, velocita', ricetta
C,M,G='C','M','G'
ARMI_FUOCO={
'vipera':("Kessler P9 Compact",'pistole',5,4,0,15,1.5,'9mm',48,2.2,1,58,'pistola',1.0,1.0,'CMGI'),
'centurione':("Harlan M45 Classic",'pistole',7,5,0,8,1.6,'magnum',50,2.2,1,58,'pistola_pesante',1.3,1.0,'CMGIW'),
'falco':("Kessler P9 Match",'pistole',6,4,0,17,1.6,'9mm',60,1.5,1,52,'pistola',.9,1.0,'CMGIQ'),
'scorpione':("Varga MP-9R",'pistole',4,2,1,30,1.8,'9mm',36,3.6,1,60,'pistola',.8,1.0,'CMGIR'),
'ombra':("Norden SP9 SD",'pistole',6,5,0,15,1.6,'9mm',50,1.8,1,56,'silenziata',.7,1.0,'CMGIL'),
'titano':("Ravelin Goliath .50",'pistole',14,9,0,7,1.9,'magnum',64,2.6,1,54,'magnum',2.4,.95,'CMGIIDd'),
'sceriffo':("Cordell Ranger .357",'pistole',11,9,0,6,2.4,'magnum',64,1.8,1,52,'magnum',2.0,1.0,'CMGIIW'),
'mastino':("Cordell Snub .357",'pistole',9,7,0,5,2.2,'magnum',40,2.8,1,58,'magnum',1.8,1.0,'CMGIIK'),
'vespa':("Varga PDW-9",'mitragliette',4,2,1,32,1.9,'9mm',44,3.0,1,54,'smg',.7,.95,'CMGIIR'),
'cobra':("Norden MP-95",'mitragliette',5,2,1,30,2.2,'9mm',52,2.6,1,52,'smg',.7,.95,'CMGIII'),
'gangster':("Harlan M1926 SMG",'mitragliette',5.5,2,1,50,2.8,'magnum',48,3.4,1,54,'pistola_pesante',.9,.85,'CMGIIWW'),
'mantide':("Falk TX-57",'mitragliette',3,1,1,50,2.4,'9mm',52,3.0,1,52,'smg',.5,.95,'CMGIIBR'),
'lupo':("Arden CR-556",'assalto',6,2,1,30,2.1,'556',90,2.2,1,48,'fucile',.9,.9,'CCMGIIR'),
'orso':("Volkov VK-62",'assalto',8,3,1,30,2.4,'762',88,2.8,1,50,'battaglia',1.3,.88,'CCMGIIW'),
'grifone':("Falk BX-21 Bullpup",'assalto',6.5,2,1,30,2.4,'556',90,2.0,1,48,'fucile',.9,.9,'CCMGIIV'),
'drago':("Arden DMR-308",'assalto',12,5,0,20,2.4,'762',130,2.6,1,34,'battaglia',1.6,.85,'CCMGIIL'),
'spettro':("Norden HX-5 SD",'assalto',6,2,1,30,2.2,'556',70,2.0,1,50,'silenziata',.7,.92,'CCMGIIN'),
'veterano':("Harlan M1944",'assalto',11,5,0,20,2.5,'762',110,2.0,1,46,'battaglia',1.7,.85,'CCMGIWW'),
'aquila':("Brenner Alpine .308",'precisione',26,26,0,5,2.8,'762',180,5.0,1,30,'cecchino',2.8,.8,'CCMGLWI'),
'artico':("Norden LRS-7",'precisione',32,30,0,5,3.0,'762',200,5.0,1,30,'cecchino',3.0,.78,'CCMGLVIDd'),
'tuono':("Ravelin AMR-50",'precisione',44,22,0,10,3.6,'50',220,7.0,1,30,'antimateriale',4.4,.6,'CCMGLDDIN'),
'cacciatore':("Cordell 1891 Lever-Action",'precisione',17,14,0,8,2.8,'magnum',100,1.8,1,44,'cecchino',2.0,.92,'CCMGWQI'),
'rinoceronte':("Harlan PG-12",'pompa',3,18,0,6,2.8,'cal12',26,6.0,8,56,'pompa',2.8,.88,'CMGIIWK'),
'doppietta':("Brenner Double 12",'pompa',3.5,6,0,2,2.0,'cal12',22,8.0,10,58,'pompa',3.4,.92,'CCMGWI'),
'bufalo':("Varga XS-12",'pompa',2.5,7,0,12,2.8,'cal12',24,6.5,7,56,'pompa',2.2,.82,'CMGIIDR'),
'martello_mg':("Falk LMG-88",'pesanti',7,2,1,100,4.2,'762',100,3.4,1,50,'mitragliatrice',1.0,.6,'CCMMGII'),
'tempesta':("Ravelin Cyclone XM-9",'pesanti',5,1,1,200,5.0,'556',90,4.0,1,58,'minigun',.6,.4,'CCCMMGNDR'),
# 1.5.0 (le ricette stanno in componenti.py)
'tk30':("Volkov TK-30",'pistole',7,4,0,8,1.5,'9mm',54,2.0,1,56,'pistola',1.2,1.0,''),
'um45':("Norden UM-45",'mitragliette',7,3,1,25,2.1,'magnum',54,2.4,1,52,'smg',.9,.94,''),
'gx36':("Norden GX-36",'assalto',6.5,2,1,30,2.2,'556',95,1.9,1,46,'fucile',.85,.9,''),
'av9':("Volkov AV-9 Silent",'assalto',10,3,1,20,2.3,'762',75,1.8,1,46,'silenziata',.8,.92,''),
'svk63':("Volkov SVK-63",'precisione',21,10,0,10,2.8,'762',170,4.0,1,30,'battaglia',2.2,.82,''),
'ks12':("Volkov KS-12",'pompa',2.8,7,0,8,2.5,'cal12',26,6.0,8,54,'pompa',2.4,.86,''),
'gl6':("Ravelin GL-6",'pesanti',14,14,0,6,4.0,'40mm',90,1.2,1,50,'lanciagranate',2.0,.7,''),
'ft2':("Ravelin FT-2 Salamander",'pesanti',2.2,2,1,80,4.4,'fuel',10,5.0,1,58,'',.25,.66,''),
'xb4':("Norden XB-4 Crossbow",'precisione',20,10,0,1,1.9,'bolt',90,.6,1,32,'',.5,.9,''),
'stub12':("Cordell Stub 12",'pompa',3.2,5,0,2,1.8,'cal12',16,11.0,10,60,'',3.2,1.0,''),
'p9b':("Kessler P9 Burst",'pistole',5,9,0,21,1.7,'9mm',50,2.0,1,56,'',.9,1.0,''),
'c9':("Varga C-9 Carbine",'mitragliette',6,3,1,33,2.1,'9mm',78,1.9,1,48,'',.7,.93,''),
'hr50':("Arden HR-50 Grizzly",'assalto',16,6,1,12,2.7,'50',105,2.6,1,44,'',2.2,.82,''),
'lmg7':("Harlan LMG-7",'pesanti',6,2,1,75,3.6,'556',95,3.0,1,50,'',.9,.74,''),
'rg1':("Norden RG-1 Railgun",'pesanti',60,20,0,4,3.4,'cell',200,.3,1,30,'',3.4,.64,''),
# 2.8.0: archi compound e pistola lanciarazzi (archi.py)
'bow35':("Falk Kestrel 35",'archi',14,6,0,1,.8,'arrow',70,.9,1,54,'',.2,.98,''),
'bow55':("Cordell Buckhorn 55",'archi',22,6,0,1,.95,'arrow',100,.6,1,48,'',.3,.92,''),
'bow70':("Norden Longshot 70",'archi',28,6,0,1,1.05,'arrow',140,.3,1,36,'',.4,.86,''),
'bow90':("Ravelin Ironhorn 90",'archi',40,6,0,1,1.3,'arrow',110,.7,1,48,'',.9,.78,''),
'sp12':("Falk SP-12 Flare Gun",'pistole',5,10,0,1,1.8,'flare',60,1.0,1,58,'',1.4,1.0,''),
# 3.0.0 (armi_30.py): avancarica e moderne
'flint':("Brenner 1777 Flintlock",'pistole',20,8,0,1,2.6,'ball',36,2.4,1,56,'',2.4,1.0,''),
'musket':("Harlan 1766 Musket",'precisione',44,10,0,1,3.4,'ball',120,1.3,1,42,'',3.2,.86,''),
'tromb':("Cordell Blunderbuss",'pompa',3.6,10,0,1,3.0,'ball',18,11.0,14,60,'',3.8,.88,''),
'tri12':("Falk Trident 12",'pompa',3.4,5,0,3,2.3,'cal12',24,7.0,9,56,'',3.0,.90,''),
'p57':("Norden P-57 Tactical",'pistole',6,3,0,20,1.6,'9mm',72,1.4,1,54,'',.8,1.0,''),
'hx64':("Varga HX-64 Helical",'mitragliette',4.5,2,1,64,2.7,'9mm',54,2.7,1,52,'',.6,.93,''),
'rl7':("Volkov RL-7",'pesanti',30,8,0,1,3.4,'rocket',140,.8,1,46,'razzo',2.8,.62,''),
}
# id: nome, danno, durabilita', mossa, cooldown, ricetta
ARMI_MISCHIA={
'coltello':("KM-7 Combat Knife",6,420,'sanguina',4,'ISF'),
'artiglio':("Talon Karambit",7,380,'sanguina',4,'IISFK'),
'machete':("Tracker 18 Machete",8,520,'giro',5,'IIWl'),
'katana':("Tamahagane Katana",10,680,'scatto',4,'IIISUQ'),
'templare':("Oakeshott Longsword",10,900,'giro',5,'IIISQQ'),
'ascia':("Double-Bit Battle Axe",11,850,'giro',6,'IIIISSl'),
'mazza_ferrata':("Spiked War Mace",10,900,'onda',7,'IIISSF'),
'maglio':("Siege Warhammer",13,1100,'onda',8,'BSSIIQ'),
'alabarda':("Swiss Halberd",11,880,'affondo',5,'IIISSSF'),
'mazza_chiodata':("Nailed Baseball Bat",8,450,'fuoricampo',5,'WWWnn'),
'piede_di_porco':("Forged Steel Crowbar",7,700,'fuoricampo',5,'IIIr'),
'sciabola':("Boarding Cutlass",9,640,'giro',4,'IIQWl'),
'falce':("Reaper War Scythe",12,760,'mietitura',7,'IIISSK'),
'motosega':("Timberline CS-50 Chainsaw",5,0,'motosega',0,'CMGIIO'),
}
ING={'C':'arsenale:canna','M':'arsenale:meccanismo','G':'arsenale:impugnatura','I':'minecraft:iron_ingot','W':'minecraft:oak_planks','Q':'minecraft:gold_ingot','R':'minecraft:redstone','L':'minecraft:glass','D':'minecraft:diamond','d':'minecraft:quartz','K':'minecraft:coal','V':'minecraft:green_dye','B':'minecraft:iron_block','N':'minecraft:netherite_scrap','S':'minecraft:stick','F':'minecraft:flint','l':'minecraft:leather','U':'minecraft:string','n':'minecraft:iron_nugget','r':'minecraft:red_dye','O':'minecraft:orange_dye'}
MUNI={'9mm':("9mm Ammo",24,'nQP'),'magnum':(".357 Magnum / .45 Ammo",16,'nnQP'),'556':("5.56mm Ammo",24,'IQP'),'762':("7.62mm Ammo",20,'IQPP'),'cal12':("12 Gauge Shells",12,'nHPr'),'50':(".50 Cal Ammo",8,'IIQPP'),'40mm':("40mm Grenade",4,'IIPPP'),'rocket':("HE Rocket",1,'IIPPPR'),'fuel':("Flamethrower Fuel",40,'KKPI'),'bolt':("Crossbow Bolts",8,'nSSF'),'cell':("Energy Cell",6,'IRRd'),'arrow':("Broadhead Arrows",12,'nnSSF'),'flare':("Illumination Flares",4,'HPPR'),'ball':("Powder & Ball Cartridges",10,'nnHPP')}
# comportamenti speciali: raffica (colpi), carica (tick), fiamme (ampiezza in gradi), dardo (velocita', gravita', probabilita' di recuperarlo)
SPECIALI={'flint':{'fumata':2},'musket':{'fumata':3},'tromb':{'fumata':4},'p57':{'perfora':2},
 'p9b':{'raffica':3},'rg1':{'carica':18},'ft2':{'fiamme':15},'xb4':{'dardo':{"speed":3.4,"gravity":.018,"recover":.85}},
 # archi: tensione (tick per tenderli del tutto), freccia (velocita' piena, gravita', recupero)
 'bow35':{'tensione':8,'dardo':{"speed":2.7,"gravity":.022,"recover":.9}},'bow55':{'tensione':13,'dardo':{"speed":3.3,"gravity":.02,"recover":.9}},'bow70':{'tensione':19,'dardo':{"speed":4.3,"gravity":.016,"recover":.9}},'bow90':{'tensione':26,'dardo':{"speed":3.7,"gravity":.02,"recover":.8}},
 'sp12':{'razzo':{"speed":1.5,"gravity":.03}}}
# armi esplosive: raggio, velocita' (blocchi al tick), gravita'
ESPLOSIVI={'gl6':(3.2,1.7,.045),'rl7':(4.6,3.0,.004)}
ING.update({'P':'minecraft:gunpowder','H':'minecraft:paper'}); ING_MUNI=dict(ING,Q='minecraft:copper_ingot')
PARTI={'canna':("Steel Barrel",1,'IIc'),'meccanismo':("Trigger Assembly",1,'IRn'),'impugnatura':("Weapon Grip",1,'WWKn')}; ING['c']='minecraft:copper_ingot'
GRUPPI=[('pistole','Handguns','vipera'),('mitragliette','Submachine Guns','cobra'),('assalto','Assault Rifles','lupo'),('precisione','Sniper & Marksman Rifles','artico'),('pompa','Shotguns','rinoceronte'),('pesanti','Heavy Weapons','tempesta'),('archi','Bows','bow55'),('mischia','Melee Weapons','katana'),('munizioni','Ammo & Components','muni_556')]

# incisioni sui fianchi: a sinistra marca e modello, a destra calibro e matricola
CAL={'9mm':'CAL 9x19mm','magnum':'CAL .357 MAG','556':'CAL 5.56x45mm','762':'CAL 7.62x51mm','cal12':'12 GA 2-3/4 IN','40mm':'CAL 40x46mm','rocket':'HE 85mm','fuel':'NAPALM MIX','bolt':'20 IN BOLT','cell':'4.2 MJ','50':'CAL .50','arrow':'28 IN ARROW','flare':'CAL 26.5mm','ball':'CAL .69 BALL'}
CORTI={'9mm':'9x19','magnum':'.357','556':'5.56','762':'7.62','cal12':'12GA','40mm':'40MM','rocket':'85MM','fuel':'FUEL','bolt':'20IN','cell':'4.2MJ','50':'.50','arrow':'28IN','flare':'26MM','ball':'.69'}
def corti_di(id): return {'west':'CORDELL' if id=='tromb' else ARMI_FUOCO[id][0].split(' ')[1].upper()[:8],'east':'.45' if id in('centurione','gangster','um45') else CORTI[ARMI_FUOCO[id][7]]}
def marchi_di(id):
    n=ARMI_FUOCO[id][0].split(' ',1); num=sum(ord(c)*(i+7)*131 for i,c in enumerate(id))%90000+10000; cal='CAL .45 ACP' if id in('centurione','gangster','um45') else CAL[ARMI_FUOCO[id][7]]
    return {'west':[n[0].upper()+' ARMS',n[1].upper()],'east':[cal,f'SN {num}']}
