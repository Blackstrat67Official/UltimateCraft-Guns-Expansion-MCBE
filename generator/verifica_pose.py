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
print('scarto massimo (unita\' modello, 16 = 1 blocco):',{k:(round(v[0],2),v[1]) for k,v in peggio.items()})
print('terza persona, rotazioni braccia lupo',X and {b:np.round(D_['lupo']['tp'][b]['rotation'],1).tolist() for b in('rightarm','leftarm')},'scala',D_['lupo']['tp']['rightarm']['scale'])
