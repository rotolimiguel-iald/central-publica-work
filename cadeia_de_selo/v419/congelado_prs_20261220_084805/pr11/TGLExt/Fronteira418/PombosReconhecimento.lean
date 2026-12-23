import TGLExt.Fronteira418.PombosNoPoco

/-!
# Reconhecimento computável do certificado dos pombos

Uma única decisão booleana verifica todas as condições do certificado: menos
buracos que pombos, presença dos blocos, positividade, disjunção e as cláusulas
negativas. A decisão é computável e equivale à existência do certificado formal.

O candidato `(p, b, bloco, comp)` é um dado de entrada; este módulo não procura
esse candidato no espaço de todos os grafos.
-/
set_option autoImplicit false

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- Igualdade computável dos literais, pelos seus dois campos. -/
local instance {n : ℕ} : DecidableEq (Literal n) := fun a b => by
  cases a with
  | mk i s =>
    cases b with
    | mk j t =>
      exact decidable_of_iff (i = j ∧ s = t) (by simp)

/-- A decisão computável da forma certificada dos pombos. -/
def validaCertificado {n : ℕ} (φ : CNF n) (p b : ℕ)
    (bloco : Fin p → Clausula n) (comp : Fin n → Fin b) : Bool :=
  decide (b < p) && (
    ((List.finRange p).all fun i => decide (bloco i ∈ φ)) && (
      ((List.finRange p).all fun i => (bloco i).all fun l => l.pos) && (
        ((List.finRange p).all fun i => (List.finRange p).all fun j =>
          (bloco i).all fun l => (bloco j).all fun l' =>
            decide (l.var = l'.var → i = j)) &&
        ((List.finRange n).all fun u => (List.finRange n).all fun v =>
          decide (u ≠ v → comp u = comp v →
            ([⟨u, false⟩, ⟨v, false⟩] : Clausula n) ∈ φ)))))

/-- Toda resposta positiva produz o certificado formal. -/
def certificado_de_valido {n : ℕ} (φ : CNF n) (p b : ℕ)
    (bloco : Fin p → Clausula n) (comp : Fin n → Fin b)
    (h : validaCertificado φ p b bloco comp = true) : CertificadoPombo φ := by
  simp only [validaCertificado, Bool.and_eq_true, List.all_eq_true,
    decide_eq_true_eq] at h
  rcases h with ⟨hlt, hmem, hpos, hdisj, hneg⟩
  refine {
    p := p
    b := b
    bloco := bloco
    comp := comp
    mem := ?_
    positivo := ?_
    disj := ?_
    neg := ?_
    menor := hlt
  }
  · intro i
    exact hmem i (List.mem_finRange i)
  · intro i l hl
    exact hpos i (List.mem_finRange i) l hl
  · intro i j l hl l' hl'
    exact hdisj i (List.mem_finRange i) j (List.mem_finRange j) l hl l' hl'
  · intro u v huv hc
    exact hneg u (List.mem_finRange u) v (List.mem_finRange v) huv hc

/-- Todo certificado formal passa na decisão booleana. -/
theorem valido_de_certificado {n : ℕ} (φ : CNF n) (H : CertificadoPombo φ) :
    validaCertificado φ H.p H.b H.bloco H.comp = true := by
  simp only [validaCertificado, Bool.and_eq_true, List.all_eq_true,
    decide_eq_true_eq]
  refine ⟨H.menor, ?_, ?_, ?_, ?_⟩
  · intro i _
    exact H.mem i
  · intro i _ l hl
    exact H.positivo i l hl
  · intro i _ j _ l hl l' hl'
    exact H.disj i j l hl l' hl'
  · intro u _ v _ huv hc
    exact H.neg u v huv hc

/-- A decisão booleana e o certificado do mesmo candidato são a mesma forma. -/
theorem valida_sse_existe_certificado {n : ℕ} (φ : CNF n) (p b : ℕ)
    (bloco : Fin p → Clausula n) (comp : Fin n → Fin b) :
    validaCertificado φ p b bloco comp = true ↔
      ∃ H : CertificadoPombo φ, H.p = p ∧ H.b = b ∧ HEq H.bloco bloco ∧ HEq H.comp comp := by
  constructor
  · intro h
    simp only [validaCertificado, Bool.and_eq_true, List.all_eq_true,
      decide_eq_true_eq] at h
    rcases h with ⟨hlt, hmem, hpos, hdisj, hneg⟩
    let H : CertificadoPombo φ := {
      p := p
      b := b
      bloco := bloco
      comp := comp
      mem := fun i => hmem i (List.mem_finRange i)
      positivo := fun i l hl => hpos i (List.mem_finRange i) l hl
      disj := fun i j l hl l' hl' =>
        hdisj i (List.mem_finRange i) j (List.mem_finRange j) l hl l' hl'
      neg := fun u v huv hc =>
        hneg u (List.mem_finRange u) v (List.mem_finRange v) huv hc
      menor := hlt
    }
    exact ⟨H, rfl, rfl, HEq.rfl, HEq.rfl⟩
  · rintro ⟨H, hp, hb, hbl, hc⟩
    cases hp
    cases hb
    cases hbl
    cases hc
    exact valido_de_certificado φ H

/-- O certificado positivo decide SAT sem escrever a prova por resolução. -/
theorem valido_decideSAT_false {n : ℕ} (φ : CNF n) (p b : ℕ)
    (bloco : Fin p → Clausula n) (comp : Fin n → Fin b)
    (h : validaCertificado φ p b bloco comp = true) :
    decideSAT (aFormulaNaFita φ) = false :=
  decideSAT_pombo_false φ (certificado_de_valido φ p b bloco comp h)

/-- O verificador positivo liga diretamente a execução linear do poço. -/
theorem valido_no_poco_execucao {n : ℕ} (φ : CNF n) (p b : ℕ)
    (bloco : Fin p → Clausula n) (comp : Fin n → Fin b)
    (h : validaCertificado φ p b bloco comp = true) :
    ∃ k : ℕ, ∃ c : Turing.TM2.Cfg PocoΓ PocoΛ Pocoσ,
      HaltsInSteps finTM2_Poco (initCfg finTM2_Poco (tokensPoco p b)) c k ∧
      c.stk PocoK.saida = codificaSaida (decideSAT (aFormulaNaFita φ)) ∧
      1 ≤ k ∧ k ≤ pocoPoly.eval (tokensPoco p b).length := by
  simp only [validaCertificado, Bool.and_eq_true, List.all_eq_true,
    decide_eq_true_eq] at h
  rcases h with ⟨hlt, hmem, hpos, hdisj, hneg⟩
  exact pombo_no_poco_execucao φ {
    p := p
    b := b
    bloco := bloco
    comp := comp
    mem := fun i => hmem i (List.mem_finRange i)
    positivo := fun i l hl => hpos i (List.mem_finRange i) l hl
    disj := fun i j l hl l' hl' =>
      hdisj i (List.mem_finRange i) j (List.mem_finRange j) l hl l' hl'
    neg := fun u v huv hc =>
      hneg u (List.mem_finRange u) v (List.mem_finRange v) huv hc
    menor := hlt
  }

/-- Dois pombos e um só buraco, como teste computável. -/
def phi2 : CNF 2 :=
  [[⟨0, true⟩], [⟨1, true⟩],
    [⟨0, false⟩, ⟨1, false⟩], [⟨1, false⟩, ⟨0, false⟩]]

def bloco2 : Fin 2 → Clausula 2 := fun i => [⟨i, true⟩]
def comp2 : Fin 2 → Fin 1 := fun _ => 0

/-- O teste executa no avaliador e também no kernel. -/
theorem valida_phi2 : validaCertificado phi2 2 1 bloco2 comp2 = true := by decide

theorem phi2_sem_nome : ¬ SAT phi2 :=
  pombo_sem_nome phi2 (certificado_de_valido phi2 2 1 bloco2 comp2 valida_phi2)

#eval validaCertificado phi2 2 1 bloco2 comp2

end Fronteira418

#print axioms Fronteira418.validaCertificado
#print axioms Fronteira418.certificado_de_valido
#print axioms Fronteira418.valido_de_certificado
#print axioms Fronteira418.valida_sse_existe_certificado
#print axioms Fronteira418.valido_decideSAT_false
#print axioms Fronteira418.valido_no_poco_execucao
#print axioms Fronteira418.valida_phi2
#print axioms Fronteira418.phi2_sem_nome
