import subprocess,os; from braccia import *
RP=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'packs','UltimateCraft_Guns_RP')
D_=json.loads(subprocess.run(['node','verifica_pose.mjs',RP],capture_output=True,text=True,check=True).stdout)
W_=lambda c,piv,par=None:M4(euler(-c['rotation'][0],-c['rotation'][1],c['rotation'][2]),np.array(piv)+np.array([-c['position'][0],c['position'][1],c['position'][2]]),c['scale'][0])
def scena_file(id,C):
    Fd=W_(C['rightarm'],PIV_D); I=Fd@W_(C['rightitem'],REL); b=json.load(open(f"{RP}/animations/armi/{id}.pose.animation.json"))['animations'][f'animation.arsenale.{id}.fp']['bones']['radice']
    return VISTA@I@W_(b,(0,0,0)),VISTA@Fd,VISTA@W_(C['leftarm'],PIV_S)
def err(A,B): P=np.array([[0,0,0,1],[0,0,-15,1],[0,4,0,1],[2,0,0,1.]]).T; return np.abs(A@P-B@P).max()
peggio={}
for id in ARMI:
    m=arma_modello(id); P=pose(m); G0,Fd,Fs,_=posa_base(m,P); X=D_[id]
    def conf(n,C,G,fd,fs):
        g,a,b=scena_file(id,C); e=max(err(g,G),err(a,fd),err(b,fs) if fs is not None else 0); peggio[n]=max(peggio.get(n,(0,'')),(e,id))
    conf('presa',X['presa'],G0,Fd,Fs)
    if 'via' in X: conf('mira_via fine',X['via'],G0,Fd,Fs)
    if 'mira' in X: G=G_cam(P['mira']); conf('mira',X['mira'][-1][1],G,*stato(m,G))
    for n in('ricarica','mossa'):
        if n in X:
            A,L=ricarica(m,ARMI_FUOCO[id]) if n=='ricarica' else MOSSE[ARMI_MISCHIA[id][3]]
            for t,C in X[n]:
                f=lambda b,c:liscia(A[b][c],t) if b in A and c in A[b] else np.zeros(3); G=G0@T_di(dict(rot=f('rinculo','rot'),pos=f('rinculo','pos'))); conf(n,C,G,*stato(m,G,f('mano_d','pos'),f('mano_s','pos')))
print('scarto massimo (unita\' modello, 16 = 1 blocco):',{k:(round(v[0],2),v[1]) for k,v in peggio.items()})
print('terza persona, rotazioni braccia lupo',X and {b:np.round(D_['lupo']['tp'][b]['rotation'],1).tolist() for b in('rightarm','leftarm')},'scala',D_['lupo']['tp']['rightarm']['scale'])
