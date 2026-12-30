"""Tutte le ricette dell'addon (4.0), in un posto solo: chi le fa, cosa serve, come si dispongono. Da qui nascono i file delle ricette e le pagine del libro.
Ogni banco usa la finestra di lavoro del gioco, con le caselle vere: una ricetta riempie al massimo nove caselle, una cosa per casella."""
from componenti import *; import parti_arma as PA; from equipaggiamento import EQUIP; import equip_nuovi; from granate import GRANATE; from esplosivi import TELECOMANDO; from mediche import MEDICHE; import modificatori as MO, uniche as UN, munizioni_speciali as MS; from binocoli import BINOCOLI; from rivestimenti import RIVESTIMENTI
TAV={'tavolo':('crafting_table',"Crafting Table"),'parti':('ucge_parts',"Gunsmith Parts Bench"),'lab':('ucge_ammo',"Ammunition Lab"),'montaggio':('ucge_assembly',"Weapon Assembly Bench")}
R={}   # id -> dict(banco, altri, n, costo, celle, resto)
BLOCCHI={'gold':('gold_block',9),I:(IB,9),CU:('copper_block',9),CO:('coal_block',9),RE:(RB,9),QZ:('quartz_block',4),'string':('wool',4),'wheat':('hay_block',9),'prismarine_shard':('prismarine',4),'gunpowder':('tnt',5)}
def stringi(c,posti=9):
    """fa stare un costo nelle caselle: le quantita' grandi diventano blocchi, poi si toglie dove ce n'e' di piu'"""
    c=dict(c)
    while sum(c.values())>posti:
        L=[k for k,n in c.items() if k in BLOCCHI and n>=BLOCCHI[k][1]*.6]
        if L: k=max(L,key=lambda k:c[k]); b,q=BLOCCHI[k]; n=c.pop(k); c[b]=c.get(b,0)+max(1,round(n/q)); continue
        k=max(c,key=lambda k:c[k]); assert c[k]>1,c; c[k]-=1
    return c
def aggiungi(id,banco,costo,n=1,celle=None,resto=None,altri=()):
    assert id not in R,id; costo=stringi(costo,8 if resto else 9)
    if resto: celle=[resto]+[k for k,q in costo.items() for _ in range(q)]; celle+=['']*(9-len(celle)); costo={resto:1,**costo}
    R[id]=dict(banco=banco,altri=altri,n=n,costo=costo,celle=celle,resto=resto)
for k,v in COMPONENTI.items():
    if k in FORNACE or k in TROVATI: continue
    aggiungi(k,'lab' if k in LABORATORIO else 'parti',v[4],RESA.get(k,1),altri=('tavolo',) if k=='steel_blend' else ())
PROGETTI={}
for id,c in PA.costi_progetti().items(): PROGETTI[f'bp_{id}']=id; aggiungi(f'bp_{id}','parti',c)
PEZZI={}   # oggetto -> (arma, gruppo, nome, colonna, riga)
for id in PA.ARMI:
    for k,c in PA.costi(id).items(): PEZZI[k]=(id,*PA.pezzi_di(id)[k]); aggiungi(k,'parti',c,resto=f'bp_{id}')
    celle=['']*9
    for k,(g,nm,x,y) in PA.pezzi_di(id).items(): assert not celle[y*3+x],(id,k,celle); celle[y*3+x]=k
    aggiungi(id,'montaggio',{k:1 for k in PA.pezzi_di(id)},celle=celle)
SEGNO_M={'pistole':NU,'mitragliette':CU,'assalto':I,'precisione':GL,'pompa':PL,'pesanti':'gunpowder'}   # un pezzo in piu', diverso per tipo di arma: nessun modificatore costa come un altro
for k,v in MO.MODS.items(): c=dict(v[7]); s=SEGNO_M[v[1]]; c[s]=c.get(s,0)+1; c.update({RE:c.get(RE,0)+1} if k.endswith('laser') else {}); aggiungi(k,'parti',c)
for r in RIVESTIMENTI.values(): aggiungi(r['oggetto'],'parti',r['costo'])
for u in UN.UNICHE.values(): aggiungi(u['modulo'],'parti',u['costo'])
for k,v in MEDICHE.items(): aggiungi(k,'parti',v[3],v[4],altri=('tavolo',) if k=='med_bandage' else ())
for k,(nm,n,_i) in MUNI.items(): aggiungi('muni_'+k,'lab',COSTO_MUNI[k],n)
for k,v in MS.AMO.items(): aggiungi(k,'lab',v[4],MS.RESA_AMO)
for k,v in MS.COLPI.items(): aggiungi(k,'lab',v[3],v[4])
for k,v in GRANATE.items(): aggiungi(k,'lab',v[3],2)
aggiungi('detonator','lab',TELECOMANDO[3])
for k,v in EQUIP.items(): aggiungi(k,'montaggio',v[6])
for k,v in BINOCOLI.items(): aggiungi(k,'montaggio',v[3])
_visti={}
for k,r in R.items():   # due ricette dello stesso banco con gli stessi ingredienti si coprirebbero a vicenda
    for b in(r['banco'],*r['altri']): q=(b,tuple(sorted(r['costo'].items()))); assert q not in _visti,(k,_visti[q],r['costo']); _visti[q]=k
    assert sum(r['costo'].values())<=9,k
def ingrediente(k):
    if k not in MATERIALI: return {"item":"arsenale:"+k}
    v=MATERIALI[k][2]; return {"tag":{'*_planks':'minecraft:planks','*_wool':'minecraft:wool','coal|charcoal':'minecraft:coals'}[v]} if v in('*_planks','*_wool','coal|charcoal') else {"item":"minecraft:"+v.split('|')[0]}
def sagoma(celle):
    """righe della ricetta, senza bordi vuoti: cosi si puo' appoggiare ovunque ci stia"""
    G=[celle[i:i+3] for i in(0,3,6)]; G=[r for i,r in enumerate(G) if any(any(x) for x in G[:i+1]) and any(any(x) for x in G[i:])]; col=[c for c in range(3) if any(r[c] for r in G)]; G=[r[col[0]:col[-1]+1] for r in G]
    nomi={}; [nomi.setdefault(x,'ABCDEFGHI'[len(nomi)]) for r in G for x in r if x]; return [''.join(nomi.get(x,' ') for x in r) for r in G],{v:ingrediente(k) for k,v in nomi.items()}
def scrivi_ricette(BP,J):
    for k,r in R.items():
        testa={"description":{"identifier":"arsenale:"+k},"tags":[TAV[b][0] for b in(r['banco'],*r['altri'])]}; esce={"item":"arsenale:"+k,"count":r['n']}; sempre={"unlock":{"context":"AlwaysUnlocked"}}
        if r['celle']:
            f,c=sagoma(r['celle']); J(f"{BP}/recipes/{k}.json",{"format_version":"1.20.10","minecraft:recipe_shaped":{**testa,"pattern":f,"key":c,**sempre,"result":[esce,{"item":"arsenale:"+r['resto'],"count":1}] if r['resto'] else esce}})
        else: J(f"{BP}/recipes/{k}.json",{"format_version":"1.20.10","minecraft:recipe_shapeless":{**testa,"ingredients":[ingrediente(x) for x,n in r['costo'].items() for _ in range(n)],**sempre,"result":esce}})
    return len(R)
nome_di=lambda k:MATERIALI[k][0] if k in MATERIALI else COMPONENTI[k][0] if k in COMPONENTI else MEDICHE[k][0] if k in MEDICHE else f"{PA.nome_arma(PROGETTI[k])} Blueprint" if k in PROGETTI else f"{PA.nome_arma(PEZZI[k][0])} {PEZZI[k][2]}" if k in PEZZI else MUNI[k[5:]][0]
