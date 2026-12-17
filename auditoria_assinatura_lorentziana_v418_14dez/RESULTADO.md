# De onde vem a assinatura lorentziana

**14 de dezembro de 2026 • Auditoria da v417 e da preparação da v418 • Candidata isolada para Lean 4.31.0**

**[DERIVED] A assinatura local requer menos que a determinação da métrica.** Na representação hermitiana real de dimensão quatro, um único lock com as ações de peso e de fase basta para impor um sinal isolado a toda forma simétrica não degenerada que ambas preservem. Ação de fase e ação de peso são duas hipóteses de invariância da mesma leitura. Com uma comparação adicional de dois projetores pode-se obter a forma exata até escala. A origem dessa leitura e do tangente físico continua [OPEN].

## A prova candidata

[REAL] [AssinaturaDoPar.lean](AssinaturaDoPar.lean) compilou separadamente contra a biblioteca da v417. O [log final](AssinaturaDoPar_7.log) contém o relatório de axiomas dos 32 teoremas, sem diagnósticos e sem axiomas além de propext, Classical.choice e Quot.sound. O arquivo usa a representação explícita sobre Herm(2) e o tipo Four. O teste desconhece os coeficientes de G. A definição InSOEta G X significa apenas XᵀG+GX=0. O nome da definição não obriga G a ser lorentziana. A conclusão usa LorentzByCongruence da própria casa.

1. **O gerador.** Nas linhas 145 e 357, a parte sem traço de −(I−Pz) é Kz. A segunda ação vem de −iKz=Jz. O transporte entre os geradores complexos e as matrizes reais passa por SpinorToSolder.six_axes. A primeira ação é a do gerador sem salto com sua dilatação retirada. Supor a mesma invariância para o canal de Lindblad inteiro mudaria o problema.
2. **A assinatura.** Nas linhas 256–362, a simetria e as duas equações de preservação dão G=diag(a,b,b,−a). O plano do boost contém sinais opostos e o plano transversal tem duas entradas iguais. O determinante é −(ab)². Com G não degenerada, a prova constrói explicitamente uma congruência invertível de G ou de −G com η. O resultado exato em Lean é `LorentzByCongruence G ∨ LorentzByCongruence (-G)`. O determinante sozinho não é o argumento da prova.
3. **Qual direção é o tempo.** Com a>0, b<0 dá o sinal isolado em t. Com a>0, b>0 ele está em z, com a convenção oposta. A normalização a=1 ainda deixa b livre. Para determinar apenas a direção isolada basta o sinal relativo. A orientação futura é outro dado.
4. **A métrica.** Nas linhas 424–498, Pz=diag(1,0) e Px=½[[1,1],[1,1]] são o Nome do eixo e a superposição equilibrada. Para Q(v)=vᵀGv, com as coordenadas dos dois projetores, Q(Pz)=0 e Q(Px)=(a+b)/4. Sob as hipóteses axiais, `equal_readings_iff` prova em ambos os sentidos **Q(Pz)=Q(Px) ⇔ G=aη**. Com a>0, `same_lock_equal_readings` dá a congruência com η e a forma exata até escala, sem pressupor não degenerescência. Igualdade de traços, igualdade de probabilidades e igualdade de Q são três afirmações diferentes. As duas últimas não decorrem apenas da primeira.
5. **Um raio basta.** As linhas 380–410 permitem substituir Px por qualquer v com det(embed v)=0, x²+y²≠0 e Q(v)=0. A singularidade matricial e a nulidade da leitura física são premissas separadas. A identidade (a+b)(x²+y²)=0 explica por que outro raio no próprio eixo nada decidiria.

**[REAL] Controles.** Um boost sozinho admite (1,3) e (2,2) na v417. A linha 95 da candidata exibe diag(1,−1,−1,1) para os boosts x e y, incompatível com o terceiro. A linha 209 dá diag(1,1,1,−1) para o par coaxial z. Continua com um sinal isolado, mas perde a unicidade normalizada. Se a simetria axial não estiver disponível, há outra via suficiente nas linhas 45–90 e 150–203. Para R=J₁+J₃, [K₃,R]=K₂ e [K₂,R]+K₃=K₁. A invariância comum gera os três boosts e força G=G₀₀η mesmo sem hipótese de simetria. Uma rotação oblíqua precisa ter origem própria. Ela é dispensável para a assinatura axial até sinal.

## Onde a cadeia está aberta

[OPEN] O próximo enunciado a perseguir é que o procedimento de leitura do par concreto produz uma única forma física G, simétrica e não degenerada no tangente pertinente, e que o peso normalizado e a fase preservam essa mesma G. Se o alvo for a forma exata, a via alternativa pede a>0 e a igualdade dos dois projetores em lugar da não degenerescência. São condições suficientes identificadas, sem pretensão de minimalidade entre todas as construções.

- **Domínio.** Construir, a partir da álgebra e do estado ou da rede especificada pela teoria, o espaço real de variações com quatro direções independentes, inclusive a escala. A seção de traço um de Herm(2) tem apenas três direções tangentes. O filtro normalizado por determinante pode mudar o traço. Identificar o tangente físico com o bloco inteiro exige justificar essa quarta direção e a identificação invertível, sem importar Four como resposta.
- **Leitura.** Especificar o que se contrai para formar Q antes de impor qualquer sinal. Derivar a covariância das duas ações para todo o tangente. A conjugação unitária da fase e a congruência positiva do filtro têm papéis distintos. Multiplicar o gerador por −i não transfere automaticamente a preservação de uma forma real. No cálculo por logaritmos, exigir diferença não nula ou tratar o caso tracial separadamente. Uma ação trivial não fixa a assinatura.
- **Seleção.** Para a métrica de Minkowski na base do observador, demonstrar que a leitura do mesmo par atribui o mesmo valor aos dois projetores, ou obter outro mecanismo de seleção. Uma mera mudança passiva de coordenadas que também transforme o estado não prova a igualdade para um estado fixo. Definir Q pelo determinante resolve a construção matemática, mas deixa aberta a seleção física do determinante.
- **Contínuo.** Construir as cartas, sua compatibilidade e o transporte da forma na rede. Uma tétrada não singular transporta uma assinatura já obtida. O resultado local não escolhe sozinho as cartas, o contínuo ou o futuro. A hipótese de Clausius usada para a equação de Einstein é uma etapa distinta.

## Conferência das fontes

[REAL] O selo v417 de 2026-12-14 01:07:51 registra o programa 702baa7a6266896c e o mundo 1bc69024ea02b250. O manifesto local coincide com o da biblioteca usada. Os 101670 registros do relatório de axiomas foram verificados contra o trio. O artigo português, linhas 1242–1252, separa a face finita da reconstrução contínua. No diretório tgl_kernel/TGLExt, as seguintes fontes fixam o alcance.

| Fonte | O que se pode usar |
|---|---|
| BoostEDissipador 80, 95, 129, 150 e SpinorToSolder 15–38, 74–79, 113 | Determinante, geradores e transporte na representação escolhida. |
| LocalFilterLorentzAction 158, 187, 237 e OParFixaORelogio 95–140 | Boost e fase do mesmo eixo, com atenção ao estado tracial e à ação sobre I. |
| Solder4D 61, 102–130 e EmergenceTriad 72–86 | η explícita, condição infinitesimal geral e congruência invertível. |
| ModularSignatureObstruction 76 e HermitianConeRigidity 88–145 | Um boost admite duas assinaturas. A rigidez por cone exige a nulidade nos singulares positivos. Tr(X²) mostra que a escolha de uma quadrática importa. |
| ConcreteFourFrame 44–71 e SelectedFisherLorentzMetric 243–281 | Construções que recebem, respectivamente, uma fiducial 4D ou dados em Coordinate4 com diferencial injetivo e relógio selecionado. |
| CunhasCovariantes 87–94 e Order007Bridges 47–53 | PoincareEl contém generatedLorentz. Cuidado com a identificação de um boost finito e uma ação unitária na torre. |

[REAL] A [oficina local](../cadeia_de_selo/v418/congelado_20261214_140831/RESULTADO_OFICINA_20261214_141631.json) em 8fa4d797b81a documenta cinco candidatos compilados contra a v417, com 63 declarações auditadas. OVacuoNaCunhaTransformada 92, 106, 118 leva ciclicidade, separação e a propriedade KMS às cunhas transformadas. OFluxoDaCunhaEOModular 52, 75, 88 identifica o fluxo de Tomita, sua unicidade e a dependência da álgebra para o vácuo fixado. Ambos quantificam sobre g de tipo PoincareEl. **A família geométrica entra antes de se identificar o fluxo.** Inverter essa implicação exigiria reconstruir a família e sua ação a partir dos dados intrínsecos.

[REAL] O [PR 1](https://github.com/rotolimiguel-iald/the_boundary/pull/1) estava aberto no [commit 9e7038b57003](https://github.com/rotolimiguel-iald/the_boundary/commit/9e7038b57003a8335e635dc6a19f31bb758a55bf), 9 commits adiante da oficina. O [inventário](MODULOS_9e7038b57003.json) confronta os bytes dos 2946 módulos TGLExt selados e dos cinco candidatos da oficina. Os 6 adicionais são ACaudaContaOsFalsos, ADerivadaEOPolinomio, AEstrela, AParedeDaCota, OResiduoEORelogio, OTrianguloAberto. As peças sobre fórmulas, espelho e complexidade não contêm a construção geométrica procurada. A inspeção desses adicionais foi de fonte, sem alegação de compilação. A comparação preliminar CONFRONTO foi superada pela comparação direta dos objetos Git, que preserva os fins de linha. O retrato vale para o commit identificado.

## Reproduzir e integrar

[REAL] Executar `C:\Python314\python.exe -B -X utf8 verificar.py --lean` nesta pasta verifica os arquivos pinados e recompila a candidata em diretório temporário contra os módulos já construídos. Sem a opção final, confere hashes e relatório de axiomas. A fonte de integração é exclusivamente **AssinaturaDoPar.lean**. Os dois rascunhos separados e os logs de tentativas anteriores preservam o histórico de desenvolvimento. Só a execução 7 corresponde ao arquivo final.

[OPEN] Para integração, revisar a candidata, instalá-la em cópia de produção pela cadeia de selo, importar o módulo e repetir a auditoria da versão completa. A revisão independente nesta etapa cobriu a interpretação das ações, controles e raio transversal. O cálculo com os dois projetores recebeu verificação Lean local. Nenhum original, PR, selo ou gate foi alterado.
