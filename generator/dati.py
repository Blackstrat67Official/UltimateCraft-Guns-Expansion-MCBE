# id: nome, gruppo, danno, cadenza(tick), auto, caricatore, ricarica(s), munizione, gittata, dispersione(gradi), pallini, fov mira, suono, rinculo, velocita', ricetta
C,M,G='C','M','G'
ARMI_FUOCO={
'vipera':("Vipera 9",'pistole',5,4,0,15,1.5,'9mm',48,2.2,1,58,'pistola',1.0,1.0,'CMGI'),
'centurione':("Centurione .45",'pistole',7,5,0,8,1.6,'magnum',50,2.2,1,58,'pistola_pesante',1.3,1.0,'CMGIW'),
'falco':("Falco Match",'pistole',6,4,0,17,1.6,'9mm',60,1.5,1,52,'pistola',.9,1.0,'CMGIQ'),
'scorpione':("Scorpione R9",'pistole',4,2,1,30,1.8,'9mm',36,3.6,1,60,'pistola',.8,1.0,'CMGIR'),
'ombra':("Ombra SD",'pistole',6,5,0,15,1.6,'9mm',50,1.8,1,56,'silenziata',.7,1.0,'CMGIL'),
'titano':("Titano .50",'pistole',14,9,0,7,1.9,'magnum',64,2.6,1,54,'magnum',2.4,.95,'CMGIIDd'),
'sceriffo':("Sceriffo .357",'pistole',11,9,0,6,2.4,'magnum',64,1.8,1,52,'magnum',2.0,1.0,'CMGIIW'),
'mastino':("Mastino .357",'pistole',9,7,0,5,2.2,'magnum',40,2.8,1,58,'magnum',1.8,1.0,'CMGIIK'),
'vespa':("Vespa PDW",'mitragliette',4,2,1,32,1.9,'9mm',44,3.0,1,54,'smg',.7,.95,'CMGIIR'),
'cobra':("Cobra M5",'mitragliette',5,2,1,30,2.2,'9mm',52,2.6,1,52,'smg',.7,.95,'CMGIII'),
'gangster':("Gangster 28",'mitragliette',5.5,2,1,50,2.8,'magnum',48,3.4,1,54,'pistola_pesante',.9,.85,'CMGIIWW'),
'mantide':("Mantide T50",'mitragliette',3,1,1,50,2.4,'9mm',52,3.0,1,52,'smg',.5,.95,'CMGIIBR'),
'lupo':("Lupo 556",'assalto',6,2,1,30,2.1,'556',90,2.2,1,48,'fucile',.9,.9,'CCMGIIR'),
'orso':("Orso 762",'assalto',8,3,1,30,2.4,'762',88,2.8,1,50,'battaglia',1.3,.88,'CCMGIIW'),
'grifone':("Grifone B5",'assalto',6.5,2,1,30,2.4,'556',90,2.0,1,48,'fucile',.9,.9,'CCMGIIV'),
'drago':("Drago DMR",'assalto',12,5,0,20,2.4,'762',130,2.6,1,34,'battaglia',1.6,.85,'CCMGIIL'),
'spettro':("Spettro SD",'assalto',6,2,1,30,2.2,'556',70,2.0,1,50,'silenziata',.7,.92,'CCMGIIN'),
'veterano':("Veterano 44",'assalto',11,5,0,20,2.5,'762',110,2.0,1,46,'battaglia',1.7,.85,'CCMGIWW'),
'aquila':("Aquila 7",'precisione',26,26,0,5,2.8,'762',180,5.0,1,30,'cecchino',2.8,.8,'CCMGLWI'),
'artico':("Artico X3",'precisione',32,30,0,5,3.0,'762',200,5.0,1,30,'cecchino',3.0,.78,'CCMGLVIDd'),
'tuono':("Tuono .50",'precisione',44,22,0,10,3.6,'50',220,7.0,1,30,'antimateriale',4.4,.6,'CCMGLDDIN'),
'cacciatore':("Cacciatore",'precisione',17,14,0,8,2.8,'magnum',100,1.8,1,44,'cecchino',2.0,.92,'CCMGWQI'),
'rinoceronte':("Rinoceronte 12",'pompa',3,18,0,6,2.8,'cal12',26,6.0,8,56,'pompa',2.8,.88,'CMGIIWK'),
'doppietta':("Doppietta 12",'pompa',3.5,6,0,2,2.0,'cal12',22,8.0,10,58,'pompa',3.4,.92,'CCMGWI'),
'bufalo':("Bufalo SA12",'pompa',2.5,7,0,12,2.8,'cal12',24,6.5,7,56,'pompa',2.2,.82,'CMGIIDR'),
'martello_mg':("Martello LMG",'pesanti',7,2,1,100,4.2,'762',100,3.4,1,50,'mitragliatrice',1.0,.6,'CCMMGII'),
'tempesta':("Tempesta Minigun",'pesanti',5,1,1,200,5.0,'556',90,4.0,1,58,'minigun',.6,.4,'CCCMMGNDR'),
}
# id: nome, danno, durabilita', mossa, cooldown, ricetta
ARMI_MISCHIA={
'coltello':("Coltello tattico",6,420,'sanguina',4,'ISF'),
'artiglio':("Artiglio",7,380,'sanguina',4,'IISFK'),
'machete':("Machete",8,520,'giro',5,'IIWl'),
'katana':("Katana",10,680,'scatto',4,'IIISUQ'),
'templare':("Spada del Templare",10,900,'giro',5,'IIISQQ'),
'ascia':("Ascia da battaglia",11,850,'giro',6,'IIIISSl'),
'mazza_ferrata':("Mazza ferrata",10,900,'onda',7,'IIISSF'),
'maglio':("Maglio da guerra",13,1100,'onda',8,'BSSIIQ'),
'alabarda':("Alabarda",11,880,'affondo',5,'IIISSSF'),
'mazza_chiodata':("Mazza chiodata",8,450,'fuoricampo',5,'WWWnn'),
'piede_di_porco':("Piede di porco",7,700,'fuoricampo',5,'IIIr'),
'falce':("Falce",12,760,'mietitura',7,'IIISSK'),
'motosega':("Motosega",5,0,'motosega',0,'CMGIIO'),
}
ING={'C':'arsenale:canna','M':'arsenale:meccanismo','G':'arsenale:impugnatura','I':'minecraft:iron_ingot','W':'minecraft:oak_planks','Q':'minecraft:gold_ingot','R':'minecraft:redstone','L':'minecraft:glass','D':'minecraft:diamond','d':'minecraft:quartz','K':'minecraft:coal','V':'minecraft:green_dye','B':'minecraft:iron_block','N':'minecraft:netherite_scrap','S':'minecraft:stick','F':'minecraft:flint','l':'minecraft:leather','U':'minecraft:string','n':'minecraft:iron_nugget','r':'minecraft:red_dye','O':'minecraft:orange_dye'}
MUNI={'9mm':("Munizioni 9 mm",24,'nQP'),'magnum':("Munizioni Magnum",16,'nnQP'),'556':("Munizioni 5.56",24,'IQP'),'762':("Munizioni 7.62",20,'IQPP'),'cal12':("Cartucce calibro 12",12,'nHPr'),'50':("Munizioni .50",8,'IIQPP')}
ING.update({'P':'minecraft:gunpowder','H':'minecraft:paper'}); ING_MUNI=dict(ING,Q='minecraft:copper_ingot')
PARTI={'canna':("Canna d'acciaio",1,'IIc'),'meccanismo':("Meccanismo di scatto",1,'IRn'),'impugnatura':("Impugnatura",1,'WWKn')}; ING['c']='minecraft:copper_ingot'
GRUPPI=[('pistole','Pistole','vipera'),('mitragliette','Mitragliette','cobra'),('assalto',"Fucili d'assalto",'lupo'),('precisione','Fucili di precisione','artico'),('pompa','Fucili a pompa','rinoceronte'),('pesanti','Armi pesanti','tempesta'),('mischia','Corpo a corpo','katana'),('munizioni','Munizioni e componenti','muni_556')]
