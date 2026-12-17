import Top
namespace Signed.Flow
open MeasureTheory Set Filter RimInput AllLengths Step
noncomputable section
set_option maxHeartbeats 2100000

def priorMass (n : ℕ) : Prop := ∀ k, 1 ≤ k → k ≤ n+6 → volumeOK concrete k

def negativeInput (n : ℕ) (a : ℝ) :=
  factor (n+4) / 3 * (Step.area Scalar.Gval (cut a 0) -
    Step.area Scalar.Gval (cut a (min 0 (V a))))

def PositiveInput (n : ℕ) : Prop :=
  ∀ a : ℝ, -1 < a ∧ a < 1 →
    4*unit (n+5+1)*zDensity (a+2) ≤ negativeInput n a +
      (∫ t in max 0 (V a)..3, PSlice concrete n a t)

theorem posToZ {n : ℕ} (hn : 4 ≤ n) (p : priorMass n) (h : PositiveInput n) :
    HighZ concrete (n+5) := by
  intro b v hb _ hv
  let a := v-2
  have ha : -1 < a ∧ a < 1 := by unfold a; constructor <;> linarith [hv.1,hv.2]
  have low (k : ℕ) (hk : k ≤ n+6) : LowX concrete k :=
    lowPropagation k (fun i hi hl => p i hi (by omega))
  have sec : SectionLower concrete n Scalar.Gval a :=
    pInput ⟨hn,low n (by omega),low (n+3) (by omega),
      p n (by omega) (by omega),p (n+1) (by omega) (by omega)⟩ ha
  have g : negativeInput n a ≤ ∫ t in min 0 (V a)..0, PSlice concrete n a t :=
    integrateSection sec (min_le_left _ _) le_rfl
  have q := (h a ha).trans (add_le_add g (le_refl _))
  rw [show a+2=v by unfold a; ring] at q
  have fi (l r : ℝ) : IntervalIntegrable (PSlice concrete n a) volume l r :=
    amount_int _ _ _ _ _
  have e : (∫ t in min 0 (V a)..0, PSlice concrete n a t) +
      (∫ t in max 0 (V a)..3, PSlice concrete n a t) =
      (∫ t in V a..3, PSlice concrete n a t) := by
    rcases le_total 0 (V a) with l|l
    · rw [min_eq_left l,max_eq_right l,intervalIntegral.integral_same,zero_add]
    · rw [min_eq_right l,max_eq_left l,intervalIntegral.integral_add_adjacent_intervals (fi _ _) (fi _ _)]
  rw [e] at q
  have t := high_volume concrete (n+4) .terminal b v hb hv
  have eq : (tower concrete (n+5)).Z = layer (tower concrete (n+4)).input (n+4+2) .terminal := by
    rw [tower]
    simp only [advance,ite_eq_right (by omega : n+4+2 ≠ 2)]
  rw [eq]
  change (∫ t in max (-1) (V a)..3, PSlice concrete n a t)/4 ≤ _ at t
  rw [max_eq_right (by unfold V; linarith [ha.1] : -1 ≤ V a)] at t
  refine le_trans ?_ t
  linarith only [q]

structure Bottom (n : ℕ) where
  l : ℕ → ℝ → ℝ
  r : ℕ → ℝ → ℝ
  left : PanelBound l Scalar.left 61430 500
  right : PanelBound r Scalar.right 8430 500
  bound : (Signed.area l 500+Signed.area r 500)/16000 + 663671 +
    7*(Scalar.signedLow:ℝ) - RightCost.integralCost - 13 ≤ Assembly.lowMass (n+5)

def InputsLeft : Prop :=
  ∀ n : ℕ, 71 ≤ n → priorMass n → PositiveInput n ∧ Nonempty (Bottom n)

theorem inputsToTerminal (h : InputsLeft) : TerminalStep := by
  intro j hj p _ _
  obtain ⟨n,rfl⟩ : ∃ n, j=n+5 := ⟨j-5,by omega⟩
  obtain ⟨pos,⟨bot⟩⟩ := h n (by omega) p
  have z := posToZ (by omega) p pos
  exact ⟨⟨bot.l,bot.r,hPanel,bot.left,bot.right,panelShape,13,0,
    by norm_num,by rw [sub_zero]; exact topBound (by omega) (fun d l u => p d l (by omega)) z,
    bot.bound⟩⟩

theorem rateFromInputs (h : InputsLeft) (m : ℕ) (hm : 2 ≤ m) :
    ∀ᶠ n : ℕ in atTop, ∃ A : Finset (Fin n → ZMod m), Good A ∧
      ((562123/1000000:ℝ) * m)^n ≤ A.card :=
  rateFromTerminal (inputsToTerminal h) m hm

#check rateFromInputs
#print axioms posToZ
#print axioms inputsToTerminal
#print axioms rateFromInputs
end
end Signed.Flow
