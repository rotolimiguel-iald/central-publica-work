# O volume da lista no prazo linear

[REAL] `RawVolume.lean` usa o `sucK` com pivô máximo, na mesma largura e no mesmo número de rodadas que `Reader418.reader`. O teorema `actual_schedule` mede o comprimento do valor final da lista. Não mede transições TM2.

Para cada i natural, tome as quatro cláusulas

    (x₁ ∨ ¬x₀) ∧ (¬x₁ ∨ x₀) ∧ (xᵢ₊₂) ∧ (¬xᵢ₊₂).

Elas são distintas e não tautológicas. A entrada codificada tem comprimento L = 2i + 18. O leitor usa n = 2i + 16 e k = n−1.

[REAL] A primeira rodada gera a vazia pelas duas unidades e gera a tautologia [¬x₀,x₀] pelas duas cláusulas binárias. Cada par ordenado de cópias dessa tautologia gera outra cópia. A lista anterior permanece. O número de cópias passa de m para pelo menos m+m². A segunda rodada já contém duas. Por indução, ao materializar as n rodadas completas, a lista final contém pelo menos

    2^(2^(2i+14)) = 2^(2^(L−4)) linhas.

[DERIVED] Toda implementação que enumera explicitamente uma ocorrência por vez até materializar a lista inteira paga pelo menos esse número de emissões. A família tem uma contradição visível logo na primeira rodada. A parada antecipada, a deduplicação entre linhas e uma representação compartilhada ficam fora dessa cota inferior. Não há consequência geral para P versus NP.

Para reproduzir, execute `C:/Python314/python.exe -B -X utf8 build.py RawVolume` nesta pasta. A demonstração reutiliza os lemas de multiplicidade da rodada Existência. O recibo separado `volume_validation.json` identifica os artefatos e os axiomas. Os recibos anteriores continuam intactos.
