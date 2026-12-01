import io

p = "OSolverGF2_Parte2.lean"
s = io.open(p, encoding="utf-8").read()

# 1. reduzirNova_cons: fecha com rfl
a1 = """theorem reduzirNova_cons {n : ℕ} (a : Fin n → Bool) (v : ZMod 2) (p : (Fin n → Bool) × ZMod 2)
    (ps : Espectro2 n) :
    reduzirNova a v (p :: ps)
      = reduzirNova (passoReduzir p (a, v)).1 (passoReduzir p (a, v)).2 ps := by
  unfold reduzirNova
  rw [List.foldl_cons]"""
b1 = """theorem reduzirNova_cons {n : ℕ} (a : Fin n → Bool) (v : ZMod 2) (p : (Fin n → Bool) × ZMod 2)
    (ps : Espectro2 n) :
    reduzirNova a v (p :: ps)
      = reduzirNova (passoReduzir p (a, v)).1 (passoReduzir p (a, v)).2 ps := by
  unfold reduzirNova
  rw [List.foldl_cons]
  rfl"""
assert s.count(a1) == 1, "r1"
s = s.replace(a1, b1)

# 2. inserirEscalonado_preserva inteiro
inicio = s.find("theorem inserirEscalonado_preserva")
fim = s.find("end TGLExt.OSolverGF2_Parte2")
assert inicio > 0 and fim > inicio

novo = """theorem inserirEscalonado_preserva {n : ℕ} (pivots : Espectro2 n) (e : (Fin n → Bool) × ZMod 2)
    (x : Fin n → Bool)
    (hcons : ∃ y : Fin n → Bool, serveEspectro2 y pivots = true ∧ serveEq y e) :
    serveEspectro2 x (inserirEscalonado e pivots) = true ↔
      serveEspectro2 x pivots = true ∧ serveEq x e := by
  unfold inserirEscalonado
  dsimp only []
  set av := reduzirNova e.1 e.2 pivots with hav
  cases hb : bitPivo av.1 with
  | none =>
    dsimp only []
    have hz : av.1 = fun _ => false := mascara_zero_de_bitPivo_none av.1 hb
    obtain ⟨y, hyp, hye⟩ := hcons
    have hyred : serveEq y av := (reduzirNova_preserva y pivots hyp (e.1, e.2)).mpr hye
    have hyred' : paridade2 y av.1 = av.2 := hyred
    have hv0 : av.2 = 0 := by
      rw [hz, paridade2_mascara_zero] at hyred'
      exact hyred'.symm
    constructor
    · intro hx
      refine ⟨hx, ?_⟩
      have hxred : serveEq x av := by
        show paridade2 x av.1 = av.2
        rw [hz, paridade2_mascara_zero, hv0]
      have hxe : serveEq x (e.1, e.2) :=
        (reduzirNova_preserva x pivots hx (e.1, e.2)).mp hxred
      exact hxe
    · intro h
      exact h.1
  | some q =>
    dsimp only []
    rw [serveEspectro2_cons']
    constructor
    · intro h
      obtain ⟨hxav, hxmap⟩ := h
      have hxpiv : serveEspectro2 x pivots = true :=
        (pivos_reduzidos_preserva x av.1 av.2 hxav q pivots).mp hxmap
      refine ⟨hxpiv, ?_⟩
      exact (reduzirNova_preserva x pivots hxpiv (e.1, e.2)).mp hxav
    · intro h
      obtain ⟨hxpiv, hxe⟩ := h
      have hxav : serveEq x av := (reduzirNova_preserva x pivots hxpiv (e.1, e.2)).mpr hxe
      exact ⟨hxav, (pivos_reduzidos_preserva x av.1 av.2 hxav q pivots).mpr hxpiv⟩

"""
s = s[:inicio] + novo + s[fim:]

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("OK")
