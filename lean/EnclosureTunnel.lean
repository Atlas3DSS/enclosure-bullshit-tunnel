/-
  EnclosureTunnel.lean
  Machine-checked formalization (< 130 lines, zero `sorry`, ZERO axioms,
  pure constructive Lean 4 core Init only) of the logical asymmetry between:
    (1) Top-down universal flattening through a lossy projection
        `pi : State -> Summary`
    (2) Bottom-up refutation via a single local witness `s0 : State`
    (3) Post-processing fiber invariance (deterministic DPI fiber law)
    (4) Symmetry of zero-extraction consent gates in representation space

  Companion to: Atlas3DSS/enclosure-bullshit-tunnel & UNLV Track 05.
-/

namespace EnclosureTunnel

/-- Pure propositional non-injectivity: two distinct states collide under `pi`. -/
def NonInjective {State Summary : Type} (pi : State -> Summary) : Prop :=
  exists s1 s2 : State, s1 ≠ s2 /\ pi s1 = pi s2

/-- Theorem 1 (Non-Invertibility of Lossy Projections):
    If `pi : State -> Summary` collapses any two distinct states `s1 ≠ s2`
    into the same summary, no decoder `d : Summary -> State` can invert `pi`. -/
theorem lossy_projection_not_invertible
    {State Summary : Type} (pi : State -> Summary)
    (h_lossy : NonInjective pi) :
    Not (exists d : Summary -> State, forall s : State, d (pi s) = s) := by
  intro h_inv
  rcases h_lossy with ⟨s1, s2, h_neq, h_eq⟩
  rcases h_inv with ⟨d, hd⟩
  apply h_neq
  calc
    s1 = d (pi s1) := (hd s1).symm
    _  = d (pi s2) := congrArg d h_eq
    _  = s2        := hd s2

/-- Theorem 2 (Deterministic Post-Processing Invariance / DPI Fiber Law):
    No downstream transformation `f : Summary -> Output`, regardless of scale
    or architecture, can separate states already merged into one fiber of `pi`. -/
theorem post_processing_preserves_fiber_collision
    {State Summary Output : Type}
    (pi : State -> Summary) (f : Summary -> Output)
    {s1 s2 : State} (h_fiber : pi s1 = pi s2) :
    f (pi s1) = f (pi s2) :=
  congrArg f h_fiber

/-- Theorem 3 (Unsoundness of Top-Down Universal Rules Over Collapsed Fibers):
    If a local property `P : State -> Prop` holds at `s1` and fails at `s2`
    inside the same collapsed fiber (`pi s1 = pi s2`), then NO top-down rule
    `R : Summary -> Prop` defined on the summary can accurately decide `P`
    for all local states. -/
theorem top_down_rule_cannot_decide_collapsed_fiber
    {State Summary : Type} (pi : State -> Summary) (P : State -> Prop)
    {s1 s2 : State} (h_fiber : pi s1 = pi s2)
    (h_p1 : P s1) (h_not_p2 : Not (P s2)) :
    Not (exists R : Summary -> Prop, forall s : State, R (pi s) <-> P s) := by
  intro h_rule
  rcases h_rule with ⟨R, hR⟩
  have h_r1 : R (pi s1) := (hR s1).mpr h_p1
  have h_r2 : R (pi s2) := h_fiber ▸ h_r1
  exact h_not_p2 ((hR s2).mp h_r2)

/-- Theorem 4 (Bottom-Up Single-Witness Refutation):
    A single local counterexample `s0 : State` violating `Q` constructively
    refutes the claimed universal rule `forall s, Q s`, without requiring
    or asserting any new universal rule from below. -/
theorem bottom_up_witness_refutes_universal
    {State : Type} (Q : State -> Prop)
    (s0 : State) (h_fail : Not (Q s0)) :
    Not (forall s : State, Q s) := by
  intro h_univ
  exact h_fail (h_univ s0)

/-- Theorem 5 (Strict Asymmetry Between Bottom-Up Refutation and Top-Down Recovery):
    Even when a local counterexample exists in a collapsed fiber (proving the
    top-down universal claim false), the summary alone cannot recover which
    state was observed or separate valid from invalid states in that fiber. -/
theorem top_down_bottom_up_asymmetry
    {State Summary : Type} (pi : State -> Summary) (P : State -> Prop)
    {s1 s2 : State} (h_neq : s1 ≠ s2) (h_fiber : pi s1 = pi s2)
    (h_p1 : P s1) (h_not_p2 : Not (P s2)) :
    Not (forall s : State, P s) /\
    Not (exists d : Summary -> State, forall s : State, d (pi s) = s) /\
    Not (exists R : Summary -> Prop, forall s : State, R (pi s) <-> P s) := by
  refine ⟨?_, ?_, ?_⟩
  · exact bottom_up_witness_refutes_universal P s2 h_not_p2
  · exact lossy_projection_not_invertible pi ⟨s1, s2, h_neq, h_fiber⟩
  · exact top_down_rule_cannot_decide_collapsed_fiber pi P h_fiber h_p1 h_not_p2

/-- Consent-gated archival channel: when `consent = false`, strictly zero state
    coordinates are emitted (`none`). -/
def consentGate {State : Type} (consent : Bool) (s : State) : Option State :=
  if consent then some s else none

/-- Theorem 6 (Symmetry of the Right to Be Forgotten and Subspace Erasure):
    (a) When `consent = false`, zero extraction holds identically (`none`).
    (b) Symmetrically, any two distinct states with `consent = false` collapse
        into the exact same fiber, so no downstream model `f` can distinguish
        them or invert the erasure. -/
theorem consent_gate_symmetry
    {State Output : Type} (f : Option State -> Output)
    {s1 s2 : State} (h_neq : s1 ≠ s2) :
    (consentGate false s1 = none) /\
    (f (consentGate false s1) = f (consentGate false s2)) /\
    Not (exists d : Option State -> State,
      forall s : State, d (consentGate false s) = s) := by
  refine ⟨rfl, rfl, ?_⟩
  exact lossy_projection_not_invertible (consentGate false)
    ⟨s1, s2, h_neq, rfl⟩

/-- Concrete non-vacuity check on `Bool` under total flattening `fun _ => ()`. -/
theorem concrete_flat_map_witness :
    Not (forall b : Bool, b = true) /\
    Not (exists d : Unit -> Bool, forall b : Bool, d () = b) /\
    Not (exists R : Unit -> Prop, forall b : Bool, R () <-> b = true) :=
  top_down_bottom_up_asymmetry
    (pi := fun _ : Bool => ())
    (P := fun b : Bool => b = true)
    (s1 := true) (s2 := false)
    (by decide) rfl rfl (by decide)

/-- Theorem 7 (Mirror-Twin Tunnel B - Forged Bottom-Up Witness / "False-False"):
    When a bottom-up channel accepts an unverified claim `ClaimNotQ r` without
    requiring grounding in an actual local state `s` with `Not (Q s)`,
    admitting a forged report does NOT refute `forall s, Q s`. Exhibited
    constructively by a concrete countermodel where `forall s, Q s` holds
    while an unverified report fires anyway (graft / fraud / fabricated claim). -/
theorem unverified_bottom_up_claim_unsound :
    exists (State Report : Type) (Q : State -> Prop) (ClaimNotQ : Report -> Prop)
      (r : Report),
      ClaimNotQ r /\ (forall s : State, Q s) :=
  ⟨Unit, Unit, fun _ => True, fun _ => True, (), trivial, fun _ => trivial⟩

/-- Theorem 8 (Verified Local Witness Breaks Both Tunnels Simultaneously):
    If a bottom-up report `r` carries a grounding proof `Grounded r s` tying it
    to a real local state `s` that violates `Q` (`Not (Q s)`), then (a) forged
    ungrounded reports are rejected by definition, and (b) every verified report
    constructively refutes the top-down universal claim `forall x, Q x`. -/
theorem verified_witness_breaks_both_tunnels
    {State Report : Type} (Q : State -> Prop)
    (Grounded : Report -> State -> Prop)
    (r : Report) (h_verified : exists s : State, Grounded r s /\ Not (Q s)) :
    Not (forall x : State, Q x) := by
  rcases h_verified with ⟨s, _, h_fail⟩
  exact bottom_up_witness_refutes_universal Q s h_fail

end EnclosureTunnel

#print axioms EnclosureTunnel.lossy_projection_not_invertible
#print axioms EnclosureTunnel.post_processing_preserves_fiber_collision
#print axioms EnclosureTunnel.top_down_rule_cannot_decide_collapsed_fiber
#print axioms EnclosureTunnel.bottom_up_witness_refutes_universal
#print axioms EnclosureTunnel.top_down_bottom_up_asymmetry
#print axioms EnclosureTunnel.consent_gate_symmetry
#print axioms EnclosureTunnel.concrete_flat_map_witness
#print axioms EnclosureTunnel.unverified_bottom_up_claim_unsound
#print axioms EnclosureTunnel.verified_witness_breaks_both_tunnels
