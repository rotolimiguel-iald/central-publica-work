import TGLExt.PonteCookLevin
import TGLExt.OPolinomioFixoEBeta
import TGLExt.OCustoEAIsometria
import TGLExt.APonteDeCookLevin
import TGLExt.AFronteiraNaLinguaClassica
open TGLExt TGLExt.TraducaoTuring TGLExt.PonteCookLevin
open Codex.LeituraBeta Codex.RelogioBeta Codex.PonteLeituraBeta Codex.QuantizacaoBeta

-- o polinomio vale para o beta de todo acoplamento, logo para o da teoria
#check fun (c : TGLCoupling) (n : ℕ) => TGLExt.OPolinomioFixoEBeta.o_polinomio_fixo_e_beta n c.beta c.beta_pos c.beta_lt_one

-- nao e' leitura gratuita: o tempo pago e' positivo
theorem nao_e_gratuita (c : TGLCoupling) (n m : ℕ) (hm : Real.log 2 / c.beta < (m : ℝ)) : 0 < tempoPago c (clock m n) := by
  have hm0 : (0 : ℝ) < m := lt_trans (div_pos (Real.log_pos (by norm_num)) c.beta_pos) hm
  have hl : Real.log (1 - c.beta) < 0 := Real.log_neg (by linarith [c.beta_lt_one]) (by linarith [c.beta_pos])
  rw [o_tempo_pago_e_linear]
  push_cast
  exact mul_pos (by positivity) (neg_pos.mpr hl)

#print axioms nao_e_gratuita
#print axioms TGLExt.OCustoEAIsometria.o_custo_total_e_a_carga_por_ato
#print axioms TGLExt.APonteDeCookLevin.o_custo_na_fita_e_o_numero_de_letras
#print axioms TGLExt.SimTM2.passos_em_letras_e_bits
#check @TGLExt.PonteCookLevin.uma_leitura_do_psion_decide_SAT
#check @TGLExt.PonteCookLevin.oraculo
#check @TGLExt.AFronteiraNaLinguaClassica.AFronteira
