"""Ultimo passo: legge build/ (pacchetti grandi, scritti da costruisci.py) e scrive in packs/ quelli ufficiali, piu leggeri, con le stesse armi, gli stessi modelli e gli stessi suoni.
Fino alla 2.9.0 era una versione a parte, "[Compressed]": dalla 3.0.0 e' quella ufficiale e ne tiene gli identificativi, cosi chi la usava aggiorna senza perdere nulla.
Cosa cambia: 1) le texture dei modelli sono reimpacchettate senza spazi vuoti (stessi pixel, UV aggiornate); 2) PNG a tavolozza di 256 colori, dove la differenza non si vede;
3) JSON senza spazi; 4) nel .mcaddon i due .mcpack stanno senza compressione propria, cosi il file esterno comprime insieme migliaia di JSON quasi uguali.
Uso, dopo costruisci.py: python3 comprimi.py. Serve: pillow, numpy, numba, imagequant, pyoxipng"""
import os,sys,json,glob,shutil,uuid,zipfile,io,collections
import numpy as np, imagequant, oxipng
from numba import njit
from PIL import Image
import multiprocessing
from concurrent.futures import ProcessPoolExecutor
QUI=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(QUI)+'/packs'; DA={k:f'{os.path.dirname(QUI)}/build/UltimateCraft_Guns_{k}' for k in('BP','RP')}; A={k:f'{OUT}/UltimateCraft_Guns_{k}' for k in('BP','RP')}
NOME='UltimateCraft: Guns Expansion'
SOGLIA_MEDIA,SOGLIA_MAX=2.6,26   # differenza su 255: media di tutti i pixel e del millesimo peggiore. Oltre, l'immagine resta a colori pieni
J=lambda p:json.load(open(p,encoding='utf8'))
def W(p,j): open(p,'w',encoding='utf8').write(json.dumps(j,ensure_ascii=False,separators=(',',':')))
# ---------------------------------------------------------------- texture dei modelli
def linea(r,B):
    """profilo piu basso: posizioni e altezza usata"""
    sk=[[0,0,B]]; pos=[None]*len(r); H=0
    for i in sorted(range(len(r)),key=lambda i:(-r[i][1],-r[i][0])):
        w,h=r[i]; best=None
        for k in range(len(sk)):
            x=sk[k][0]
            if x+w>B: break
            y=0;q=k;m=w
            while m>0: y=max(y,sk[q][1]); m-=sk[q][2]; q+=1
            if best is None or y+h<best[0]: best=(y+h,x,y)
        if best is None: return None,1<<30
        t,x,y=best; pos[i]=(x,y); H=max(H,t); n=[]
        for a,b,c in sk:
            if a+c<=x or a>=x+w: n.append([a,b,c]); continue
            if a<x: n.append([a,b,x-a])
            if a+c>x+w: n.append([x+w,b,a+c-x-w])
        n.append([x,t,w]); n.sort(); sk=[n[0]]
        for s in n[1:]:
            if s[1]==sk[-1][1]: sk[-1][2]+=s[2]
            else: sk.append(s)
    return pos,H
def quadro(u): x,y=u['uv']; w,h=u['uv_size']; return int(min(x,x+w)),int(min(y,y+h)),int(abs(w)),int(abs(h))
def gruppi(RP):
    """modelli e texture che si usano insieme devono cambiare insieme"""
    pa={}; 
    def capo(a):
        pa.setdefault(a,a)
        while pa[a]!=a: pa[a]=pa[pa[a]]; a=pa[a]
        return a
    for f in glob.glob(RP+'/attachables/**/*.json',recursive=True)+glob.glob(RP+'/entity/**/*.json',recursive=True):
        j=J(f); d=next(v for k,v in j.items() if k!='format_version')['description']
        for k,g in d['geometry'].items():
            t='default' if k=='default' else 't_'+k[2:] if k[:2]=='g_' else k
            assert t in d['textures'],(f,k); pa[capo('G'+g)]=capo('T'+d['textures'][t])
    o=collections.defaultdict(lambda:([],[]))
    for a in pa: o[capo(a)][a[0]=='T'].append(a[1:])
    return list(o.values())
def reimpacchetta(RP):
    dove={}; file={}
    for f in glob.glob(RP+'/models/entity/**/*.json',recursive=True):
        file[f]=J(f)
        for g in file[f]['minecraft:geometry']: assert g['description']['identifier'] not in dove; dove[g['description']['identifier']]=g
    prima=dopo=0; saltati=[]
    for G,T in gruppi(RP):
        im={t:np.array(Image.open(f'{RP}/{t}.png').convert('RGBA')) for t in T if os.path.exists(f'{RP}/{t}.png')}
        if len(im)<len(T) or any(g not in dove for g in G): saltati.append((G[:2],T[:2])); continue
        H0,B0=next(iter(im.values())).shape[:2]; assert all(a.shape[:2]==(H0,B0) for a in im.values()),T
        uv=[u for g in G for b in dove[g]['bones'] for c in b.get('cubes',[]) for u in c['uv'].values()]; assert all((dove[g]['description']['texture_width'],dove[g]['description']['texture_height'])==(B0,H0) for g in G),G
        Q=sorted({quadro(u) for u in uv}); casa={}; tipi={}; r=[]
        for q in Q:   # facce con gli stessi pixel in tutte le texture: una sola copia. Un pixel di bordo tutto attorno, come nell'originale
            x,y,w,h=q; assert w>0 and h>0; pz=[np.pad(a[y:y+h,x:x+w],((1,1),(1,1),(0,0)),'edge') for a in im.values()]; k=(w,h,b''.join(p.tobytes() for p in pz))
            if k not in tipi: tipi[k]=(len(r),pz); r.append((w+2,h+2))
            casa[q]=tipi[k][0]
        best=None
        for B in (32,48,64,96,128,160,192,224,256,320,384,448,512):
            pos,H=linea(r,B); H=-(-H//16)*16
            if H<=512 and (best is None or (B*H,max(B,H))<best[0]): best=((B*H,max(B,H)),B,H,pos)
        prima+=B0*H0*len(im)
        if best is None or best[0][0]>=B0*H0: dopo+=B0*H0*len(im); continue
        _,B,H,pos=best; dopo+=B*H*len(im)
        for n,t in enumerate(im):
            o=np.zeros((H,B,4),np.uint8)
            for i,pz in tipi.values(): x,y=pos[i]; w,h=r[i]; o[y:y+h,x:x+w]=pz[n]
            Image.fromarray(o).save(f'{RP}/{t}.png')
        for u in uv: x,y,w,h=quadro(u); X,Y=pos[casa[x,y,w,h]]; a,b=u['uv']; u['uv']=[a-x+X+1,b-y+Y+1]
        for g in G: dove[g]['description'].update(texture_width=B,texture_height=H)
    for f,j in file.items(): W(f,j)
    print('texture dei modelli, memoria in MB:',round(prima*4/2**20,1),'->',round(dopo*4/2**20,1),'saltati',saltati)
# ---------------------------------------------------------------- tavolozza
@njit(cache=True)
def vicino(C,P):
    I=np.empty(len(C),np.int32); D=np.empty(len(C),np.int32)
    for i in range(len(C)):
        b=1<<30;k=0
        for j in range(len(P)):
            r=C[i,0]-P[j,0];g=C[i,1]-P[j,1];q=C[i,2]-P[j,2]; d=3*r*r+4*g*g+2*q*q
            if d<b: b=d;k=j
        I[i]=k;D[i]=b
    return I,D
def scegli(C,n,k):
    """k colori per i colori C presenti n volte: prima i piu comuni, poi i piu lontani (le parti piccole e accese), infine un ritocco"""
    if len(C)<=k: return C
    base=max(1,k-max(1,k//6)); px=np.repeat(C,np.minimum(n,4000),0).astype(np.uint8); raw=np.concatenate([px,np.full((len(px),1),255,np.uint8)],1)
    _,pal=imagequant.quantize_raw_rgba_bytes(raw.tobytes(),len(px),1,dithering_level=0.,max_colors=max(2,base)); P=np.unique(np.array(pal,int).reshape(-1,4)[:,:3],axis=0)[:k]
    while len(P)<k:
        _,D=vicino(C,P); i=int((D*np.minimum(n,6)**.5).argmax()); P=np.vstack([P,C[i]])
    for _ in range(4):
        I,_d=vicino(C,P); s=np.stack([np.bincount(I,n*C[:,c],k) for c in range(3)],1); t=np.bincount(I,n,k); P=np.where(t[:,None]>0,np.round(s/np.maximum(t,1)[:,None]),P).astype(int)
    return P
def tavolozza(a):
    """(indici, tavolozza RGBA, differenza media, differenza massima); la trasparenza resta identica pixel per pixel"""
    f=a.reshape(-1,4).astype(int); K,inv,n=np.unique(f,axis=0,return_inverse=True,return_counts=True); inv=inv.ravel(); val=np.unique(K[:,3])
    if len(K)<=256: PL=K; I=np.arange(len(K))
    else:
        quanti=np.array([(K[:,3]==v).sum() for v in val]); posti=np.minimum(quanti,np.maximum(1,np.floor(256*quanti**.6/(quanti**.6).sum()))).astype(int)
        while posti.sum()<256 and (posti<quanti).any(): posti[np.argmax(np.where(posti<quanti,quanti/posti,-1))]+=1
        while posti.sum()>256: posti[posti.argmax()]-=1
        PL=np.zeros((0,4),int); I=np.zeros(len(K),int)
        for v,k in zip(val,posti):
            s=K[:,3]==v; P=scegli(K[s][:,:3],n[s],k); i,_=vicino(K[s][:,:3],P); I[s]=i+len(PL); PL=np.vstack([PL,np.column_stack([P,np.full(len(P),v)])])
    e=np.abs(PL[I]-K)[:,:3].max(1); assert (PL[I][:,3]==K[:,3]).all(); vis=K[:,3]>0; o=np.argsort(e); c=np.cumsum((n*vis)[o]); tot=max(1,c[-1]) if len(c) else 1
    mx=e[o][min(len(o)-1,np.searchsorted(c,.999*tot))]
    ord_=np.lexsort((PL[:,2]+PL[:,1]*2+PL[:,0],PL[:,3])); rk=np.empty(len(PL),int); rk[ord_]=np.arange(len(PL))   # prima i trasparenti: tabella delle trasparenze corta
    return rk[I][inv].reshape(a.shape[:2]).astype(np.uint8),PL[ord_],float((e*n*vis).sum()/tot),int(mx)
def una(f):
    prima=os.path.getsize(f); im=Image.open(f); im.load(); a=np.array(im.convert('RGBA')); a[a[...,3]==0]=0; idx,pal,med,mx=tavolozza(a); piena=med>SOGLIA_MEDIA or mx>SOGLIA_MAX or f.endswith('pack_icon.png'); b=io.BytesIO()
    if piena: (Image.fromarray(a) if a[...,3].min()<255 else Image.fromarray(a[...,:3])).save(b,'PNG')
    else:
        q=Image.fromarray(idx,'P'); q.putpalette(pal[:,:3].astype(np.uint8).tobytes()); t=pal[:,3]; op={'transparency':bytes(t[:int(np.max(np.where(t<255)[0]))+1].tolist())} if (t<255).any() else {}; q.save(b,'PNG',**op)
    d=oxipng.optimize_from_memory(b.getvalue(),level=5,strip=oxipng.StripChunks.safe(),optimize_alpha=False); c=np.array(Image.open(io.BytesIO(d)).convert('RGBA')); assert (c[...,3]==a[...,3]).all() and c.shape==a.shape,f
    open(f,'wb').write(d); return os.path.relpath(f,A['RP']),prima,len(d),med,mx,piena
def impacchetta_zip(arc):
    """un .mcpack per pacchetto, voci senza compressione propria; il .mcaddon esterno comprime tutto insieme"""
    with zipfile.ZipFile(arc,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for k in('BP','RP'):
            b=io.BytesIO(); ff=[os.path.relpath(os.path.join(r,f),A[k]) for r,_,L in os.walk(A[k]) for f in L]; ff.sort(key=lambda p:(p!='manifest.json',os.path.splitext(p)[1],p))
            with zipfile.ZipFile(b,'w',zipfile.ZIP_STORED) as y:
                for p in ff: y.writestr(zipfile.ZipInfo(p,(2026,1,1,0,0,0)),open(f'{A[k]}/{p}','rb').read())
            z.writestr(zipfile.ZipInfo(f'UltimateCraft_Guns_{k}.mcpack',(2026,1,1,0,0,0)),b.getvalue(),zipfile.ZIP_DEFLATED,9)
def main():
    for k in DA: shutil.rmtree(A[k],ignore_errors=True); shutil.copytree(DA[k],A[k])
    u=lambda n:str(uuid.uuid5(uuid.NAMESPACE_URL,'arsenale-realistico/compressed/'+n)); m={k:J(A[k]+'/manifest.json') for k in A}; vecchi={}
    for k in A:   # gli stessi identificativi della vecchia [Compressed]
        for x in [m[k]['header']]+m[k]['modules']: x['uuid']=vecchi.setdefault(x['uuid'],u(x['uuid']))
    for k in A:
        for x in m[k]['dependencies']:
            if 'uuid' in x: x['uuid']=vecchi[x['uuid']]
        W(A[k]+'/manifest.json',m[k])
        for f in glob.glob(A[k]+'/texts/*.lang'):
            R=open(f,encoding='utf8').read().split('\n'); assert sum(r.startswith('pack.name=') for r in R)==1; open(f,'w',encoding='utf8').write('\n'.join('pack.name='+NOME if r.startswith('pack.name=') else r for r in R))
        for f in glob.glob(A[k]+'/**/*.json',recursive=True):
            if not f.endswith('manifest.json'): W(f,J(f))
    reimpacchetta(A['RP'])
    L=glob.glob(A['RP']+'/**/*.png',recursive=True)+glob.glob(A['BP']+'/**/*.png',recursive=True)
    with ProcessPoolExecutor(2,mp_context=multiprocessing.get_context('spawn'),max_tasks_per_child=3) as p: R=list(p.map(una,L,chunksize=8))   # processi rinnovati: la memoria non cresce, e se uno muore si ferma con un errore
    json.dump(R,open('/tmp/compresse.json','w')); g=collections.defaultdict(lambda:[0,0,0,0,0,0])
    for f,a,b,med,mx,pi in R: x=g[os.path.dirname(f)]; x[0]+=1;x[1]+=a;x[2]+=b;x[3]=max(x[3],med);x[4]=max(x[4],mx);x[5]+=pi
    for k,x in g.items(): print(f"{k:40} {x[0]:4} {x[1]/1e6:6.2f} -> {x[2]/1e6:6.2f} MB  media peggiore {x[3]:.2f} massimo {x[4]} a colori pieni {x[5]}")
    v='.'.join(map(str,m['BP']['header']['version'])); arc=f'{os.path.dirname(QUI)}/dist/UltimateCraft-Guns-Expansion-v{v}.mcaddon'; os.makedirs(os.path.dirname(arc),exist_ok=True); impacchetta_zip(arc)
    for k in A: print(k,*(round(sum(os.path.getsize(os.path.join(r,f)) for r,_,L in os.walk(D[k]) for f in L)/1e6,1) for D in(DA,A)),'MB installato')
    print(arc,os.path.getsize(arc)/1e6,'MB')
if __name__=='__main__': main()
