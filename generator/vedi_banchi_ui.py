"""Disegna le finestre dei banchi: le parti dell'addon si leggono dai file veri di ui/, quelle di Minecraft sono disegnate con le sue misure.
Uso: python3 vedi_banchi_ui.py cartella_texture_vanilla uscita.png"""
import json,os,sys; from PIL import Image,ImageDraw,ImageFont
QUI=os.path.dirname(os.path.abspath(__file__)); B=QUI+'/../build/UltimateCraft_Guns_'; RP=B+'RP'; VA=sys.argv[1]; K=4; J=lambda p:json.load(open(p)); F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(s*K))
def tex(p,w,h):
    f=next(f'{r}/{p}' for r in(RP,VA) if os.path.exists(f'{r}/{p}.png')); im=Image.open(f+'.png').convert('RGBA'); W,H=max(1,round(w*K)),max(1,round(h*K))
    if not os.path.exists(f+'.json') or im.width<4: return im.resize((W,H),0)
    d=J(f+'.json'); n=d['nineslice_size']; n=n if isinstance(n,int) else n[0]; k=im.width/d['base_size'][0]; a=round(n*k); c=n*K; o=Image.new('RGBA',(W,H)); X=[(0,a,0,c),(a,im.width-a,c,W-c),(im.width-a,im.width,W-c,W)]; Y=[(0,a,0,c),(a,im.height-a,c,H-c),(im.height-a,im.height,H-c,H)]
    for x0,x1,p0,p1 in X:
        for y0,y1,q0,q1 in Y:
            if x1>x0 and y1>y0 and p1>p0 and q1>q0: o.paste(im.crop((x0,y0,x1,y1)).resize((p1-p0,q1-q0),0),(p0,q0))
    return o
class S:
    def __init__(s,w,h,bg): s.w,s.h=w,h; s.im=Image.new('RGBA',(round(w*K),round(h*K)),bg); s.d=ImageDraw.Draw(s.im)
    def t(s,p,x,y,w,h): s.im.alpha_composite(tex(p,w,h),(round(x*K),round(y*K)))
    def cella(s,x,y,l,ic=None,n='',som=None):
        s.t('textures/ui/cell_image',x,y,l,l)
        if som and not ic: s.t(som,x,y,l,l)
        if ic: k=l*.86; s.t('textures/items/arsenale/'+ic,x+(l-k)/2,y+(l-k)/2,k,k)
        if n: s.d.text(((x+l)*K-4,(y+l)*K-3),str(n),font=F(6),fill='white',anchor='rs',stroke_width=2,stroke_fill=(50,50,50))
    def testo(s,x,y,t,k=1,c=(64,64,64),a='la'): s.d.text((x*K,y*K),t,font=F(6.6*k),fill=c,anchor=a)
def pc(v,p): return float(v.split('%')[0])*p/100+(float(v.split('+')[1].strip()[:-2]) if '+' in v else 0) if isinstance(v,str) else v
def velo(s,ns,nome,x,y,l,celle,cella):
    u=J(f'{RP}/ui/{"inventory_screen" if ns=="crafting" else "inventory_screen_pocket"}.json')['ucge_velo_'+nome]; dietro=[c for c in u['controls'] if 'cornice' in c]; sopra=[c for c in u['controls'] if 'cornice' not in c]
    for c in dietro: q=c['cornice']; w=pc(q['size'][0],l); s.t(q['texture'],x-(w-l)/2,y-(w-l)/2,w,w)
    for i in range(9): s.t('textures/ui/cell_image',x+i%3*cella,y+i//3*cella,cella,cella)
    for c in sopra:
        for q in c.values(): s.t(q['texture'],x+pc(q['offset'][0],l),y+pc(q['offset'][1],l),pc(q['size'][0],l),pc(q['size'][1],l))
    for i,k in enumerate(celle):
        if k: s.t('textures/items/arsenale/'+k,x+i%3*cella+cella*.08,y+i//3*cella+cella*.08,cella*.84,cella*.84)
def borsa(s,x,y,l,piene):
    for i in range(27): s.cella(x+i%9*l,y+i//9*l,l,piene.get(i))
    for i in range(9): s.cella(x+i*l,y+3*l+4,l,piene.get(27+i))
def lavoro(nome,titolo,celle,esce,n=''):
    s=S(176,166,(0,0,0,0)); s.t('textures/ui/dialog_background_opaque',0,0,176,166); s.testo(29,6,titolo); velo(s,'crafting',nome,29,16,54,celle,18); s.t('textures/ui/arrow_large',90,35.5,22,15); s.cella(123,30,26,esce,n); s.testo(8,72,'Inventory'); borsa(s,7,83,18,{}); return s.im
def tasca_lavoro(nome,titolo,celle,esce):
    s=S(120,176,(0,0,0,0)); s.t('textures/ui/dialog_background_opaque',0,0,120,176); s.testo(60,12,titolo,.9,a='ma'); velo(s,'crafting_pocket',nome,18,24,84,celle,28); s.cella(42,132,36,esce); return s.im
def officina(tasca,dentro):
    u=J(RP+'/ui/data_driven_container_screen.json'); o=[]
    def cerca(x,n):
        if isinstance(x,dict):
            for k,v in x.items():
                if k==n: return v
                r=cerca(v,n)
                if r: return r
        if isinstance(x,list):
            for v in x:
                r=cerca(v,n)
                if r: return r
    P=cerca(u['ucge_officina_tasca' if tasca else 'ucge_officina'],'posti')
    if tasca: s=S(230,186,(0,0,0,0)); s.t('textures/ui/dialog_background_opaque',0,0,230,186); s.testo(115,8,'Weapon Mod Bench',a='ma'); C=P['controls'][0]['centro']; W,H=C['size']; ox,oy=(230-W)/2,(20+(186-20-H)/2); C=C['controls']
    else: s=S(176,226,(0,0,0,0)); s.t('textures/ui/dialog_background_opaque',0,0,176,226); s.testo(7,6,'Weapon Mod Bench'); ox,oy=0,4; C=P['controls']
    for c in C:
        for k,q in c.items():
            x,y=ox+q['offset'][0],oy+q['offset'][1]
            if q['type']=='image': s.t(q['texture'],x,y,*q['size'])
            elif q['type']=='label': s.testo(x+q['size'][0]/2,y,q['text'],q['font_scale_factor'],a='ma')
            else: it=q['controls'][0]['item@data_driven_container.container_grid_item']; i=it['collection_index']; s.cella(x,y,it['size'][0],dentro.get(i),som=u[it['$cell_overlay_ref'].split('.')[1]]['texture'])
    if not tasca: s.testo(8,136,'Inventory'); borsa(s,7,146,18,{})
    return s.im
if __name__=='__main__':
    I=[lavoro('parti',"Gunsmith Parts Bench",['bp_lupo','canna']+['']*7,'p_lupo_barrel'),lavoro('lab',"Ammunition Lab",['bullet_cores','gunpowder' if 0 else '','casings','casings','primers']+['']*4,'muni_556','24'),lavoro('montaggio',"Weapon Assembly Bench",['']*9,None),lavoro('montaggio',"Weapon Assembly Bench",['','p_lupo_sight','','p_lupo_barrel','p_lupo_receiver','p_lupo_stock','','p_lupo_mag','p_lupo_grip'],'lupo'),
       officina(False,{}),officina(False,{0:'lupo_mod_s6',1:'a_scope',2:'a_sup',3:'a_grip',5:'coat_koi'}),officina(True,{0:'lupo_mod_s6',1:'a_scope',2:'a_sup',3:'a_grip',5:'coat_koi'}),tasca_lavoro('montaggio',"Weapon Assembly Bench",['']*9,None)]
    r=[I[:4],I[4:]]; W=max(sum(i.width+16 for i in x) for x in r); H=sum(max(i.height for i in x)+16 for x in r); o=Image.new('RGB',(W,H),(96,118,140)); y=8
    for x_ in r:
        x=8
        for i in x_: o.paste(i,(x,y),i); x+=i.width+16
        y+=max(i.height for i in x_)+16
    o.resize((o.width//2,o.height//2),3).save(sys.argv[2])
