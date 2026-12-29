from mischia import *
from armi_19 import *
from archi import *
from armi_30 import *
from foglio_util import *
# scala in prima persona / terza persona, per arma (le armi pesanti devono riempire la scena)
GRUPPO_SC={'pistola':(.82,.78),'mitraglietta':(.70,.76),'assalto':(.74,.84),'precisione':(.78,.90),'pompa':(.76,.86)}
SCALE={'bow35':(.62,.66),'bow55':(.62,.68),'bow70':(.60,.68),'bow90':(.62,.70),'sp12':(.86,.80),'ft2':(.80,.94),'xb4':(.76,.86),'stub12':(.86,.86),'p9b':(.84,.80),'lmg7':(.84,.96),'rg1':(.80,.94),'gl6':(.80,.92),'rl7':(.74,.96),'flint':(.86,.84),'musket':(.66,.88),'tromb':(.78,.90),'sciabola':(.66,.90),'titano':(.92,.92),'sceriffo':(.88,.88),'scorpione':(.80,.80),'tuono':(.90,1.06),'martello_mg':(.92,1.04),'tempesta':(1.30,1.12),'bufalo':(.84,.94),'motosega':(.86,1.0),
 'coltello':(.80,.85),'artiglio':(.86,.9),'machete':(.72,.92),'katana':(.64,.86),'templare':(.68,.92),'ascia':(.78,1.05),'mazza_ferrata':(.80,1.0),'maglio':(.86,1.15),'alabarda':(.64,.90),'mazza_chiodata':(.72,.92),'piede_di_porco':(.68,.88),'falce':(.72,1.0)}
GR={'c9':'mitraglietta','vespa':'mitraglietta','cobra':'mitraglietta','gangster':'mitraglietta','mantide':'mitraglietta','aquila':'precisione','artico':'precisione','cacciatore':'precisione','rinoceronte':'pompa','doppietta':'pompa','um45':'mitraglietta','svk63':'precisione','ks12':'pompa','tri12':'pompa','hx64':'mitraglietta'}
def scale(id,c): return SCALE.get(id) or GRUPPO_SC[GR.get(id,'pistola' if c=='pistola' else 'assalto')]
def pose(m):
    """fp/mira: posa dell'arma nello spazio della camera, convertita sul bone della mano; tp: posa nella mano in terza persona"""
    I=m.info; c=I['classe']; id=I['id']; P={}; s,t=scale(id,c); g=(s-.62)
    if c=='pistola':
        P['fp']=cam2arma((3,6,2),(3.9,-4.1-(s-.78)*2.2,-9.8-(s-.78)*6),s); P['mira']=cam2arma((0,0,0),(0,-I['mira']*s,-10.6),s); P['tp']=tp((0,-3.6,-1.45-(t-.66)*1.5),s=t)
    elif c=='pesante':
        P['fp']=cam2arma((4,17,1),(6.9,-3.6,-12.0),s); P['mira']=cam2arma((2,11,0),(5.6,-3.2,-12.0),s); P['tp']=tp((0,-3.2,-.6),(-46,0,0),s=t)
    elif I.get('arco'):   # arco: diritto davanti, un po' inclinato; in mira l'anello sta al centro e la corda resta di lato
        P['fp']=cam2arma((0,2,-18),(4.3,-1.3,-14.4),s); P['mira']=cam2arma((0,0,0),(-I['mira_x']*s,-I['mira']*s,-13.6),s); P['tp']=tp((0,-3.6,-1.9),s=t)
    elif c=='lunga':
        if I.get('motosega'): P['fp']=cam2arma((9,24,3),(6.4,-4.4,-10.6),s); P['tp']=tp((0,-3.6,-1.4),(-62,0,0),s=t)
        else:
            P['fp']=cam2arma((2,7,3),(3.9+g*3.2,-4.5-g*3.4,-9.0-g*7),s)
            P['mira']=cam2arma((0,0,0),(0,0,-7.3),1.0) if I.get('zoom') else cam2arma((0,0,0),(0,-I['mira']*s,-7.4),s)
            P['tp']=tp((0,-3.6,-2.2-(t-.66)*2.2),s=t)
            if id=='rl7': P['fp']=cam2arma((2,8,3),(5.0,-5.6,-10.4),s); P['mira']=cam2arma((0,3,0),(2.6,-4.6,-9.6),s)
    else:
        P['fp']=cam2arma((-24,14,16),(5.8,-5.6,-12.4),s,42); P['tp']=tp((0,-2.6,-1.2),s=t)
        if id in('coltello','artiglio'): P['fp']=cam2arma((-38,16,14),(4.8,-4.4,-10.5),s,35)
    return P
