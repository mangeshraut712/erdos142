import Std
namespace Occupancy
-- k denotes the number of gaps. All positions beyond N are unoccupied.
def hit (A : Nat → Prop) (k s x : Nat) : Prop :=
  ∀ i, i ≤ k → A (x+i*s)
def miss (A : Nat → Prop) (k s x : Nat) : Prop :=
  A x ∧ ¬ hit A k s x

theorem chain (A : Nat → Prop) (k s x j : Nat) (ax : A x)
    (ok : ∀ t, t < j → ¬ miss A k s (x+t*k*s)) :
    hit A (j*k) s x := by
  induction j with
  | zero =>
    intro i hi
    simp at hi
    simpa [hi] using ax
  | succ j ih =>
    have old := ih (fun t ht => ok t (by omega))
    have last : hit A k s (x+j*k*s) := by
      apply Classical.byContradiction
      intro h
      exact ok j (by omega) ⟨old (j*k) (by omega),h⟩
    intro i hi
    rw [Nat.succ_mul] at hi
    by_cases h : i ≤ j*k
    · exact old i h
    · have a := last (i-j*k) (by omega)
      rw [Nat.add_assoc, ← Nat.add_mul, Nat.add_sub_of_le (by omega : j*k ≤ i)] at a
      exact a

theorem broken (A : Nat → Prop) (k s x j : Nat)
    (bad : miss A k (j*s) x) : ∃ t, t < j ∧ miss A k s (x+t*k*s) := by
  apply Classical.byContradiction
  intro h
  have ok : ∀ t, t < j → ¬ miss A k s (x+t*k*s) :=
    fun t ht hm => h ⟨t,ht,hm⟩
  have all := chain A k s x j bad.1 ok
  apply bad.2
  intro i hi
  have a := all (j*i) (Nat.mul_le_mul_left j hi)
  rwa [Nat.mul_comm j i, Nat.mul_assoc] at a

def total (f : Nat → Nat) : Nat → Nat
 | 0 => 0
 | n+1 => total f n + f n

theorem add (f g : Nat → Nat) (n : Nat) :
    total (fun i => f i + g i) n = total f n + total g n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [total,ih]; omega

theorem monotone (f g : Nat → Nat) (n : Nat)
    (h : ∀ i, i < n → f i ≤ g i) : total f n ≤ total g n := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih =>
    rw [total,total]
    exact Nat.add_le_add (ih (fun i hi => h i (by omega))) (h n (by omega))

theorem atMost (f : Nat → Nat) (t n : Nat) (h : t < n) :
    f t ≤ total f n := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [total]
    by_cases a : t=n
    · rw [a];omega
    · have := ih (by omega);omega

theorem shifted (f : Nat → Nat) (n b : Nat) :
    total (fun i => f (i+b)) n + total f b = total f (n+b) := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [Nat.succ_add,total,total]; omega

theorem boundedShift (f : Nat → Nat) (n b : Nat)
    (h : ∀ i, n ≤ i → f i=0) : total (fun i => f (i+b)) n ≤ total f n := by
  have z : total f (n+b) = total f n := by
    induction b with
    | zero => rfl
    | succ b ih =>
      rw [Nat.add_succ,total,h _ (by omega),Nat.add_zero,ih]
  have a := shifted f n b
  omega

theorem sumZero (n : Nat) : total (fun _ => 0) n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [total,ih]

theorem sumShifts (f : Nat → Nat) (n j : Nat) (shift : Nat → Nat)
    (h : ∀ i, n ≤ i → f i=0) :
    total (fun x => total (fun t => f (x+shift t)) j) n ≤ j*total f n := by
  induction j with
  | zero => simp only [total,Nat.zero_mul,sumZero,Nat.le_refl]
  | succ j ih =>
    simp only [total] at *
    rw [add, Nat.succ_mul]
    exact Nat.add_le_add ih (boundedShift f n (shift j) h)

open Classical in
noncomputable def ind (P : Prop) : Nat := if P then 1 else 0
noncomputable def loss (A : Nat → Prop) (k s x : Nat) := ind (miss A k s x)

theorem propagate (A : Nat → Prop) (k s n j : Nat)
    (fin : ∀ x, n ≤ x → ¬ A x) :
    total (loss A k (j*s)) n ≤ j * total (loss A k s) n := by
  let f := loss A k s
  let u := fun t => t*k*s
  have hf : ∀ x, n ≤ x → f x=0 := by
    intro x hx
    simp [f,loss,ind,miss,fin x hx]
  apply Nat.le_trans _ (sumShifts f n j u hf)
  apply monotone
  intro x _
  by_cases h : miss A k (j*s) x
  · obtain ⟨t,ht,hm⟩ := broken A k s x j h
    have a := atMost (fun t => f (x+u t)) t j ht
    have eq : f (x+u t)=1 := by simp [f,loss,ind,u,hm]
    change f (x+u t) ≤ _ at a
    rw [eq] at a
    simpa [loss,ind,h] using a
  · simp [loss,ind,h]

theorem truncated (a : Nat → Nat) (m b n : Nat)
    (h : ∀ j, m ≤ a j + (j+1)*b) :
    2*n*m ≤ 2*total a n + n*(n+1)*b := by
  induction n with
  | zero => simp
  | succ n ih =>
    have q := h n
    rw [total]
    grind

theorem squareBound (a : Nat → Nat) (m b e : Nat) (pos : 0 < b)
    (h : ∀ j, m ≤ a j + (j+1)*b)
    (subset : total a (m/b) ≤ e) : m*m ≤ (2*e+m)*b := by
  have q := truncated a m b (m/b) h
  have l : 2*(m/b)*m ≤ 2*e+(m/b)*(m/b+1)*b := by omega
  have t := Nat.mul_le_mul_right b l
  have z := Nat.mod_add_div m b
  have w := Nat.mul_le_mul_left (m%b) (Nat.le_of_lt (Nat.mod_lt m pos))
  generalize m%b = r at *
  generalize m/b = d at *
  have a1 := Nat.add_le_add t w
  clear h q l t w subset pos
  have eq : m*m+(2*e+d*(d+1)*b)*b+r*b =
            (2*e+m)*b+(2*d*m*b+r*r) := by
    rw [←z]
    grind only
  omega
end Occupancy
#print axioms Occupancy.chain
#print axioms Occupancy.broken
#print axioms Occupancy.add
#print axioms Occupancy.monotone
#print axioms Occupancy.atMost
#print axioms Occupancy.shifted
#print axioms Occupancy.boundedShift
#print axioms Occupancy.sumShifts
#print axioms Occupancy.propagate
#print axioms Occupancy.truncated
#print axioms Occupancy.squareBound
namespace Occupancy

noncomputable def size (A : Nat → Prop) (n : Nat) := total (fun x => ind (A x)) n
noncomputable def count (A : Nat → Prop) (k n s : Nat) :=
  total (fun x => ind (hit A k s x)) n
noncomputable def edges (A : Nat → Prop) (k n : Nat) :=
  total (fun i => count A k n (i+1)) n

theorem partition (A : Nat → Prop) (k n s : Nat) :
    count A k n s + total (loss A k s) n = size A n := by
  unfold count size
  rw [← add]
  have h : (fun x => ind (hit A k s x) + loss A k s x) = (fun x => ind (A x)) := by
    funext x
    by_cases a : hit A k s x
    · have b : A x := by simpa using a 0 (Nat.zero_le _)
      simp [loss,miss,ind,a,b]
    · by_cases ax : A x <;> simp [loss,miss,ind,ax,a]
  rw [h]

theorem noLong (A : Nat → Prop) (k n s : Nat) (hk : 0 < k)
    (fin : ∀ x, n ≤ x → ¬ A x) (hs : n ≤ s) : count A k n s = 0 := by
  have h : (fun x => ind (hit A k s x)) = fun _ => 0 := by
    funext x
    have h : ¬ hit A k s x := by
      intro a
      have b := a 1 hk
      rw [Nat.one_mul] at b
      exact fin _ (by omega) b
    simp [ind,h]
  rw [count,h,sumZero]

theorem prefixBound (f : Nat → Nat) (n m : Nat) (h : n ≤ m) :
    total f n ≤ total f m := by
  have a := shifted f (m-n) n
  rw [Nat.sub_add_cancel h] at a
  omega

theorem subsample (f : Nat → Nat) (n s : Nat) (hs : 0 < s) :
    total (fun i => f ((i+1)*s-1)) n ≤ total f (n*s) := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    have le : n*s ≤ (n+1)*s-1 := by rw [Nat.succ_mul];omega
    have a := prefixBound f _ _ le
    have h : (n+1)*s-1+1=(n+1)*s := by rw [Nat.succ_mul];omega
    have u : total f ((n+1)*s) = total f ((n+1)*s-1) + f ((n+1)*s-1) := by
      exact (congrArg (total f) h.symm).trans (total.eq_2 _ _)
    rw [total,u]
    exact Nat.add_le_add_right (Nat.le_trans ih a) _

theorem allSteps (A : Nat → Prop) (k n s r : Nat)
    (hk : 0 < k) (hs : 0 < s) (fin : ∀ x, n ≤ x → ¬ A x) :
    total (fun i => count A k n ((i+1)*s)) r ≤ edges A k n := by
  let f := fun i => count A k n (i+1)
  have a := subsample f r s hs
  have eq : (fun i => f ((i+1)*s-1)) = fun i => count A k n ((i+1)*s) := by
    funext i
    have h : 1 ≤ (i+1)*s := by rw [Nat.succ_mul];omega
    simp only [f,Nat.sub_add_cancel h]
  rw [eq] at a
  apply Nat.le_trans a
  have hi : ∀ b, total f (n+b) = total f n := by
    intro b
    induction b with
    | zero => rfl
    | succ b ih =>
      have z : f (n+b) = 0 := noLong A k n _ hk fin (by omega)
      rw [Nat.add_succ,total,z,Nat.add_zero,ih]
  have w := prefixBound f (r*s) (n+r*s) (by omega)
  rw [hi] at w
  exact w

theorem occupancy (A : Nat → Prop) (k n s : Nat)
    (hk : 0 < k) (hs : 0 < s) (fin : ∀ x, n ≤ x → ¬ A x) :
    size A n * size A n ≤ (2 * edges A k n + size A n) * (size A n - count A k n s) := by
  let b := total (loss A k s) n
  have p := partition A k n s
  have eq : size A n - count A k n s = b := by unfold b;omega
  rw [eq]
  have h : ∀ j, size A n ≤ count A k n ((j+1)*s) + (j+1)*b := by
    intro j
    have l := propagate A k s n (j+1) fin
    have t := partition A k n ((j+1)*s)
    unfold b
    omega
  by_cases z : b=0
  · have a := h n
    have empty := noLong A k n ((n+1)*s) hk fin (by
      have : (n+1)*1 ≤ (n+1)*s := Nat.mul_le_mul_left _ hs
      omega)
    simp [empty,z] at a
    simp [a]
  · exact squareBound _ _ _ _ (by omega) h (allSteps A k n s _ hk hs fin)
end Occupancy
#print axioms Occupancy.sumZero
#print axioms Occupancy.partition
#print axioms Occupancy.noLong
#print axioms Occupancy.prefixBound
#print axioms Occupancy.subsample
#print axioms Occupancy.allSteps
#print axioms Occupancy.occupancy
