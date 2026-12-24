"""Cuts the takes used by suoni.py out of the CC0 libraries (see SOUND_CREDITS.md) into registrazioni/*.flac.
Only needed again when new takes are wanted:  python3 registra.py <folder with the libraries converted to 44.1 kHz wav>"""
import sys, os, subprocess, numpy as np, warnings
from scipy.io import wavfile
warnings.simplefilter('ignore'); SR=44100; QUI=os.path.dirname(os.path.abspath(__file__)); DOVE=QUI+'/registrazioni'
# spari: file, istanti dei colpi (s) -> nome_1, nome_2 ...
VICINI={'ppq':[('X_39P',[1.407,6.443,10.66])],'m1911':[('A_42P',[.94,5.001]),('A_41',[1.143])],'bersa':[('F_47P',None)],'sw':[('V_27P',[.804,6.218]),('V_25',[1.219])],
 'ar15':[('D_32P',[.702,5.647]),('D_31',[7.172])],'ak':[('C_28P',[.611,3.257,6.02,9.155])],'sks':[('U_14P',[3.576,6.755,10.209])],'m45':[('G_31P',[.309,3.5,6.727])],'ppsh':[('P_30P',[.968,4.386,8.241,11.42])],
 'tikka':[('W_29P',[.577,5.663])],'mosin':[('M_21P',[1.034,5.019,9.155])],'m1917':[('B_24P',[1.307,6.731])],'marlin':[('I_22P',[.738,7.002])],'savage':[('T_27P',[.95,4.967])],
 'nova':[('O_21P',[.431,3.464])],'model12':[('K_22P',[.842,7.445])],'daly':[('H_21P',[.463,3.075])],'mossberg':[('N_30P',[1.696,4.961])],'ppq_sil':[('X_45',[.826,4.596]),('X_47',[.98])]}
MEDI={'m_1911':[('A_34P',[1.54,6.655])],'m_ppq':[('X_31P',[1.084,5.242])],'m_ar15':[('D_24P',[.549,3.909])],'m_ak':[('C_31P',[.337,4.4])],'m_tikka':[('W_24P',[.754,5.376])],'m_mosin':[('M_26P',[1.137,6.104])],
 'm_nova':[('O_17P',None)],'m_model12':[('K_17P',None)],'m_sil':[('X_34',[1.088,6.729])]}
# meccaniche: nome -> (file, inizio, durata)
MECC={'pi_via':[('X_5',1.33,.3),('X_5',3.61,.27)],'pi_dentro':[('X_4',.84,.25),('X_4',2.98,.22)],'pi_carrello':[('A_17',.88,.16),('A_18',.64,.16)],'pi_scarrella':[('X_23',.75,.3),('A_26',.16,.3)],'pi_vuoto':[('A_19',.67,.12)],
 'ar_via':[('D_5',1.18,.56)],'ar_dentro':[('D_4',.93,.5)],'ar_carrello':[('D_13',.32,.16),('D_13',1.17,.16)],'ar_scarrella':[('D_14',.49,.34),('D_15',.26,.34)],'ar_vuoto':[('D_16',.35,.11)],
 'ak_via':[('C_11',.27,.28)],'ak_dentro':[('C_10',.19,.2)],'ak_scarrella':[('C_14',.22,.44),('C_14',1.14,.45)],'ak_vuoto':[('C_7',.31,.11)],
 'sm_via':[('G_9',1.19,.12),('P_7',.11,.55)],'sm_dentro':[('G_8',.35,.25),('G_8',1.69,.27)],'sm_scarrella':[('G_10',.2,.36),('P_8',2.73,.31)],
 'tm_apri':[('V_11',1.48,.18)],'tm_espelli':[('V_3',1.11,.13)],'tm_colpi':[('V_2',3.8,.36),('V_2',6.6,.33)],'tm_chiudi':[('V_12',.85,.12)],'tm_gira':[('V_19',.17,1.1)],'tm_vuoto':[('V_5',None,.14)],
 'po_cartuccia':[('H_3',.62,.8),('H_3',3.16,.7),('H_3',7.01,.62)],'po_pompa':[('H_6',1.21,.5),('O_6',1.01,.48)],'po_apri':[('O_4',.96,.3)],'po_chiudi':[('O_5',1.03,.27)],'po_vuoto':[('H_8',.99,.12)],'po_camera':[('H_7',.94,.65)],
 'le_cartuccia':[('L_0',5.77,.8),('L_0',12.24,.57)],'le_leva':[('I_10',.83,.62)],'le_vuoto':[('I_8',.89,.11)],
 'bo_via':[('W_5',1.06,.25)],'bo_dentro':[('W_4',.97,.3)],'bo_otturatore':[('W_16',.29,1.0),('M_14',.53,1.08)],'bo_avanti':[('W_12',.51,.24)],'bo_vuoto':[('W_13',.39,.11)],'bo_indietro':[('W_9',.28,.42)],
 'gr_via':[('N_11',.27,.5)],'gr_dentro':[('N_10',.76,.22)],'selettore':[('D_19',.29,.12),('D_20',.29,.16)]}
LAME={'fend_leggero':['katana-swing-1','katana-swing-2','sabre-swing-2','seax-swing-1'],'fend_pesante':['axe-swing-1','axe-swing-2','axe-swing-3','spear-swing-2'],'estrai_lama':['katana-draw-fast-1','katana-draw-fast-2'],'estrai_pugnale':['dagger-draw-fast-1','seax-draw-fast-1'],'cozzo':['axe-katana-1','sabre-katana-1','seax-norse-sword-1','norse-sword-katana-1']}
def main(P):
    os.makedirs(DOVE,exist_ok=True)
    def leggi(n):
        sr,x=wavfile.read(f'{P}/{n}.wav'); assert sr==SR; x=x.astype('f8'); return x if x.ndim>1 else x[:,None]
    def salva(n,x):
        n0=int(.002*SR); x=x-x.mean(); x[:n0]*=np.linspace(0,1,n0); f=int(.03*SR) if len(x)>.3*SR else int(.012*SR); x[-f:]*=np.linspace(1,0,f); x=x/np.abs(x).max()*.97
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f64le','-ar',str(SR),'-ac','1','-i','-','-c:a','flac','-compression_level','12','-sample_fmt','s16',f'{DOVE}/{n}.flac'],input=x.tobytes(),check=True)
    def picchi(x,gap=1.5):
        e=np.abs(x).max(1); o=[]; i=0
        while True:
            j=np.flatnonzero(e[i:]>e.max()*.35)
            if not len(j): return o
            o.append((i+j[0])/SR); i=i+j[0]+int(gap*SR)
            if i>=len(e): return o
    for tab,dur in((VICINI,.95),(MEDI,1.9)):
        for nome,L in tab.items():
            k=0
            for f,T in L:
                x=leggi(f)
                for t in (T or picchi(x)):
                    # l'istante e' approssimato: si cerca il fronte vero
                    a=max(0,int((t-.03)*SR)); s=x[a:a+int((dur+.08)*SR)]; c=int(np.abs(s[:int(.12*SR)]).max(0).argmax()); s=s[:,c]; e=np.abs(s); i=int(np.flatnonzero(e[:int(.12*SR)]>e[:int(.12*SR)].max()*.08)[0]); i=max(0,i-int(.003*SR))
                    k+=1; salva(f'{nome}_{k}',s[i:i+int(dur*SR)].copy())
    for nome,L in MECC.items():
        for k,(f,t,d) in enumerate(L,1):
            x=leggi(f); c=int(np.abs(x).max(0).argmax()); x=x[:,c]; t=picchi(x[:,None])[0]-.03 if t is None else t; salva(f'{nome}_{k}',x[max(0,int((t-.004)*SR)):int((t+d+.03)*SR)].copy())
    for nome,L in LAME.items():
        for k,f in enumerate(L,1): x=leggi(f); salva(f'{nome}_{k}',x[:,int(np.abs(x).max(0).argmax())].copy())
    print(len(os.listdir(DOVE)),'clips',sum(os.path.getsize(f'{DOVE}/{f}') for f in os.listdir(DOVE))//1024,'KB')
if __name__=='__main__': main(sys.argv[1])
