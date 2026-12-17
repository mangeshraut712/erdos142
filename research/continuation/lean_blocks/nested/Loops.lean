import SignedCredit
namespace Signed.Step
open NestedCheck
set_option maxHeartbeats 1600000

def runLoop {α : Type} (l u : ℕ) (z : α) (g : ℕ → α → α) : α :=
  Id.run (forIn [l:u] z fun i s => pure (.yield (g i s)))

theorem foldEq {α : Type} (l u : ℕ) (z : α) (g : ℕ → α → α) :
    runLoop l u z g = (List.range' l (u-l)).foldl (fun s i => g i s) z := by
  unfold runLoop
  rw [Std.Legacy.Range.forIn_eq_forIn_range',List.forIn_pure_yield_eq_foldl]
  simp [Std.Legacy.Range.size]

theorem runSucc {α : Type} (l u : ℕ) (h : l ≤ u) (z : α) (g : ℕ → α → α) :
    runLoop l (u+1) z g = g u (runLoop l u z g) := by
  rw [foldEq,foldEq,show u+1-l=u-l+1 by omega,List.range'_1_concat,
    List.foldl_append,Nat.add_sub_of_le h]
  rfl

def tabulate {α : Type} (n : ℕ) (f : ℕ → α) :=
  runLoop 0 n (#[] : Array α) (fun i a => a.push (f i))

theorem tabSpec {α : Type} (n : ℕ) (f : ℕ → α) :
    (tabulate n f).size = n ∧ ∀ i < n, (tabulate n f)[i]? = some (f i) := by
  induction n with
  | zero => simp [tabulate,foldEq]
  | succ n ih =>
    have e : tabulate (n+1) f = (tabulate n f).push (f n) :=
      runSucc 0 n (Nat.zero_le _) (#[] : Array α) (fun i a => a.push (f i))
    rw [e]
    refine ⟨by rw [Array.size_push,ih.1],?_⟩
    intro i hi
    rw [Array.getElem?_push,ih.1]
    split
    · next h => rw [h]
    · exact ih.2 i (by omega)

def running (f : ℕ → ℕ) (n : ℕ) :=
  runLoop 0 n ((#[0],0) : Array ℕ × ℕ)
    (fun i a => (a.1.push (a.2+f i),a.2+f i))

theorem runningSpec (f : ℕ → ℕ) (n : ℕ) :
    (running f n).1.size = n+1 ∧ (running f n).2 = ∑ j ∈ Finset.range n, f j ∧
    ∀ i ≤ n, (running f n).1[i]? = some (∑ j ∈ Finset.range i, f j) := by
  induction n with
  | zero => simp [running,foldEq]
  | succ n ih =>
    have e : running f (n+1) =
        ((running f n).1.push ((running f n).2+f n),(running f n).2+f n) := by
      unfold running
      rw [runSucc 0 n (Nat.zero_le _)]
    rw [e]
    dsimp only
    rw [Array.size_push,ih.1,ih.2.1,Finset.sum_range_succ]
    refine ⟨rfl,rfl,?_⟩
    intro i hi
    rw [Array.getElem?_push,ih.1]
    split
    · next h => rw [h,Finset.sum_range_succ]
    · exact ih.2.2 i (by omega)

theorem primitiveSpec (f : ℕ → ℕ) (n i : ℕ) (hi : i ≤ n) :
    (primitive f n)[i]? = some (∑ j ∈ Finset.range i, f j) :=
  (runningSpec f n).2.2 i hi

theorem sumLoop (l u : ℕ) (f : ℕ → ℕ) :
    runLoop l u 0 (fun j s => s + f j) = ∑ j ∈ Finset.Ico l u, f j := by
  induction u with
  | zero => simp [foldEq]
  | succ u ih =>
    by_cases h : l ≤ u
    · rw [runSucc l u h,ih,Finset.sum_Ico_succ_top h]
    · simp [foldEq,Finset.Ico_eq_empty_of_le (by omega : u+1 ≤ l),
        Nat.sub_eq_zero_of_le (by omega : u+1 ≤ l)]

#print axioms primitiveSpec
#print axioms sumLoop
end Signed.Step
