/-
  SPDX-FileCopyrightText: 2026 Sebastien Rousseau
  SPDX-License-Identifier: MIT OR Apache-2.0

  The golden ratio and balance rules for the shell drawings. With
  t = 1/φ, t² = 1 - t, so every power of t reduces to a + b·t.
-/

namespace BeonuxIconsProofs.Golden

/-- t lies strictly between 618033 and 618034 millionths: t² + t = 1. -/
theorem inverse_phi_bracket :
    618033^2 + 618033 * 1000000 < (1000000 : Nat)^2 ∧
    (1000000 : Nat)^2 < 618034^2 + 618034 * 1000000 := by decide

/-- Coefficients (a, b) with t^n = a + b·t. -/
def power : Nat → Int × Int
  | 0 => (1, 0)
  | n + 1 => let (a, b) := power n; (b, a - b)

/-- t^n in millionths, at one end of the bracket. -/
def scaled (n : Nat) (t : Int) : Int := (power n).1 * 1000000 + (power n).2 * t

/-- `small` is the whole number nearest `large`·t^n, at both ends of the bracket. -/
def goldenStep (n large small : Nat) : Bool :=
  [618033, 618034].all fun t =>
    decide (0 < small ∧ 2 * (large * scaled n t) < (2 * small + 1) * 1000000 ∧
      (2 * small - 1) * 1000000 < 2 * (large * scaled n t))

/-- The 18 unit drawing area steps down through 11, 7 and 4 whole units, and
    each length is the sum of the next two. -/
theorem drawing_area :
    goldenStep 1 18 11 ∧ goldenStep 2 18 7 ∧ goldenStep 3 18 4 ∧
    18 = 11 + 7 ∧ 11 = 7 + 4 := by decide

/-- An app tile is 108 units of the 128 canvas. The drawing's box is its first
    golden step, the margin around the tile its fifth. -/
theorem app_tile :
    goldenStep 1 108 67 ∧ goldenStep 5 108 10 ∧ 108 + 2 * 10 = 128 := by decide

/-- The offset (x, y)/weight, in eighths of a unit, is at most `limit`
    thousandths of a unit from the middle. -/
def within (limit : Int) (weight x y : Int) : Bool :=
  decide (0 < weight ∧ 1000000 * (x^2 + y^2) ≤ (8 * limit * weight)^2)

/-- The limits are the drawing area's fifth and sixth golden steps, taken just inside. -/
theorem limits_are_golden :
    [618033, 618034].all (fun t =>
      decide (1622000 ≤ 18 * scaled 5 t ∧ 18 * scaled 5 t < 1624000 ∧
        1003000 ≤ 18 * scaled 6 t ∧ 18 * scaled 6 t < 1004000)) = true := by decide

/-- The ink's centre is within 1.622 units of the middle, the whole shape's within 1.003. -/
def balanced (n x y area mx my : Int) : Bool := within 1622 n x y && within 1003 area mx my

end BeonuxIconsProofs.Golden
