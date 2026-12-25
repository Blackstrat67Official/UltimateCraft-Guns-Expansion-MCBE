"""Oggetti in 3D nella mano (2.8.1): chi non ha gia' un modello suo (pezzi, munizioni, modificatori, materiali, libro...) usa quello da cui nasce la sua icona, girato allo stesso modo.
Ogni modello e' centrato e portato alla stessa misura, cosi bastano due pose per tutti. Le armature tengono il modello indossato e in mano mostrano questo."""
import copy
from braccia import *
MISURA=8.0; REG={}; _ult={}   # id -> (modello, rotazione dell'icona)
POSA={'fp':cam2arma((6,-8,0),(6.6,-4.7,-11.6),.74),'tp':tp((0,-2.0,-5.0),(-14,152,0),s=.60)}
def ascolta(icona,PNG):
    """avvolge icona e PNG: quando si salva l'icona di un oggetto si ricorda da quale modello viene"""
    def ic(m,rot,*a,**k): im=icona(m,rot,*a,**k); _ult[id(im)]=(im,m,rot); return im
    def pn(p,im):
        if '/textures/items/arsenale/' in p and id(im) in _ult and _ult[id(im)][0] is im: _,m,rot=_ult[id(im)]; REG[p.rsplit('/',1)[1][:-4]]=(copia(m),rot)
        _ult.clear(); return PNG(p,im)
    return ic,pn
def copia(m): n=copy.copy(m); n.cubi=[copy.copy(q) for q in m.cubi if q.bone not in('mano_d','mano_s','fiamma','ottica')]; n.info=dict(m.info); return n
def in_mano(k):
    m,rot=REG[k]; m=copia(m); m.info.pop('marchi',None); cuoci(m,14,128); V=np.array([q.R@(np.array(s)*q.s/2)+q.c for q in m.cubi for s in((1,1,1),(-1,-1,-1),(1,-1,1),(-1,1,-1),(1,1,-1),(-1,-1,1),(1,-1,-1),(-1,1,1))])@rot.T; a,b=V.min(0),V.max(0); c=(a+b)/2; z=MISURA/max(b[0]-a[0],b[1]-a[1])
    for q in m.cubi: q.c=(rot@np.asarray(q.c,float)-c)*z; q.s=np.asarray(q.s,float)*z; q.R=rot@q.R; q.bone='corpo'
    m.pivot={'corpo':(0,0,0)}; m.genitore={}; return m
def scrivi_3d(RP,J,PNG,gia,equip,A_):
    fatti=[]; anim={f"animation.arsenale.oggetto.{n}":{"loop":True,"bones":{"radice":A_(P)}} for n,P in POSA.items()}; J(f"{RP}/animations/arsenale_oggetti.animation.json",{"format_version":"1.8.0","animations":anim}); al={n:f"animation.arsenale.oggetto.{n}" for n in POSA}
    MANO="c.item_slot == 'main_hand'"; RC="controller.render.arsenale.in_mano"
    J(f"{RP}/render_controllers/arsenale_oggetti.render_controllers.json",{"format_version":"1.8.0","render_controllers":{RC:{"geometry":"Geometry.mano","materials":[{"*":"Material.mano"}],"textures":["Texture.mano"],"part_visibility":[{"*":MANO}]}}})
    for k in REG:
        if k in gia: continue
        m=in_mano(k); J(f"{RP}/models/entity/arsenale/mano/{k}.geo.json",esporta_geo(m,f"geometry.arsenale.mano.{k}")); PNG(f"{RP}/textures/entity/arsenale/mano/{k}.png",m.tex); fatti.append(k)
        if k in equip:   # stesso file dell'indossato: in mano si vede l'uno, addosso l'altro
            f=f"{RP}/attachables/equip/{k}.json"; a=json.load(open(f)); d=a['minecraft:attachable']['description']; d['geometry']['mano']=f"geometry.arsenale.mano.{k}"; d['textures']['mano']=f"textures/entity/arsenale/mano/{k}"; d['materials']['mano']="entity_alphatest"; d.setdefault('animations',{}).update(al)
            d['scripts'].setdefault('animate',[]).extend([{"fp":f"c.is_first_person && {MANO}"},{"tp":f"!c.is_first_person && {MANO}"}]); d['render_controllers'].append(RC); J(f,a)
        else: J(f"{RP}/attachables/oggetti/{k}.json",{"format_version":"1.10.0","minecraft:attachable":{"description":{"identifier":f"arsenale:{k}","materials":{"default":"entity_alphatest","enchanted":"entity_alphatest_glint"},"textures":{"default":f"textures/entity/arsenale/mano/{k}","enchanted":"textures/misc/enchanted_item_glint"},"geometry":{"default":f"geometry.arsenale.mano.{k}"},"animations":al,"scripts":{"animate":[{"fp":"c.is_first_person"},{"tp":"!c.is_first_person"}]},"render_controllers":["controller.render.item_default"]}}})
    return fatti
