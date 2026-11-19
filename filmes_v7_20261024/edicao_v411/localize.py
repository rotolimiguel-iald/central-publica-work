"""English lettering for the international master."""
TEXT={
'O Um é posto':'The One is posited',
'A fronteira encontra o meio':'Where the boundary meets itself',
'O peso da reflexão':'The weight of reflection',
'No centro do fluxo':'At the centre of the flow',
'A luz e seu espelho':'Light and its mirror',
'Quando a ordem deixa uma marca':'When order leaves a trace',
'Calor na fronteira':'Heat at the boundary',
'O retorno à identidade':'The return to identity',
'O primeiro teste calibrado':'The calibrated test',
'A densidade do modo zero':'The density of the zero mode',
'A memória do circuito':'What a loop remembers',
'A garganta gravitacional':'Into the gravitational throat',
'Dois giros de fase':'Two turns of phase',
'O coeficiente de Einstein':'The Einstein coefficient',
'Uma razão, duas leituras':'One ratio, two readings',
'TGL   /   O UM SE INSCREVENDO':'TGL   /   THE ONE INSCRIBING ITSELF',
'TGL   /   DA INSCRIÇÃO À CURVATURA':'TGL   /   FROM INSCRIPTION TO CURVATURE',
'CAMPO GEOMÉTRICO    /    VISUALIZAÇÃO [ONTO]':'GEOMETRIC FIELD    /    VISUAL INTERPRETATION [ONTO]',
'RAZÃO DE HUBBLE    /    DESVIOS EM SIGMA':'HUBBLE RATIO    /    DEVIATIONS IN SIGMA',
'O observador inscreve o 1 no comando. O estado atribui à identidade exatamente esse valor.':'The observer enters the number one at the command line. The state assigns that value to the identity operator.',
'Siga o encontro das duas retas. Na fronteira autoconjugada, a meia-nat determina o radical entrópico.':'Follow the two lines to their intersection. At the self-conjugate boundary, exponentiating half a nat gives the square root of Euler’s number.',
'A constante da estrutura fina multiplica a raiz quadrada do número de Euler. No ângulo de leitura, a parcela refletida chega a beta.':'The fine-structure constant multiplies the square root of Euler’s number. At the projection angle, the reflected fraction reaches the coupling rate beta.',
'No centro, a polarização térmica muda de sinal. O gerador anula o estado de referência. Aqui se vê um modo zero.':'Thermal polarization changes sign at the centre. The generator annihilates the reference state, revealing a zero mode.',
'A conjugação inverte a orientação do gradiente. Acompanhe a seta âmbar na volta até a orientação inicial.':'Conjugation reverses the gradient. Follow the amber reflection until the two applications of the mirror restore the initial orientation.',
'Permutar os dois transportes deixa uma rotação. O desvio ao fechar o pequeno circuito dá uma leitura local da curvatura.':'Exchanging the order of the two transports leaves a rotation. Closing a small loop reveals a local measure of curvature.',
'Com as hipóteses de traço, lacuna espectral, coframe e Clausius, a relação local fixa o coeficiente de Einstein.':'Given the trace and spectral-gap hypotheses, a coframe and the Clausius relation, the local identity fixes the Einstein coefficient.',
'Fase 9. Probabilidade unilateral de 4,4 × 10⁻⁶. O desvio calibrado da TGL é −1,48σ. O teste usou centros públicos.':'Phase 9. The one-sided probability is 4.4 × 10⁻⁶. The calibrated TGL deviation is −1.48σ. The central values used by the test were public.',
'Varra a coordenada modular. A densidade atinge o máximo no centro e decai nas duas caudas. A integral em toda a reta vale um.':'Scan the modular coordinate. Density peaks at the centre and falls in both tails. Its integral over the whole line equals one.',
'A solda liga as mudanças de referencial à geometria. Percorra o laço e observe a diferença entre o vetor inicial e o transportado.':'Soldering ties changes of frame to geometry. Trace the loop and compare the initial vector with the transported vector.',
'No exterior estático e esférico, aproxime-se do raio do horizonte. O fator temporal diminui enquanto a representação óptica se estreita.':'Approach the horizon from the static, spherical exterior. The temporal metric coefficient falls as the optical representation narrows.',
'Um giro do referencial produz duas voltas na fase do tensor. As curvas mostram as duas componentes da polarização.':'One turn of the frame produces two turns of tensor phase. The curves show the two components of polarization.',
'A temperatura de Unruh e a entropia por área dão o coeficiente geométrico, sob normalização de Planck e as hipóteses do contrato.':'Unruh temperature and entropy per area yield the geometric coefficient under the Planck normalization and the stated assumptions.',
'Retrodição sem ajuste. Emenda posterior à guarda. Teste não cego. A leitura depende do modelo de erros. O gate permanece no estado da base.':'Retro­diction without fitting. Post-guard amendment. Non-blind test. The reading depends on the error model. The gate retains its baseline state.',
'[REAL]   RAMOS 4 E 6':'[REAL]   BRANCHES 4 AND 6',
'Modelo de erros publicado e Cefeidas livres, lado a lado.':'The published error model and free Cepheids, side by side.',
'Publicado':'Published model','Cefeidas livres':'Free Cepheids',
'●  Contra o nulo':'●  Against the null','●  Contra a lei K':'●  Against the law K',
'Vetor transportado · exemplo da montagem':'Transported vector · illustrative circuit',
'p unilateral 4,4 × 10⁻⁶  ·  Fase 9':'one-sided p = 4.4 × 10⁻⁶  ·  Phase 9',
'κ  de −6 a +6':'κ  from −6 to +6','θ  de 0 a 2π':'θ  from 0 to 2π','r / rₛ  de 5 a 1,01':'r / rₛ  from 5 to 1.01','zero modular':'modular zero','Inscrição geométrica':'Geometric inscription',
}
def translate(s):
    import re
    if s.startswith('A escada da rodada registra '):
        n=re.search(r'\d+',s)[0]
        return f'The sealed run records {n} clean theorems out of {n}. Each mark refers to that run.'
    if s in TEXT: return TEXT[s]
    if '  /  ' in s and not s.startswith(('TGL','CAMPO','RAZÃO','GEOMETRIC','HUBBLE')) and len(s.split('  /  '))==2:
        if any(c.isalpha() for c in s.split('  /  ')[-1]) and not s.startswith('h₊'):return s.split('  /  ')[-1].strip()
    return s.replace('reflexão','reflected').replace(' máx.',' max.').replace(' de ',' of ') if s.startswith(('reflexão','θ /','v411')) else s

