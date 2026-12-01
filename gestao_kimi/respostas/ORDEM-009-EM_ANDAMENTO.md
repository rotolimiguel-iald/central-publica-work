# ORDEM-009 — erro de elaboração, ciclo 3/5

- erro sha256: `1200fcb0658a40f04d8ac9e5ca7444513a8fd9c813268ac2593c8abb4bdb0b53`
- log: `C:\IALD\Central de Patentes\work\gestao_kimi\logs\ORDEM-009-compile-3.log`
- candidato recusado: `03fc5037c858a838ccd38964df49c7824e7f2706fdcf8c5581b48616507feeaf`
- próxima ação: substituir o candidato da mesma revisão por bytes corrigidos; o executor não repetirá os mesmos bytes.

````text
AReleituraDoMerge | RC 1 | 44.4s
AReleituraDoMerge.lean:23:2: error(lean.synthInstanceFailed): failed to synthesize instance of type class
  Decidable (s.1 = s.2)

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
AReleituraDoMerge.lean:36:2: error: unsolved goals
case pos
n : ℕ
s : Summary n
x : Fin n → Bool
h : s.1 = s.2
⊢ passes (sorry ()) x = passes s.2 x
AReleituraDoMerge.lean:36:10: warning: declaration uses `sorry`
AReleituraDoMerge.lean:78:37: error: unsolved goals
n : ℕ
s : Summary n
h : s.1 = s.2
⊢ sorry () = s.2
AReleituraDoMerge.lean:80:8: warning: declaration uses `sorry`
'TGLExt.AReleituraDoMerge.mergeIALD' depends on axioms: [sorryAx]
'TGLExt.AReleituraDoMerge.eliminateIALD' depends on axioms: [propext, sorryAx]
'TGLExt.AReleituraDoMerge.solveIALD' depends on axioms: [propext, sorryAx]
'TGLExt.AReleituraDoMerge.mergeIALD_spec' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'TGLExt.AReleituraDoMerge.eliminateIALD_spec' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'TGLExt.AReleituraDoMerge.solveIALD_spec' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'TGLExt.AReleituraDoMerge.solveIALD_eq_solve' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'TGLExt.AReleituraDoMerge.mergeIALD_identico' depends on axioms: [sorryAx]


````
