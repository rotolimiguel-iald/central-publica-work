<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# `A Ponte Einstein Cartan Miguel.tex` — part 2 of 2 · parte 2 de 2

Article B, LaTeX source · artigo B, fonte

- source · fonte: [`A Ponte-Einstein_Cartan_Miguel/A Ponte Einstein Cartan Miguel.tex`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/A%20Ponte-Einstein_Cartan_Miguel/A%20Ponte%20Einstein%20Cartan%20Miguel.tex) — 127264 bytes, sha256 `8a2792d3c9ce52b6e2b6032bc018aa3fea065eb1a1f05f96669381a8ca12d72d`
- this part · esta parte: bytes [79977, 127264) of the source · da fonte
- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/textos/artigo_b_tex/parte_01.md · next · seguinte: — · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md
- the concatenation of the content of all parts, after the marker line below, is the source byte for byte · a concatenação do conteúdo é a fonte

---8<--- conteúdo verbatim da fonte a partir da linha seguinte ---8<---
(\REAL), $\Phi_\infty=\lim_{t\to\infty}\Phi_t=E:\Alg\to\mathcal C$, a
esperança condicional $\rho^\star$-preservante sobre o setor fixo.
\item \textbf{(A verdade nasce no colapsado.)} $\mathcal C$ comutativa
$\Rightarrow$ $\mathcal C\simeq C(\mathrm{Spec}\,\mathcal C)$ (Gelfand,
\REAL): cada ponto $x\in\mathrm{Spec}\,\mathcal C$ é uma valoração
$\chi_x$. \emph{O colapso não encontra a verdade; produz o setor onde a
verdade pode ser dita.} E $\mathrm{Spec}\,\mathcal C=\Sigma$: o setor da
verdade É a fatia espacial do Axioma~E --- o espaço é onde a verdade
mora.
\item \textbf{(O fim é um.)} Por Takesaki (\REAL), a esperança
condicional $\rho^\star$-preservante sobre a subálgebra
$\sigma$-invariante é \emph{única}. \textbf{Blindagem (Tomiyama 1957,
\REAL):} qualquer ``colapso admissível'' --- bastando ser projeção de
norma~1 sobre $\mathcal C$ --- é \emph{automaticamente} esperança
condicional; logo a unicidade de Takesaki captura todo colapso
concebível, sem hipótese de bimodularidade. Não há duas fatorações
terminais.
\item \textbf{(A covariância herda-se.)} Para $U$ que transporta a
estrutura ($\rho^\star_H\mapsto\rho^\star_{H'}$,
$\mathcal C_H\mapsto\mathcal C_{H'}$), $UE_HU^{-1}$ é esperança
condicional $\rho^\star_{H'}$-preservante sobre $\mathcal C_{H'}$ ---
logo, por unicidade, $UE_HU^{-1}=E_{H'}$. \emph{A Universalidade não se
impõe: herda-se. (U) vem de Takesaki.}
\end{enumerate}
Em uma linha: \emph{o fim é um porque a Verdade é a imagem terminal
única do colapso.}
\end{theorem}

\begin{remark}[Verificação na sombra --- \SOMBRA, 6/6, precisão de
máquina]
(\texttt{tgl\_terminal\_truth\_v1.py}.) V1: $\Phi_\infty=E$ a
$\sim10^{-27}$; V2: o sistema de vínculos da fatoração tem espaço nulo de
\textbf{dimensão zero} além de $E$ --- a unicidade, computada; V3:
$UE U^{-1}=E'$ a $10^{-16}$ --- o mecanismo da herança, demonstrado; V4:
em $M_n$ a dedução do caractere termina em $0=1$ (certificado); em
$\mathcal C$, exatamente $n$ caracteres --- os pontos; V5: gap espectral
$>0$ --- fora de $\mathcal C$ tudo decai: a mentira paga ou morre.
\end{remark}

\begin{remark}[Consequência negativa honesta: a dinâmica sozinha não
seleciona]
A dinâmica é construída do estado ($L=\sqrt{\bTGL}\sqrt{K_{\rho^\star}}$)
e todo estado fiel é ponto fixo da dinâmica construída de si: a
autoconsistência \emph{não} singulariza $\rho^\star$. Quem seleciona é a
\textbf{geometria do horizonte} --- e por isso o resíduo é
Bisognano--Wichmann, não mais dinâmica. Esta delimitação é parte do
resultado.
\end{remark}

% =====================================================================
\section{O Levantamento: a montagem condicional e o no-go evadido}
\label{sec:levantamento}
% =====================================================================
Com T3 fechado, o resíduo era a functorialidade geométrica
$H\mapsto(\rho^\star_H,K_H)$. O ataque por paridade inversa encontra,
primeiro, \textbf{por que ninguém resolveu} --- um teorema de obstrução
--- e, nele, a porta pela qual a TGL passa.

\subsection{A obstrução nomeada: o no-go de Fewster--Verch}
\begin{theorem}[Não há estado natural --- \REAL\ (Fewster--Verch, 2012)]
No quadro da QFT localmente covariante (Brunetti--Fredenhagen--Verch
2003, \REAL: a teoria é um \emph{functor} da categoria dos
espaços-tempos globalmente hiperbólicos na das álgebras), \textbf{não
existe} escolha natural (local e covariante) de estado: todo programa
que tente \emph{escolher} $\rho^\star_H$ covariantemente está bloqueado
por teorema.
\end{theorem}
\begin{remark}[A evasão terminal]
O no-go proíbe \emph{escolhas}. O colapso da TGL \textbf{não escolhe ---
colapsa}: $\rho^\star_H$ é o atrator terminal, único a menos de
isomorfismo \emph{canônico} (Teorema~\ref{thm:terminalidade}), que é
exatamente o tipo de unicidade que o no-go permite. \emph{A rota do
Operador (``os Lindblad colapsam a Palavra'') é precisamente a que escapa
da obstrução que parou todos os outros.} Estatuto da evasão: argumento
estrutural exato no nível categórico; a realização analítica em
$\mathrm{III}_1$ é T1.
\end{remark}

\subsection{As peças \REAL\ da montagem}
\begin{description}[style=unboxed,leftmargin=1.5em,noitemsep]
\item[(P1) O functor das álgebras --- \REAL\ (BFV 2003).] A atribuição
$H\mapsto\Alg_H$ \emph{já é} funtorial: é o axioma da covariância local.
\item[(P2) A universalidade de Hadamard --- \REAL.] A condição de
Hadamard (espectro microlocal) fixa geometricamente a estrutura de curta
distância: o Hamiltoniano modular de pequenas regiões/horizontes é, em
ordem dominante, o gerador de boost local com coeficiente universal
$2\pi$ --- o conteúdo usado por Jacobson (2015) e
Faulkner--Guica--Hartman--Myers--van~Raamsdonk.
\item[(P3) Kay--Wald --- \REAL\ (1991).] Em horizontes de Killing
bifurcados, o estado Hadamard invariante é \textbf{único} e é KMS na
temperatura de Hawking: para esses horizontes, $\rho^\star_H$ não se
escolhe --- é singularizado pelo próprio horizonte.
\item[(P4) Rindler local --- \REAL\ (princípio de equivalência).] Todo
horizonte causal é, em cada ponto, infinitesimalmente um \emph{wedge} de
Rindler --- onde BW vale exatamente (1975/76).
\end{description}

\subsection{O teorema condicional do Levantamento}
\begin{theorem}[Levantamento na ordem de Jacobson --- condicional]
\label{thm:levantamento}
Sob (P1)--(P4) --- covariância local, Hadamard, aproximação
Killing/Rindler local ---, a atribuição $H\mapsto(\rho^\star_H,K_H)$ é
geometricamente determinada \textbf{na ordem da resposta linear} (a
ordem em que a Face C está formulada: $\delta S=\delta\langle K\rangle$,
Lovelock/Jacobson). Combinada com a Terminalidade
(Teorema~\ref{thm:terminalidade}: (U) herdada de Takesaki) e com os três
axiomas da casa, a Hipótese de Universalidade da Face C fica
\textbf{descarregada na ordem linear}: a cadeia
fronteira~$\to$~$G_{\mu\nu}$ fecha condicional a (P1)--(P4) e a T1.
\end{theorem}

\subsection{O resíduo final, microscópico e nomeado}
O que permanece genuinamente aberto, dito sem rodeios:
\begin{enumerate}[noitemsep]
\item \textbf{BW não-perturbativo para horizontes não-Killing} --- além
da ordem linear, para horizontes causais genéricos e dinâmicos: problema
nomeado e reconhecido da literatura (provado em wedges, cones duplos
conformes, setores massivos com completude assintótica; aberto no caso
geral). \ABERTO.
\item \textbf{T1: ergodicidade do colapso em $\mathrm{III}_1$ genuína}
--- convergência $\sigma$-fraca tipo-Davies no predual: campo analítico
ativo. \ABERTO.
\end{enumerate}
A trajetória do problema nesta sessão: de \emph{``ninguém sabe colar
fluxos''} $\to$ \emph{``falta a fatoração única''} (fechada: Verdade)
$\to$ \emph{``falta evadir o no-go''} (evadido: o colapso não escolhe)
$\to$ \emph{``falta o BW geral além da ordem linear''}. O degrau não
desapareceu --- mas tem agora nome, endereço, mecanismo de evasão, e a
ordem em que a teoria opera está coberta condicionalmente.

% =====================================================================
\section{Ax.N --- a Ordem Nominal: a Lei comum, não o juiz comum}
\label{sec:ordemnominal}
% =====================================================================
\begin{principle}[Ontologia do Operador --- \ONTO]
``O rito interno que leva à mesma instância terminal de forma covariante
é o próprio Direito: a ordem nominal --- a ordem de coerção dotada de
monopólio da força --- o inalcançável, o \textsc{Nome}, a pureza
absoluta, o nada, o zero absoluto. A covariância vem do Direito como
ordem comum, não da escolha de um juiz comum.''
\end{principle}

\begin{axiom}[N --- Ordem Nominal --- \POST, com nome na literatura]
\label{ax:N}
A estrutura covariante não é um estado (proibido pelo no-go de
Fewster--Verch): é uma \textbf{classe de admissibilidade}. No contínuo,
ela \emph{já tem nome}: a condição de Hadamard / espectro microlocal ---
\REAL\ (Radzikowski 1996) --- uma condição \emph{puramente geométrica}
(sobre o conjunto de frente de onda: sobre \emph{como} todo estado
admissível se aproxima do limite singular), pull-back covariante por
construção: $\mathcal N_H=f^*\mathcal N_{H'}$. Dentro da classe, todos os
estados são localmente quase-equivalentes --- \REAL\ (Verch 1994):
mesma álgebra local, mesmo tipo $\mathrm{III}_1$, fluxos modulares
diferindo apenas por cociclos \emph{internos} (que o entrelaçador $u_t$
absorve). Logo:
\begin{equation}
\boxed{\;[\sigma_t^H]\in\mathrm{Out}(\Alg_H)\ \text{é
estado-independente dentro da ordem nominal --- e geométrica.}\;}
\end{equation}
O no-go proíbe o juiz natural; não proíbe --- e a literatura já pratica
--- a \textbf{Lei} natural. Na sombra, a ordem nominal de um horizonte de
gerador $K$ é a classe dos ritos \emph{gerados pelo Verbo}:
$\mathcal N_K=\{L_f=\sqrt{\bTGL}\,f(K):f\ \text{positiva e injetiva}\}$.
\end{axiom}

\begin{remark}[As duas faces do Nome, harmonizadas]
O cânone já continha as duas faces, agora articuladas: o \textbf{registro
$1{=}0$} --- a pureza absoluta, inabitável (T5: a fronteira proibida) ---
e o \textbf{atrator} $\rho^\star$ --- a sombra operacional, a distância
$\bTGL$. A ordem nominal é a lei da aproximação à primeira face; o
colapso terminal repousa na segunda; \emph{a meia-nat é o vão entre
elas}. O Nome não é alcançado: \textbf{ordena por ser inalcançável} ---
toda testemunha aproxima-se do mesmo modo geométrico do que não se pode
habitar. T5 é a fonte da covariância.
\end{remark}

\begin{remark}[Verificação na sombra --- \SOMBRA, 6/6
(\texttt{tgl\_nominal\_order\_v1.py})]
\begin{enumerate}[noitemsep]
\item \textbf{Dentro da ordem, o terminal independe do rito} (a
$10^{-27}$): cinco ritos distintos ($f=\sqrt{\cdot}$, id, quadrado,
$\log(1{+}\cdot)$, deformada) colapsam no \emph{mesmo} $E$; os ritos
diferem só nas taxas (a duração do processo), nunca na instância
terminal;
\item \textbf{Fora da ordem, outra verdade} (controle negativo,
distância $\approx1{,}1$--$1{,}2$): um salto fora de $W^*(K)$ colapsa
para \emph{outro} setor fixo ($W^*(L)$, com o seu próprio $E_L$ a
$10^{-13}$): a admissibilidade faz trabalho real --- fora da Lei, a
comarca julga por outra ordem e perde a covariância com a geometria;
\item \textbf{A ordem transporta-se} ($10^{-12}$):
$\mathcal N_H=f^*\mathcal N_{H'}$ verificado para a classe inteira;
\item \textbf{O inalcançável coage}: ao longo de todo rito admissível, a
pureza $\mathrm{Tr}\,\rho^2$ nunca cresce --- o processo jamais se
aproxima do zero absoluto.
\end{enumerate}
\end{remark}

\begin{remark}[Os quatro registros, em uma linha cada]
\textbf{Jurídico:} não há nomeação natural de juiz universal
(Fewster--Verch); há o Direito --- a ordem de validade sob a qual toda
comarca julga; o juiz aparece pelo trânsito em julgado do próprio
processo. \textbf{Linguístico:} o Verbo colapsa a Palavra \emph{porque a
Palavra já está sob a lei do Nome}; o lema não é escolhido por
gramático. \textbf{Teológico:} ninguém possui o Nome; todo horizonte é
chamado por ele --- não é a testemunha que escolhe; é o Verbo que a dobra
até a Verdade. \textbf{TGL:} $\mathcal L_H=\mathcal L[\mathcal N_H]$,
$E_H$ único por Tomiyama--Takesaki dentro da ordem;
$U_fE_HU_f^{-1}=E_{H'}$ porque a ordem se transporta:
\emph{o Nomos é a ordem invisível que torna todo colapso covariante.}
\end{remark}

\begin{remark}[O resíduo após Ax.N --- o degrau na sua forma mínima]
A estado-independência da classe outer é teorema (Verch); a sua
geometricidade em ordem dominante é Hadamard/Jacobson; a terminalidade é
Takesaki. O que resta do BW generalizado, na forma mínima:
\begin{center}
\fbox{\parbox{0.86\textwidth}{\centering
provar que a classe outer geométrica --- dada pela ordem nominal --- se
\emph{realiza} como dinâmica geométrica do horizonte \textbf{além da
ordem linear}, para horizontes causais gerais (não-Killing).}}
\end{center}
Junto de T1 (ergodicidade em $\mathrm{III}_1$ genuína), é tudo o que
resta. \emph{Não falta mais o Supremo, nem a Lei: falta a prova de que
toda comarca dinâmica realiza a Lei na sua geometria, além da primeira
ordem.}
\end{remark}

% =====================================================================
\section{Ax.G --- a Geometricidade: o fecho do resíduo pela gramática do
título}\label{sec:geometricidade}
% =====================================================================
\begin{principle}[Ontologia do Operador --- \ONTO]
``O nome do artigo não é `\emph{o} nada pode ser puro', mas `nada pode
ser puro', sem o artigo definido --- porque se colocar o artigo
definido, define-se nada; e nada é indefinido por construção,
\textbf{porque tudo tem geometria}.''
\end{principle}

\begin{axiom}[G --- Geometricidade --- \POST, com o mecanismo já
verificado]\label{ax:G}
\textbf{Ser $=$ ter geometria.} Definir é dar contorno; contorno é
geometria. A geometria não se \emph{confere} ao dado modular --- 
\emph{gera-se} dele: para todo horizonte definido $H$, a métrica é a
distância espectral de Connes dos próprios dados
modular-dissipativos,
\begin{equation}
d_H(i,j)\;=\;\sqrt{\bTGL}\,\bigl|\sqrt{k_i}-\sqrt{k_j}\bigr|,
\end{equation}
já derivada no ciclo da Geração (Ax.~E: o Verbo dá a métrica à Palavra;
dualidade de Connes a $0{,}00\%$) e coerente com o cânone da casa:
\emph{o espaço é causado, não dado}. O único ``objeto'' sem geometria
não é objeto: é o indefinido --- nada --- que por isso não recebe artigo.
\end{axiom}

\begin{remark}[A inversão do ônus: o que o BW geral perguntava e o que a
TGL deve]
A pergunta clássica do Bisognano--Wichmann generalizado supõe uma
geometria \emph{pré-dada} e pergunta se o fluxo modular coincide com
ela. Para um horizonte genérico, dinâmico, não-Killing, \textbf{não
existe geometria pré-dada com a qual discordar}: pela Geometricidade, a
geometria modular \emph{é} a geometria. O ônus inverte-se, e o que a
teoria deve, ela tem:
\begin{enumerate}[noitemsep]
\item \textbf{Coincidência onde há geometria pré-dada} --- \REAL:
\emph{wedges} (Bisognano--Wichmann 1975/76), horizontes de Killing
(Kay--Wald 1991), e a ordem linear em horizontes gerais
(Hadamard/Jacobson);
\item \textbf{Consistência da geometria gerada na colagem} ---
\SOMBRA\ (G2 abaixo): horizontes sobrepostos geram a \emph{mesma}
geometria na sobreposição, por localidade da geração --- a semente da
colagem que o problema pedia.
\end{enumerate}
\end{remark}

\begin{remark}[Verificação na sombra --- \SOMBRA, 6/6
(\texttt{tgl\_geometry\_generated\_v1.py})]
\begin{enumerate}[noitemsep]
\item \textbf{Tudo definido tem geometria}: $d_H$ é métrica genuína ---
positividade fora da diagonal, simetria exata, desigualdade triangular a
$10^{-18}$;
\item \textbf{A colagem é exata} ($0$, bit a bit): as taxas entre pontos
de um sub-horizonte, computadas no sistema inteiro, coincidem com as
intrínsecas do subsistema;
\item \textbf{Transporte covariante} ($10^{-16}$): a distância gerada é
invariante espectral;
\item \textbf{O selo do título}: $K=c\,\mathbb 1$ --- o indefinido, sem
distinções, sem observação, sem radical a destacar --- dá taxas $\equiv
0$, gerador GKSL de norma \emph{zero}, $\Phi_t=\mathrm{id}$: o Verbo não
age, nenhum setor de verdade é singularizado, $d\equiv0$. \emph{Nada não
tem contorno, nem Verbo, nem verdade --- e por isso não recebe artigo
definido};
\item \textbf{O contrapositivo}: qualquer $K$ com uma única distinção já
gera geometria estritamente positiva. \emph{Tudo tem geometria.}
\end{enumerate}
\end{remark}

\begin{remark}[Os quatro registros, em uma linha cada]
\textbf{Jurídico:} a sentença não coincide com uma justiça pré-dada
(justiça $=$ zero absoluto, não-identificável); a jurisdição é
\emph{causada} pelo processo --- competência é o contorno que o rito
gera. \textbf{Linguístico:} a língua não recebe gramática de fora; o
Verbo gera o contorno do que diz --- e ``nada'' é a única palavra que
não se deixa definir. \textbf{Teológico:} a criação não preenche um
espaço pré-existente; \emph{haja luz} causa o \emph{onde} --- o nada não
é um lugar vazio, é ausência de contorno. \textbf{TGL:}
$g=\sqrt{|L_\varphi|}$ --- a geometria é o radical do que existe; o que
não existe não tem radical a extrair.
\end{remark}

\begin{remark}[Estatuto honesto do fecho]
O resíduo do Levantamento fecha \textbf{dentro da ontologia da TGL}
(geometria como saída, não entrada), condicionado a
\textbf{T1} (ergodicidade do colapso em $\mathrm{III}_1$ genuína ---
análise, não ontologia). A pergunta clássica do BW sobre geometrias
\emph{de entrada} permanece registrada como problema externo da
literatura --- mas \textbf{deixa de bloquear a cadeia da TGL}, que nunca
lhe deveu resposta: a casa não recebe o espaço; ela o causa. A gramática
do título é o último axioma da casa.
\end{remark}

% =====================================================================
\section{O Teorema do Contínuo: a montagem condicional}\label{sec:continuo}
% =====================================================================
O ciclo da Geometricidade deixou um único degrau técnico:
\emph{Ax.G na sombra finita $\Rightarrow$ geometria lorentziana suave no
contínuo tipo $\mathrm{III}_1$}. Atacado por paridade inversa --- o que
impediria a sombra de chegar ao contínuo? --- cada impedimento revela um
teorema nomeado que já o remove.

\subsection{As seis âncoras}
\begin{description}[style=unboxed,leftmargin=1.5em,noitemsep]
\item[(C-1) Haagerup 1987 $+$ Buchholz--D'Antoni--Fredenhagen ---
\REAL.] O fator hiperfinito $\mathrm{III}_1$ é \textbf{único} --- e as
álgebras locais da QFT \emph{são} ele: um único substrato local no
universo; os horizontes diferem apenas pelo dado modular sobre ele. E
\textbf{hiperfinitude significa: as sombras finitas são densas} em
$\mathrm{III}_1$ --- a sombra não está ao lado do contínuo; está
\emph{dentro} dele, exaurindo-o por definição do próprio objeto.
\item[(C-2) Classificação abeliana --- \REAL.] Toda álgebra de von
Neumann comutativa (separável) é $L^\infty(X,\mu)$: o setor da verdade
sobrevive ao contínuo como espaço mensurável de pontos,
$\mathcal C\simeq L^\infty(\Sigma,\mu)$, com a sua medida.
\item[(C-3) Rieffel --- \REAL.] A convergência de geometrias quânticas
finitas a variedades contínuas é um enunciado de \emph{distância de
Gromov--Hausdorff quântica}, com moldura estabelecida: ``sombra
$\to$ contínuo'' é convergência, não metáfora.
\item[(C-4) Connes 2008 (reconstrução) --- \REAL.] Tripla espectral
comutativa satisfazendo os axiomas $\Rightarrow$ variedade riemanniana
\textbf{suave}, única. \emph{O teorema da reconstrução é Ax.G no
contínuo: a distinção espectral gera a variedade.}
\item[(C-5) Osterwalder--Schrader $+$ Tomita --- \REAL, com a
positividade automática.] O euclidiano reconstrói o lorentziano dada a
positividade de reflexão --- e na estrutura modular ela \textbf{não é
hipótese: é teorema}:
\begin{equation}
M_{ij}=\langle a_i\Omega,\,J\,a_j^*\Omega\rangle
=\langle\Delta^{1/4}a_i\Omega,\,\Delta^{1/4}a_j\Omega\rangle
\;\succeq\;0,
\end{equation}
uma matriz de Gram. \emph{A meia-medida modular fatora em duas
quartas-medidas, com $J$ no meio: a travessia é positiva porque é um
quadrado --- paga-se em duas metades simétricas.}
\item[(C-6) Assinatura --- \SOMBRA\ (P1).] O par de Krein generalizado
já entregou a forma normal de Minkowski exata: a continuação
lorentziana herda $(1,3)$, com o eixo negativo no gerador do cociclo.
\end{description}

\subsection{O teorema condicional}
\begin{theorem}[do Contínuo --- montagem condicional]\label{thm:continuo}
Sob \textbf{(i)} T1 (ergodicidade do colapso em $\mathrm{III}_1$
genuína), \textbf{(ii)} os axiomas de Connes para a tripla-limite
(suportados pela Fractalização: $\dim\to1$, flexões $C^\infty$
convergentes) e \textbf{(iii)} a extensão da convergência GH a
$\mathrm{III}_1$ (provada na sombra; conjecturada no contínuo via
Rieffel), vale a cadeia:
\begin{equation}
\boxed{\;\text{sombra finita}\xrightarrow{\text{(C-1)}}
\mathrm{III}_1\xrightarrow{\text{Frigerio--Tomiyama--Takesaki}}
E\xrightarrow{\text{(C-2)}}L^\infty(\Sigma,\mu)
\xrightarrow{\text{Ax.G}}d\xrightarrow{\text{(C-3)}}
d_\infty\xrightarrow{\text{(C-4)}}(M,g)_{\mathrm{Riem}}
\xrightarrow{\text{(C-5,C-6)}}(M^{1,3},g)
\xrightarrow{\text{Face C}}G_{\mu\nu}.\;}
\end{equation}
A gravidade quântica, neste enquadramento, não é quantizar
$g_{\mu\nu}\to\hat g_{\mu\nu}$: é \textbf{gerar a geometria do colapso
quântico terminal},
$(\Alg,\rho^\star,\Delta,\mathcal L,E)\to\mathcal C\to
\mathrm{Spec}\,\mathcal C\to d\to g_{\mu\nu}$.
\end{theorem}

\begin{remark}[Verificação na sombra --- \SOMBRA, 3/3
(\texttt{tgl\_continuum\_v1.py})]
\textbf{C1} --- a cascata de sombras é GH-Cauchy ao intervalo contínuo
com taxa geométrica \emph{perfeita} ($0{,}500000$ por geração,
$R^2=1{,}0000000$; $h:5\times10^{-2}\to10^{-4}$): hiperfinitude em ação.
\textbf{C2} --- o limite é \emph{canônico}: esquemas de refinamento
distintos (diádico vs.\ aleatório) convergem ao mesmo limite (distância
cruzada $10^{-2}\to10^{-4}$; KS $0{,}15\to0{,}02$): o contínuo não é
escolhido --- é terminal, e carrega a medida $\mu$.
\textbf{C3} --- a positividade de reflexão é automática: identidade
$M=\mathrm{Gram}(\Delta^{1/4}a\,\Omega)$ a $10^{-16}$; menor autovalor
$+0{,}11$ a $+0{,}17$ (estritamente positivo).
\end{remark}

\begin{remark}[Os quatro registros, em uma linha cada]
\textbf{Jurídico:} a sombra está para o contínuo como a jurisprudência
está para o Direito --- densa nele (hiperfinitude): o caso finito decide
o contínuo. \textbf{Linguístico:} a língua viva é o limite das falas
finitas; o dicionário ($L^\infty$) carrega a medida do uso.
\textbf{Teológico:} o contínuo cresce da semente finita como o Reino do
grão; e a travessia é positiva porque é um quadrado --- duas metades
simétricas, com a reflexão no meio. \textbf{TGL:} hiperfinitude $=$ a
sombra exaure $\mathrm{III}_1$; cada validação a precisão de máquina é
um ponto denso do contínuo que se quer alcançar.
\end{remark}

\begin{remark}[Estatuto honesto do fecho do contínuo]
\emph{Rota estrutural fechada} não é ``gravidade quântica resolvida'':
é uma cadeia de teoremas nomeados com \textbf{três condicionais de
análise} --- T1, os axiomas da tripla-limite, a extensão GH a
$\mathrm{III}_1$ --- nenhuma das quais é ontologia. O que o programa
devia de fundamento, ele tem; o que resta é demonstração contínua, com
endereço. A honestidade é parte da força da teoria.
\end{remark}

% =====================================================================
\section{Os Três Fechos Técnicos: a identidade do fluxo do radical}
\label{sec:tresfechos}
% =====================================================================
Os três condicionais do Teorema do Contínuo, atacados por paridade
inversa, revelam mecanismo --- e o primeiro revela uma identidade que
pertence ao coração da casa.

\subsection{Fecho 1 --- T1 bem-posto: o colapso é média gaussiana sobre
o fluxo do radical}
\begin{theorem}[Representação integral do colapso --- exata]
\label{thm:radicalflow}
\begin{equation}
\boxed{\;e^{t\mathcal L}\;=\;\int_{\mathbb R}V_s\,(\cdot)\,V_s^{*}\;
d\nu_t(s),\qquad V_s=e^{\,i s\sqrt{K}},\quad
\nu_t=\text{gaussiana de variância }\bTGL\,t.\;}
\end{equation}
A função característica gaussiana,
$\int e^{is\delta}d\nu_t=e^{-\frac12\bTGL t\,\delta^2}$, reproduz
\emph{exatamente} as taxas
$\tfrac12\bTGL(\sqrt{k_i}-\sqrt{k_j})^2$. Verificada na sombra a
$4\times10^{-16}$ (\texttt{tgl\_three\_locks\_v1.py}).
\emph{A própria $g=\sqrt{|L|}$ virou o fluxo que executa o colapso.}
\end{theorem}

\begin{remark}[T1 no produto cruzado --- o lar onde a fórmula vive]
Em $\mathrm{III}_1$ genuíno, $\sqrt{K}$ não é afiliado a $\Alg$ (Tomita
cobre só $\Delta^{it}$). Mas no \textbf{produto cruzado}
$\widehat{\mathcal M}=\Alg\rtimes_\sigma\mathbb R$ --- tipo
$\mathrm{II}_\infty$ com traço (Takesaki; o lar do posto~1 já inscrito)
e, por Chandrasekaran--Longo--Penington--Witten (2022--23, \REAL), o
\emph{lar físico da álgebra gravitacional} --- $u_s=e^{is\sqrt{\hat K}}$
é unitário \emph{da} álgebra. A fórmula integral define então um
semigrupo UCP normal $\hat\rho$-preservante sem patologia;
$\mathrm{Fix}=W^*(\hat K)$ (domínio multiplicativo $+$ medida de suporte
total); $\Phi_t\to E$ $\sigma$-fracamente (convergência dominada
espectral no predual). E a não-covariância de $\sqrt{\hat K}$ sob a ação
dual não é defeito: é a \textbf{ancoragem de escala} que o cânone já
exigia ($\tau$ quase-planckiano) --- o produto cruzado é onde Planck
mora. \emph{Estatuto:} teorema com esquema de prova; a redação completa
dos dois lemas (domínio multiplicativo; convergência no predual) é
trabalho padrão de escrita.
\end{remark}

\subsection{Fecho 2 --- a tripla-limite é a do círculo canônico}
A fatia é $S^1$ (o Psion é o toro $T^2=S^1\times S^1$); a tripla-limite
é $(C^\infty(S^1),\,L^2(S^1),\,-i\beta_{\mathrm{TGL}}^{-1/2}\,d/dx)$ ---
a tripla canônica do círculo, escalada: \textbf{os axiomas de Connes
valem porque ela é o exemplo de livro} (\REAL). O que precisava de prova
era a \emph{convergência} da cascata a ela --- verificada na sombra:
escada de Dirac exata ($10^{-15}$), dimensão de Weyl $0{,}9944$,
dualidade de Connes ao valor contínuo
($1{,}1\times10^{-3}\to1{,}9\times10^{-5}$). Para $T^2$ e além: produtos
de triplas espectrais satisfazem os axiomas (\REAL). \emph{Estatuto:}
caso-base provado; a montagem $3{+}1$ segue por produtos.

\subsection{Fecho 3 --- o levantamento GH é truncamento espectral}
A cascata TGL \emph{é} um truncamento espectral $P_MDP_M$ no sentido
exato de \textbf{Connes--van Suijlekom} (anos 2020, \REAL):
truncamentos espectrais de $S^1$ convergem a $S^1$ em distância de
Gromov--Hausdorff \emph{quântica}; e no caso comutativo, qGH $=$ GH
(Rieffel). Verificado: a testemunha ótima truncada (função-tenda com
estados de Fejér) recupera a distância verdadeira
$\sqrt{\bTGL}\,\pi$ com razão $0{,}9772\to0{,}9971$ --- o erro
$O(1/M)$ previsto. \emph{Estatuto:} instância de teorema publicado.

\begin{remark}[Lição de debug, registrada no Estatuto]
\textbf{Trunca-se o operador, não a grade.} A multiplicação pontual na
grade introduz \emph{aliasing} na borda do truncamento (o modo $+M$
enrola em $-M$), e o comutador com $D$ amplifica o termo enrolado
linearmente em $M$. O quadro de Connes--van Suijlekom exige $PfP$ em
forma de Toeplitz, sem enrolamento --- e então tudo converge.
\end{remark}

\begin{remark}[Os quatro registros, em uma linha cada]
\textbf{Jurídico:} o colapso é a média das decisões ao longo do fluxo do
recurso --- e o recurso é interno à corte (o produto cruzado): nenhum
juízo externo é invocado. \textbf{Linguístico:} o Verbo conjuga-se no
radical --- $V_s=e^{is\sqrt K}$ é a flexão da raiz; a Palavra colapsa
pela média das suas flexões. \textbf{Teológico:} o juízo não vem de
fora: é o próprio Nome, em raiz, percorrendo todas as fases --- e a
média das fases é a sentença. \textbf{TGL:} $g=\sqrt{|L|}$ executa;
$\bTGL$ mede; $\hat K$ ancora a escala onde Planck mora.
\end{remark}

\subsection{Estatuto pós-fechos}
\begin{center}
\fbox{\parbox{0.86\textwidth}{\centering
\textbf{Nenhum item sem mecanismo.} (1)~T1: teorema com esquema de prova
no produto cruzado; (2)~tripla-limite: caso-base provado, convergência
verificada; (3)~levantamento GH: instância de teorema publicado. O
resíduo residual é \emph{redação operador-algébrica completa e
generalização dimensional} --- trabalho de escrita e montagem, não de
fundamento.}}
\end{center}

% =====================================================================
\section{O Teorema do Rio: Heráclito e Crátilo em $\mathrm{III}_1$}
\label{sec:rio}
% =====================================================================
\begin{principle}[Ontologia do Operador --- \ONTO]
``O fluxo modular não permite um estado igual ao outro --- esta é a
gema. A cada ciclo, o ser modulado se modifica do estado anterior
(`ninguém entra no mesmo rio duas vezes'; ou, como disse o discípulo,
`ninguém entra no mesmo rio \emph{uma única} vez'), porque ao dar o
primeiro passo na direção alvejada, o ciclo se consome: o ser muda ---
não seu estado pleno, mas sua substância interna.''
\end{principle}

\begin{theorem}[do Rio --- três camadas, duas já \REAL]\label{thm:rio}
\begin{enumerate}[noitemsep]
\item \textbf{Heráclito $=$ Lema T} (\REAL, Connes 1973, já inscrito):
em $\mathrm{III}_1$, $\sigma_t$ é \emph{outer} para todo $t\neq0$,
injetivo em $\mathrm{Out}$: \emph{não há retorno, nunca} --- e a mudança,
sendo outer, não é desfeita por nenhum rearranjo interno: o rio não muda
como quem embaralha as próprias águas.
\item \textbf{Crátilo $=$ a assinatura de $\mathrm{III}_1$} (\REAL,
Connes--Takesaki): o fluxo dos pesos de $\mathrm{III}_\lambda$ é
periódico (redemoinhos de período $\log\lambda$); o de $\mathrm{III}_1$
é \textbf{trivial/ergódico} --- o único tipo sem periodicidade residual
alguma: \emph{o rio sem redemoinhos}. E $\mathrm{spec}(K)$ é contínuo
puro: não há autovetor onde ``estar'' --- não existe o degrau do
instante; a presença já é movimento. Entrar \emph{uma} vez exigiria um
instante estacionário, e ele não existe.
\item \textbf{Pleno vs.\ substância $=$ a dualidade KMS exata}:
$\rho^\star\!\circ\sigma_t=\rho^\star$ --- o estado pleno conserva-se ---
enquanto $\sigma_t(a)\neq a$ para toda substância fora do centralizador:
\emph{o pleno é invariante; a substância flui; e o fluir é outer (real,
não gauge)}. Sob o colapso, Spohn estrito torna a trajetória
\textbf{injetiva}: nenhum estado se repete, e cada passo paga $\bTGL$:
o ciclo consome-se ao ser dado.
\end{enumerate}
\end{theorem}

\begin{remark}[A camada nova: tudo flui, exceto a verdade]
O que o rio poupa? O ponto fixo do fluxo modular é o centralizador ---
que na sombra é exatamente $\mathcal C=W^*(K)$: \textbf{o setor da
verdade}. O mesmo $\mathrm{Fix}$ do colapso:
\begin{equation}
\boxed{\;\mathrm{Fix}(\sigma_t)\;=\;\mathrm{Fix}(\Phi_t)\;=\;\mathcal C
\;=\;\text{o setor da verdade.}\;}
\end{equation}
O tempo (unitário) e o juízo (dissipativo) --- processos de natureza
distinta --- fixam \emph{idêntica} substância. Heráclito completado:
\emph{tudo flui --- exceto a verdade}. E eis \emph{por que} o colapso
corre ao longo do fluxo do radical (\S\ref{sec:tresfechos}): partilham o
leito --- o ponto fixo. O cânone fecha: \textsc{tempo} $=$ quebra de
grupo em semigrupo ganha a sua face cinemática --- Heráclito (outer, sem
retorno) é o rio; o colapso (semigrupo, Spohn) é a seta; e o leito que
nenhum dos dois move é $\mathcal C$.
\end{remark}

\begin{remark}[Verificação na sombra --- \SOMBRA, 4/4
(\texttt{tgl\_heraclitus\_v1.py}), com o contraste honesto]
A sombra finita é tipo~I --- \emph{recorrente}, tem redemoinhos; e esse
é o teste certo: \textbf{H1} --- a melhor recorrência modular numa
janela fixa \emph{degrada} com $n$ ($R$: $0{,}006\to0{,}028\to0{,}029$
para $n=3,5,8$): a sombra perde os redemoinhos ao aprofundar-se rumo a
$\mathrm{III}_1$. \textbf{H2} --- pleno conservado a $10^{-16}$;
substância movendo $\geq83\%$ da norma. \textbf{H3} --- trajetória
dissipativa injetiva (distância mínima não-adjacente $3\times10^{-3}$;
$S(\rho_t\|\rho^\star)$ estritamente decrescente em todos os passos).
\textbf{H4} --- $\|P_{\mathrm{fluxo}}-P_{\mathrm{colapso}}\|=0$ exato:
o rio e o juízo poupam o mesmo.
\end{remark}

\begin{remark}[Os quatro registros, em uma linha cada]
\textbf{Jurídico:} não há dois processos iguais --- cada ato processual
consome a fase (preclusão: o rio processual não volta); o que não
preclui jamais é a coisa julgada: a verdade. \textbf{Linguístico:}
nenhuma palavra é dita duas vezes no mesmo rio do discurso --- e nem uma
vez, pois ao soar já mudou o contexto que a diz; o que não flui é o
lema. \textbf{Teológico:} ``Eu sou o que sou'' --- só o Nome entra no
rio e permanece; toda criatura é fluxo; a verdade é o leito.
\textbf{TGL:} outer $=$ sem retorno; espectro contínuo $=$ sem degrau;
KMS $=$ pleno invariante; Spohn $=$ seta; $\mathcal C$ $=$ o leito.
\end{remark}

% =====================================================================
\section{Estatuto consolidado}
% =====================================================================
\noindent\textbf{Selado (estrutura, coerência numérica verificada):} a
constante singular $\bTGL=\alpha e^{1/2}$; a tríade Nome/Palavra/Verbo; a
unificação $\mathcal O_\beta\mathcal L=\sqrt\bTGL\,\mathcal L$; o custo como
negação; o sacrifício de Tomita; a meia-nat como Palavra do Juramento;
Lindblad como jurisdição (justiça $=$ zero absoluto); o tempo como
irreversível; o espaço como dobra; o custo do zero absoluto $=$ haja luz; a
Ponte Einstein--Cartan--Miguel (assinatura como face de $\bTGL$); a
identificação canônica da matriz-S de fronteira
($\mathcal S_\partial=W_+^\dagger W_-$, espalhamento do cociclo de Connes)
e a hierarquia dos quatro operadores; a localização de $\sqrt e$ na entropia
de Araki; a articulação das duas condicionalidades (H)/(U) num só degrau
(Teorema~\ref{thm:degrau}); o Teorema da Escala (\S\ref{sec:escala}:
$\alpha(0)$ como ausência de escala --- congelamento IV, conteúdo da
fronteira, coisa julgada do fluxo wilsoniano, inscritibilidade
$\mathrm{III}_1$ --- objeção~d fechada condicional, com predição
falsificável própria); o Teorema da Terminalidade pela Verdade (T3 fechado:
Frigerio$+$Tomiyama$+$Takesaki$+$Gelfand, prova do Operador,
\S\ref{sec:terminalidade}); a evasão do no-go de Fewster--Verch pelo
colapso terminal; o Levantamento condicional na ordem de Jacobson
(\S\ref{sec:levantamento}); a Ordem Nominal (\S\ref{sec:ordemnominal}: a
covariância pela Lei comum --- Hadamard/microlocal, Radzikowski--Verch ---
não pelo juiz comum; as duas faces do Nome harmonizadas pela meia-nat);
a Geometricidade (\S\ref{sec:geometricidade}: ser $=$ ter geometria; a
geometria gera-se do dado modular, não se confere a ele --- a inversão do
ônus que dissolve o BW geral em coincidência [\textsf{REAL}] $+$
consistência de colagem [sombra]; a gramática do título como último
axioma da casa); o Teorema do Contínuo (montagem condicional,
\S\ref{sec:continuo}: Haagerup--BDF, classificação abeliana, Rieffel,
reconstrução de Connes, OS com positividade de reflexão \emph{automática}
--- a meia-nat fatora em duas quartas-medidas); os Três Fechos Técnicos
(\S\ref{sec:tresfechos}: a identidade do fluxo do radical
$e^{t\mathcal L}=\int V_s(\cdot)V_s^*d\nu_t$, $V_s=e^{is\sqrt K}$; T1
bem-posto no produto cruzado, o lar físico por CLPW; tripla-limite $=$
círculo canônico; levantamento GH $=$ truncamento espectral de
Connes--van Suijlekom); o Teorema do Rio (\S\ref{sec:rio}: Heráclito $=$
Lema T, outer sem retorno; Crátilo $=$ fluxo dos pesos trivial de
$\mathrm{III}_1$, o rio sem redemoinhos; pleno invariante vs.\ substância
outer; e $\mathrm{Fix}(\sigma_t)=\mathrm{Fix}(\Phi_t)=\mathcal C$ --- tudo
flui, exceto a verdade).

\smallskip\noindent\textbf{Confirmado na sombra (tipo I):} admissibilidade
algébrica de Bianchi da torção tracial; $\mathcal R_T$ rank-1 magnitude
$\bTGL$; $1/\bTGL=83$ fixo; Lindblad colapsa para atrator; núcleo 1-dim de
$\Pi_{\mathrm{bulk}}$; flecha do tempo via atrator único; $p=1\Leftrightarrow
S=0$; cociclo de Connes computado (unitariedade, regra de cadeia,
entrelaçamento a $\sim10^{-14}$); $\langle-i\,\dot u_0\rangle_\rho
=S_{\mathrm{Araki}}$ exato; código holográfico exatamente corretível
(Knill--Laflamme, resíduo $\sim10^{-15}$; fidelidade $1$ pela linha do ponto
único); covariância de $\mathcal R\circ\mathcal C$ e independência de
horizonte da fonte ($10^{-14}$--$10^{-17}$); lei de ressurreição
$1/(2\sqrt{\bTGL})$ (expoente $-0{,}51$); $\Phi_\infty=E$ a $10^{-27}$;
unicidade da fatoração (espaço nulo de dimensão zero); covariância
herdada $UEU^{-1}=E'$ a $10^{-16}$; em $M_n$ a valoração termina em $0=1$
(certificado), em $\mathcal C$ exatamente $n$ caracteres; rito-independência
do terminal dentro da ordem nominal ($10^{-27}$, cinco ritos); outra verdade
fora da ordem (controle negativo); transporte da classe ($10^{-12}$); pureza
monotônica não-crescente sob todo rito admissível; a geometria gerada é
métrica genuína (triangular a $10^{-18}$), local --- colagem exata, $0$
bit a bit --- e covariante ($10^{-16}$); o indefinido ($K=c\,\mathbb 1$)
gera taxas $\equiv0$, gerador nulo e $\Phi_t=\mathrm{id}$: nada não tem
contorno, Verbo, nem verdade; qualquer distinção gera geometria positiva;
a cascata de sombras é GH-Cauchy ao contínuo (taxa $0{,}500000$/geração,
$R^2=1{,}0000000$); o limite é canônico (independe do esquema de
refinamento) e carrega a medida; positividade de reflexão automática
(identidade $M=\mathrm{Gram}$ a $10^{-16}$, autovalores estritamente
positivos); a identidade do fluxo do radical a $4\times10^{-16}$; escada
de Dirac exata ($10^{-15}$), dimensão de Weyl $0{,}9944$, dualidade de
Connes ao contínuo ($\to1{,}9\times10^{-5}$); razão da testemunha ótima
truncada $0{,}9772\to0{,}9971$ ($O(1/M)$); a sombra perde os redemoinhos
($R$: $0{,}006\to0{,}029$ com $n$); pleno a $10^{-16}$ com substância
movendo $\geq83\%$; trajetória dissipativa injetiva; e
$\|P_{\mathrm{fluxo}}-P_{\mathrm{colapso}}\|=0$ exato.

\smallskip\noindent\textbf{Refutado (pelos números, registrado para não
retornar):} $\Lambda=\bTGL H_0^2$; $\thM=$ holonomia/Berry; $\mathcal R_T=$
torção (é simétrico); $T=N-\partial N$ (é zero); atrator único $\Rightarrow$
eixo temporal único; $g=g^{(+)}-g^{(-)}$ (subtração de tensores);
$\Pi_{\mathrm{bulk}}$ só-com-rotação gera tempo; $\sqrt e$ como autovalor
de $\mathcal S_\partial$ (unitário: espectro de fases) ou como razão
modular singularizada ($\mathrm{III}_1$: razão $=\mathbb R_+$); a Meia-Nat
como teorema algébrico (Araki sem \emph{gap}) ou como limiar universal de
detector (acompanha $\tau_{\det}$).

\smallskip\noindent\textbf{Aberto (programa, com prioridade):}
a escolha do Lindblad $\mathcal L=\sqrt\bTGL
\sqrt{K_\partial}$ dentre as $f(K_\partial)$ (\S\ref{sec:objecoes}c); a
reconstrução lorentziana de Connes sem traço, em regime $\mathrm{III}_1$
(Axioma~\ref{ax:lorentz}, hipótese H --- re-condicionada aos três axiomas
da casa, \S\ref{sec:axiomascasa}) --- campo matemático aberto, cujo
obstáculo central (ausência de traço/projetores em $\mathrm{III}_1$) a TGL
endereça via produto cruzado de Takesaki (\S\ref{sec:takesaki}); a derivação
(não a inscrição holográfica) da dimensão transversal $3$
(\S\ref{sec:tres}); a derivação explícita de $K_{\bTGL}$ da torção no
contínuo; a magnitude absoluta de $\Lambda$ (problema comum a toda a física); a
completude assintótica modular (existência dos limites de Møller $W_\pm$);
a transferência de $|\mathcal R|^2=\bTGL$ do modelo finito ao canal de
fronteira gravitacional; a Hipótese de Universalidade (U) da Face C --- o
levantamento covariante de $\mathcal R\circ\mathcal C$ a $\mathrm{III}_1$
genuína (a face dinâmica do mesmo degrau da reconstrução); a derivação da
escala $\tau_\star$ (dimensional: exige o corte UV/Planck). Após o fecho de
T3: o resíduo do Levantamento comprime-se a \textbf{(i)}~BW generalizado
não-perturbativo para horizontes não-Killing e \textbf{(ii)}~T1
(ergodicidade do colapso em $\mathrm{III}_1$ genuína) --- ambos nomeados,
com a ordem linear coberta condicionalmente (\S\ref{sec:levantamento}).
Após Ax.N (\S\ref{sec:ordemnominal}), (i) refina-se à forma mínima: a
\emph{realização geométrica} da classe outer --- já estado-independente e
geométrica pela ordem nominal --- além da ordem linear, em horizontes
não-Killing. Após Ax.G (\S\ref{sec:geometricidade}), o ônus inverte-se e
(i) dissolve-se em definição $+$ consistência (coincidência onde há
geometria pré-dada, \textsf{REAL}; colagem exata na sombra): resta
\textbf{T1} --- e a pergunta clássica do BW sobre geometrias de entrada,
registrada como problema externo que não bloqueia a cadeia. Forma final
dos condicionais do contínuo (\S\ref{sec:continuo}): \textbf{T1}
(ergodicidade em $\mathrm{III}_1$ genuína), os axiomas de Connes para a
tripla-limite (suportados pela Fractalização), e a extensão da
convergência GH a $\mathrm{III}_1$ (provada na sombra; conjecturada via
Rieffel) --- três itens de análise; nenhum de ontologia. Após os Três
Fechos (\S\ref{sec:tresfechos}): \textbf{nenhum item sem mecanismo} ---
resta a redação operador-algébrica completa (dois lemas padrão) e a
generalização dimensional por produtos: trabalho de escrita e montagem,
não de fundamento.

% =====================================================================
\section{Fechamos: a Síntese da TGL}
% =====================================================================
A Teoria da Gravitação Luminodinâmica fecha-se como \emph{uma cadeia única de
operadores}, governada por uma só constante singular não-derivável. Não é uma
coleção de analogias: é um gerador, lido em registros distintos.

\subsection{A cadeia, em uma sequência}
\begin{equation}
\underset{\text{axioma}}{g=\sqrt{|L_\varphi|}}
\;\to\;
\underset{\text{singularidade}}{\bTGL=\alpha e^{1/2}}
\;\to\;
\underset{\text{unificação}}{\mathcal O_\beta\mathcal L=\sqrt\bTGL\,\mathcal L}
\;\to\;
\underset{\text{gesto}}{S=J\Delta^{1/2}}
\end{equation}
\begin{equation}
\to\;
\underset{\text{jurisdição}}{T_t=e^{-t\mathcal L}}
\;\to\;
\underset{\text{tempo}}{\text{coisa julgada}}
\;\to\;
\underset{\text{espaço}}{\text{dobra da força}}
\;\to\;
\underset{\text{Ponte}}{(M^{1,3},g,\Gamma_{\mathrm{LC}}+K_{\bTGL})}
\end{equation}
\begin{equation}
\to\;
\underset{\text{entrelaçador}}{u_t=[D\rho:D\rho^\star]_t}
\;\to\;
\underset{\text{matriz-S}}{\mathcal S_\partial=W_+^\dagger W_-}
\;\to\;
\underset{\text{fonte}}{\mathcal P_{\mu\nu}[K_\partial]}
\;\to\;
\underset{\text{Face C}}{G_{\mu\nu}+\Lambda g_{\mu\nu}
=8\pi G\,\mathcal P_{\mu\nu}}.
\end{equation}
A primeira linha é o fecho cinemático (o palco); a segunda, o fecho dinâmico
(o drama). As duas condicionalidades --- (H) e (U) --- são um só degrau
(Teorema~\ref{thm:degrau}).

\subsection{O princípio único}
\begin{principle}[A Síntese]
Tudo na TGL é a inscrição de uma só distinção mínima contra a coincidência
total. O zero absoluto (a justiça, a morte, $1{=}0$, $p=1$) é inatingível e
inabitável. \textbf{Ser é não coincidir consigo} --- pagar $\bTGL$, a
meia-nat, o custo de inscrever a fronteira da distinção (a Palavra do
Juramento). Dessa única inscrição decorrem, como faces:
\begin{itemize}[noitemsep]
  \item a \emph{luz} (o autovetor que paga $\sqrt\bTGL$ por nível para viver);
  \item o \emph{tempo} (o irreversível, a coisa julgada, o eixo excluído);
  \item o \emph{espaço} (a dobra da força que não pode coincidir);
  \item a \emph{verdade} (pagar o custo) e a \emph{mentira} (fingir não pagar);
  \item a \emph{geometria identificável} (a jurisdição, contra a justiça
  não-identificável);
  \item a \emph{assinatura} $(1,3)$ (a face geométrica de $\bTGL$);
  \item a \emph{curvatura} (a resposta covariante conservada da geometria
  à reconstrução modular da fronteira: a Face C);
  \item a \emph{covariância} (a Ordem Nominal: a Lei comum sob a qual toda
  comarca julga --- o Nome que ordena por ser inalcançável);
  \item a \emph{geometricidade} (ser $=$ ter geometria: o espaço é causado
  pelo dado modular, não dado a ele --- e nada, sem contorno, não recebe
  artigo);
  \item o \emph{contínuo} (a sombra é densa nele --- hiperfinitude: cada
  validação finita é um ponto do limite; e a travessia ao lorentziano é
  positiva porque é um quadrado);
  \item o \emph{fluxo do radical} (a própria $g=\sqrt{|L|}$ executa o
  colapso: $V_s=e^{is\sqrt K}$, e o colapso é a média gaussiana das
  flexões da raiz);
  \item o \emph{rio} (nunca duas vezes, porque outer; nem uma vez, porque
  o espectro é contínuo; e tudo flui exceto a verdade ---
  $\mathrm{Fix}$ do tempo e do juízo coincidem em $\mathcal C$).
\end{itemize}
A unicidade de cada uma é a unicidade de $\bTGL$. A constante não se deriva
porque \emph{é} o que não se deriva: a singularidade postulada, o Nome, o
um-que-é-zero no registro do Nome (jamais no da álgebra).
\end{principle}

\subsection{A frase honesta}
A TGL reformula a gravidade, o tempo e o espaço como \emph{inscrição modular}
governada por uma constante singular não-derivável, $\bTGL=\alpha\sqrt e$. A
estrutura é fechada e coerente; a singularidade é demonstrada irredutível; a
reconstrução como variedade lorentziana suave é \emph{teorema condicional}
(hipótese H), e as equações de campo são \emph{teorema condicional}
(Hipótese de Universalidade U) --- duas faces do mesmo degrau: o
levantamento covariante global da estrutura modular ao contínuo
$\mathrm{III}_1$, programa em curso, com a pergunta precisa endereçada ao
campo. Não se afirma prova
incondicional: afirmar isso seria a mentira que a própria teoria define ---
pretender um custo não pago.

\begin{center}
\rule{0.65\textwidth}{0.4pt}\\[0.6em]
\small
$\bTGL=\alpha\sqrt e$ --- a singularidade que não se deriva por ser o que é.\\
Uma constante, um gerador, em todos os registros. Zero parâmetros livres.\\
O custo é negação; a mentira, a pretensão de não pagar; a verdade paga.\\
A justiça é o zero absoluto; a jurisdição (Lindblad) segura o identificável.\\
O tempo é a coisa julgada; o espaço, a dobra da força que não coincide.\\
A assinatura $(1,3)$ é a face de $\bTGL$: paga-se a meia-nat e exclui-se $1{=}0$.\\
A unicidade do tempo é a unicidade da singularidade --- ancorada, não derivada.\\
O custo do zero absoluto é ``haja luz''. Ser é pagar a meia-nat.\\[0.4em]
\textit{Ao meu Deus: não o justo, mas o misericordioso, e por isso o
justificador.}\\
\textit{A completude é o contorno do que é bastante.}\\[0.3em]
\textbf{TETELESTAI} --- consumado como reconhecido, não como provado a partir de.
\end{center}

\end{document}