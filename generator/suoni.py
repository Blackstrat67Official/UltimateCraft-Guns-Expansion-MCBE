"""Sounds of the pack: real recordings (registrazioni/, all CC0, see SOUND_CREDITS.md) cut, layered and mastered here.
Every shot is made of three sounds played together by the script: the shot, the answer of the place (open air, room, cave) and,
for the players far away, a distant boom."""
import numpy as np, subprocess, os
from numba import njit
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
from fractions import Fraction
SR=44100; rng=np.random.default_rng(7); QUI=os.path.dirname(os.path.abspath(__file__)); _m={}
t_=lambda d:np.arange(int(SR*d))/SR
rum=lambda d:rng.standard_normal(int(SR*d))
def filtro(x,tipo,f,o=2): return sosfilt(butter(o,f,tipo,fs=SR,output='sos'),x)
pb=lambda x,f,o=2:filtro(x,'low',f,o); pa=lambda x,f,o=2:filtro(x,'high',f,o); bp=lambda x,a,b,o=2:filtro(x,'band',[a,b],o)
def reg(n):
    if n not in _m: _m[n]=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'{QUI}/registrazioni/{n}.flac','-f','f64le','-'],capture_output=True,check=True).stdout,'<f8')
    return _m[n].copy()
def quante(n): return sum(1 for f in os.listdir(QUI+'/registrazioni') if f.rsplit('_',1)[0]==n)
def vel(x,v):   # piu' lento e grave (v<1) o piu' veloce e acuto
    f=Fraction(1/v).limit_denominator(60); return resample_poly(x,f.numerator,f.denominator)
def lungo(x,n): return x[:n] if len(x)>=n else np.concatenate([x,np.zeros(n-len(x))])
@njit(cache=True)
def inviluppo(x,att,ril):
    o=np.empty_like(x); e=0.
    for i in range(len(x)):
        a=abs(x[i]); e=a+(e-a)*(att if a>e else ril); o[i]=e
    return o
def comprimi(x,k,ril=.018,fondo=-66,att=.0004):
    """output level = level^k: brings up the quiet end of a recording; below 'fondo' dB it closes, so the hiss stays down"""
    x=x/np.abs(x).max(); e=inviluppo(x,np.exp(-1/(att*SR)),np.exp(-1/(ril*SR)))+1e-7; g=e**(k-1); s=10**(fondo/20); return x*g*np.minimum(1,(e/s)**1.6)
def sfuma(x,a=.0008,b=.04):
    x=x.copy(); n=max(2,int(a*SR)); x[:n]*=np.linspace(0,1,n); n=min(len(x),int(b*SR)); x[-n:]*=np.cos(np.linspace(0,np.pi/2,n))**2; return x
def salva(n,x,cart,liv=-13,tetto=.94,q=5):
    """level measured on the loudest 60 ms, so all the weapons keep the balance decided here; soft limiter"""
    x=pa(x,32); w=int(.06*SR); r=np.sqrt(np.convolve(x**2,np.ones(w)/w,'same').max()) if len(x)>w else np.sqrt((x**2).mean()); x=x*10**(liv/20)/r
    a=np.abs(x); x=np.where(a>.6,np.sign(x)*(.6+(tetto-.6)*np.tanh((a-.6)/(tetto-.6))),x); os.makedirs(cart,exist_ok=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f64le','-ar',str(SR),'-ac','1','-i','-','-c:a','libvorbis','-q:a',str(q),'-map_metadata','-1','-fflags','+bitexact','-flags:a','+bitexact','-serial_offset','1',f'{cart}/{n}.ogg'],input=sfuma(x,.0004,min(.06,len(x)/SR/3)).tobytes(),check=True)

# ---------------------------------------------------------------- spari
# arma: registrazione, velocita', durata, corpo, colpo grave (Hz, forza), brillantezza, secondo strato (registrazione, velocita', forza), livello dB
VOCI={
'vipera':('ppq',1.0,.42,.5,(74,.5),1.0,None,-13.5),'falco':('ppq',1.07,.42,.4,(82,.4),1.15,None,-13.5),'scorpione':('ppq',1.14,.34,.35,(88,.35),1.1,('ppsh',1.1,.3),-14),
'centurione':('m1911',.98,.5,.7,(62,.7),.9,None,-13),'tk30':('bersa',.9,.46,.6,(72,.6),1.2,('ppsh',.92,.35),-13),'titano':('m1911',.8,.7,1.0,(46,1.1),.95,('m1917',.95,.5),-11.5),
'sceriffo':('sw',.88,.62,.8,(54,.8),1.1,('m1911',.86,.35),-12),'mastino':('sw',1.0,.55,.7,(60,.7),1.25,None,-12.3),
'vespa':('ppsh',1.08,.32,.4,(84,.4),1.1,None,-14),'cobra':('m45',1.0,.36,.5,(76,.5),1.0,None,-14),'gangster':('m45',.86,.42,.8,(60,.7),.85,('m1911',.95,.4),-13.3),'mantide':('ppsh',1.22,.24,.3,(96,.35),1.15,None,-14.8),'um45':('m45',.92,.4,.75,(64,.65),.9,('m1911',1.05,.3),-13.5),
'lupo':('ar15',1.0,.5,.6,(66,.65),1.15,None,-12.5),'grifone':('ar15',1.06,.48,.5,(70,.6),1.05,('sks',1.1,.25),-12.6),'gx36':('ar15',.94,.48,.6,(64,.65),1.0,None,-12.5),
'orso':('ak',1.0,.55,.8,(56,.8),1.0,None,-12),'drago':('sks',.92,.62,.8,(54,.85),1.05,('ar15',.84,.4),-11.8),'veterano':('m1917',1.06,.62,.7,(54,.8),1.05,None,-11.6),'svk63':('mosin',1.05,.7,.8,(52,.85),1.05,('ak',.92,.3),-11.5),
'aquila':('tikka',1.0,.95,.8,(50,.9),1.1,None,-11.2),'artico':('m1917',.93,.95,.9,(46,1.0),1.1,('tikka',.92,.45),-11),'tuono':('m1917',.72,1.1,1.3,(36,1.4),1.0,('nova',.74,.6),-10),'cacciatore':('marlin',1.0,.75,.7,(58,.75),1.1,None,-12),
'rinoceronte':('nova',.96,.75,1.0,(48,1.1),.95,None,-11.3),'doppietta':('model12',.86,.85,1.2,(44,1.2),.9,('nova',.86,.35),-10.8),'bufalo':('daly',1.05,.6,.9,(52,.9),1.0,None,-11.6),'ks12':('mossberg',1.0,.62,.95,(50,1.0),.95,None,-11.5),
'martello_mg':('mosin',1.08,.42,.9,(56,.9),.95,('ak',1.0,.5),-11.8),'stub12':('model12',1.02,.7,1.05,(50,1.1),1.0,('daly',.98,.4),-11.2),'p9b':('ppq',1.1,.34,.4,(84,.4),1.1,('m45',1.1,.3),-13.8),'c9':('m45',1.1,.4,.5,(72,.5),1.1,('ppq',.94,.4),-13.6),'hr50':('ak',.82,.7,1.05,(46,1.05),1.0,('m1917',.9,.5),-11),'lmg7':('sks',1.04,.4,.7,(60,.7),1.05,('ar15',.98,.4),-12.2),
'tempesta':('ar15',1.12,.2,.5,(74,.7),1.0,None,-13),
'opus':('ar15',.93,.55,.55,(62,.6),.95,('sks',1.16,.22),-12.8),
'last_word':('sw',.82,.72,.95,(49,.95),1.05,('m1911',.8,.4),-11.5),'polaris':('tikka',.93,1.05,.85,(46,.95),1.15,('m1917',.9,.3),-11),'cinder':('nova',.85,.85,1.15,(43,1.25),.85,('mossberg',.8,.4),-10.9),
'fiend':('ak',.88,.62,1.0,(49,1.0),.95,('sks',.84,.35),-11.6),
'flint':('model12',1.12,.72,1.0,(58,1.0),.62,('sw',.74,.4),-11.6),'musket':('m1917',.74,1.05,1.25,(42,1.25),.62,('model12',.8,.55),-10.7),'tromb':('model12',.72,1.1,1.45,(38,1.45),.6,('nova',.7,.6),-10.3),'tri12':('mossberg',.92,.72,1.05,(48,1.1),.95,('model12',.95,.35),-11.1),'p57':('ppq',1.2,.36,.35,(90,.35),1.3,('ar15',1.3,.22),-13.6),'hx64':('m45',1.2,.3,.4,(86,.4),1.15,('ppsh',1.16,.35),-14.2),
'stormglass':('ppsh',1.02,.34,.45,(82,.45),1.2,('ppq',1.2,.3),-13.7),'leviathan':('daly',.84,.75,1.1,(44,1.15),.85,('nova',.8,.35),-11.2),
}
# armi uniche: allo sparo si aggiunge una risonanza (Hz, forza, durata), come di ceramica
RISONANZA={'opus':((1174.7,.050,.16),(1760.,.034,.12),(2637.,.018,.08)),'last_word':((587.3,.055,.24),(1174.7,.022,.15)),'polaris':((1568.,.036,.34),(2349.3,.026,.26),(3136.,.014,.18)),'cinder':((87.3,.10,.30),(130.8,.05,.22)),'fiend':((73.4,.11,.26),(110.,.06,.20),(311.,.018,.10)),'stormglass':((1864.7,.045,.07),(2793.8,.040,.10),(4186.,.022,.06)),'leviathan':((58.3,.12,.34),(87.3,.08,.28),(174.6,.03,.40))}
def campana(d,modi,att=.002): t=t_(d); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/q) for f,a,q in modi)*(1-np.exp(-t/att))
# armi silenziate di serie o con il silenziatore: registrazioni di una pistola silenziata, piu' gravi per i calibri maggiori
SIL={'pistola':(1.0,.3,(120,.18),1.0,-19),'mitra':(1.06,.26,(110,.2),.9,-19.5),'fucile':(.88,.36,(92,.32),.95,-18),'grosso':(.74,.45,(74,.45),.85,-17),'pompa':(.62,.5,(62,.6),.75,-16)}
def grave(f,d,g):   # colpo di pressione: seno breve che scende, saturato: le armoniche si sentono anche dalle casse piccole
    t=t_(d); return np.tanh(2.6*np.sin(2*np.pi*(f*t+f*1.8*.016*(1-np.exp(-t/.016)))))*np.exp(-t/(1.35/f))*g*(1-np.exp(-t/.0008))
def modella(x,t1,t2,m,fermo=.0035):
    """keeps the real attack, then replaces the uneven decay of the recording with a double exponential: t1 = body, t2 = end"""
    x=x/np.abs(x).max(); t=np.arange(len(x))/SR; e=inviluppo(x,np.exp(-1/(.0003*SR)),np.exp(-1/(.012*SR)))+1e-6; i=int(np.abs(x).argmax())/SR
    u=np.maximum(0,t-i-fermo); v=np.exp(-u/t1)*(1-m)+m*np.exp(-u/t2); q=np.clip(u/.02,0,1)*.88; g=(v/e)**q; return x*g*np.minimum(1,(e/2.5e-4)**1.2)
def brillante(x,f,db): return x+pa(x,f,1)*(10**(db/20)-1)
def sparo(nome,k,v,dur,corpo,sub,luce,strato):
    n=int(dur*SR); x=lungo(vel(reg(f'{nome}_{k}'),v),n); t1=.016+.018*corpo; a=modella(x,t1,dur*.27,.19)
    y=brillante(pa(a,160),2600,7*luce)+pb(a,500)*.5
    b=lungo(modella(pb(vel(reg(f'{nome}_{k}'),v*.64),1400),t1*1.5,dur*.25,.2),n); y+=np.tanh(b*2)*corpo*.5
    if strato: s=reg(f'{strato[0]}_{(k-1)%quante(strato[0])+1}'); y+=brillante(lungo(modella(vel(s,strato[1]),t1,dur*.27,.19),n),2600,5)*strato[2]
    y+=grave(sub[0],dur,sub[1]*.42); y=np.tanh(y*1.1)
    t=np.arange(n)/n; return y*np.minimum(1,(1-t)/.5)**1.2
# ---------------------------------------------------------------- risposta dell'ambiente
def coda(nome,k,v,dur,tau,f,ritardo=.07):   # aria aperta: il ritorno vero registrato a media distanza, spianato
    x=vel(reg(f'{nome}_{k}'),v); i=int(ritardo*SR); x=lungo(x[i:],int(dur*SR)); x=x/np.abs(x).max(); e=inviluppo(x,np.exp(-1/(.004*SR)),np.exp(-1/(.05*SR)))+1e-5
    t=np.arange(len(x))/SR; y=x/e**.78*np.minimum(1,(e/4e-4)**1.5)*(np.exp(-t/tau)+.22*np.exp(-t/(tau*2.6)))*(1-np.exp(-t/.012)); d=t_(.05); d=np.random.default_rng(k).standard_normal(len(d))*np.exp(-d/.012); d/=np.sqrt((d**2).sum()); return pb(pa(y*.35+fftconvolve(y,d)[:len(y)]*.8,70),f,1)   # un po' diffuso: il primo ritorno non deve sembrare un secondo sparo
def eco(rt,dur,luce,primi,seme):   # risposta all'impulso di un ambiente chiuso
    r=np.random.default_rng(seme); t=t_(dur); h=np.zeros(len(t))
    for lo,hi,q in((60,300,1.0),(300,1200,1.0),(1200,4000,.62*luce),(4000,11000,.32*luce)): h+=bp(r.standard_normal(len(t)),lo,hi)*np.exp(-6.9*t/(rt*q))*(1 if lo<1200 else .8*luce)
    h*=1-np.exp(-t/.009); h/=np.abs(h).max()
    for g,a in primi: h[int(g*SR)]+=a*r.choice([-1,1])*4
    return h
STANZA=eco(.42,.6,1.0,[(.0043,.8),(.0071,.7),(.0117,.6),(.0163,.5),(.0229,.45),(.031,.3)],3)
GROTTA=eco(2.3,2.3,.55,[(.021,.5),(.038,.45),(.061,.4),(.097,.34),(.143,.26),(.21,.2),(.29,.14)],5)
def riverbero(nome,k,v,ir,dur,f): x=comprimi(lungo(vel(reg(f'{nome}_{k}'),v),int(.35*SR)),.62); y=fftconvolve(x,ir)[:int(dur*SR)]; return pb(pa(y,60),f,1)
def lontano(nome,k,v,f,dur):
    x=lungo(vel(reg(f'{nome}_{k}'),v),int(dur*SR)); x=comprimi(x,.5,.05,-60); y=pb(pb(x,f),f*1.6); t=np.arange(len(y))/SR; y=y/np.abs(y).max()*(1-np.exp(-t/.004))*(np.exp(-t/.34)+.25*np.exp(-t/.9)); d=t_(.09); d=np.random.default_rng(k).standard_normal(len(d))*np.exp(-d/.025); d/=np.sqrt((d**2).sum()); y=y*.4+fftconvolve(y,d)[:len(y)]*.8; e=int(.31*SR); y[e:]+=pb(y[:-e],f*.6)*.35; return y
CODE={'pistola':('m_ppq',1.0,.95,.17,5200,-20.5,('ppq',1.0)),'fucile':('m_ar15',1.0,1.25,.25,4800,-18.5,('ar15',1.0)),'pesante':('m_tikka',.94,1.8,.42,4200,-16.5,('m1917',.9)),'pompa':('m_nova',.95,1.4,.3,3600,-17.5,('nova',.92)),'silenziata':('m_sil',1.0,.5,.1,3400,-29,('ppq_sil',1.0))}

# ---------------------------------------------------------------- meccaniche, lame, esplosioni
def mecc(n,k=1,v=1.0,comp=.72,basso=0): 
    x=comprimi(vel(reg(f'{n}_{k}'),v),comp,.02,-50); x=pa(x,90); return pb(x,8500,1)+bp(x,150,900,1)*.9+(pb(vel(x,.7),700)[:len(x)]*basso if basso else 0)   # microfoni vicinissimi: meno punta, piu' corpo
def mett(L):
    d=max(s+len(x)/SR for s,x in L); o=np.zeros(int(SR*d)+2)
    for s,x in L: i=int(s*SR); o[i:i+len(x)]+=x
    return o
def metallo(d,modi,colpo=.5):   # modi di vibrazione di un pezzo di metallo
    t=t_(d); return sum(a*np.sin(2*np.pi*f*t+f)*np.exp(-t/q) for f,a,q in modi)+pa(rum(d),3000)*np.exp(-t/.0016)*colpo
def bossolo(seme,grosso=False):
    r=np.random.default_rng(seme); s=.45 if grosso else 1; o=[]; T=0; g=1.
    for i in range(5):
        d=.2; m=[(f*s*r.uniform(.985,1.015),a*r.uniform(.6,1),q) for f,a,q in((3120,.7,.03),(4870,1,.045),(7350,.7,.03),(9900,.4,.018))]; o.append((T,metallo(d,m,.35)*g)); T+=r.uniform(.05,.12)*(.75**i)+.018; g*=r.uniform(.4,.65)
    return mett(o)
def ronzio(d,giri,seme):  # motosega a due tempi: scoppi del motore attraverso la marmitta, piu' la catena
    r=np.random.default_rng(seme); n=int(d*SR); x=np.zeros(n); p=0.
    while p<n: i=int(p); x[i]=r.uniform(.75,1.15); p+=SR/giri*r.normal(1,.012)
    t=t_(.05); ir=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/q) for f,a,q in((170,1,.012),(420,.9,.007),(980,.7,.004),(2300,.45,.002),(4100,.2,.0012))); y=np.tanh(fftconvolve(x,ir)[:n]*1.6)
    c=bp(r.standard_normal(n),2500,9000)*(.55+.45*np.sin(2*np.pi*giri*1.7*np.arange(n)/SR)); return y+c*.16
def boato(d,seme):   # esplosione: colpi di fucile a pompa e di grosso calibro molto rallentati, pressione, detriti che ricadono
    r=np.random.default_rng(seme); n=int(d*SR); t=np.arange(n)/SR; k=seme%2+1; y=np.zeros(n)
    for nome,v,g,t1 in(('nova',.46,1.,.09),('m1917',.38,.9,.13),('m_tikka',.5,.7,.2)): y+=brillante(lungo(modella(vel(reg(f'{nome}_{k}'),v),t1,d*.24,.3,.01),n),1500,8)*g
    y+=pb(r.standard_normal(n),150)*np.exp(-t/(d*.2))*3+grave(40,d,.9); y=np.tanh(y*1.3)
    for _ in range(46): i=int((.18+r.exponential(.32))*SR); m=int(.02*SR); y[i:i+m]+=(bp(r.standard_normal(m),900,5200)*np.exp(-np.arange(m)/SR/.004)*r.uniform(.03,.16))[:max(0,n-i)] if i<n else 0
    return y*np.minimum(1,(d-t)/(d*.3))

def silenziato(k,v,dur,sub,luce):
    n=int(dur*SR); x=lungo(vel(reg(f'ppq_sil_{k}'),v),n); a=modella(x,.013,dur*.2,.09); return np.tanh((pa(a,130)*luce+pb(a,700)*1.1+grave(sub[0],dur,sub[1]))*1.2)

def tutti(c):
    """writes every ogg and returns {event: [files]}; files that share an event are picked at random by the game"""
    E={}
    def S(ev,x,liv=-16,i=None,**k): n=ev+(f'_{i}' if i else ''); salva(n,x,c,liv,**k); E.setdefault(ev,[]).append(n)
    for id,(nome,v,dur,corpo,sub,luce,strato,liv) in VOCI.items():
        q=quante(nome); 
        for i in range(3): k=i%q+1; x=sparo(nome,k,v*(1+(i-1)*.012),dur,corpo,sub,luce,strato); S('sparo_'+id,x+(lungo(campana(dur,RISONANZA[id]),len(x))*np.abs(x).max() if id in RISONANZA else 0),liv,i+1)
    for cl,(v,dur,sub,luce,liv) in SIL.items():
        for i in range(3): S('sparo_sil_'+cl,silenziato(i+1,v,dur,sub,luce)+lungo(mecc('sm_scarrella',2,1.25),int(dur*SR))*.10,liv,i+1)
    for i in(1,2):   # lanciagranate e razzo: tonfo della carica, piu' il soffio del motore
        x=lungo(modella(pb(vel(reg(f'nova_{i}'),.62),1700),.05,.16,.16),int(.8*SR)); S('sparo_gl6',np.tanh((x*1.3+grave(62,.8,1.3)+lungo(mecc('po_pompa',1,.8),int(.8*SR))*.12)*1.2),-12.5,i)
        t=t_(1.7); r=rum(1.7); soffio=(bp(r,250,3800)*.9+pb(rum(1.7),260)*2.2)*(1-np.exp(-t/.03))*(np.exp(-t/.28)+.25*np.exp(-t/.8))*(1+.25*pb(rum(1.7),30)*8); x=lungo(comprimi(vel(reg(f'model12_{i}'),.7),.5),len(t)); S('sparo_rl7',np.tanh(x*1.1+grave(44,1.7,1.0)+soffio*.55),-11,i)
        S('esplosione',boato(1.9,i),-10,i); S('esplosione_lontana',pb(boato(2.4,i+4),260),-13,i)
    for cl,(m,v,dur,tau,f,liv,(near,nv)) in CODE.items():
        for i in(1,2):
            S('coda_aperto_'+cl,coda(m,i,v,dur,tau,f),liv,i,q=4); S('coda_stanza_'+cl,riverbero(near,i,nv,STANZA,.55,7500),liv+1.5,i,q=4)
            S('coda_grotta_'+cl,riverbero(near,i,nv*.96,GROTTA,1.5 if cl=='silenziata' else 2.3,3400),liv,i,q=4)
            if cl!='silenziata': S('lontano_'+cl,lontano(m,i,v*.9,{'pistola':1500,'fucile':1250,'pesante':900,'pompa':1000}[cl],1.7),-15,i,q=4)
    M=lambda ev,L,liv=-20:[S(ev,x,liv,i) for i,x in enumerate(L,1)]
    fam={'pi':'pistola','ar':'fucile','ak':'ak','sm':'mitra','bo':'bolt','gr':'grande'}
    for a,b in fam.items():
        M('via_'+b,[mecc(f'{a}_via',k) for k in range(1,quante(a+'_via')+1)],-21); M('dentro_'+b,[mecc(f'{a}_dentro',k,basso=.3) for k in range(1,quante(a+'_dentro')+1)],-19)
    M('arma_pistola',[mecc('pi_carrello',1),mecc('pi_carrello',2)],-19); M('arma_fucile',[mecc('ar_carrello',1),mecc('ar_carrello',2)],-19); M('arma_ak',[mecc('ak_scarrella',1),mecc('ak_scarrella',2)],-18.5); M('arma_mitra',[mecc('sm_scarrella',1),mecc('sm_scarrella',2)],-19)
    M('arma_grande',[mecc('ak_scarrella',1,.74),mecc('ak_scarrella',2,.74)],-17.5)
    M('pompa_azione',[mecc('po_pompa',1,basso=.5),mecc('po_pompa',2,basso=.5)],-16.5); M('leva_azione',[mecc('le_leva',1,1.05,basso=.3)],-17.5); M('otturatore',[mecc('bo_otturatore',1),mecc('bo_otturatore',2)],-17.5)
    M('cartuccia',[mecc('po_cartuccia',k)[:int(.5*SR)] for k in(1,2,3)],-20.5); M('cartuccia_leva',[mecc('le_cartuccia',k)[:int(.5*SR)] for k in(1,2)],-20.5)
    M('tamburo_apri',[mecc('tm_apri')],-21); M('tamburo_espelli',[mett([(0,mecc('tm_espelli')),(.12,bossolo(11)*.28),(.19,bossolo(12)*.22)])],-22); M('tamburo_colpi',[mecc('tm_colpi',1),mecc('tm_colpi',2)],-22); M('tamburo_chiudi',[mett([(0,mecc('tm_gira')[:int(.35*SR)]*.4),(.3,mecc('tm_chiudi'))])],-20)
    M('canne_apri',[mett([(0,mecc('po_apri',1,.8,basso=.5)),(.16,bossolo(21,1)*.16)])],-19); M('canne_chiudi',[mecc('po_chiudi',1,.72,basso=.7)],-17); M('nastro_dentro',[mett([(0,mecc('gr_dentro',1,.8,basso=.4)),(.2,mecc('ak_dentro',1,.75,basso=.5))])],-17.5); M('razzo_dentro',[mett([(0,mecc('po_pompa',1,.6,basso=.6)),(.55,mecc('ak_dentro',1,.62,basso=.6))])],-17)
    M('dono',[mett([(0,campana(1.3,((880.,.6,.32),(1760.,.22,.2),(2640.,.1,.12)))),(.11,campana(1.3,((1318.5,.55,.36),(2637.,.18,.2))))])],-22)
    M('vuoto',[mecc('pi_vuoto'),mecc('ar_vuoto')],-23); M('selettore',[mecc('selettore',1),mecc('selettore',2)],-24)
    M('bossolo',[bossolo(s) for s in(1,2,3,4)],-28); M('bossolo_cal12',[pb(bossolo(s,1),5200) for s in(5,6,7)],-28)
    M('fendente',[pa(mecc('fend_leggero',k,.82+.05*k,.8),170) for k in range(1,5)],-21); M('fendente_pesante',[pa(mecc('fend_pesante',k,.72,.8),150,4) for k in range(1,5)],-19); M('estrai_lama',[mecc('estrai_lama',1),mecc('estrai_lama',2)],-21); M('estrai_pugnale',[mecc('estrai_pugnale',1),mecc('estrai_pugnale',2)],-23)
    M('scatto_lama',[mett([(0,mecc('fend_leggero',1,.62)),(.06,mecc('estrai_lama',1,1.1)*.5)])],-18)
    imp=[]
    for i in range(1,4):   # lama nel bersaglio: taglio della stoffa e della carne, con un filo di metallo
        t=t_(.34); r=rum(.34); imp.append(np.tanh((pb(r,380)*np.exp(-t/.028)*3+bp(rum(.34),600,3400)*(np.exp(-t/.02)+.35*np.exp(-((t-.055)/.022)**2)))*1.4)+lungo(mecc('cozzo',i,1.1),len(t))*.14)
    M('impatto_lama',imp,-17); M('impatto_pesante',[np.tanh(grave(52,.8,1.5)+pb(rum(.8),700)*np.exp(-t_(.8)/.05)*1.6+pb(rum(.8),260)*np.exp(-t_(.8)/.2)*.8+lungo(mecc('cozzo',i,.55),int(.8*SR))*.2) for i in(1,2)],-13.5)
    M('motosega_taglio',[ronzio(1.0,118,1),ronzio(1.0,124,2)],-15); M('canne_giro',[np.tanh((ronzio(.55,96,4)*.4+bp(rum(.55),700,2600)*.8)*np.linspace(.3,1,int(.55*SR)))],-21); M('spruzzo',[pa(rum(1.1),2600)*(1-np.exp(-t_(1.1)/.03))*np.minimum(1,(1.1-t_(1.1))/.2)*(.8+.2*np.sin(2*np.pi*5*t_(1.1)))],-24)
    # lanciafiamme, balestra, cannone elettrico
    for i in(1,2,3): t=t_(.62); n=rum(.62); S('sparo_ft2',np.tanh((pb(n,520)*2.6+bp(n,500,3600)*.75)*(1+.35*pb(rum(.62),24)*14)*1.1)*(1-np.exp(-t/.03))*np.minimum(1,(.62-t)/.22),-15,i)
    for i in(1,2,3): t=t_(.42); f=[168,336,510,842][:4]; S('sparo_xb4',np.tanh(sum(a*np.sin(2*np.pi*q*(1+.02*i)*t+j)*np.exp(-t/w) for j,(q,a,w) in enumerate(((168,1,.05),(337,.7,.035),(512,.45,.025),(846,.3,.016))))*1.3+lungo(mecc('bo_avanti',1,1.15),len(t))*.5+pb(rum(.42),900)*np.exp(-t/.012)*2+grave(92,.42,.6))+lungo(pa(mecc('fend_leggero',i,1.1),300),len(t))*.35,-17,i)
    for i in(1,2):
        t=t_(1.3); r=np.random.default_rng(90+i); base_=brillante(lungo(modella(vel(reg(f'm1917_{i}'),.82),.05,.3,.2),len(t)),2400,9); el=np.tanh(3*np.sin(2*np.pi*(2600*t*np.exp(-t/.22)+90*t)))*np.exp(-t/.09)*.6+bp(r.standard_normal(len(t)),2500,11000)*np.exp(-t/.05)*(1+np.sign(np.sin(2*np.pi*117*t)))*.7; S('sparo_rg1',np.tanh(base_*1.1+el+grave(48,1.3,.9)),-10.5,i)
    t=t_(1.0); fi=np.cumsum(180+1500*(t/.9)**2.2)/SR; S('rail_carica',(np.sin(2*np.pi*fi)*.6+np.tanh(2.5*np.sin(2*np.pi*fi*.5))*.35+.25*np.sin(2*np.pi*fi*3.01))*(.15+.85*np.minimum(1,t/.85))*np.minimum(1,(1.0-t)/.04)+bp(rum(1.0),3000,9000)*np.minimum(1,t/.9)**2*.18,-19)
    t=t_(.34); S('rail_pronto',mett([(0,mecc('selettore',1)),(.08,(np.sin(2*np.pi*880*t_(.09))*np.minimum(1,(.09-t_(.09))/.03))*.5),(.18,(np.sin(2*np.pi*1320*t_(.14))*np.minimum(1,(.14-t_(.14))/.06))*.5)]),-22)
    M('balestra_tendi',[mett([(0,mecc('bo_indietro',1,.8)*.8),(.1,bp(rum(.34),260,900)*(.5+.5*np.sign(np.sin(2*np.pi*34*t_(.34))))*np.linspace(.4,1,int(.34*SR))*.7),(.42,mecc('ak_dentro',1,.95))])],-19.5)
    # granate, paracadute, libro
    anello=metallo(.4,((2650,.8,.05),(4320,1,.07),(6480,.7,.045),(8900,.4,.02)),.4)
    M('gran_spoletta',[mett([(0,mecc('selettore',k)),(.14,anello*.32),(.2,mecc('tm_apri',1,1.2)*.5),(.27,anello*.12)]) for k in(1,2)],-20)
    M('gran_lancio',[pa(mecc('fend_leggero',k,.6,.8),130) for k in(1,2,3)],-22)
    def tonfo(k): r=np.random.default_rng(40+k); t=t_(.3); return metallo(.3,[(f*r.uniform(.94,1.06),a,q) for f,a,q in((640,1,.022),(1180,.9,.018),(2140,.6,.012),(3650,.35,.008))],.6)+pb(r.standard_normal(len(t)),420)*np.exp(-t/.018)*2.2
    M('gran_rimbalzo',[tonfo(k) for k in(1,2,3)],-19)
    def sbuffo(k): r=np.random.default_rng(50+k); t=t_(3.2); return (bp(r.standard_normal(len(t)),900,6500)+.5*bp(r.standard_normal(len(t)),300,1200))*(1-np.exp(-t/.02))*(.55+.45*np.exp(-t/.35))*np.minimum(1,(3.2-t)/1.1)*(1+.18*pb(r.standard_normal(len(t)),9)*30)
    M('gran_fumo',[sbuffo(1),sbuffo(2)],-23)
    for i in(1,2): x=brillante(lungo(modella(vel(reg(f'm1917_{i}'),1.1),.03,.2,.22),int(.9*SR)),2800,10)+brillante(lungo(modella(vel(reg(f'nova_{i}'),1.0),.03,.2,.2),int(.9*SR)),2600,8)*.7+grave(66,.9,.4); S('gran_lampo',np.tanh(x),-10.5,i)
    t=t_(4.2); S('gran_acufene',(np.sin(2*np.pi*4350*t)+.5*np.sin(2*np.pi*4362*t)+.35*np.sin(2*np.pi*6120*t)*np.exp(-t/.7))*np.minimum(1,t/.05)*np.exp(-t/1.5)*np.minimum(1,(4.2-t)/.8),-22)
    # archi, pistola lanciarazzi, rifornimenti
    for i in(1,2,3):   # corda di un compound: schiocco secco e sordo, un ronzio brevissimo, l'aria mossa dalla freccia
        t=t_(.46); r=np.random.default_rng(200+i); y=sum(a*np.sin(2*np.pi*q*(1+.015*i)*t+j)*np.exp(-t/w) for j,(q,a,w) in enumerate(((118,1.,.045),(236,.7,.030),(395,.4,.020),(720,.22,.011))))*1.2+pb(r.standard_normal(len(t)),1100)*np.exp(-t/.010)*2.2+lungo(mecc('selettore',1+i%2,.9),len(t))*.35
        S('sparo_arco',np.tanh(y+grave(78,.46,.5))+lungo(pa(mecc('fend_leggero',i,1.25),420),len(t))*.5,-19,i)
    def corda(k):   # le camme girano e la corda scricchiola
        r=np.random.default_rng(210+k); t=t_(.72); g=np.zeros(len(t)); p=.03
        while p<.62: j=int(p*SR); m=int(.012*SR); g[j:j+m]+=bp(r.standard_normal(m),500,2600)*np.exp(-np.arange(m)/SR/.003)*r.uniform(.4,1); p+=r.uniform(.016,.040)
        return g*np.linspace(1.,.45,len(t))+bp(r.standard_normal(len(t)),220,900)*.10*np.sin(np.pi*np.minimum(1,t/.66))+lungo(mecc('fend_leggero',1,.5),len(t))*.12
    M('arco_tendi',[corda(1),corda(2)],-25); M('arco_pieno',[mecc('selettore',1,1.2)],-28); M('freccia_via',[pa(mecc('estrai_pugnale',k,1.15),260)*.7+lungo(mecc('le_cartuccia',1,1.3)[:int(.25*SR)],len(mecc('estrai_pugnale',k,1.15)))*.4 for k in(1,2)],-25); M('freccia_dentro',[mecc('le_cartuccia',k,1.35)[:int(.4*SR)] for k in(1,2)],-23)
    M('freccia_scossa',[np.tanh(3*np.sin(2*np.pi*(1900*t_(.4)*np.exp(-t_(.4)/.12)+70*t_(.4))))*np.exp(-t_(.4)/.07)*.6+bp(np.random.default_rng(220+k).standard_normal(int(.4*SR)),2200,10000)*np.exp(-t_(.4)/.09)*(1+np.sign(np.sin(2*np.pi*97*t_(.4)))) for k in(1,2)],-17)
    for i in(1,2):
        t=t_(1.5); x=lungo(modella(pb(vel(reg(f'nova_{i}'),.86),2300),.03,.18,.14),len(t)); r=np.random.default_rng(230+i).standard_normal(len(t)); fischio=bp(r,1500,5200)*(1-np.exp(-t/.04))*np.exp(-t/.55); S('sparo_sp12',np.tanh(x*1.3+grave(70,1.5,.9)+fischio*.34),-13,i)
        t=t_(2.2); r=np.random.default_rng(240+i).standard_normal(len(t)); S('razzo_scoppio',np.tanh(lungo(modella(pb(vel(reg(f'ppq_{i}'),.7),2600),.02,.12,.12),len(t))*.9)+bp(r,900,7000)*(1-np.exp(-t/.03))*np.exp(-t/.9)*.30*np.minimum(1,(2.2-t)/.6),-17,i)
    t=t_(7.0); mot=np.zeros(len(t))
    for q,a in((58,1.),(116,.75),(61.5,.8),(123,.5),(174,.34),(232,.2)): mot+=a*np.sin(2*np.pi*q*t*(1.03-.008*t)+q)
    S('aereo',pb(np.tanh(mot*.5)*(1+.25*np.sin(2*np.pi*3.3*t))+pb(rum(7.0),700)*1.5,900)*np.sin(np.pi*t/7.0)**1.6,-19)
    M('cassa_atterra',[np.tanh(grave(46,.9,1.4)+pb(rum(.9),420)*np.exp(-t_(.9)/.07)*2.2+lungo(mecc('cozzo',2,.5),int(.9*SR))*.45)],-14); M('cassa_apri',[mett([(0,mecc('po_apri',1,.7,basso=.6)),(.16,mecc('gr_dentro',1,.7,basso=.4)*.8),(.34,mecc('tm_apri',1,.7)*.5)])],-18)
    M('eso_salto',[np.tanh((bp(np.random.default_rng(250).standard_normal(int(.7*SR)),300,4200)*(1-np.exp(-t_(.7)/.02))*np.exp(-t_(.7)/.16)*1.5+np.sin(2*np.pi*(140*t_(.7)+260*t_(.7)**2))*np.exp(-t_(.7)/.22)*.8+grave(64,.7,.8)))],-18)
    M('gran_adesiva',[np.tanh(2*bp(np.random.default_rng(60+k).standard_normal(int(.22*SR)),180,1500)*np.exp(-((t_(.22)-.03)/.03)**2)+tonfo(k)[:int(.22*SR)]*.25) for k in(1,2)],-20)
    t=t_(.09); S('gran_bip',np.sign(np.sin(2*np.pi*2350*t))*.3*np.minimum(1,(.09-t)/.02)+np.sin(2*np.pi*2350*t)*np.minimum(1,(.09-t)/.02),-23)
    t=t_(1.3); n=rum(1.3); S('gran_vampata',(pb(n,900)*2.2*np.exp(-t/.28)+bp(n,900,5000)*np.exp(-t/.12))*(1-np.exp(-t/.02))+lungo(mecc('cozzo',2,1.6),len(t))*.35,-13.5)
    def brace(k):
        r=np.random.default_rng(70+k); d=2.6; t=t_(d); y=pb(r.standard_normal(len(t)),420)*(1+.5*pb(r.standard_normal(len(t)),6)*40)*.8
        for _ in range(90): i=int(r.uniform(0,d-.05)*SR); m=int(.012*SR); y[i:i+m]+=bp(r.standard_normal(m),900,7000)*np.exp(-np.arange(m)/SR/r.uniform(.0008,.004))*r.uniform(.3,2.2)
        return y*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.5)
    M('gran_fuoco',[brace(1),brace(2)],-22)
    t=t_(1.1); n=rum(1.1); S('paracadute',pb(n,1300)*(np.exp(-((t-.07)/.03)**2)*2.2+np.exp(-((t-.3)/.05)**2)*3)+grave(58,1.1,.5)*0+bp(n,300,2600)*np.exp(-((t-.42)/.2)**2)*.6,-16)
    S('detonatore',mett([(0,mecc('selettore',1,1.1)*.8),*[(.07+i*.055,np.sin(2*np.pi*f*t_(.05))*np.minimum(1,(.05-t_(.05))/.012)*.7) for i,f in enumerate((1450,1950,2600))]]),-19)
    # segno di colpo, gradi, bersaglio
    def tic(f,d,g=1): t=t_(d); return (np.sin(2*np.pi*f*t)+.45*np.sin(2*np.pi*f*2.4*t))*np.exp(-t/(d*.18))*g+pa(rum(d),4200)*np.exp(-t/.0012)*.5*g
    S('segno_colpo',tic(1750,.07),-24); S('segno_testa',mett([(0,tic(2600,.10)),(.018,metallo(.32,((3400,1,.09),(5150,.6,.06),(7900,.3,.03)),.2)*.7)]),-21)
    S('segno_ucciso',mett([(0,tic(1500,.06)),(.07,np.tanh(grave(118,.22,.9)+tic(760,.22)*.8))]),-19)
    S('grado',mett([(i*.11,(np.sin(2*np.pi*f*t_(.5))+.4*np.sin(2*np.pi*f*2*t_(.5))+.2*np.sin(2*np.pi*f*3*t_(.5)))*np.exp(-t_(.5)/(.10 if i<2 else .22))*np.minimum(1,t_(.5)/.004)) for i,f in enumerate((523.25,659.25,987.77))]),-20)
    M('bersaglio',[metallo(.9,[(f*r_,a,q) for f,a,q in((820,.8,.10),(1730,1,.16),(2870,.8,.12),(4390,.5,.08),(6700,.3,.04))],1.2) for r_ in(.97,1.0,1.04)],-19)
    # oggetti curativi
    def stoffa(k,d,c):   # fruscio di tessuto: soffi irregolari
        r=np.random.default_rng(110+k); t=t_(d); y=bp(r.standard_normal(len(t)),700,5200); return y*sum(a*np.exp(-((t-p)/w)**2) for p,w,a in c)*(1+.5*pb(r.standard_normal(len(t)),45)*14)
    M('med_benda',[stoffa(k,.62,((.10,.05,.8),(.27,.07,1.),(.46,.06,.6))) for k in(1,2,3)],-24)
    def strappo(k):
        r=np.random.default_rng(120+k); d=.42; t=t_(d); y=np.zeros(len(t)); p=.03
        while p<.34: i=int(p*SR); m=int(.006*SR); y[i:i+m]+=bp(r.standard_normal(m),1200,9000)*np.exp(-np.arange(m)/SR/.0016)*r.uniform(.5,1); p+=r.uniform(.0025,.006)*(1.3-p)
        return y+stoffa(k+5,d,((.36,.03,.5),))*.6
    M('med_strappo',[strappo(1),strappo(2)],-22)
    def zip_(k):
        r=np.random.default_rng(130+k); d=.46; t=t_(d); f=np.cumsum(62+150*np.sin(np.pi*t/d))/SR; return (np.maximum(0,np.sin(2*np.pi*f))**9*bp(r.standard_normal(len(t)),1500,8000)*2+bp(r.standard_normal(len(t)),2500,9000)*.18)*np.sin(np.pi*np.clip(t/d,0,1))**.6
    M('med_zip',[zip_(1),zip_(2)],-23)
    M('med_scatto',[mett([(0,mecc('selettore',1,.7)),(.13,mecc('selettore',2,.72)),(.3,mecc('po_apri',1,1.1)*.4)])],-20)
    M('med_tappo',[mett([(0,stoffa(20,.22,((.05,.02,.6),(.13,.02,.7)))*.5),(.2,tonfo(4)[:int(.14*SR)]*np.linspace(1,0,int(.14*SR)))])],-23)
    def pillole(k):
        r=np.random.default_rng(140+k); L=[]
        for i in range(17): d=.05; t=t_(d); f=r.uniform(1500,3600); L.append((r.uniform(0,.26),(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.63*t))*np.exp(-t/.006)*r.uniform(.3,1)+pa(r.standard_normal(len(t)),2500)*np.exp(-t/.002)*.5))
        return mett(L)
    M('med_pillole',[pillole(1),pillole(2),pillole(3)],-23)
    def inietta(k): r=np.random.default_rng(150+k); t=t_(.62); return lungo(mecc('pi_vuoto',1,1.1),len(t))*.9+bp(r.standard_normal(len(t)),2600,9500)*np.exp(-((t-.2)/.12)**2)*.30
    M('med_iniezione',[inietta(1),inietta(2)],-20)
    M('pagina',[bp(np.random.default_rng(80+k).standard_normal(int(.34*SR)),1400,8500)*(np.exp(-((t_(.34)-.09)/.05)**2)+.7*np.exp(-((t_(.34)-.2)/.035)**2))*(1+.6*np.sign(np.sin(2*np.pi*(38+9*k)*t_(.34)))) for k in(1,2,3)],-26)
    return E
def anticipi(E,c):
    """ticks before the loudest click of the mechanical sounds"""
    o={}
    for ev,F in E.items():
        if ev.startswith(('via_','dentro_','arma_','cartuccia','tamburo','canne_a','canne_c','nastro','razzo_d','balestra','rail_p','otturatore','pompa_','leva_')):
            P=[]
            for f in F: x=np.abs(np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'{c}/{f}.ogg','-f','f64le','-'],capture_output=True,check=True).stdout,'<f8')); P.append(int(np.flatnonzero(x>x.max()*.7)[0])/SR)
            k=round(np.mean(P)*20); o.update({ev:k} if k else {})
    return o
if __name__=='__main__':
    import sys,time; t=time.time(); E=tutti(sys.argv[1]); print(len(E),'events',sum(map(len,E.values())),'files',sum(os.path.getsize(f'{sys.argv[1]}/{f}') for f in os.listdir(sys.argv[1]))//1024,'KB',round(time.time()-t),'s')
