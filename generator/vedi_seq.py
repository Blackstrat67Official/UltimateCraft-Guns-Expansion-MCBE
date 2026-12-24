import sys; from vedi_braccia import *
T=[]
for i in sys.argv[1].split(','):
    m=arma_modello(i); cuoci(m,8); P=pose(m)
    if i in ARMI_FUOCO:
        d=ARMI_FUOCO[i]; A,L=sparo(m,d); S=seq(m,P,A,L)
        for t in (.02,.5*L if L>.5 else .06): x=min(S,key=lambda q:abs(q[0]-t)); T.append(scena(m,x[2],x[3],x[4],A,x[0],f'{i} sparo {x[0]:.2f}'))
        A,L=ricarica(m,d); S=seq(m,P,A,L); ts=(.15,.3,.45,.6,.68,.85)
    else: A,L=MOSSE[ARMI_MISCHIA[i][3]]; S=seq(m,P,A,L); ts=(0,.12,.25,.35,.45,.6,.75,.9)
    for t in ts: x=min(S,key=lambda q:abs(q[0]-t*L)); T.append(scena(m,x[2],x[3],x[4],A,x[0],f'{i} {t}'))
W,H=640,295; im=np.vstack([np.hstack(T[r:r+8]) for r in range(0,len(T),8)]); cv2.imwrite(sys.argv[2],cv2.resize(im,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA))
