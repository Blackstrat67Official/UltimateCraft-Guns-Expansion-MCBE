"""Vista attraverso i cannocchiali: un piano a se', con texture propria da 1024 pixel e trasparenze sfumate (entity_alphablend).
Ogni ottica ha il suo reticolo; il centro e' illuminato, cosi' si vede anche di notte. Origine al centro, 10 unita' = lato della texture."""
from lib import *
N_=1008; LENTE=.925; MEZZO=N_/2   # il bordo destro della texture tiene i campioni di colore
TINTE={'rosso':(255,46,38),'ciano':(70,226,255),'arancio':(255,150,40),'nero':(4,4,5)}
class Vista:
    def __init__(v): v.y,v.x=(np.mgrid[0:N_,0:N_]-MEZZO+.5)/MEZZO; v.r=np.hypot(v.x,v.y); v.c=np.zeros((N_,N_,3)); v.a=np.zeros((N_,N_))
    def sopra(v,col,al):
        al=np.clip(al,0,1); f=al+v.a*(1-al); k=np.where(f>1e-6,f,1)[...,None]; v.c=(np.array(col,float)*al[...,None]+v.c*(v.a*(1-al))[...,None])/k; v.a=f
    def sd(v,d,col=(6,6,7),op=.96): v.sopra(col,np.clip(.5-d*MEZZO,0,1)*op)          # d = distanza dal bordo della figura, in frazioni
    def riga(v,x0,y0,x1,y1,s,**k): dx,dy=x1-x0,y1-y0; t=np.clip(((v.x-x0)*dx+(v.y-y0)*dy)/(dx*dx+dy*dy+1e-12),0,1); v.sd(np.hypot(v.x-x0-t*dx,v.y-y0-t*dy)-s/2,**k)
    def punto(v,x,y,r,**k): v.sd(np.hypot(v.x-x,v.y-y)-r,**k)
    def anello(v,r,s,a0=None,a1=None,**k):
        d=np.abs(v.r-r)-s/2
        if a0 is not None: g=np.degrees(np.arctan2(-v.y,v.x))%360; d=np.where((g>=a0)&(g<=a1),d,1)
        v.sd(d,**k)
    def scritta(v,t,x,y,s=.5):
        m=np.zeros((N_*2,N_*2),np.uint8); (w,h),_=cv2.getTextSize(t,0,s*2,3); cv2.putText(m,t,(int((x+1)*N_-w/2),int((y+1)*N_+h/2)),0,s*2,255,3,cv2.LINE_AA); v.sopra((6,6,7),cv2.resize(m,(N_,N_),interpolation=cv2.INTER_AREA)/255*.92)
def croce(v,vuoto,fine,sp,grosso=None,sg=.02,lati='nsew'):
    """fili sottili dal centro, che diventano barre verso il bordo"""
    for l,(dx,dy) in {'n':(0,-1),'s':(0,1),'e':(1,0),'w':(-1,0)}.items():
        if l not in lati: continue
        v.riga(dx*vuoto,dy*vuoto,dx*fine,dy*fine,sp)
        if grosso: v.riga(dx*grosso,dy*grosso,dx*.95,dy*.95,sg)
def r_caccia(v): croce(v,.035,.95,.0035,.36,.026); [v.riga(s*.33,0,s*.37,0,.012) for s in(1,-1)]; v.riga(0,.33,0,.37,.012)
def r_mildot(v):
    croce(v,.03,.95,.003,.62,.020)
    for i in range(1,11):
        q=i*.055; l=.016 if i%2 else .028
        for s in(1,-1): v.riga(s*q,-l,s*q,l,.003)
        v.riga(-l,q,l,q,.003); v.riga(-l*.8,-q,l*.8,-q,.003) if i<9 else None
        if i%2==0: v.scritta(str(i),.055,q,.52); [v.scritta(str(i),s*q,.060,.44) for s in(1,-1)]
    for i in range(2,9):   # griglia di anticipo sotto il centro
        for k in range(1,i): [v.punto(s*k*.0275*2,i*.055,.0032) for s in(1,-1) if i%2==0]
    v.riga(-.60,.60,-.28,.60,.003); [v.riga(-.60+i*.064,.60,-.60+i*.064,.60-.17/(i+1.4),.003) for i in range(6)]; v.scritta('RANGE',-.44,.65,.44)
def r_scala(v):
    croce(v,.10,.95,.003,.55,.018,'ew'); v.riga(0,.62,0,.95,.018)
    for i,(q,l) in enumerate(((.10,.050),(.17,.040),(.25,.032),(.34,.025),(.44,.019))): v.riga(-l,q,l,q,.0038); v.scritta(str(i+4),l+.045,q,.56)
    v.riga(0,.085,0,.62,.003)
    for i in range(1,7): [v.riga(s*(.10+i*.055),-.014,s*(.10+i*.055),.014,.003) for s in(1,-1)]
    P=[(-.62+.30*t,.56-.20*(1-(1-t)**2.0)*-1*-1) for t in np.linspace(0,1,14)]; [v.riga(*a,*b,.0035) for a,b in zip(P,P[1:])]; v.riga(-.62,.60,-.32,.60,.0035); [v.scritta(str(n),x,.555-.20*(1-(1-(x+.62)/.30)**2)-.026,.46) for n,x in((8,-.56),(6,-.47),(4,-.36))]
def caduta(d,vel=3.4,g=.018,fov=32):
    """posizione della tacca per un bersaglio a d blocchi: caduta del dardo (SPECIALI in dati.py) vista con lo zoom della balestra (fov in dati.py)"""
    t=d/vel; return .5*g*t*t/d/math.tan(fov/2*D)*(7.3*math.tan(70.25/2*D))/5
TACCHE=(30,50,70,90)
def r_balestra(v):
    v.anello(.66,.004); croce(v,.66,.95,.018); [v.riga(s*.03,0,s*.16,0,.005) for s in(1,-1)]
    for d,l in zip(TACCHE,(.10,.08,.06,.045)): q=caduta(d); [v.riga(s*.022,q,s*(.022+l),q,.0045) for s in(1,-1)]; v.scritta(str(d),-.022-l-.05,q,.50)
def r_railgun(v):
    v.anello(.52,.004); v.anello(.50,.012,20,70); v.anello(.50,.012,110,160); v.anello(.50,.012,200,250); v.anello(.50,.012,290,340); croce(v,.60,.95,.010)
    [v.riga(s*.56*math.cos(a*D),.56*math.sin(a*D),s*(.60 if a%15 else .63)*math.cos(a*D),(.60 if a%15 else .63)*math.sin(a*D),.003) for a in range(-45,46,5) for s in(1,-1)]
    [v.riga(sx*.20,sy*.20,sx*.20,sy*.14,.005) or v.riga(sx*.20,sy*.20,sx*.14,sy*.20,.005) for sx in(1,-1) for sy in(1,-1)]
def r_termico(v):
    [v.riga(sx*.62,sy*.52,sx*.62,sy*.42,.006,col=(255,170,70)) or v.riga(sx*.62,sy*.52,sx*.52,sy*.52,.006,col=(255,170,70)) for sx in(1,-1) for sy in(1,-1)]
    croce(v,.08,.40,.004); [v.riga(s*(.12+i*.07),-.012,s*(.12+i*.07),.012,.004) for i in range(5) for s in(1,-1)]
# luci: rettangoli (x, y, larghezza, altezza, gradi) in frazioni di mezza lente
_x=lambda v,l,s:[(d*(v+l/2),0,l,s,0) for d in(1,-1)]+[(0,d*(v+l/2),s,l,0) for d in(1,-1)]
OTTICHE={'caccia':(r_caccia,'rosso',[(0,0,.011,.011,45)]+_x(.012,.05,.0035)),'mildot':(r_mildot,'rosso',[(0,0,.009,.009,45)]+_x(.012,.10,.0035)+[(0,q*.055,.008,.008,45) for q in(4,6,8)]),
 'scala':(r_scala,'rosso',[(s*.026,.026,.074,.0085,s*45) for s in(1,-1)]),'balestra':(r_balestra,'rosso',[(0,0,.012,.012,45)]+[(0,caduta(d),.008,.008,45) for d in TACCHE]),
 'railgun':(r_railgun,'ciano',[(0,0,.014,.014,45)]+_x(.05,.06,.005)),'termico':(r_termico,'arancio',[(0,0,.013,.013,45)]+_x(.03,.045,.005))}
OTTICA_DI={'aquila':'caccia','artico':'mildot','tuono':'mildot','drago':'scala','svk63':'scala','xb4':'balestra','rg1':'railgun','a_scope':'scala','n_thermal':'termico'}
def texture(t):
    v=Vista(); r=v.r; OTTICHE[t][0](v); S=lambda a,b:(lambda u:u*u*(3-2*u))(np.clip((r-a)/(b-a),0,1))
    if t=='termico': v2=v.a.copy(); al=.16*(r<LENTE); f=v.a+al*(1-v.a); v.c=(v.c*v.a[...,None]+np.array([120,40,150.])*(al*(1-v.a))[...,None])/np.maximum(f,1e-6)[...,None]; v.a=f
    # vetro: riflesso azzurro sul bordo e due archi di luce, appena visibili
    v.sopra((70,110,170),.20*S(.70,.90)*(r<LENTE)*np.clip(.5-v.y*.6-v.x*.3,0,1)); v.sopra((225,235,255),.10*np.clip(1-np.abs(np.hypot(v.x-.10,v.y-.12)-.86)/.035,0,1)**1.5*np.clip((-v.x-v.y-.55)*1.6,0,1))
    v.sopra((0,0,0),.90*S(.78,LENTE)**1.8)                                           # ombra morbida verso il bordo
    v.sopra((3,3,4),np.clip((r-LENTE)*MEZZO+.5,0,1))
    g=np.clip((-v.x*.6-v.y*.8)/np.maximum(r,1e-6),-1,1); q=np.clip(1-np.abs(r-(LENTE+.012))/.011,0,1); v.sopra((62,66,74),q*(.25+.75*np.clip(g,0,1)))     # smusso metallico dell'oculare
    q=np.clip(1-np.abs(r-(LENTE+.034))/.004,0,1); v.sopra((34,36,41),q*.9)
    o=np.zeros((1024,1024,4),np.uint8); o[:N_,:N_]=np.dstack([v.c,v.a*255]).round().clip(0,255)
    for i,(n,c) in enumerate(TINTE.items()): o[i*16:i*16+16,N_+2:]=(*c,255 if n=='nero' else 26)
    o[N_:]=(3,3,4,255); return o
def modello(t):
    m=Modello('ottica_'+t); m.W=1024; k=list(TINTE); camp=lambda n:{'south':(N_+6,k.index(n)*16+4,8,8)}
    with m.osso('ottica',(0,0,0)):
        q=m.b((0,0,0),(10,10,.02),'nero',facce=['south'],bordo=False); q.uv={'south':(0,0,N_,N_)}
        for s in(1,-1):
            for c,d in(((s*20,0,0),(30.02,70,.02)),((0,s*20,0),(10.02,30.02,.02))): q=m.b(c,d,'nero',facce=['south'],bordo=False); q.uv=camp('nero')
    m.genitore['ottica_luce']='ottica'
    with m.osso('ottica_luce',(0,0,0)):
        for x,y,w,h,g in OTTICHE[t][2]: q=m.b((x*5,-y*5,.03),(w*5,h*5,.01),'nero',(0,0,-g),facce=['south'],bordo=False); q.uv=camp(OTTICHE[t][1])
    return m
RC_OTTICA="controller.render.arsenale.vista_ottica"
def scrivi_ottiche(RP,J,ATT):
    for t in OTTICHE:
        p=f"{RP}/textures/entity/ucge_ottiche/{t}.png"; import os; os.makedirs(os.path.dirname(p),exist_ok=True); cv2.imwrite(p,texture(t)[...,[2,1,0,3]],[cv2.IMWRITE_PNG_COMPRESSION,9]); J(f"{RP}/models/entity/arsenale/ottica_{t}.geo.json",esporta_geo(modello(t),f"geometry.arsenale.ottica_{t}"))
    si=f"(c.is_first_person ?? 0.0) && q.is_sneaking && !({ATT})"
    J(f"{RP}/render_controllers/arsenale_ottiche.render_controllers.json",{"format_version":"1.8.0","render_controllers":{RC_OTTICA:{"geometry":"Geometry.ottica","materials":[{"*":"Material.ottica"},{"ottica_luce":"Material.luce"}],"textures":["Texture.ottica"],"part_visibility":[{"*":si}]}}})
def aggiungi(d,t):
    """la vista dell'ottica in un attachable"""
    d['materials']['ottica']="entity_alphablend"; d['materials'].setdefault('luce',"entity_emissive_alpha"); d['textures']['ottica']=f"textures/entity/ucge_ottiche/{t}"; d['geometry']['ottica']=f"geometry.arsenale.ottica_{t}"; d['render_controllers']=[x for x in d['render_controllers'] if x!=RC_OTTICA]+[RC_OTTICA]
if __name__=='__main__':
    import sys; bg=cv2.imread('/mnt/user-data/uploads/a0749c9f-image.jpg'); g2=cv2.imread('/mnt/user-data/uploads/4f757fb3-image.jpg'); T=[]
    for i,t in enumerate(OTTICHE):
        b=(g2[300:760,560:1020] if i%2==0 else bg[380:680,900:1200]); b=cv2.resize(b,(N_,N_),interpolation=cv2.INTER_LINEAR).astype(float); x=texture(t)[:N_,:N_].astype(float); a=x[...,3:]/255; im=x[...,:3][...,::-1]*a+b*(1-a)
        for cx,cy,w,h,gr in OTTICHE[t][2]:
            R=cv2.boxPoints(((float(MEZZO+cx*MEZZO),float(MEZZO+cy*MEZZO)),(max(1.5,w*MEZZO),max(1.5,h*MEZZO)),gr)); cv2.fillConvexPoly(im,np.round(R*16).astype(int),TINTE[OTTICHE[t][1]][::-1],cv2.LINE_AA,4)
        T.append(cv2.resize(im,(640,640),interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[:3]),np.hstack(T[3:])]))
