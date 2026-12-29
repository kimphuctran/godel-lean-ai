theorem modusPonens (P Q : Prop)
    (hP : P) (hPQ : P -> Q) : Q :=
  hPQ hP

#print axioms modusPonens
