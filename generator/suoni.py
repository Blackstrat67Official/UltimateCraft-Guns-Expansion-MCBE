import numpy as np, subprocess, os, wave
SR=44100; rng=np.random.default_rng(7)
def t_(d): return np.arange(int(SR*d))/SR
def rum(d): return rng.standard_normal(int(SR*d))
def pb(x,f):  # passa-basso doppio
    X=np.fft.rfft(x); w=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(w/f)**4)**.5,len(x))
def pa(x,f): 
    X=np.fft.rfft(x); w=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*(w/f)**2/(1+(w/f)**4)**.5,len(x))
def bp(x,a,b): return pa(pb(x,b),a)
def salva(n,x,cart,v=.89):
    x=np.concatenate([x,np.zeros(200)]); x=x/np.abs(x).max()*v; x[-400:]*=np.linspace(1,0,400); os.makedirs(cart,exist_ok=True)
    w=f'/tmp/{n}.wav'; f=wave.open(w,'wb'); f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((x*32767).astype('<i2').tobytes());f.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-c:a','libvorbis','-q:a','5','-map_metadata','-1',f'{cart}/{n}.ogg'],check=True)
def sparo(d,crepa,corpo,fc,coda,tau,fcoda,sat=2.2,sub=55):
    t=t_(d); x=pa(rum(d),1800)*np.exp(-t/.0022)*crepa
    x+=pb(rum(d),fc)*np.exp(-t/corpo)*1.6
    x+=np.sin(2*np.pi*(sub*t+ (sub*1.8)*.03*(1-np.exp(-t/.03))))*np.exp(-t/(corpo*1.5))*1.3
    a=np.tanh(x*sat); c=pb(rum(d),fcoda)*(np.exp(-t/tau))*(1-np.exp(-t/.02))*coda
    for e,g in((.071,.35),(.127,.22),(.213,.14)): c+=np.roll(a,int(e*SR))*(t>e)*g*np.exp(-t/tau*.5)*.35*coda
    return a+pb(c,fcoda*1.6)
def clic(d,ff,dur=.012,m=1):
    t=t_(d); return (sum(np.sin(2*np.pi*f*t+i)*np.exp(-t/(dur*(1+.5*i))) for i,f in enumerate(ff))/len(ff)+pa(rum(d),2500)*np.exp(-t/.004)*.7)*m
def mett(L,d):
    o=np.zeros(int(SR*d))
    for s,x in L: i=int(s*SR); n=min(len(x),len(o)-i); o[i:i+n]+=x[:n]
    return o
def sibilo(d,f0,f1,k=1):
    t=t_(d); n=rum(d); o=np.zeros_like(t); 
    for i in range(6):
        f=f0*(f1/f0)**(i/5); o+=bp(n,f*.8,f*1.25)*np.exp(-((t/d-(.25+.1*i))/.16)**2)
    return o*k
def tutti(c):
    S=lambda n,x,v=.89:salva(n,x,c,v)
    S('sparo_pistola',sparo(.55,1.6,.028,3200,.35,.11,1500)); S('sparo_pistola_pesante',sparo(.7,1.5,.04,2400,.45,.14,1200,sub=48)); S('sparo_magnum',sparo(1.0,1.8,.055,2600,.6,.22,1100,2.8,44))
    S('sparo_silenziata',sparo(.3,.35,.02,900,.12,.05,500,1.2,90)+np.concatenate([np.zeros(1500),clic(.3,[2100,3300])[:-1500]])*.18,.55)
    S('sparo_smg',sparo(.42,1.5,.022,3000,.28,.09,1500,2.2,62)); S('sparo_fucile',sparo(.8,2.0,.034,3800,.5,.19,1400,2.8,50)); S('sparo_battaglia',sparo(.95,2.0,.046,3000,.6,.23,1200,3,44))
    S('sparo_cecchino',sparo(1.9,2.4,.06,3400,.8,.5,1000,3.4,40)); S('sparo_antimateriale',sparo(2.2,2.4,.09,2400,1.0,.6,800,4,32)); S('sparo_pompa',sparo(1.1,1.5,.075,2000,.6,.25,900,3.2,40))
    S('sparo_mitragliatrice',sparo(.7,1.9,.036,3000,.4,.16,1300,2.8,46)); S('sparo_minigun',sparo(.34,1.7,.02,3400,.25,.08,1500,2.4,56))
    S('sparo_lanciagranate',np.tanh(2.2*(np.sin(2*np.pi*(70*t_(.7)+5*(1-np.exp(-t_(.7)/.03))))*np.exp(-t_(.7)/.09)*1.4+pb(rum(.7),1100)*np.exp(-t_(.7)/.04)))+pb(rum(.7),500)*np.exp(-t_(.7)/.16)*.35); t=t_(1.5); S('sparo_razzo',sparo(1.5,1.6,.06,2200,.5,.3,900,3.2,38)+bp(rum(1.5),300,3200)*(1-np.exp(-t/.05))*np.exp(-t/.5)*1.3)
    S('vuoto',clic(.12,[1900,3100,4700]),.5); S('caricatore_via',mett([(0,clic(.1,[900,1500])),(.05,bp(rum(.12),700,2600)*np.exp(-t_(.12)/.05)*.4)],.22),.6)
    S('caricatore_dentro',mett([(0,bp(rum(.09),600,2400)*.35),(.08,clic(.12,[700,1200,2300],.018,1.2))],.25),.7); S('carrello',mett([(0,clic(.1,[1300,2400,3900])),(.03,bp(rum(.07),1500,5000)*.35),(.11,clic(.12,[950,1900,3200],.016,1.3))],.28),.7)
    S('otturatore',mett([(0,clic(.1,[1100,2100])),(.07,bp(rum(.1),900,3500)*.35),(.18,clic(.1,[1300,2600])),(.26,bp(rum(.09),900,3500)*.35),(.36,clic(.12,[800,1700,3000],.018,1.3))],.55),.7)
    S('pompa_azione',mett([(0,bp(rum(.1),400,2200)*.5),(.08,clic(.1,[620,1300],.02,1.2)),(.2,bp(rum(.09),400,2200)*.5),(.28,clic(.12,[540,1150,2300],.024,1.4))],.46),.8)
    S('cartuccia',mett([(0,bp(rum(.05),800,3000)*.4),(.04,clic(.1,[1500,2700],.01))],.16),.5); S('bossolo',mett([(0,clic(.2,[4200,6100,7900],.03,.8)),(.11,clic(.15,[4500,6400],.022,.5)),(.18,clic(.12,[4700,6900],.015,.3))],.35),.35)
    S('fendente',sibilo(.32,500,2600),.6); S('fendente_pesante',sibilo(.45,220,1100),.7); S('scatto_lama',sibilo(.38,900,5200)+np.concatenate([np.zeros(3000),clic(.38,[3600,5400,7300],.09,.5)[:-3000]]),.65)
    t=t_(.4); S('impatto_lama',pb(rum(.4),2200)*np.exp(-t/.03)*1.2+clic(.4,[2800,4300],.03,.4),.7); t=t_(.9); S('impatto_pesante',np.tanh(3*(np.sin(2*np.pi*(46*t+2.2*(1-np.exp(-t/.05))))*np.exp(-t/.16)+pb(rum(.9),900)*np.exp(-t/.09)))+pb(rum(.9),500)*np.exp(-t/.3)*.3)
    t=t_(1.0); f=np.cumsum(np.full(len(t),92.))/SR; saw=2*(f%1)-1; mo=np.tanh(2*(saw+.5*(2*((f*2)%1)-1)))*(.8+.2*np.sin(2*np.pi*23*t))+pb(rum(1.0),3000)*.35; S('motosega_taglio',pb(mo,3800),.6)
