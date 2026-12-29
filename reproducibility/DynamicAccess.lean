namespace GodelMonthly

-- One fixed principal and operation; natural-number time and policy epochs.
structure Policy where
  epoch : Nat
  approved : Bool
  revoked : Bool
  inScope : Bool

structure State where
  now : Nat
  policy : Policy

structure Ticket where
  epoch : Nat
  expiresAt : Nat
  cachedPermit : Bool

def currentPermit (p : Policy) : Bool :=
  p.approved && !p.revoked && p.inScope

def issue (s : State) (expiresAt : Nat) : Ticket :=
  { epoch := s.policy.epoch, expiresAt := expiresAt,
    cachedPermit := currentPermit s.policy }

def advance (s : State) (dt : Nat) : State :=
  { s with now := s.now + dt }

def revoke (s : State) : State :=
  { s with policy :=
      { s.policy with epoch := s.policy.epoch + 1, revoked := true } }

def reapprove (s : State) : State :=
  { s with policy :=
      { s.policy with
        epoch := s.policy.epoch + 1
        approved := true
        revoked := false } }

def legacyGate (s : State) (t : Ticket) : Bool :=
  t.cachedPermit && decide (s.now < t.expiresAt)

def executionGate (s : State) (t : Ticket) : Bool :=
  t.cachedPermit &&
    (decide (t.epoch = s.policy.epoch) &&
      (decide (s.now < t.expiresAt) &&
        (s.policy.approved && (!s.policy.revoked && s.policy.inScope))))

def CurrentAtExecution (s : State) (t : Ticket) : Prop :=
  And (t.epoch = s.policy.epoch)
    (And (s.now < t.expiresAt)
      (And (s.policy.approved = true)
        (And (s.policy.revoked = false) (s.policy.inScope = true))))

theorem executionGate_exact (s : State) (t : Ticket) :
    Iff (executionGate s t = true)
      (And (t.cachedPermit = true) (CurrentAtExecution s t)) := by
  simp [executionGate, CurrentAtExecution, Bool.and_eq_true]

theorem executionGate_sound (s : State) (t : Ticket)
    (h : executionGate s t = true) : CurrentAtExecution s t :=
  ((executionGate_exact s t).mp h).2

theorem epochMismatch (s : State) (t : Ticket)
    (h : Not (t.epoch = s.policy.epoch)) : executionGate s t = false := by
  simp [executionGate, h]

theorem expiredBlocked (s : State) (t : Ticket)
    (h : t.expiresAt <= s.now) : executionGate s t = false := by
  simp [executionGate, Nat.not_lt_of_ge h]

theorem revokedBlocked (s : State) (t : Ticket)
    (h : s.policy.revoked = true) : executionGate s t = false := by
  simp [executionGate, h]

def initial : State :=
  { now := 0, policy :=
      { epoch := 0, approved := true, revoked := false, inScope := true } }

def ticket0 : Ticket := issue initial 4
def revokedAt1 : State := revoke (advance initial 1)
def useAt2 : State := advance revokedAt1 1
def reapprovedAt3 : State := reapprove (advance useAt2 1)

theorem stale_trace :
    And (useAt2.now = 2)
      (And (useAt2.policy.revoked = true)
        (And (legacyGate useAt2 ticket0 = true)
          (executionGate useAt2 ticket0 = false))) := by
  decide

theorem reapproval_trace :
    And (currentPermit reapprovedAt3.policy = true)
      (And (legacyGate reapprovedAt3 ticket0 = true)
        (executionGate reapprovedAt3 ticket0 = false)) := by
  decide

theorem expiry_trace :
    executionGate (advance initial 4) ticket0 = false := by
  decide

#eval (ticket0.epoch, ticket0.expiresAt, ticket0.cachedPermit)
#eval (useAt2.now, useAt2.policy.epoch, useAt2.policy.revoked,
  legacyGate useAt2 ticket0, executionGate useAt2 ticket0)
#eval (reapprovedAt3.now, reapprovedAt3.policy.epoch,
  currentPermit reapprovedAt3.policy, legacyGate reapprovedAt3 ticket0,
  executionGate reapprovedAt3 ticket0)
#eval executionGate (advance initial 4) ticket0

#print axioms executionGate_exact
#print axioms executionGate_sound
#print axioms epochMismatch
#print axioms expiredBlocked
#print axioms revokedBlocked
#print axioms stale_trace
#print axioms reapproval_trace
#print axioms expiry_trace

end GodelMonthly
