import Lifts
namespace Signed
open RimInput
noncomputable section

abbrev Fam := ℝ → Slices

def Safe (D : Fam) : Prop :=
  ∀ ⦃u v w a b c : ℝ⦄ ⦃x y z : Word⦄, u+w = 2*v →
    x ∈ D u a → y ∈ D v b → z ∈ D w c → x+z=y+y → a+c ≠ 4+2*b

theorem Safe.fixed {D : Fam} (h : Safe D) (v : ℝ) : NoWrap (D v) :=
  fun _ _ _ _ _ _ => h (by ring : v+v=2*v)

def lpush (t : ℝ) (i : ℤ) := push (t+2*i)

theorem center {a b c : ℝ} {i : ℤ} {x y z : Word}
    (h : push a x + push c z = lpush b i y + lpush b i y) :
    Midpoint a b c ∧ x+z=y+y := by
  obtain ⟨⟨j,hj⟩,e⟩ := heads h
  exact ⟨⟨i+j,by push_cast; linarith⟩,e⟩

/-- Only the branch data reached by a possible mixed carry are constrained.
D is the T family four dimensions down. The tails are logical witnesses,
so no extraction or uniqueness of a path is assumed. -/
def LeftPath (D : Fam) (t : ℝ) (x : Word) : Prop :=
  ∃ (s a b : ℝ) (p : Word), x = push (s+shear t) (push a (push b p)) ∧
    0 ≤ s ∧ s < 3 ∧ (s < 1-rim t ∨ 1 < s ∧ s < 3-rim t) ∧
    (1 < s → a < 3 ∧ level t+3*(s-2)/2 ≤ a) ∧
    (1 < s → 1 < a → b < 3 ∧ V (a-2) ≤ b ∧ (1 < b → p ∈ D (a-2) b))

def RightPath (D : Fam) (w t : ℝ) (x : Word) : Prop :=
  ∃ (s a b : ℝ) (p : Word), x = push s (push a (push b p)) ∧
    s < 3 ∧ cut (w-2) (t-2) ≤ s ∧
    (1 < s → a < 3 ∧ cut (t-2) (s-2) ≤ a) ∧
    (1 < s → 1 < a → b < 3 ∧ cut (s-2) (a-2) ≤ b ∧ (1 < b → p ∈ D (a-2) b))

def CenterPath (D : Fam) (τ : ℝ) (x : Word) : Prop :=
  ∃ (σ η φ : ℝ) (i j k : ℤ) (p : Word), x = lpush σ i (lpush η j (lpush φ k p)) ∧
    (7/100 ≤ σ ∧ σ < min 1 (4955/10000+3*τ/2)) ∧
    (0 ≤ η ∧ η < cut τ σ) ∧
    (η < 1 → 0 ≤ φ ∧ φ < min (cut σ η) (cap η) ∧ (φ < 1 → p ∈ D η φ))

theorem paths {D : Fam} (safe : Safe D) {w t u τ : ℝ} {x y z : Word}
    (hw : w < 3) (ht : t<1886/1000 ∧ t+u=4+2*τ ∧ u<3)
    (hx : LeftPath D t x) (hy : CenterPath D τ y) (hz : RightPath D w u z)
    (eq : x+z=y+y) : False := by
  obtain ⟨s,a,b,p,rfl,s0,s3,hr,ha,hb⟩ := hx
  obtain ⟨σ,η,φ,i,j,k,q,rfl,hσ,hη,hφ⟩ := hy
  obtain ⟨s',a',b',r,rfl,s3',hs',ha',hb'⟩ := hz
  obtain ⟨ms,eq1⟩ := center eq
  obtain ⟨ma,eq2⟩ := center eq1
  obtain ⟨mb,eq3⟩ := center eq2
  apply excluded w t u s s' a a' b b' τ σ η φ hw ht ⟨s0,s3,s3',hs'⟩ _ _
    ⟨hσ.1,(lt_min_iff.mp hσ.2).2⟩ hr hη _ ms ma mb
  · intro l r' al ar ae η1 bl br φ1
    exact safe (by linarith : (a-2)+(a'-2)=2*η) ((hb l al).2.2 bl)
      ((hφ η1).2.2 φ1) ((hb' r' ar).2.2 br) eq3
  · intro l r'
    exact ⟨(ha l).1,(ha' r').1,(ha l).2,(ha' r').2⟩
  · intro l r' al ar
    exact ⟨(hb l al).1,(hb' r' ar).1,(hb l al).2.1,(hb' r' ar).2.1⟩
  · intro h
    exact ⟨(hφ h).1,(lt_min_iff.mp (hφ h).2.1).2⟩

theorem positive {a b c : ℝ} (ha : a < 3) (hb : -1 < b) (hc : c < 3)
    (hs : 2*b < a+c) (h : Midpoint a b c) : a+c=4+2*b ∧ b<1 := by
  obtain ⟨j,hj⟩ := h
  have lo : 0 < (j:ℝ) := by linarith
  have hi : (j:ℝ) < 2 := by linarith
  have i : 0 < j := by exact_mod_cast lo
  have i' : j < 2 := by exact_mod_cast hi
  have e : j = 1 := by omega
  subst j
  norm_num at hj
  constructor <;> linarith

#print axioms paths
end
end Signed
