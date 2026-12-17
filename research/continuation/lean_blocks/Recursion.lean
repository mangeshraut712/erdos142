import Select
namespace Signed
open RimInput
noncomputable section

def basic : Fam := fun _ a => {x | (0 ≤ a ∧ a < 2) ∧ x ∈ box 0}

theorem basicSafe : Safe basic := by
  rintro _ _ _ a b c _ _ _ _ ⟨⟨_,ha⟩,_⟩ ⟨⟨hb,_⟩,_⟩ ⟨⟨_,hc⟩,_⟩ _ e
  linarith

structure Frame where
  T : Fam
  P : Fam
  Z : Fam
  F : Set Word
  prev : Set Word
  lag1 : Fam
  lag2 : Fam
  lag3 : Fam

def Frame.input (q : Frame) : Input := ⟨q.T,q.P,q.lag3,q.prev⟩
structure Sound (q : Frame) : Prop where
  input : Valid q.input
  first : Safe q.lag1
  second : Safe q.lag2
  zSafe : Safe q.Z
  zThin : ∀ v, Thin (pack (q.Z v))
  free : Thin q.F

def init : Frame := ⟨basic,basic,basic,box 1,box 0,basic,basic,basic⟩

theorem initSound : Sound init :=
  ⟨⟨basicSafe,basicSafe,basicSafe,fun _ _ _ => Set.Subset.rfl,fun _ => seed 1,
    fun _ => seed 1,seed 0⟩,basicSafe,basicSafe,basicSafe,fun _ => seed 1,seed 1⟩

def advance (C : Chart) (j : ℕ) (q : Frame) : Frame :=
  ⟨layer q.input j (if j = 2 then .first else .plain),
   layer q.input j (if j = 2 then .first else if j = 3 then .plain else .signed),
   layer q.input j (if j = 2 then .first else .terminal),
   if j ≤ 4 then box j else terminal C q.Z q.prev,
   q.F,q.T,q.lag1,q.lag2⟩

theorem high_incl (A : Input) (j : ℕ) (v a : ℝ) (ha : 1<a) :
    layer A j .signed v a ⊆ layer A j .plain v a := by
  rintro x ⟨l,r,b,t,⟨lt,_⟩|⟨gt,u,p,eq,hp,lo,hi,_⟩⟩
  · linarith
  · exact ⟨l,r,b,t,Or.inr ⟨gt,u,p,eq,hp,lo,hi,by simp⟩⟩

theorem advanceSound (C : Chart) (j : ℕ) {q : Frame} (h : Sound q) :
    Sound (advance C j q) := by
  refine ⟨⟨layerSafe h.input j _,layerSafe h.input j _,h.second,?_,
    layerThin h.input j _,layerThin h.input j _,h.free⟩,
    h.input.tSafe,h.first,layerSafe h.input j _,layerThin h.input j _,?_⟩
  · intro v a ha
    simp only [Frame.input,advance]
    split
    · exact Set.Subset.rfl
    split
    · exact Set.Subset.rfl
    · exact high_incl _ _ _ _ ha
  · simp only [advance]
    split
    · exact seed j
    · exact terminalThin C h.zSafe h.zThin h.input.free

def tower (C : Chart) : ℕ → Frame
  | 0 => init
  | n+1 => advance C (n+2) (tower C n)

theorem towerSound (C : Chart) (n : ℕ) : Sound (tower C n) := by
  induction n with
  | zero => exact initSound
  | succ n h => exact advanceSound C (n+2) h

def region (C : Chart) (d : ℕ) : Set (AllLengths.Torus d) :=
  truncSet d (tower C (d-1)).F

theorem score (C : Chart) (d : ℕ) : AllLengths.Scorable (region C d) :=
  truncate (towerSound C (d-1)).free d

#print axioms score
end
end Signed
