import Concrete
namespace Signed
open RimInput
noncomputable section
set_option maxHeartbeats 1200000

def track (n : ℕ) (a : ℝ) := if n = 0 then 8/5 < a ∧ a < 2 else 11/5 < a ∧ a < 3

def band : ℕ → Set Word
  | 0 => {0}
  | n+1 => {x | ∃ t p, track n t ∧ p ∈ band n ∧ x = push t p}

variable {C : Chart}
def Core (C : Chart) (n : ℕ) : Prop :=
  ∀ v a p, -1 ≤ v → v ≤ 1 → track n a → p ∈ band n →
    p ∈ (tower C n).P v a ∧ p ∈ (tower C n).T v a ∧ p ∈ (tower C n).Z v a

theorem track_min {n : ℕ} {a : ℝ} (h : track n a) : 8/5 < a ∧ a < 3 := by
  unfold track at h
  split at h <;> constructor <;> linarith [h.1,h.2]

theorem track_hi {n : ℕ} {a : ℝ} (hne : n ≠ 0) (h : track n a) :
    11/5 < a ∧ a < 3 := by simpa [track,hne] using h

theorem track_path (n : ℕ) (big : 9 ≤ n+2)
    (ih : ∀ m, m < n → Core C m) (x : Word) (hx : x ∈ band n)
    (a t : ℝ) (ha : 11/5 < a ∧ a < 3) (ht : 11/5 < t ∧ t < 3) :
    RightPath (tower C n).lag3 a t x := by
  obtain ⟨m,rfl⟩ : ∃ m, n=m+3 := ⟨n-3,by omega⟩
  obtain ⟨s,y,hs,hy,rfl⟩ := hx
  obtain ⟨u,z,hu,hz,rfl⟩ := hy
  obtain ⟨b,p,hb,hp,rfl⟩ := hz
  obtain ⟨sl,sr⟩ := track_hi (by omega) hs
  obtain ⟨ul,ur⟩ := track_hi (by omega) hu
  obtain ⟨bl,br⟩ := track_hi (by omega) hb
  have tp := (ih m (by omega) (u-2) b p (by linarith) (by linarith) hb hp).2.1
  refine ⟨s,u,b,p,rfl,sr,?_,fun _ => ⟨ur,?_⟩,fun _ _ => ⟨br,?_,fun _ => ?_⟩⟩
  · unfold cut; linarith [ha.1,ht.2]
  · unfold cut; linarith [ht.1]
  · unfold cut; linarith
  · exact tp

theorem track_core (C : Chart) (n : ℕ) : Core C n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro v a x vl vr ta hx
    cases n with
    | zero =>
      obtain ⟨l,r⟩ := (show 8/5 < a ∧ a < 2 by simpa [track] using ta)
      have h : x ∈ basic v a := ⟨⟨by linarith,r⟩,hx⟩
      exact ⟨h,h,h⟩
    | succ n =>
      obtain ⟨al,ar⟩ := track_hi (by omega) ta
      obtain ⟨t,p,tt,hp,rfl⟩ := hx
      obtain ⟨tl,tr⟩ := track_min tt
      have mem := (ih n (by omega) (a-2) t p (by linarith) (by linarith) tt hp).1
      have good (k : Kind) (hk : n = 0 → k = .first) :
          push t p ∈ layer (tower C n).input (n+2) k v a := by
        refine ⟨vl,vr,by linarith,ar,Or.inr ⟨by linarith,t,p,rfl,mem,?_,tr,?_⟩⟩
        · by_cases eq : n=0
          · rw [hk eq]; simp only [raw]; linarith
          have l := (track_hi eq tt).1
          cases k <;> simp only [raw,cut,V] <;> linarith
        · intro _ big _
          exact track_path n big (fun m hm => ih m (by omega)) p hp a t
            ⟨al,ar⟩ (track_hi (by omega) tt)
      exact ⟨good _ (by intro eq; simp [eq]),good _ (by intro eq; simp [eq]),
        good _ (by intro eq; simp [eq])⟩

theorem band_mem (C : Chart) (d : ℕ) (big : 5 ≤ d) : band d ⊆ (tower C (d-1)).F := by
  obtain ⟨n,rfl⟩ : ∃ n, d=n+3 := ⟨d-3,by omega⟩
  intro x hx
  obtain ⟨a,y,ta,hy,rfl⟩ := hx
  obtain ⟨v,z,tv,hz,rfl⟩ := hy
  obtain ⟨s,p,ts,hp,rfl⟩ := hz
  obtain ⟨al,ar⟩ := track_hi (by omega) ta
  obtain ⟨vl,vr⟩ := track_hi (by omega) tv
  obtain ⟨sl,sr⟩ := track_hi (by omega) ts
  have hm := (track_core C (n+1) (a-2) v (push s p) (by linarith) (by linarith)
    tv ⟨s,p,ts,hp,rfl⟩).2.2
  change _ ∈ (advance C (n+3) (tower C (n+1))).F
  simp only [advance,ite_eq_right (by omega : ¬n+3 ≤ 4)]
  apply Or.inr
  refine ⟨a-2,v,s,0,p,?_,⟨by linarith,by linarith⟩,⟨?_,vr⟩,?_,?_,?_⟩
  · simp [lpush]
  · unfold U; linarith
  · simpa [lpush] using hm
  · intro h; linarith
  · intro _
    exact ⟨rfl,by linarith,sr,by unfold V; linarith⟩

#print axioms band_mem
end
end Signed
