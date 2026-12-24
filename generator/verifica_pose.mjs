// valuta le animazioni ESPORTATE come farebbe il gioco (somma dei canali) e stampa i valori per verifica_pose.py
import fs from 'fs'; const RP=process.argv[2]; const rd=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const M={sin:x=>Math.sin(x*Math.PI/180),cos:x=>Math.cos(x*Math.PI/180),abs:Math.abs,clamp:(x,a,b)=>Math.min(b,Math.max(a,x)),max:Math.max};
const ev=(e,S,T)=>{ if(typeof e==='number')return e; const f=new Function('math','q','v','context','$T','return ('+e.replace(/\bthis\b/g,'$T')+')'); const r=f(M,S.q,S.v,S.c,T); if(typeof r==='boolean')return +r; if(typeof r!=='number'||Number.isNaN(r))throw Error(e+' -> '+r); return r};
const key=(ch,t,S,T)=>{ if(Array.isArray(ch))return ch.map((e,i)=>ev(e,S,T[i])); const k=Object.keys(ch).map(Number); const n=Object.keys(ch); let i=k.findIndex(x=>x>=t-1e-9); if(i<0)i=k.length-1; const b=ch[n[i]].map((e,j)=>ev(e,S,T[j])); if(i===0||Math.abs(k[i]-t)<1e-9)return b; const a=ch[n[i-1]].map((e,j)=>ev(e,S,T[j])),u=(t-k[i-1])/(k[i]-k[i-1]); return a.map((x,j)=>x+(b[j]-x)*u)};
const out={}; const CO=rd(RP+'/animations/giocatore/comuni.animation.json').animations;
for(const f of fs.readdirSync(RP+'/animations/giocatore')){ if(f.startsWith('comuni'))continue; const id=f.split('.')[0],A=rd(RP+'/animations/giocatore/'+f).animations,g=n=>A['animation.arsenale.g.'+id+'.'+n]??CO['animation.arsenale.g.'+n],due=!!A['animation.arsenale.g.'+id+'.ricarica']||id==='motosega',PR=due?[['presa',0],['calma',0],[id==='tempesta'?'terza_pesante':id==='motosega'?'terza_motosega':'terza_arma',0]]:[['presa',0]]; out[id]={};
 const calc=(fp,sn,L)=>{ const S={v:{is_first_person:fp,bob_animation:0,hand_bob:.05,attack_time:0,first_person_item_rotation_factor:0},q:{is_sneaking:sn,is_swimming:0,is_sleeping:0,is_gliding:0,target_x_rotation:0,target_y_rotation:0,walk_distance:1.3,life_time:2},c:{}};
  const B={rightarm:{position:fp?[13.5,-10,12]:[0,0,0],rotation:fp?[95,-45,115]:[-20,0,2],scale:[1,1,1]},rightitem:{position:fp?[0,0,-1]:[0,0,0],rotation:[0,0,0],scale:[1,1,1]},leftarm:{position:[0,0,0],rotation:fp?[0,0,0]:[10,0,-2],scale:[1,1,1]}};
  for(const [n,t] of L){const an=g(n); if(!an)throw Error(id+n); for(const b in an.bones)for(const c in an.bones[b]){const x=key(an.bones[b][c],t,S,B[b][c]); B[b][c]=B[b][c].map((o,i)=>c==='scale'?o*x[i]:o+x[i])}} return B};
 out[id].presa=calc(1,0,PR); out[id].tp=calc(0,0,PR);
 for(const n of['ricarica','mossa','sparo','mira'])if(g(n)){const L=g(n).animation_length; out[id][n]=[]; for(const u of[0,.25,.5,.75,1])out[id][n].push([u*L,calc(1,0,[...PR,[n,u*L]])])}
 if(g('mira_via')){out[id].via=calc(1,0,[...PR,['mira_via',.15]])} }
console.log(JSON.stringify(out));
