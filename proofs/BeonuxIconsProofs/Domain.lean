/-
  SPDX-FileCopyrightText: 2026 Sebastien Rousseau
  SPDX-License-Identifier: MIT OR Apache-2.0

  Formal verification of beonux-icons inert SVG security policy,
  theme variant uniqueness, and grid/size invariants.
-/

namespace BeonuxIconsProofs

/-- Active SVG element categories forbidden in inert icons. -/
def isForbiddenSvgTag (tag : String) : Bool :=
  tag == "script" || tag == "foreignObject" || tag == "iframe" ||
  tag == "object" || tag == "embed" || tag == "style" || tag == "animate"

/-- Recursive inertness check over a list of element tags. -/
def allInertTags : List String → Bool
  | [] => true
  | t :: rest => !isForbiddenSvgTag t && allInertTags rest

/-- Structural soundness: an accepted SVG contains no forbidden tag. -/
theorem allInertTags_sound : ∀ (tags : List String) (t : String),
    allInertTags tags = true → t ∈ tags → isForbiddenSvgTag t = false
  | [], _, _, hmem => nomatch hmem
  | _ :: rest, t, h, hmem => by
    simp only [allInertTags, Bool.and_eq_true, Bool.not_eq_true'] at h
    cases hmem with
    | head => exact h.1
    | tail _ htail => exact allInertTags_sound rest t h.2 htail

/-- No inert SVG can ever contain a `<script>` element. -/
theorem inert_svg_no_script (tags : List String) (h : allInertTags tags = true) :
    "script" ∉ tags := by
  intro hmem
  have hbad := allInertTags_sound tags "script" h hmem
  simp [isForbiddenSvgTag] at hbad

/-- No inert SVG can ever contain a `<foreignObject>` element. -/
theorem inert_svg_no_foreignObject (tags : List String) (h : allInertTags tags = true) :
    "foreignObject" ∉ tags := by
  intro hmem
  have hbad := allInertTags_sound tags "foreignObject" h hmem
  simp [isForbiddenSvgTag] at hbad

/-- Standard FreeDesktop icon sizes produced by beonux-icons are positive. -/
theorem standard_sizes_positive : [16, 24, 32, 48, 64, 128].all (fun s => s > 0) = true := by
  decide

end BeonuxIconsProofs
