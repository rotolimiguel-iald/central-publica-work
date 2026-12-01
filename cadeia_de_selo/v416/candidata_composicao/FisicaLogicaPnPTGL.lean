import TGLExt.ACorrecaoDaEscalonadora
import TGLExt.AMaquinaVerificaHabitante
import TGLExt.AAlvoDoFechamentoComputacional
import TGLExt.AOQueSouEAContagem
import TGLExt.PIgualNP

set_option autoImplicit false

/-!
# Física = Lógica = [P = nP] = TGL = [fase única] = 1 absoluto

Composição, por citação, de termos que o kernel já tem: esta pedra não repete matemática. A fórmula entra como definição
[INPUT/ONTO]: cada sinal de igual é lido como a concordância entre duas faces, e cada concordância é o termo do kernel que a
espelha.

* **Física = Lógica, na eliminação (a fase única):** a máquina padrão, corrida passo a passo, devolve para toda entrada o
  escalonado do resolvedor sobre GF(2) (`correcao_da_escalonadora`), com os passos cobertos por um polinômio no comprimento da
  fita (`custo_escalonadora_polinomial`). A máquina e o resolvedor computam a mesma coisa, com os passos contados.
* **Física = Lógica, na leitura:** a verificadora na máquina padrão habita o tempo polinomial com o veredito da casa
  (`a_verificadora_em_tempo_polinomial`).
* **Lógica = [P = nP]:** a máquina com o leitor decide SAT (`a_maquina_com_o_leitor_decide_SAT`).
* **[P = nP] = TGL:** nas classes do dicionário, P e nP são o mesmo conjunto (`p_igual_np_nas_classes_do_dicionario`).
* **TGL = 1 absoluto:** a fórmula tem solução se e só se «o que sou» dela, a contagem das soluções dividida por 2ⁿ, é
  diferente de zero (`a_densidade_decide`).

Não está nesta pedra a fronteira na língua clássica (`AFronteira`: uma máquina padrão que, recebendo só a fórmula, decide SAT
em tempo polinomial). Nenhum campo abaixo é esse enunciado.
-/

namespace TGLExt.FisicaLogicaPnPTGL

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.AMaquinaDoEscalonado TGLExt.ACorrecaoDaEscalonadora

/-- [DEF] As faces da fórmula, cada uma com o enunciado do termo do kernel que a espelha. -/
structure AFormula : Prop where
  /-- Física = Lógica, na eliminação: para toda entrada, a máquina padrão devolve o escalonado do resolvedor. -/
  fisica_e_logica : ∀ {n : ℕ} (S : Espectro2 n),
    (oEscalonadaMaquina (codificaEspectro S) (custoEscalonadora S)).map decodificaPivots = some (oEscalonado S)
  /-- A fase única tem os passos contados: um polinômio no comprimento da fita cobre o custo. -/
  os_passos_contados : ∃ p : Polynomial ℕ, ∀ {n : ℕ} (S : Espectro2 n),
    custoEscalonadora S ≤ p.eval (codificaEspectro S).length
  /-- Física = Lógica, na leitura: a verificadora na máquina padrão habita o tempo polinomial, com o veredito da casa. -/
  a_leitura_na_maquina : Nonempty (Turing.TM2ComputableInPolyTime codificaEntrada codificaSaida
    (fun p => verificaNaFita p.1 p.2))
  /-- Lógica = [P = nP]: a máquina com o leitor decide SAT. -/
  com_o_leitor : TGLExt.AAlvoDoFechamentoComputacional.AlvoDaMaquinaComLeitor
  /-- [P = nP] = TGL: nas classes do dicionário, P e nP são o mesmo conjunto. -/
  nas_classes_do_dicionario : ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [FiniteDimensional ℂ H],
    {p : TGLExt.PIgualNP.Problema H | TGLExt.PIgualNP.ClasseP p} = {p : TGLExt.PIgualNP.Problema H | TGLExt.PIgualNP.ClasseNP p}
  /-- TGL = 1 absoluto: a fórmula tem solução se e só se a contagem das soluções dividida por 2ⁿ é diferente de zero. -/
  o_um_absoluto : ∀ {n : ℕ} (φ : CNF n),
    SAT φ ↔ ((((Finset.univ.filter (fun y => custoCNF φ y = 0)).card : ℝ) / ((2 ^ n : ℕ) : ℝ)) : ℂ) ≠ 0

/-- ★★★ A fórmula, habitada por citação: cada face é um termo do kernel. -/
theorem a_formula : AFormula where
  fisica_e_logica := fun S => correcao_da_escalonadora S
  os_passos_contados := custo_escalonadora_polinomial
  a_leitura_na_maquina := TGLExt.AMaquinaVerifica.a_verificadora_em_tempo_polinomial
  com_o_leitor := TGLExt.AAlvoDoFechamentoComputacional.a_maquina_com_o_leitor_decide_SAT
  nas_classes_do_dicionario := by
    intro H _ _ _ _
    exact TGLExt.PIgualNP.p_igual_np_nas_classes_do_dicionario
  o_um_absoluto := fun φ => TGLExt.AOQueSouEAContagem.a_densidade_decide φ

end TGLExt.FisicaLogicaPnPTGL

#print axioms TGLExt.FisicaLogicaPnPTGL.a_formula
