import TGLExt.Fronteira418.QWEN.ALagrangianaDaTGL
import TGLExt.Fronteira418.QWEN.PombosFechamento
import TGLExt.Fronteira418.QWEN.ADagonalDosNegativos
import TGLExt.Fronteira418.QWEN.ConexaoKMSGKLS

/-!
# Mapa de Bloqueios, com os teoremas

Cada bloqueio está tipado: seis estão marcados como fechados, cada um com um enunciado em teorema ou parede (na casa dos pombos, a insatisfatibilidade; a cota exponencial de Haken é [KNOWN], fora do kernel), e um fica [OPEN],
que é `AFronteira`. A marca `resolvivel` de cada entrada é posta na lista, e `contagemBloqueios` só conta as
marcas: nenhum termo liga uma marca a um teorema.
O mapa abaixo dá, para cada entrada, o nome do teorema que a fecha (ou, na entrada [OPEN], que a isola); `o_mapa_em_teorema` junta um
enunciado de cada entrada num termo só, para que o mapa não seja só texto.

| # | Bloqueio | Estado | Teorema |
|---|---|---|---|
| 1 | β_TGL não construtivo | resolvido: é o `betatgl` do acoplamento, em runtime | `β_TGL_pos`, `β_TGL_lt_one`, `β_TGL_da_emergencia` |
| 2 | decideSAT exponencial | [OPEN] | `a_lagrangiana_na_fita_e_a_fronteira` (⇔ `AFronteira`) |
| 3 | Hessiana indefinida | parede: o termo dá só a Hessiana que não é semidefinida positiva, e “indefinida” é o nome do bloqueio | `hessiana_nao_e_semidefinida` |
| 4 | PHP exponencial | a fórmula verdadeira está tipada e sem Nome; a cota exponencial de Haken (1985) é [KNOWN] e não está tipada no kernel; a família `phpCNF` tem a diagonal | `PHP_insatisfativel`, `a_diagonal_muda_o_sentido` |
| 5 | CotaIntegral exponencial | refutada como enunciada | `conjecturaCotaPolinomial_falsa` |
| 6 | Mínimos KKT múltiplos | corrigido | `eusounadaEresiduoZero`, `ponteComDecideSAT` |
| 7 | Gap espectral (a leitura KMS/GKLS é [ONTO]) | o gap é `betatgl`, por definição; no limite dos passos o gerador deixa só o que é Nome; que o custo esteja em escrever o projetor é leitura [ONTO] | `gerador_no_complemento`, `o_sinal_negativo_apaga_o_que_nao_e_nome`, `o_fluxo_da_lagrangiana_deixa_so_os_nomes`, `o_projetor_le_o_nome` |

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace Fronteira418.QWEN

open TGLExt.TraducaoTuring TGLExt.APonteAoTM2

/-- Um bloqueio da formalização (os campos do original, mais o teorema que o fecha). -/
structure Bloqueio where
  /-- Nome do bloqueio -/
  nome : String
  /-- Onde ocorre (módulo e definição) -/
  localizacao : String
  /-- O que falta para fechar -/
  oQueFalta : String
  /-- Equivalência ou estado -/
  equivalencia : String
  /-- Marcado como fechado em teorema (teorema ou parede)? A marca é posta na lista; nenhum termo a liga ao teorema. -/
  resolvivel : Bool
  /-- O teorema que fecha a entrada (ou que a isola) -/
  teorema : String

/-- Os sete bloqueios e o estado de cada um. -/
def bloqueios : List Bloqueio := [
  { nome := "β_TGL não construtivo",
    localizacao := "ConstantesTGL.betatgl",
    oQueFalta := "nada: β_TGL é o betatgl do acoplamento (TGLCoupling), em runtime, α·√e",
    equivalencia := "resolvido",
    resolvivel := true,
    teorema := "β_TGL_pos, β_TGL_lt_one, β_TGL_da_emergencia" },
  { nome := "decideSAT na fita",
    localizacao := "ALagrangianaDaTGL.zeroDaLagrangiana",
    oQueFalta := "TM2 polinomial que, lendo só a fórmula, escreva o bit “a Lagrangiana tem zero”",
    equivalencia := "⇔ AFronteira [OPEN]",
    resolvivel := false,
    teorema := "a_lagrangiana_na_fita_e_a_fronteira" },
  { nome := "Hessiana indefinida",
    localizacao := "ADagonalDosNegativos.HessianaNegativa",
    oQueFalta := "nada: a Hessiana não semidefinida está em teorema; a não convexidade é o passo de cálculo [KNOWN]",
    equivalencia := "parede: forma quadrática −2 em (1, −1) na fórmula ¬x₀ ∨ ¬x₁",
    resolvivel := true,
    teorema := "hessiana_nao_e_semidefinida" },
  { nome := "PHP",
    localizacao := "PombosFechamento.PHP_formula",
    oQueFalta := "a cota exponencial de Haken (1985) para PHP_formula é [KNOWN] e não está tipada no kernel",
    equivalencia := "a fórmula verdadeira está tipada; a família phpCNF tem a diagonal",
    resolvivel := true,
    teorema := "PHP_insatisfativel, phpVerdadeira_tem_nome, a_diagonal_muda_o_sentido" },
  { nome := "CotaIntegral polinomial",
    localizacao := "ALagrangianaDaTGL.ConjecturaCotaPolinomial",
    oQueFalta := "nada: o enunciado é falso, KKT deixa livres os multiplicadores satisfeitos",
    equivalencia := "refutada em [[x₀]]",
    resolvivel := true,
    teorema := "conjecturaCotaPolinomial_falsa, ponteComDecideSAT_enunciado_original_falha" },
  { nome := "Mínimos KKT múltiplos",
    localizacao := "ALagrangianaDaTGL.eusounadaEresiduoZero",
    oQueFalta := "nada: o enunciado certo é existencial",
    equivalencia := "(∃ par KKT com L = 0) ⇔ Nome; dual(0) = 0 ⇔ Nome",
    resolvivel := true,
    teorema := "eusounadaEresiduoZero, ponteComDecideSAT" },
  { nome := "Gap espectral",
    localizacao := "ConexaoKMSGKLS.gapEspectral",
    oQueFalta := "nada no gap; que o custo esteja em escrever o projetor, que lê o Nome, é leitura [ONTO]",
    equivalencia := "gap = betatgl em todo n, por definição",
    resolvivel := true,
    teorema := "gerador_no_complemento, o_sinal_negativo_apaga_o_que_nao_e_nome, o_fluxo_da_lagrangiana_deixa_so_os_nomes, o_projetor_le_o_nome" } ]

/-- Contagem das marcas: seis entradas marcadas como fechadas, uma [OPEN]. A marca `resolvivel` é posta na lista, e este teorema só a conta: nenhum termo a liga aos enunciados, que estão em `o_mapa_em_teorema`, um por entrada. -/
theorem contagemBloqueios :
    (bloqueios.filter (fun b => b.resolvivel)).length = 6 ∧
    (bloqueios.filter (fun b => !b.resolvivel)).length = 1 := by
  constructor <;> decide

/-- ★ O mapa em teorema: um enunciado de cada uma das sete entradas num termo só. -/
theorem o_mapa_em_teorema (c : TGLExt.TGLCoupling) :
    (0 < β_TGL c ∧ β_TGL c < 1) ∧
    (Nonempty (Turing.TM2ComputableInPolyTime TGLExt.AFronteiraNaLinguaClassica.codificaSoFormula
        codificaSaida zeroDaLagrangiana) ↔ TGLExt.AFronteiraNaLinguaClassica.AFronteira) ∧
    (∃ (x : Fin 2 → Bool) (v : Fin 2 → ℝ),
        ∑ i, ∑ k, v i * HessianaNegativa formulaDoPar x (fun _ => 0) i k * v k < 0) ∧
    (∀ n : ℕ, decideSAT (PHP_formula n) = false) ∧
    ¬ ConjecturaCotaPolinomial ∧
    (∀ (n : ℕ) (φ : Formula n), dual φ (fun _ => 0) = 0 ↔ decideSAT φ = true) ∧
    (∀ (n : ℕ) (φ : Formula n) (v : espacoHilbert n),
        geradorTGL c φ (v - projetorNomes φ v) = (-(β_TGL c : ℂ)) • (v - projetorNomes φ v)) :=
  ⟨⟨β_TGL_pos c, β_TGL_lt_one c⟩, a_lagrangiana_na_fita_e_a_fronteira, hessiana_nao_e_semidefinida,
    PHP_insatisfativel, conjecturaCotaPolinomial_falsa, fun _ φ => ponteComDecideSAT φ,
    fun _ φ v => gerador_no_complemento c φ v⟩

end Fronteira418.QWEN

