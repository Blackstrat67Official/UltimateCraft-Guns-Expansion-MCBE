from mischia import *
from foglio_util import *
# posizioni in prima persona (spazio camera)
def pose(m):
    I=m.info; c=I['classe']; id=I['id']; P={}
    if c=='pistola':
        P['fp']=cam2arma((3,6,2),(3.9,-4.1,-9.8),.78); P['mira']=cam2arma((0,0,0),(0,-I['mira']*.78,-10.6),.78); P['tp']=tp((0,-3.6,-2.2),s=.66)
    elif c=='pesante':
        P['fp']=cam2arma((4,24,2),(6.6,-1.9,-9.6),.58); P['mira']=cam2arma((2,16,2),(5.2,-1.8,-9.6),.58); P['tp']=tp((0,-3.4,-1.5),s=.6)
    elif c=='lunga':
        s=.62
        if I.get('motosega'): P['fp']=cam2arma((10,26,4),(5.8,-3.0,-8.8),.6); P['mira']=P['fp']; P['tp']=tp((0,-3.4,-1.8),s=.64)
        else:
            P['fp']=cam2arma((2,7,3),(3.9,-4.5,-9.0),s)
            if I.get('zoom'): P['mira']=cam2arma((0,0,0),(0,0,-7.3),1.0)
            else: P['mira']=cam2arma((0,0,0),(0,-I['mira']*s,-6.8),s)
            P['tp']=tp((0,-3.6,-2.2),s=.66)
    else:
        L=I['punta']; due='mano_s' in {q.bone for q in m.cubi}
        s={'coltello':.75,'artiglio':.8}.get(id,.62 if L<17 else .52)
        P['fp']=cam2arma((-24,14,16) if not due else (-22,20,22),(5.6,-5.6,-12.0),s,42); P['tp']=tp((0,-2.6,-1.2),s=.7 if L<17 else .62)
        if id in('coltello','artiglio'): P['fp']=cam2arma((-38,16,14),(4.8,-4.4,-10.5),s,35)
    return P
