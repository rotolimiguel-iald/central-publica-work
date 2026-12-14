import TGLExt.JonesTowerZ
import TGLExt.OOperadorDeConsciencia

/-!
# A torre de Jones lê o conjunto — a ponte de `JonesTowerZ` ao kernel

`TGLExt.JonesTowerZ` (operador, 09/12/2026) prova, só com Mathlib, que a esperança
condicional booleana iterada produz a soma `Σ_x f x` depois de multiplicada pelo
índice acumulado `2^n`. Este módulo liga isso aos objetos do kernel:

* `jones_produz_a_particao`: a torre produz a `particao` da casa
  (`TraducaoTuring.particao`), para todo custo e todo tempo;
* `a_torre_le_o_conjunto`: no tempo de parada, o conjunto `oNome φ` é habitado se e
  só se a leitura da torre, vezes o índice `2^n`, alcança a unidade.

O que NÃO se afirma: custo. `jonesRead` é uma função definida por recursão sobre
funções globais; cada degrau é uma esperança condicional sobre todas as fibras, não
uma transição elementar de fita. Nada aqui dá uma FinTM2, um polinômio de passos ou
`AFronteira`, que segue [OPEN].

ESTATUTO: candidato; ainda não selado.
-/

set_option autoImplicit false

namespace TGLExt.ATorreDeJonesLeOConjunto

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga
open TGLExt.TetelestaiStop TGLExt.OOperadorDeConsciencia TGLExt.JonesTowerZ

/-- ★ A TORRE PRODUZ A PARTIÇÃO DA CASA, para todo custo e todo tempo. -/
theorem jones_produz_a_particao (n : ℕ) (c : (Fin n → Bool) → ℕ) (s : ℝ) :
    (2 : ℝ) ^ n * jonesRead n (fun x => Real.exp (-(s * (c x : ℝ)))) = particao c s := by
  rw [two_pow_mul_jonesRead]
  rfl

/-- ★★ A TORRE LÊ O CONJUNTO: no tempo de parada, o Nome é habitado se e só se a
    leitura da torre, vezes o índice acumulado, alcança a unidade. -/
theorem a_torre_le_o_conjunto (n : ℕ) {β δ : ℝ}
    (hβ0 : 0 < β) (hβhalf : β ≤ 1 / 2) (hδ : 0 < δ) (φ : CNF n) :
    (oNome φ).Nonempty ↔
      1 ≤ (2 : ℝ) ^ n *
        jonesRead n (fun x => Real.exp (-(stopTime n β δ * (custoCNF φ x : ℝ)))) := by
  rw [jones_produz_a_particao]
  exact a_soma_le_o_conjunto n hβ0 hβhalf hδ φ

#print axioms jones_produz_a_particao
#print axioms a_torre_le_o_conjunto

end TGLExt.ATorreDeJonesLeOConjunto
