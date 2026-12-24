"""Disegna la finestra dei banchi leggendo il vero ui/server_form.json: controlla posizioni, collegamenti e testi fuori misura.
Uso: vedi_finestra.py forms.json cartella_texture_vanilla uscita.png"""
import json,sys,re,cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFont
RP=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'packs/UltimateCraft_Guns_RP'); UI=json.load(open(RP+'/ui/server_form.json')); K=4
class T(str):
    def __sub__(s,o): return T(s.replace(o,''))
def val(e,v):
    e=re.sub(r"'([^']*)'",lambda m:'T('+repr(m[1])+')',e); e=re.sub(r"#(\w+)",lambda m:f"v.get('#{m[1]}',T(''))",e); e=re.sub(r"(?<![=<>!])=(?!=)","==",e); return eval(e,{'T':T,'v':v})
STR={**{c:2 for c in "i.,:;|!'"},**{c:3 for c in 'l`'},**{c:4 for c in 'It []'},**{c:5 for c in 'fk"<>(){}*'},**{c:7 for c in '@~'}}
def larg(t): return sum(STR.get(c,6) for c in t)
COL={'0':(0,0,0),'7':(170,170,170),'8':(85,85,85),'a':(85,255,85),'c':(255,85,85),'f':(255,255,255),'6':(255,170,0),'e':(255,255,85),'2':(0,170,0),'4':(170,0,0)}
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(8.2*K)); cache={}
def nove(im,w,h,p):
    """stira l'immagine come fa il gioco: angoli fissi se la texture ha un file nineslice"""
    W,H=round(w*K),round(h*K); j=next((f'{r}/{p}.json' for r in(RP,sys.argv[2]) if os.path.exists(f'{r}/{p}.json')),None)
    if not j: return im.resize((W,H),Image.NEAREST)
    d=json.load(open(j)); n=d['nineslice_size']; bw,bh=d['base_size']; L4=n if isinstance(n,list) else [n]*4; n=max(L4[0],L4[1],L4[2],L4[3]); sx,sy=im.width/bw,im.height/bh; o=Image.new('RGBA',(W,H)); c=n*K
    l_,t_,r_,b_=L4; X=[(0,l_,0,l_*K),(l_,max(l_,bw-r_),l_*K,W-r_*K),(bw-r_,bw,W-r_*K,W)]; Y=[(0,t_,0,t_*K),(t_,max(t_,bh-b_),t_*K,H-b_*K),(bh-b_,bh,H-b_*K,H)]
    if d.get('tiled') or isinstance(d['nineslice_size'],list): X[1]=(min(l_,bw-1),max(l_,bw-r_)+(bw-r_<=l_),*X[1][2:]); Y[1]=(min(t_,bh-1),max(t_,bh-b_)+(bh-b_<=t_),*Y[1][2:])
    elif min(bw,bh)<=2*n: return im.resize((W,H),Image.NEAREST)   # ritaglio degenere: il gioco stira
    for a0,a1,p0,p1 in X:
        for b0,b1,q0,q1 in Y:
            if a1>a0 and b1>b0 and p1>p0 and q1>q0: o.paste(im.crop((round(a0*sx),round(b0*sy),max(round(a0*sx)+1,round(a1*sx)),max(round(b0*sy)+1,round(b1*sy)))).resize((p1-p0,q1-q0),Image.NEAREST),(p0,q0))
    return o
def tex(p):
    if p not in cache:
        for r in(RP,sys.argv[2]):
            if os.path.exists(f'{r}/{p}.png'): cache[p]=Image.open(f'{r}/{p}.png').convert('RGBA'); break
        else: raise SystemExit('texture mancante '+p)
    return cache[p]
avvisi=[]
class Finestra:
    def __init__(s,form): s.f=form; s.L=[]
    def bind(s,o,i,titolo):
        v={'#title_text':T(titolo)}
        if o.get('type')=='image' and 'texture' in o: v['#texture']=T(o['texture'])
        for b in o.get('bindings',[]):
            if b.get('binding_type')=='collection':
                t,ic=s.f['slots'][i]; x={'#form_button_text':T(t),'#form_button_texture':T(ic or ''),'#form_button_texture_file_system':T('InUserPackage')}[b['binding_name']]; v[b.get('binding_name_override',b['binding_name'])]=x
            elif b.get('binding_type')=='view': v[b['target_property_name']]=val(b['source_property_name'],v)
        return v
    def dim(s,x,p): return p if x=='100%' else p if x=='default' else float(x)
    def va(s,nome,o,x,y,w,h,i,l):
        if '@' in nome:
            base=nome.split('@')[1]
            if base.startswith('server_form.'): o={**UI[base[12:]],**o}
            elif base=='common_buttons.light_text_button': o={'type':'panel',**o,'controls':[{'bordo':{'type':'image','texture':'textures/ui/control','size':['100%','100%'],'layer':1}},{'fondo':{'type':'image','texture':'textures/ui/button_borderless_light','size':[o['size'][0]-2,o['size'][1]-2],'layer':2}},{'t':{'type':'label','text':'#form_button_text','size':['default','default'],'layer':3,'color':[.3,.3,.3],'anchor_from':'center','bindings':[{'binding_type':'collection','binding_name':'#form_button_text'}]}}]}
            elif base=='common.button': o={'type':'button',**o}
            elif base=='common.close_button': o={'type':'image','texture':'textures/ui/close_button_default','size':[15,15],'offset':[o['$close_button_offset'][0]-3,o['$close_button_offset'][1]+3],'anchor_from':'top_right','layer':20}
        v=s.bind(o,i,s.f['title']); 
        if v.get('#visible') is False: return
        W,H=[s.dim(k,p) for k,p in zip(o.get('size',['100%','100%']),(w,h))]; ox,oy=o.get('offset',[0,0]); a=o.get('anchor_from','center'); l+=o.get('layer',0); t=o.get('type')
        if t=='label':
            tx=str(v.get(o['text'],o['text'])) if o['text'].startswith('#') else o['text']; sc=o.get('font_scale_factor',1); righe=[]
            lim=(o['size'][0] if o['size'][0]!='default' else 1e9)/sc
            for r in tx.split('\n'):
                cur='';n=0;ult=''
                for par in re.split(r'(?<= )',r):
                    p_=re.sub('§.','',par)
                    if n+larg(p_.rstrip())>lim and cur: righe.append(cur); cur=ult; n=0
                    cur+=par; n+=larg(p_); c=re.findall('§.',cur); ult=c[-1] if c else ''
                    if larg(p_)>lim+1: avvisi.append(('parola troppo lunga',i,p_))
                righe.append(cur)
            W=max([larg(re.sub('§.','',r))*sc for r in righe]+[0]) if o['size'][0]=='default' or o.get('text_alignment','left')=='left' else o['size'][0]; H=9*len(righe)*sc
            if o['size'][1]!='default' and H>o['size'][1]: avvisi.append(('testo alto',i,tx))
            if larg(re.sub('§.','',max(righe,key=len)))*sc>300: avvisi.append(('riga lunga',righe))
            if h and H>h+2 and o['anchor_from']=='top_left' and oy<3: avvisi.append(('testo piu alto del riquadro',i,round(H),h,tx))
        X=x+ox+(0 if 'left' in a else (w-W)/2 if a in('center','top_middle') else w-W); Y=y+oy+(0 if 'top' in a else (h-H)/2)
        if t=='image': s.L.append((l,len(s.L),'i',X,Y,W,H,str(v.get('#texture',o.get('texture')))))
        elif t=='label': s.L.append((l,len(s.L),'t',X,Y,sc,[.3,.3,.3] if o.get('color')=='$title_text_color' else o.get('color',[1,1,1]),o.get('shadow',False),righe,W,o.get('text_alignment','left')))
        px=X
        for c in o.get('controls',[]):
            (n,q),=c.items()
            if n in('hover','pressed'): continue
            j=q.get('collection_index',i)
            if t=='stack_panel': cw,ch=q['size']; s.va(n,{**q},px,Y,cw,ch,j,l); px+=cw
            else: s.va(n,q,X,Y,W,H,j,l)
        if t=='stack_panel' and px>X+W+.01: avvisi.append(('fila oltre il bordo',nome,px-X,W))
    def disegna(s):
        M=20; im=Image.new('RGBA',((318+2*M)*K,(188+2*M)*K),(96,120,92,255)); s.va('radice',UI['ucge_benches'],M,M,318,188,0,0)
        for e in sorted(s.L,key=lambda e:e[:2]):
            if e[2]=='i':
                _,_,_,x,y,w,h,p=e; t=nove(tex(p),w,h,p); im.alpha_composite(t,(round(x*K),round(y*K)))
            else:
                _,_,_,x,y,sc,col,ombra,righe,Wt,al=e
                for n,r in enumerate(righe):
                    cx=x+((Wt-larg(re.sub('§.','',r))*sc)/(2 if al=='center' else 1) if al!='left' else 0); c0=tuple(int(255*q) for q in col); c=c0; k=0; y0=y+n*9*sc
                    while k<len(r):
                        if r[k]=='§': c=COL.get(r[k+1],c0); k+=2; continue
                        ch=r[k]; q=Image.new('RGBA',(12*K,12*K)); d=ImageDraw.Draw(q); a=(STR.get(ch,6)-1)*K; bw=max(1,d.textlength(ch,F))
                        if ch=='|': d.rectangle((0,0,K-1,8*K),fill=c+(255,))
                        else: d.text((0,-1*K),ch,font=F,fill=c+(255,)); q=q.resize((max(1,round(q.width*a/bw)),q.height),Image.BILINEAR) if ch!=' ' else q
                        q=q.resize((max(1,round(q.width*sc)),round(q.height*sc)),Image.BILINEAR); om=Image.new('RGBA',q.size,tuple(z//4 for z in c)+(0,)); om.putalpha(q.getchannel('A')); (im.alpha_composite(om,(round((cx+sc)*K),round((y0+sc)*K))) if ombra else None); im.alpha_composite(q,(round(cx*K),round(y0*K))); cx+=STR.get(ch,6)*sc; k+=1
        return im
if __name__=='__main__':
    fo=json.load(open(sys.argv[1])); ims=[Finestra(f).disegna() for f in fo.values()]
    n=2; w,h=ims[0].size; out=Image.new('RGB',(w*n,h*((len(ims)+n-1)//n)))
    for i,m in enumerate(ims): out.paste(m.convert('RGB'),(i%n*w,i//n*h))
    out.resize((out.width*5//8,out.height*5//8),Image.LANCZOS).save(sys.argv[3]); print(list(fo),avvisi)
