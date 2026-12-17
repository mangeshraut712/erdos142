import Recursion
namespace Signed
open RimInput
noncomputable section
set_option maxHeartbeats 1000000
variable {C : Chart} {v a t : ℝ} {x : Word}

theorem unpush (x : Word) : ∃ a p, x = push a p := by
  obtain ⟨a,ha⟩ := QuotientAddGroup.mk_surjective (x 0)
  refine ⟨4*a,fun i => x (i+1),?_⟩
  funext i
  cases i with
  | zero =>
    change x 0 = ang (4*a)
    unfold ang
    rw [show 4*a/4 = a by ring]
    exact ha.symm
  | succ i => rfl

theorem peel_high {n : ℕ} (hn : 2 ≤ n) (ha : 1 < a)
    (h : x ∈ (tower C (n+1)).P v a) :
    ∃ s y, x = push s y ∧ y ∈ (tower C n).P (a-2) s ∧ cut v (a-2) ≤ s ∧ s < 3 := by
  change x ∈ (advance C (n+2) (tower C n)).P v a at h
  simp only [advance,ite_eq_right (show n+2 ≠ 2 by omega),
    ite_eq_right (show n+2 ≠ 3 by omega)] at h
  rcases h with ⟨_,_,_,_,⟨hh,_⟩|⟨_,s,y,e,hs,l,u,_⟩⟩
  · linarith
  · exact ⟨s,y,e,hs,l,u⟩

theorem high_path {n : ℕ} (hn : 9 ≤ n+2) (ht : 1 < t)
    (h : x ∈ (tower C n).P (a-2) t) : RightPath (tower C n).lag3 a t x := by
  obtain ⟨m,rfl⟩ : ∃ m, n=m+3 := ⟨n-3,by omega⟩
  obtain ⟨s,y,rfl,hy,sl,su⟩ := peel_high (by omega) ht h
  by_cases hs : 1 < s
  · obtain ⟨u,z,rfl,hz,ul,uu⟩ := peel_high (by omega) hs hy
    by_cases hu : 1 < u
    · obtain ⟨b,p,rfl,hp,bl,bu⟩ := peel_high (by omega) hu hz
      exact ⟨s,u,b,p,rfl,su,sl,fun _ => ⟨uu,ul⟩,fun _ _ =>
        ⟨bu,bl,fun hb => (towerSound C m).input.inc _ _ hb hp⟩⟩
    · obtain ⟨b,p,rfl⟩ := unpush z
      exact ⟨s,u,b,p,rfl,su,sl,fun _ => ⟨uu,ul⟩,fun _ hu' => (hu hu').elim⟩
  · obtain ⟨u,z,rfl⟩ := unpush y
    obtain ⟨b,p,rfl⟩ := unpush z
    exact ⟨s,u,b,p,rfl,su,sl,fun hs' => (hs hs').elim,fun hs' => (hs hs').elim⟩

theorem lift_high (n : ℕ) (k : Kind) (hv : -1 ≤ v ∧ v ≤ 1)
    (ha : 1 < a ∧ a < 3) (ht : raw k v (a-2) ≤ t ∧ t < 3)
    (h : x ∈ (tower C n).P (a-2) t) :
    push t x ∈ layer (tower C n).input (n+2) k v a :=
  ⟨hv.1,hv.2,by linarith [ha.1],ha.2,Or.inr ⟨ha.1,t,x,rfl,h,ht.1,ht.2,
    fun _ hn th => high_path hn th h⟩⟩

#print axioms lift_high
end
end Signed
