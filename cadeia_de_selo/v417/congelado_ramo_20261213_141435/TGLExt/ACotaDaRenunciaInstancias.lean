import TGLExt.ACotaDaRenuncia
import TGLExt.FinTM2Poco
import TGLExt.FinTM2VerificadorCru

/-! Instâncias da Cota Integral da Renúncia nas máquinas reais (operador, 11/12/2026). -/

namespace TGLExt

/-- No Poço (sem testemunha na fita, 1 ≤ n ≤ 2L + 3). -/
theorem cota_integral_poco (Nome : Type) :
    TGLExt.ACotaDaRenuncia.CotaIntegralDaRenuncia Nome finTM2_Poco pocoSpec pocoPoly :=
  (TGLExt.ACotaDaRenuncia.cota_integral_iff_maquina_polinomial Nome finTM2_Poco pocoSpec pocoPoly).mpr
    finTM2_Poco_polyOutputs

/-- No Verificador Cru (fita (w, φ) com índices unários, 1 ≤ n ≤ L² + 4L + 4). -/
theorem cota_integral_verificador_cru (Nome : Type) :
    TGLExt.ACotaDaRenuncia.CotaIntegralDaRenuncia Nome finTM2_VerificadorCru cruSpec cruPoly :=
  (TGLExt.ACotaDaRenuncia.cota_integral_iff_maquina_polinomial Nome finTM2_VerificadorCru cruSpec cruPoly).mpr
    finTM2_VerificadorCru_polyOutputs

end TGLExt
