import subprocess,os; from fendenti import *
RP=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'packs','UltimateCraft_Guns_RP')
D_=json.loads(subprocess.run(['node','verifica_pose.mjs',RP,','.join(DUE_MANI)],capture_output=True,text=True,check=True).stdout)
W_=lambda c,piv,par=None:M4v(euler(-c['rotation'][0],-c['rotation'][1],c['rotation'][2]),np.array(piv)+np.array([-c['position'][0],c['position'][1],c['position'][2]]),c['scale'])
def scena_file(id,C):
    Fd=W_(C['rightarm'],PIV_D); I=Fd@W_(C['rightitem'],REL); b=json.load(open(f"{RP}/animations/armi/{id}.pose.animation.json"))['animations'][f'animation.arsenale.{id}.fp']['bones']['radice']
    return VISTA@I@W_(b,(0,0,0)),VISTA@Fd,VISTA@W_(C['leftarm'],PIV_S)
def err(A,B): P=np.array([[0,0,0,1],[0,0,-15,1],[0,4,0,1],[2,0,0,1.]]).T; return np.abs(A@P-B@P).max()
peggio={}
for id in ARMI:
    m=arma_modello(id); P=pose(m); G0,Fd,Fs,_=base_mischia(m,P) if id in ARMI_MISCHIA and id!='motosega' else posa_base(m,P); X=D_[id]
    def conf(n,C,G,fd,fs):
        g,a,b=scena_file(id,C); e=max(err(g,G),err(a,fd),err(b,fs) if fs is not None else 0); peggio[n]=max(peggio.get(n,(0,'')),(e,id))
    conf('presa',X['presa'],G0,Fd,Fs)
    if 'via' in X: conf('mira_via fine',X['via'],G0,Fd,Fs)
    if 'mira' in X: G=G_cam(P['mira']); conf('mira',X['mira'][-1][1],G,*stato(m,G))
    if id in ARMI_MISCHIA and id!='motosega':
        for n,nome in [('mossa',ARMI_MISCHIA[id][3])]+[(f'colpo{k+1}',c) for k,c in enumerate(combo(id))]:
            S,L=fotogrammi(m,P,nome)
            for (t,C),s_ in zip(X[n],[S[int(u*(len(S)-1)+.5)] for u in(0,.25,.5,.75,1)]): conf(n,C,s_[2],s_[3],s_[4])
    for n in('ricarica',):
        if n in X:
            A,L=ricarica(m,ARMI_FUOCO[id])
            for t,C in X[n]:
                f=lambda b,c:liscia(A[b][c],t) if b in A and c in A[b] else np.zeros(3); G=G0@T_di(dict(rot=f('rinculo','rot'),pos=f('rinculo','pos'))); conf(n,C,G,*stato(m,G,f('mano_d','pos'),f('mano_s','pos')))
from corsa import *; import mediche as ME; mezzo={}
def confm(n,id,C,G,fd,fs,t=0):   # mani rispetto all'oggetto: conta che restino attaccate
    g,a,b=scena_file(id,C); e=max(err(inv(g)@a,inv(G)@fd),err(inv(g)@b,inv(G)@fs) if fs is not None else 0); mezzo[n]=max(mezzo.get(n,(0,'')),(round(float(e),2),id,round(t,3))); peggio[n]=max(peggio.get(n,(0,'')),(err(g,G),id))
def vicino_t(S,t): return min(S,key=lambda q:abs(q[0]-t))
for id in ARMI:
    m=arma_modello(id); _a,S1,S2=corsa(m,pose(m))
    for n,S in(('corsa_su',S1),('corsa',S2)):
        for t,C in D_[id][n]:
            x=vicino_t(S,t)
            if abs(x[0]-t)<2e-3: confm(n,id,C,x[2],x[3],x[4])
for k in ME.MEDICHE:
    m=ME.prepara(k); u=ME.uso(k,m)
    for t,C in D_[k]['uso']: confm('uso',k,C,*u.mani(t/u.L),t)
    P=json.load(open(f"{RP}/animations/armi/{k}.parti.animation.json"))['animations'][f'animation.arsenale.{k}.uso_fp']['bones']
    f=lambda K,t:np.array(val([(float(a),b) for a,b in K.items()],t)); pg=(0,)
    for t in np.arange(0,u.L,.0171):
        O=u.ossi(t/u.L)
        for b,Q in P.items():
            if 'position' not in Q or O[b] is None or f(Q['scale'],t)[0]<.99: continue
            p,r=f(Q['position'],t),f(Q['rotation'],t); T=M4(euler(-r[0],-r[1],r[2]),(0,0,0)); pv=np.array(m.pivot[b]); T[:3,3]=pv+np.array([-p[0],p[1],p[2]])-T[:3,:3]@pv
            pts=np.array([[*(pv+d),1] for d in((0,0,0),(1.5,0,0),(0,1.5,0),(0,0,1.5))]).T; pg=max(pg,(round(float(np.abs(T@pts-O[b]@pts).max()),2),b,round(t/u.L,3)))
    print('pezzi',k,pg)
print('corsa e cure, mani rispetto all\'oggetto:',mezzo)
print('scarto massimo (unita\' modello, 16 = 1 blocco):',{k:(round(v[0],2),v[1]) for k,v in peggio.items()})
print('terza persona, rotazioni braccia lupo',X and {b:np.round(D_['lupo']['tp'][b]['rotation'],1).tolist() for b in('rightarm','leftarm')},'scala',D_['lupo']['tp']['rightarm']['scale'])
