import Std

namespace BooleanIdentities

theorem and_comm (a b : Bool) : (a && b) = (b && a) := by
  cases a <;> cases b <;> rfl

theorem or_distrib_and (a b c : Bool) :
    (a || (b && c)) = ((a || b) && (a || c)) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem de_morgan (a b : Bool) : (!(a && b)) = (!a || !b) := by
  cases a <;> cases b <;> rfl

theorem xor_as_and_or (a b : Bool) :
    Bool.xor a b = ((a || b) && !(a && b)) := by
  cases a <;> cases b <;> rfl

example : (true && false) = false := by rfl
example : Bool.xor true false = true := by rfl

end BooleanIdentities
