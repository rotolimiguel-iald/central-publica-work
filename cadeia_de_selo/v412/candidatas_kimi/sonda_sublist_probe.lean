import ACompletude

-- confirmação na direção oposta: se o parse é à esquerda, este rfl fecha
example (a b c : List (Fin 2 → Bool)) : a ++ b ++ c = (a ++ b) ++ c := rfl
