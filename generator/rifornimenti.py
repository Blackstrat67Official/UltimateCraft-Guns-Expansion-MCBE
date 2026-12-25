"""Rifornimenti dal cielo (2.8.0): la cassa col paracadute e' un'entita' mossa dallo script (rifornimenti.js), chiamata dalla pistola lanciarazzi con i Supply Flares. Non resta nessuna struttura."""
from equip_nuovi import *
ENT="arsenale:supply_crate"; RC_C="controller.render.arsenale.cassa"
# contenuto: [oggetto, minimo, massimo, peso]; da ogni gruppo si pesca il numero di volte indicato
CASSA={'minutes':4,'height':44,'weapon':.18,'module':.05,'groups':[
 {'picks':3,'loot':[['muni_9mm',24,48,3],['muni_magnum',16,32,2],['muni_556',32,64,3],['muni_762',24,48,3],['muni_cal12',12,24,3],['muni_50',8,16,1],['muni_arrow',16,32,2],['muni_40mm',4,8,1]]},
 {'picks':1,'loot':[['amo_ap',2,4,2],['amo_inc',2,4,2],['amo_tra',2,4,2],['arr_blast',4,8,2],['arr_shock',4,8,2],['gr_frag',2,4,3],['gr_smoke',2,4,1],['gr_flash',2,4,1]]},
 {'picks':1,'loot':[['med_bandage',3,6,3],['med_kit',1,2,3],['med_trauma',1,1,1],['med_adrenaline',1,3,2]]},
 {'picks':2,'loot':[['steel_ingot',4,10,3],['titanium_ingot',1,3,2],['circuit_board',2,4,2],['carbon_fiber',3,6,2],['kevlar_fabric',3,6,2],['ballistic_plate',1,3,1]]}]}
def cassa():
    m=Modello('supply_crate'); m.info['classe']='banco'; MAT.update({'cassa_v':((88,96,66),.14,.22,.12,'polimero'),'cassa_s':((62,68,48),.14,.22,.12,'polimero')})
    with m.osso('cassa',(0,0,0)):
        m.bb((-9,.6,-7),(9,11.6,7),'cassa_v'); m.bb((-9.4,11.4,-7.4),(9.4,13.2,7.4),'cassa_s'); [m.bb((sx*8.2,0,sz*6.2),(sx*9.5,13.4,sz*7.5),'acciaio_medio') for sx in(1,-1) for sz in(1,-1)]; [m.bb((-8.4,0,z-.8),(8.4,.8,z+.8),'legno') for z in(-4.6,0,4.6)]
        for x in(-4.8,4.8): m.bb((x-.7,.5,-7.35),(x+.7,13.5,-6.9),'cinghia'); m.bb((x-.7,.5,6.9),(x+.7,13.5,7.35),'cinghia'); m.bb((x-.7,13.1,-7.4),(x+.7,13.6,7.4),'cinghia')
        for s in(1,-1): m.b((0,6.2,s*7.06),(4.6,4.6,.14),'arancio',(0,0,45),bordo=False); m.b((0,6.2,s*7.14),(3.4,3.4,.1),'nero',(0,0,45),bordo=False); m.b((0,6.2,s*7.2),(.9,2.6,.1),'arancio',bordo=False); m.b((0,7.7,s*7.2),(.5,.7,.1),'arancio',bordo=False); m.b((0,11.0,s*7.5),(2.0,1.6,.5),'acciaio'); m.bb((s*9.0,6.6,-2.2),(s*9.7,7.6,2.2),'acciaio_nero'); [m.b((s*9.2,6.6,z),(.6,1.6,.7),'acciaio_nero') for z in(-2.2,2.2)]
        m.bb((-1.2,13.2,-1.2),(1.2,14.0,1.2),'acciaio')
    with m.osso('vela',(0,14,0)):
        Y=62
        for i in range(12):
            a=i*30; c='rosso' if i%2 else 'vela_a'; R=lambda r:(math.sin(a*D)*r,math.cos(a*D)*r)
            for r,y,w,l,t in((25,Y-9,14.0,9,-62),(19,Y-2.6,11.6,9,-34),(11,Y+1.6,8.0,9.4,-14)): x,z=R(r); m.b((x,y,z),(w,.7,l),c,(0,a,0)); m.cubi[-1].R=euler(0,a,0)@euler(-t,0,0)
            x,z=R(27.5); p0=np.array([x,Y-13.5,z]); p1=np.array([0,14.0,0])+np.array([math.sin(a*D),0,math.cos(a*D)])*.9; d=p1-p0; L=np.linalg.norm(d); y=d/L; e1=nrm_(np.cross(y,[0,0,1.])); m.b(tuple((p0+p1)/2),(.35,L,.35),'cinghia',bordo=False); m.cubi[-1].R=np.stack([e1,y,np.cross(e1,y)],1)
        m.b((0,Y+2.6,0),(8,.7,8),'vela_a')
    smussa(m); cuoci(m,4,512); return m
def scrivi_cassa(BP,RP,J,PNG,lang):
    m=cassa(); g=esporta_geo(m,"geometry.arsenale.supply_crate"); G=g['minecraft:geometry'][0]; B={b['name']:b.get('cubes',[]) for b in G['bones']}
    for L in B.values():
        for c in L:
            for f in('origin','pivot'):
                if f in c: c[f][1]=r4(c[f][1]-ALT)
    G['bones']=[{"name":"base","pivot":[0,0,0]},{"name":"cassa","parent":"base","pivot":[0,0,0],"cubes":B['cassa']},{"name":"vela","parent":"base","pivot":[0,14,0],"cubes":B['vela']}]; G['description'].update(visible_bounds_width=6,visible_bounds_height=7,visible_bounds_offset=[0,2.4,0])
    J(f"{RP}/models/entity/arsenale/supply_crate.geo.json",g); PNG(f"{RP}/textures/entity/arsenale/supply_crate.png",m.tex); lang.append((f"entity.{ENT}.name","Supply Crate"))
    J(f"{BP}/entities/supply_crate.json",{"format_version":"1.21.0","minecraft:entity":{"description":{"identifier":ENT,"is_spawnable":False,"is_summonable":True,"properties":{"arsenale:landed":{"type":"bool","default":False,"client_sync":True}}},
      "components":{"minecraft:type_family":{"family":["inanimate","arsenale_cassa"]},"minecraft:collision_box":{"width":1.1,"height":.85},"minecraft:physics":{"has_gravity":False,"has_collision":True},"minecraft:pushable":{"is_pushable":False,"is_pushable_by_piston":False},"minecraft:persistent":{},"minecraft:knockback_resistance":{"value":1.0},"minecraft:damage_sensor":{"triggers":[{"cause":"all","deals_damage":"no"}]},"minecraft:fire_immune":{}}}})
    J(f"{RP}/entity/supply_crate.entity.json",{"format_version":"1.10.0","minecraft:client_entity":{"description":{"identifier":ENT,"materials":{"default":"entity_alphatest"},"textures":{"default":"textures/entity/arsenale/supply_crate"},"geometry":{"default":"geometry.arsenale.supply_crate"},"render_controllers":[RC_C],"animations":{"dondola":"animation.arsenale.supply_crate.dondola"},"scripts":{"animate":[{"dondola":"!q.property('arsenale:landed')"}]}}}})
    J(f"{RP}/render_controllers/arsenale_cassa.render_controllers.json",{"format_version":"1.8.0","render_controllers":{RC_C:{"geometry":"Geometry.default","materials":[{"*":"Material.default"}],"textures":["Texture.default"],"part_visibility":[{"*":True},{"vela":"!q.property('arsenale:landed')"}]}}})
    J(f"{RP}/animations/arsenale_cassa.animation.json",{"format_version":"1.8.0","animations":{"animation.arsenale.supply_crate.dondola":{"loop":True,"bones":{"base":{"rotation":["math.sin(q.life_time * 70.0) * 5.0","q.life_time * 9.0","math.cos(q.life_time * 55.0) * 5.0"]}}}}}); return m
if __name__=='__main__':
    import sys; m=cassa(); t=Tela(500,900,2); t.disegna(m,M4(euler(10,0,0)@euler(0,30,0),(0,-34,0)),orto=9); a=t.fine((104,112,122))[...,::-1]; t=Tela(700,900,2); t.disegna(m,M4(euler(20,0,0)@euler(0,30,0),(0,-8,0)),orto=26); cv2.imwrite(sys.argv[1],np.hstack([a,t.fine((104,112,122))[...,::-1]])); print(len(m.cubi),m.W,m.dens)
