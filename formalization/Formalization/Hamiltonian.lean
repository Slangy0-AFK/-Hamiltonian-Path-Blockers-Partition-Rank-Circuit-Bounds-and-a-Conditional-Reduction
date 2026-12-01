import Std

namespace Hamiltonian

/-- A directed graph with an explicit finite list of vertices. -/
structure Graph (V : Type) where
  vertices : List V
  edge : V → V → Prop

/-- Every consecutive pair in the list is an edge of the graph. -/
def Adjacent {V : Type} (G : Graph V) : List V → Prop
  | [] => True
  | [_] => True
  | a :: b :: rest => G.edge a b ∧ Adjacent G (b :: rest)

/-- A nonempty, simple directed path contained in the graph's vertex list. -/
def IsPath {V : Type} (G : Graph V) (path : List V) : Prop :=
  path ≠ [] ∧ path.Nodup ∧ (∀ v, v ∈ path → v ∈ G.vertices) ∧ Adjacent G path

/-- A path is Hamiltonian when it visits every listed vertex. -/
def IsHamiltonianPath {V : Type} (G : Graph V) (path : List V) : Prop :=
  IsPath G path ∧ ∀ v, v ∈ G.vertices → v ∈ path

/-- The Hamiltonian-path decision predicate for a graph. -/
def HAMPATH {V : Type} (G : Graph V) : Prop :=
  ∃ path, IsHamiltonianPath G path

/-- Delete exactly the directed edge from `u` to `v`. -/
def deleteEdge {V : Type} (G : Graph V) (u v : V) : Graph V where
  vertices := G.vertices
  edge := fun x y => G.edge x y ∧ ¬ (x = u ∧ y = v)

/-- An existing edge is critical if deleting it destroys all Hamiltonian paths. -/
def CriticalEdge {V : Type} (G : Graph V) (u v : V) : Prop :=
  G.edge u v ∧ HAMPATH G ∧ ¬ HAMPATH (deleteEdge G u v)

theorem adjacent_mono {V : Type} {G H : Graph V}
    (h : ∀ a b, H.edge a b → G.edge a b) :
    ∀ path, Adjacent H path → Adjacent G path := by
  intro path
  induction path with
  | nil => intro _; trivial
  | cons a rest ih =>
    cases rest with
    | nil => intro _; trivial
    | cons b tail =>
      intro adjacent
      exact ⟨h a b adjacent.1, ih adjacent.2⟩

theorem hampath_deleteEdge_implies {V : Type} (G : Graph V) (u v : V) :
    HAMPATH (deleteEdge G u v) → HAMPATH G := by
  rintro ⟨path, ⟨⟨nonempty, nodup, contained, adjacent⟩, covers⟩⟩
  refine ⟨path, ⟨⟨nonempty, nodup, contained, ?_⟩, covers⟩⟩
  exact adjacent_mono (G := G) (H := deleteEdge G u v)
    (fun _ _ edge => edge.1) path adjacent

theorem criticalEdge_has_hampath {V : Type} {G : Graph V} {u v : V}
    (h : CriticalEdge G u v) : HAMPATH G :=
  h.2.1

theorem criticalEdge_not_after_deletion {V : Type} {G : Graph V} {u v : V}
    (h : CriticalEdge G u v) : ¬ HAMPATH (deleteEdge G u v) :=
  h.2.2

/-- A directed graph whose unique Hamiltonian path is `false, true`. -/
def twoVertices : Graph Bool where
  vertices := [false, true]
  edge := fun u v => u = false ∧ v = true

theorem twoVertices_hampath : HAMPATH twoVertices := by
  refine ⟨[false, true], ⟨⟨by decide, by decide, ?_, ?_⟩, ?_⟩⟩
  · intro _ member
    exact member
  · exact ⟨⟨rfl, rfl⟩, trivial⟩
  · intro _ member
    exact member

theorem twoVertices_critical : CriticalEdge twoVertices false true := by
  refine ⟨⟨rfl, rfl⟩, twoVertices_hampath, ?_⟩
  rintro ⟨path, ⟨⟨nonempty, _, _, adjacent⟩, covers⟩⟩
  cases path with
  | nil => exact nonempty rfl
  | cons a rest =>
    cases rest with
    | nil =>
      have hasFalse := covers false (List.Mem.head [true])
      have hasTrue := covers true (List.Mem.tail false (List.Mem.head []))
      cases a with
      | false =>
        cases hasTrue with
        | tail _ impossible => cases impossible
      | true =>
        cases hasFalse with
        | tail _ impossible => cases impossible
    | cons b tail =>
      change ((a = false ∧ b = true) ∧ ¬ (a = false ∧ b = true)) ∧ _ at adjacent
      exact adjacent.1.2 adjacent.1.1

end Hamiltonian
