import TGLExt.AMorteNoPocoComoSinal
import TGLExt.OPsiBitDaFormula
import TGLExt.ALarguraEAResolucao
import TGLExt.AMaquinaDasMortesDecide


/-!
# A Pedra da Máquina

Leitura [ONTO]: a máquina é tripla: a letra mata (corte); o par se forma (módulo leitor); a projeção
se forma (módulo leitura). Não é só 1 = 1: é 1 = 1 = V. Sem o índice, a máquina falha a referência
da relação.

A lei de leitura da letra é `x l.var == l.pos` (`OPsiBitDaFormula.regraDeLeitura`): a fórmula central
{[1 = 1 = V][1 = 0 = F]} aplicada a uma posição. O índice é `l.var`: diz a que letra a leitura se
refere.

## O que fica provado

1. ★ `as_duas_faces_do_indice`: no mesmo índice, a leitura que afirma e a leitura que nega dão valores
   opostos em toda palavra: 1 = 1 = V de um lado, 1 = 0 = F do outro.
2. ★ `sem_o_indice_a_relacao_falha`: a fórmula {x_i, ¬x_j}, com i ≠ j, tem Nome; mas, se o par se
   formasse sem conferir o índice (uma cláusula que afirma i junto de uma que nega j), o resultado
   seria a cláusula vazia, que nenhuma palavra satisfaz. O par só é fiel quando as duas cláusulas
   falam da mesma letra.
3. ★ `a_maquina_e_tripla`: a morte de uma letra é as três peças ao mesmo tempo. Corte: nenhuma
   cláusula escrita pela morte contém a letra (`a_morte_apaga_a_letra`). Par: o que a morte escreve
   conta as cláusulas sem a letra mais o produto das que só a afirmam pelas que só a negam
   (`o_tamanho_da_morte`). Projeção: uma palavra satisfaz tudo o que a morte escreve se e só se
   alguma das duas faces da letra satisfaz a fórmula (`a_morte_e_a_projecao`).
4. ★ `o_indice_refere_a_relacao`: a morte é fiel (`a_morte_e_fiel`), a última morte dá o veredito
   (`o_veredito_da_ultima_morte`) e, sem o índice, a relação falha.
5. ★ `o_par_e_resolucao`: cada cláusula que a morte escreve deriva-se da fórmula por resolução
   (`a_morte_e_resolucao`); e, se a fórmula não tem Nome, as mortes derivam a cláusula vazia
   (`sem_nome_as_mortes_refutam`).
6. ★ `a_maquina_na_fita`: na fita, a máquina recebe só a fórmula, escreve o veredito de SAT
   (`AMaquinaDasMortesDecide.a_ponte`) e para dentro de `tempo L M` passos, sendo `L` o comprimento
   da entrada e `M` a maior sombra (`tamanho`), com `tempo L M ≤ 400·(L+1)³·(M+1)³`. Na fita, o
   índice é a posição: a letra i ocupa as casas 2i (afirma) e 2i+1 (nega).

## Onde mora o custo

O índice e a projeção fazem a máquina acertar; não a fazem barata. O relógio é polinomial em `L` e em
`M`, e o custo mora em `M`, isto é, no par: cada morte multiplica as cláusulas que só afirmam a letra
pelas que só a negam. Com largura logarítmica a sombra fica polinomial e a máquina está em P
(`AMaquinaDasMortesDecide.a_largura_logaritmica_esta_em_P`). Para toda fórmula, não: como o par é
resolução, as sombras, sem as tautologias, formam uma refutação por resolução com no máximo
(L+1)·M cláusulas, e nas fórmulas dos pombos toda refutação por resolução tem tamanho exponencial,
em qualquer ordem das letras [KNOWN, Haken 1985]; logo `M` é exponencial nelas (o passo das sombras à
refutação é argumento, fora do kernel). A cota polinomial de `M` para toda fórmula não é afirmada: a
máquina padrão que recebe só a fórmula, com o leitor dentro da transição, em tempo polinomial
(`AFronteira`), segue [OPEN].
-/
set_option autoImplicit false

namespace TGLExt.APedraDaMaquina

open TGLExt TGLExt.TraducaoTuring TGLExt.AFronteiraNaLinguaClassica

variable {n : ℕ}

/-- ★ **AS DUAS FACES DO ÍNDICE.** No mesmo índice, a leitura que afirma e a leitura que nega dão
valores opostos em toda palavra. -/
theorem as_duas_faces_do_indice (i : Fin n) (x : Fin n → Bool) :
    OPsiBitDaFormula.regraDeLeitura ⟨i, true⟩ x = !OPsiBitDaFormula.regraDeLeitura ⟨i, false⟩ x := by
  cases hx : x i <;> simp [OPsiBitDaFormula.regraDeLeitura, hx]

/-- ★ **SEM O ÍNDICE, A RELAÇÃO FALHA.** A fórmula {x_i, ¬x_j}, com i ≠ j, tem Nome; o par formado
sem conferir o índice é a cláusula vazia, que nenhuma palavra satisfaz. -/
theorem sem_o_indice_a_relacao_falha (i j : Fin n) (hij : i ≠ j) :
    SAT [[(⟨i, true⟩ : Literal n)], [⟨j, false⟩]] ∧
      ∀ x : Fin n → Bool,
        satisfeita (AMorteNoPocoComoSinal.tira i [(⟨i, true⟩ : Literal n)] ++
          AMorteNoPocoComoSinal.tira j [(⟨j, false⟩ : Literal n)]) x = false := by
  refine ⟨⟨fun k => decide (k = i), ?_⟩, ?_⟩
  · intro C hC
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hC
    rcases hC with rfl | rfl
    · simp [satisfeita, Literal.vale]
    · simp [satisfeita, Literal.vale, Ne.symm hij]
  · intro x
    simp [AMorteNoPocoComoSinal.tira, satisfeita]

/-- ★ **A MÁQUINA É TRIPLA.** A morte de uma letra é corte (a letra sai de toda cláusula escrita),
par (o produto das cláusulas que só a afirmam pelas que só a negam) e projeção (a palavra satisfaz o
que a morte escreve se e só se alguma das duas faces da letra satisfaz a fórmula). -/
theorem a_maquina_e_tripla (i : Fin n) (φ : CNF n) :
    (∀ E ∈ AMorteNoPocoComoSinal.morte i φ, ∀ l ∈ E, l.var ≠ i) ∧
    (AMorteNoPocoComoSinal.morte i φ).length =
      (φ.filter fun C => !AMorteNoPocoComoSinal.afirma i C && !AMorteNoPocoComoSinal.nega i C).length +
        (φ.filter fun C => AMorteNoPocoComoSinal.afirma i C && !AMorteNoPocoComoSinal.nega i C).length *
          (φ.filter fun D => AMorteNoPocoComoSinal.nega i D && !AMorteNoPocoComoSinal.afirma i D).length ∧
    (∀ x : Fin n → Bool, (∀ E ∈ AMorteNoPocoComoSinal.morte i φ, satisfeita E x = true) ↔
      ∃ b : Bool, ∀ C ∈ φ, satisfeita C (Function.update x i b) = true) :=
  ⟨AMorteNoPocoComoSinal.a_morte_apaga_a_letra i φ, AMorteNoPocoComoSinal.o_tamanho_da_morte i φ,
    fun x => AMorteNoPocoComoSinal.a_morte_e_a_projecao i φ x⟩

/-- ★ **O ÍNDICE REFERE A RELAÇÃO.** A morte é fiel, a última morte dá o veredito e, sem o índice,
a relação falha. -/
theorem o_indice_refere_a_relacao :
    (∀ (i : Fin n) (φ : CNF n), SAT φ ↔ SAT (AMorteNoPocoComoSinal.morte i φ)) ∧
    (∀ φ : CNF n, SAT φ ↔ AMorteNoPocoComoSinal.mortes (List.finRange n) φ = []) ∧
    (∀ i j : Fin n, i ≠ j →
      SAT [[(⟨i, true⟩ : Literal n)], [⟨j, false⟩]] ∧
        ∀ x : Fin n → Bool,
          satisfeita (AMorteNoPocoComoSinal.tira i [(⟨i, true⟩ : Literal n)] ++
            AMorteNoPocoComoSinal.tira j [(⟨j, false⟩ : Literal n)]) x = false) :=
  ⟨AMorteNoPocoComoSinal.a_morte_e_fiel, AMorteNoPocoComoSinal.o_veredito_da_ultima_morte,
    sem_o_indice_a_relacao_falha⟩

/-- ★ **O PAR É RESOLUÇÃO.** Cada cláusula que a morte escreve deriva-se da fórmula por resolução; e,
se a fórmula não tem Nome, as mortes derivam a cláusula vazia. -/
theorem o_par_e_resolucao (φ : CNF n) :
    (∀ (i : Fin n) (ψ : CNF n), (∀ C ∈ ψ, ALarguraEAResolucao.Deriva φ C) →
      ∀ E ∈ AMorteNoPocoComoSinal.morte i ψ, ALarguraEAResolucao.Deriva φ E) ∧
    (¬ SAT φ → ALarguraEAResolucao.Deriva φ []) :=
  ⟨fun i ψ h => ALarguraEAResolucao.a_morte_e_resolucao i ψ φ h,
    ALarguraEAResolucao.sem_nome_as_mortes_refutam φ⟩

/-- ★ **A MÁQUINA NA FITA.** A máquina recebe só a fórmula, escreve o veredito de SAT e para dentro
de `tempo L M` passos, sendo `L` o comprimento da entrada e `M` a maior sombra; e
`tempo L M ≤ 400·(L+1)³·(M+1)³`. -/
theorem a_maquina_na_fita (f : List (List (ℕ × Bool))) :
    AMaquinaDasMortesNaFita.algo f = decideSAT f ∧
      AMaquinaDasMortesNaFita.Runs
        (AMaquinaDasMortesNaFita.tempo (codificaSoFormula f).length (AMaquinaDasMortesNaFita.tamanho f))
        (Turing.initList AMaquinaDasMortesNaFita.mortesTM (codificaSoFormula f))
        (Turing.haltList AMaquinaDasMortesNaFita.mortesTM [AMaquinaDasMortesNaFita.algo f]) ∧
      AMaquinaDasMortesNaFita.tempo (codificaSoFormula f).length (AMaquinaDasMortesNaFita.tamanho f) ≤
        400 * ((codificaSoFormula f).length + 1) ^ 3 * (AMaquinaDasMortesNaFita.tamanho f + 1) ^ 3 :=
  ⟨AMaquinaDasMortesDecide.a_ponte f, AMaquinaDasMortesNaFita.execucao f,
    AMaquinaDasMortesNaFita.tempo_poli _ _⟩

end TGLExt.APedraDaMaquina
#print axioms TGLExt.APedraDaMaquina.as_duas_faces_do_indice
#print axioms TGLExt.APedraDaMaquina.sem_o_indice_a_relacao_falha
#print axioms TGLExt.APedraDaMaquina.a_maquina_e_tripla
#print axioms TGLExt.APedraDaMaquina.o_indice_refere_a_relacao
#print axioms TGLExt.APedraDaMaquina.o_par_e_resolucao
#print axioms TGLExt.APedraDaMaquina.a_maquina_na_fita
