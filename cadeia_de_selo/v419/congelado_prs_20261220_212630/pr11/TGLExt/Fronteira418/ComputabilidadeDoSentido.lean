import TGLExt.OSentidoConstroiONome
import Mathlib.Computability.Primrec.List

set_option autoImplicit false

/-! Recursividade primitiva das transformações usadas pela autoredutibilidade. -/

namespace Fronteira418

open TGLExt.OSentidoConstroiONome

private abbrev ClausulaCrua := List (ℕ × Bool)
private abbrev FormulaCrua := List ClausulaCrua

/-- O passo de `fixaC`, exposto como função para a prova de recursividade. -/
private def passoFixaC (p : ℕ × Bool) (resto : ClausulaCrua) : ClausulaCrua :=
  p.1.casesOn resto (fun k => (k, p.2) :: resto)

private theorem passoFixaC_primrec : Primrec₂ passoFixaC := by
  apply Primrec.nat_casesOn
    (Primrec.fst.comp Primrec.fst) Primrec.snd
  show Primrec fun q : ((ℕ × Bool) × ClausulaCrua) × ℕ =>
    (q.2, q.1.1.2) :: q.1.2
  exact Primrec.list_cons.comp
    (Primrec.pair Primrec.snd
      (Primrec.snd.comp (Primrec.fst.comp Primrec.fst)))
    (Primrec.snd.comp Primrec.fst)

/-- Retirar a variável zero e rebaixar as demais é primitivo recursivo. -/
theorem fixaC_primrec : Primrec fixaC := by
  have hpasso : Primrec₂ (fun (_ : ClausulaCrua) (q : (ℕ × Bool) × ClausulaCrua) =>
      passoFixaC q.1 q.2) := by
    show Primrec fun q : ClausulaCrua × ((ℕ × Bool) × ClausulaCrua) =>
      passoFixaC q.2.1 q.2.2
    exact passoFixaC_primrec.comp
      (Primrec.fst.comp Primrec.snd) (Primrec.snd.comp Primrec.snd)
  have hfold : Primrec fun C : ClausulaCrua =>
      C.foldr (fun p resto => passoFixaC p resto) [] :=
    Primrec.list_foldr (h := fun _ q => passoFixaC q.1 q.2)
      Primrec.id (Primrec.const []) hpasso
  exact hfold.of_eq fun C => by
    induction C with
    | nil => rfl
    | cons p C ih =>
      obtain ⟨k, b⟩ := p
      cases k <;> simp_all [fixaC, passoFixaC]

/-- O teste de uma cláusula satisfeita pela primeira letra. -/
private def atinge (b : Bool) (C : ClausulaCrua) : Bool :=
  C.any fun p => p.1 == 0 && p.2 == b

private theorem atinge_primrec : Primrec₂ atinge := by
  have hpasso : Primrec₂ (fun (q : Bool × ClausulaCrua)
      (ps : (ℕ × Bool) × Bool) =>
        ((ps.1.1 == 0 && ps.1.2 == q.1) || ps.2)) := by
    show Primrec fun r : (Bool × ClausulaCrua) × ((ℕ × Bool) × Bool) =>
      ((r.2.1.1 == 0 && r.2.1.2 == r.1.1) || r.2.2)
    apply Primrec.or.comp _ (Primrec.snd.comp Primrec.snd)
    apply Primrec.and.comp
    · exact Primrec.beq.comp
        (Primrec.fst.comp (Primrec.fst.comp Primrec.snd)) (Primrec.const 0)
    · exact Primrec.beq.comp
        (Primrec.snd.comp (Primrec.fst.comp Primrec.snd))
        (Primrec.fst.comp Primrec.fst)
  have hfold : Primrec fun q : Bool × ClausulaCrua =>
      q.2.foldr (fun p resto => ((p.1 == 0 && p.2 == q.1) || resto)) false :=
    Primrec.list_foldr
      (h := fun q (ps : (ℕ × Bool) × Bool) =>
        ((ps.1.1 == 0 && ps.1.2 == q.1) || ps.2))
      Primrec.snd (Primrec.const false) hpasso
  exact hfold.of_eq fun q => by
    induction q.2 with
    | nil => rfl
    | cons p C ih => simp [atinge, ih]

/-- A transformação completa entre duas consultas é primitivo recursiva. -/
theorem fixa_primrec : Primrec₂ fixa := by
  have hpasso : Primrec₂ (fun (q : Bool × FormulaCrua)
      (Cr : ClausulaCrua × FormulaCrua) =>
        bif atinge q.1 Cr.1 then Cr.2 else fixaC Cr.1 :: Cr.2) := by
    show Primrec fun r : (Bool × FormulaCrua) × (ClausulaCrua × FormulaCrua) =>
      bif atinge r.1.1 r.2.1 then r.2.2 else fixaC r.2.1 :: r.2.2
    apply Primrec.cond
    · exact atinge_primrec.comp
        (Primrec.fst.comp Primrec.fst) (Primrec.fst.comp Primrec.snd)
    · exact Primrec.snd.comp Primrec.snd
    · exact Primrec.list_cons.comp
        (fixaC_primrec.comp (Primrec.fst.comp Primrec.snd))
        (Primrec.snd.comp Primrec.snd)
  have hfold : Primrec fun q : Bool × FormulaCrua =>
      q.2.foldr (fun C resto => bif atinge q.1 C then resto else fixaC C :: resto) [] :=
    Primrec.list_foldr
      (h := fun q Cr => bif atinge q.1 Cr.1 then Cr.2 else fixaC Cr.1 :: Cr.2)
      Primrec.snd (Primrec.const []) hpasso
  exact hfold.of_eq fun q => by
    obtain ⟨b, f⟩ := q
    induction f with
    | nil => rfl
    | cons C f ih => simp_all [fixa, atinge]

end Fronteira418

#print axioms Fronteira418.fixaC_primrec
#print axioms Fronteira418.fixa_primrec
