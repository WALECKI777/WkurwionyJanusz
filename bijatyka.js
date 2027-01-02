/* NAPIERDALANKA: bijatyka 1 na 1. Osobny plik, korzysta z modeli, dźwięku i zapisu z index.html (obiekt E).
   Zasada walki: cios < garda < dyńka < cios. Długie z oczu kosztują prąd, skok je przeskakuje. */
export default function bijatyka(E){
const{THREE,geo,scal,box,cyl,cvs,F,mat,skora,rdr,A,Z,ton,szum,mow,muz,save,zapisz,BM,G,ludz,tab,audioStart,domenu}=E;
const R=Math.random,rnd=(a,b)=>a+R()*(b-a),pick=a=>a[R()*a.length|0],cl=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t,PI=Math.PI;
if(!save.bij)save.bij={pok:0,ng:0,wyg:0}; // pok = ilu rywali z drabinki leży, ng = ile razy padła Teściowa

/* ---------- ekran ---------- */
const st=document.createElement('style');st.textContent=`
#wHud,#wWyb,#wKon{position:fixed;inset:0;max-width:620px;margin:auto;pointer-events:none;font-weight:800}
#wHud button,#wWyb button,#wKon button{pointer-events:auto}
.wP{position:absolute;top:10px;width:calc(50% - 38px)}.wP.l{left:10px}.wP.p{right:10px;text-align:right}
.wP b{display:block;font-size:19px;line-height:1;margin-bottom:4px;font-weight:900;text-shadow:0 2px 3px #000;white-space:nowrap}
.wZ{height:20px;background:#0009;border:2px solid #fff;border-radius:5px;overflow:hidden;position:relative}
.wZ i{position:absolute;inset:0;background:#ffd21f;transform-origin:0 0}.wZ i:first-child{background:#e3241b;transition:transform .5s .25s}
.wP.p .wZ i{transform-origin:100% 0}
.wE{height:9px;margin-top:4px;background:#0009;border-radius:5px;overflow:hidden;width:78%}.wP.p .wE{margin-left:auto}
.wE i{display:block;height:100%;background:#6fc3ff;transform-origin:0 0}.wP.p .wE i{transform-origin:100% 0}.wE.max i{background:#ff5a1f}
.wR{display:flex;gap:5px;margin-top:5px}.wP.p .wR{justify-content:flex-end}.wR span{width:13px;height:13px;border-radius:50%;border:2px solid #fff;background:#0008}.wR .ma{background:#e3241b}
#wTm{position:absolute;top:8px;left:50%;transform:translateX(-50%);font-weight:900;font-size:36px;line-height:1;text-shadow:0 2px 4px #000}
#wX{position:absolute;top:48px;left:50%;transform:translateX(-50%);width:44px;height:44px;border-radius:9px;background:#000a;border:2px solid #fff;font-size:22px;line-height:1}
#wN{position:absolute;left:0;right:0;top:25%;text-align:center;font-weight:900;font-size:min(84px,19vw);line-height:.9;-webkit-text-stroke:9px #14161c;paint-order:stroke fill;opacity:0}
#wN.on{animation:bum 1.5s both}#wN.z{color:#ffd21f}
#wC{position:absolute;left:14px;top:104px;font-weight:900;font-size:30px;color:#ffd21f;-webkit-text-stroke:6px #14161c;paint-order:stroke fill;opacity:0;transition:opacity .2s}
#wG{position:absolute;right:12px;top:96px;width:84px;height:84px;border-radius:50%;border:3px solid #fff;background:#f4f1e6;transform:scale(0);transition:transform .15s}#wG.on{transform:scale(1)}
.wD{position:absolute;top:104px;max-width:210px;background:#fff;color:#14161c;font-weight:900;font-size:20px;line-height:1.05;padding:7px 11px;border-radius:13px;transform:scale(0);transition:transform .12s}.wD.on{transform:scale(1)}
#wDl{left:12px;border-bottom-left-radius:2px}#wDp{right:12px;background:#ffd21f;border-bottom-right-radius:2px}
#wPad{position:absolute;left:8px;bottom:14px;width:164px;height:164px;border-radius:50%;background:#0008;border:3px solid #fffb;pointer-events:auto;touch-action:none}
#wPad svg{width:100%;height:100%;display:block}#wPad .on{fill:#ffd21f}
.wB{position:absolute;border-radius:50%;border:3px solid #fff;font-weight:900;line-height:.95;touch-action:none;padding:0;text-align:center}
.wB:active{filter:brightness(1.5)}
#wB1{right:96px;bottom:14px;width:82px;height:82px;background:#0b4ea2;font-size:18px}
#wB2{right:8px;bottom:52px;width:82px;height:82px;background:#1f8a3b;font-size:20px}
#wB3{right:78px;bottom:112px;width:82px;height:82px;background:#50525c;font-size:17px}
#wB3.ok{background:#e3241b}#wB3.mega{background:#ff5a1f;box-shadow:0 0 0 5px #ffd21f;animation:puls .4s infinite alternate}
#wS{position:absolute;left:50%;transform:translateX(-50%);bottom:204px;width:min(300px,76%);text-align:center;font-weight:900;font-size:26px;text-shadow:0 2px 4px #000}
#wS .wZ{height:26px;margin-top:5px}#wS i{background:#ffd21f!important;transition:none!important}
#wO{position:absolute;left:0;right:0;bottom:206px;text-align:center;font-size:17px;line-height:1.25;text-shadow:0 2px 4px #000;padding:0 12px}
#wWyb{display:flex;flex-direction:column;padding:14px}
#wWyb h2{margin:0;text-align:center;font-weight:900;font-size:min(54px,13vw);line-height:.9;-webkit-text-stroke:7px #14161c;paint-order:stroke fill}
#wKar{margin-top:auto;background:#0b4ea2;border:2px solid #fff;border-radius:12px;box-shadow:0 0 0 3px #0b4ea2;padding:12px 14px;text-align:center}
#wKar b{font-weight:900;font-size:34px;line-height:1;display:block}#wKar p{margin:5px 0 8px;font-size:18px;font-weight:600;line-height:1.15;min-height:42px}
#wLis{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}#wLis button{height:44px;border-radius:8px;background:#0006;border:2px solid #fff8;font-size:14px;font-weight:800;padding:0 2px;line-height:1}
#wLis .on{background:#ffd21f;color:#14161c;border-color:#fff}#wLis :disabled{opacity:.45}
#wWyb .drugi,#wKon .drugi{margin-top:10px;background:#000a}
#wKon{display:flex;align-items:center;justify-content:center;background:#0b1c36d9;max-width:none;pointer-events:auto;padding:14px}
#wKon>div{width:100%;max-width:400px;text-align:center;padding:16px}#wKon h2{margin:4px 0;font-weight:900;font-size:42px;line-height:.95}#wKon p{font-size:20px;margin:6px 0 12px;font-weight:600}
#wKon img{width:120px;height:120px;border-radius:50%;background:#fff;border:4px solid #fff;margin-top:-76px}
@media(max-height:620px){#wPad{width:136px;height:136px}#wN{top:20%}#wO{bottom:170px}}
`;document.head.append(st);
const mk=h=>{const d=document.createElement('div');d.innerHTML=h;const e=d.firstElementChild;document.body.append(e);e.hidden=true;return e};
const hud=mk(`<div id="wHud"><div class="wP l"><b>Janusz</b><div class="wZ"><i></i><i></i></div><div class="wE"><i></i></div><div class="wR"><span></span><span></span></div></div>
<div class="wP p"><b id="wNP"></b><div class="wZ"><i></i><i></i></div><div class="wE"><i></i></div><div class="wR"><span></span><span></span></div></div>
<div id="wTm">60</div><button id="wX" aria-label="Pauza">II</button><div id="wC"></div><img id="wG" src="r/grazyna.webp" alt=""><div id="wDl" class="wD"></div><div id="wDp" class="wD"></div><div id="wN"></div>
<div id="wS" hidden>Wal w DŁUGIE!<div class="wZ"><i></i></div></div><div id="wO"></div>
<div id="wPad" aria-label="Sterowanie"><svg viewBox="0 0 164 164"><g fill="#fff"><path d="M82 14l20 26H62z"/><path d="M82 150l20-26H62z"/><path d="M14 82l26-20v40z"/><path d="M150 82l-26-20v40z"/></g></svg></div>
<button id="wB1" class="wB">Plaskacz</button><button id="wB2" class="wB">Kop</button><button id="wB3" class="wB">Długie</button></div>`);
const wyb=mk(`<div id="wWyb"><h2>Napierdalanka</h2><div id="wKar"><b id="wKn"></b><p id="wKo"></p><div id="wLis"></div><button id="wGo" class="start">Napierdalamy!<small id="wGs"></small></button></div><button id="wBk" class="drugi" style="pointer-events:auto">Do menu</button></div>`);
const kon=mk(`<div id="wKon"><div class="znak"><img id="wKi" alt=""><h2 id="wKh"></h2><p id="wKp"></p><button id="wKd" class="start"></button><button class="radio drugi">Radio</button><button id="wKm" class="drugi">Do menu</button></div></div>`);
const $=i=>document.getElementById(i),pasy=[...hud.querySelectorAll('.wP')].map(p=>{const z=p.querySelectorAll('.wZ i');return{tyl:z[0],hp:z[1],e:p.querySelector('.wE'),ei:p.querySelector('.wE i'),r:p.querySelectorAll('.wR span')}});

/* ---------- postacie z kawałków ---------- */
const V3=THREE.Vector3,sph=(r,x,y,z,a=1,b=1,c=1)=>new THREE.SphereGeometry(r,16,12).scale(a,b,c).translate(x,y,z),kap=(r,l,y)=>new THREE.CapsuleGeometry(r,l,5,12).translate(0,y,0);
/* głowa wycięta z dużego modelu: zostają trójkąty powyżej szyi */
function zModelu(g,ciecie,cx,cz){const p=g.attributes.position.array,ix=g.index.array,n=[];for(let i=0;i<ix.length;i+=3)if(p[ix[i]*3+1]>ciecie&&p[ix[i+1]*3+1]>ciecie&&p[ix[i+2]*3+1]>ciecie)n.push(ix[i],ix[i+1],ix[i+2]);
 const o=new THREE.BufferGeometry();for(const k of['position','normal','color'])o.setAttribute(k,g.attributes[k].clone());o.setIndex(n);o.translate(-cx,-ciecie,-cz);o.rotateY(PI);return o}
const glJ=zModelu(geo.janusz,-.135,0,-.16),glT=zModelu(geo.tesciowa,-.13,-.07,-.12);
const SK='#e3a383';
function glowaR(o){const s=o.sk||SK,a=[[sph(.25,0,.27,0,.95,1.08,1),s],[sph(.07,0,.25,.26,1,.9,1.1),o.nos||'#d07a62'],[sph(.06,.25,.27,0),s],[sph(.06,-.25,.27,0),s]];
 for(const x of[-.095,.095])a.push([sph(.062,x,.32,.2),'#fff'],[sph(.03,x,.315,.252),'#14161c'],[new THREE.BoxGeometry(.13,.03,.05).rotateZ(x>0?.35:-.35).translate(x,.405,.22),o.wl||'#3a2618']);
 if(o.was)a.push([sph(.1,-.08,.175,.22,1.25,.5,.6),o.wl||'#3a2618'],[sph(.1,.08,.175,.22,1.25,.5,.6),o.wl||'#3a2618']);else a.push([new THREE.BoxGeometry(.14,.03,.05).translate(0,.15,.215),'#8c3a30']);
 if(o.maska)a.push([new THREE.BoxGeometry(.34,.19,.1).translate(0,.17,.2),'#cdeaf3']);
 if(o.czapka==='daszek')a.push([new THREE.CylinderGeometry(.245,.265,.17,18).translate(0,.5,0),o.cz],[new THREE.CylinderGeometry(.2,.2,.03,18,1,false,-PI/2,PI).scale(1,1,1.5).translate(0,.43,.14),o.cz2||'#14161c']);
 if(o.czapka==='sloma')a.push([new THREE.CylinderGeometry(.5,.5,.03,20).translate(0,.46,0),'#dcb74f'],[new THREE.CylinderGeometry(.2,.25,.2,16).translate(0,.56,0),'#e8cc74'],[new THREE.CylinderGeometry(.255,.255,.05,16).translate(0,.49,0),'#b3170f']);
 return scal(a)}
const KL=['hy','hz','tl','tt','gl','La','Lo','Le','Ra','Ro','Re','Lb','Lk','Rb','Rk','rx'];
function zbuduj(o){
 const M=o.mat||skora.clone(),root=new THREE.Group(),in_=new THREE.Group(),hip=new THREE.Group(),tor=new THREE.Group(),gl=new THREE.Group();root.add(in_);in_.add(hip);hip.add(tor);
 const w=o.w||1,add=(p,g)=>{const m=new THREE.Mesh(g,M);p.add(m);return m},sk=o.sk||SK,r=o.r||1;
 add(tor,scal(o.tors(w)));add(hip,scal([[sph(.27*w,0,.02,0,1,.75,.85),o.sp]]));
 gl.position.set(0,.7,.03);const gm=new THREE.Mesh(o.glowa,o.gmat||M);gm.scale.setScalar(o.gs||1);gl.add(gm);if(o.nakladka)gl.add(new THREE.Mesh(scal(o.nakladka),M));tor.add(gl);
 const arm=s=>{const a=new THREE.Group(),b=new THREE.Group();a.rotation.order='XZY';a.position.set(s*.36*w,.52,0);add(a,scal([[sph(.155*r,0,0,0),o.rek||sk],[kap(.12*r,.2,-.17),o.rek||sk]]));b.position.y=-.34;a.add(b);add(b,scal([[kap(.105*r,.18,-.15),o.rek2||sk],[sph(.145*r,0,-.34,.01,1,1,1.05),o.dlon||sk],[sph(.06*r,s*-.1,-.31,.08),o.dlon||sk]]));tor.add(a);return[a,b]};
 const leg=s=>{const a=new THREE.Group(),b=new THREE.Group();a.position.set(s*.16*w,-.04,0);add(a,scal([[kap(.145*w,.24,-.2),o.sp]]));b.position.y=-.4;a.add(b);add(b,scal([[kap(.115*w,.2,-.17),o.sp2||o.sp],...o.but(s)]));hip.add(a);return[a,b]};
 const[La,Le]=arm(1),[Ra,Re]=arm(-1),[Lb,Lk]=leg(1),[Rb,Rk]=leg(-1);root.scale.setScalar(o.skala||1);
 const c={};for(const k of KL)c[k]=0;
 return{root,gl,M,c,skala:o.skala||1,ustaw(t,dt,v=26){const k=1-Math.exp(-v*dt);for(const q of KL)c[q]+=((t[q]||0)-c[q])*k;
  hip.position.set(0,.88+c.hy,c.hz);in_.rotation.x=-c.rx;in_.position.y=Math.abs(Math.sin(c.rx))*.24;tor.rotation.set(c.tl,c.tt,0);gl.rotation.set(c.gl-c.tl*.6,-c.tt*.8,0);
  La.rotation.set(-c.La,0,c.Lo);Ra.rotation.set(-c.Ra,0,-c.Ro);Le.rotation.x=-c.Le;Re.rotation.x=-c.Re;Lb.rotation.x=-c.Lb;Rb.rotation.x=-c.Rb;Lk.rotation.x=c.Lk;Rk.rotation.x=c.Rk}}}
const klapek=(sk,kl)=>()=>[[sph(.12,0,-.38,.07,.9,.55,1.65),sk],[new THREE.BoxGeometry(.24,.05,.46).translate(0,-.445,.07),kl],[new THREE.BoxGeometry(.25,.06,.12).translate(0,-.33,.13),kl]],
 bucior=k=>()=>[[sph(.14,0,-.38,.08,.95,.7,1.6),k],[new THREE.BoxGeometry(.25,.05,.46).translate(0,-.445,.08),'#15161a']];
const torsM=(k,d=[])=>w=>[[sph(.36,0,.42,0,1.08*w,.72,.74),k],[sph(.34,0,.14,.04,.98*w,.72,.86*(w>1?1.12:1)),k],[kap(.11,.1,.66),SK],...d];
const CZ='#e2452c';
const DEF={
 janusz:{n:'Janusz',sk:CZ,r:1.22,w:1.08,sp:'#3f5f95',sp2:'#3f5f95',dlon:CZ,but:klapek('#f4f4ee','#6b4322'),glowa:glJ,gs:1.72,gmat:skora,
  tors:w=>[[sph(.37,0,.42,0,1.1*w,.74,.76),CZ],[sph(.365,0,.36,.005,1.06*w,.78,.76),'#eef0f2'],[sph(.36,0,.13,.06,1.0*w,.74,.98),'#eef0f2'],[kap(.13,.1,.65),CZ],...[-1,1].map(s=>[sph(.2,s*.3,.34,-.02,.8,1.6,1.32),'#5f6b3a']),[sph(.34,0,.34,-.1,1.05*w,1.05,.7),'#5f6b3a'],[new THREE.TorusGeometry(.17,.016,6,18,PI).rotateZ(PI).translate(0,.55,.25),'#ffd21f']]},
 kurier:{n:'Kurier',op:'Nie zastał pana na parkingu, więc wrócił. Rzuca paczkami i ucieka na palcach.',hp:85,sila:.8,v:3.1,sp:'#2f3440',rek:'#e8741a',but:bucior('#e9e9ee'),tors:torsM('#e8741a',[[new THREE.BoxGeometry(.5,.12,.02).translate(0,.44,.265),'#fff']]),glowa:glowaR({czapka:'daszek',cz:'#e8741a'}),poj:'dehael',spec:'paczka',
  gad:['Awizo!','Podpisik!','Szkło? Jakie szkło?'],wej:'Nie zastaliśmy pana!',skala:.98},
 straznik:{n:'Strażnik',op:'Wyszedł zza krzaka. Blokadę przeskocz, bo będziesz ledwo łaził.',hp:100,sila:.9,v:2.4,w:1.1,sp:'#1b2a52',rek:'#27407e',but:bucior('#14161c'),tors:torsM('#27407e',[[new THREE.BoxGeometry(.62,.09,.03).translate(0,.3,.285),'#ffd21f'],[sph(.05,.17,.5,.25),'#ffd21f']]),glowa:glowaR({czapka:'daszek',cz:'#1b2a52',was:1}),poj:'straz',spec:'blokada',
  gad:['Dokumenciki!','Tu nie wolno bić!','Będzie mandat!'],wej:'Dwie minuty minęły!'},
 zdzichu:{n:'Zdzichu',op:'Wolny, ale jak już trafi, to żniwa. Bele słomy przeskakuj albo tnij długimi.',hp:115,sila:1.08,v:1.8,w:1.28,r:1.25,sp:'#3b5fa8',rek:'#c9463a',rek2:SK,but:bucior('#3d6b35'),tors:w=>torsM('#c9463a',[[new THREE.BoxGeometry(.44,.42,.05).translate(0,.16,.345),'#3b5fa8'],...[-1,1].map(s=>[new THREE.BoxGeometry(.08,.5,.05).translate(s*.17,.47,.27),'#3b5fa8'])])(w),glowa:glowaR({czapka:'sloma',was:1,nos:'#d2553f'}),poj:'zdzichu',spec:'bela',
  gad:['Mnie się nie spieszy!','Sąsiad, zejdź z pola!','Po ile pszenica?'],wej:'Gdzie mi z tym na pole?!',skala:1.08},
 busiarz:{n:'Busiarz',op:'Polska-Chiny w dwie godziny. Rzuca oscypkami, a jak spedytor dzwoni, to szarżuje.',hp:102,sila:.94,v:3,w:1.06,sp:'#4a5a78',rek:'#3a3f49',but:bucior('#e9e9ee'),tors:torsM('#3a3f49',[[new THREE.BoxGeometry(.5,.14,.03).translate(0,.3,.285),'#b3171f']]),glowa:glowaR({czapka:'daszek',cz:'#b3171f',was:1,wl:'#6b4a22'}),poj:'busiarz',spec:'oscypek',gad:['Ogarnę, szefie!','Hiszpania na strzała!','Po pięć dla pana!'],wej:'Na wczoraj ma być!'},
 dentysta:{n:'Dentysta',op:'Nie zaboli, mówi. Rzuca zębami i bije precyzyjnie, więc trzymaj gardę.',hp:106,sila:1,v:2.7,sp:'#dfeef2',rek:'#f4f8fa',dlon:'#9fd6e8',but:bucior('#f4f4ee'),tors:torsM('#f4f8fa',[[new THREE.BoxGeometry(.05,.7,.03).translate(0,.3,.285),'#b9cdd6'],[new THREE.BoxGeometry(.16,.1,.03).translate(.17,.45,.27),'#2aa39a']]),glowa:glowaR({czapka:'daszek',cz:'#9fd6e8',cz2:'#9fd6e8',maska:1}),poj:'dentysta',spec:'zab',gad:['Proszę szeroko otworzyć!','Borujemy!','Ósemka do wyrwania!'],wej:'Znieczulimy!'},
 szef:{n:'Szef',op:'Łysy z limuzyny. Ciężka teczka, ciężka ręka i zero premii.',hp:112,sila:.97,v:2.3,w:1.22,r:1.12,sp:'#1b1e2b',rek:'#1b1e2b',but:bucior('#0c0d11'),tors:torsM('#1b1e2b',[[new THREE.BoxGeometry(.2,.5,.04).translate(0,.4,.3),'#fff'],[new THREE.BoxGeometry(.09,.46,.05).translate(0,.37,.31),'#b3171f']]),glowa:glowaR({wl:'#4a3a2a'}),poj:'szef',spec:'teczka',gad:['Znowu spóźniony!','Premii nie będzie!','Nadgodziny gratis!'],wej:'Do gabinetu!',skala:1.04},
 helmut:{n:'Helmut',op:'Ten sam wąs, to samo kombi i też świeci z oczu. Jak się zderzycie, wal w DŁUGIE!',hp:106,sila:.96,v:2.6,w:1.05,r:1.15,sk:'#f0b795',sp:'#7a5a35',sp2:'#f0b795',dlon:'#f0b795',rek2:'#f0b795',rek:'#fff',but:bucior('#5b3a22'),glowa:glJ,gs:1.72,jas:1,tors:w=>torsM('#ffffff',[...[-1,1].map(s=>[new THREE.BoxGeometry(.07,.56,.05).translate(s*.17,.36,.275),'#2f5d3a']),[new THREE.BoxGeometry(.4,.07,.05).translate(0,.42,.285),'#2f5d3a']])(w),
  nakladka:[[new THREE.CylinderGeometry(.2,.26,.2,16).translate(0,.57,-.01),'#2f5d3a'],[new THREE.CylinderGeometry(.38,.38,.03,18).translate(0,.47,-.01),'#2f5d3a'],[new THREE.BoxGeometry(.04,.3,.08).translate(.22,.64,0),'#f4f1e6']],poj:'helmut',spec:'dlugie',gad:['Lichthupe!','Ordnung!','Rechts fahren!'],wej:'Jetzt reicht es!'},
 tesciowa:{n:'Teściowa',op:'Szefowa. Rzuca kotletami, szarżuje i leczy się schabowym. Nie daj jej zjeść.',hp:125,sila:1.02,v:2.5,w:1.2,sk:SK,sp:'#5b3f78',sp2:'#d9a184',rek:'#8f4f9f',but:klapek('#d9a184','#c2468f'),glowa:glT,gs:1.55,gmat:skora,tors:w=>[[sph(.36,0,.42,0,1.08*w,.72,.8),'#8f4f9f'],[sph(.38,0,.1,.03,1.04*w,.95,.92),'#8f4f9f'],[sph(.3,0,.12,.2,.95*w,1.05,.8),'#f4f1e6'],[kap(.12,.1,.65),SK]],poj:'tesciowa',spec:'kotlet',
  gad:['Gówniarzu!','Głodna jestem!','Kość ci zostawię!'],wej:'Na prawy! Gówniarzu!'}};
const KOL=['kurier','straznik','busiarz','zdzichu','dentysta','helmut','szef','tesciowa'],LV={kurier:0,straznik:1,busiarz:1.3,zdzichu:2,dentysta:2.4,helmut:3,szef:3,tesciowa:3.5},OST=KOL.length-1,LUK=['paczka','kotlet','oscypek','zab','teczka'];

/* ---------- pozy i ciosy ---------- */
const P={stoi:{hy:-.07,tl:.14,tt:.38,La:1.05,Lo:.2,Le:1.65,Ra:.75,Ro:.28,Re:1.9,Lb:.38,Lk:.42,Rb:-.28,Rk:.34},
 blok:{hy:-.2,tl:.1,tt:.1,gl:.25,La:1.75,Lo:-.25,Le:2.15,Ra:1.7,Ro:-.25,Re:2.2,Lb:.6,Lk:.8,Rb:-.2,Rk:.6},
 skok:{hy:0,tl:.15,tt:.3,La:1.6,Lo:.5,Le:1.3,Ra:1.3,Ro:.6,Re:1.4,Lb:1.25,Lk:1.6,Rb:.6,Rk:1.5},
 zL:{hy:-.1,tl:0,tt:.9,La:.3,Lo:.2,Le:2.2,Ra:1,Ro:.3,Re:2,Lb:.4,Lk:.45,Rb:-.3,Rk:.4},
 jL:{hy:-.1,hz:.16,tl:.34,tt:-.6,La:1.62,Lo:0,Le:0,Ra:.6,Ro:.3,Re:2.2,Lb:.6,Lk:.5,Rb:-.55,Rk:.15},
 jR:{hy:-.1,hz:.18,tl:.34,tt:.95,La:.7,Lo:.3,Le:2.1,Ra:1.62,Ro:0,Re:0,Lb:.6,Lk:.5,Rb:-.5,Rk:.1},
 zH:{hy:-.42,tl:.55,tt:-.4,La:.8,Le:1.9,Ra:-.3,Ro:.3,Re:1.3,Lb:1,Lk:1.45,Rb:.3,Rk:1.3},
 hak:{hy:.1,hz:.16,tl:-.3,tt:.9,gl:-.3,La:.3,Le:1.4,Ra:2.75,Ro:0,Re:.35,Lb:.2,Lk:.1,Rb:-.35,Rk:.1},
 zK:{hy:0,tl:-.1,tt:.2,La:.9,Lo:.5,Le:1.4,Ra:.5,Ro:.7,Re:1.2,Lb:.1,Lk:.2,Rb:1.4,Rk:2},
 kop:{hy:.03,hz:.1,tl:-.5,tt:.7,La:.5,Lo:.8,Le:.9,Ra:-.2,Ro:.9,Re:.7,Lb:-.1,Lk:.1,Rb:1.72,Rk:0},
 pod:{hy:-.5,hz:.05,tl:.3,tt:.6,La:.2,Lo:.9,Le:.4,Ra:.9,Ro:.8,Re:.5,Lb:1.5,Lk:2.25,Rb:1.38,Rk:0},
 zD:{hy:0,tl:-.5,gl:-.7,La:.9,Lo:.4,Le:.9,Ra:.9,Ro:.4,Re:.9,Lb:.3,Lk:.3,Rb:-.3,Rk:.3},
 dyn:{hy:-.16,hz:.34,tl:.95,gl:.75,La:-.5,Lo:.6,Le:.5,Ra:-.5,Ro:.6,Re:.5,Lb:.8,Lk:.7,Rb:-.6,Rk:.1},
 kopL:{tl:-.2,tt:.5,La:.9,Lo:.9,Le:.6,Ra:.3,Ro:1.1,Re:.5,Lb:1.5,Lk:2.1,Rb:1.35,Rk:.05},
 dl:{hy:-.16,tl:.28,gl:.05,La:-.55,Lo:.75,Le:.75,Ra:-.55,Ro:.75,Re:.75,Lb:.5,Lk:.55,Rb:-.4,Rk:.45},
 rzut:{hy:-.05,hz:.1,tl:.4,tt:.9,La:.3,Lo:.4,Le:1,Ra:1.5,Ro:.1,Re:.2,Lb:.55,Lk:.4,Rb:-.5,Rk:.2},zR:{tl:-.25,tt:-.5,La:.9,Le:1,Ra:2.9,Ro:.2,Re:1.3,Lb:.2,Lk:.2,Rb:-.2,Rk:.3},
 traf:{hy:-.06,hz:-.12,tl:-.5,tt:-.3,gl:-.65,La:.2,Lo:.7,Le:.6,Ra:.1,Ro:.7,Re:.6,Lb:.45,Lk:.35,Rb:-.35,Rk:.5},
 brz:{hy:-.14,hz:-.14,tl:.85,gl:.3,La:.8,Lo:.1,Le:1.6,Ra:.8,Ro:.1,Re:1.6,Lb:.5,Lk:.6,Rb:-.1,Rk:.6},
 lot:{tl:-.35,gl:-.5,La:1.7,Lo:.8,Le:.3,Ra:1.6,Ro:.9,Re:.3,Lb:.9,Lk:.5,Rb:.6,Rk:.6,rx:1.1},
 lezy:{tl:-.05,La:.4,Lo:1.3,Le:.3,Ra:.3,Ro:1.35,Re:.3,Lb:.25,Lk:.3,Rb:.05,Rk:.1,rx:1.52},
 dumny:{hy:0,tl:-.15,gl:-.25,La:2.85,Lo:.35,Le:.4,Ra:2.85,Ro:.35,Re:.4,Lb:.1,Lk:.1,Rb:-.1,Rk:.1},je:{hy:-.05,tl:.1,gl:-.1,La:1.5,Lo:-.3,Le:2.2,Ra:1.5,Ro:-.3,Re:2.2,Lb:.2,Lk:.2,Rb:-.2,Rk:.2}};
const C={ // a = okno trafienia, z = zasięg, k = klatki pozy
 j1:{d:.25,a:[.07,.14],z:1.25,dm:4,s:.26,kb:1.3,k:[[0,'zL'],[.05,'jL'],[.17,'stoi']],w:['PLASK!'],g:1},
 j2:{d:.27,a:[.07,.14],z:1.3,dm:5,s:.28,kb:1.5,k:[[0,'jR'],[.18,'stoi']],w:['PLASK!','KLASK!'],g:1},
 hak:{d:.52,a:[.14,.25],z:1.25,dm:9,s:.5,kb:1.8,up:7.6,k:[[0,'zH'],[.12,'hak'],[.36,'stoi']],w:['JEB!','ŁUP!']},
 kop:{d:.45,a:[.15,.25],z:1.6,dm:9,s:.34,kb:5,k:[[0,'zK'],[.12,'kop'],[.3,'stoi']],w:['ŁUP!','BUCH!']},
 pod:{d:.5,a:[.14,.26],z:1.55,dm:7,s:.3,kb:1,nis:1,k:[[0,'zH'],[.1,'pod'],[.34,'stoi']],w:['CIACH!']},
 dyn:{d:.46,a:[.17,.26],z:1.1,dm:11,s:.55,kb:3,prz:1,sz:3.2,k:[[0,'zD'],[.14,'dyn'],[.32,'stoi']],w:['Z DYŃKI!']},
 kopL:{d:9,a:[.05,9],z:1.35,dm:8,s:.34,kb:3,pow:1,k:[[0,'kopL']],w:['BUCH!']},
 szar:{d:.95,a:[.3,.8],z:1.05,dm:11,s:.5,kb:6,up:5,sz:8.5,k:[[0,'zD'],[.28,'dyn'],[.82,'stoi']],w:['ŁUBUDU!']}};

/* ---------- arena ---------- */
const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(42,1,.1,200);sc.environment=E.sc.environment;sc.environmentIntensity=.5;
const hemi=new THREE.HemisphereLight('#b9c4ff','#5a4a5a',1.7),sun=new THREE.DirectionalLight('#ffd9a8',2.5);sun.position.set(-3,6,6);sc.add(hemi,sun);
const nieT=cvs(1024,512,()=>{}),nie=new THREE.Mesh(new THREE.PlaneGeometry(120,60),new THREE.MeshBasicMaterial({map:nieT,depthWrite:false}));nie.material.defines={PROSTO:1};nie.position.set(0,17,-34);sc.add(nie);
const TLO={kurier:['#2b2a6e','#e0668a','#ffb36b'],straznik:['#123a7a','#4a9bd8','#cfe9f5'],zdzichu:['#3c7fc4','#f0c56a','#ffe7a8'],busiarz:['#1f3a5a','#d88a4a','#ffd9a0'],dentysta:['#0f4a52','#4fb0a8','#d9f2ee'],szef:['#14161f','#4a4250','#c98a5a'],helmut:['#0a0d2a','#27336e','#5a5fa0'],tesciowa:['#1c0b2e','#8a1f4f','#ff6a3a']};
function tlo(k){const x=nieT.cv.getContext('2d'),[a,b,c]=TLO[k],g=x.createLinearGradient(0,0,0,400);g.addColorStop(0,a);g.addColorStop(.65,b);g.addColorStop(1,c);x.fillStyle=g;x.fillRect(0,0,1024,512);
 for(let i=0,p=0;p<1024;i++){const w=rnd(70,130),h=rnd(90,210);x.fillStyle=i%2?'#3a3350':'#453b5e';x.fillRect(p,400-h,w,h+120);for(let yy=400-h+12;yy<392;yy+=20)for(let xx=p+9;xx<p+w-14;xx+=19){x.fillStyle=R()<.42?'#ffd98a':'#2a2540';x.fillRect(xx,yy,10,11)}p+=w+rnd(4,26)}nieT.needsUpdate=true}
const zieT=cvs(1024,512,(x,w,h)=>{x.fillStyle='#555b70';x.fillRect(0,0,w,h);for(let i=0;i<9000;i++){x.fillStyle=R()<.5?'#ffffff12':'#0000001e';x.fillRect(R()*w,R()*h,2,2)}x.fillStyle='#e9e9e2';for(let i=0;i<9;i++)x.fillRect(i*124+12,0,7,210);x.fillRect(0,206,w,7);x.fillStyle='#0002';x.beginPath();x.ellipse(620,330,120,40,0,0,7);x.fill()});
const zie=new THREE.Mesh(new THREE.PlaneGeometry(26,13,1,1).rotateX(-PI/2),new THREE.MeshLambertMaterial({map:zieT}));zie.position.set(0,0,-1.6);sc.add(zie);
const bli=new THREE.Mesh(new THREE.PlaneGeometry(60,26).rotateX(-PI/2),new THREE.MeshLambertMaterial({color:'#555b70'}));bli.position.set(0,-.015,8);sc.add(bli);
const dal=new THREE.Mesh(new THREE.PlaneGeometry(90,30).rotateX(-PI/2),new THREE.MeshLambertMaterial({color:'#4c5265'}));dal.position.set(0,-.03,-14);sc.add(dal);
const autoJ=new THREE.Mesh(geo.paseratti,E.lak);autoJ.position.set(-4.3,0,-3.7);autoJ.rotation.y=-2.15;sc.add(autoJ);
const pojazd={};let pojA=null;
const plot=new THREE.Mesh(scal([...Array(15)].flatMap((_,i)=>[[box(.09,1.1,.09,-10+i*1.45,.55,-5.6),'#9aa0aa']]).concat([[box(21,.09,.05,0,1.05,-5.6),'#c3c7cf'],[box(21,.09,.05,0,.6,-5.6),'#c3c7cf']])),mat);sc.add(plot);
const znk=new THREE.Mesh(new THREE.PlaneGeometry(4.6,2.3),new THREE.MeshBasicMaterial({map:tab('#0b4ea2','#fff','PARKING','strzeżony przez Janusza')}));znk.position.set(0,3.9,-7.6);sc.add(znk,new THREE.Mesh(scal([[box(.14,3,.14,-1.8,1.5,-7.7),'#8d929c'],[box(.14,3,.14,1.8,1.5,-7.7),'#8d929c']]),mat));
/* kibice */
const tlum=[['#c9463a','#14161c'],['#3b8f6a','#ffd21f'],['#4a63b8','#e9e9ee']].map(([a,b],q)=>{const i=new THREE.InstancedMesh(ludz(a,b,q===1),mat,9);i.frustumCulled=false;sc.add(i);i.p=Array.from({length:9},(_,k)=>[-9.5+(k*3+q)*.74+rnd(-.15,.15),-6.5-(k+q)%2*.8,R()*6]);return i});
const glowT=cvs(64,64,x=>{const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'#fff');g.addColorStop(.3,'#ffffff88');g.addColorStop(1,'#fff0');x.fillStyle=g;x.fillRect(0,0,64,64)}),addM=(m,c,o=1)=>new THREE.MeshBasicMaterial({map:m,color:c,transparent:true,opacity:o,blending:THREE.AdditiveBlending,depthWrite:false,fog:false});
const lam=[];for(const[x,y,z]of[[-3.05,.68,-1.75],[-4.25,.68,-1.2]]){const m=new THREE.Mesh(new THREE.PlaneGeometry(2.6,2.6),addM(glowT,'#fff2c4',.8));m.position.set(x,y,z);sc.add(m);lam.push(m)}
const cieM=new THREE.MeshBasicMaterial({map:glowT,color:'#000',transparent:true,opacity:.6,depthWrite:false}),cie=[0,1].map(()=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(1.9,1.1).rotateX(-PI/2),cieM);m.position.y=.02;sc.add(m);return m});
/* promienie */
const proT=cvs(8,64,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#fff0');g.addColorStop(.3,'#ffffff55');g.addColorStop(.5,'#fff');g.addColorStop(.7,'#ffffff55');g.addColorStop(1,'#fff0');x.fillStyle=g;x.fillRect(0,0,w,h)});
const pro=[0,1].map(()=>{const g=new THREE.Group();g.a=new THREE.Mesh(new THREE.PlaneGeometry(1,1).translate(.5,0,0),addM(proT,'#ffb02e'));g.b=new THREE.Mesh(new THREE.PlaneGeometry(1,.45).translate(.5,0,.02),addM(proT,'#fff'));g.k=new THREE.Mesh(new THREE.PlaneGeometry(1,1),addM(glowT,'#fff3c0'));g.o=[0,1].map(()=>new THREE.Mesh(new THREE.PlaneGeometry(1,1),addM(glowT,'#ffe08a')));g.add(g.a,g.b,g.k);for(const m of[g.a,g.b,g.k,...g.o])m.renderOrder=8;sc.add(g,...g.o);return g});
/* iskry, gwiazdki, napisy */
const NI=150,isk=new THREE.InstancedMesh(new THREE.PlaneGeometry(1,1),addM(glowT,'#fff'),NI);isk.frustumCulled=false;isk.renderOrder=9;sc.add(isk);let pt=[];
const iskry=(x,y,n,c,v=5)=>{for(let i=0;i<n;i++)if(pt.length<NI)pt.push({x,y,z:.35,vx:rnd(-v,v),vy:rnd(-v*.3,v),l:rnd(.25,.55),s:rnd(.12,.34),c})};
const slT={};for(const t of['PLASK!','KLASK!','JEB!','ŁUP!','BUCH!','CIACH!','Z DYŃKI!','ŁUBUDU!','GARDA'])slT[t]=cvs(384,160,(x,w,h)=>{let s=120;do x.font=`900 ${s-=4}px ${F}`;while(x.measureText(t).width>w-50);x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.lineWidth=24;x.strokeStyle='#14161c';x.strokeText(t,w/2,h/2);x.fillStyle=t==='GARDA'?'#9fd0ff':'#ffd21f';x.fillText(t,w/2,h/2)});
const slo=[0,1,2,3].map(()=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(1.5,.63),new THREE.MeshBasicMaterial({transparent:true,depthTest:false}));m.renderOrder=12;m.visible=false;m.t=0;sc.add(m);return m});let sli=0;
function slowo(t,x,y){const m=slo[sli++%4];m.material.map=slT[t];m.material.needsUpdate=true;m.position.set(x+rnd(-.2,.2),y+.35,.8);m.rotation.z=rnd(-.25,.25);m.t=.5;m.visible=true}
const gwi=[...Array(4)].map(()=>{const m=new THREE.Mesh(scal([[new THREE.OctahedronGeometry(.07),'#ffd21f']]),mat);m.visible=false;sc.add(m);return m});
const pocM=[...Array(4)].map(()=>{const m=new THREE.Mesh(E.PG.kotlet[0],E.matF);m.visible=false;sc.add(m);return m});

/* ---------- stan walki ---------- */
const S={faza:'',t:0,r:1,czas:60,stop:0,wol:1,tr:0,poc:[],auto:false,pauza:false,kl:null};let J,X,riv='kurier',wybI=0,cz=0,rig={};
const we={x:0,y:0,b:{}};
function rigF(k){if(!rig[k]){const o={...DEF[k]};if(o.jas){o.gmat=skora.clone();o.gmat.color.set('#ffd9bb').multiplyScalar(1.25)}rig[k]=zbuduj(o);rig[k].root.visible=false;sc.add(rig[k].root)}return rig[k]}
const nowyF=(k,x,d,ai)=>{const o=DEF[k],ng=save.bij.ng;const hp=ai?o.hp*(1+ng*.18+(save.tr||0)*.2):100+save.up.blacha*12+(save.tn.pas===2?8:0)+(save.tn.rury===2?8:0);return{k,o,rg:rigF(k),x,y:0,vx:0,vy:0,dir:d,hp,hpm:hp,en:30,st:'stoi',t:0,mv:null,ud:0,wg:0,blo:0,inv:0,wol:0,bufor:null,bt:0,ai,sila:ai?o.sila*(1+ng*.08+(save.tr||0)*.1):1+save.up.zar*.035+(save.tn.plomien===2?.06:0),v:ai?o.v:2.9,kom:0,spc:3,my:.6,cel:null,seria:0,jadl:0,rece:0}};
const mozna=f=>f.st==='stoi'||f.st==='idzie'||f.st==='blok';
function stan(f,s){f.st=s;f.t=0;f.mv=null;f.ud=0}
/* f.nuda rośnie, gdy ktoś klepie w kółko to samo: cios słabnie, a rywal uczy się go czytać */
function cios(f,n){const m=C[n];if(n!=='j2'&&n!=='hak'){f.nuda=f.ost===n?Math.min(6,(f.nuda||0)+1):Math.max(0,(f.nuda||0)-2);f.ost=n}stan(f,'atak');f.mv=n;f.seria=n==='j1'?1:n==='j2'?2:0;szum(.12,900,.16,{f2:2400,q:2});if(m.sz)f.vx=f.dir*m.sz}
const przec=f=>f===J?X:J;
function gada(f,t){const d=$(f===J?'wDl':'wDp');d.textContent=t;d.className='wD on';clearTimeout(d.h);d.h=setTimeout(()=>d.className='wD',1500)}
let nT;function napis(t,z){const n=$('wN');n.textContent=t;n.className='';void n.offsetWidth;n.className='on'+(z?' z':'')}
const trzes=v=>{S.tr=Math.max(S.tr,matchMedia('(prefers-reduced-motion:reduce)').matches?0:v)};
const plask=m=>{szum(.09,m>7?700:1700,.95,{q:.8,f2:300});ton(m>7?95:170,.16,{f2:45,v:m>7?.55:.3,t:'sine'})};
function oberwij(a,o,m,src){
 if(o.inv>0||o.hp<=0||S.faza!=='walka')return false;const d=a.dir,gar=o.st==='blok'&&!m.prz&&o.y<=0,hx=o.x-d*.2,hy=o.y+(m.nis?.35:m.up?1.55:1.35);
 if(gar){o.hp=Math.max(1,o.hp-m.dm*a.sila*.12);o.vx=d*(m.kb*.45+.6);if(a.st==='atak'&&!m.g)a.t-=.24;o.kontra=1;o.en=Math.min(100,o.en+4);a.vx=-d*1.6;slowo('GARDA',hx,hy);ton(260,.1,{f2:120,v:.25,t:'triangle'});S.stop=.04;return true}
 if(o.st!=='trafiony'&&o.st!=='lot')a.kom=0;a.kom++;const mn=Math.max(.35,1-(a.kom-1)*.13)*Math.max(.45,1-(a.nuda||0)*.11),dm=m.dm*a.sila*mn;o.hp-=dm;a.en=Math.min(100,a.en+m.dm*1.15);o.en=Math.min(100,o.en+m.dm*.75);
 iskry(hx,hy,m.dm>7?16:8,m.dm>7?[1,.6,.15]:[1,.95,.7],m.dm>7?6:4);if(m.w)slowo(pick(m.w),hx,hy);plask(m.dm);S.stop=m.dm>7?.1:.05;trzes(m.dm>7?.28:.1);
 if(o.ai&&a.nuda>2&&o.hp>0&&o.st==='atak'&&!m.up)return true; // znudzony rywal przyjmuje na klatę i bije dalej
 const wpow=o.y>.05;if(m.up||wpow||m.nis||o.hp<=0){stan(o,'lot');o.vy=m.up?m.up*(a.kom>4?.6:1):o.hp<=0?6:m.nis?2.6:3.6;o.vx=d*(o.hp<=0?4.5:m.up?1.1:m.kb*.6)}
 else{stan(o,'trafiony');o.stun=m.s;o.vx=d*m.kb;o.brz=m.dm>7&&!m.prz}
 if(a.kom>1&&a===J){const c=$('wC');c.textContent=a.kom+' ciosy!'.replace('ciosy',a.kom>4?'ciosów':'ciosy');c.style.opacity=1;clearTimeout(c.h);c.h=setTimeout(()=>c.style.opacity=0,900)}
 if(o===J&&R()<.22)mow(pick(['okurwa','jap']),3);else if(a===J&&m.dm>8&&R()<.3)mow(pick(['pomagam','nikt','masz']),2);
 if(o.hp<=0){o.hp=0;ko(a)}return true}
function ko(w){S.faza='ko';S.t=0;S.zw=w;S.wol=.25;S.stop=.12;S.poc=[];S.kl=null;trzes(.6);Z.bum();napis('K.O.!',1)}
function dlugie(f){const mega=f.en>=99;if(f.en<35)return;stan(f,'dlugie');f.mega=mega;f.en=mega?0:f.en-35;f.pal=0;if(f===J){mow(mega?'gleboka':'masz',5);if(mega)napis('MEGA DŁUGIE!',1)}else if(f.k==='helmut'){mow('h_verb',4)}Z.nitro()}
function rzuc(f,k){S.poc.push({f,k,x:f.x+f.dir*.6,y:k==='blokada'||k==='bela'?.45:1.5,vx:f.dir*(k==='bela'?4.6:k==='blokada'?5.4:k==='kotlet'?6.6:5.2),vy:k==='kotlet'?1.2:LUK.includes(k)?2.6:0,t:0})}

/* ---------- komputer ---------- */
function mysl(f,o,dt){ // ustawia f.cel: {x:-1..1 względem kierunku, blok}, odpala ciosy
 const lv=(f.ai?LV[f.k]:2)+Math.min(3,save.bij.ng)*.8;f.spc-=dt;f.my-=dt;const d=Math.abs(o.x-f.x);f.cel=f.cel||{x:0};
 /* reakcja na atak i pociski */
 if(f.re===undefined||o.mv!==f.wid){f.wid=o.mv;f.re=o.mv&&R()<.2+lv*.06+(o.nuda||0)*(.07+lv*.02)}
 if(f.kontra&&mozna(f)){f.kontra=0;if(d<1.5&&R()<.45+lv*.1){f.cel={x:0};cios(f,R()<.6?'j1':'kop');f.my=.05;return}}
 const poc=S.poc.find(p=>p.f!==f&&Math.abs(p.x-f.x)<1.7&&(p.x-f.x)*p.vx<0);
 if(o.st==='atak'&&o.mv==='dyn'&&f.re&&d<1.9&&mozna(f)&&o.t<.16){f.re=0;if(R()<.5){cios(f,'j1');return}f.cel={x:-1};f.my=.3;f.kontra=1;return}
 if((o.st==='atak'&&d<2&&f.re&&o.mv!=='dyn')||poc&&R()<.5){if(poc&&R()<.35&&mozna(f)){skok(f,0);return}f.cel={x:0,b:.28}}
 if(o.st==='dlugie'&&o.t<.1&&mozna(f)){if(f.o.spec==='dlugie'&&f.en>=35&&R()<.75){dlugie(f);return}if(R()<.25+lv*.06){skok(f,1);return}f.cel={x:0,b:R()<.5?.9:0}}
 if(f.cel.b>0){f.cel.b-=dt;return}
 if(f.my>0)return;f.my=rnd(.16,.5)*(1.25-lv*.09);
 if(f.st==='atak'&&f.seria&&R()<.35+lv*.1){f.bufor=f.seria===1?'j2':R()<.6?'hak':'kop';f.bt=.2;return}
 if(!mozna(f))return;
 if(d>1.9){
  if(f.ai&&f.spc<=0&&R()<.6){f.spc=rnd(3.2,5.2)-lv*.15;const s=f.o.spec;
   if(s==='dlugie'||f.en>99&&f.k==='helmut'){f.en=Math.max(f.en,36);dlugie(f);return}
   if(s==='kotlet'&&f.hp<f.hpm*.55&&f.jadl<(save.bij.ng?2:1)&&R()<.6){stan(f,'je');gada(f,'Jeszcze schabowy!');return}
   if(LUK.includes(s)&&R()<.28){cios(f,'szar');if(f.k==='tesciowa')mow('t_prawy',3);else gada(f,f.k==='kurier'?'Uwaga, kurier!':pick(f.o.gad));return}
   stan(f,'rzut');f.rz=s;if(R()<.5)gada(f,pick(f.o.gad));return}
  if(!f.ai&&f.en>=35&&R()<.3){dlugie(f);return}
  f.cel={x:R()<.82?1:-.6};if(R()<.1)skok(f,1)}
 else if(d>1.25){const q=R();if(q<.32)cios(f,'kop');else if(q<.42)cios(f,'pod');else f.cel={x:q<.85?1:-1}}
 else{const q=R();if(o.st==='blok'&&q<.5)cios(f,'dyn');else if(q<.45)cios(f,'j1');else if(q<.58)cios(f,'pod');else if(q<.68)cios(f,'dyn');else if(q<.76)cios(f,'kop');else if(q<.9)f.cel={x:-1};else f.cel={x:0,b:.35}}}
function skok(f,x){if(!mozna(f))return;stan(f,'skok');f.vy=7.4;f.vx=f.dir*x*3.2;szum(.15,500,.25,{f2:1200})}
function gracz(f,dt){const d=f.dir;f.cel={x:we.x*d,b:we.y>0?1:0};f.bt-=dt;if(we.y<0&&!we.up){skok(f,we.x*d)}we.up=we.y<0;
 if(f.bt>0&&f.bufor){const b=f.bufor;if(f.st==='atak'&&f.seria&&f.t>C[f.mv].a[1]){if(b==='P'){const n=f.seria===1?'j2':'hak';f.bufor=null;cios(f,n)}else if(b==='K'){f.bufor=null;cios(f,we.y>0?'pod':'kop')}}
  else if(mozna(f)){f.bufor=null;if(b==='P')cios(f,we.x*d>0&&Math.abs(X.x-f.x)<1.7?'dyn':'j1');else if(b==='K')cios(f,we.y>0?'pod':'kop');else if(f.en>=35)dlugie(f);else ton(180,.12,{v:.12})}
  else if(f.st==='skok'&&b!=='D'){f.bufor=null;stan(f,'atak');f.mv='kopL'}}}
function guzik(k){if(S.kl){if(k==='D'){S.kl.p+=.05;ton(rnd(500,900),.05,{v:.1});iskry(S.kl.x,1.7,3,[1,.9,.5])}return}J.bufor=k;J.bt=.2}

/* ---------- krok walki ---------- */
function fiz(f,o,dt){
 f.t+=dt;f.inv=Math.max(0,f.inv-dt);f.blo=Math.max(0,f.blo-dt);const c=f.cel||{x:0},w=S.faza==='walka';
 if(w&&mozna(f)){if(f.ai&&f.bufor){f.bufor=null}if(Math.abs(o.x-f.x)>.15)f.dir=o.x>f.x?1:-1;
  if(c.b>0){if(f.st!=='blok')stan(f,'blok');f.vx*=Math.exp(-12*dt)}
  else{const v=c.x*f.v*(c.x<0?.75:1)*(f.blo>0?.35:1);f.vx=lerp(f.vx,v*f.dir,1-Math.exp(-16*dt));if(Math.abs(c.x)>.1){if(f.st!=='idzie')stan(f,'idzie')}else if(f.st!=='stoi')stan(f,'stoi')}}
 else if(f.st==='atak'){const m=C[f.mv];if(!m.pow&&f.mv!=='szar')f.vx*=Math.exp(-7*dt);if(f.mv==='szar')f.vx=f.t>.28&&f.t<.8?f.dir*m.sz:0;
  if(f.ai&&f.bufor&&f.t>m.a[1]&&f.seria){const b=f.bufor;f.bufor=null;cios(f,b);return}
  const dx=(o.x-f.x)*f.dir;if(!f.ud&&f.t>=m.a[0]&&f.t<=m.a[1]&&dx>-.3&&dx<m.z+.2&&(m.nis?o.y<.4:Math.abs(o.y-f.y)<1.35)&&o.st!=='lezy')f.ud=oberwij(f,o,m)?1:0;
  if(f.t>=m.d)stan(f,'stoi')}
 else if(f.st==='dlugie'){f.vx*=Math.exp(-10*dt);const a=f.t>.36&&f.t<(f.mega?1.35:1.0);f.pali=a;
  if(a&&!S.kl){if(!f.pal){f.pal=1;f.tik=0;Z.blask();trzes(.3)}S.poc=S.poc.filter(p=>p.f===f||(iskry(p.x,p.y,10,[1,.7,.2]),false));
   if(o.st==='dlugie'){o.pal=1;o.pali=true; // drugi dopiero ładuje? i tak się siłują
   S.kl={p:.5,t:0,x:0};$('wS').hidden=false;napis('Siłowanie!',1)}
   else if((f.tik-=dt)<=0&&(o.x-f.x)*f.dir>0){f.tik=.16;if(o.y<.95)oberwij(f,o,{dm:f.mega?6.2:4.2,s:.3,kb:f.mega?3.4:2.2,up:f.mega&&f.t>1.1?6.5:0})}}
  if(f.t>(f.mega?1.6:1.25)&&!S.kl){f.pali=false;stan(f,'stoi')}}
 else if(f.st==='rzut'){f.vx=0;if(f.t>.3&&!f.ud){f.ud=1;rzuc(f,f.rz);if(f.rz==='kotlet'&&save.bij.ng)setTimeout(()=>S.faza==='walka'&&rzuc(f,'kotlet'),260);szum(.2,700,.3,{f2:2000})}if(f.t>.55)stan(f,'stoi')}
 else if(f.st==='je'){f.vx=0;if(f.t>1.3){f.hp=Math.min(f.hpm,f.hp+f.hpm*.14);f.jadl++;Z.plus();gada(f,'Mniam!');stan(f,'stoi')}}
 else if(f.st==='trafiony'){f.vx*=Math.exp(-5*dt);if(f.t>f.stun)stan(f,'stoi')}
 else if(f.st==='lezy'){f.vx*=Math.exp(-6*dt);if(f.hp>0&&f.t>.55){stan(f,'stoi');f.inv=.5}}
 if(f.y>0||f.vy>0){f.y+=f.vy*dt;f.vy-=(f.st==='lot'?17:21)*dt;if(f.y<=0){f.y=0;f.vy=0;if(f.st==='lot'){stan(f,'lezy');Z.bum();trzes(.15);iskry(f.x,.1,8,[.6,.6,.7],3)}else if(f.st==='skok'||f.mv==='kopL')stan(f,'stoi')}}
 else if(f.st==='lot')stan(f,'lezy');
 if(f.st==='dumny'||!w&&mozna(f))f.vx*=Math.exp(-9*dt);
 f.x=cl(f.x+f.vx*dt,-4.1,4.1)}
function tick(dt){
 if(S.pauza)return;cz+=dt;if(S.stop>0){S.stop-=dt;return}dt*=S.wol;S.t+=dt;
 if(S.faza==='wybor')return;
 if(S.faza==='wstep'){if(S.t>1.1&&!S.g){S.g=1;$('wG').className='on';mow('g_robota',6);napis('Do roboty!',1)}if(S.t>2){S.faza='walka';S.t=0;$('wG').className=''}}
 if(S.faza==='walka'){S.czas-=dt;if(!S.auto)gracz(J,dt);else mysl(J,X,dt);if(!S.manekin)mysl(X,J,dt); /* manekin = rywal stoi, do testów */
  if(S.czas<=0){S.czas=0;const w=J.hp/J.hpm>=X.hp/X.hpm?J:X;S.faza='ko';S.t=0;S.zw=w;napis('Koniec czasu!')}}
 if(S.kl){const k=S.kl;k.t+=dt;k.p-=dt*(.2+LV[X.k]*.03+save.bij.ng*.05);if(S.auto&&R()<dt*6)k.p+=.05;J.t=X.t=.7;trzes(.12);if(k.p>=1||k.p<=0||k.t>5){const w=k.p>=.5?J:X,o=przec(w);S.kl=null;$('wS').hidden=true;w.pali=o.pali=false;stan(w,'stoi');stan(o,'stoi');S.stop=.1;Z.bum();oberwij(w,o,{dm:19,s:.6,kb:7,up:6.5,w:['ŁUBUDU!']})}}
 fiz(J,X,dt);fiz(X,J,dt);
 /* nie włażą w siebie i nie rozłażą się za bardzo */
 const d=X.x-J.x,a=Math.abs(d),s=Math.sign(d)||1;if(a<.82&&J.y<1&&X.y<1&&J.st!=='lezy'&&X.st!=='lezy'){const q=(.82-a)/2;J.x=cl(J.x-s*q,-4.1,4.1);X.x=cl(X.x+s*q,-4.1,4.1)}if(a>3.7){const q=(a-3.7)/2;J.x+=s*q;X.x-=s*q}
 for(let i=S.poc.length;i--;){const p=S.poc[i],o=przec(p.f);p.t+=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;if(LUK.includes(p.k))p.vy-=(p.k==='kotlet'?3.4:5.5)*dt;
  if(Math.abs(p.x-o.x)<.55&&p.y>o.y-.1&&p.y-.3<o.y+1.9&&!(!LUK.includes(p.k)&&o.y>.75)){S.poc.splice(i,1);const t=oberwij({...p.f,dir:Math.sign(p.vx),kom:0,en:0},o,{dm:p.k==='bela'?10:p.k==='blokada'?5:6,s:.35,kb:p.k==='bela'?4:2,w:['ŁUP!']});if(t&&p.k==='blokada'&&o.st!=='blok'){o.blo=3;if(o===J){gada(X,'Blokadka!')}}continue}
  if(Math.abs(p.x)>6||p.y<-.2)S.poc.splice(i,1)}
 if(S.faza==='ko'){if(S.t>.35)S.wol=1;if(S.t>.9&&!S.dum&&S.zw){S.dum=1;if(mozna(S.zw)||S.zw.st==='atak')stan(S.zw,'dumny');const w=S.zw===J;S.zw.rece++;rundy();if(w)mow(pick(['nikt','przyklad']),4);else gada(X,pick(X.o.gad))}
  if(S.t>2.9){if(S.zw.rece>=2)koniec(S.zw===J);else runda(S.r+1)}}}
function rundy(){[J,X].forEach((f,i)=>pasy[i].r.forEach((e,k)=>e.className=k<f.rece?'ma':''))}
function runda(n){const a=J?.rece||0,b=X?.rece||0,ea=n>1?J.en:30,eb=n>1?X.en:30;J=nowyF('janusz',-1.5,1,false);X=nowyF(riv,1.5,-1,true);J.rece=n>1?a:0;X.rece=n>1?b:0;J.en=ea;X.en=eb;Object.assign(S,{faza:'wstep',t:n>1?.3:0,r:n,czas:60,wol:1,stop:0,poc:[],kl:null,dum:0,g:0,zw:null});$('wS').hidden=true;rundy();napis(a+b===2&&n>1?'Ostatnia!':'Runda '+n);pt=[]}
function start(k){riv=k;S.pauza=false;G.st='walka';ustawRywala(k);document.getElementById('menu').hidden=wyb.hidden=kon.hidden=true;hud.hidden=false;$('wNP').textContent=DEF[k].n+(save.bij.ng?' '+'★'.repeat(Math.min(3,save.bij.ng)):'');$('wKon').hidden=true;
 runda(1);gada(X,DEF[k].wej);if(k==='helmut')setTimeout(()=>mow('helmut',5),300);if(k==='tesciowa')setTimeout(()=>mow('mamusia',5),300);
 $('wO').innerHTML=save.bij.wyg<2?'<b>Strzałka w dół:</b> garda. <b>W górę:</b> skok.<br><b>Przód + Plaskacz:</b> z dyńki, przebija gardę.<br><b>Dół + Kop:</b> podcinka. <b>3x Plaskacz:</b> hak.':'';$('wO').hidden=false;clearTimeout(S.oh);S.oh=setTimeout(()=>$('wO').hidden=true,9000);muz()}
function koniec(w){S.faza='koniec';G.st='walkaK';hud.hidden=true;const i=KOL.indexOf(riv),b=save.bij,mn=(1+.5*b.ng)*(1+(save.tr||0)*.5)*(1+(save.tn.spojler===2?.15:0)+(save.tn.kolpaki===2?.15:0)+(save.tn.lampki===2?.1:0));let pierw=false,kasa;
 if(w){pierw=i>=b.pok;kasa=Math.round((180+i*65)*(pierw?2:1)*mn);b.wyg++;if(pierw)b.pok=i+1}else kasa=40+i*10;
 const cale=w&&riv==='tesciowa'&&pierw;if(cale){b.ng++;b.pok=0}save.kasa+=kasa;zapisz();
 kon.hidden=false;$('wKi').src=w?'r/dumny.webp':riv==='tesciowa'?'r/tesciowa.webp':'r/grazyna.webp';$('wKh').textContent=cale?'Mistrz parkingu!':w?DEF[riv].n+' na prawym':'Skasowany';
 $('wKp').textContent=(w?`${J.hp>=J.hpm?'Nawet Cię nie drasnął. ':''}Wpada ${kasa} zł.`:`${DEF[riv].n} okazał się lepszy. Na otarcie łez ${kasa} zł.`).replace('Teściowa okazał się lepszy','Teściowa okazała się lepsza')+(cale?' Wszyscy wracają mocniejsi, ale płacą więcej.':'')+` W kieszeni: ${save.kasa} zł.`;
 const nast=w&&!cale&&i<OST;$('wKd').textContent=nast?`Teraz ${DEF[KOL[i+1]].n}`:cale?'Od nowa, mocniej':'Jeszcze raz, kurwa';$('wKd').onclick=()=>{if(nast){wybI=i+1;wejdz()}else if(cale){wybI=0;wejdz()}else start(riv)};mow(w?'dom':'jap',6);muz()}

/* ---------- wybór rywala ---------- */
function ustawRywala(k){for(const q in rig)rig[q].root.visible=false;rigF('janusz').root.visible=true;rigF(k).root.visible=true;tlo(k);if(pojA)pojA.visible=false;const b=DEF[k].poj;
 if(!pojazd[b]){const g=pojazd[b]=BM[b].clone();g.traverse(m=>{if(m.name==='kierowca')m.visible=false}); // kierowca właśnie się bije
  g.visible=true;const s=BM[b].sk*(b==='zdzichu'?.72:.9);g.scale.setScalar(s);g.position.set(b==='zdzichu'?4.9:4.2,0,b==='zdzichu'?-4.3:-3.6);g.rotation.y=-.75;sc.add(g)}pojA=pojazd[b];pojA.visible=true}
function wejdz(n){if(n)wybI=save.bij.pok;G.st='walkaW';S.faza='wybor';S.pauza=false;hud.hidden=kon.hidden=true;document.getElementById('menu').hidden=true;wyb.hidden=false;const b=save.bij;wybI=cl(wybI,0,Math.min(OST,b.pok));riv=KOL[wybI];ustawRywala(riv);J=nowyF('janusz',-.95,1,false);X=nowyF(riv,.95,-1,true);S.wol=1;S.kl=null;S.poc=[];
 $('wKn').textContent=DEF[riv].n;$('wKo').textContent=DEF[riv].op;$('wGs').textContent=wybI<b.pok?'Już leżał. Można poprawić.':'Podwójna kasa za pierwszy raz';
 $('wLis').innerHTML=KOL.map((k,i)=>`<button data-i="${i}" class="${i===wybI?'on':''}" ${i>b.pok?'disabled':''}>${i>b.pok?'?':DEF[k].n}</button>`).join('');rozmiar();muz()}
$('wLis').onclick=e=>{const b=e.target.closest('button');if(b){wybI=+b.dataset.i;wejdz()}};$('wGo').onclick=()=>{audioStart();start(riv)};
const wyjdz=()=>{hud.hidden=wyb.hidden=kon.hidden=true;S.faza='';S.pauza=false;domenu()};$('wBk').onclick=$('wKm').onclick=wyjdz;
function pauza(p){if(G.st!=='walka'&&G.st!=='walkaP')return;S.pauza=p;if(p){G.st='walkaP';kon.hidden=false;$('wKi').src='r/wkurwiony.webp';$('wKh').textContent='Przerwa na papierosa';$('wKp').textContent='Rywal czeka. Raczej niecierpliwie.';$('wKd').textContent='Walczę dalej';$('wKd').onclick=()=>{audioStart();pauza(false)}}else{G.st='walka';kon.hidden=true}muz()}
$('wX').onclick=()=>pauza(true);

/* ---------- sterowanie ---------- */
const pad=$('wPad'),sz=pad.querySelectorAll('path');let pid=null;const padUst=e=>{const r=pad.getBoundingClientRect(),x=(e.clientX-r.left-r.width/2)/r.width,y=(e.clientY-r.top-r.height/2)/r.height;we.x=Math.abs(x)>.14?Math.sign(x):0;we.y=y<-.22?-1:y>.22?1:0;padR()},padR=()=>{sz[0].classList.toggle('on',we.y<0);sz[1].classList.toggle('on',we.y>0);sz[2].classList.toggle('on',we.x<0);sz[3].classList.toggle('on',we.x>0)};
pad.addEventListener('pointerdown',e=>{e.preventDefault();pid=e.pointerId;try{pad.setPointerCapture(pid)}catch{}padUst(e)});pad.addEventListener('pointermove',e=>{if(e.pointerId===pid)padUst(e)});
for(const t of['pointerup','pointercancel'])pad.addEventListener(t,e=>{if(e.pointerId===pid){pid=null;we.x=we.y=0;padR()}});
for(const[i,k]of[['wB1','P'],['wB2','K'],['wB3','D']])$(i).addEventListener('pointerdown',e=>{e.preventDefault();if(J)guzik(k)});
for(const e of[pad,$('wB1'),$('wB2'),$('wB3')])e.addEventListener('touchstart',q=>q.preventDefault(),{passive:false});
const kl={},KX=()=>{we.x=(kl.ArrowRight||kl.d?1:0)-(kl.ArrowLeft||kl.a?1:0);we.y=kl.ArrowUp||kl.w?-1:kl.ArrowDown||kl.s?1:0;padR()};
addEventListener('keydown',e=>{if(G.st!=='walka'||e.repeat)return;const k=e.key.length===1?e.key.toLowerCase():e.key;kl[k]=1;KX();if(k==='j')guzik('P');if(k==='k')guzik('K');if(k==='l'||k===' '){e.preventDefault();guzik('D')}if(k==='Escape')pauza(true)});
addEventListener('keyup',e=>{const k=e.key.length===1?e.key.toLowerCase():e.key;if(kl[k]){kl[k]=0;KX()}});

/* ---------- rysowanie ---------- */
const O=new THREE.Object3D(),Col=new THREE.Color(),tmp=new V3();let cx=0,cd=8,akum=0;
function poza(f,dt){let p=P.stoi,v=26;const t=f.t;
 if(f.st==='idzie'){const s=Math.sin(cz*11*(f.v/2.6)*(f.cel?.x<0?-1:1));p={...P.stoi,Lb:.1+s*.6,Lk:.35+Math.max(0,-s)*.7,Rb:.05-s*.6,Rk:.35+Math.max(0,s)*.7,hy:-.05+Math.abs(s)*.04}}
 else if(f.st==='blok')p=P.blok;else if(f.st==='skok')p=P.skok;else if(f.st==='atak'){const k=C[f.mv].k;let q=k[0][1];for(const[a,b]of k)if(t>=a)q=b;p=P[q];v=42}
 else if(f.st==='dlugie'){p=P.dl;v=18}else if(f.st==='rzut')p=t<.28?P.zR:P.rzut;else if(f.st==='je')p={...P.je,gl:-.1+Math.sin(cz*22)*.14};else if(f.st==='trafiony'){p=f.brz?P.brz:P.traf;v=38}else if(f.st==='lot'){p=P.lot;v=16}else if(f.st==='lezy'){p=f.hp>0&&t>.4?P.zH:P.lezy;v=f.hp>0&&t>.4?9:22}else if(f.st==='dumny')p={...P.dumny,hy:Math.abs(Math.sin(cz*8))*.07,Le:.4+Math.sin(cz*16)*.25};
 if(f.st==='stoi'){const s=Math.sin(cz*5.2+(f.ai?1:0));p={...p,hy:p.hy+s*.025,La:p.La+s*.07,Ra:p.Ra-s*.07}}
 const g=f.rg;g.ustaw(p,dt,v);const dr=f.st==='trafiony'&&t<.12?Math.sin(t*120)*.05:0;g.root.position.set(f.x+dr,f.y,0);const cr=f.dir*(PI/2-.38);let d=cr-g.root.rotation.y;g.root.rotation.y+=d*(1-Math.exp(-16*dt));const e=f.st==='trafiony'&&t<.07?(save.f?.35:.08):0;g.M.emissive?.setScalar(e);
 g.root.visible=!(f.inv>0&&save.f&&(f.inv*14|0)%2&&f.st!=='lezy')}
function krok(dt){
 akum+=dt;let n=0;while(akum>=1/60&&n++<4){akum-=1/60;tick(1/60)}
 if(!J)return;const w=S.faza==='wybor',beat=A.ctx&&A.t0?((A.ctx.currentTime-A.t0)*2.5)%1:(cz*2.5)%1,pu=1-beat,pd=S.pauza?0:S.stop>0?dt*.15:dt*S.wol;
 if(w)cz+=dt;poza(J,pd);poza(X,pd);
 [J,X].forEach((f,i)=>{cie[i].position.x=f.x;const s=1-Math.min(.6,f.y*.25);cie[i].scale.set(f.st==='lezy'?1.5*s:s,1,s);
  /* oczy i promień */
  const g=pro[i],ht=f.rg.gl;ht.getWorldPosition(tmp);const ex=tmp.x+f.dir*.3*f.rg.skala,ey=tmp.y+.3*f.rg.skala,lad=f.st==='dlugie',pal=lad&&f.pali,jz=S.kl;
  g.visible=!!pal;g.o.forEach((m,k)=>{const wkur=f===J&&(f.en>=99||w),on=lad||wkur;m.visible=on;if(on){const s=(lad?pal?.62:.3+f.t*1.6:.3)*(.85+R()*.3)*(f.mega?1.35:1);m.position.set(ex+(k?-.02:.05)*f.dir,ey,.16+k*.2);m.scale.setScalar(s);m.material.color.set(f.mega||wkur&&!lad?'#ff5a1f':'#ffe08a')}});
  if(pal){const o=przec(f),kon=jz?(S.kl.x=lerp(J.x+.4*J.dir,X.x+.4*X.dir,S.kl.p)):(o.y<.95&&(o.x-f.x)*f.dir>0?o.x-f.dir*.25:f.x+f.dir*7),L=Math.max(.2,Math.abs(kon-ex)),h=(f.mega?1.5:.85)*(.85+R()*.3)*(save.f?1:.9);g.position.set(ex,ey,.3);g.scale.x=f.dir;g.a.scale.set(L,h,1);g.b.scale.set(L,h*.8,1);g.k.position.set(L,0,.05);g.k.scale.setScalar(h*2);g.a.material.color.set(f.ai?'#6fb6ff':f.mega?'#ff4a12':'#ffb02e');if(R()<.6)iskry(kon,ey,2,f.ai?[.5,.75,1]:[1,.7,.25],4)}});
 /* pociski */
 for(let i=0;i<4;i++){const m=pocM[i],p=S.poc[i];m.visible=!!p;if(p){m.geometry=E.PG[p.k][0];m.position.set(p.x,p.y+(p.k==='bela'?.05:0),0);m.scale.setScalar(E.PG[p.k][1]*(p.k==='bela'?.52:.5));m.rotation.set(0,p.k==='bela'?PI/2:0,0);m.rotateX(p.k==='bela'?0:p.t*6);if(p.k==='bela')m.rotateX(-p.t*9*Math.sign(p.vx)*-1);else m.rotateZ(p.t*5)}}
 /* leżący widzi gwiazdki */
 const lz=S.faza==='ko'||S.faza==='koniec'?[J,X].find(f=>f.hp<=0&&f.st==='lezy'):null;gwi.forEach((m,i)=>{m.visible=!!lz;if(lz){lz.rg.gl.getWorldPosition(tmp);const a=cz*4+i*PI/2;m.position.set(tmp.x+Math.cos(a)*.45,tmp.y+.55+Math.sin(a*2)*.05,tmp.z+Math.sin(a)*.3);m.rotation.y=cz*5}});
 /* iskry */
 let ni=0;for(let i=pt.length;i--;){const p=pt[i];p.l-=pd;p.x+=p.vx*pd;p.y+=p.vy*pd;p.vy-=12*pd;if(p.l<=0){pt.splice(i,1);continue}if(ni>=NI)continue;O.position.set(p.x,p.y,p.z);O.scale.setScalar(p.s*Math.min(1,p.l*4));O.rotation.set(0,0,0);O.updateMatrix();isk.setMatrixAt(ni,O.matrix);isk.setColorAt(ni++,Col.setRGB(...p.c))}isk.count=ni;isk.instanceMatrix.needsUpdate=true;if(isk.instanceColor)isk.instanceColor.needsUpdate=true;
 for(const m of slo)if(m.visible){m.t-=dt;const k=Math.min(1,(.5-m.t)*14);m.scale.setScalar(k*(1+Math.max(0,.1-(.5-m.t))*6));m.position.y+=dt*.5;m.material.opacity=Math.min(1,m.t*7);if(m.t<=0)m.visible=false}
 /* kibice skaczą w bicie */
 tlum.forEach((I,q)=>{I.p.forEach(([x,z,f],k)=>{const s=S.faza==='ko'?.45:.16;O.position.set(x,Math.abs(Math.sin(cz*7.85+f))*s,z);O.scale.setScalar(.92);O.rotation.set(0,Math.sin(cz*2+f)*.3,0);O.updateMatrix();I.setMatrixAt(k,O.matrix)});I.instanceMatrix.needsUpdate=true});
 lam.forEach(m=>m.scale.setScalar(.8+pu*(save.f?.55:.1)));if(pojA&&BM[DEF[riv].poj].an)try{BM[DEF[riv].poj].an({side:0,akt:'',x:99,z:0},pu,dt)}catch{}
 /* kamera */
 S.tr=Math.max(0,S.tr-dt*1.5);const ro=Math.abs(X.x-J.x),po=Math.tan(cam.fov*PI/360)*cam.aspect,pion=cam.aspect<.8,cel=w?cl((pion?1.9:2.9)/po,4.6,11):cl((ro/2+(pion?1.2:1.8))/po,pion?6.6:5.4,14.5);
 cx=lerp(cx,(J.x+X.x)/2,1-Math.exp(-7*dt));cd=lerp(cd,cel,1-Math.exp(-(S.faza==='ko'?3:5)*dt));const hy=Math.max(J.y,X.y)*.25,wid=2*Math.tan(cam.fov*PI/360)*cd;
 const ly=w?(pion?-.35:.55)*wid*.1+.55:(pion?wid*.19:1.05-wid*.02)+hy;cam.position.set(cx+Math.sin(cz*.35)*.25+rnd(-1,1)*S.tr*.16,ly+.75+rnd(-1,1)*S.tr*.16,cd);cam.lookAt(cx,ly,0);
 rdr.render(sc,cam);if(G.st==='walka')pasek()}
const H={};function pasek(){[J,X].forEach((f,i)=>{const q=Math.round(f.hp/f.hpm*200)/200,e=Math.round(f.en)/100;if(H['h'+i]!==q){H['h'+i]=q;pasy[i].hp.style.transform=pasy[i].tyl.style.transform=`scaleX(${q})`}if(H['e'+i]!==e){H['e'+i]=e;pasy[i].ei.style.transform=`scaleX(${e})`;pasy[i].e.classList.toggle('max',e>=.99)}});
 const t=Math.ceil(S.czas);if(H.t!==t){H.t=t;$("wTm").textContent=t}const b=J.en>=99?'mega':J.en>=35?'ok':'';if(H.b!==b){H.b=b;$('wB3').className='wB '+b;$('wB3').textContent=b==='mega'?'MEGA!':'Długie'}if(S.kl)$('wS').querySelector('i').style.transform=`scaleX(${S.kl.p})`}
function rozmiar(){cam.aspect=innerWidth/innerHeight;cam.fov=cam.aspect<.8?46:38;cam.updateProjectionMatrix()}addEventListener('resize',rozmiar);rozmiar();
return{nast:()=>DEF[KOL[Math.min(OST,save.bij.pok)]].n,wejdz,krok,pauza,start,tick,S,gada:(t,o)=>gada(o?X:J,t),stan:()=>({J,X}),guzik,we,KOL,DEF,rozgrzej(){ustawRywala('kurier');rdr.compile(sc,cam)}}}
