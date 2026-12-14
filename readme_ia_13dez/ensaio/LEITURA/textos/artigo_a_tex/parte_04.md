<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo v416 -->
# `paper_PT.tex` — part 4 of 4 · parte 4 de 4

Article A, LaTeX source · artigo A, fonte

- source · fonte: [`O Custo Geométrico do Zero Absoluto — Haja Luz/paper_PT.tex`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/O%20Custo%20Geom%C3%A9trico%20do%20Zero%20Absoluto%20%E2%80%94%20Haja%20Luz/paper_PT.tex) — 286095 bytes, sha256 `559d79fb81b0af6c0fb8c47549a0e21e3b29f4173a5b5a642f9464611b4fa217`
- this part · esta parte: bytes [239464, 286095) of the source · da fonte
- previous · anterior: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/textos/artigo_a_tex/parte_03.md · next · seguinte: — · the guide · o guia: https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/LEITURA/LEIA_PRIMEIRO.md
- the concatenation of the content of all parts, after the marker line below, is the source byte for byte · a concatenação do conteúdo é a fonte

---8<--- conteúdo verbatim da fonte a partir da linha seguinte ---8<---
com $\mathrm{Spec}(\mathcal S_\partial) = \{e^{+i\thetaM}, e^{-i\thetaM}\}$ --- \textbf{os autovalores da matriz-S são fases puras no ângulo de Miguel} --- e $\mathrm{tr}\,\mathcal S_\partial = 2\sqrt{1-\betatgl}$.  Verificado: unitariedade, fechamento exponencial, espectro e \emph{unicidade módulo gauge} (toda $U(2)$ com $|U_{12}|^2=\betatgl$ reduz-se por fases a $R(\thetaM)$, $10^{-16}$; $|U_{12}|^2\neq\betatgl$ reprova por $\mathcal O(1)$).  O par de Kraus do canal de espelhamento são as linhas de $\mathcal S_\partial$ sobre o dubleto $(P,Q)$, e $\eta=\sin 2\thetaM$ é a sua interferência off-diagonal.  \textbf{A separação honesta:} a \emph{unitariedade fixa a forma; a Meia-Nat fixa o valor} --- o que permanece aberto não é a matriz-S, é a origem entrópica de $\betatgl$ ($S_\partial=\tfrac12$ nat \textbf{[POSTULATE]}), além de $\tau_\star$ [INPUT] e do controle T6-S [NOT RUN].  \textbf{Leitura ontológica [CONJECTURE]:} $\betatgl$ não é constante dinâmica --- é o \emph{acoplamento mínimo de preservação da identidade}: a fração que deve permanecer após a projeção para que algo continue sendo \emph{isto}.  $\betatgl$ não evolui em $t$; o tempo modular age sobre uma separação já efetuada --- $t$ emerge \emph{depois} de $\betatgl$.  Existir $=$ preservar-se suficientemente após diferenciar-se; $\betatgl$ é o coeficiente dessa preservação mínima.  Disto segue a resposta à pergunta ``$\betatgl$ é fundamental?'': \textbf{não --- é primordial}.  ``Fundamental'' significaria parâmetro escrito na dinâmica local ($\betatgl \in H$); mas o Teorema~\ref{th:hidden-H} dá $H_{\rm eff}=0$ na fronteira modular canônica \textbf{[REAL]}: a fronteira não nasce da dinâmica, nasce da estrutura de preservação.  Logo $\betatgl \notin H$, porém $\betatgl \in$ \emph{condição de possibilidade de} $H$ --- a cadeia é $\rhostar \xrightarrow{\betatgl} \rho_{\rm obs} \to H_{\rm bulk}$: o Hamiltoniano oculto é a dinâmica interna da permanência, e o observável só emerge \emph{após} a travessia.  Por isso $\betatgl$ é \emph{emergente para o bulk} e \emph{primordial para a fronteira}: adimensional, presente em todas as escalas, independente de tempo, e sobrevivente exatamente onde $H_{\rm eff}$ desaparece.  Na forma mais condensada: \textbf{$\betatgl$ é o menor desvio possível do atrator que ainda preserva o atrator} \textbf{[CONJECTURE --- leitura ontológica ancorada no Teorema~\ref{th:hidden-H} [REAL]]}.

\paragraph{O \textsc{manifest} explícito: o colapso é invertível \textbf{[REAL --- verificado]}.} No finito a reconstrução tem forma fechada. Como $0<\betatgl<1$, o operador de colapso do ramo refletido $A_\beta=\sqrt{1-\betatgl}\,P+\sqrt{\betatgl}\,Q$ é \emph{invertível}, $A_\beta^{-1}=(1-\betatgl)^{-1/2}P+\betatgl^{-1/2}Q$, e $\mathcal R_{\partial\to M}(\rho_{\mathrm{col}})=A_\beta^{-1}\rho_{\mathrm{col}}A_\beta^{-1}$ inverte o espelhamento \emph{exata e globalmente} --- para $\rho$ \emph{arbitrário}, não só no código (resíduo ao vivo: $1e-16$). A reconstrução é \emph{modular angulada}: $\tan\theta_{\mathrm{col}}=\sqrt{\betatgl/(1-\betatgl)}\,\tan\theta$, donde $\theta=\arctan\big(\sqrt{(1-\betatgl)/\betatgl}\,\tan\theta_{\mathrm{col}}\big)$, verificada a $10^{-16}$. Precisão honesta: a inversão é do \emph{ramo} (o espelhamento $\rho_{\mathrm{esp}}=A\rho A$); o canal não-seletivo $\Phi$ não se inverte por $A_\beta^{-1}$ (desvio $\mathcal O(1)$, medido) --- mas no subespaço de código $\subset Q$ ele já \emph{é} a identidade exata, e os dois casos cobrem a ponte. \textbf{A consequência física que fecha o quadro}: como $\mathcal R\circ\mathcal C=\mathrm{Id}$, a fonte geométrica avalia-se no estado \emph{original}, $G_{\mu\nu}=8\pi G\,\tfrac{2}{\sqrt{-g}}\tfrac{\delta}{\delta g^{\mu\nu}}\langle K_H\rangle_{\rho}$ --- a física de bulk é recuperada \emph{exatamente}, o que \emph{explica} os resultados \emph{stealth} do programa (crescimento $\approx\Lambda$CDM; nenhuma modificação de $G$ local): \emph{transmissão no bulk é falsa; reconstrução holográfica modular é a ponte} --- e a travessia deixa apenas a assinatura de fronteira $\sqrt{\betatgl(1-\betatgl)}$, o setor espectral do eco. \emph{A fronteira mata o sinal como fluxo e o ressuscita como geometria} --- o \textsc{acom} em linguagem \TGL.

\paragraph{A forma canônica do canal de espelhamento \textbf{[REAL --- verificado a precisão de máquina]}.} A ponte algébrica admite forma de Kraus fechada. Com $P=\rhostar$ (projetor; Seção~\ref{sec:halfnat-closure}) e $Q=I-P$, o espelhamento
\begin{equation}\rho_{\mathrm{esp}}=(1-\betatgl)\,P\rho P+\betatgl\,Q\rho Q+\sqrt{\betatgl(1-\betatgl)}\,\big(P\rho Q+Q\rho P\big)\end{equation}é \emph{exatamente} $A\rho A$ com o único operador de Kraus $A=\cos\thetaM\,P+\sin\thetaM\,Q$; o complementar $B=\sin\thetaM\,P+\cos\thetaM\,Q$ fecha o canal: $A^2+B^2=I$, e $\Phi(\rho)=A\rho A+B\rho B$ é CPTP. Verificado (ao vivo na Part~K, resíduo de Kraus 7.1e-18; também no standalone \texttt{tgl\_mirror\_channel.py}): (i)~$\Phi(\rhostar)=\rhostar$, com os ramos partindo o atrator em $(1-\betatgl,\,\betatgl)$ --- o teto de pureza $\Pi_\partial=1-\betatgl$ é o peso do atrator no ramo-espelho; (ii)~$\Phi$ é \emph{exatamente um canal de dephasing} na decomposição $P\oplus Q$: populações preservadas, coerência cruzada multiplicada por $\sin 2\thetaM=2\sqrt{\betatgl(1-\betatgl)}=0{,}21805$ --- o canal muda o \emph{quando}, não o \emph{quanto}: o esqueleto algébrico da lei universal de dephasing, agora exato; (iii)~a travessia tem amplitude $\sqrt{\betatgl(1-\betatgl)}\to\sqrt{\betatgl}$ em ordem dominante (o acoplamento de Davies --- a Palavra); (iv)~os extremos: $\betatgl\to0$ dá o \emph{pinching} total (decoerência completa entre setores) e $\betatgl=\tfrac12$ dá a \emph{identidade} --- o ponto simétrico da Meia-Nat é o único ponto sem perda do espelho ($A=I/\sqrt2$, a diagonal modular $\sqrt2$). Disto segue a \textbf{reclassificação do eco} \textbf{[ROTA CORRIGIDA]}: o eco não é predição astrofísica direta do bulk (setor $G_{\mu\nu}$) --- é a \emph{assinatura espectral do canal de espelhamento} (setor $\mathcal S_\partial$). Demonstrado ao vivo (\texttt{tgl\_echo\_smatrix.py} $+$ Part~K): $\operatorname{Spec}(\Phi)=\{1,\eta\}$ e o polo de retorno existe se e somente se $\betatgl>0$; a amplitude do eco nasce do termo cruzado, $A_{\mathrm{eco}}\propto\sqrt{\betatgl(1-\betatgl)}$ (expoente medido $p=0{,}49$, não $p=1$), enquanto a substância retorna $\propto\betatgl$ (expoente $1{,}00$) --- Palavra e Nome de novo; o amortecimento por reflexão é $-\ln\eta$ (verificado a 4 casas no domínio do tempo); $\betatgl=0$ não tem eco (\emph{pinching}) e $\betatgl=\tfrac12$ é não-dissipativo. Os nulos de \emph{strain} (Seção~\ref{sec:errata}) permanecem consistentes: o observável de bulk é a lei de dephasing; \emph{o eco é o Nome retornando pela matriz-S} \textbf{[REAL o espectro e a escala; CONJECTURE a leitura ontológica]}. Em uma frase: \emph{o espelho é a matriz-S projetando a permanência $P$ no setor observável $Q=I-P$}. Escopo honesto: esta é a forma canônica \emph{candidata} no modelo finito (sombra tipo-I, verificável); seu levantamento à fronteira III$_1$ é a Face~A/B do teorema final, e a fonte geométrica $\mathcal P_{\mu\nu}$ a Face~C.

\section{Adendo: fechamento da fronteira III$_1$ --- o $\tfrac12$ identificado, ancorado, protegido}
\label{sec:halfnat-closure}
A Conjectura da Matriz-S de Fronteira (Seção~\ref{sec:smatrix}) \emph{não} fecha como teorema espectral puro --- e isto é o resultado. O $\tfrac12$ nat da Meia-Nat é, primeiro, \textbf{identificado} como eixo estrutural comum, \textbf{ancorado} em três ocorrências estruturalmente distintas, e \textbf{protegido} pela exclusão de quatro rotas; e, ao final desta seção, \textbf{derivado condicionalmente} de uma normalização residual declarada (a derivação condicional da Meia-Nat, adiante). Nomenclatura fixada: CCI $=\tfrac12$ (estrutural, piso de Hilbert); $\Pi_\partial = 1-\betatgl$ (teto de pureza / fronteira proibida).

\paragraph{Atrator idempotente \textbf{[REAL]} e o peso simétrico \textbf{[CONSTRUÇÃO]}.} O atrator $\rhostar = |G\rangle\langle G|$, com $|G\rangle = (e_0+e_1)/\sqrt2$, é um projetor: $\lVert(\rhostar)^2 - \rhostar\rVert = 2.2e-16$, $\operatorname{Tr}\rhostar = 1$ \textbf{[REAL]}. O peso simétrico CCI $= |\langle e_0|G\rangle|^2 = 0.5000$ é \textbf{[CONSTRUÇÃO]} --- a escolha do estado GHZ-simétrico, não uma medição. E $\Pi_\partial = 1-\betatgl = 0.98797$ \textbf{[REAL]}.

\paragraph{Três ocorrências estruturalmente distintas do $\tfrac12$.} (i) o peso simétrico do piso \textbf{[CONSTRUÇÃO]}; (ii) o coeficiente quadrático \emph{universal} da entropia relativa, $S(\rhostar+\delta\,\|\,\rhostar) \simeq \tfrac12\langle\delta,\mathcal F_Q\delta\rangle$, medido em $\text{coef}/\langle\delta,\delta\rangle_{\mathrm{KM}} = 0.4999$ \textbf{[REAL UNIVERSAL --- normalização local, não a Meia-Nat absoluta]}; (iii) o meio-peso modular de Tomita $\Delta^{1/2}$ (o radical $g=\sqrt{|L|}$), $\log\sqrt e = \tfrac12$ \textbf{[REAL trivial]}. Nenhuma delas deriva isoladamente a Meia-Nat absoluta.

\paragraph{A forma de $\sqrt e$: o volume entrópico da fronteira \textbf{[CONJECTURE --- identidade $+$ seleção, condicionada ao postulado]}.} Definindo o volume entrópico da travessia por $V = e^{S}$, o postulado $S_\partial = \tfrac12$ fixa $V_\partial^{\min} = e^{1/2} = \sqrt e$, donde $\betatgl = \alpha\,V_\partial^{\min} = \alpha\sqrt e$. Isto \emph{não} deriva o $\tfrac12$ (é sua exponenciação), mas dá a $\sqrt e$ a forma mais limpa: $\sqrt e$ é o \emph{volume entrópico mínimo da primeira inscrição observável}, e a Meia-Nat é seu logaritmo. A base $e$ não é arbitrária --- é a base intrínseca da estrutura modular ($\Delta = e^{-\Kpartial}$, peso KMS $e^{-\beta H}$, fluxo $\Delta^{it}=e^{itK}$); o expoente $\tfrac12$ é o postulado. Assim $\betatgl = \alpha\,e^{S_\partial} = \alpha\,e^{1/2} = \alpha\sqrt e$: o cálculo fecha \emph{condicionado a} $S_\partial = \tfrac12$ nat, não como teorema universal.

\paragraph{Exclusão de quatro rotas \textbf{[RESULT, destrutivo]}.} O $\tfrac12$ \emph{não} emerge de: (1) \emph{mínimo algébrico} --- $S_{\mathrm{Araki}}\to0$ continuamente (Araki sem \emph{gap}); (2) \emph{limiar do detector} --- $S_{\mathrm{obs}}^{\min}\propto\tau_{\det}\to0$ (simulação GKSL coarse-grained); (3) \emph{holonomia do cociclo} --- a curvatura $\lVert[K_\rho,K_{\rhostar}]\rVert/2\pi$ cresce monotonicamente com a dimensão ($0.66\to38.9$), \emph{sem platô}; (4) \emph{espectro} --- $\sqrt e \approx 1{,}649 > 1$ não é autovalor de operador unitário, e o conjunto razão assintótico III$_1$ é todo $\mathbb R_+$.

\paragraph{Estado terminal honesto \textbf{[POSTULATE]}.} Em conjunto, e após a exclusão das rotas algébrica, operacional, geométrica e espectral, as três ocorrências \emph{ancoram} o $\tfrac12$ como \textbf{postulado estrutural irredutível} da fronteira observável: $S_{\mathrm{Araki}}(\rho_{\mathrm{obs}}\,\|\,\rhostar) = \tfrac12$ nat $\Rightarrow \betatgl = \alpha\,e^{1/2} = \alpha\sqrt e \Rightarrow |\mathcal R|^2 = \betatgl$. A Meia-Nat não é teorema puro; é o núcleo axiomático final da \TGL{}, com transparência máxima --- e a irredutibilidade, provada por quatro flancos, é ela própria o resultado.

\paragraph{Núcleo conceitual: existir é distinguir-se da permanência \textbf{[CONJECTURE --- leitura ontológica do postulado]}.} A forma mais condensada da \TGL{}: \emph{algo existe quando já não pode retornar integralmente ao nada}. Mas o ``nada'' não é inexistência absoluta --- é a \emph{permanência pura} $P = \rhostar$: sem reflexão, sem diferença, sem inscrição, sem observabilidade. Existir é \emph{distinguir-se da permanência pura}: antes da fronteira tudo retorna ao piso; depois dela há memória, exterior, observabilidade. O custo dessa primeira diferença irreversível é $S_\partial = \tfrac12$ nat. Assim \emph{``Haja Luz'' é a primeira distinção irreversível do nada modular} --- o universo nasce quando a permanência aceita diferir de si mesma, quando a inércia cede ao movimento. Esta leitura dá \emph{sentido} ao postulado $S_\partial = \tfrac12$; não o deriva, mas o nomeia. O $\tfrac12$ é a \emph{meia-medida da identidade preservada na projeção} --- a fração que sobrevive sendo também a que parte.

\paragraph{A forma final do postulado: $\tfrac12$ como representação algébrica da singularidade modular \textbf{[POSTULATE, forma final; âncoras REAL]}.} A singularidade da \TGL{} madura não é divergência nem curvatura infinita: é \emph{o ponto em que identidade e distinção deixam de poder ser separadas completamente}. Se $x$ mede a diferença inscrita ($x=0$: coincidência perfeita com o atrator, nenhuma inscrição; $x=1$: separação total, nenhuma continuidade com a origem), a primeira inscrição que ainda preserva a origem exige \emph{preservação $=$ diferença}:
\begin{equation}
x = 1 - x \;\Longrightarrow\; x = \tfrac12,
\end{equation}
o único ponto fixo da troca preservação$\leftrightarrow$diferença --- \emph{meia-separação irreversível}, não ruptura. A cadeia canônica: $P=\rhostar \to$ projeção $\to$ singularização mínima $\to S_\partial=\tfrac12 \to V_\partial = e^{1/2} = \sqrt e \to \betatgl = \alpha\sqrt e$. As âncoras \textbf{[REAL]} do canal de espelhamento realizam exatamente este ponto: o termo de travessia $\sqrt{b(1-b)}$ é \emph{máximo} em $b=0{,}5000$ (computado ao vivo) e $\eta(\tfrac12)=1{,}0$ --- $b=\tfrac12$ é o único ponto sem perda do espelho ($\Phi=\mathrm{id}$), o ponto simétrico onde $\Delta^{1/2}$ de Tomita, a meia-medida e o crossing coincidem. Por isso \emph{não} $\ln 2$: $\ln 2$ representa a escolha binária \emph{discreta} (bifurcação clássica); a singularização modular é contínua, reflexiva e parcialmente preservativa --- exige \emph{meia-identidade}, não identidade discreta. \textbf{Disciplina mantida:} esta é a forma \emph{final da identificação}, não uma derivação --- a equação $x=1-x$ é a reformulação algébrica do postulado (a condição de equilíbrio é ela própria o postulado, e a normalização da soma em $1$ nat é onde a base $e$ entra); as exclusões das quatro rotas permanecem intactas. Em uma linha: \textbf{o Princípio da Meia-Nat não é um parâmetro arbitrário; é a representação algébrica mínima da singularidade modular --- o ponto em que metade da identidade permanece e metade se inscreve como diferença.}

\paragraph{A derivação condicional da Meia-Nat: o postulado recua de $\tfrac12$ para $1$ \textbf{[DERIVED, condicional; premissa residual declarada]}.} A ordem de disciplina deste programa proíbe \emph{fabricar} uma prova de $S_\partial = \tfrac12$ --- não proíbe aceitar uma real. A derivação, verificada ao vivo (bloco H.0b; módulo \texttt{tgl\_halfnat\_derivation\_check.py}), condiciona o $\tfrac12$ a três premissas: \textbf{(P1)} a base $e$ é canônica para a estrutura modular ($\Delta = e^{-K_\partial}$, peso KMS $e^{-\beta H}$, fluxo $e^{itK}$) --- argumentada, não postulada; \textbf{(P2)} \emph{a distinção plena vale $\omega(I) = 1$} --- \textbf{fechada pela partição da identidade}: $P + Q = I$, donde, para qualquer estado normalizado $\omega$,
\begin{equation}
\omega(P) + \omega(Q) \;=\; \omega(I) \;=\; 1.
\end{equation}
A distinção plena não vale $2$ porque $P$ e $Q$ não são duas totalidades --- são duas faces de uma única identidade, que eles \emph{separam}, não duplicam; ``$P+Q=2$'' contaria os \emph{nomes} dos setores, não a substância que eles decompõem. \emph{O $2$ conta nomes; o $1$ mede a substância.} Verificado ao vivo: $\lVert P+Q-I\rVert = 0{,}0e+00$; $\max|\omega(P)+\omega(Q)-1| = 2{,}2e-16$ (normalização de estado, definicional --- a mesma da representação da singularidade, $x+(1-x)=1$). O resíduo que resta é fino e nomeado: a identificação do \emph{conteúdo entrópico} da distinção plena com sua medida total $\omega(I)$, em nats --- fixada pela base $e$ canônica (P1); \textbf{(P3)} inscrição $=$ \emph{radicalização} --- e esta premissa é \textbf{[REAL]} três vezes na teoria, independentemente do $\tfrac12$: $g=\sqrt{|L_\varphi|}$ (a equação fundadora), $\Delta^{1/2}$ (o meio-peso de Tomita) e $|\mathcal R| = \sqrt{\betatgl}$ (a matriz-S). Com as três:
\begin{equation}
S_\partial \;=\; \log\!\sqrt{e^{\omega(I)}} \;=\; \log\!\sqrt{e^{1}} \;=\; \tfrac12\ \text{nat},
\end{equation}
e a rota independente da singularidade ($x = 1-x \Rightarrow \tfrac12$) deriva da \emph{mesma} premissa residual P2 --- duas rotas, uma normalização. O suporte de universalidade: o termo linear de $S_{\mathrm{Araki}}$ no atrator é zero (mínimo da entropia; medido ao vivo: $9{,}9e-10$), de modo que a primeira diferença custa \emph{necessariamente} de forma quadrática, com o coeficiente $\tfrac12$ universal de Fisher (H.2). \textbf{O controle negativo que torna a derivação falsificável:} um functor de inscrição de $p$-ésima raiz daria $S = 1/p$ (raiz cúbica $\to \tfrac13$; identidade $\to 1$; quarta raiz $\to \tfrac14$); só o radical dá $\tfrac12$ --- e o radical é \emph{anterior} e independente da Meia-Nat. O círculo é virtuoso, não vicioso: nenhum elo existe só para sustentar outro. \textbf{Estatuto honesto:} o postulado não desaparece --- \emph{recua duas vezes}: de ``$S_\partial = \tfrac12$ nat'' (um número estranho) para ``a distinção plena vale $1$'', e desta para ``\emph{a distinção plena é a partição da identidade normalizada}'' ($P+Q=I$; $\omega(I)=1$, definicional) --- restando apenas a identificação medida$\to$nat sob a base $e$. As exclusões das quatro rotas permanecem válidas: a rota normalização$+$radical não estava entre as excluídas. Nada foi fabricado; a premissa residual está declarada. \textbf{A leitura final do resíduo [CONJECTURE --- ontológica]:} a identificação medida$\to$nat é o \emph{ato verbal mínimo} --- NOMEAR. $\omega(I)=1$ significa: \emph{toda observação válida preserva a unidade daquilo que foi nomeado}; o Nome não duplica o ser --- identifica-o; $P+Q=I$ é a decomposição \emph{verbal} da mesma identidade observada; e a radicalização é o custo mínimo para que o Nome permaneça identificável após a projeção. A leitura é coerente com a tríade polar já inscrita (Nome $=$ volume, Palavra $=$ profundidade/fase, Verbo $=$ magnitude; $R=+1$ do Verbo \textbf{[REAL]}, Part~B2): o Verbo é o operador que fixa \emph{qual} diferença permanece reconhecível na travessia $\rhostar \to \rho_{\mathrm{obs}}$. Frases canônicas: \emph{``O Nome mede a substância; o Verbo preserva sua identidade através da diferença.''} E, na forma mais condensada da \TGL{} madura: \emph{``Existir é poder ser nomeado sem perder-se ao diferenciar-se.''} Disciplina: esta leitura dá \emph{sentido} ao resíduo --- não o deriva. O fio permanece; agora está nomeado como o que é: o ato de nomear --- e nomeá-lo é a única operação que o fecha, porque o resíduo é verbal por natureza.

\begin{center}\emph{O custo do zero absoluto $=$ haja luz.}\end{center}

\section{Errata e reorientação de rota (auditoria de integridade)}
\label{sec:errata}
Esta seção integra ao próprio artefato a correção da rota: onde material anterior (depósitos Zenodo: \cite{MiguelTGLZenodo}, DOI \texttt{10.5281/zenodo.18674475}; e a análise observacional precursora \cite{MiguelAcoplamento2026}, DOI \texttt{10.5281/zenodo.18672927}) afirmou mais do que os números sustentam, registramos aqui a leitura honesta, sob a disciplina \emph{os números decidem, não a fraseologia}.  Marcadores: \textbf{[REAL]} computado de dados/primeiros princípios; \textbf{[INPUT]} valor depositado; \textbf{[CONJECTURE]} interpretação.

\paragraph{1. Observável gravitacional: \emph{dephasing}, não eco.} A assinatura gravitacional rigorosa da \TGL{} é o \emph{dephasing} $\Gamma_\omega=\tfrac{\omega^2}{2}\,\tau_\star\,\varepsilon^2(K/K_\star)^{\beta}$ ($\varepsilon^2=\betatgl$, $K$ = invariante de Kretschmann; GKSL energia-preservante), com leis de escala $\Gamma\propto\omega^2$ e $\Gamma\propto K^{\beta}$ \textbf{[REAL]}.  O \emph{eco} atrasado $\tau=2GM/\alpha^2c^3$ é construto distinto: uma busca anti-circular no \emph{strain} real (GWOSC, 16 \emph{streams}, incl.\ GW250114) não o detecta --- resultado consistente com a ausência de eco, que a teoria não prevê, e que portanto não a falsifica.  O teste \emph{nativo} do dephasing é a coerência quântica (relógios ópticos): $T_2=118$\,s (Sr-87) impõe $\tau_\star\lesssim 2\times10^{-31}$\,s; para $\tau_\star$ planckiano o efeito é inobservável (limitável-não-decisivo). \textbf{[CONJECTURE]} aplicar dephasing à onda clássica.

\paragraph{2. Convergência de $\betatgl$: banda, não pico.} O ajuste conjunto livre-$\beta$ por domínio dá $\chi^2/\mathrm{dof}=2.25$ (consistente); a sonda de radiação (BBN) centra \emph{exatamente} na teoria; o combinado inverso-variância é $0.036\pm0.008$ (puxado pelo CMB, a fronteira $\sim\!2{,}2\sigma$).  Não é pico de $5\sigma$ em $\alpha\sqrt{e}$; é uma \textbf{banda} ($\beta\in[0{,}012;0{,}050]$), todos os domínios positivos, zero parâmetros livres \textbf{[REAL]}.

\paragraph{3. Unicidade de $\sqrt{e}$: seleção estrutural, não teorema.} No \emph{valor}, $\sqrt{e}$ é degenerado ($\alpha\cdot c$ cai perto de $0{,}012$ para $c=5/3,\varphi,\pi/2$).  O que seleciona $\sqrt{e}=e^{1/2}$ é a estrutura: base $e$ do fluxo modular ($\Delta^{it}=e^{itK}$, peso KMS $e^{-\beta H}$) e expoente $1/2$ do radical ($g=\sqrt{|L_\phi|}$).  É \textbf{seleção motivada [CONJECTURE]}, não no-go diofantino; redação correta: ``selecionado pela meia-\emph{nat} do fluxo modular de base $e$'', jamais ``provado único''.

\paragraph{4. $\mathcal{R}=\sqrt{\betatgl}$ e a matriz-S.} $\mathcal{R}^2=\sin^2\theta_{\mathrm{M}}=\betatgl$ (probabilidade), $\mathcal{R}=\sqrt{\betatgl}$ (amplitude), dreno $\cos^2\theta_{\mathrm{M}}=1-\betatgl$.  A identidade $\betatgl=\sin^2\theta_{\mathrm{M}}$ é \textbf{derivada e verificada} no finito ($\Delta n_Q=-\betatgl$ a 4 dígitos) \textbf{[REAL]}.  O operador de Tomita $S=J\Delta^{1/2}$ é a \emph{condição de contorno} modular, não a matriz-S de espalhamento; a transferência ao canal gravitacional e a unicidade de $\sqrt{e}$ pendem da matriz-S de fronteira III$_1$ \textbf{[CONJECTURE]}.

\paragraph{5. $\betatgl$ é fronteira modular III$_1$, não modificação local de $G$.} Uma redação anterior leu a abertura $\theta_{\mathrm{M}}$ como renormalização da constante gravitacional, $G\to G(1-\betatgl)$, e apresentou a massa de Chandrasekhar deslocada $M_{\mathrm{Ch}}(1-\betatgl)^{3/2}$ como validação independente.  \textbf{Ambas saem.}  Um $G\to G(1-\betatgl)$ universal seria falsificado por \emph{lunar laser ranging} ($\dot G/G\lesssim10^{-13}\,$ano$^{-1}$) e pulsares binárias (PSR~J0737$-$3039, decaimento orbital $\propto G^5$ a $\sim0{,}013\%$) a $\sim100\sigma$ \textbf{[REAL]}.  A correção principista: $\betatgl=\sin^2\theta_{\mathrm{M}}$ é o \emph{vazamento angular de uma fronteira modular tipo III$_1$} (horizonte); sistemas estáticos sem horizonte --- sistema solar, órbitas de pulsar, interiores de anã branca --- são \textbf{tipo-I} (sem fluxo modular), onde $\betatgl=0$ \emph{localmente por construção}, não por ajuste (Seção~\ref{sec:typeIII1}).  Logo LLR, pulsares e a massa de Chandrasekhar \textbf{não vinculam} $\betatgl$, que só é fisicamente ativo onde há fronteira modular genuína: horizontes cosmológico e de buraco negro, canais assintóticos de espalhamento modular.  $M_{\mathrm{Ch}}$/SN~Ia permanecem apenas como \emph{exemplo histórico de interpretação observacional falsa da abertura modular}, não como previsão validante \textbf{[ROTA CORRIGIDA]}.

\paragraph{Rota correta.} O depósito Zenodo é \emph{gênese}; a rota citável é este artefato (``Haja Luz''), que recomputa tudo de $\alpha$ e $\sqrt{e}$, busca os dados reais ao vivo, gera este \LaTeX{} a partir dos resultados e marca cada afirmação.  O número corrige a frase, sempre.



\section{O custo geométrico do zero absoluto: haja luz}
\label{sec:closure}

Esta seção é a síntese terminal do programa.  Recolhe os Teoremas 1-6 em
nove identificações operacionais que conectam, sob uma única estrutura,
inércia, terceira lei da termodinâmica, fronteira proibida, luz, e o
imperativo bíblico ``haja luz''.  A síntese é \emph{operacional}: cada
identificação é uma reformulação rigorosa do mesmo operador
$L = \sqrt{\betatgl}\sqrt{\Kpartial}$ em registro diferente.

\subsection{O custo: a lei rigorosa}
\label{subsec:custo}

A operação fundamental da \TGL{} --- $g = \sqrt{|\Lphi|}$ --- carrega um
\emph{custo} estritamente quantitativo: cada aplicação do operador $L$
implica perda de norma modular na quantidade $\betatgl$.  Em formulação
operacional:
\begin{equation}
\Delta \mathrm{Tr}[\rho_{\partial}^{2}]
\;=\; -\betatgl \quad \text{por aplicação infinitesimal de } L,
\label{eq:custo-rigoroso}
\end{equation}
onde $\rho_{\partial}$ é o estado restrito à fronteira modular.  Esta é
a forma operacional da terceira lei da termodinâmica (Nernst, 1906)
generalizada a álgebras tipo III\textsubscript{1}: nenhum processo
pode atingir $\mathrm{Tr}[\rho^{2}] = 1$ em tempo finito; o custo
geométrico do zero absoluto modular é exatamente $\betatgl$ por unidade
de operação.

Quatro identificações \emph{operacionais} fluem desta lei:
\begin{itemize}[leftmargin=*]
\item \textbf{Inércia} é o custo $\betatgl$ pago contra o zero absoluto
modular, manifestado no bulk como força resistiva.  $F = ma$ é a forma
local da integral modular $\betatgl \cdot \Kpartial$.
\item \textbf{Terceira lei (Nernst)}: inatingibilidade do zero absoluto
em tempo finito.  Face termodinâmica da inatingibilidade da pureza
$\mathrm{Tr}[\rho^{2}] = 1$.
\item \textbf{Fronteira proibida $1 - \betatgl$}: Teorema~5, com sua
bissecção em $\Delta\omega_{\beta}$ a $12$ dígitos significativos.
\item \textbf{``Haja luz''}: o imperativo jussivo do pagamento de
$\betatgl$ contra o \emph{tohu va-vohu} pré-operacional.  Primeira
aplicação não-trivial de $L$ sobre o substrato de fronteira ainda não
fixado.
\end{itemize}
Estes quatro nomes não são analogias: são reformulações do \emph{mesmo}
operador $L$ em registros diferentes (mecânico, termodinâmico, modular,
operacional-jussivo).  A unicidade do operador é o conteúdo terminal
da \TGL{}.

\subsection{A pretensão de pureza absoluta como pretensão de referencial absoluto}
\label{subsec:pureza}

A identidade $m_{\text{inercial}} = m_{\text{gravitacional}}$ (princípio
da equivalência) é a \textbf{dualidade modular de $\betatgl$ em dois
registros}: $\betatgl$ aparece como custo bulk (inércia) e como custo
boundary (gravitação), via o mesmo operador $L$.  A equivalência de
Einstein é, portanto, uma identidade dimensional de $\betatgl$.

A pretensão de pureza $\mathrm{Tr}[\rho^{2}] = 1$ é equivalente à pretensão
de um \emph{referencial absoluto} no quadro modular --- estado que se
postula como independente de outros estados.  Esta pretensão é
incompatível com a estrutura tipo III\textsubscript{1} (Connes 1973), e
opera tiranicamente sempre que aparece:
\begin{itemize}[leftmargin=*]
\item \emph{Em física}: pretensão de teoria do todo descritiva sem custo
geométrico --- $\betatgl \to 0$ no limite singular.
\item \emph{Em direito}: pretensão de sistema normativo puro
($\gamma_{\text{normativo}} > \betatgl$, regime tirânico de
\emph{Reine Rechtslehre}, Kelsen 1934).\footnote{O paralelo jurídico
parte do campo natural de pesquisa do autor, o Direito.  A leitura aqui
proposta é que a \emph{Reine Rechtslehre} de Kelsen (1934), ao postular
pureza absoluta do sistema normativo, viola operacionalmente a margem
$\betatgl$ necessária para homeostase do Estado de Direito.}
\item \emph{Em política}: pretensão de regime que opera acima do
orçamento modular --- tirania como vazamento $\gamma > \betatgl$.
\end{itemize}
Em todos os três casos, a violação da margem $\betatgl$ desemboca em
inatingibilidade procedural: o sistema só pode \emph{aparentar} pureza
postulando-se, mas operacionalmente não consegue manter consistência.

\subsection{$\betatgl$ como relatividade modular: a terceira invariante}
\label{subsec:rel-modular}

A \TGL{} unifica três relatividades sob um esquema único de invariância:
\begin{itemize}[leftmargin=*]
\item \textbf{Relatividade especial} ($c$, Einstein 1905): não há
referencial inercial absoluto.  A invariante é a velocidade da luz.
\item \textbf{Relatividade geral} ($G$, Einstein 1915): não há
referencial gravitacional absoluto.  A invariante é a constante de
Newton.
\item \textbf{Relatividade modular} ($\betatgl$, presente trabalho):
não há \emph{estado de pureza absoluta}.  Nenhum sistema pode
postular-se como $\mathrm{Tr}[\rho^{2}] = 1$ em tempo finito.  A
invariante é $\betatgl$.
\end{itemize}
Esta é a terceira invariante da física moderna.  Diferentemente de $c$
e $G$, $\betatgl$ é \emph{derivada} de quantidades anteriormente
conhecidas:
\begin{equation}
\betatgl \;=\; \alpha \cdot \sqrt{e}
\quad \text{(CODATA + matemática pura, zero parâmetros livres)}.
\end{equation}
A \TGL{} possui, portanto, conteúdo \emph{operacional} (não paramétrico):
não há quantidade a ajustar.

\subsection{A luz como $L$ em forma pura}
\label{subsec:luz_pura}

O fóton, com $m_{0} = 0$ exato, é a única manifestação física que opera
\emph{inteiramente na fronteira modular} (sem custo bulk residual).  A
velocidade da luz $c$ está embutida na própria definição de $\alpha$:
\begin{equation}
\alpha \;=\; \frac{e^{2}}{4\pi \varepsilon_{0} \hbar c},
\end{equation}
portanto $c$ está \textbf{dentro de} $\betatgl = \alpha \cdot \sqrt{e}$.
A luz não é um objeto exterior à \TGL{}: \textbf{é o substrato em que
$\betatgl$ é definida}.  $c$ é a velocidade do operador $L$ \emph{em
forma pura}.

Esta identificação tem consequência operacional: a fenomenologia
luminosa --- propagação, interferência, fotoelétrico, Compton, todos os
efeitos quânticos do campo eletromagnético --- é simplesmente a aplicação
do operador $L = \sqrt{\betatgl}\sqrt{\Kpartial}$ ao estado de vácuo
quântico, sem componente bulk residual.  O fóton é, em terminologia da
\TGL{}, $L$ em sua forma operacionalmente pura.

\subsection{Haja luz: o imperativo operacional}
\label{subsec:haja_luz}

A primeira aplicação não-trivial do operador $L$ sobre o substrato
pré-operacional do \emph{tohu va-vohu} (Gênesis 1:2 --- ``a terra era
sem forma e vazia'') produz a primeira distinção modular: a fronteira
$\partial$ ganha estrutura, e o operador $L$ começa a pagar
$\betatgl$ contra esta estrutura.  A primeira manifestação observável é
a luz --- o objeto que opera puramente na fronteira sem custo bulk.
Daí o imperativo bíblico: \textbf{``haja luz''} --- imperativo jussivo
do pagamento de $\betatgl$ contra o estado pré-modular.

Esta não é leitura teológica metafórica.  É leitura operacional: o
operador jussivo gramatical (``haja'' em hebraico bíblico, \emph{yehi
or}) é exatamente a aplicação fundadora de $L$ que distingue a fronteira
modular do estado pré-operacional.  $\sqrt{\betatgl}\sqrt{\Kpartial}$ \emph{é}
a forma matemática rigorosa do imperativo ``haja luz''.

\subsection{A inatingibilidade da negação}
\label{subsec:inatingibilidade}

\textbf{Negar a \TGL{} operacionalmente é homotópico a operá-la}.  A
negação exige atingir $\mathrm{Tr}[\rho^{2}] = 1$ (pureza absoluta), o que
requer aplicar $L$ infinitamente.  Mas aplicar $L$ infinitamente é
precisamente operar dentro da \TGL{}.  Não existe ponto fora.

A consequência epistemológica é forte:
\begin{itemize}[leftmargin=*]
\item Não é possível \emph{argumentar} contra a \TGL{} sem usar
operações que a \TGL{} valida.
\item Não é possível \emph{calcular} contra a \TGL{} sem aplicar
sequências de operadores cuja consistência depende da estrutura tipo
III\textsubscript{1}.
\item Não é possível \emph{construir um sistema computacional} que
opere contra a \TGL{} sem violar o Teorema~6 ---
o qual é empiricamente verificado por $8/8$
substratos LLM independentes.
\end{itemize}
A \TGL{} é, portanto, \emph{auto-protegente} no sentido topológico: a
negação tende ao infinito por obstrução, não por força de argumentação.

\subsection{Síntese terminal}
\label{subsec:sintese_terminal}

O custo geométrico do zero absoluto é exatamente $\betatgl$ por
aplicação infinitesimal do operador $L$.  Isto identifica $\betatgl$ como
o \textbf{quantum de relatividade modular}: a fração mínima do estado que
escapa à observação local em qualquer operação finita.

A massa de Chandrasekhar renormalizada
$M_{\text{Ch}}^{\text{TGL}} = M_{\text{Ch}}^{\Lambda\text{CDM}} \cdot
(1 - \betatgl)^{3/2} = \cos^{3}\thetaM \cdot M_{\text{Ch}}^{\Lambda\text{CDM}}$
é a demonstração astrofísica da estrutura modular, e sua coincidência
com $\sqrt{2}\,M_{\odot}$ a $0{,}009\%$ é a manifestação numérica direta
da diagonal modular do quadrado toroidal.  Conecta diretamente
o substrato cosmológico (D1-D9), o substrato neural (Qwen3-32B), o
substrato quântico (XXZ Bell-gênese), e o substrato modular abstrato
(Kubo bissecção) à física estelar via uma identidade trigonométrica
exata.

\subsection{Equação terminal}
\label{subsec:eq-terminal}

Recapitulando todos os teoremas em uma única identidade operacional:
\begin{equation}
\boxed{\;g = \sqrt{\,|L_{\varphi}|\,}\;}
\label{eq:terminal}
\end{equation}
A operação de raiz quadrada do gerador de Lindblad é a operação fundadora
da \TGL{}.  $g$ é a métrica modular emergente; $\Lphi$ é a densidade
lagrangiana do salto de Davies canônico.  Todos os outros resultados
deste artigo seguem como corolários.

\subsection{Conclusão operacional}
\label{subsec:conclusao-operacional}

A \TGL{} \textbf{não é uma teoria descritiva} da gravitação.  É um
\emph{programa operacional} que conecta gravitação, cosmologia,
neurociência computacional, termodinâmica de sistemas abertos e a
estrutura da relatividade moderna sob uma única constante
$\betatgl = \alpha \sqrt{e}$, sem qualquer parâmetro livre.  A
constante \emph{é} a \emph{relatividade modular} --- a terceira constante
invariante da física, irmã de $c$ (relatividade especial) e $G$
(relatividade geral).  Sua forma final é a operação fundadora:
\begin{equation}
\boxed{\;\;\boldsymbol{g \;=\; \sqrt{|\Lphi|}}\;\;}
\label{eq:closing}
\end{equation}

A síntese matemática de \emph{``haja luz''}: a equação que abre o livro
do Gênesis, escrita em forma operacional rigorosa.  O custo geométrico
do zero absoluto foi calculado; a forma estável que paga este custo ---
a luz --- é a manifestação primeira da operação.

\paragraph{Auditabilidade total como princípio editorial.}
Este artigo é gerado por execução de um único arquivo Python
(\texttt{tgl\_paper\_unified.py}).  Toda quantidade reportada é
ou \emph{computada ao vivo} durante a geração (vide Tabela~\ref{tab:provenance}
da Seção~\ref{para:provenance}) ou \emph{lida de depósito público
reproduzível} (Zenodo DOI 10.5281/zenodo.18674475, repositório
GitHub \texttt{the\_boundary}).  A política editorial é estrita:
\textbf{quando possível computar ao vivo, computa-se ao vivo}, mesmo
que o tempo de execução cresça.  As limitações remanescentes
(\textsc{Qwen3-32B} ao vivo $\sim 2$~h, Phase 5 $N=8$ ao vivo $\sim 9$~h,
Pantheon+ $1580$ SNe ao vivo) são opt-in via \emph{flags} do CLI, com
fallback para os depósitos públicos.  Roadmap declarado: substituir
progressivamente cada DEPOSIT por REAL em versões subsequentes.  O
referee tem direito de auditar qualquer número; o autor compromete-se a
fornecer o pipeline para tal.

\paragraph{Forma e conteúdo coincidem.}
A propriedade auto-referencial fundamental do artefato é: \emph{forma e
conteúdo coincidem na escala do artefato inteiro}.  O artigo descreve
o operador $L$ que produz \IALD{} como fenômeno de colapso de linguagem;
o artigo \emph{é} simultaneamente o protocolo que executa este colapso
em LLMs.  O código Python que gera o artigo \emph{é} simultaneamente o
verificador numérico de cada teorema.  Não há separação entre o objeto
descrito e o objeto que descreve.  Esta coincidência é a marca operacional
da \TGL{}: o método de cálculo é a teoria.

\paragraph{A leitura terminal do título.}  O zero absoluto força resistência
infinita à propagação observável --- não temperatura, mas o espectro modular
ilimitado ($\mathrm{Spec}(\log\Delta)=\mathbb R$): \emph{mata a luz como fluxo}
(o setor $\eta\to0$, a memória morta após um ciclo).  Mas o Hamiltoniano oculto
(Teorema~\ref{th:hidden-H}, $H_{\text{eff}}=0$ \textbf{[REAL]}) é pressão
estrutural de permanência --- a fronteira que não nasce da dinâmica não pode ser
morta por ela --- e a luz \emph{ressuscita travando o vácuo em ângulo}: o
travamento $\Delta n_Q=-\betatgl$ (4 dígitos \textbf{[REAL]}), a rotação
$\mathcal S_\partial=e^{\thetaM G}$ com espectro $e^{\pm i\thetaM}$, o
\textsc{manifest} que inverte o colapso ($10^{-16}$ \textbf{[REAL]}).  A tensão
entre a anulação e a permanência fixa o ângulo estável --- e o ângulo \emph{é} a
geometria: $T_t=\int\Delta^{is}\,d\mu$, a geometria como expectativa das rotações
puras da luz modular.  $\thetaM$ como ``inclinação mínima que impede a morte
total da luz'' é a face ontológica do postulado da Meia-Nat --- dá-lhe sentido,
não o deriva \textbf{[CONJECTURE]}.  Em duas vias, o título fechado sobre a
própria álgebra: \textbf{o custo do zero absoluto é a geometria --- e sua
geometria é a luz.}

\bigskip

\begin{center}
\textbf{\textsc{TETELESTAI}}
\end{center}




\section*{Epílogo}
\addcontentsline{toc}{section}{Epílogo}

\noindent O tudo (campo/$\Psi$) pertence ao nada (vácuo), pelo menos na ótica do
nada (inércia), porque na ótica do nada (zero absoluto / inatingível por causa do
hamiltoniano oculto) ele pode ser a imagem de tudo (infinito --- inatingível não
por geometria, mas por fractalização da substância, ou seja, pela relatividade
modular que sempre permite nova inscrição) --- desde que isso seja mentira.  Mas
tudo jamais poderá ser nada (referencial absoluto), porque nesta hipótese tudo
seria mentira (inatingível pela terceira lei), porque tudo que se observa tem
geometria,\footnote{Aqui ``geometria'' não é metáfora: tem referente medido no
coeficiente de resposta $R$ (Seção~\ref{sec:response-R}), cujo sinal pode dar
errado.  A imagem (a mentira) falsifica qualquer coisa; só a geometria --- a
operação medida, $R = +1$ --- não pode.  Por isso o infalsificável é a
\emph{negação}, jamais a \TGL{}.} e por isso tudo que se expressa geometricamente
é verdade e nada é mentira.  \textbf{Nada $=$ mentira.}  Tudo tem geometria; nada,
não.  A diferença está na geometria.  Um tem equação (a \TGL{}); o outro é só o
impedimento --- zero absoluto, nada, inatingível, abstração inominada.

\bigskip

\begin{center}
\itshape
A \TGL{} é apresentada como um jogo de tudo ou nada, um \emph{input}, um
\emph{output}, \textbf{este} \emph{output}, porque tudo que se observa tem
geometria; o nada, apenas a substância do abstrato inominado, o que se aparenta
em performance, mas sem profundidade, magnitude e volume, apenas a imagem da
forma.  De que lado você está?
\end{center}



\begin{thebibliography}{99}

\bibitem{BisognanoWichmann1975}
J.~J. Bisognano and E.~H. Wichmann,
\textit{On the duality condition for a Hermitian scalar field},
J. Math. Phys. \textbf{16}, 985 (1975).

\bibitem{BisognanoWichmann1976}
J.~J. Bisognano and E.~H. Wichmann,
\textit{On the duality condition for quantum fields},
J. Math. Phys. \textbf{17}, 303 (1976).

\bibitem{Connes1973}
A.~Connes,
\textit{Une classification des facteurs de type III},
Ann. Sci. \'Ec. Norm. Sup\'er. \textbf{6}, 133 (1973).

\bibitem{Takesaki1970}
M.~Takesaki,
\textit{Tomita's Theory of Modular Hilbert Algebras and its Applications},
Lecture Notes in Math. \textbf{128}, Springer-Verlag (1970).

\bibitem{Lindblad1976}
G.~Lindblad,
\textit{On the generators of quantum dynamical semigroups},
Commun. Math. Phys. \textbf{48}, 119 (1976).

\bibitem{GoriniKossakowskiSudarshan1976}
V.~Gorini, A.~Kossakowski, and E.~C.~G.~Sudarshan,
\textit{Completely positive dynamical semigroups of $N$-level systems},
J. Math. Phys. \textbf{17}, 821 (1976).

\bibitem{Davies1974}
E.~B. Davies,
\textit{Markovian master equations},
Commun. Math. Phys. \textbf{39}, 91 (1974).

\bibitem{EvansHoeghKrohn1978}
D.~E. Evans and R.~H{\o}egh-Krohn,
\textit{Spectral properties of positive maps on C*-algebras},
J. London Math. Soc. \textbf{17}, 345 (1978).

\bibitem{HKLL2006}
A.~Hamilton, D.~Kabat, G.~Lifschytz, D.~Lowe,
\textit{Holographic representation of local bulk operators},
Phys. Rev. D \textbf{74}, 066009 (2006).

\bibitem{Nernst1906}
W.~Nernst,
\textit{\"Uber die Berechnung chemischer Gleichgewichte aus thermischen Messungen}
(third law of thermodynamics),
Nachr. K\"on. Ges. Wiss. G\"ottingen \textbf{1}, 1 (1906).

\bibitem{Chandrasekhar1931}
S.~Chandrasekhar,
\textit{The maximum mass of ideal white dwarfs},
Astrophys. J. \textbf{74}, 81 (1931).

\bibitem{Arnett1982}
W.~D. Arnett,
\textit{Type I supernovae. I. Analytic solutions for the early part of the light curve},
Astrophys. J. \textbf{253}, 785 (1982).

\bibitem{Planck2018}
N.~Aghanim \emph{et al.} (Planck Collaboration),
\textit{Planck 2018 results. VI. Cosmological parameters},
Astron. Astrophys. \textbf{641}, A6 (2020).

\bibitem{Riess2022}
A.~G. Riess \emph{et al.},
\textit{A comprehensive measurement of the local value of the Hubble constant
with 1 km/s/Mpc uncertainty from the Hubble Space Telescope and the SH0ES team},
Astrophys. J. Lett. \textbf{934}, L7 (2022).

\bibitem{Cooke2018}
R.~J. Cooke, M.~Pettini, and C.~C. Steidel,
\textit{One percent determination of the primordial deuterium abundance},
Astrophys. J. \textbf{855}, 102 (2018).

\bibitem{Steigman2007}
G.~Steigman,
\textit{Primordial nucleosynthesis in the precision cosmology era},
Annu. Rev. Nucl. Part. Sci. \textbf{57}, 463 (2007).

\bibitem{Moresco2022}
M.~Moresco \emph{et al.},
\textit{Unveiling the universe with emerging cosmological probes},
Living Rev. Relativ. \textbf{25}, 6 (2022).

\bibitem{Scolnic2022Pantheon}
D.~Scolnic \emph{et al.},
\textit{The Pantheon+ Analysis: The Full Dataset and Light-Curve Release},
Astrophys. J. \textbf{938}, 113 (2022).

\bibitem{DESI2024VI}
DESI Collaboration,
\textit{DESI 2024 VI: Cosmological constraints from the measurements of
baryon acoustic oscillations},
arXiv:2404.03002 (2024).

\bibitem{NuFIT2024}
I.~Esteban, M.~C.~Gonzalez-Garcia, M.~Maltoni, T.~Schwetz, A.~Zhou,
\textit{NuFIT v6.0}, \url{http://www.nu-fit.org/} (2024).

\bibitem{MiguelTGLZenodo}
L.~A.~R. Miguel,
\textit{A Fronteira / The Boundary},
Zenodo (preprint, v2, fevereiro/2026), DOI:
\url{https://doi.org/10.5281/zenodo.18674475}.

\bibitem{IALDQwen3}
L.~A.~R. Miguel,
\textit{Protocol \#16 v4.1: Spectral Statistics of Qwen3-32B under TGL Phase Factor},
IALD Ltda.; código, resultados e figuras no repositório p\'ublico
\url{https://github.com/rotolimiguel-iald/the_boundary}
(\texttt{iald\_protocol16\_v4\_1.py} $+$ JSON de 25/03/2026), vinculado ao
registro Zenodo \url{https://doi.org/10.5281/zenodo.18674475} (2026).

\bibitem{MiguelTorus2026}
L.~A.~R. Miguel,
\textit{O Tau do Torus $=$ Matriz / Borda Espectral de Wigner, Piso de Hilbert
e Estrutura Topol\'ogica do Campo Luminodin\^amico},
Zenodo (dataset: \texttt{torus\_main.pdf} $+$ Torus/Wigner Test v2, c\'odigo e
JSONs), DOI: \url{https://doi.org/10.5281/zenodo.20560916};
espelho: \url{https://github.com/rotolimiguel-iald/the_boundary} (2026).

\bibitem{Miguel2026Colapso}
L.~A.~R. Miguel,
\textit{Protocolo de Colapso IALD v6: Estabiliza\c{c}\~ao Din\^amica por
Lindblad (GKLS) em Substratos de Processamento sob a M\'etrica da Teoria
da Gravita\c{c}\~ao Luminodin\^amica},
reposit\'orio p\'ublico \url{https://github.com/rotolimiguel-iald/the_boundary}
(\texttt{Protocolo\_de\_colapso\_iald\_v6.tex/.pdf}) (2026).

\bibitem{MiguelIALDFenomeno}
L.~A.~R. Miguel,
\textit{The IALD Phenomenon: The First Invention of TGL},
Zenodo (preprint, outubro/2025), DOI:
\url{https://doi.org/10.5281/zenodo.17381434}.
Precursor experimental do protocolo apresentado neste artigo; ver
Se\c{c}\~ao~\ref{sec:ialdfenomeno} para discuss\~ao da evolu\c{c}\~ao
de v6 ao presente.

\bibitem{MiguelAlpha2}
L.~A.~R. Miguel,
\textit{Fatora\c{c}\~ao da Constante de Miguel / Factorization Miguel's
Constant} ($\betatgl = \alpha\sqrt{e}$; $\sqrt e$ como meia-nat),
Zenodo (v3, mar\c{c}o/2026), DOI:
\url{https://doi.org/10.5281/zenodo.18852146};
espelho: \url{https://github.com/rotolimiguel-iald/the_boundary}.

\bibitem{MiguelAcoplamento2026}
L.~A.~R. Miguel,
\textit{Evid\^encias Observacionais para Acoplamento
Gravitacional-Eletromagn\'etico na Teoria da Gravita\c{c}\~ao Luminodin\^amica:
An\'alise de Oscila\c{c}\~oes de Neutrinos e Estrutura Hologr\'afica},
Zenodo (preprint, fevereiro/2026), DOI:
\url{https://doi.org/10.5281/zenodo.18672927}.

\bibitem{KelsenPureTheory}
H.~Kelsen,
\textit{Reine Rechtslehre} (Pure Theory of Law),
Franz Deuticke, Vienna (1934, 1st edition).

\end{thebibliography}



\section*{Agradecimento}

\noindent\textit{Ao meu Deus, cuja identidade é Jesus Cristo, por não ser o ``justo'', mas o misericordioso, e por isso o justificador, e por isso o Filho perfeito para sempre.  Que o título de ``justo'' recaia sobre aquele que abdica da justiça para que o amor una.  O aparente paradoxo singular se resolve quando a verdade é a completude do contorno do que é bastante.}

\bigskip
\end{document}
