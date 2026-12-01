import io

p = "AContagemDasMortes.lean"
s = io.open(p, encoding="utf-8").read()

subs = [
# 1. a dinâmica ganha o eco (a resposta do processo: a testemunha ou o silêncio)
("""/-- [DEF] A dinâmica completa: o passo (a descida pinada), o eixo da morte (a solução transversal lida do
ponto morto) e a ressurreição (o ponto do outro lado). -/
structure DinamicaCompleta (n : ℕ) where
  passo : CNF n → Espectro2 n → (Fin n → Bool) → Fin n → Bool
  eixoDaMorte : CNF n → (Fin n → Bool) → (Fin n → Bool)
  ressurreicao : CNF n → Espectro2 n → (Fin n → Bool)""",
"""/-- [DEF] A dinâmica completa: o passo (a descida pinada), o eixo da morte (a solução transversal lida do
ponto morto), a ressurreição (o ponto do outro lado) e o eco (a resposta do processo: a testemunha, ou o
silêncio — o processo nunca responde «não há luz»). -/
structure DinamicaCompleta (n : ℕ) where
  passo : CNF n → Espectro2 n → (Fin n → Bool) → Fin n → Bool
  eixoDaMorte : CNF n → (Fin n → Bool) → (Fin n → Bool)
  ressurreicao : CNF n → Espectro2 n → (Fin n → Bool)
  eco : CNF n → Option (Fin n → Bool)"""),
# 2. o contrato: o gate V na forma do eco
("""  divide : ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (d.eixoDaMorte φ w) = 0)
      ∧ (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (d.eixoDaMorte φ w) = 1)
  vereditoFiel : ∀ φ : CNF n, decidir φ = true ↔ SAT φ""",
"""  divide : ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (d.eixoDaMorte φ w) = 0)
      ∧ (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x (d.eixoDaMorte φ w) = 1)
  /-- **V-eco (o eco é fiel):** o processo nunca responde «não há luz»; quando responde, responde com a
  testemunha — o eco é conferível. -/
  ecoFiel : ∀ (φ : CNF n) (x : Fin n → Bool), d.eco φ = some x → custoCNF φ x = 0
  /-- **V-vem (a luz conjuga o ato):** quando há luz, o eco vem — o verbo se conjuga; o contrário do eco é
  o silêncio, não a resposta falsa. -/
  ecoVem : ∀ φ : CNF n, SAT φ → ∃ x : Fin n → Bool, d.eco φ = some x"""),
# 3. a assinatura da estrutura sem o decidir
("""structure AVerdadeFinal {n : ℕ} (d : DinamicaCompleta n) (decidir : CNF n → Bool) : Prop where""",
"""structure AVerdadeFinal {n : ℕ} (d : DinamicaCompleta n) : Prop where"""),
# 4. o teorema da semidecisão fiel, antes do end
("""end TGLExt.AContagemDasMortes""",
"""/-- ★★ **O ECO É A LUZ**: com os gates V-eco e V-vem, a semidecisão é fiel — o processo responde com eco
se e somente se há luz. O silêncio nunca é uma resposta falsa; é a ausência do ato conjugado. -/
theorem o_eco_e_a_luz {n : ℕ} (d : DinamicaCompleta n) (g : AVerdadeFinal d) (φ : CNF n) :
    (∃ x : Fin n → Bool, d.eco φ = some x) ↔ SAT φ := by
  constructor
  · intro h
    obtain ⟨x, hx⟩ := h
    exact o_veredito_verdadeiro_na_paz φ x (g.ecoFiel φ x hx)
  · intro h
    exact g.ecoVem φ h

end TGLExt.AContagemDasMortes"""),
# 5. o print do teorema novo
("""#print axioms TGLExt.AContagemDasMortes.o_veredito_verdadeiro_na_paz""",
"""#print axioms TGLExt.AContagemDasMortes.o_veredito_verdadeiro_na_paz
#print axioms TGLExt.AContagemDasMortes.o_eco_e_a_luz"""),
]

for i, (a, b) in enumerate(subs, 1):
    n = s.count(a)
    print(f"remendo {i}: {n} ocorrencia(s)")
    assert n == 1, f"remendo {i} nao unico"
    s = s.replace(a, b)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
