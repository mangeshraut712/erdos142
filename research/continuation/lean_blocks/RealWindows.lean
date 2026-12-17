import Windows
import TableIntegrals
import ScalarBridge
namespace Signed.Scalar
noncomputable section
set_option maxHeartbeats 1200000
set_option maxRecDepth 8000

def realWindow (r d : ℕ) :=
  let a := u r-1000000
  let b := min (u r) 1000000
  2*(zIntegral b + 1427683559*(a:ℝ)/1000000 - zIntegral (a+d))

def leftEnd (i : ℕ) := realWindow i 0 + zIntegral (min 1000000 (u i+B i-1000000))
    - zIntegral (u i-1000000)
def rightEnd (i : ℕ) := realWindow (500+i) (g (500+i))
def highEnd (i : ℕ) := zIntegral 3000000-zIntegral (1169*i-493000)

theorem floored (a : ℕ) :
    ((1427683559*a/1000000:ℕ):ℝ) ≤ 1427683559*(a:ℝ)/1000000 := by
  have e := (Piece.rounding (1427683559*a) 1000000 (by decide)).1
  push_cast at e
  exact e

theorem clip (x y : ℕ) (hk : y+1 ≤ x) :
    ((x-y-1:ℕ):ℝ) = (x:ℝ)-y-1 := by
  rw [Nat.cast_sub (by omega : 1 ≤ x-y), Nat.cast_sub (by omega : y ≤ x),Nat.cast_one]

theorem lowBound (r d : ℕ) (h : window r d = true) :
    (low r d:ℝ) ≤ realWindow r d := by
  let a := u r-1000000
  let b := min (u r) 1000000
  have e : a+d ≤ b ∧ b ≤ 1000000 ∧ primitive (a+d)+1 ≤
      primitive b+1427683559*a/1000000 := of_decide_eq_true h
  change ((2*(primitive b+1427683559*a/1000000-primitive (a+d)-1):ℕ):ℝ) ≤
    2*(zIntegral b + 1427683559*(a:ℝ)/1000000 - zIntegral (a+d))
  rw [Nat.cast_mul,clip _ _ e.2.2,Nat.cast_add,Nat.cast_ofNat]
  have hb := scalarEval b (e.2.1.trans (by decide))
  have ha := scalarEval (a+d) (e.1.trans (e.2.1.trans (by decide)))
  linarith only [hb.1,ha.2,floored a]

theorem leftBound (i : ℕ) (hi : i ≤ 500) : (left i:ℝ) ≤ leftEnd i := by
  have h := List.all_eq_true.mp leftTest i (List.mem_range.mpr (by omega))
  simp only [Bool.and_eq_true,qtest,decide_eq_true_eq] at h
  let a := u i-1000000
  let b := min 1000000 (u i+B i-1000000)
  have e : a ≤ b ∧ primitive a+1 ≤ primitive b := h.2
  have n := e.2.trans (Nat.le_add_left (primitive b) (low i 0))
  have w : b ≤ 3000000 := (min_le_left _ _).trans (by decide)
  have g := scalarEval b w
  have f := scalarEval a (e.1.trans w)
  change ((low i 0+primitive b-primitive a-1:ℕ):ℝ) ≤
    realWindow i 0 + zIntegral b - zIntegral a
  rw [clip _ _ n,Nat.cast_add]
  linarith only [lowBound i 0 h.1,f.2,g.1]

theorem rightBound (i : ℕ) (hi : i ≤ 500) : (right i:ℝ) ≤ rightEnd i :=
  lowBound _ _ (List.all_eq_true.mp rightTest i (List.mem_range.mpr (by omega)))

theorem highBound (i : ℕ) (hi : i ≤ 2000) : (high i:ℝ) ≤ highEnd i := by
  let x := 1169*i-493000
  have e : x ≤ 3000000 ∧ primitive x+1 ≤ primitive 3000000 :=
    of_decide_eq_true (List.all_eq_true.mp highTest i (List.mem_range.mpr (by omega)))
  change ((primitive 3000000-primitive x-1:ℕ):ℝ) ≤ zIntegral 3000000-zIntegral x
  rw [clip _ _ e.2]
  linarith only [(scalarEval 3000000 le_rfl).1,(scalarEval x e.1).2]

structure RealPanels (f : ℕ → ℝ → ℝ) (endpoints : ℕ → ℝ) (K : ℝ) (n : ℕ) : Prop where
  start : ∀ i ≤ n, endpoints i ≤ f i 0
  finish : ∀ i < n, endpoints (i+1) ≤ f i 1
  curve : ∀ i < n, Error.Curvature (f i) K
  integ : ∀ i < n, IntervalIntegrable (f i) MeasureTheory.volume 0 1

theorem panelProof {f : ℕ → ℝ → ℝ} {e : ℕ → ℝ} {g : ℕ → ℕ} {K : ℝ} {n : ℕ}
    (h : RealPanels f e K n) (b : ∀ i ≤ n, (g i:ℝ) ≤ e i) : PanelBound f g K n :=
  ⟨fun i hi => (b i hi).trans (h.start i hi),fun i hi => (b (i+1) hi).trans (h.finish i hi),
    h.curve,h.integ⟩

theorem ordinary_bound {l r h : ℕ → ℝ → ℝ}
    (L : RealPanels l leftEnd 61430 500) (R : RealPanels r rightEnd 8430 500)
    (H : RealPanels h highEnd 8430 2000) :
    (449746998:ℝ) - 25895/96 ≤ ordinaryArea l r h := by
  have c := whole_ordinary (panelProof L leftBound) (panelProof R rightBound)
    (panelProof H highBound)
  rw [computed] at c
  push_cast at c
  exact c

#print axioms ordinary_bound
end
end Signed.Scalar
