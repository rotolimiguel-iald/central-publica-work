import TGLExt.TM2Ativa418.Capacity
import TGLExt.TM2Ativa418.Survey
import TGLExt.TM2Ativa418.Search
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open Slot

def lengthOf (F : Raw) := (codificaSoFormula F).length
def width (F : Raw) := (mixedSet F).card
def cost (L b : ℕ) := 2^b * (6*L+4) + 8*L+10
def tempo (L : ℕ) := cost L (Nat.sqrt L)

theorem wire (F : Raw) : codificaSoFormula F = codificaFormula F ++ [Simbolo.sep] := by
  simp [codificaSoFormula,codificaEntrada,codificaBits]

theorem first_scan (F : Raw) :
    ∃ sg : Bool, Runs (6 * lengthOf F + 2) (Turing.initList decTM (codificaSoFormula F))
      (cf .dec none none sg false (verificaNaFita F ((table F).map value)) [Simbolo.sep]
        (codificaFormula F).reverse [] (table F)) := by
  have h1 := (ini_laco (codificaSoFormula F) none [] []).conv rfl
    (cf_congr rfl rfl rfl (List.append_nil _) rfl (List.append_nil _)) (le_refl _)
  have h2 := survey_result F
  obtain ⟨sg,h3⟩ := varredura F (table F) false
  rw [← wire F] at h3
  rw [init_eq]
  refine ⟨sg,(h1.trans (h2.trans h3)).mono ?_⟩
  unfold lengthOf
  rw [wire,List.length_append]
  omega

theorem execution (F : Raw) :
    Runs (cost (lengthOf F) (width F)) (Turing.initList decTM (codificaSoFormula F))
      (Turing.haltList decTM [decideSAT F]) := by
  have hlen : lengthOf F = (codificaFormula F).length+1 := by
    rw [lengthOf,wire,List.length_append];rfl
  obtain ⟨sg,h1⟩ := first_scan F
  obtain ⟨mapId,zero⟩ := ready _ (no_high F)
  obtain ⟨b,sg2,l,d,hl,h2,ht,hf⟩ :=
    search F (lengthOf F) (6*lengthOf F+4) (by omega) (2^width F)
      (table F) sg (table_length F) (by rw [zero,count_eq,Nat.zero_add];rfl)
  have h3 := limpeza [Simbolo.sep] (codificaFormula F).reverse l d sg2 false b
  have hb : decideSAT F = b := by
    apply TGLExt.ODecisorExaustivo.decide_de_b F b ht
    intro e sat
    obtain ⟨x,hx,hv⟩ := complete F sat
    have h := hf e x (hx.trans mapId.symm) (by omega)
    rw [h] at hv
    contradiction
  rw [hb,halt_eq]
  refine (h1.trans (h2.trans h3)).mono ?_
  rw [List.length_reverse,List.length_singleton]
  unfold cost
  omega

theorem uniform (F : Raw) : cost (lengthOf F) (width F) ≤ tempo (lengthOf F) := by
  have h : 2^width F ≤ (2:ℕ)^Nat.sqrt (lengthOf F) :=
    Nat.pow_le_pow_right (by decide) (capacity F)
  unfold tempo cost
  exact Nat.add_le_add_right (Nat.add_le_add_right (Nat.mul_le_mul_right _ h) _) _

noncomputable def instanceRun (F : Raw) :
    Turing.TM2OutputsInTime decTM (List.map id (codificaSoFormula F))
      (some (List.map id (codificaSaida (decideSAT F)))) (cost (lengthOf F) (width F)) := by
  rw [List.map_id,List.map_id]
  exact Classical.choice (execution F)

noncomputable def solver :
    Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT where
  tm := decTM
  inputAlphabet := Equiv.refl Simbolo
  outputAlphabet := Equiv.refl Bool
  time := tempo
  outputsFun := fun F => ⟨(instanceRun F).toEvalsTo,(instanceRun F).steps_le_m.trans (uniform F)⟩

theorem clock_upper (F : Raw) :
    (solver.outputsFun F).toEvalsTo.steps ≤ cost (lengthOf F) (width F) :=
  (instanceRun F).steps_le_m

end Active418
#print axioms Active418.wire
#print axioms Active418.first_scan
#print axioms Active418.execution
#print axioms Active418.uniform
#print axioms Active418.clock_upper
