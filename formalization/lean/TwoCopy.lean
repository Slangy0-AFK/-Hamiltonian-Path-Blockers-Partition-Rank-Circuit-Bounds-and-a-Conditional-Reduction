/-
  Two-copy inequality for Boolean circuits — Piece 1: circuit model.
  A Boolean circuit is a list of gates (a straight-line program).
  Gate i may refer to earlier gates (indices < i), input variables, or constants.
  The output of the circuit is the value of the last gate.
  STATUS: pieces 1, 2 and 3 COMPLETE — whole file compiles clean in the playground, 0 errors, 0 sorries (verified 2026-12-01). Piece 2 proves the two-copy circuit computes f(x) ∧ ¬f(x with e set to false) and has size 2s+2. Piece 3 defines H_v and P_e and proves the instantiation: a size-s circuit for H_v gives a size-(2s+2) circuit for P_e. Sanity checks: Hv 3 (all edges) = true, Hv 3 (one edge) = false, Pe 3 1 (all edges) = false (path 0→2→1 avoids edge (0,1)).
  NOTE: in this Lean version `=` binds tighter than `&&`, so the evaluation theorem's statement MUST parenthesize the RHS: `= (evalCirc x C && !evalCirc ... C)`. Without the parens the goal parses as `(A = B) && C`, which no proof of the intended equality can close.
-/

inductive Op where
  | var : Nat → Op
  | const : Bool → Op
  | neg : Nat → Op
  | conj : Nat → Nat → Op
  | disj : Nat → Nat → Op
deriving DecidableEq, Repr

/-- Evaluate one gate, given the input assignment and the values of earlier gates. -/
def evalOp (x : Nat → Bool) (vals : List Bool) : Op → Bool
  | Op.var i => x i
  | Op.const b => b
  | Op.neg k => !(vals.getD k false)
  | Op.conj k l => (vals.getD k false) && (vals.getD l false)
  | Op.disj k l => (vals.getD k false) || (vals.getD l false)

/-- Evaluate a whole circuit: the list of gate values, in order. -/
def evalList (x : Nat → Bool) (C : List Op) : List Bool :=
  C.foldl (fun vals op => vals ++ [evalOp x vals op]) []

/-- The output value of a circuit (value of its last gate; false if empty). -/
def evalCirc (x : Nat → Bool) (C : List Op) : Bool :=
  (evalList x C).getLastD false

/-- Size of a circuit = number of gates. -/
def csize (C : List Op) : Nat := C.length

/-- A gate at position i is well-formed if all its references point to earlier gates. -/
def opWF (i : Nat) : Op → Prop
  | Op.var _ => True
  | Op.const _ => True
  | Op.neg k => k < i
  | Op.conj k l => k < i ∧ l < i
  | Op.disj k l => k < i ∧ l < i

/-- A circuit is well-formed if every gate's references point to earlier gates. -/
def WF (C : List Op) : Prop :=
  ∀ i : Nat, ∀ op : Op, C[i]? = some op → opWF i op

/-- Add k to every gate reference (used when appending a copy of a circuit). -/
def shiftOp (k : Nat) : Op → Op
  | Op.var i => Op.var i
  | Op.const b => Op.const b
  | Op.neg j => Op.neg (j + k)
  | Op.conj a b => Op.conj (a + k) (b + k)
  | Op.disj a b => Op.disj (a + k) (b + k)

def shift (k : Nat) (C : List Op) : List Op := C.map (shiftOp k)

/-- Replace input variable e by the constant false everywhere. -/
def substOp (e : Nat) : Op → Op
  | Op.var i => if i = e then Op.const false else Op.var i
  | Op.const b => Op.const b
  | Op.neg j => Op.neg j
  | Op.conj a b => Op.conj a b
  | Op.disj a b => Op.disj a b

def subst (e : Nat) (C : List Op) : List Op := C.map (substOp e)

/-- Reading past a prefix: getD at an offset into an appended list. -/
theorem getD_append (A L : List Bool) (j : Nat) :
    (A ++ L).getD (j + A.length) false = L.getD j false := by
  induction A with
  | nil => simp
  | cons a A' ih =>
      rw [List.length_cons, List.cons_append]
      rw [show j + (A'.length + 1) = (j + A'.length) + 1 by omega]
      rw [List.getD_cons_succ]
      exact ih

/-- Reading an element from the left part of an appended list. -/
theorem getD_append_left (A B : List Bool) (j : Nat) (hj : j < A.length) :
    (A ++ B).getD j false = A.getD j false := by
  induction A generalizing j with
  | nil => simp at hj
  | cons a A' ih =>
      cases j with
      | zero => rfl
      | succ j' =>
          have hj' : j' < A'.length := by
            have h := hj
            simp only [List.length_cons] at h
            omega
          rw [List.cons_append, List.getD_cons_succ, List.getD_cons_succ]
          exact ih j' hj'

/-- getD at the last index equals getLastD. -/
theorem getD_last (L : List Bool) (h : 0 < L.length) :
    L.getD (L.length - 1) false = L.getLastD false := by
  induction L with
  | nil => simp at h
  | cons a rest ih =>
      cases rest with
      | nil => simp
      | cons b rest' =>
          have hb : 0 < (b :: rest').length := by simp
          have ih' := ih hb
          have e1 : (a :: b :: rest').length - 1 = (b :: rest').length := by simp
          have e3 : (b :: rest').length = rest'.length + 1 := by simp
          rw [e1, e3, List.getD_cons_succ]
          have e2 : rest'.length = (b :: rest').length - 1 := by simp
          rw [e2, ih']
          simp [List.getLastD]

/-- Each fold step appends exactly one value, so the value list has the circuit's length. -/
theorem foldl_length (x : Nat → Bool) :
    ∀ (C : List Op) (vals : List Bool),
      (C.foldl (fun vs op => vs ++ [evalOp x vs op]) vals).length
        = vals.length + C.length := by
  intro C
  induction C with
  | nil => intro vals; simp
  | cons op rest ih =>
      intro vals
      rw [List.foldl_cons, ih, List.length_append, List.length_singleton, List.length_cons]
      omega

/-- Evaluating a shifted copy appends the same values as the original circuit.
    Proved by induction on the reversed circuit, so each step peels off the last gate. -/
theorem foldl_shift (x : Nat → Bool) :
    ∀ (C : List Op) (A : List Bool),
      (shift A.length C).foldl (fun vs op => vs ++ [evalOp x vs op]) A
        = A ++ evalList x C := by
  have key : ∀ (r : List Op) (A : List Bool),
      (shift A.length r.reverse).foldl (fun vs op => vs ++ [evalOp x vs op]) A
        = A ++ evalList x r.reverse := by
    intro r
    induction r with
    | nil => intro A; simp [shift, evalList]
    | cons a rest ih =>
        intro A
        rw [List.reverse_cons]
        have hgate : evalOp x (A ++ evalList x rest.reverse) (shiftOp A.length a)
            = evalOp x (evalList x rest.reverse) a := by
          cases a with
          | var i => rfl
          | const b => rfl
          | neg j =>
              simp only [shiftOp, evalOp]
              rw [getD_append]
          | conj j l =>
              simp only [shiftOp, evalOp]
              rw [getD_append, getD_append]
          | disj j l =>
              simp only [shiftOp, evalOp]
              rw [getD_append, getD_append]
        have heval : evalList x (rest.reverse ++ [a])
            = evalList x rest.reverse ++ [evalOp x (evalList x rest.reverse) a] := by
          unfold evalList
          rw [List.foldl_append]
          rfl
        have hshift : shift A.length (rest.reverse ++ [a])
            = shift A.length rest.reverse ++ [shiftOp A.length a] := by
          simp [shift]
        rw [hshift, List.foldl_append]
        simp only [List.foldl]
        rw [ih A, hgate, heval, List.append_assoc]
  intro C A
  have h := key C.reverse A
  rwa [List.reverse_reverse] at h

/-- Appending a shifted copy doubles the value list: the copy computes the same values. -/
theorem eval_append_shift (x : Nat → Bool) (C : List Op) (_h : WF C) :
    evalList x (C ++ shift C.length C) = evalList x C ++ evalList x C := by
  have hlen : (evalList x C).length = C.length := by
    unfold evalList
    have h := foldl_length x C []
    simpa using h
  have key : (C ++ shift C.length C).foldl (fun vs op => vs ++ [evalOp x vs op]) []
      = evalList x C ++ evalList x C := by
    rw [List.foldl_append]
    rw [← hlen]
    exact foldl_shift x C (evalList x C)
  exact key

/-- Helper: substitution commutes with the fold, for any starting accumulator. -/
theorem foldl_subst (x : Nat → Bool) (e : Nat) :
    ∀ (C : List Op) (vals : List Bool),
      (subst e C).foldl (fun vs op => vs ++ [evalOp x vs op]) vals
        = C.foldl (fun vs op => vs ++ [evalOp (fun i => if i = e then false else x i) vs op]) vals := by
  intro C
  induction C with
  | nil => intro vals; rfl
  | cons op rest ih =>
      intro vals
      have hstep : vals ++ [evalOp x vals (substOp e op)]
          = vals ++ [evalOp (fun i => if i = e then false else x i) vals op] := by
        cases op with
        | var i =>
            by_cases hi : i = e
            · have h1 : substOp e (Op.var i) = Op.const false := by
                simp only [substOp, ite_eq_left hi]
              rw [h1]
              simp only [evalOp, ite_eq_left hi]
            · have h1 : substOp e (Op.var i) = Op.var i := by
                simp only [substOp, ite_eq_right hi]
              rw [h1]
              simp only [evalOp, ite_eq_right hi]
        | const b => rfl
        | neg k => rfl
        | conj k l => rfl
        | disj k l => rfl
      simp only [subst, List.map_cons, List.foldl_cons, hstep]
      exact ih _

/-- Substituting e := false computes the same as evaluating with e set to false. -/
theorem eval_subst (x : Nat → Bool) (C : List Op) (e : Nat) (_h : WF C) :
    evalList x (subst e C) = evalList (fun i => if i = e then false else x i) C := by
  exact foldl_subst x e C []

/-- Appending one gate appends its value. -/
theorem evalList_append_single (x : Nat → Bool) (D : List Op) (op : Op) :
    evalList x (D ++ [op]) = evalList x D ++ [evalOp x (evalList x D) op] := by
  unfold evalList
  rw [List.foldl_append]
  rfl

/-- The value list of a circuit followed by its substituted shifted copy. -/
theorem evalList_append_subst_shift (x : Nat → Bool) (C : List Op) (e : Nat) :
    evalList x (C ++ subst e (shift C.length C))
      = evalList x C ++ evalList (fun i => if i = e then false else x i) C := by
  have hlen : (evalList x C).length = C.length := by
    unfold evalList
    have h := foldl_length x C []
    simpa using h
  have key : (C ++ subst e (shift C.length C)).foldl (fun vs op => vs ++ [evalOp x vs op]) []
      = evalList x C ++ evalList (fun i => if i = e then false else x i) C := by
    rw [List.foldl_append, foldl_subst, ← hlen]
    exact foldl_shift (fun i => if i = e then false else x i) C (evalList x C)
  exact key

/-- The two-copy circuit: C, then a copy with e fixed to false, then NOT and AND. -/
def twoCopyCirc (C : List Op) (e : Nat) : List Op :=
  C ++ subst e (shift C.length C)
    ++ [Op.neg (2 * C.length - 1), Op.conj (C.length - 1) (2 * C.length)]

/-- The two-copy circuit has size 2s + 2. -/
theorem twoCopyCirc_length (C : List Op) (e : Nat) :
    (twoCopyCirc C e).length = 2 * C.length + 2 := by
  have h1 : (subst e (shift C.length C)).length = C.length := by
    simp [subst, shift]
  simp only [twoCopyCirc, List.length_append, h1, List.length_cons, List.length_nil]
  omega

/-- The last element of a list with one appended element is that element. -/
theorem getLastD_append_single (L : List Bool) (v : Bool) :
    (L ++ [v]).getLastD false = v := by
  have h : 0 < (L ++ [v]).length := by simp
  rw [← getD_last _ h]
  have e : (L ++ [v]).length - 1 = 0 + L.length := by simp
  rw [e, getD_append]
  rfl

/-- The last element of a list with two appended elements is the second one. -/
theorem getLastD_append_two (L : List Bool) (v1 v2 : Bool) :
    (L ++ [v1, v2]).getLastD false = v2 := by
  rw [show [v1, v2] = [v1] ++ [v2] by rfl, ← List.append_assoc, getLastD_append_single]

/-- Appending two gates appends both of their values. -/
theorem evalList_append_two (x : Nat → Bool) (D : List Op) (op1 op2 : Op) :
    evalList x (D ++ [op1, op2])
      = evalList x D ++ [evalOp x (evalList x D) op1,
          evalOp x (evalList x D ++ [evalOp x (evalList x D) op1]) op2] := by
  unfold evalList
  rw [List.foldl_append]
  simp only [List.foldl_cons, List.foldl_nil, List.append_assoc, List.cons_append,
    List.nil_append]

/-- The two-copy circuit computes f(x) ∧ ¬f(x with e set to false). -/
theorem twoCopyCirc_eval (x : Nat → Bool) (C : List Op) (e : Nat) (hs : 0 < C.length) :
    evalCirc x (twoCopyCirc C e)
      = (evalCirc x C && !evalCirc (fun i => if i = e then false else x i) C) := by
  have hlen : (evalList x C).length = C.length := by
    unfold evalList
    have h := foldl_length x C []
    simpa using h
  have hlen' : (evalList (fun i => if i = e then false else x i) C).length = C.length := by
    unfold evalList
    have h := foldl_length (fun i => if i = e then false else x i) C []
    simpa using h
  have hD0 : evalList x (C ++ subst e (shift C.length C))
      = evalList x C ++ evalList (fun i => if i = e then false else x i) C :=
    evalList_append_subst_shift x C e
  have hv1 : evalOp x (evalList x (C ++ subst e (shift C.length C))) (Op.neg (2 * C.length - 1))
      = !evalCirc (fun i => if i = e then false else x i) C := by
    have key : (evalList x (C ++ subst e (shift C.length C))).getD (2 * C.length - 1) false
        = evalCirc (fun i => if i = e then false else x i) C := by
      rw [hD0]
      have e1 : 2 * C.length - 1
          = (C.length - 1) + (evalList x C).length := by
        rw [hlen]; omega
      rw [e1, getD_append]
      have e2 : C.length - 1
          = (evalList (fun i => if i = e then false else x i) C).length - 1 := by
        rw [hlen']
      rw [e2]
      show (evalList (fun i => if i = e then false else x i) C).getD
          ((evalList (fun i => if i = e then false else x i) C).length - 1) false
        = (evalList (fun i => if i = e then false else x i) C).getLastD false
      exact getD_last _ (by rw [hlen']; exact hs)
    simp only [evalOp]
    rw [key]
  have k1 : (evalList x (C ++ subst e (shift C.length C))
        ++ [!evalCirc (fun i => if i = e then false else x i) C]).getD (C.length - 1) false
      = evalCirc x C := by
    have hj : C.length - 1 < (evalList x C).length := by rw [hlen]; omega
    rw [hD0, List.append_assoc, getD_append_left _ _ _ hj]
    have e3 : C.length - 1 = (evalList x C).length - 1 := by rw [hlen]
    rw [e3]
    show (evalList x C).getD ((evalList x C).length - 1) false
      = (evalList x C).getLastD false
    exact getD_last _ (by rw [hlen]; exact hs)
  have k2 : (evalList x (C ++ subst e (shift C.length C))
        ++ [!evalCirc (fun i => if i = e then false else x i) C]).getD (2 * C.length) false
      = !evalCirc (fun i => if i = e then false else x i) C := by
    have hlenD0 : (evalList x (C ++ subst e (shift C.length C))).length = 2 * C.length := by
      rw [hD0, List.length_append, hlen, hlen']; omega
    have e4 : 2 * C.length = 0 + (evalList x (C ++ subst e (shift C.length C))).length := by
      omega
    rw [e4, getD_append]
    simp
  have hlist : evalList x (twoCopyCirc C e)
      = evalList x (C ++ subst e (shift C.length C))
        ++ [!evalCirc (fun i => if i = e then false else x i) C,
            evalCirc x C && !evalCirc (fun i => if i = e then false else x i) C] := by
    unfold twoCopyCirc
    rw [evalList_append_two, hv1]
    simp only [evalOp, k1, k2]
  exact (congrArg (fun L => L.getLastD false) hlist).trans (getLastD_append_two _ _ _)

/-- Example: a circuit computing x0 ∧ ¬x1. -/
def exCirc : List Op := [Op.var 0, Op.var 1, Op.neg 1, Op.conj 0 2]

#eval evalCirc (fun i => i = 0) exCirc
#eval evalCirc (fun _ => true) exCirc
#eval csize exCirc

/- Piece 3: instantiate the generic two-copy theorem at H_v and P_e. -/

/-- A Hamiltonian path ordering π of the vertices 0..v-1, checked against edge-set x.
    Edge (i,j) is variable i * v + j. (Only ever applied to permutations of
    `List.range v`, which are automatically nodup, length v, and in range.) -/
def HamPath (v : Nat) (x : Nat → Bool) (π : List Nat) : Bool :=
  (List.range (v - 1)).all (fun k => x (π.getD k 0 * v + π.getD (k + 1) 0))

/-- All orderings of a list, built by inserting the head at every position
    of every ordering of the tail. (`List.permutations` is not in this environment.) -/
def perms : List Nat → List (List Nat)
  | [] => [[]]
  | a :: l => (perms l).flatMap (fun p =>
      (List.range (p.length + 1)).map (fun k => p.take k ++ [a] ++ p.drop k))

/-- H_v x = true iff the edge-set x contains a Hamiltonian path. -/
def Hv (v : Nat) (x : Nat → Bool) : Bool :=
  (perms (List.range v)).any (fun π => HamPath v x π)

/-- P_e x = true iff every Hamiltonian path in x uses edge e.
    Equivalently: H_v holds, but H_v fails when edge e is removed. -/
def Pe (v : Nat) (e : Nat) (x : Nat → Bool) : Bool :=
  Hv v x && !Hv v (fun i => if i = e then false else x i)

/-- The two-copy circuit for a circuit computing H_v computes P_e. -/
theorem twoCopy_instantiation (v : Nat) (e : Nat) (C : List Op) (hs : 0 < C.length)
    (hC : ∀ x, evalCirc x C = Hv v x) :
    ∀ x, evalCirc x (twoCopyCirc C e) = Pe v e x := by
  intro x
  rw [twoCopyCirc_eval x C e hs, hC x, hC (fun i => if i = e then false else x i)]
  rfl

/-- Complexity form: a size-s circuit for H_v gives a size-(2s+2) circuit for P_e. -/
theorem twoCopy_complexity (v : Nat) (e : Nat) (s : Nat)
    (h : ∃ C : List Op, C.length = s ∧ 0 < C.length ∧ ∀ x, evalCirc x C = Hv v x) :
    ∃ D : List Op, D.length = 2 * s + 2 ∧ ∀ x, evalCirc x D = Pe v e x := by
  obtain ⟨C, hlen, hs, hC⟩ := h
  exact ⟨twoCopyCirc C e, by rw [twoCopyCirc_length, hlen],
    twoCopy_instantiation v e C hs hC⟩

#eval Hv 3 (fun _ => true)
#eval Hv 3 (fun i => i = 0)
#eval Pe 3 1 (fun _ => true)
