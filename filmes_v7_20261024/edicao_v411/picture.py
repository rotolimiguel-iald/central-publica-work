"""Montagem dos filmes. A rodada selada alimenta os quadros; o relógio é de edição."""
from pathlib import Path
import hashlib, json, math, re, sys, subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
import os
from localize import translate
EN = os.environ.get('TGL_VIDEO_LANGUAGE') == 'en'

W = Path(__file__).parent
R = Path('C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/video_um')
V = R/'delivery_v7'
P = R/'delivery_v411'
N = R.parent/'Nós'
T = W/('picture_en' if EN else 'picture_final')
FF = R/'node_modules/@ffmpeg-installer/win32-x64/ffmpeg.exe'
render = P/'render'
for path in (T,render):
    path.mkdir(exist_ok=True, parents=True)
def read(path):
    return json.loads(path.read_bytes())
def digest(path):
    with path.open('rb') as handle:
        return hashlib.file_digest(handle,'sha256').hexdigest()
def run(args, dest):
    with (T/(dest+'.log')).open('wb') as log:
        sp.run([str(FF),'-nostdin','-y','-hide_banner','-loglevel','error',*map(str,args)],cwd=T,stdout=log,stderr=sp.STDOUT,check=True)
logpath=N/'rodada_v411_stdout.txt'
lines=logpath.read_text(encoding='utf-8-sig').splitlines()
seal=read(N/'um_absoluto_selo.json')
assert seal['um_version']=='v411' and seal['h0dn_bg1_v411']['all_verified']
loghash=digest(logpath)
program=digest(N/'um.py')
handoff=(N/'HANDOFF_v411_CUSTODIA.md').read_text(encoding='utf-8-sig')
assert program[:16] in handoff
ladder=re.search(r'teoremas limpos:\s*(\d+)/(\d+)',lines[1341])
assert ladder[1]==ladder[2] and ladder[0].split(': ')[1] in handoff
nums=[float(z) for z in re.findall(r'Z (?:nulo|K) = ([-.\d]+)', lines[1847])]
assert len(nums)==4 and abs(nums[2]-seal['h0dn_bg1_v411']['linha_ao_lado_cefeidas_livres']['z_null'])<1e-12
old=read(V/'data/frames.json')
alpha=float(re.search(r'(?m)^SEALED_CODATA_ALPHA\s*=\s*(\S+)',(N/'um.py').read_text(encoding='utf-8-sig'))[1])
beta=alpha*math.sqrt(math.e)
assert abs(beta-float(re.search(r'beta=alpha sqrt\(e\)=([\d.]+)',lines[128])[1])) < 1e-12
def num(x): return f'{x:.2f}'.replace('-', '−').replace('.',',')
hresult=f'Publicado {num(nums[0])}σ / {num(nums[1])}σ   ·   Cefeidas livres {num(nums[2])}σ / {num(nums[3])}σ'
# title, English subtitle, status, relation, explanation, source line, informative fragment, panel title
rows={
'one':('O Um é posto','The observer inscribes one','POSTO','ω(I) = 1','O observador inscreve o 1 no comando. O estado atribui à identidade exatamente esse valor.',2,'O UM foi inscrito. I = 1. omega(I) = 1.','Inscrição  /  Input'),
'boundary':('A fronteira encontra o meio','A boundary equal to its complement','DERIVED','x = 1 − x   ⇒   x = ½','Siga o encontro das duas retas. Na fronteira autoconjugada, a meia-nat determina o radical entrópico.',238,'S_partial = 1/2','Ponto fixo  /  Fixed point'),
'mirror':('O peso da reflexão','From the entropy radical to reflection','DERIVED','β = α √e','A constante da estrutura fina multiplica a raiz quadrada do número de Euler. No ângulo de leitura, a parcela refletida chega a beta.',129,'beta=alpha sqrt(e)','Repartição óptica  /  Optical split'),
'modular':('No centro do fluxo','The zero mode of modular flow','DERIVED','KΩ = 0','No centro, a polarização térmica muda de sinal. O gerador anula o estado de referência. Aqui se vê um modo zero.',485,'ZERO MODULAR K.Omega=0 (modo zero, nao operador nulo): True','Amplitude térmica  /  Thermal polarization'),
'light':('A luz e seu espelho','Reversing the generator','DERIVED','JKJ = −K     ·     J² = I','A conjugação inverte a orientação do gradiente. Acompanhe a seta âmbar na volta até a orientação inicial.',485,'PARIDADE INVERSA JKJ=-K: True','Conjugação  /  Mirror action'),
'gravity':('Quando a ordem deixa uma marca','A closed path reveals curvature','DERIVED','F₁₂ = [A₁, A₂]','Permutar os dois transportes deixa uma rotação. O desvio ao fechar o pequeno circuito dá uma leitura local da curvatura.',494,'F12=[A1,A2]=2c1c2.J','Transporte  /  Loop defect'),
'horizon':('Calor na fronteira','Heat and area on the null cone','DERIVED','δQ = T dS','Com as hipóteses de traço, lacuna espectral, coframe e Clausius, a relação local fixa o coeficiente de Einstein.',1232,'(kappa/2pi)(dA/4G) = kappa.dA/(8.pi.G): True','Encadeamento  /  Horizon law'),
'identity':('O retorno à identidade','The identity survives the passage','REAL','ω(I) = 1','A escada da rodada registra '+ladder[1]+' de '+ladder[2]+' teoremas limpos. Cada marca se refere à execução selada.',1342,ladder[0],'Retorno  /  Identity'),
'nature':('O primeiro teste calibrado','The calibrated comparison','REAL','z disc. = '+num(old['nature']['z_disc_calibrado'])+'   <   5σ','Fase 9. Probabilidade unilateral de 4,4 × 10⁻⁶. O desvio calibrado da TGL é −1,48σ. O teste usou centros públicos.',1787,'o Teste da Unica Palavra (Fase 9 V2-c1, aberto uma vez em 23/10)','Fase 9  /  Calibrated test'),
'sheet':('A densidade do modo zero','The zero mode has finite weight','DERIVED','ρ(κ) = ¼ sech²(κ/2)','Varra a coordenada modular. A densidade atinge o máximo no centro e decai nas duas caudas. A integral em toda a reta vale um.',520,'int 1/4 sech^2(k/2) dk = 1 EXATO: True','Densidade  /  Mode density'),
'transport':('A memória do circuito','A circuit remembers the order','DERIVED','F₁₂ = 2 c₁ c₂ J','A solda liga as mudanças de referencial à geometria. Percorra o laço e observe a diferença entre o vetor inicial e o transportado.',494,'F12=[A1,A2]=2c1c2.J','Holonomia  /  Transport'),
'throat':('A garganta gravitacional','Following the Schwarzschild throat','DERIVED','A(r) = C (1 − rₛ/r)','No exterior estático e esférico, aproxime-se do raio do horizonte. O fator temporal diminui enquanto a representação óptica se estreita.',1711,'STATIC_SPHERICAL_VACUUM_IFF_SCHWARZSCHILD_CLASS_IN_KERNEL','Perfil exterior  /  Exterior lapse'),
'spin':('Dois giros de fase','The two tensor polarizations','DERIVED','h₊ ∝ cos(2θ)     h× ∝ sin(2θ)','Um giro do referencial produz duas voltas na fase do tensor. As curvas mostram as duas componentes da polarização.',411,'HELICIDADE +-2 (dubleto gira em 2.theta): True/True','Polarizações  /  Spin two'),
'einstein':('O coeficiente de Einstein','Einstein at the horizon','DERIVED','T dS = κ dA / (8πG)','A temperatura de Unruh e a entropia por área dão o coeficiente geométrico, sob normalização de Planck e as hipóteses do contrato.',1232,'(kappa/2pi)(dA/4G) = kappa.dA/(8.pi.G): True','Horizonte  /  Horizon law'),
'hubble':('Uma razão, duas leituras','The local-to-background Hubble ratio','REAL','K = E(z*)^(2β/3)','Retrodição sem ajuste. Emenda posterior à guarda. Teste não cego. A leitura depende do modelo de erros. O gate permanece no estado da base.',1848,lines[1847].strip(),'H0DN × BG1'),
}
scenes={}
for film in (1,2):
    entries=read(V/f'data/film{film}.json')['scenes']
    s=[]
    for idx,a in enumerate(entries+[dict(key='hubble',start=entries[-1]['end'],end=entries[-1]['end']+26)]):
        k=a['key']
        title,en,status,formula,note,line,fragment,panel=rows[k]
        assert fragment in lines[line-1],(k,line)
        s.append(dict(key=k,start=2*a['start'],end=2*a['end'],title=title,english=en,status='['+status+']',formula=formula,note=note,source=f'rodada_v411_stdout.txt · L{line} · '+fragment,panel=panel))
    scenes[film]=s
if not EN:
    (P/'scenes.js').write_text('window.SCENES = '+json.dumps(scenes,ensure_ascii=False)+';\n',encoding='utf-8')
@lru_cache(None)
def font(name,size):
    return ImageFont.truetype('C:/Windows/Fonts/'+name+'.ttf',size)
bg='#0b171d'; white='#f2f0df'; muted='#abc0bd'; teal='#7be8d1'; gold='#f3ba76'; rule='#344a50'
def label(d,xy,s,size=24,col=white,name='segoeui'):
    d.text(xy,translate(s) if EN else s,font=font(name,size),fill=col,stroke_width=0)
def wrap(d,xy,s,width,size=28,col=white,name='segoeui',limit=6):
    if EN: s=translate(s)
    f=font(name,size); line=''; y=xy[1]; count=0
    for word in s.split():
        if line and d.textlength(line+' '+word,font=f)>width:
            label(d,(xy[0],y),line,size,col,name); y+=size+8; count+=1; line=''
            if count==limit: return y
        line=(line+' '+word).strip()
    label(d,(xy[0],y),line,size,col,name)
    return y+size+8
def plate(film,i,s):
    im=Image.new('RGB',(1920,1080),bg);d=ImageDraw.Draw(im)
    d.line((0,0,1920,0),fill=teal,width=8)
    label(d,(58,32),'TGL   /   '+('O UM SE INSCREVENDO' if film==1 else 'DA INSCRIÇÃO À CURVATURA'),25,teal,'segoeuib')
    label(d,(1525,33),f'v411    /    {i+1:02d} de {len(scenes[film]):02d}',25,muted,'consola')
    label(d,(54,85),s['title'],69,white,'georgia');label(d,(58,189),s['english'],31,muted,'georgiai')
    d.line((58,254,1862,254),fill=rule,width=2)
    label(d,(58,265),'CAMPO GEOMÉTRICO    /    VISUALIZAÇÃO [ONTO]' if s['key']!='hubble' else 'RAZÃO DE HUBBLE    /    DESVIOS EM SIGMA',22,muted,'consola')
    label(d,(1310,268),s['panel'],25,teal,'segoeuib')
    if s['key']!='hubble':
        label(d,(1310,335),s['status'],25,gold,'consola')
        wrap(d,(1310,385),s['formula'],554,40,white,'segoeui',2)
        if s['key']=='mirror':
            label(d,(1310,471),'exp(S∂) = √e    ·    S∂ = ½ nat',25,teal)
        if s['key']=='throat':
            geom=old['schwarzschild']
            label(d,(1310,469),f"|Eₜ| {geom['residual_Et']:.2e}   |Eᵣ| {geom['residual_Er']:.2e}",22,teal,'consola')
        if s['key']=='spin':
            label(d,(1310,469),f"ε helicity = {old['spin2']['helicity_resid_max']:.2e}",22,teal,'consola')
    else:
        label(d,(1310,337),s['status']+'   RAMOS 4 E 6',23,gold,'consola')
        wrap(d,(1310,404),'Modelo de erros publicado e Cefeidas livres, lado a lado.',540,38,white,'georgia')
        wrap(d,(1310,606),s['formula'],540,35,teal)
    d.line((58,842,1862,842),fill=rule,width=2)
    wrap(d,(58,862),s['note'],1740,30)
    if s['key']=='hubble': snippet='rodada_v411_stdout.txt  ·  L1848  ·  H0DN × BG1'
    else: snippet=s['source']
    label(d,(58,1006),snippet[:117],21,muted,'consola')
    for j in range(len(scenes[film])):
        a=58+j*1804//len(scenes[film]); b=58+(j+1)*1804//len(scenes[film])-6
        d.rectangle((a,1061,b,1065),fill=teal if j<=i else rule)
    return im
def chart(key,p):
    # p follows editorial time; the plotted abscissa is printed on every frame.
    p=max(0,min(1,(p-.08)/.82))
    if key in ('modular','sheet','boundary'):
        p=p/.8 if p<.4 else (.5 if p<=.6 else (p-.2)/.8)
    sz=(1216,512) if key=='hubble' else (554,300)
    im=Image.new('RGB',sz,bg); d=ImageDraw.Draw(im)
    if key=='hubble':
        x=lambda v:190+(v+1)*116
        for v in range(-1,8):
            d.line((x(v),76,x(v),404),fill=rule,width=1); label(d,(x(v)-8,418),str(v),22,muted,'consola')
        d.line((x(5),72,x(5),404),fill=gold,width=2);label(d,(x(5)-34,30),'5σ',26,gold)
        for j,(name,v,k) in enumerate([('Publicado',nums[0],nums[1]),('Cefeidas livres',nums[2],nums[3])]):
            y=128+178*j;label(d,(8,y-34),name,24,white,'segoeuib')
            for n,dy,c in ((v,0,teal),(k,42,gold)):
                xx=x(n);d.line((x(0),y+dy,xx,y+dy),fill=c,width=5)
                d.ellipse((xx-8,y+dy-8,xx+8,y+dy+8),fill=c)
                label(d,(xx+12,y+dy-22),num(n)+'σ',25,c,'consola')
        label(d,(196,467),'●  Contra o nulo',23,teal);label(d,(495,467),'●  Contra a lei K',23,gold);return im
    if key=='light':
        # Two conjugations. Interpolation is a drawing of the reversal, not a physical trajectory.
        phase=0 if p<.12 else min(1,(p-.12)/.25) if p<.58 else max(0,1-(p-.58)/.26)
        for j in range(9):
            x0=46+j*57; y0=125+35*math.sin(j*.75)
            v=math.cos(phase*math.pi); y1=y0-42*v
            d.line((x0,y0,x0,y1),fill=gold if phase>=.5 else teal,width=4)
            tip=1 if v>=0 else -1
            d.polygon([(x0,y1),(x0-6,y1+10*tip),(x0+6,y1+10*tip)],fill=gold if phase>=.5 else teal)
        label(d,(26,222),'+K      →      JKJ = −K      →      +K',26,white,'consola')
        return im
    if key in ('one','identity','horizon','einstein'):
        seq={'one':('echo 1','um.py','ω(I) = 1'),'identity':('I','J²','I'),'light':('+K','−K','+K'),'horizon':('dA','dS','δQ'),'einstein':('dA','dS','δQ')}[key]
        for j,word in enumerate(seq):
            x=73+203*j;y=130;c=(gold if j==1 else teal) if p>=j*.45 else muted
            if j<2:d.line((x+47,y,x+151,y),fill=rule,width=4)
            d.ellipse((x-45,y-45,x+45,y+45),outline=c,width=4)
            if key=='light':
                sig=1 if j!=1 else -1;d.line((x-28*sig,y,x+28*sig,y),fill=c,width=5);d.polygon([(x+29*sig,y),(x+13*sig,y-11),(x+13*sig,y+11)],fill=c)
            else: d.ellipse((x-7,y-7,x+7,y+7),fill=c)
            label(d,(x-47,y+63),word,25,c,'consola')
        return im
    if key in ('gravity','transport'):
        if .47 <= p <= .77:
            torsion=re.search(r'obs/t=([\d.]+) vs \|\|Delta_K\|\|=([\d.]+)',lines[1912])
            observed,jump=map(float,torsion.groups())
            label(d,(9,8),'Torção de colagem  /  Gluing torsion',24,white)
            for idx,(name,value,col) in enumerate((('obs / t',observed,teal),('‖ΔK‖',jump,gold))):
                y=74+78*idx
                label(d,(10,y),name,21,muted,'consola')
                d.line((122,y+18,122+value*815,y+18),fill=col,width=6)
                label(d,(408,y),f'{value:.5f}',21,col,'consola')
            label(d,(9,236),'[REAL]   E8 · v411 · L1913',22,muted,'consola')
            return im
        pts=old['solder']['path'];xs=[q[0] for q in pts]+[1];ys=[q[1] for q in pts]+[0]
        def mappt(q): return (32+(q[0]-min(xs))/(max(xs)-min(xs))*450,205-(q[1]-min(ys))/(max(ys)-min(ys))*167)
        points=[mappt([1,0])]+list(map(mappt,pts))
        d.line(points,fill=rule,width=3); a=max(2,int(p*(len(points)-1))+1)
        d.line(points[:a],fill=teal,width=5);x,y=points[min(len(points),a)-1]; d.ellipse((x-7,y-7,x+7,y+7),fill=gold)
        if p>=.97: d.line((points[-1],points[0]),fill=gold,width=4)
        label(d,(9,236),'Vetor transportado · exemplo da montagem',22,muted);return im
    if key=='nature':
        for j,(title,z) in enumerate([('z disc.',old['nature']['z_disc_calibrado']),('z TGL',old['nature']['z_delta_calibrado'])]):
            y=64+j*97;label(d,(2,y-35),title+'   '+num(z)+'σ',24,white,'consola');d.line((144,y+18,144+z*60,y+18),fill=teal if j==0 else gold,width=5)
        d.line((444,35,444,195),fill=muted,width=2);label(d,(426,200),'5σ',23,muted)
        label(d,(2,254),'p unilateral 4,4 × 10⁻⁶  ·  Fase 9',22,muted);return im
    functions={
        'boundary':(lambda u:[u,1-u],(0,1),'x','1 − x'),
        'mirror':(lambda u:[math.sin(u*math.asin(math.sqrt(beta)))**2],(0,beta),'θ / θ máx.','reflexão'),
        'modular':(lambda u:[math.tanh((u*12-6)/2)],(-1,1),'κ  de −6 a +6','q(κ)'),
        'sheet':(lambda u:[.25/math.cosh((u*12-6)/2)**2],(0,.25),'κ  de −6 a +6','ρ(κ)'),
        'spin':(lambda u:[math.cos(4*math.pi*u),math.sin(4*math.pi*u)],(-1,1),'θ  de 0 a 2π','h₊  /  h×'),
        'throat':(lambda u:[1-1/(5-3.99*u)],(0,1),'r / rₛ  de 5 a 1,01','A / C')}
    f,(lo,hi),axis,name=functions[key];xx=lambda u:54+u*474;yy=lambda v:205-155*(v-lo)/(hi-lo)
    for v in (lo,(lo+hi)/2,hi):
        d.line((48,yy(v),536,yy(v)),fill=rule,width=2)
        label(d,(0,yy(v)-14),f'{v:.2g}',16,muted,'consola')
    for j,val in enumerate(f(p)):
        points=[(xx(u/160),yy(f(u/160)[j])) for u in range(161)]
        d.line(points,fill=rule,width=3);d.line(points[:max(2,int(p*160)+1)],fill=(teal,gold)[j],width=4)
        x,y=xx(p),yy(val);d.ellipse((x-6,y-6,x+6,y+6),fill=(teal,gold)[j])
    label(d,(54,224),axis,21,muted);label(d,(54,256),name+'   '+ '  /  '.join(f'{v:.4f}' for v in f(p)),22,white,'consola')
    return im
def make_scene(task,force=False):
    film,i,s=task;key=s['key'];dur=int(s['end']-s['start']); stem=f'f{film}_{i:02d}';folder=T/stem;folder.mkdir(exist_ok=True)
    dest=T/(stem+'.mp4')
    if dest.exists() and not force: return
    plate(film,i,s).save(folder/'plate.png')
    for a in range(97):
        chart(key,a/96).save(folder/f'chart{a:03d}.png',compress_level=2)
    args=['-loop','1','-framerate','24','-i',folder/'plate.png','-framerate',f'96/{dur}','-i',folder/'chart%03d.png']
    if key=='hubble':
        graph='[0:v][1:v]overlay=58:309,format=yuv420p'
    else:
        args+=['-ss',s['start']/2,'-threads','3','-i',V/f'render/filme{film}_1080p.mp4']
        graph='[2:v]crop=1664:684:128:274,setpts=2*(PTS-STARTPTS),fps=24,scale=1216:500,setsar=1[art];[0:v][art]overlay=58:321[b];[b][1:v]overlay=1310:523,format=yuv420p'
    args+=['-filter_complex_threads','3','-filter_complex',graph,'-t',dur,'-an','-threads','4','-c:v','libx264','-preset','veryfast','-crf','19','-g','48','-pix_fmt','yuv420p',folder/'part.mp4']
    run(args,stem);(folder/'part.mp4').replace(dest);print(stem,'complete',flush=True)
def assemble(film):
    files=[f'f{film}_{i:02d}.mp4' for i in range(len(scenes[film]))]
    li=T/f'film{film}.ffconcat';li.write_text('\n'.join("file '"+f+"'" for f in files),encoding='ascii')
    run(['-f','concat','-safe','0','-i',li,'-c','copy',T/f'f{film}_1080.mp4'],f'concat{film}')
    if not EN:
        run(['-ss','8','-i',T/f'f{film}_1080.mp4','-frames:v','1','-q:v','2',render/f'filme{film}_poster.jpg'],f'poster{film}')
def loops():
    for width in (640,960):
        target='190k' if width==640 else '400k'
        dest=render/f'filme1_loop_titulo_{width}x{width*9//16}.webm'
        staged=T/dest.name
        run(['-i',V/'render/filme1_loop_titulo.webm','-vf',f'scale={width}:-2','-an','-c:v','libvpx-vp9','-deadline','good','-cpu-used','4','-crf','34','-b:v',target,'-row-mt','1','-threads','5',staged],f'loop{width}')
        assert staged.stat().st_size < (V/'render/filme1_loop_titulo.webm').stat().st_size
        staged.replace(dest)
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        tasks=[(f,i,s) for f in (1,2) for i,s in enumerate(scenes[f])]
        list(pool.map(make_scene,tasks))
    for film in (1,2):assemble(film)
    if not EN: loops()

