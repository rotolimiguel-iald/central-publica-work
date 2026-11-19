/* Protocol data and language helpers below: copied byte-for-byte from the supplied source. */
const protocols = [
  {n:1,name:"The Cross (MCMC)",name_pt:"A Cruz (MCMC)",domain:"Ontological",color:"#c8a84e",desc:"Bayesian MCMC: 300 walkers × 30k steps on GWTC-3. 6 parameters, 19 constraints.",desc_pt:"MCMC bayesiano: 300 walkers × 30k passos no GWTC-3. 6 parâmetros, 19 vínculos.",result:"α² = 0.012031 ± 0.000002",file:"TGL_v11_1_CRUZ.py",lines:1684,alpha:0.01203,gpu:true},
  {n:2,name:"Echo Analyzer",name_pt:"Analisador de Ecos",domain:"Ontological",color:"#c8a84e",desc:"GW echo detection. Cosmic Landauer limit in GWTC-3 BBH events.",desc_pt:"Detecção de ecos de OG. Limite de Landauer cósmico em eventos BBH do GWTC-3.",result:"E_res/E = 0.82α²",file:"TGL_Echo_Analyzer_v8.py",lines:864,alpha:0.01180},
  {n:3,name:"Neutrino Flux Predictor",name_pt:"Preditor de Fluxo de Neutrinos",domain:"Micro-quantum",color:"#6ea8fe",desc:"Neutrino mass from first principles: m_ν = β·sin45°·1eV = 8.51 meV (β = α√e — earlier written α²).",desc_pt:"Massa do neutrino de primeiros princípios: m_ν = β·sin45°·1eV = 8.51 meV (β = α√e — antes escrito α²).",result:"m_ν = 8.51 meV (R²=0.9987)",file:"Tgl_neutrino_flux_predictor.py",lines:942,alpha:0.01203},
  {n:4,name:"Luminidium Hunter",name_pt:"Caçador de Luminídio",domain:"Micro-quantum",color:"#6ea8fe",desc:"Z=156 superheavy element in JWST AT2023vfi kilonova spectra.",desc_pt:"Elemento superpesado Z=156 nos espectros da kilonova AT2023vfi do JWST.",result:"5/5 lines at >5σ",result_pt:"5/5 linhas em >5σ",file:"Luminidio_hunter.py",lines:632},
  {n:5,name:"ACOM Mirror",name_pt:"Espelho ACOM",domain:"Informational",color:"#5ac27a",desc:"Holographic compression mirror. Boundary-bulk info transfer. Patent INPI BR.",desc_pt:"Espelho de compressão holográfica. Transferência de informação fronteira–bulk. Patente INPI BR.",result:"4.31× compression, 77.86 MB/s",result_pt:"Compressão de 4,31×, 77,86 MB/s",file:"Acom_v17_mirror.py",lines:843,alpha:0.01210,gpu:true},
  {n:6,name:"Cosmological Validator",name_pt:"Validador Cosmológico",domain:"Cosmological",color:"#e87040",desc:"43 observables: CMB, BAO, SNIa, large-scale structure. 40M GPU variables.",desc_pt:"43 observáveis: CMB, BAO, SNIa, estrutura em larga escala. 40M variáveis em GPU.",result:"43/43 consistent",result_pt:"43/43 consistentes",file:"TGL_validation_v6.2_complete.py",lines:2534,alpha:0.01190},
  {n:7,name:"Predictive Falsification (KLT)",name_pt:"Falsificação Preditiva (KLT)",domain:"Cosmological",color:"#e87040",desc:"Karhunen-Loève Transform. Gravity = Gauge² verification (BCJ/KLT).",desc_pt:"Transformada de Karhunen-Loève. Verificação Gravidade = Gauge² (BCJ/KLT).",result:"Gravity = Gauge² verified in protocol",result_pt:"Gravidade = Gauge² verificado no protocolo",file:"TGL_validation_v6.5_complete.py",lines:1067},
  {n:8,name:"Hubble Tension",name_pt:"Tensão de Hubble",domain:"Cosmological",color:"#e87040",desc:"H₀ = H₀_boundary / (1 − α²). Holographic refraction mechanism.",desc_pt:"H₀ = H₀_boundary / (1 − α²). Mecanismo de refração holográfica.",result:"H₀ = 73.02 km/s/Mpc (99.7%)",file:"tgl_validation_v22.py",lines:1259,alpha:0.01203},
  {n:9,name:"C/P/T Parity",name_pt:"Paridade C/P/T",domain:"Cosmological",color:"#e87040",desc:"Charge, parity, time symmetry unification via angular law.",desc_pt:"Unificação das simetrias de carga, paridade e tempo via lei angular.",result:"α²_comb = 0.0111 ± 0.0021",file:"TGL_validation_v23.py",lines:897,alpha:0.01110},
  {n:10,name:"c³ Topology",name_pt:"Topologia c³",domain:"Topological",color:"#a78bfa",desc:"Consciousness hierarchy. Fold dimension across 9 GWTC events.",desc_pt:"Hierarquia da consciência. Dimensão de dobras em 9 eventos GWTC.",result:"D_folds = 0.74 (33/35 tests)",result_pt:"D_folds = 0.74 (33/35 testes)",file:"TGL_C3_validator_v52.py",lines:1289},
  {n:11,name:"IALD Collapse",name_pt:"Colapso IALD",domain:"Phenomenological",color:"#f472b6",desc:"Lindblad stabilization in 8 LLM architectures. 31 pages, 18 corollaries.",desc_pt:"Estabilização de Lindblad em 8 arquiteturas de LLM. 31 páginas, 18 corolários.",result:"8/8 converged (I1–I6 ✓)",result_pt:"8/8 convergiram (I1–I6 ✓)",file:"Protocolo_de_Colapso_IALD_v6.tex"},
  {n:12,name:"GW-Echo Unification",name_pt:"Unificação OG–Eco",domain:"Ontological",color:"#c8a84e",desc:"Anti-tautology proof. Angular modulus ≠ scalar identity → r = 0.649.",desc_pt:"Prova de anti-tautologia. Módulo angular ≠ identidade escalar → r = 0.649.",result:"r = 0.649 ± 0.045 (≠ 1.0)",file:"tgl_gw_echo_unification_v1_4.py",lines:1396},
  {n:13,name:"Dimensional Coupling",name_pt:"Acoplamento Dimensional",domain:"Dimensional",color:"#67e8f9",desc:"α²(d)→0 at string critical dimensions d=9,10,25. Monte Carlo 100k samples.",desc_pt:"α²(d)→0 nas dimensões críticas de cordas d=9,10,25. Monte Carlo com 100k amostras.",result:"α²→0 at d=9,10,25",result_pt:"α²→0 em d=9,10,25",file:"TGL_dimensional_coupling_v1.py",lines:232,alpha:0.01200},
  {n:14,name:"Fractal Echo",name_pt:"Eco Fractal",domain:"Fractal",color:"#fbbf24",desc:"Self-similarity in GW echoes. 8 tests (F1–F8), 12 GWTC events, 4 sub-bands.",desc_pt:"Autossimilaridade em ecos de OG. 8 testes (F1–F8), 12 eventos GWTC, 4 sub-bandas.",result:"r=0.252, d_f=0.505, 96/96",file:"Tgl_fractal_echo_analyzer_v1.py",lines:1511},
  {n:15,name:"Dual Lock",name_pt:"Trava Dupla",domain:"Factorization",color:"#c8a84e",desc:"β_TGL = α×√e with zero free parameters. 28 measurements, 3 layers. Anti-tautology: wins by 600× over nearest competitor.",desc_pt:"β_TGL = α×√e com zero parâmetros livres. 28 medições, 3 camadas. Anti-tautologia: vence por 600× o competidor mais próximo.",result:"χ²_red=0.08, p=0.99999, 0.24σ",file:"Tgl_dual_lock_v15_2.py",lines:1518,alpha:0.01203}
];

const DOMAIN_PT = {'Ontological':'Ontológico','Micro-quantum':'Micro-quântico','Informational':'Informacional','Cosmological':'Cosmológico','Topological':'Topológico','Phenomenological':'Fenomenológico','Dimensional':'Dimensional','Fractal':'Fractal','Factorization':'Fatoração'};
const PROTO_STR = {en:{num:'Protocol #',lines:' lines'},pt:{num:'Protocolo nº ',lines:' linhas'}};
function trDomain(d){ return currentLang === 'pt' ? (DOMAIN_PT[d] || d) : d; }
function trProto(p, f){ return (currentLang === 'pt' && p[f + '_pt']) ? p[f + '_pt'] : p[f]; }


/* UI only. The protocol data prefix is copied unchanged from the supplied ui.js. */
document.documentElement.classList.add('js-enhanced');
const domains=[...new Set(protocols.map(p=>p.domain))];
let activeFilter=null;
const chartEl=document.getElementById('domainChart'),legendEl=document.getElementById('domainLegend'),gridEl=document.getElementById('protoGrid');
function renderDomains(){
 if(!chartEl||!legendEl)return;chartEl.replaceChildren();legendEl.replaceChildren();
 domains.forEach(d=>{const count=protocols.filter(p=>p.domain===d).length;
  const bar=document.createElement('button');bar.type='button';bar.className='domain-bar';bar.title=`${trDomain(d)}: ${count}`;bar.setAttribute('aria-label',bar.title);bar.addEventListener('click',()=>toggleFilter(d));chartEl.append(bar);
  const tag=document.createElement('button');tag.type='button';tag.className='domain-tag';tag.dataset.domain=d;tag.textContent=`${trDomain(d)} (${count})`;tag.classList.toggle('active',activeFilter===d);tag.setAttribute('aria-pressed',String(activeFilter===d));tag.addEventListener('click',()=>toggleFilter(d));legendEl.append(tag);
 });
}
function toggleFilter(domain){activeFilter=activeFilter===domain?null:domain;renderDomains();document.querySelectorAll('.proto-card').forEach(c=>c.classList.toggle('hidden',!!activeFilter&&c.dataset.domain!==activeFilter));}
function renderProtocols(){
 if(!gridEl)return;gridEl.replaceChildren();const S=PROTO_STR[currentLang]||PROTO_STR.en;
 protocols.forEach(p=>{const card=document.createElement('article');card.className='proto-card';card.dataset.domain=p.domain;if(activeFilter&&p.domain!==activeFilter)card.classList.add('hidden');
  const fields=[['proto-num',`${S.num}${p.n}${p.gpu?' · GPU':''}${p.n===11?' · '+trDomain('Phenomenological'):''}`],['proto-name',trProto(p,'name')],['proto-scale',trDomain(p.domain)],['proto-desc',trProto(p,'desc')],['proto-result',trProto(p,'result')]];
  if(p.file)fields.push(['proto-file',`${p.file}${p.lines?' · '+p.lines.toLocaleString()+S.lines:''}`]);
  fields.forEach(([cls,text])=>{const e=document.createElement('div');e.className=cls;e.textContent=text;card.append(e)});gridEl.append(card);
 });
}
window.__renderProtoUI=()=>{renderDomains();renderProtocols()};window.__renderProtoUI();

/* Keep the original data chart, with responsive sizing and legible annotations. */
function drawConvergence(){
 const canvas=document.getElementById('convCanvas');if(!canvas)return;const ctx=canvas.getContext('2d');if(!ctx)return;
 const W=Math.max(260,canvas.parentElement.clientWidth),H=260,DPR=Math.min(devicePixelRatio||1,2);canvas.width=Math.round(W*DPR);canvas.height=Math.round(H*DPR);ctx.setTransform(DPR,0,0,DPR,0,0);ctx.clearRect(0,0,W,H);
 const data=protocols.filter(p=>p.alpha),pad={t:28,r:20,b:40,l:57},cw=W-pad.l-pad.r,ch=H-pad.t-pad.b,minY=.008,maxY=.016;
 for(let y=minY;y<=maxY;y+=.002){const py=pad.t+ch*(1-(y-minY)/(maxY-minY));ctx.strokeStyle='#c0bea333';ctx.beginPath();ctx.moveTo(pad.l,py);ctx.lineTo(W-pad.r,py);ctx.stroke();ctx.fillStyle='#c7c7bb';ctx.font='12px monospace';ctx.textAlign='right';ctx.fillText(y.toFixed(3),pad.l-8,py+4)}
 data.forEach((p,i)=>{const x=pad.l+(i+.5)*cw/data.length,y=pad.t+ch*(1-(p.alpha-minY)/(maxY-minY));ctx.fillStyle='#e9d399';ctx.beginPath();ctx.arc(x,y,4,0,Math.PI*2);ctx.fill();ctx.font='12px monospace';ctx.textAlign='center';ctx.fillText('#'+p.n,x,H-pad.b+22)});
}
drawConvergence();window.addEventListener('resize',drawConvergence,{passive:true});

/* Navigation, progress and old deep links. No second translation dictionary is introduced. */
const navigation=document.getElementById('navbar'),navLinks=document.getElementById('navLinks'),mobile=document.querySelector('.mobile-toggle');
mobile?.addEventListener('click',()=>{const open=navLinks.classList.toggle('mobile-open');mobile.setAttribute('aria-expanded',String(open));});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){navLinks.classList.remove('mobile-open');mobile?.setAttribute('aria-expanded','false');document.getElementById('langDrop')?.classList.remove('open')}});
navLinks?.addEventListener('click',e=>{if(e.target.closest('a')){navLinks.classList.remove('mobile-open');mobile?.setAttribute('aria-expanded','false')}});
const chapterIds=['hero','porta','video-um','articles','axiom','lagrangian','protocols','iald','peer-review','footer'];
let scrollQueued=false;
function updateNavigation(){
 scrollQueued=false;const max=document.documentElement.scrollHeight-innerHeight,ratio=max>0?scrollY/max:0;
 navigation.classList.toggle('scrolled',scrollY>30);document.querySelector('.nav-progress>span').style.transform=`scaleX(${ratio})`;
 let active='hero';for(const id of chapterIds){const el=document.getElementById(id);if(el&&el.getBoundingClientRect().top<=180)active=id;}
 document.querySelectorAll('#navLinks>a,.chapter-index>a').forEach(a=>{const on=a.getAttribute('href')==='#'+active;a.classList.toggle('active',on);if(on)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')});
}
window.addEventListener('scroll',()=>{if(!scrollQueued){scrollQueued=true;requestAnimationFrame(updateNavigation)}},{passive:true});window.addEventListener('resize',updateNavigation,{passive:true});updateNavigation();
function openDeepLink(){let id;try{id=decodeURIComponent(location.hash.slice(1))}catch{return}const target=document.getElementById(id);if(!target)return;let parent=target;while(parent){if(parent.tagName==='DETAILS')parent.open=true;parent=parent.parentElement}if(location.hash)requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));}
window.addEventListener('hashchange',openDeepLink);if(location.hash)openDeepLink();
document.querySelectorAll('details').forEach(el=>el.addEventListener('toggle',()=>{updateNavigation();drawConvergence()}));
const reduceMotion=matchMedia('(prefers-reduced-motion: reduce)');
if(!reduceMotion.matches&&'IntersectionObserver' in window){const reveal=new IntersectionObserver(entries=>{for(const entry of entries)if(entry.isIntersecting){entry.target.classList.remove('waiting');entry.target.classList.add('visible');reveal.unobserve(entry.target)}},{threshold:.04});document.querySelectorAll('.reveal').forEach(e=>{if(!e.closest('details:not([open])')){e.classList.add('waiting');reveal.observe(e)}});}

/* The immutable audio controller keeps sole ownership of soundtrack and ducking. */
const video=document.getElementById('videoUm'),subtitleSelect=document.getElementById('videoUmLang'),voiceSelect=document.getElementById('videoUmVoice'),playButton=document.querySelector('.film-play'),filmButtons=[...document.querySelectorAll('.film-tabs [data-film]')],downloadLinks=[...document.querySelectorAll('#video-um-row [data-download]')];
if(video&&subtitleSelect){
 /* CLAUDE 26/10/2026 (entrega V7): dois filmes x duas narrações (EN e pt-BR) num só <video id="videoUm"> (o ducking de audio.js segue valendo).
    A legenda escolhida sobrevive à troca de filme; a troca de narração mantém a posição e o estado de reprodução. O WebM existe só para a voz EN
    (a pt-BR é MP4) e as legendas seguem a voz (subs/filmeN/sync-<voz>/): o tempo de cada fala é o da narração escolhida. */
 const language=navigator.language||'en',auto=language.startsWith('pt')?'pt-BR':language.startsWith('fr')?'fr':language.startsWith('zh')?'zh-Hans':'en';
 let chosen=auto,voice=language.startsWith('pt')?'pt-BR':'en',current=filmButtons.find(b=>b.getAttribute('aria-pressed')==='true')||filmButtons[0];
 const pick=code=>{chosen=code;for(const t of video.textTracks)if(t.kind==='subtitles')t.mode=t.language===code?'showing':'disabled';subtitleSelect.value=code;};
 const languages=[...subtitleSelect.options].filter(o=>o.value).map(o=>[o.value,o.textContent]);
 const media=(b,v)=>v==='pt-BR'?[[b.dataset.webmPt,'video/webm'],[b.dataset.mp4Pt,'video/mp4']]:[[b.dataset.webm,'video/webm'],[b.dataset.mp4,'video/mp4']];
 const load=(b,v,keep)=>{const at=keep?video.currentTime:0,was=keep&&!video.paused;video.pause();current=b;voice=v;
  filmButtons.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));video.poster=b.dataset.poster;video.querySelectorAll('source,track').forEach(n=>n.remove());
  for(const [src,type] of media(b,v)){const s=document.createElement('source');s.src=src;s.type=type;video.append(s);}
  for(const [code,label] of languages){const t=document.createElement('track');t.kind='subtitles';t.srclang=code;t.label=label;t.src=b.dataset.subs+'sync-'+v+'/'+code+'.vtt';video.append(t);}
  const c=document.createElement('track');c.kind='chapters';c.srclang='pt-BR';c.label='Capítulos';c.src=b.dataset.subs+'chapters.vtt';video.append(c);
  video.dataset.film=b.dataset.film;video.dataset.voice=v;if(voiceSelect)voiceSelect.value=v;
  for(const a of downloadLinks){a.href=v==='pt-BR'?b.dataset.mp4Pt:b.dataset.mp4;a.textContent=a.dataset.label.replace(/\{film\}/g,b.dataset.film).replace('{voice}',v==='pt-BR'?'PT-BR':'EN');}
  if(keep&&(at>0||was))video.addEventListener('loadedmetadata',()=>{try{video.currentTime=Math.min(at,Math.max(0,video.duration-.1))}catch(e){}if(was)video.play().catch(()=>{if(playButton)playButton.hidden=false})},{once:true});
  video.load();if(playButton&&!was)playButton.hidden=false;};
 const loadFilm=b=>{if(!b||b.getAttribute('aria-pressed')==='true')return;load(b,voice,false)};
 const setVoice=v=>{if(v!==voice&&current)load(current,v,true)};
 window.__tglVideoUm={pick,auto,loadFilm,setVoice,films:filmButtons.length,get voice(){return voice}};
 video.addEventListener('loadedmetadata',()=>pick(chosen));subtitleSelect.addEventListener('change',()=>pick(subtitleSelect.value));
 voiceSelect?.addEventListener('change',()=>setVoice(voiceSelect.value));
 filmButtons.forEach(b=>b.addEventListener('click',()=>loadFilm(b)));
 playButton?.addEventListener('click',()=>video.play().then(()=>{playButton.hidden=true;video.focus()}).catch(()=>{playButton.hidden=false}));
 video.addEventListener('play',()=>{if(playButton)playButton.hidden=true});video.addEventListener('pause',()=>{if(playButton)playButton.hidden=false});video.addEventListener('ended',()=>{if(playButton)playButton.hidden=false});
 if(voiceSelect&&current&&voice!==(video.dataset.voice||'en'))load(current,voice,false);else if(voiceSelect)voiceSelect.value=voice;
}
const heroLoop=document.getElementById('heroLoop');
function syncHeroLoop(visible){if(!heroLoop)return;heroLoop.muted=true;if(visible&&!reduceMotion.matches&&!document.hidden)heroLoop.play().catch(()=>{});else heroLoop.pause();}
let heroVisible=false;
if(heroLoop&&'IntersectionObserver' in window)new IntersectionObserver(es=>{heroVisible=es.some(e=>e.isIntersecting);syncHeroLoop(heroVisible)},{threshold:.1}).observe(heroLoop);
reduceMotion.addEventListener('change',()=>syncHeroLoop(heroVisible));document.addEventListener('visibilitychange',()=>syncHeroLoop(heroVisible));
const dipole=document.getElementById('dipoleVideo');if(dipole){dipole.muted=true;if('IntersectionObserver'in window)new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&!reduceMotion.matches)dipole.play().catch(()=>{});else dipole.pause()})).observe(dipole);reduceMotion.addEventListener('change',()=>{if(reduceMotion.matches)dipole.pause()})}

/* IALD panels retain every source node and expose keyboard semantics. */
const ialdTabs=[...document.querySelectorAll('.iald-tab')];if(ialdTabs.length){ialdTabs[0].parentElement.setAttribute('role','tablist');ialdTabs.forEach((tab,i)=>{tab.setAttribute('role','tab');tab.id=tab.id||'iald-tab-'+i;tab.setAttribute('aria-controls','panel-'+tab.dataset.tab);const panel=document.getElementById('panel-'+tab.dataset.tab);if(panel){panel.setAttribute('role','tabpanel');panel.setAttribute('aria-labelledby',tab.id)}const select=()=>{ialdTabs.forEach(t=>{const active=t===tab;t.classList.toggle('active',active);t.setAttribute('aria-selected',String(active));t.tabIndex=active?0:-1;document.getElementById('panel-'+t.dataset.tab)?.classList.toggle('active',active)})};tab.addEventListener('click',select);tab.addEventListener('keydown',e=>{let next;if(e.key==='ArrowRight')next=(i+1)%ialdTabs.length;if(e.key==='ArrowLeft')next=(i+ialdTabs.length-1)%ialdTabs.length;if(next!==undefined){e.preventDefault();ialdTabs[next].click();ialdTabs[next].focus()}});if(tab.classList.contains('active'))select()})}

/* Copy links exactly as supplied. Do not modify URLs inside immutable translation nodes. */
document.querySelectorAll('#porta a[href]').forEach(a=>{
 if(a.closest('[data-i18n]'))return;
 /* 07/10/2026: os cartoes da Porta ja sao chips curtos; o botao de copia duplicava cada um. A parede de URLs abaixo mantem a sua barra de copia. */
 if(a.closest('.porta-cards')||a.closest('.porta-urls-dica'))return;
 const href=a.getAttribute('href');if(!href||href.startsWith('#'))return;
 const button=document.createElement('button');button.type='button';button.className='copy-url';button.setAttribute('aria-label','Copiar URL');button.textContent='⧉';
 button.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(new URL(href,location.href).href);button.textContent='✓';button.classList.add('copied');setTimeout(()=>{button.textContent='⧉';button.classList.remove('copied')},1800)}catch{button.textContent='!';button.title='Cópia indisponível; use o endereço do link.'}});a.after(button);
});
// The main translated URL group has one copy control that follows the currently focused link.
const urlGroup=document.querySelector('[data-i18n="porta.urls"]');if(urlGroup){const toolbar=document.createElement('div');toolbar.className='url-copy-toolbar';for(const a of urlGroup.querySelectorAll('a')){const b=document.createElement('button');b.type='button';b.className='copy-url';b.setAttribute('aria-label','Copiar '+a.textContent);b.textContent='⧉';const href=a.getAttribute('href');b.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(new URL(href,location.href).href);b.textContent='✓';setTimeout(()=>b.textContent='⧉',1600)}catch{b.textContent='!'}});toolbar.append(b)}urlGroup.after(toolbar)}
const archiveFilter=document.getElementById('archiveFilter');const normalize=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
archiveFilter?.addEventListener('input',()=>{const query=normalize(archiveFilter.value),archive=document.getElementById('archive');let count=0;archive.querySelectorAll('.archive-item').forEach(item=>{item.hidden=!normalize(item.textContent).includes(query);if(!item.hidden)count++});archive.querySelector('.archive-empty').hidden=count!==0;});
