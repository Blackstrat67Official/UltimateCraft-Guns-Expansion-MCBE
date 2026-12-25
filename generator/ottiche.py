"""Vista attraverso i cannocchiali: immagini da 1008 pixel, alte quanto lo schermo, disegnate da ui/hud_screen.json quando si mira.
Ogni ottica ha il suo reticolo; il centro e' illuminato, cosi' si vede anche di notte. """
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
    t=d/vel; return .5*g*t*t/d/math.tan(fov/2*D)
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
def r_polare(v):   # la stella polare al centro, il Grande Carro in basso a sinistra che la indica
    croce(v,.16,.95,.0028,.66,.012); v.anello(.44,.0028); [v.riga(.44*math.cos(a*D),.44*math.sin(a*D),(.47 if a%30 else .50)*math.cos(a*D),(.47 if a%30 else .50)*math.sin(a*D),.0028) for a in range(0,360,10)]
    for i in range(1,6): [v.riga(s*(.16+i*.055),-.013,s*(.16+i*.055),.013,.0028) for s in(1,-1)]; v.riga(-.016,.16+i*.055,.016,.16+i*.055,.0028)
    [v.riga(*a,*b,.0022,op=.55) for a,b in zip(CARRO,CARRO[1:]+CARRO[3:4])]
CARRO=[(-.66,.30),(-.585,.265),(-.52,.30),(-.45,.335),(-.44,.415),(-.335,.425),(-.31,.335)]
# luci: rettangoli (x, y, larghezza, altezza, gradi) in frazioni di mezza lente
_x=lambda v,l,s:[(d*(v+l/2),0,l,s,0) for d in(1,-1)]+[(0,d*(v+l/2),s,l,0) for d in(1,-1)]
OTTICHE={'caccia':(r_caccia,'rosso',[(0,0,.011,.011,45)]+_x(.012,.05,.0035)),'mildot':(r_mildot,'rosso',[(0,0,.009,.009,45)]+_x(.012,.10,.0035)+[(0,q*.055,.008,.008,45) for q in(4,6,8)]),
 'scala':(r_scala,'rosso',[(s*.026,.026,.074,.0085,s*45) for s in(1,-1)]),'balestra':(r_balestra,'rosso',[(0,0,.012,.012,45)]+[(0,caduta(d),.008,.008,45) for d in TACCHE]),
 'railgun':(r_railgun,'ciano',[(0,0,.014,.014,45)]+_x(.05,.06,.005)),'termico':(r_termico,'arancio',[(0,0,.013,.013,45)]+_x(.03,.045,.005))}
OTTICHE['polare']=(r_polare,'ciano',[(0,0,.012,.012,45)]+[(0,0,l,.0045,a) for l,a in((.17,0),(.17,90),(.085,45),(.085,135))]+[(x,y,.012,.012,45) for x,y in CARRO])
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
numero=lambda id:list(OTTICHE).index(OTTICA_DI[id])+1
def vista(t):
    """la vista intera, con il centro acceso"""
    g=texture(t)[:N_,:N_].astype(float)
    for cx,cy,w,h,gr in OTTICHE[t][2]:
        m=np.zeros((N_*2,N_*2),np.uint8); R=cv2.boxPoints(((float((MEZZO+cx*MEZZO)*2),float((MEZZO+cy*MEZZO)*2)),(max(3.,w*MEZZO*2),max(3.,h*MEZZO*2)),gr)); cv2.fillConvexPoly(m,np.round(R*16).astype(int),255,cv2.LINE_AA,4)
        a=cv2.resize(m,(N_,N_),interpolation=cv2.INTER_AREA)[...,None]/255; g[...,:3]=g[...,:3]*(1-a)+np.array(TINTE[OTTICHE[t][1]])*a; g[...,3:]=np.maximum(g[...,3:],a*255)
    return g.round().clip(0,255).astype(np.uint8)
# ---- binocoli: larghi una volta e mezza l'altezza dello schermo, due cerchi uniti o uno schermo digitale
LARGO=1.5
class VistaL(Vista):
    def __init__(v): w=round(N_*LARGO); yy,xx=np.mgrid[0:N_,0:w]; v.y=(yy-MEZZO+.5)/MEZZO; v.x=(xx-w/2+.5)/MEZZO; v.r=np.hypot(v.x,v.y); v.c=np.zeros((N_,w,3)); v.a=np.zeros((N_,w))
    def scritta(v,t,x,y,s=.5,col=(6,6,7)):
        w=v.x.shape[1]; m=np.zeros((N_*2,w*2),np.uint8); (l,h),_=cv2.getTextSize(t,0,s*2,3); cv2.putText(m,t,(int((x+LARGO)*N_-l/2),int((y+1)*N_+h/2)),0,s*2,255,3,cv2.LINE_AA); v.sopra(col,cv2.resize(m,(w,N_),interpolation=cv2.INTER_AREA)/255*.92)
def b_classico(v):
    v.riga(-.30,0,.30,0,.0032); v.riga(0,-.05,0,.22,.0032)
    for i in range(1,6): l=.030 if i%2==0 else .017; [v.riga(s*i*.06,-l,s*i*.06,l,.0032) for s in(1,-1)]; i%2==0 and [v.scritta(str(i*5),s*i*.06,-.065,.42) for s in(1,-1)]
    for i in range(1,4): v.riga(-.018,i*.07,.018,i*.07,.0032)
def b_laser(v):
    R=dict(col=(255,58,44)); [v.riga(sx*.13,sy*.10,sx*.13,sy*.055,.006,**R) or v.riga(sx*.13,sy*.10,sx*.085,sy*.10,.006,**R) for sx in(1,-1) for sy in(1,-1)]; v.punto(0,0,.006,**R)
    for s in(1,-1): v.riga(s*.17,0,s*.42,0,.0032); [v.riga(s*(.17+i*.05),-.014,s*(.17+i*.05),.014,.0032) for i in range(6)]
    v.riga(0,.14,0,.40,.0032); [v.riga(-.014,.14+i*.05,.014,.14+i*.05,.0032) for i in range(6)]; v.scritta('LASER 905',-.0,-.62,.42,(255,58,44))
def b_calore(v):
    O=dict(col=(255,176,84)); [v.riga(sx*1.10,sy*.66,sx*1.10,sy*.54,.007,**O) or v.riga(sx*1.10,sy*.66,sx*.98,sy*.66,.007,**O) for sx in(1,-1) for sy in(1,-1)]; [v.riga(s*.05,0,s*.16,0,.0045,**O) or v.riga(0,s*.05,0,s*.16,.0045,**O) for s in(1,-1)]; v.punto(0,0,.007,**O)
    [v.sopra((np.array([90,30,130])*(1-u)+np.array([255,196,90])*u),((np.abs(v.x-1.02)<.014)&(np.abs(v.y-(.36-u*.72))<.0185)).astype(float)*.95) for u in np.linspace(0,1,21)]; v.scritta('WHITE HOT',-.92,-.60,.42,(255,176,84))
BINO={'binocolo':b_classico,'telemetro':b_laser,'termobinocolo':b_calore}; numero_b=lambda t:len(OTTICHE)+1+list(BINO).index(t)
def vista_b(t):
    v=VistaL(); BINO[t](v)
    if t=='termobinocolo':   # schermo con gli angoli tondi, viola e a righe
        d=np.hypot(np.maximum(np.abs(v.x)-1.02,0),np.maximum(np.abs(v.y)-.60,0))-.16; al=.17*(d<0)*(1+.35*np.sin(v.y*420)); v.c=(v.c*v.a[...,None]+np.array([120,40,150.])*(al*(1-v.a))[...,None])/np.maximum(v.a+al*(1-v.a),1e-6)[...,None]; v.a=v.a+al*(1-v.a)
    else:
        q=[np.hypot(v.x-s*.40,v.y)-.88 for s in(1,-1)]; d=np.minimum(*q); v.sopra((70,110,170),.16*np.clip(1+d/.12,0,1)*(d<0)*np.clip(.5-v.y*.6,0,1))
    v.sopra((0,0,0),.92*np.clip(1+d/.14,0,1)**2.2); v.sopra((3,3,4),np.clip(d*MEZZO+.5,0,1)); return np.dstack([v.c,v.a*255]).round().clip(0,255).astype(np.uint8)
def scrivi_ottiche(RP,PNG):
    """La vista e' un'immagine del riquadro (hud.py), non un modello in mano: il gioco non disegna in modo affidabile le trasparenze sfumate degli oggetti in prima persona, soprattutto con le Vibrant Visuals"""
    for t in OTTICHE: PNG(f"{RP}/textures/ui/arsenale/ottica_{numero_t(t)}.png",vista(t))
    for t in BINO: PNG(f"{RP}/textures/ui/arsenale/ottica_{numero_b(t)}.png",vista_b(t))
    PNG(f"{RP}/textures/ui/arsenale/nero.png",np.full((8,8,4),(3,3,4,255),np.uint8))
numero_t=lambda t:list(OTTICHE).index(t)+1
if __name__=='__main__':
    import sys; bg=cv2.imread(sys.argv[2])[...,:3]; H,W=720,1560; T=[]
    for t in OTTICHE:
        im=cv2.resize(bg,(W,H),interpolation=cv2.INTER_AREA).astype(float); v=cv2.resize(vista(t),(H,H),interpolation=cv2.INTER_AREA).astype(float); a=v[...,3:]/255; x=(W-H)//2; im[:,x:x+H]=im[:,x:x+H]*(1-a)+v[...,[2,1,0]]*a; im[:,:x]=im[:,x+H:]=(4,3,3); T.append(cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[r:r+2]) for r in range(0,len(T)-1,2)]))
