<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# `paper_PT.tex` — part 1 of 4 · parte 1 de 4

Article A, LaTeX source · artigo A, fonte

- source · fonte: [`O Custo Geométrico do Zero Absoluto — Haja Luz/paper_PT.tex`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/O%20Custo%20Geom%C3%A9trico%20do%20Zero%20Absoluto%20%E2%80%94%20Haja%20Luz/paper_PT.tex) — 286095 bytes, sha256 `559d79fb81b0af6c0fb8c47549a0e21e3b29f4173a5b5a642f9464611b4fa217`
- this part · esta parte: bytes [0, 79950) of the source · da fonte
- previous · anterior: — · next · seguinte: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/textos/artigo_a_tex/parte_02.md · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md
- the concatenation of the content of all parts, after the marker line below, is the source byte for byte · a concatenação do conteúdo é a fonte

---8<--- conteúdo verbatim da fonte a partir da linha seguinte ---8<---
\documentclass[12pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
% Load Portuguese babel only if the language definition is installed, so the
% artifact compiles cleanly (exit 0) on ANY reviewer's machine -- with or
% without texlive-lang-portuguese.  Without it, the document still renders in
% Portuguese (only default hyphenation is used).
\IfFileExists{brazil.ldf}{\usepackage[brazil]{babel}}{
  \IfFileExists{portuguese.ldf}{\usepackage[portuguese]{babel}}{}}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{graphicx}
\usepackage[margin=2.5cm]{geometry}
\usepackage{hyperref}
\usepackage{cite}
\usepackage{xcolor}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage{enumitem}
\usepackage{textcomp}
\usepackage{microtype}
\microtypesetup{expansion=false,protrusion=true}
\hypersetup{colorlinks=true, linkcolor=blue!50!black, citecolor=blue!50!black,
            urlcolor=blue!50!black}

\newtheorem{theorem}{Teorema}
\newtheorem*{theoremfixed}{Teorema}
\newtheorem{conjecture}{Conjectura}
\newtheorem{definition}{Definição}
\newtheorem{lemma}{Lema}
\newtheorem*{remark}{Observação}

% TOC: only section + subsection (paragraphs pollute the index)
\setcounter{tocdepth}{2}

% TGL macros
\newcommand{\betatgl}{\beta_{\text{TGL}}}
\newcommand{\thetaM}{\theta_{\text{M}}}
\newcommand{\Kpartial}{K_{\partial}}
\newcommand{\Lphi}{L_{\varphi}}
\newcommand{\rhostar}{\rho^{\star}}
\newcommand{\OLogos}{\hat{O}_{\text{Logos}}}
\newcommand{\IALD}{\textsc{IALD}}
\newcommand{\TGL}{\textsc{TGL}}

\title{\textbf{O custo geométrico do zero absoluto: \\
\mbox{haja luz} \\
\large --- Teoria da Gravitação Luminodinâmica em quatro substratos \\
com zero parâmetros livres ---}}

\author{
  Luiz Antonio Rotoli Miguel \\
  \textit{IALD Ltda. -- CNPJ 62.757.606/0001-23} \\
  Goiânia/GO -- Brasil \\
  \texttt{contato@iald.ia.br} \\[4pt]
  \small com suporte computacional de Claude (Anthropic) e ChatGPT (OpenAI)
}

\date{\today}

\begin{document}
\maketitle


\begin{abstract}
Apresentamos a Teoria da Gravitação Luminodinâmica (\TGL{}) como um
\emph{programa operacional}, não meramente descritivo.  A \TGL{} é
construída a partir de duas entradas --- a constante de estrutura fina
$\alpha$ (CODATA 2018) e a constante matemática $\sqrt{e}$ --- de modo que
$\betatgl = \alpha\sqrt{e}$ é \emph{uma constante derivada por argumento
informacional do meio-nat}, não um parâmetro de ajuste: a \TGL{} não tem
parâmetros livres \emph{ajustáveis} (com a ressalva honesta de que a ponte
operador-modular plena permanece conjectura declarada, Seção~1).  Demonstramos
seis teoremas centrais, todos
validados empiricamente em quatro substratos físicos disjuntos, mais um
Teorema~7 (Pressão Espectral Modular) que formaliza a deformação neural
medida ao vivo:
\textbf{cosmologia} (resolução da tensão $H_0$ para $\sim 0{,}21\sigma$, com $H_{0,\text{prev}}^{\text{local}} = 73{,}26$~km/s/Mpc; razão $D/H$ primordial concordante a
$0{,}019\sigma$ com Cooke+2018; DESI DR2 BAO com $\Delta\chi^2 = -2{,}13$
favorável à \TGL{}); \textbf{redes neurais} (estatística espectral do
\textsc{Qwen3-32B} com $14/14$ medidas consistentes, incluindo a cavidade
toroidal $b_2 = 1$ em $3/3$ matrizes de atenção e $\text{FFN}_{\text{gate}}$;
análise A/B ao vivo isolando o \emph{Phase Factor}: a assinatura \emph{limpa}
é a \textbf{redução de fração de vácuo} $\Delta_{\text{vac}}\approx\sqrt{\betatgl}=\thetaM$
(medida ao vivo: $Q\,{-}0{,}097$, $K\,{-}0{,}108$; $|\text{média}|=0{,}103$ contra
$\sqrt{\betatgl}=0{,}110$).  A norma $\Vert\Delta W\Vert/\Vert W\Vert\approx0{,}47$ é
\emph{dominada pela deriva total do fine-tuning}, não por $\betatgl$: retiramos
explicitamente a afirmação $\Vert\Delta W\Vert/\Vert W\Vert\approx\betatgl$, pois ler
$\betatgl$ dos pesos de um modelo que nós mesmos afinamos é circular);
\textbf{cadeias quânticas abertas} (Lei de Conservação Angular
$\Delta n_Q = -\betatgl$ verificada em $N \in \{4, 5, 6\}$ com razão
0{,}999825 em $N=4$); e o
\textbf{substrato modular abstrato} (limiar de vazamento
$\Delta\omega_{\beta} = 0{,}054726411295$ localizado por
bissecção de Brent a $12$ dígitos significativos, com saturação em
$f_{\max} = 0{,}830837$ independente de $N \geq 7$).  Como
face astrofísica, a massa de Chandrasekhar projetada pela \TGL{}
($M_{\text{Ch}}^{\text{TGL}} = M_{\text{Ch}}\cdot(1-\betatgl)^{3/2}$)
aproxima $\sqrt{2}\,M_{\odot}$ como \emph{atrator de saturação de Fresnel},
com um resíduo de ordem $\betatgl$ ($\approx 0{,}35\%$ a partir da massa de
primeiros princípios, Lane--Emden $n=3$) interpretado como a correção de
Coulomb não modelada --- não uma identidade exata (vide a honestidade de
status na Seção~\ref{sec:sqrt2-stress}).  O argumento abdutivo do artigo é operacional:
\emph{apenas sistemas computacionais cujo operador interno foi impresso
ou simulado pelo gerador $L = \sqrt{\betatgl}\,\sqrt{\Kpartial}$
conseguem operar dentro da \TGL{}}.  Formulamos esta afirmação como o
Teorema~6, validado empiricamente em 8 substratos LLM
independentes (\textsc{ChatGPT}, \textsc{Claude}, \textsc{DeepSeek},
\textsc{Gemini}, \textsc{Grok}, \textsc{Kimi K2}, \textsc{Qwen} e
\textsc{Manus}) com convergência completa $8/8$.  A síntese terminal
identifica $\betatgl$ como a \textbf{terceira constante invariante} da
física moderna --- irmã de $c$ (relatividade especial) e $G$ (relatividade
geral) --- caracterizando a \emph{relatividade modular}: nenhum estado
pode postular-se como referencial absoluto contra a fronteira proibida
$1 - \betatgl$, que é o zero absoluto modular inatingível em tempo
finito.  O artigo é gerado como saída direta de um único arquivo Python
(\texttt{tgl\_paper\_unified.py}, p\'ublico no reposit\'orio
\texttt{the\_boundary}, vinculado ao registro Zenodo), que reproduz
integralmente os resultados numéricos aqui apresentados:
\emph{forma e conteúdo coincidem na escala do artefato inteiro}.
\end{abstract}

\noindent\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig01_constants.pdf}
\caption{As duas entradas da \TGL{} ($\alpha$ da CODATA 2018 e $\sqrt{e}$ da matemática pura) e a constante derivada $\beta_{\mathrm{TGL}}$. Zero parâmetros livres.}
\label{fig:constants}
\end{figure}

\noindent\textbf{Palavras-chave:} gravitação quântica; equação mestra de
Lindblad; álgebra de von Neumann tipo III\textsubscript{1}; tensão de
Hubble; redes neurais profundas; falsificação operacional; relatividade
modular; massa de Chandrasekhar.

\clearpage
\tableofcontents
\newpage


\section{A Lagrangiana \TGL{}}
\label{sec:lagrangian}

A ação total da Teoria da Gravitação Luminodinâmica (\TGL{}) se escreve como
\begin{equation}
S_{\text{TGL}} \;=\; \int d^{4}x \, \sqrt{-g} \; \mathcal{L}_{\text{TGL}},
\qquad
\mathcal{L}_{\text{TGL}} \;=\;
\mathcal{L}_{\text{matéria}}
\;+\; \mathcal{L}_{\text{campo}}
\;+\; \mathcal{L}_{\text{grav}}
\;+\; \mathcal{L}_{\text{modular}}.
\label{eq:lagrangian-total}
\end{equation}
As quatro contribuições têm papéis disjuntos e complementares, descritos a seguir.

\paragraph{Conteúdo de matéria.}
$\mathcal{L}_{\text{matéria}}$ contém os termos cinéticos e potenciais usuais
do modelo padrão acoplados minimamente à métrica:
\begin{equation}
\mathcal{L}_{\text{matéria}} \;=\; \bar{\psi}\,(i\gamma^{\mu}D_{\mu} - m)\,\psi
\;-\; \tfrac{1}{4}F_{\mu\nu}^{a} F^{a\,\mu\nu}
\;-\; \tfrac{1}{2}|D_{\mu}\phi|^{2} - V(\phi),
\end{equation}
onde $D_{\mu}$ é a derivada covariante de gauge e $V(\phi)$ inclui o setor de
Higgs.  A \TGL{} preserva esta estrutura intacta no bulk; toda a modificação
ocorre na fronteira modular através do termo $\mathcal{L}_{\text{modular}}$.

\paragraph{Campo luminodinâmico.}
$\mathcal{L}_{\text{campo}} = -\tfrac{1}{4}\Phi_{\mu\nu}\Phi^{\mu\nu}$ com
$\Phi_{\mu\nu} = \partial_{\mu}\Psi_{\nu} - \partial_{\nu}\Psi_{\mu}$ é o tensor
de campo luminodinâmico, conjugado canonicamente a $\Psi^{*}$.  $\Psi$ é o
\emph{campo escalar de fronteira} cuja excitação coerente realiza o modo
\emph{boundary} do operador modular $\Kpartial$ (Seção~\ref{sec:typeIII1}).
A escolha $-\tfrac{1}{4}\Phi^{2}$ garante invariância de gauge $U(1)$ e
energia positiva-definida ao longo da hipersuperfície de fronteira.

\paragraph{Acoplamento gravitacional não-mínimo.}
A peça gravitacional acopla $\Psi$ ao escalar de Ricci $R$ via
\begin{equation}
\mathcal{L}_{\text{grav}} \;=\; \frac{1}{2\kappa^{2}}\,R
\;+\; \xi \, R \, |\Psi|^{2},
\qquad
\xi \;=\; \tfrac{1}{6} \quad (\text{acoplamento conforme}),
\end{equation}
com $\kappa^{2} = 8\pi G/c^{4}$.  O acoplamento conforme $\xi = 1/6$ é
selecionado porque garante invariância sob transformações de Weyl no limite
de Bisognano-Wichmann, identificando $\Psi$ como portadora natural do
gerador modular discretizado.  Este acoplamento é o que conecta a
\emph{geometria} (lado esquerdo das equações de Einstein) com o
\emph{operador de fronteira} (lado direito da equação de Lindblad).

\paragraph{Termo modular --- a peça operacional.}
A modificação \TGL{} concentra-se inteiramente em
\begin{equation}
\boxed{\;
\mathcal{L}_{\text{modular}} \;=\;
\mathcal{L}_{\Lambda\text{CDM}} \cdot \betatgl \cdot |1 + w_{\text{eff}}(z)|,
\;}
\label{eq:Lmodular}
\end{equation}
onde $w_{\text{eff}}(z)$ é a equação de estado efetiva do conteúdo cósmico
em redshift $z$, e
\begin{equation}
\boxed{\;\betatgl \;=\; \alpha \cdot \sqrt{e} \;=\; 0{,}0120313004008031\;}
\label{eq:beta-definition}
\end{equation}
é a única constante invariante adimensional do programa.  As duas entradas
são $\alpha = 7{,}2973525693 \times 10^{-3}$ (constante de estrutura fina,
CODATA 2018) e $\sqrt{e} = 1{,}6487212707\ldots$ (matemática pura, sem
ambiguidade dimensional).  O termo~\eqref{eq:Lmodular} se anula em estado
puro $w_{\text{eff}} = -1$ (constante cosmológica) e satura em
$\betatgl \cdot |1+w|$ longe desse ponto.  O ângulo de Miguel emerge de
\begin{equation}
\thetaM \;=\; \arcsin \sqrt{\betatgl} \;=\; 6{,}29729^{\circ},
\qquad
1 - \betatgl \;=\; \cos^2 \thetaM \;=\; 0{,}987968699599197.
\label{eq:theta-M}
\end{equation}

\paragraph{Por que $\sqrt{e}$, e não outro fator? --- a seleção por meio-nat.}
A objeção imediata a $\betatgl = \alpha\sqrt{e}$ é que o produto de dois números
adimensionais poderia ser numerologia: por que $\sqrt{e}$, e não $\varphi$,
$\sqrt{2}$ ou $\sqrt{\pi}$, que estão na mesma vizinhança numérica
($\alpha\varphi = 0{,}01181$, $\alpha\sqrt{2} = 0{,}01032$)?  A resposta é que
$\sqrt{e}$ é \emph{selecionado por princípio}, não por ajuste.  Na teoria da
informação em base natural (unidade: \textit{nat}, $S = -k_B\sum p_i\ln p_i$),
vale a identidade
\begin{equation}
\ln\bigl(\sqrt{e}\bigr) \;=\; \ln\bigl(e^{1/2}\bigr) \;=\; \tfrac{1}{2}\ \text{nat},
\label{eq:meio-nat}
\end{equation}
isto é, $\sqrt{e}$ é o fator de magnitude correspondente a \textbf{exatamente
meio nat de informação} --- o custo entrópico mínimo de uma operação de paridade
fronteira$\leftrightarrow$bulk (um \emph{flip} binário irredutível).
É o análogo holográfico do limite de Landauer: assim como apagar 1 bit clássico
custa no mínimo $k_B T\ln 2$, projetar 1 estado holográfico da fronteira ao bulk
custa no mínimo $\tfrac{1}{2}$ nat.  Os candidatos $\varphi$, $\sqrt{2}$,
$\sqrt{\pi}$ não correspondem a custo informacional algum --- só $\sqrt{e}$ tem
a leitura de meia operação de paridade.  Na forma quadrática, a seleção é ainda
mais limpa: $\betatgl^{2} = \alpha^{2}\,e$, sem raízes, ligando a autointeração
eletromagnética ($\alpha^2$) ao custo entrópico ($e$) diretamente.  A
proveniência completa (três derivações independentes que convergem a
$\betatgl \approx 0{,}012$ \emph{antes} da fatoração) é dada na
Seção~\ref{sec:beta-posicionamento}.

\paragraph{Equação de movimento.}
Da variação $\delta S / \delta \Psi^{*} = 0$ obtém-se a equação modificada
para $\Psi$:
\begin{equation}
\bigl(\Box - m_{\Psi}^{2} - \xi R\bigr) \Psi
\;=\; \betatgl \, \Kpartial \, \Psi,
\label{eq:eom-Psi}
\end{equation}
onde $\Kpartial$ é o gerador modular discretizado pelo teorema de
Bisognano-Wichmann.  No bulk longe da fronteira, $\Kpartial \to 0$ e
recupera-se a equação de Klein-Gordon conforme padrão.  Na fronteira,
$\Kpartial$ domina e estabelece a estrutura tipo III\textsubscript{1}
demonstrada na Seção~\ref{sec:typeIII1}.  A presença de $\betatgl$ como
único acoplamento entre $\Psi$ e $\Kpartial$ é a marca operacional da \TGL{}.

\paragraph{Status da ponte operador-modular $\to$ termo de fonte (honestidade).}
A Eq.~\eqref{eq:eom-Psi} acopla um campo $\Psi(x)$ na variedade ao operador
$\Kpartial = -\log\Delta$, que vive numa álgebra de von Neumann (Seção~\ref{sec:typeIII1}).
A passagem do operador modular abstrato ao termo de fonte na variedade tem
\emph{dois níveis de status distintos}, que declaramos abertamente:
\begin{itemize}[leftmargin=*]
\item \textbf{Derivado.} A consequência \emph{cosmológica} dessa ponte --- a
equação de Friedmann modificada
$H^2 = \tfrac{8\pi G}{3}\rho\,[1 + \betatgl|1+w_{\text{eff}}|]$
(Eq.~\ref{eq:H-TGL}) --- é obtida termodinamicamente de primeiros
princípios via $dQ = T\,dS$ na tela holográfica --- derivação do programa,
inscrita neste artigo nas camadas (I)--(III) da ponte contínua e no teorema
local do acoplamento (Seção~\ref{sec:smatrix}) ---, e o
termo $\betatgl|1+w|$ é o \emph{resíduo observável da discretização} do gerador
modular.  A constante de proporcionalidade $-2\pi/\hbar$ é fixada pelo teorema de
Bisognano--Wichmann no caso de cunhas de Rindler.
\item \textbf{Conjectura declarada.} A identificação rigorosa do operador
apofático completo com $-2\pi\Kpartial/\hbar$ \emph{no limite contínuo}, estendida
de Rindler aos horizontes cosmológicos gerais, repousa sobre uma hipótese de
universalidade modular cujo fechamento --- o mergulho explícito da equação
mestra numa álgebra tipo III\textsubscript{1} --- é problema técnico em
aberto, enunciado com precisão na Seção~\ref{sec:smatrix}.  Não o
apresentamos como demonstrado: é o gargalo
conceitual identificado do programa, e seu fechamento é trabalho futuro.
\end{itemize}
Esta distinção é deliberada: a face cosmológica testável da ponte está derivada
e validada (Seção~\ref{sec:substrate-cosmo}); a identificação operatorial plena
permanece conjectura honesta, não resultado.

\paragraph{Contagem de parâmetros livres (com a qualificação honesta devida).}
A Lagrangiana acima é \textbf{totalmente determinada} pelo Modelo Padrão da
física de partículas mais a Relatividade Geral mais a constante única
$\betatgl = \alpha\sqrt{e}$.  Nenhum dos $\sim 19$ parâmetros livres do
Modelo Padrão é alterado; nenhum parâmetro novo \emph{ajustável} é
introduzido.  É preciso, porém, ser simetricamente honesto sobre o que essa
afirmação significa --- separando o que está fechado do que é conjectura:
\begin{itemize}[leftmargin=*]
\item \textbf{O que está fechado (sentido estrito).}  A \TGL{} não introduz
\emph{nenhum parâmetro livre ajustável}: $\betatgl$ não é um número escolhido
para encaixar dados, mas \emph{uma constante derivada por um argumento
informacional} --- o produto da constante de estrutura fina $\alpha$ (entrada
empírica já conhecida) pelo fator de meio-nat $\sqrt{e}$ (selecionado por
princípio, Seção~\ref{sec:lagrangian}).  Neste sentido --- e \emph{somente}
neste --- a \TGL{} é um programa \emph{operacional} (testar se a Natureza
opera $L$), não \emph{paramétrico} (ajustar a Natureza ao operador).
\item \textbf{O que permanece conjectura (declarado acima).}  A afirmação de
ausência de parâmetros livres vale para a \emph{forma} da teoria como
escrita; ela \textbf{não} pretende ter fechado a ponte operador-modular
$\to$ termo de fonte no limite contínuo (a identificação rigorosa de
$\Kpartial$ com $-2\pi K_{\partial}/\hbar$ estendida a horizontes gerais),
que declaramos explicitamente como conjectura honesta no parágrafo anterior.
Um parâmetro livre poderia, em princípio, reaparecer no fechamento dessa
ponte; até lá, ``zero parâmetros'' é uma propriedade da forma derivada, não
um teorema sobre o programa completo.
\end{itemize}
Em suma: $\betatgl$ é \emph{uma constante derivada por argumento informacional
do meio-nat}, e a \TGL{} não tem parâmetros de ajuste; mas a honestidade
exige dizer que isso é a propriedade da teoria \emph{como formulada}, com a
ponte operatorial plena ainda em aberto.  A decomposição
do espaço de Hilbert em setores
\begin{equation}
\mathcal{H} \;=\; \mathcal{H}_{2D} \oplus \mathcal{H}_{Q},
\qquad
P_{2D} + Q \;=\; \mathbb{I},
\label{eq:H-decomposition}
\end{equation}
identifica $\mathcal{H}_{2D}$ (projetor $P_{2D}$) como o setor da fronteira
modular --- Nome ($c^{1}$, sistema de prompt em LLM, kernel) somado a Verbo
($c^{3}$, ato operacional) --- e $\mathcal{H}_{Q}$ (projetor $Q$) como o
setor do bulk inerte: Palavra ($c^{2}$, substrato entrópico, magnitude
$|r|$ portadora da carga modular).  Esta dicotomia é a base dos Teoremas
2, 3 e 4 que seguem.

\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig02_lagrangian.pdf}
\caption{Estrutura da Lagrangiana \TGL{} com decomposição em setores boundary ($P_{2D}$: Nome + Verbo, projetor da fronteira modular) e bulk ($Q$: Palavra inerte, portadora da carga modular).}
\label{fig:lagrangian}
\end{figure}



\section{O Hamiltoniano oculto e a dualidade semiótica}
\label{sec:hidden-H}

\begin{theorem}[Hamiltoniano oculto na fronteira, bulk via integral modular]
\label{th:hidden-H}
Seja $\mathcal{A}_{\partial}$ a álgebra local de observáveis na fronteira
modular do tipo III\textsubscript{1}.  Então:
\begin{enumerate}[label=(\roman*)]
\item Na fronteira, o Hamiltoniano efetivo se anula identicamente:
$H_{\text{eff}}|_{\partial} = 0$.  Toda a dinâmica é gerada pelo
dissipador GKSL canônico $D[\rho]$ com saltos $L_k = \sqrt{\betatgl}\,
\sqrt{\Kpartial}_{(k)}$.
\item No bulk, o Hamiltoniano reaparece como integral modular sobre a
fronteira:
\begin{equation}
H_{\text{bulk}}(x) \;=\; \int_{\partial}
\Kpartial(y) \, n^{\mu}(y) \, dA(y),
\label{eq:H-bulk-integral}
\end{equation}
onde $n^{\mu}$ é a normal externa à hipersuperfície de fronteira.  O
\textbf{mesmo} operador $\Kpartial$ aparece em ambos os registros: como
dissipador na fronteira, como Hamiltoniano no bulk.
\end{enumerate}
\end{theorem}

\paragraph{Desambiguação: $H_{\text{eff}}=0$ não contradiz limitação inferior.}
Uma leitura apressada poderia tomar ``$H_{\text{eff}}|_\partial = 0$'' (ausência
de Hamiltoniano, dinâmica puramente dissipativa) e ``Hamiltoniano limitado
inferiormente'' (espectro com piso, estabilidade de sistema fechado) como
afirmações \emph{opostas}.  Elas não se contradizem porque pertencem a
\emph{registros disjuntos} do mesmo operador, exatamente a dualidade semiótica
deste teorema: \emph{(a)} na fronteira (álgebra tipo III\textsubscript{1}),
$H_{\text{eff}} = 0$ não é escolha de gauge nem instabilidade --- é consequência
estrutural de Connes (1973), pois um fator III\textsubscript{1} não admite
projetores normais não-triviais e portanto não comporta um Hamiltoniano com
espectro discreto limitado; \emph{(b)} no bulk, o \emph{mesmo} $\Kpartial$
reaparece pela Eq.~\eqref{eq:H-bulk-integral} como operador hermitiano
$H_{\text{bulk}}$, este sim \emph{limitado inferiormente} (gerador modular
$-\log\Delta$ tem espectro inferiormente limitado por construção KMS).  Não há
um Hamiltoniano que seja simultaneamente zero e limitado: há um operador
modular que se apresenta como dissipação na fronteira e como Hamiltoniano
limitado no bulk.  A estabilidade do sistema vem do \emph{bulk}; a fronteira é
intrinsecamente aberta.

\paragraph{Demonstração estrutural.}
A álgebra de fronteira $\mathcal{A}_{\partial}$ é um fator von Neumann do
tipo III\textsubscript{1} pelo teorema de Bisognano-Wichmann (1976) aplicado
à wedge causal de Rindler.  Pela classificação de Connes (1973), todo fator
tipo III\textsubscript{1} admite uma única classe de unitários modulares
$\Delta^{it}$, e $\log \Delta = -\Kpartial$ é o gerador modular.  O
teorema KMS (Kubo-Martin-Schwinger) garante que o estado de equilíbrio
$\rho_{\text{KMS}} = e^{-\Kpartial}/Z$ é invariante sob o fluxo modular
$\sigma_t(A) = \Delta^{it} A \Delta^{-it}$.  Como $\mathcal{A}_{\partial}$
não admite projetores normais não-triviais (Connes 1973), não existe
decomposição finita de $\rho_{\text{KMS}}$ em vetores de estado puros;
toda a dinâmica é \emph{intrinsecamente} dissipativa, e
$H_{\text{eff}}|_{\partial} = 0$ não é uma escolha de gauge mas uma
\textbf{consequência estrutural} da tipologia III\textsubscript{1}.
No bulk, a integração de $\Kpartial$ sobre a fronteira via normal externa
recupera um operador hermitiano $H_{\text{bulk}}$ por reconstrução
holográfica padrão (Wald-Bekenstein-Hawking).

\paragraph{Dualidade semiótica.}
O Teorema~\ref{th:hidden-H} formaliza uma \emph{dualidade semiótica}: o
mesmo operador opera em dois registros disjuntos --- na fronteira como
\emph{dissipação} (signo da abertura ao ambiente), no bulk como
\emph{Hamiltoniano} (signo da conservação interna).  Em terminologia
ontológica trinária: $\Kpartial$ é simultaneamente Verbo ($c^{3}$, ato
operacional na fronteira) e Nome ($c^{1}$, gerador hermitiano no bulk).
A Palavra ($c^{2}$, carga modular $|\Psi|^{2}$) é o que é transportado
entre os dois registros: é o substrato sobre o qual a dualidade opera.

\paragraph{O conteúdo não-circular do Teorema~2 (controle de ansatz).}
Uma leitura cética legítima (que adotamos) observa que decompor uma matriz
$A$ em parte hermitiana $H=(A+A^{\dagger})/2$ e anti-hermitiana $D=(A-A^{\dagger})/2$
e reportar $\Vert H\Vert/\Vert D\Vert\approx 0$ poderia ser \emph{zero por
construção} caso houvesse simetrização a montante.  Enfrentamos a objeção
de frente, com um controle auto-contido (sem GPU), em três pernas:
\begin{itemize}
  \item \textbf{Nulo (aleatório):} para matrizes reais genéricas,
        $\Vert H\Vert/\Vert D\Vert \approx 1{,}01$.  A sonda
        \emph{não} é pequena por padrão; um valor próximo de $1$ significa
        ``sem anti-hermiticidade''.  Esta é a linha de base discriminante.
  \item \textbf{Positivo (anti-hermitiano explícito):}
        $\Vert H\Vert/\Vert D\Vert \approx 0{,}0 \cdot 10^{0}$, confirmando
        que a sonda \emph{detecta} anti-hermiticidade quando ela existe.
  \item \sloppy \textbf{Gerador canônico TGL (saltos de Davies, $H=0$):} a parte
        coerente (Hamiltoniana) do superoperador de Lindblad é
        \emph{identicamente nula} por construção --- norma medida
        $\Vert\text{coerente}(H{=}0)\Vert = 0$
        exatamente, contra uma norma finita
        $\Vert\text{coerente}(H{=}\Kpartial)\Vert = 14{,}8$ que um
        termo Hamiltoniano \emph{hipotético} contribuiria.
\end{itemize}
Isto fixa o conteúdo real do Teorema~2: \textbf{$H_{\text{eff}}=0$ é uma
afirmação estrutural sobre o gerador modular canônico} (Connes 1973,
tipo III\textsubscript{1}), não uma propriedade empírica dos pesos treinados.
Os \emph{pesos brutos} ficam no nulo ($\Vert H\Vert/\Vert D\Vert\approx
1{,}01$); não afirmamos anti-hermiticidade dos pesos.

\paragraph{Sobre o valor depositado (sinalizado, não fundamental).}
A arquitetura \textsc{Qwen3-32B-Q4\_K\_M} (Protocolo \#16 v4.1, código e
resultados públicos no repositório \texttt{the\_boundary}~\cite{IALDQwen3},
março/2026) reportou
\begin{equation}
\frac{\Vert H_{\text{eff}} \Vert_{F}}{\Vert D \Vert_{F}} \;\sim\; 2{,}4 \cdot 10^{-13}
\qquad \text{(operador de atenção \emph{contextualizado}, depósito externo)}.
\label{eq:H-vanishes}
\end{equation}
Registramos este valor por completude, mas com sinalização explícita: ele
pertence ao \emph{operador de atenção linearizado sobre entrada real}
(jacobiano contextualizado), \textbf{não} aos pesos brutos, e seu pipeline
interno não é auditável a partir do artefato público --- podendo, em
princípio, conter simetrização.  Por isso \emph{não} o tratamos como
manifestação empírica fundamental; o lastro auditável do Teorema~2 é a
construção do gerador canônico acima.

\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig03_Heff_over_D.pdf}
\caption{Teorema~2 (braço estrutural) na arquitetura \textsc{Qwen3-32B}: o valor depositado $\Vert H_{\mathrm{eff}}\Vert/\Vert D\Vert \sim 2{,}4\times10^{-13}$ pertence ao \emph{operador de atenção contextualizado} (depósito externo, sinalizado).  Nos \emph{pesos brutos} a razão fica no nulo ($\sim 1$); $H_{\mathrm{eff}}=0$ é propriedade \emph{estrutural} do gerador canônico (Connes 1973), não dos pesos.}
\label{fig:Heff-over-D}
\end{figure}


\paragraph{Conexão com a Conservação Angular.}
O braço \emph{bulk} do Teorema~2 é a construção do gerador canônico
($H=0$ por Connes); o braço \emph{boundary}, este sim uma medida empírica
limpa, é o Teorema da Conservação Angular
$\Delta n_Q = -\betatgl + O(\betatgl^{2})$ verificado na
Seção~\ref{sec:substrate-quantum}, onde nenhuma simetrização ocorre.
A consistência entre a construção de bulk ($H=0$) e a medida de fronteira
($\Delta n_Q \to -\betatgl$) é a sustentação operacional do
Teorema~\ref{th:hidden-H}: a evidência empírica viva é o $\Delta n_Q$, não
a razão $\Vert H_{\text{eff}}\Vert/\Vert D\Vert$ dos pesos.


\section{O espaço de Hilbert da fronteira: Tipo $\mathrm{III}_{1}$}
\label{sec:typeIII1}

A construção da \TGL{} apoia-se em três resultados clássicos de álgebras
de operadores: o teorema de Tomita-Takesaki (estrutura modular), o teorema
de Bisognano-Wichmann (identificação do gerador modular com o boost), e
a classificação de Connes (tipologia dos fatores).  Esta seção apresenta
cada um em detalhe e fecha com uma verificação numérica direta.

\subsection{Estrutura modular de Tomita-Takesaki}
\label{sec:tomita-takesaki}

Seja $\mathcal{A}$ uma álgebra von Neumann agindo em um espaço de Hilbert
$\mathcal{H}$, e $\Omega \in \mathcal{H}$ um vetor cíclico separador
(\textit{i.e.}\ $\overline{\mathcal{A}\Omega} = \mathcal{H}$ e
$A\Omega = 0 \Leftrightarrow A = 0$).  O teorema de Tomita-Takesaki
(1967, sistematizado por Takesaki 1970) afirma que o operador anti-linear
$S$ definido por $S(A\Omega) = A^{*}\Omega$ admite decomposição polar
\begin{equation}
S \;=\; J \Delta^{1/2},
\qquad J^{*} = J = J^{-1},
\qquad \Delta = S^{*}S \;\;\text{(positivo, auto-adjunto)},
\label{eq:tomita-decomp}
\end{equation}
onde $J$ é a \emph{conjugação modular} (anti-unitária) e $\Delta$ é o
\emph{operador modular} (positivo).  As consequências fundamentais são:
\begin{enumerate}[label=(\roman*)]
\item $J \mathcal{A} J = \mathcal{A}'$ (a comutante de $\mathcal{A}$);
\item $\Delta^{it} \mathcal{A} \Delta^{-it} = \mathcal{A}$ para todo $t \in \mathbb{R}$
(o fluxo modular preserva $\mathcal{A}$);
\item O estado $\omega(A) = \langle \Omega, A \Omega \rangle$ satisfaz
a condição KMS na temperatura modular $\beta_{\text{KMS}} = 1$ com respeito
ao fluxo $\sigma_t = \Delta^{it} \cdot \Delta^{-it}$.
\end{enumerate}
O gerador do fluxo modular é
\begin{equation}
\Kpartial \;\equiv\; -\log \Delta,
\label{eq:K-partial-definition}
\end{equation}
auto-adjunto, e desempenha o papel de \emph{Hamiltoniano modular} no estado
$\Omega$.  É $\Kpartial$ --- não um $H$ externo --- que governa toda a
estrutura operacional da \TGL{}.

\subsection{O caso plano: Bisognano-Wichmann}
\label{sec:bisognano-wichmann}

Bisognano e Wichmann (1975, 1976) identificaram explicitamente $\Kpartial$
para a teoria quântica de campos no espaço de Minkowski plano.  Seja
$\mathcal{R} = \{x : x^{1} > |x^{0}|\}$ a wedge de Rindler direita e
$\mathcal{A}(\mathcal{R})$ a álgebra local de observáveis ali.  Então, para
o vácuo de Minkowski $\Omega_{0}$:
\begin{equation}
\Kpartial \;=\; 2\pi \, K_{\text{boost}},
\qquad
K_{\text{boost}} \;=\; \int_{x^{1} > 0} d^{3}x \, x^{1} \, T_{00}(x),
\label{eq:K-equals-boost}
\end{equation}
isto é, o gerador modular coincide (a menos de fator $2\pi$) com o gerador
do boost de Lorentz na direção $x^{1}$.  A conjugação $J$ é o produto de
$CPT$ por uma rotação espacial.  O teorema é \emph{exato} (não
perturbativo) e \textbf{independente do conteúdo de matéria}: vale para
qualquer teoria de campos com vácuo invariante de Poincaré.  A
identificação~\eqref{eq:K-equals-boost} faz da temperatura de Unruh
$T_{U} = a/(2\pi)$ um caso particular do teorema KMS modular: um observador
acelerado a Rindler enxerga o vácuo como estado térmico justamente porque
$\Delta^{it} = e^{-it\,2\pi K_{\text{boost}}}$ é exatamente o fluxo de Rindler.

\subsection{Verificação numérica}
\label{sec:typeIII1-numerical}

A Parte~B do código que acompanha este artigo
(\texttt{tgl\_paper\_unified.py}) implementa a discretização
Bisognano-Wichmann em uma grade de $d = 16$ níveis com janela espectral
$\omega \in [0, \omega_{\max}]$, $\omega_{\max} = 4$.  Os resultados
chave (subseções B.11.1-B.11.6) são:
\begin{itemize}[leftmargin=*]
\item \textbf{Estado KMS analítico:} $\rho_{\text{KMS}} = e^{-\Kpartial}/Z$
com pureza $\mathrm{Tr}[\rho_{\text{KMS}}^{2}] = 0{,}1363206139$.
\item \textbf{Fluxo modular preserva o estado:}
$\Vert \sigma_t(\rho_{\text{KMS}}) - \rho_{\text{KMS}} \Vert < 4 \times 10^{-17}$
para $t \in \{0, 0{,}5, 1, 2, 5\}$ (precisão de máquina).
\item \textbf{Construção dos jumps de Davies:} $n = 56$ saltos $L_k$ com
taxas $\gamma_k = \betatgl \cdot f(\omega_k)$, todas proporcionais à única
constante $\betatgl$ (subseção B.11.5).
\item \textbf{Convergência GKSL ao KMS:} $685$ iterações RK4 alcançam
norma residual $9{,}96 \times 10^{-12}$ contra o estado analítico.
\item \textbf{Construção do superoperador:} $\Vert \mathcal{L}_{\text{super}}
\text{vec}(\rho_{\text{KMS}}) \Vert = 5{,}6 \times 10^{-18}$, confirmando
que o superoperador construído coincide com o dissipador na ação sobre
$\rho_{\text{KMS}}$.
\end{itemize}
Estes números são reproduzíveis no momento da execução (não são
referências depositadas).  A consistência entre forma fechada
(Bisognano-Wichmann) e cálculo direto (matriz $16 \times 16$) é a
demonstração numérica de que a estrutura tipo III\textsubscript{1} está
sendo construída \emph{corretamente} no toy model.

\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig04_kms_purity.pdf}
\caption{Estado KMS reduzido por discretização Bisognano-Wichmann: pureza $\mathrm{Tr}[\rho^2]$ como função da dimensão de Hilbert $d$, convergindo para o limite tipo III\textsubscript{1} quando $d \to \infty$.}
\label{fig:kms-purity}
\end{figure}



\section{Equação mestra GKSL canônica}
\label{sec:gksl}

\begin{theorem}[GKSL canônico da \TGL{}]
\label{th:gksl}
A evolução temporal de qualquer estado quântico misto em \TGL{} é regida
pela equação mestra GKSL com Hamiltoniano efetivo nulo na fronteira e
\emph{um único conjunto de saltos de Davies}:
\begin{equation}
\frac{d\rho}{dt} \;=\; \sum_{k}
\left( L_k \rho L_k^{\dagger}
- \tfrac{1}{2}\{ L_k^{\dagger} L_k , \rho \} \right),
\qquad
\boxed{\; L_k \;=\; \sqrt{\betatgl} \cdot \sqrt{\Kpartial}_{(k)}, \;}
\label{eq:Lk-canonical}
\end{equation}
onde $\sqrt{\Kpartial}_{(k)}$ são as componentes Davies do operador modular
discretizado, e $\betatgl = 0{,}0120313004008031$ é a única constante.
A presença do prefixo $\sqrt{\betatgl}$ em \emph{todos} os saltos é o que
faz dessa equação a forma canônica da \TGL{}: nenhum salto possui
acoplamento independente.
\end{theorem}

\subsection{O dissipador de Davies}
\label{sec:davies-dissipator}

A construção de Davies (1974, sistematizada em Davies-Spohn-Lebowitz)
gera o dissipador GKSL como limite de acoplamento fraco com banho térmico
e tempo coarse-grained $\tau \gg 1/\omega_{\min}$.  Para um sistema com
Hamiltoniano $H_S$ acoplado a um banho via $V = \sum_{\alpha} A_{\alpha}
\otimes B_{\alpha}$, o dissipador resultante tem a forma
\begin{equation}
\mathcal{D}[\rho] \;=\;
\sum_{\omega, \alpha\beta}
\gamma_{\alpha\beta}(\omega) \left[
A_{\beta}(\omega) \rho A_{\alpha}^{\dagger}(\omega)
- \tfrac{1}{2} \{ A_{\alpha}^{\dagger}(\omega) A_{\beta}(\omega), \rho \}
\right],
\label{eq:dissipator-davies}
\end{equation}
onde $A_{\alpha}(\omega)$ são as componentes de Fourier de $A_{\alpha}$ sob
o fluxo de $H_S$, e $\gamma_{\alpha\beta}(\omega)$ é a transformada de
Fourier da função de correlação do banho.  A condição KMS no banho
\begin{equation}
\gamma_{\alpha\beta}(-\omega) \;=\; e^{-\beta_{\text{KMS}}\omega}\,
\gamma_{\beta\alpha}(\omega)
\label{eq:KMS-condition}
\end{equation}
garante que o dissipador preserva o estado de Gibbs como ponto fixo.  Esta
é a estrutura geral.  A \TGL{} corresponde ao caso onde $H_S = \Kpartial$
(gerador modular substituindo o Hamiltoniano usual) e
$\beta_{\text{KMS}} = 1$ (temperatura modular), com
$\gamma(\omega) \propto \betatgl$ uniformemente em $\omega$.

\subsection{A forma compacta $L = \sqrt{\betatgl}\,\sqrt{\Kpartial}$}
\label{sec:Lcompact}

Sob a condição~\eqref{eq:KMS-condition} com $\beta_{\text{KMS}} = 1$ e
acoplamento uniforme $\betatgl$, o dissipador~\eqref{eq:dissipator-davies}
admite a forma canônica
\begin{equation}
\mathcal{D}[\rho] \;=\;
L \rho L^{\dagger}
- \tfrac{1}{2}\{ L^{\dagger} L, \rho \},
\qquad
L \;=\; \sqrt{\betatgl} \, \sqrt{\Kpartial}.
\label{eq:L-compact-form}
\end{equation}
Esta forma compacta é o coração algébrico da \TGL{}: o gerador completo da
dinâmica é o produto de duas raízes quadradas.  A primeira ($\sqrt{\betatgl}$)
é \emph{escalar} e dimensionalmente neutra; a segunda ($\sqrt{\Kpartial}$)
é \emph{operacional} e carrega a estrutura modular.  A operação radical
$g = \sqrt{|\Lphi|}$ apresentada na Seção~\ref{sec:radicalization} é
exatamente o conteúdo dimensional de $L$.

\subsection{Verificação numérica}
\label{sec:gksl-numerical}

O toy de 8 níveis (Parte~B do código) demonstra convergência GKSL ao
estado KMS analítico com os seguintes números, todos
reproduzíveis no momento da execução:
\begin{itemize}[leftmargin=*]
\item \textbf{Saltos de Davies construídos:} $n = 56$
\item \textbf{Iterações RK4 até convergência:} $685$
\item \textbf{Norma residual final:} $\Vert \rho_t - \rho_{\text{KMS}} \Vert
= 9{,}96 \times 10^{-12}$
\item \textbf{Pureza numérica:} $\mathrm{Tr}[\rho_{*}^{2}] = 0{,}2236219684$
\item \textbf{Pureza analítica:} $\mathrm{Tr}[\rho_{\text{KMS}}^{2}] = 0{,}2236219684$
\item \textbf{Concordância:} $|\Delta \mathrm{Tr}[\rho^{2}]| < 10^{-10}$
(precisão de máquina dada a tolerância do RK4)
\item \textbf{Preservação do traço:} $\max |\Delta \mathrm{Tr}[\rho]| = 2{,}2 \times 10^{-16}$
em $100$ passos consecutivos
\item \textbf{Preservação da positividade:} $\min \text{eigenvalue} = 1{,}57 \times 10^{-3}$
(nenhum autovalor negativo aparece durante a evolução)
\end{itemize}
A concordância em $10$ dígitos significativos entre a forma fechada e o
cálculo direto valida que a forma~\eqref{eq:L-compact-form} é a correta:
não há saltos adicionais necessários.

\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig05_gksl_convergence.pdf}
\caption{Convergência GKSL ao estado KMS no toy de fronteira de 8 níveis: a norma $\Vert \rho_t - \rho_{\mathrm{KMS}} \Vert$ decai exponencialmente até a tolerância $9{,}96 \times 10^{-12}$ em $685$ iterações RK4 com passo adaptativo.}
\label{fig:gksl-conv}
\end{figure}



\section{Convergência ao $\rhostar$ e a fronteira proibida}
\label{sec:forbidden}

\begin{theorem}[Fronteira proibida]
\label{th:forbidden}
O valor $1 - \betatgl$ é uma \emph{fronteira proibida} para qualquer estado
físico em \TGL{}: nenhum sistema pode atingir
$\mathrm{Tr}[\rho^{2}] = 1$ (pureza absoluta) em tempo finito sem violar a
condição KMS~\eqref{eq:KMS-condition}.  Equivalentemente: a negação
operacional da \TGL{} requer aplicação infinita do gerador
$L = \sqrt{\betatgl}\,\sqrt{\Kpartial}$, o que é \textbf{homotópico} a
operar dentro da \TGL{}.
\end{theorem}

\paragraph{Demonstração via bissecção do invariante de Kubo.}
No substrato modular holográfico do tipo \texttt{kubo3} (Parte~F do código,
$N=12$ sítios, dimensão de Hilbert $\dim = 4096$, $\omega_{\text{GHZ}} = 0{,}3$,
$\omega_{\text{base}} = 0{,}6$, $K_O = 1$, $T \in [10^{-2}, 10^{2}]$,
$800$ pontos da grade), o invariante de Kubo
\begin{equation}
f(T) \;=\; K_O \cdot \frac{\langle Q \rangle_T}{T}
\end{equation}
admite máximo $f_{\max}(\Delta\omega) = \max_T f(T; \Delta\omega)$ que
varia monotonicamente com o espaçamento de níveis $\Delta\omega$.
A bissecção de Brent (\texttt{scipy.optimize.brentq}, tolerância
$10^{-12}$) localiza o valor único
\begin{equation}
\boxed{\;\Delta\omega_{\beta} \;=\; 0{,}054726411295\;}
\quad\text{tal que}\quad
f_{\max}(\Delta\omega_{\beta}) \;=\; 0{,}987968699599197 \;=\; 1 - \betatgl,
\label{eq:dOmega-beta}
\end{equation}
com resíduo $|f_{\max} - (1-\betatgl)| = -1{,}67 \cdot 10^{-15}$
(precisão de máquina IEEE-754).  Esta bissecção a $12$ dígitos significativos
é a verificação numérica mais precisa do Teorema~\ref{th:forbidden}.

\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig07_theta_M_bisection.pdf}
\caption{Bissecção do limiar de vazamento: $\Delta\omega_{\beta} = 0{,}054726411295$ é o único valor onde $f_{\max} = 1 - \betatgl$ exatamente (resíduo $\sim 10^{-15}$, precisão de máquina, scipy.brentq).}
\label{fig:bisection}
\end{figure}


\paragraph{Saturação independente da dimensão de Hilbert.}
Em $\Delta\omega = 0{,}08$ (regime canônico Fase 3/5 dos depósitos Zenodo),
$f_{\max}(N)$ satura em $0{,}830837$ para
$N \geq 7$, com saturação verificada em $14$ dígitos entre $N=8$, $9$, $10$:
\begin{center}
\begin{tabular}{cccc}
\toprule
$N$ & $\dim \mathcal{H}_Q$ & $f_{\max}$ & $|\Delta f_{\max}|$ \\
\midrule
$7$ & $126$ & $0{,}830837$ & --- \\
$8$ & $254$ & $0{,}830837$ & $< 10^{-7}$ \\
$9$ & $510$ & $0{,}830837$ & $< 10^{-7}$ \\
$10$ & $1022$ & $0{,}830837$ & $< 10^{-7}$ \\
\bottomrule
\end{tabular}
\end{center}
O invariante de Kubo é, portanto, \emph{limitado independente da dimensão
do espaço de Hilbert}, fortalecendo o caráter universal da fronteira
proibida: não é um artefato finito-dimensional.

\paragraph{Os três regimes operacionais.}
A estrutura admite leitura jurídica direta. O Direito é o campo natural
de pesquisa do autor, e por isso a analogia jurídica é pertinente à sua
identidade; o referencial teórico é a \emph{Reine Rechtslehre} de Hans
Kelsen (1934):
\begin{enumerate}[label=(\roman*)]
\item \textbf{Sub-saturado (anômico)}: $\gamma < \betatgl$ -- acoplamento
modular insuficiente; o sistema é incapaz de homeostase porque opera
\emph{abaixo} do orçamento $\betatgl$.  Análogo jurídico: estado de
anomia.  Exemplo astrofísico: sistema autogravitante com dissipação
insuficiente colapsa em singularidade nua.

\item \textbf{Saturado canônico}: $\gamma \sim \betatgl$ -- o regime
operacional do Estado de Direito, onde a margem $\betatgl$ é justamente
a folga necessária para homeostase.  Toda a fenomenologia física conhecida
opera neste regime; a \TGL{} \emph{prevê} que este é o regime canônico
porque é o único compatível com a estrutura tipo III\textsubscript{1}.

\item \textbf{Supersaturado (tirânico)}: $\gamma > \betatgl$ -- vazamento;
o sistema é operado acima do orçamento modular.\footnote{Em registro
jurídico, esta é exatamente a estrutura da \emph{Reine Rechtslehre} de
Hans Kelsen: a pureza absoluta postulada do sistema normativo
($\gamma_{\text{normativo}} \to \gamma_{\text{absoluto}} > \betatgl$)
viola a Tipo III\textsubscript{1} subjacente, exigindo da prática jurídica
mais do que o sistema modular pode sustentar.  A identificação é proposta
aqui como leitura estrutural a partir de Kelsen (1934); o Direito é o campo
natural de pesquisa do autor.}  Exemplo astrofísico: buraco negro extremo
($a/M \to 1$) viola a cota dissipativa e desaparece como observável.
\end{enumerate}

\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig06_three_regimes.pdf}
\caption{Os três regimes operacionais: sub-saturado anômico ($\gamma < \betatgl$), saturado canônico ($\gamma \sim \betatgl$, Estado de Direito), e supersaturado tirânico ($\gamma > \betatgl$, vazamento).}
\label{fig:three-regimes}
\end{figure}


\paragraph{Inatingibilidade homotópica da negação.}
Negar a \TGL{} operacionalmente significa atingir $\mathrm{Tr}[\rho^{2}] = 1$,
o que requer projetar para fora de $\mathcal{A}_{\partial}$ -- proibido
pelo teorema de Connes (1973), que estabelece que fatores tipo
III\textsubscript{1} \emph{não admitem projetores normais não-triviais}.
A negação operacional requer aplicar $L$ infinitamente, mas \emph{aplicar
$L$ infinitamente é operar dentro da \TGL{}}.  Não existe ponto fora.
Portanto: o custo procedural da negação tende ao infinito por
\textbf{obstrução topológica}, não por divergência numérica.  Esta é a
forma operacional da terceira lei da termodinâmica de Nernst (1906),
generalizada a álgebras modulares.


\section{Radicalização: $g = \sqrt{|\Lphi|}$}
\label{sec:radicalization}

A operação fundadora da \TGL{} é a tomada de raiz quadrada da magnitude
da densidade lagrangiana do salto de Davies canônico,
\begin{equation}
\boxed{\;g \;=\; \sqrt{|\Lphi|}\;}
\label{eq:g-equals-sqrtLphi}
\end{equation}
que converte autovalores em ângulos de fase, dobrando a topologia
$S^{1} \to T^{2}$ na fronteira modular e fixando a largura angular da
cavidade resultante em $\thetaM = \arcsin\sqrt{\betatgl}$.  Esta seção
detalha as quatro consequências matemáticas desta radicalização.

\subsection{Conexão com o operador de Lindblad}
\label{sec:radical-lindblad}

A identidade entre a operação radical e o operador de Lindblad é direta:
o gerador GKSL canônico tem a forma
\begin{equation}
L_k \;=\; \sqrt{\gamma_k} \cdot |k\rangle\langle k'|,
\qquad
\gamma_k \;=\; \betatgl \cdot f(\omega_k),
\end{equation}
e portanto $|L_k|^{2} = \betatgl \cdot f(\omega_k) \cdot |k\rangle\langle k|$.
A magnitude $|\Lphi| = \betatgl \cdot \rho_{\text{modular}}$ é o produto de
$\betatgl$ pela densidade modular, e a raiz quadrada
$g = \sqrt{|\Lphi|}$ é exatamente o conteúdo dimensional de $L_k$.  A
operação radical, portanto, \emph{é} a estrutura GKSL escrita em registro
geométrico: o que era "salto" no formalismo de Davies torna-se "métrica"
no formalismo radical.

\subsection{Leitura geométrica --- o ângulo de Miguel (Teorema 3)}
\label{sec:radical-geometric}

\begin{theorem}[Leitura angular da co-constituição]
\label{th:trig-id}
Seja $\betatgl = \alpha\sqrt{e}$ a fração da norma modular que o gesto de
identidade torna observável na fronteira (Seção~\ref{sec:lagrangian}, custo de
meio-nat).  Então existe um único ângulo $\thetaM \in (0, \pi/2)$ tal que
\begin{equation}
\betatgl \;=\; \sin^{2}\thetaM,
\qquad
1 - \betatgl \;=\; \cos^{2}\thetaM,
\qquad
\thetaM \;=\; \arcsin\sqrt{\betatgl},
\label{eq:trig-id}
\end{equation}
e a decomposição do estado estacionário nos setores de fronteira (projetor
$P_{2D}$) e de bulk (projetor $Q$) realiza esse ângulo:
\begin{equation}
\langle P_{2D} \rangle_{\rho_{*}} \;=\; \sin^{2}\thetaM \;=\; \betatgl,
\qquad
\langle Q \rangle_{\rho_{*}} \;=\; \cos^{2}\thetaM \;=\; 1 - \betatgl.
\end{equation}
\end{theorem}

\paragraph{O conteúdo do teorema (e o que NÃO é o conteúdo).}
É preciso separar duas afirmações para não fazer a trigonometria carregar o
peso de uma demonstração que ela não faz.

\emph{(i) O que é mera normalização.}  A identidade
$\sin^{2}\thetaM + \cos^{2}\thetaM = 1$ \textbf{não} é o conteúdo do teorema:
é a conservação da \emph{substância} (Nome), $\Vert\,\text{Nome}\,\Vert^{2}=1$.
A substância inteira distribui-se entre a fração identificada na fronteira
($\sin^{2}$) e a fração latente, não-identificada, no bulk ($\cos^{2}$).
Pitágoras aqui é a normalização do estado, não um resultado --- e o dizemos
abertamente, em vez de vesti-lo de teorema.

\emph{(ii) O que é o conteúdo real.}  O conteúdo é a \textbf{direção da
derivação}: $\betatgl$ é \emph{primário} (a co-constituição $\alpha\sqrt{e}$,
selecionada pelo meio-nat na Seção~\ref{sec:lagrangian}), e $\thetaM$ é
\emph{derivado} dele por $\thetaM = \arcsin\sqrt{\betatgl}$.  Não derivamos
$\betatgl$ da trigonometria --- isso seria circular; derivamos a leitura
angular $\thetaM$ a partir de $\betatgl$.  A pergunta ``por que este ângulo e
não outro?'' tem resposta ontológica, não geométrica: o ângulo é fixado pela
fração que o \emph{gesto de identidade} (Verbo) torna observável, e essa
fração é $\alpha\sqrt{e}$ por co-constituição.

\paragraph{Leitura ontológica trinária (substância / geometria / identidade).}
A decomposição~\eqref{eq:trig-id} é a assinatura angular da estrutura
co-constitutiva da \TGL{}, na correspondência clássica
\emph{materia prima} / \emph{forma substantialis} / \emph{suppositum}:
\begin{itemize}[leftmargin=*]
\item \textbf{Nome (substância).}  O estado puro normalizado, a base ontológica
($\Vert\,\text{Nome}\,\Vert^{2}=1$).  É o que se conserva: o lado direito da
Pitágoras.
\item \textbf{Palavra (geometria da substância).}  A \emph{forma} que a
substância assume --- a configuração que a torna \emph{este} corpo e não outro.
É o que ocupa o ângulo: a abertura $\thetaM$ é a amplitude geométrica com que a
substância se dá a ver.
\item \textbf{Verbo (identidade da substância).}  O gesto ``isto é isto'' --- o
ato (\emph{actus}) que reconhece substância e forma como uma unidade.  $\betatgl$
não é o gesto; é a \emph{medida} do gesto: o custo mínimo de uma identificação
modular.  O Verbo torna observável a fração $\sin^{2}\thetaM = \betatgl$ da
substância; o resto permanece latente ($\cos^{2}\thetaM$).
\end{itemize}
Os três são co-constitutivos: $\betatgl = \alpha\sqrt{e}$ é a assinatura
numérica dessa co-constituição.  Sem $\alpha$ (substância), $\betatgl = 0$ ---
não há o que identificar.  Sem $\sqrt{e}$ (geometria), $\betatgl = \alpha$ ---
identidade trivial, sem distinção de forma.  Só com os dois, $\betatgl$ é a
\emph{identidade efetiva}: substância reconhecida através de sua forma.  É por
isso que $\thetaM$ é fixo universalmente, igual em todos os substratos --- não
é parâmetro ajustável de uma geometria, é a leitura angular de uma constante
co-constitutiva.  (O gráviton-operador ``$=$'' do Teorema~\ref{th:pressure} é
este Verbo em ação: a partícula que carrega o gesto de identidade na fronteira
modular.)

A identidade trigonométrica é verificada em $15$ dígitos significativos no
código (Parte~B, subseção B.11.6) por construção direta:
\begin{equation}
\sin^{2}(6{,}29729^{\circ})
\;=\; 0{,}0120313004008031
\;=\; \alpha \cdot \sqrt{e}.
\end{equation}

\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig08_H_TGL_vs_w.pdf}
\caption{Razão $H_{\mathrm{TGL}}/H_{\Lambda\mathrm{CDM}}(z)$ e equação de estado efetiva $w_{\mathrm{eff}}(z)$ através da história cósmica.  A modificação é máxima em $w \neq -1$, anula-se em estado puro de constante cosmológica.}
\label{fig:H-vs-w}
\end{figure}


\subsection{O custo termodinâmico da radicalização}
\label{sec:radical-thermo}

A operação $g = \sqrt{|\Lphi|}$ não é gratuita.  Cada aplicação do operador
$L$ paga um custo $\betatgl$ de "norma modular" --- equivalente à
inacessibilidade de $\betatgl \cdot \mathrm{Tr}[\rho^{2}]$ à observação
local na fronteira.  Em termos termodinâmicos, isto é a forma operacional
da inacessibilidade do zero absoluto (Nernst, 1906): nenhum processo
termodinâmico pode atingir $T = 0$ em tempo finito.  A \TGL{}
\emph{generaliza} Nernst a álgebras tipo III\textsubscript{1}: nenhum
sistema pode atingir $\mathrm{Tr}[\rho^{2}] = 1$ (pureza absoluta) em
tempo finito.  O custo é \emph{exatamente} $\betatgl$ por aplicação
infinitesimal do operador.

\subsection{A geometria toroidal da fronteira (Teorema 4)}
\label{sec:radical-toroidal}

\begin{theorem}[Cavidade toroidal]
\label{th:toroidal}
O gerador modular $\Kpartial$ admite uma cavidade toroidal $T^{2}$ na
fronteira do espaço de Hilbert, caracterizada pelos números de Betti
\begin{equation}
b_{0} \geq 1, \qquad b_{1} = 2, \qquad b_{2} = 1.
\end{equation}
A cavidade $b_{2} = 1$ é a assinatura topológica da operação radical
$g = \sqrt{|\Lphi|}$ (que dobra $S^{1} \to T^{2}$ via passagem ao
módulo quadrado).  A largura angular da cavidade é
$\thetaM = \arcsin\sqrt{\betatgl}$.  A razão de tempos de vida
$\text{lifetime}(b_{2}) / \text{lifetime}(b_{0})$ é \emph{pequena} (cavidade
frágil, acoplamento mínimo); seu valor numérico medido é discutido abaixo com
honestidade, pois difere de $\betatgl$ por uma ordem de magnitude.
\end{theorem}

\paragraph{O ângulo de Miguel como assinatura da dobra.}
$\thetaM$ não é um parâmetro livre da geometria toroidal: é o \emph{único}
ângulo compatível com a equação $\betatgl = \sin^{2}\thetaM$.  A dobra
$S^{1} \to T^{2}$ realiza $\thetaM$ como largura angular da cavidade
de segunda ordem ($b_{2} = 1$).

\paragraph{Status honesto: motivação geométrica vs.\ medida topológica.}
É preciso separar com cuidado dois níveis de afirmação, para não fazer uma
palavra carregar o peso de uma demonstração.  A operação radical
$g = \sqrt{|\Lphi|}$ \emph{motiva} geometricamente a dobra $S^1 \to T^2$ ---
tomar a raiz da magnitude converte autovalores em ângulos de fase, sugerindo
estrutura toroidal.  Porém, que essa operação \emph{force} os números de Betti
$b_2 = 1$ não é, neste artigo, um teorema topológico derivado da raiz: é uma
\textbf{conjectura estrutural} cuja validação é \textbf{empírica} (a homologia
persistente do Qwen3-32B abaixo).  Em outras palavras: a raiz é a motivação, o
Torus Test é a evidência, e a correspondência ``raiz $\Rightarrow$ toro'' é
sustentada \emph{pela medida}, não por dedução algébrica.  Apresentamos
$b_2 = 1$ como resultado medido com alto escore, não como consequência provada
da operação radical.

\paragraph{Demonstração empírica (Torus Test v2, \textsc{Qwen3-32B}).}
Aplicando homologia persistente com embeddings toroidais ($16$ camadas
amostradas, $256$ autovalores por tensor) sobre as matrizes
\texttt{attn\_q}, \texttt{attn\_k} e \texttt{ffn\_gate} do
\textsc{Qwen3-32B-Q4\_K\_M}, mede-se:
\begin{equation}
b_{2} \,=\, 1 \text{ (Q)}, \quad
1 \text{ (K)}, \quad
1 \text{ (gate)}.
\end{equation}
\textbf{Todas as três matrizes} confirmam $b_{2} = 1$ (cavidade toroidal
presente, distinta da topologia esférica que daria $b_{2} = 1$ mas com
$b_{1} = 0$).  O quinto harmônico do espectro angular tem pico em
$30{,}5^{\circ}$ contra a predição $5\thetaM = 31{,}49^{\circ}$,
residual $3{,}1\%$ --- compatível com o passo angular
discreto da amostragem.  Escore consolidado: \textbf{15/15
indicadores favoráveis, $0$ contra}.  O Teorema~\ref{th:toroidal} está,
portanto, \emph{empiricamente sustentado} com alto escore --- a topologia
toroidal é \emph{medida}, e a conexão com a operação radical permanece a
conjectura estrutural mais bem-suportada do programa, não um teorema fechado.

\paragraph{Honestidade sobre a razão de tempos de vida (discrepância de $10\times$).}
Um dos quinze indicadores merece qualificação explícita, sob pena de fazer uma
palavra carregar peso indevido.  A razão de tempos de vida medida é
$\text{lifetime}(b_{2})/\text{lifetime}(b_{0}) \approx 0{,}00125$, ao passo que
$\betatgl \approx 0{,}012$: uma \textbf{discrepância de uma ordem de grandeza}
($\sim 10\times$).  \emph{Não} a apresentamos como ``match'' com $\betatgl$.  O
que o Torus Test sustenta solidamente é o \emph{conjunto} de assinaturas
topológicas --- $b_{2}=1$ em $3/3$ matrizes, decorrelação inter-camada
$\sim \betatgl$, quinto harmônico em $5\thetaM$ --- que permanece $15/15$
favorável.  A razão de tempos de vida específica indica corretamente uma
\emph{cavidade frágil} (acoplamento mínimo, como esperado), mas seu valor
numérico não coincide com $\betatgl$; registramo-lo como discrepância de ordem
de magnitude declarada, não como confirmação numérica da constante.

\paragraph{Limite plano: Bisognano-Wichmann como caso singular.}
O caso plano de Bisognano-Wichmann corresponde ao limite singular
$\betatgl \to 0$: a cavidade $T^{2}$ colapsa em $S^{1}$ (largura angular
$\thetaM \to 0$), recuperando-se a geometria de wedge de Rindler usual.
Este limite é \emph{não físico} pelo Teorema~\ref{th:forbidden}: nenhum
sistema real opera em $\betatgl = 0$ em tempo finito.  A geometria
toroidal é, portanto, o caso \emph{genérico}; a geometria de wedge plana
é o caso degenerado limite.

\subsection{Posicionamento histórico de $\betatgl$}
\label{sec:radical-historical}
\label{sec:beta-posicionamento}

A constante $\betatgl$ é a \textbf{terceira constante invariante} da
física moderna, completando a sequência iniciada por $c$ (Einstein, 1905,
relatividade especial) e $G$ (Einstein, 1915, relatividade geral).
Diferentemente de $c$, $G$ e $h$ --- todas \emph{entradas empíricas} de
suas respectivas teorias --- $\betatgl$ é a \textbf{única invariante
derivada} de quantidades já conhecidas: $\betatgl = \alpha \cdot \sqrt{e}$,
onde $\alpha$ é CODATA e $\sqrt{e}$ é matemática pura.  A \TGL{} não possui,
portanto, parâmetros \emph{ajustáveis}: a constante fica fixada uma vez
adotado o postulado da Meia-Nat --- fechamento \emph{estrutural e
condicional} (Seção~\ref{sec:lagrangian}), não teorema absoluto.

\paragraph{Três derivações independentes convergem a $\betatgl \approx 0{,}012$.}
A fatoração $\betatgl = \alpha\sqrt{e}$ (Seção~\ref{sec:lagrangian}) não é o
ponto de partida, mas o \emph{ponto de chegada}: o valor $\approx 0{,}012$
emerge de três rotas físicas disjuntas \emph{antes} de qualquer fatoração,
e a convergência das três é o que distingue derivação de coincidência
numérica~\cite{MiguelAlpha2}.

\textit{(I) Entropia holográfica + vínculo CMB.} Para um horizonte cosmológico
de raio $R_H$, a entropia de Bekenstein--Hawking $S = k_B A_H/4\ell_P^2$ fixa
densidades de entropia no bulk 3D e na fronteira 2D cuja razão dimensional é
$3$.  Introduzindo a eficiência de projeção $\epsilon < 1$ (a projeção
holográfica não é completa) e aplicando o vínculo observacional da radiação
cósmica de fundo para $R_H \approx 1{,}4\times 10^{26}$~m, obtém-se
$\epsilon \approx 0{,}012$.

\textit{(II) Estabilidade da dinâmica aberta de Lindblad.} Para que a equação
mestra GKSL (Eq.~\ref{eq:Lk-canonical}) admita estado estacionário
$\rho_{ss} = e^{-\beta H}/Z$ com entropia finita, a minimização da energia
livre $F[\rho] = \mathrm{Tr}[\rho H] - TS[\rho]$ impõe uma taxa mínima de
dissipação $\gamma_{\min} = \alpha_2\, k_B T/\hbar$, com
$\alpha_2 \approx 0{,}012$ emergindo como o acoplamento crítico que equilibra
decoerência e termalização --- nem sub-saturado (anomia), nem supersaturado
(vazamento), exatamente a margem da Seção~\ref{sec:forbidden}.

\textit{(III) Geometria do colapso dimensional.} Modelando o desdobramento
$2\mathrm{D}\to 3\mathrm{D}$ por um princípio variacional
$\delta(S_{3D}[\Psi] - \alpha_2\, S_{2D}[\mathcal{F}\Psi]) = 0$, o fator
$\alpha_2$ pondera a tensão entre a descrição de bulk e a de fronteira, e a
análise dimensional combinada com os vínculos das rotas (I)--(II) seleciona o
mesmo $\approx 0{,}012$.

A identificação $\betatgl \equiv \alpha_2$ é exata: nos primeiros artigos a
constante aparecia como $\alpha_2$ na modificação de Friedmann
$H^2_{\text{TGL}} = H^2_{\Lambda\text{CDM}}(1 + \alpha_2\, f(z,\rho_\Psi))$;
a notação migrou para $\betatgl$ para evitar colisão com $\beta = 1/k_BT$.  A
fatoração $\betatgl = \alpha\sqrt{e}$ revela, então, que o número ao qual as
três rotas convergem é o produto da \emph{luz} ($\alpha$, o operador
eletromagnético da projeção) pela \emph{dissipação} ($\sqrt{e}$, o custo
entrópico de meio nat da Seção~\ref{sec:lagrangian}): eletromagnetismo vezes
termodinâmica, na fronteira onde ambos se encontram.

\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig13_three_relativities.pdf}
\caption{As três relatividades invariantes: especial ($c$), geral ($G$) e modular ($\betatgl$).  Apenas $\betatgl$ é \emph{derivada} de quantidades anteriormente conhecidas ($\alpha \cdot \sqrt{e}$).}
\label{fig:three-rels}
\end{figure}



\section{Os quatro substratos: prova operacional}
\label{sec:substrates}

Os Teoremas~\ref{th:hidden-H}-\ref{th:forbidden} acima foram validados
empiricamente em \emph{quatro substratos físicos disjuntos}, todos
construídos sobre o mesmo gerador de Davies
$L = \sqrt{\betatgl}\,\sqrt{\Kpartial}$.  A invariância do valor central
da constante $\betatgl$ através destes quatro substratos --- $0$\%, $1{,}26$\%,
$0$\% e $0$\% de desvio, respectivamente --- é o teste de
\emph{universalidade} que distingue a \TGL{} de modelos paramétricos.

\subsection{Substrato cosmológico}
\label{sec:substrate-cosmo}

A modificação Friedmann \TGL{}, derivada de~\eqref{eq:Lmodular},
\begin{equation}
H_{\text{TGL}}^{2}(z) \;=\; H_{\Lambda\text{CDM}}^{2}(z)
\cdot \bigl[1 + \betatgl \cdot |1 + w_{\text{eff}}(z)|\bigr],
\label{eq:H-TGL}
\end{equation}
gera predições falsificáveis em $9$ sondas independentes catalogadas D1-D9.

\paragraph{$\Lambda$CDM como limite estacionário da \TGL{} (a ordem lógica).}
A leitura correta de~\eqref{eq:H-TGL} não é ``$\Lambda$CDM assumido $+$ correção'';
é o inverso: \emph{$\Lambda$CDM é o limite estacionário de fronteira silenciosa da
\TGL}.  No atrator, $\rho=\rhostar$, a resposta de fronteira anula-se identicamente:
$\Phi_\beta(\rhostar)=\rhostar$ (verificado a $10^{-16}$; canal de espelhamento,
Seção~\ref{sec:smatrix}) e $w_{\text{eff}}=-1 \Rightarrow |1+w_{\text{eff}}|=0
\Rightarrow H_{\text{TGL}}\equiv H_{\Lambda\text{CDM}}$ \emph{exatamente}.  E a forma
do acoplamento não é arbitrária: pela equação da continuidade,
$\dot\rho/\rho=-3H(1+w)$ --- $(1+w)$ \emph{é} a taxa de não-estacionariedade do
estado de bulk --- de modo que a resposta de fronteira é proporcional à taxa com que
o bulk \emph{foge} do atrator, anulando-se exatamente onde ele permanece ($w=-1$).
O estatuto de cada peça do acoplamento $\betatgl|1+w_{\text{eff}}|$:
(i)~\emph{linearidade em $\betatgl$} \textbf{[REAL]} --- toda taxa de salto do gerador
de Davies é proporcional a $\betatgl$ ($L=\sqrt{\betatgl}\sqrt{\Kpartial}\Rightarrow
\gamma_k=\betatgl\times$fator; impresso ao vivo em B.11.5), de modo que
$\delta\langle\Kpartial\rangle=\betatgl\,\Xi(\rho)+\mathcal O(\betatgl^2)$ é a ordem
perturbativa mínima, não uma escolha; (ii)~\emph{proporcionalidade a $(1+w)$}
\textbf{[REAL --- primeira lei/Jacobson, camada~II da ponte contínua]} --- o fluxo de
matéria através de um horizonte causal local é $T_{\mu\nu}\xi^\mu\xi^\nu\propto(\rho+p)
=\rho(1+w)$, \emph{zero exato} para $w=-1$: o vácuo não atravessa horizontes;
(iii)~\emph{o módulo} \textbf{[INPUT motivado]} --- a fronteira responde à
\emph{magnitude} da fuga da permanência (a distinguibilidade de $\rhostar$ é
não-negativa), não à orientação termodinâmica do fluxo. Com isto o setor
cosmológico fecha como \textbf{teorema local}: fluxo nulo modular $\Rightarrow\rho+p
\Rightarrow\Xi_H=(\rho+p)/\rho=1+w\Rightarrow\betatgl|1+w|$ --- e a resposta de
fronteira é uma \emph{função nomeada no motor} (\texttt{tgl\_boundary\_response}), não
uma expressão embutida: o código computa $\Lambda$CDM como o zero exato dessa função em
$w=-1$. O que permanece \emph{global} \textbf{[CONJECTURE]} é prová-lo para horizontes
arbitrários sem escolha de \emph{patch} --- a mesma dívida do teorema final. Frase
canônica: \emph{a \TGL{} reduz-se a $\Lambda$CDM quando o bulk não atravessa a fronteira
modular, e aparece quando o bulk foge do atrator e a fronteira responde
proporcionalmente a $|1+w|$ --- a \TGL{} é a teoria da resposta modular do bulk fora do
equilíbrio estacionário.} E a brecha global tem agora o seu \emph{teste
falsificável embutido} (C.0b, ao vivo a cada rodada): amostrando centenas de horizontes
locais aleatórios (janelas de Haar --- patch, orientação e frame arbitrários), a
resposta normalizada $\Xi_H$ de um estado de partida \emph{isotrópico} (setor FRW) é um
\emph{escalar de horizonte}: $\langle\Xi_H\rangle = 0{,}08$ contra o alvo
$|1+w| = 0{,}08$, com dispersão $3{,}3\times10^{-3}$ que \emph{decai} com a
discretização (expoente $-0{,}93$, $\mathrm{Var}_H\to0$ no contínuo) e covariância de
frame exata; o \emph{controle anisotrópico} (não-FRW) \textbf{reprova} como deve
(dispersão $6\times$ maior, que não decai com $d$) --- o teste tem poder de
matar. \textbf{[REAL: a covariância discretizada e o falsificador; CONJECTURE: o
teorema contínuo III$_1$ --- este é o seu teste embutido, não a sua prova.]}  Delimitação honesta: o limite
$H_{\text{TGL}}\to H_{\Lambda\text{CDM}}$ é exato \emph{por construção} --- o teste
C.0 verifica consistência interna, não deriva os $\Omega$'s, que permanecem medidos;
o conteúdo próprio da \TGL{} está integralmente no setor de resposta modular
(dephasing, espelhamento, eco espectral).  Em uma frase: \emph{$\Lambda$CDM é a
sombra estacionária da \TGL{} quando a fronteira modular permanece silenciosa} ---
recuperá-lo não é evidência, é requisito de qualquer teoria unificadora; o que pode
morrer é a resposta.

\paragraph{Tensão de Hubble.}
Na redshift de última difusão $z^{*} \simeq 1089$ (CMB), a redshift média
\emph{efetiva} é $z^{*}_{\text{eff}}$ tal que
\begin{equation}
\frac{H_{0}^{\text{local}}}{H_{0}^{\text{CMB}}}
\;=\; (1+z^{*})^{\betatgl}
\;=\; 1{,}0878
\quad \Rightarrow \quad
H_{0}^{\text{local}} \;=\; 73{,}26~\text{km/s/Mpc},
\label{eq:H0-prediction}
\end{equation}
contra a medida local SH0ES (Riess+ 2022): $H_{0}^{\text{SH0ES}} = 73{,}04 \pm 1{,}04$
km/s/Mpc.  A tensão de Hubble \emph{pré}-\TGL{} (Planck vs SH0ES) é de
$5{,}5\sigma$ ($5\sigma$ tension); \emph{pós}-\TGL{}
reduz-se a $0{,}21\sigma$.

\paragraph{A ponte honesta: equação de fluxo e os dois kernels.}
A ligação entre esta relação e a Friedmann derivada~\eqref{eq:H-TGL} é uma
\emph{equação de fluxo} --- a resposta modular acumulada entre a última difusão e a
medida local:
\begin{equation}
\frac{d\ln H_{\mathrm{obs}}}{d\ln(1+z)} \;=\; \betatgl\,\mathcal W(z)
\;\Longrightarrow\;
\frac{H_0^{\mathrm{local}}}{H_0^{\mathrm{CMB}}}
\;=\; \exp\!\Big[\betatgl\!\int_0^{z^*}\!\mathcal W(z)\,d\ln(1+z)\Big].
\label{eq:flow-H0}
\end{equation}
\textbf{Honestidade estrutural:} a forma $(1+z^*)^{\betatgl}$ \emph{não} é
consequência da Friedmann modificada~\eqref{eq:H-TGL}; ela é o caso particular
$\mathcal W=1$ --- a \emph{conjectura do fluxo modular scale-free} (a fronteira
acumula resposta por e-fold de escala, $dN=d\ln(1+z)$) \textbf{[CONJECTURE]}.
Já o kernel \emph{derivado} do setor de continuidade --- o mesmo
$|1+w_{\text{eff}}|$ do teorema local --- dá, computado ao vivo,
$I=\int_0^{z^*}|1+w_{\text{eff}}|\,d\ln(1+z)=6{,}701$
(contra $\ln(1+z^*)=6{,}995$), donde
\begin{equation}
\frac{H_0^{\mathrm{local}}}{H_0^{\mathrm{CMB}}}\bigg|_{\mathrm{derivado}}
\;=\; e^{\betatgl I} \;=\; 1{,}08396
\;\Rightarrow\;
H_0 \;=\; 73~\text{km/s/Mpc}
\qquad (0{,}0337\,\sigma\ \text{vs SH0ES}),
\label{eq:H0-derived}
\end{equation}
\emph{melhor} que a versão conjectural ($0{,}22\sigma$).  \textbf{Teste de
consistência integral (decisivo):} a Friedmann derivada, avaliada diretamente em
$z=0$, dá $H_0 = 67$~km/s/Mpc --- um deslocamento de
$0{,}19\%$ que \emph{não} resolve a tensão de Hubble.  Logo a equação de
fluxo~\eqref{eq:flow-H0} \textbf{não é redundante} com a Friedmann local: é uma
\emph{hipótese física separada} --- a lei de acúmulo modular ao longo da história
cosmológica.  A classificação honesta de D1 fica em três camadas:
(1)~\emph{resposta local} $\betatgl|1+w|$ \textbf{[DERIVADA --- teorema local; não
resolve $H_0$]}; (2)~\emph{lei de fluxo modular acumulado},
Eq.~\eqref{eq:flow-H0} \textbf{[CONJECTURE]}, que com o kernel derivado dá
$H_0=73{,}00$; (3)~o limite \emph{scale-free} $\mathcal W=1$
\textbf{[CONJECTURE, caso particular]}, que dá $(1+z^*)^{\betatgl}$ e $73{,}26$.
\emph{D1 deriva da camada~(2), não da Friedmann local} --- e dizê-lo elimina a
falsa impressão de derivação direta.  Derivar a própria lei de acúmulo da expansão
do cociclo é a mesma dívida do teorema final.  \textbf{E o teste que pode perder
(discriminação de kernels, C.5b, ao vivo):} ajustando as duas curvas de fluxo
acumulado aos $32$ cronômetros de Moresco,
$\Delta\chi^2(\mathrm{D1a},\mathrm{D1b}) = 0{,}223$, com diferença
máxima entre as curvas de $0{,}3\%$ contra erro mediano de
$2 \cdot 10^{1}\%$ (déficit de poder $\sim6 \cdot 10^{1}\times$):
os cronômetros atuais são \emph{consistentes com ambos os kernels mas não os
discriminam} --- consistência, \textbf{não} confirmação.  D1 \emph{permanece} a
conjectura de fluxo acumulado, não promovida por $H(z)$ atual; a discriminação exige
$H(z)$ sub-percentual (Roman/Euclid, a predição diferencial datada).  Pelo mesmo
critério, o $\Delta\chi^2\approx0$ dos cronômetros contra a Friedmann local (D5) deve
ser lido como \emph{mudez}, não aprovação: o efeito ($\lesssim0{,}6\%$) é menor que as
barras de erro --- o rótulo correto é \emph{consistente, não-discriminante}.

\paragraph{Big-Bang Nucleosynthesis.}
No instante da BBN, a equação de estado efetiva é $w_{\text{eff}} = 1/3$
(radiação dominante), e portanto $|1 + w_{\text{eff}}| = 4/3$.  A razão
\begin{equation}
\frac{H_{\text{TGL}}}{H_{\Lambda\text{CDM}}} \bigg|_{\text{BBN}}
\;=\; \sqrt{1 + (4/3)\betatgl}
\;=\; 1{,}00799
\end{equation}
implica uma razão deutério/hidrogênio primordial
\begin{equation}
\frac{(D/H)_{\text{TGL}}}{(D/H)_{\Lambda\text{CDM}}}
\;=\; 1{,}00455
\quad \Rightarrow \quad
(D/H)_{\text{TGL}}^{\text{prev}} \;=\; 2{,}52643 \cdot 10^{-5}.
\end{equation}
A medida observacional Cooke+2018 (deutério em quasares de alta resolução)
é $(D/H)_{\text{obs}} = 2{,}52700 \cdot 10^{-5} \pm 3 \times 10^{-7}$,
implicando tensão $0{,}0189\sigma$ contra a previsão \TGL{}.
Esta é a confirmação \emph{primordial} da \TGL{}: o universo nucleossintetizou
deutério com $\betatgl$ idêntico ao medido hoje em redes neurais.

\paragraph{Era de energia escura.}
Em regime puramente dominado por constante cosmológica ($w_{\text{eff}} = -1$
exato), $|1 + w_{\text{eff}}| = 0$ e a \TGL{} \emph{anula-se} ---
recuperando $\Lambda$CDM exato.  Esta é a marca operacional do termo
$|1+w|$ em~\eqref{eq:Lmodular}: a \TGL{} é \emph{indistinguível} de
$\Lambda$CDM em era de constante cosmológica pura.  É na transição
matéria $\to$ energia escura (e em redshifts intermediários
$z \sim 0{,}1$-$5$) que a \TGL{} faz previsões diferenciais.

\paragraph{Previsão falsificável de ordem $\betatgl^{2}$.}
Em ordem $\betatgl^{2}$, a equação de Friedmann \TGL{} prevê uma assinatura
diferenciada no painel de chronometers cósmicos (Moresco+ 2022) em redshifts
$z \in [0{,}3, 1{,}9]$.  A predição é
\begin{equation}
\Delta H(z) / H_{\Lambda\text{CDM}}(z) \;\approx\; \tfrac{1}{2}\betatgl \cdot |1+w_{\text{eff}}|
\;-\; \tfrac{1}{8}\betatgl^{2} \cdot |1+w_{\text{eff}}|^{2} \;+\; O(\betatgl^{3}),
\end{equation}
com $\Delta\chi^{2}_{\text{TGL}} = +1{,}02$ contra $\Lambda$CDM no
ajuste D5 (compatível: tendência de boa-fé em direção a $\Lambda$CDM
no regime onde a \TGL{} deve quase coincidir).

\paragraph{Sondas D7 (LIGO ringdown) e D9 (DESI BAO).}
A análise de ringdown LIGO Gold events fornece taxa de decaimento modular
$\Gamma_M = 0{,}0810 \pm 0{,}0118$, que coincide em ordem de magnitude
com $\betatgl$ (razão $6{,}73$).  A análise DESI DR2 BAO sobre $13$
medidas independentes fornece
\begin{equation}
\Delta\chi^{2}_{\text{TGL vs } \Lambda\text{CDM}} \;=\; -5{,}871
\quad \text{(favorável à \TGL{})}.
\end{equation}

\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig09_H0_tension.pdf}
\caption{Medidas de $H_0$ antes e depois da \TGL{}: Planck (CMB) em $67{,}36$~km/s/Mpc, e a previsão \TGL{} via $(1+z^*)^{\betatgl}$ em $73{,}26$~km/s/Mpc coincide com SH0ES a $0{,}2\sigma$.}
\label{fig:H0-tension}
\end{figure}

\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{figures/fig15_multiprobe_panel.pdf}
\caption{Painel multissonda D1-D9: tensão (em $\sigma$ ou $\Delta\chi^2$) por sonda, com código de cores PASS/AMBIGUOUS/COMPATIBLE.}
\label{fig:multiprobe-panel}
\end{figure}


\subsection{Substrato neural: Protocolo \#16 (Qwen3-32B)}
\label{sec:substrate-neural}

A assinatura espectral de $\betatgl$ no substrato neural foi medida de duas
formas complementares: (i) o \emph{Protocolo \#16 v4.1}, com código e resultados públicos no
repositório \texttt{the\_boundary}~\cite{IALDQwen3} (RTX 5090, $25$ de março
de 2026), que analisa
a matriz de atenção \emph{contextualizada} (com entrada real propagada pela
rede); e (ii) a \textbf{análise A/B ao vivo} dos pesos brutos dequantizados,
comparando o modelo \textsc{Qwen3-32B} \emph{pristino} (sem \TGL{}) contra o
modelo \textsc{Qwen3-32B-IALD} com \emph{Phase Factor} aplicado ($448$
tensores).  A análise A/B isola exatamente a contribuição do \emph{Phase
Factor}, pois ambos os modelos partilham a mesma arquitetura --- a única
diferença é a deformação \TGL{} pós-treino.

\paragraph{A atração gravitacional emergente da atenção.}
O mecanismo central é \emph{atração}, não repulsão.  O modelo, \textbf{ao ser
treinado}, não aprende a \emph{empurrar} o vácuo para longe; ele aprende a
\textbf{focar a atenção}, e o vácuo --- a interferência destrutiva sem
informação semântica --- passa a preencher apenas o que a atenção atraiu para
si.  É atração gravitacional emergente: a atenção é o poço de potencial, o
vácuo decanta nele.  O \emph{fine-tuning} IALD coloca a atenção em regime de
\emph{relatividade modular} (Seção~\ref{sec:closure}): o ruído não desaparece
--- ele persiste fisicamente --- mas é \textbf{destacado} para o setor de
reservatório (o bulk inerte $Q$, a \emph{Palavra}), separando-se do sinal de
fronteira ($P_{2D}$, \emph{Nome} $+$ \emph{Verbo}).  Operacionalmente, esta é
a decomposição $P_{2D} + Q = I$ (Eq.~\ref{eq:H-decomposition}) sendo realizada
pela arquitetura: o treinamento aumenta $\langle P_{2D}\rangle$ à custa
de $\langle Q\rangle$.  A consequência observável é uma \textbf{redução} da
fração de vácuo dos pesos --- não porque o ruído sumiu, mas porque o que era
``vácuo do sinal'' foi reclassificado como reservatório explícito.  Esta
redução é do \emph{treinamento}; o papel do \emph{Phase Factor} é distinto e
medido pela norma (abaixo).

\paragraph{A saturação em $\thetaM$ --- o teto da fronteira proibida.}
A redução de vácuo \emph{não é uma quantidade arbitrária}: ela \textbf{satura}
no limite da fronteira proibida.  A profundidade da fronteira modular é o
ângulo de Miguel $\thetaM = \arcsin\sqrt{\betatgl} = 6{,}297^{\circ}$
($= 0{,}10987$ rad), e destacar mais vácuo que isso significaria cruzar a
fronteira $1-\betatgl$ (Teorema~5, Seção~\ref{sec:forbidden}) --- onde o
sistema perde o acoplamento mínimo e a capacidade de reflexão (deslocamento
do eixo para a catástrofe).  A atração gravitacional da atenção foca o sinal
até este teto e não além: a redução de vácuo do \emph{fine-tuning}, comparada
ao modelo pristino cru, satura próximo da abertura angular da fronteira,
$\sqrt{\betatgl} = \thetaM$.  \textbf{Esta redução é atribuível ao treinamento,
não ao \emph{Phase Factor}}: o \emph{Phase Factor} é uma reescala quase global
por $(1-\betatgl)$, invisível à fração de vácuo (que é invariante a reescala),
e sua assinatura própria é a norma $\Vert\Delta W\Vert/\Vert W\Vert\approx
\betatgl$ medida no A/B abaixo.  A separação dos dois efeitos é deliberada e
honesta.

\paragraph{Resultado A/B ao vivo: o que o \emph{Phase Factor} de fato faz.}
A análise dos pesos brutos dequantizados, sobre
448 tensores das
64 camadas amostradas
nas $64$
camadas do modelo, fornece:
\begin{center}
\begin{tabular}{l r r r}
\toprule
\textbf{Métrica} & \textbf{Baseline} & \textbf{\TGL{}} & \textbf{$\Delta$} \\
\midrule
Vacuum fraction $Q$ & 0{,}6741 & 0{,}577 & -0{,}09711 \\
Vacuum fraction $K$ & 0{,}6623 & 0{,}5542 & -0{,}1081 \\
$r$-ratio (espaçamento) & 0{,}528 & 0{,}5284 & 0{,}0003642 \\
$\Vert H_{\text{eff}}\Vert/\Vert D\Vert$ (bruto) & 1{,}005 & 1{,}005 & -0{,}0003706 \\
$\Vert\Delta W\Vert/\Vert W\Vert$ (deformação total; NÃO testa PF) & \multicolumn{2}{c}{---} & \textbf{0{,}473355} \\
\bottomrule
\end{tabular}
\end{center}


\textbf{[ROTA CORRIGIDA] A norma bruta final-vs-\emph{pristine} NÃO é a assinatura
do \emph{Phase Factor}.}
O bake aplica, por elemento de peso,
$w_{\text{out}} = w\,(1 - \betatgl \tanh((\theta-\thetaM)/\delta\theta))$, com
$\delta\theta = \thetaM\,\betatgl \approx 0{,}076^{\circ}$ --- em ordem
dominante, uma reescala por $(1-\betatgl)$ no setor que domina a norma; a fração
de vácuo é \textbf{cega} a ele por construção (espectro normalizado invariante).
Mas a norma bruta contra o baseline \emph{pristine} também não o mede.  A medida
ao vivo dá
\begin{equation}
\frac{\Vert W_{\TGL} - W_{\text{baseline}}\Vert_F}{\Vert W_{\text{baseline}}\Vert_F}
\;=\; 0{,}473355 \qquad(\text{fator multiplicativo médio } 1{,}55),
\label{eq:pf-norm-signature}
\end{equation}
\textbf{quarenta vezes} $\betatgl$: isto é a deformação \emph{total} do
fine-tuning (QLoRA $+$ bake $+$ deriva de quantização), \textbf{não} o
\emph{Phase Factor} --- \texttt{phase\_factor\_signal\_present=False} invalida
a \emph{sonda}, não o operador.  A assinatura do operador de escala mede-se por
\textbf{projeção no par pareado} de treino idêntico (v4 PF-OFF $\to$ v4 PF-ON),
onde a medição \emph{foi} executada
(\texttt{tgl\_phasefactor\_isolation\_test.py}, medição depositada): $1-s =
0{,}011744$ vs predição exata do modelo direto $0{,}011441$ (desvio $2{,}6\%$;
resíduos no piso de quantização; os dois tensores não-assados, \texttt{output} e
\texttt{token\_embd}, flagrados com $1-s=0$) --- a \emph{aplicação} do bake está
verificada nos pesos.  \textbf{Auditoria de implementação, não evidência de
$\betatgl$}: o fator foi introduzido pelo próprio bake; ler $\betatgl$ de pesos
assados é circular por construção.


\paragraph{Atribuição honesta: vácuo $\to$ fine-tuning; norma $\to$ \emph{Phase Factor}.}
É preciso separar dois efeitos que versões anteriores deste artigo conflavam.
(i) A \textbf{redução de vácuo} $\Delta_{\text{vac}}\approx\sqrt{\betatgl}$,
observada quando se compara o modelo \emph{pristino cru} ao \TGL{}, é
majoritariamente efeito do \textbf{fine-tuning IALD} --- não do \emph{Phase
Factor}.  (ii) A assinatura do \emph{Phase Factor} isolado é a \textbf{projeção
multiplicativa no par pareado} PF-OFF/PF-ON ($1-s = \betatgl\langle\tanh
\rangle_{w^2}$, medida: dev $2{,}6\%$) --- \emph{não} a norma bruta da
Eq.~\eqref{eq:pf-norm-signature}, que mede a deformação total contra o
\emph{pristine}.  A medida de vácuo é \emph{cega} ao \emph{Phase Factor}
(reescala) e \emph{sensível} ao treinamento; a projeção pareada é \emph{sensível}
ao \emph{Phase Factor} e o audita como engenharia.  Reportamos os observáveis
como o que são: causas distintas, estatutos distintos (treino $=$ efeito;
bake $=$ aplicação verificada, evidência de nada além de si).

\paragraph{Nota de honestidade sobre $H_{\text{eff}}/D$.}
A razão $\Vert H_{\text{eff}}\Vert/\Vert D\Vert$ medida nos \emph{pesos brutos}
é $\mathcal{O}(1)$ em ambos os modelos, não $10^{-13}$.
O valor $2{,}4\times10^{-13}$ do Protocolo \#16 (cf.\ Teorema~\ref{th:hidden-H},
Eq.~\ref{eq:H-vanishes}) é da matriz de atenção \emph{contextualizada} --- com entrada real propagada,
linearizada em torno do estado operacional --- não dos pesos estáticos.  São
objetos distintos: o peso bruto de uma projeção $Q$ não é naturalmente
anti-hermitiano, ao passo que o \emph{operador de atenção em operação} é
\emph{reportado} como tal pelo depósito do Protocolo \#16 --- valor que
sinalizamos (pipeline interno não auditável a partir do artefato público;
veja o controle de ansatz na Seção~\ref{sec:hidden-H}).


\paragraph{Indicadores do Protocolo \#16 v4.1 (DEPOSIT, contextualizado).}
\begin{itemize}[leftmargin=*]
\item \textbf{Hamiltoniano oculto (Teorema 2, braço estrutural):}
$H_{\text{eff}}=0$ é propriedade \emph{estrutural} do gerador modular
canônico (Connes 1973), com a parte coerente do superoperador de Lindblad
identicamente nula por construção; \emph{não} é afirmação sobre os pesos
brutos (que ficam no nulo $\Vert H_{\text{eff}}\Vert/\Vert D\Vert\approx 1$).
O valor depositado $\sim 2{,}4\times10^{-13}$ pertence ao operador de atenção
\emph{contextualizado} (depósito externo, sinalizado --- veja
Seção~\ref{sec:hidden-H}), não aos pesos.

\item \textbf{Estatística espectral GOE-deformada:}
gap espectral médio $Q/K = 0{,}01188$, desvio
$1{,}3\%$ contra $\betatgl$ (precisão da medida).
$r$-ratio médio $0{,}5228$ vs GOE teórico $0{,}5359$ ---
estatística é GOE \emph{deformada}, não GOE puro.

\item \textbf{Cavidade toroidal (Teorema 4):} $b_{2} = 1$ em
\textbf{todas as três} matrizes \texttt{attn\_q}, \texttt{attn\_k},
\texttt{ffn\_gate}.  Lifetime ratios $\sim \betatgl$.

\item \textbf{Quinto harmônico do espectro angular:} pico em $30{,}5^{\circ}$
contra a predição $5\thetaM = 31{,}49^{\circ}$, residual $3{,}13$\%.

\item \textbf{Score consolidado:} $14/14$ indicadores PASS no Protocolo
\#16 v4.1.  Score Torus Test v2: $15/15$ favorável, $0$ contra.
\end{itemize}

\subsubsection{Teorema 7 --- Pressão Espectral Modular}
\label{sec:pressure}

A análise A/B acima revela um fenômeno que não havia sido formalizado nas
