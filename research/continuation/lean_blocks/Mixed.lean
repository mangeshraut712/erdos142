import Terminal
namespace Signed
open RimInput
noncomputable section
set_option maxHeartbeats 1500000

theorem real_mid {a b c : ℝ} (h : Midpoint a b c) (l : -4 < a+c-2*b)
    (r : a+c-2*b < 4) : a+c=2*b := by
  obtain ⟨j,hj⟩ := h
  have lo : -1 < (j:ℝ) := by linarith
  have hi : (j:ℝ) < 1 := by linarith
  have lo' : -1 < j := by exact_mod_cast lo
  have hi' : j < 1 := by exact_mod_cast hi
  have e : j = 0 := by omega
  subst j
  simpa using hj

variable {C : Chart} {Z : Fam} {F : Set Word} {x y z : LowPoint}

theorem phi_mid (hx : Admit C Z F x) (hy : Admit C Z F y) (hz : Admit C Z F z)
    (e : x.out+z.out=y.out+y.out) {t : ℝ} (tl : 0 ≤ t) (tr : t ≤ 1/2)
    (pos : 0 < y.phi C t) : 2*y.phi C t ≤ x.phi C t + z.phi C t := by
  obtain ⟨re,ae,sm⟩ := low_mid hx hy hz e
  have ya := (hy.support t tl tr pos).2.1
  have xa : x.a < 1 := by linarith [hz.a.1]
  have za : z.a < 1 := by linarith [hx.a.1]
  have ya' : y.a < 1 := by linarith
  have se := sm xa ya' za
  simp only [LowPoint.phi,ite_eq_left xa,ite_eq_left ya',ite_eq_left za] at pos ⊢
  have mx := le_max_right (0:ℝ) (C.E t x.r x.a-x.s)
  have mz := le_max_right (0:ℝ) (C.E t z.r z.a-z.s)
  rw [max_eq_right (by rcases lt_max_iff.mp pos with h|h; · exact (lt_irrefl _ h).elim
                       exact h.le : 0 ≤ C.E t y.r y.a-y.s)]
  linarith only [C.conv t _ _ _ _ _ _ re ae,se,mx,mz]

theorem phi_mirror (hx : Admit C Z F x) (hy : Admit C Z F y)
    {b v s : ℝ} {l : ℤ} (hxr : x.r < 1/2) (hxa : x.a < 1)
    (xr : x.a+3*x.r/10 ≤ 68/100)
    (re : x.r+b=2*y.r) (ae : x.a+v=2*y.a)
    (vb : U b ≤ v) (win : v < 1 → (V v-1 ≤ s ∧ s < V v) ∧
      (0 ≤ l ∧ l ≤ 1) ∧ (-1/2 ≤ b → gate b v ≤ s))
    (me : Midpoint (x.s+2*x.k) (y.s+2*y.k) (s+2*l))
    (t : ℝ) (tl : 0 ≤ t) (tr : t ≤ 1/2) (pos : 0 < y.phi C t) :
    y.phi C t < x.phi C t := by
  have ya := (hy.support t tl tr pos).2.1
  have ya' : y.a < 1 := by linarith
  have va : v ≤ 1-x.a := by linarith
  obtain ⟨wv,wl,gg⟩ := win (by linarith [hx.a.1])
  have se := (signedMidpoint (V x.a) (V y.a) (V v) _ _ _ _ _ _
    (by unfold V; linarith) ⟨(hx.win hxa).1,(hx.win hxa).2.1⟩
    ⟨(hy.win ya').1,(hy.win ya').2.1⟩ wv hx.k wl me).1
  have mg := C.mirror t x.r x.a b v tl tr hx.r.1 hxr hx.a.1 hx.a.2.1 xr
    (by linarith [hy.r.1]) vb va
  rw [show (x.r+b)/2=y.r by linarith,show (x.a+v)/2=y.a by linarith] at mg
  have gs := gg (by linarith [hy.r.1])
  simp only [LowPoint.phi,ite_eq_left hxa,ite_eq_left ya'] at pos ⊢
  have hpos : 0 < C.E t y.r y.a-y.s := (lt_max_iff.mp pos).resolve_left (lt_irrefl _)
  rw [max_eq_right hpos.le]
  exact lt_of_lt_of_le (by linarith only [gs,mg,se,hpos] :
    C.E t y.r y.a-y.s < C.E t x.r x.a-x.s) (le_max_right _ _)

theorem prime_bound (hx : Admit C Z F x) (hy : Admit C Z F y)
    {b v s : ℝ} {l : ℤ} (xa : x.a < 1/2) (xk : x.k = 0)
    (xs : x.s ≤ 563999/1000000) (re : x.r+b=2*y.r)
    (vb : U b ≤ v) (v3 : v < 3)
    (vs : 1 < v → l = 0 ∧ -41/100 < s ∧ s < 3 ∧ V (v-2) ≤ s)
    (ma : Midpoint (x.a+2) y.a v)
    (ms : Midpoint (x.s+2*x.k) y.s (s+2*l)) :
    2*y.q ≤ x.q := by
  have u : U x.r + U b = 2*U y.r := by unfold U; linarith
  obtain ⟨j,hj⟩ := ma
  have lo : 0 < (j:ℝ) := by linarith only [hj,u,hx.a.2.1,hy.a.2.2,vb]
  have hi : (j:ℝ) < 2 := by linarith only [hj,xa,v3,hy.a.1]
  have l' : 0 < j := by exact_mod_cast lo
  have h' : j < 2 := by exact_mod_cast hi
  have j1 : j = 1 := by omega
  subst j
  norm_num at hj
  have ya : y.a < 3/4 := by linarith
  obtain ⟨rfl,sl,su,top⟩ := vs (by linarith [hy.a.1])
  rw [xk] at ms
  norm_num at ms
  obtain ⟨yl,yr,δ⟩ := hy.win (by linarith)
  have xl := (hx.win (by linarith)).2.2
  unfold V at yr top
  have se := real_mid ms (by linarith) (by linarith)
  unfold LowPoint.q V
  linarith

#print axioms phi_mid
#print axioms phi_mirror
#print axioms prime_bound
end
end Signed
