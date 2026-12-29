namespace GodelAI

theorem modusPonens (P Q : Prop)
    (hP : P) (hPQ : P → Q) : Q :=
  hPQ hP

def allowGate
    (proposed approved revoked inScope : Bool) : Bool :=
  proposed && approved && !revoked && inScope

theorem allowGate_sound
    (proposed approved revoked inScope : Bool)
    (h : allowGate proposed approved revoked inScope = true) :
    approved = true ∧ revoked = false ∧ inScope = true := by
  cases proposed <;> cases approved <;>
    cases revoked <;> cases inScope <;> simp_all [allowGate]

theorem allowGate_exact
    (proposed approved revoked inScope : Bool) :
    allowGate proposed approved revoked inScope = true ↔
      proposed = true ∧ approved = true ∧
      revoked = false ∧ inScope = true := by
  cases proposed <;> cases approved <;>
    cases revoked <;> cases inScope <;> simp_all [allowGate]

#print axioms modusPonens
#print axioms allowGate_sound
#print axioms allowGate_exact

end GodelAI
