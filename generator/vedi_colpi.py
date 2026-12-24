import sys; from vedi_braccia import *; from fendenti import *
T=[]
for i in sys.argv[1].split(','):
    m=arma_modello(i); cuoci(m,8); P=pose(m)
    for n in combo(i)+[ARMI_MISCHIA[i][3]]:
        S,L=fotogrammi(m,P,n)
        for u in(0,.12,.22,.30,.36,.42,.5,.62,.85): x=min(S,key=lambda q:abs(q[0]-u*L)); T.append(scena(m,x[2],x[3],x[4],lab=f'{i} {n} {u}'))
im=np.vstack([np.hstack(T[r:r+9]) for r in range(0,len(T),9)]); cv2.imwrite(sys.argv[2],cv2.resize(im,None,fx=.38,fy=.38,interpolation=cv2.INTER_AREA))
