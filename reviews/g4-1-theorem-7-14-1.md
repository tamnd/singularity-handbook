---
title: "Referee reading of Theorem 7.14.1 (Target T3)"
item: G4.1-1
target: G4.1
theorem: "Volume 9, Theorem 7.14.1 (Target T3 and the step by a p-th root)"
handbook_path: content/09-open/07-the-proof-of-target-t3/14-the-proof-of-target-t3.md
handbook_commit: 05ed9ce8
lean_statements:
  - Singularity.LocalUniformizationWildCorankOne
  - Singularity.PropertyMWildCorankOne
  - Singularity.StepByPthRootProblem
lean_proofs:
  - Singularity.T3Main.localUniformizationWildCorankOne_holds
  - Singularity.T3Main.propertyMWildCorankOne_holds
  - Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds
  - Singularity.T3StepCriterion.stepByPthRootStatement_iff
lean_commit: e0d589bd8d3373ef7a605e9c9f1be65e5fa67690
reviewers: ["referee agent of the project (Claude)"]
kind: referee reading inside the project, not an outside expert reading
date: 2026-12-06
verdict: sign-off with minor fixes
issue: 1255
---

# Referee reading of Theorem 7.14.1 (Target T3)

## Scope

Theorem 7.14.1 has two parts. Let $k$ be algebraically closed of characteristic $p > 0$, and let $m \ge 1$. Part 1: if $(F, \nu)$ is in the Setting of Definition 7.1.1 with the rational rank $m$ and $s < m$, then HR($F$) and M($F$) hold, and $\nu$ has local uniformization on $F$. Part 2: (UP$_m$) holds.

The reading covers the proof of Theorem 7.14.1, Steps 0 to 4 of part 1 and the two proofs of part 2, and the results that these steps cite directly. It also covers, line by line, the links that the section names as the places where a referee should start: Section 7.13, Theorem 7.4.47, Corollary 7.4.48, Proposition 7.4.30, Theorem 7.12.17 and Lemma 7.12.14. It also covers the Lean statements of Target T3 and of (UP) in tamnd/singularity-lean.

This is a referee reading by an agent inside the project. It is not the outside expert reading that CONTRIBUTING.md asks for before `status: reviewed`. So this record does not change `reviewed_by` or the status of Theorem 7.14.1.

## What was checked

For each citation, the reader checked that the cited result exists with that number, that its hypotheses hold at that point, and that its conclusion is what the step uses.

1. Step 0: Lemma 7.2.1, part 1, with its proof. $\Gamma_F$ is not finitely generated when $s < m$. Correct. Corollary 7.5.23, part 1, is the same statement.
2. Step 1: Theorem 7.3.12 gives HR($F$) when $d \le m$. Correct.
3. Step 2: Proposition 7.4.23, part 2, gives an admissible family $x$ with $t$. The paragraph before Lemma 7.4.21 gives that $F | k(x)$ is separable. Corollary 7.4.48 then gives $n_0$ and $Y \in F_{n_0}$ with HR($E_{n_0}$) for $(x, Y^{p^{n_0}})$, and $Y^{p^{n_0}} \in E_{n_0}$. Correct. Proposition 7.4.22, part 2, is not used, and the proof does not claim it.
4. Corollary 7.4.48 and Theorem 7.4.47, both parts. Steps A and C of Theorem 7.4.47, part 2, use Krasner's lemma (Section 3.45, fact (c)) correctly: $\kappa_H(\beta)$ only decreases as $H$ grows, and the inequality is strict against all conjugates. Step B gives the residue field $k$ for $\hat P$ by the $p$-basis argument and Lemma 7.4.16 with $l = P$. The distance bound of Step D holds. Correct.
5. Section 7.13: Proposition 7.13.5, Lemmas 7.13.33 and 7.13.34, and Theorems 7.13.29, 7.13.35 and 7.13.36. Step 4 of Theorem 7.13.35 meets each hypothesis of Theorem 7.4.41, part 1 (perfect $\kappa = k$ with an algebraically closed residue field, $K$ of type 4 in the sense of Definition 7.4.35, $k$ algebraically closed in $K$, $M$ a Kummer field). The degree $[M_l : M] = n$ comes from Lemma 7.4.39, part 1. The hypotheses of Theorem 7.13.36 match their use in Theorem 7.4.47: $\hat P$ is a base, its residue field $k$ is algebraically closed, and $\mathbb{M}$ is of type 4 by the text after Definition 7.4.45. Correct.
6. Step 3, items 1 to 7: Lemma 7.4.12, part 1 ($E_j$ in the Setting with $d = m + 1$), Lemma 7.4.21, part 2 ($E_{j-1} = E_j(w)$), the argument that $\Gamma_{E_j}$ is not finitely generated, fact (F4) of Section 7.2 and Lemma 3.45.5, part 2, Proposition 7.4.30, part 1 (read with its full proof), and Proposition 7.12.26 with $\mathbb{F} = \hat E_j$ and $s = g$. Correct.
7. Proposition 7.12.26 and its inputs: Proposition 7.12.24, Lemma 7.12.25, Theorem 7.12.7, part 1, which is Theorem 7.12.17, and Lemma 7.12.14. Each $H_{j-1}$ is a rational field of rational rank $m$ in the analytic regime with a value group that is not finitely generated, $H_{j-1}^p \subseteq H_j$ with index $p$, and $\Gamma_{\mathbb{F}} = p\Gamma_{\mathbb{G}}$. In Theorem 7.12.17, the hypotheses of Theorem 6.7.4 hold ($K$ in the Setting, $R$ a good ring, $[K : E_0] = p$, $D'' \ne 0$ kills $E_0$, $J_R(D'') = R$), and Theorem 7.4.9, part 1, applies to $E_0$ with $d = m + 1$. The first claim of Lemma 7.12.14 holds for each nonzero derivation. Correct, given the results of H1, H2, H3 and H5 that the reader did not read again (see below).
8. Step 4: Theorem 7.5.36, from statement 3 to statement 1, with its proof, through Corollary 7.5.23, Theorem 7.5.30 for the base field $k(x, t)$, Proposition 7.5.22 from part 1 to part 2 (which needs only Lemma 7.5.21, part 1), and Lemma 7.5.5. Lemma 7.5.3 gives local uniformization. Correct.
9. Part 2, first proof: Proposition 7.12.26 when $\Gamma_{\mathbb{F}}$ is not finitely generated, and Proposition 7.12.27 when it is. The finitely generated case has its first proof in Lean only (tamnd/singularity-lean#834) and its second proof on paper under H3 and H6. This is stated after the proof. Correct as stated.
10. Part 2, second proof: Corollary 7.1.5 from T3($m$), with Theorem 5.1.1 for the tame fields, Lemma 3.50.6, Proposition 3.50.5 and Theorem 7.1.3, part 4. Correct. This proof depends on Theorem 5.1.1 (see the record `reviews/g4-1-theorem-5-1-1.md`).
11. The status and literature text of Sections 7.4, 7.12, 7.13 and 7.14 was compared with the present proof (gaps 3 to 8).

No step of the proof is false, and no citation points to a result that does not give what the step uses.

### Lean faithfulness (checklist after note 10 of the program)

1. Declaration names: `Singularity.LocalUniformizationWildCorankOne p r` and `Singularity.PropertyMWildCorankOne p r` in `Singularity/Valuation/TameCorankOne.lean`, proved by `Singularity.T3Main.localUniformizationWildCorankOne_holds` and `Singularity.T3Main.propertyMWildCorankOne_holds` in `Singularity/Valuation/T3Main.lean` (tamnd/singularity-lean#1065). Part 2 is `Singularity.StepByPthRootProblem p m` in `Singularity/Valuation/StepByPthRoot.lean`, proved by `Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds` (tamnd/singularity-lean#1035). The files are the same at `e4552464` (#1259) as at the commit above.
2. Field, base and valuation: the same hypotheses as Target T2 (algebraically closed `k` with `CharP k p`, a function field `K` with `Algebra.trdeg k K = r + 1`, `ringKrullDim V = 1`, a surjective residue map, `rationalRank V = r`). This matches the Setting of Definition 7.1.1 with rational rank $m = r$.
3. Wild condition: `¬ ∃ g : Fin r → Additive V.ValueGroupˣ, IsIndependentModP p g`, that is $\dim_{\mathbb{F}_p}G/pG < r$, which is $s < m$. Faithful.
4. Conclusions of part 1: `HasLocalUniformization k V` and `HasPropertyM k V`. Faithful for M($F$) and local uniformization. The Lean form has no conclusion HR($F$). This is weaker than the handbook statement, but HR($F$) is an intermediate step, and Target T3 asks only for local uniformization.
5. Characteristic: the T3 theorems hold for each `p`, with no `Fact p.Prime`. For `p = 0` independence modulo `p` is independence over $\mathbb{Z}$, so the rational rank $r$ gives $r$ such elements and the wild condition is never met, and for `p` not prime there is no field of characteristic `p`. Faithful.
6. Part 2: `StepByPthRootProblem` is stated with the field $F^p(s)$. `Singularity.T3StepCriterion.stepByPthRootStatement_iff` (tamnd/singularity-lean#690) proves that it is equivalent to the form with $F(s^{1/p})$ of Section 6.11. The rank condition of the Lean "good element" uses positive multiples, which matches Lemma 7.12.25. Faithful.
7. Inputs that are hypotheses: `Singularity.T3Main.t3Hypotheses_holds` proves `Singularity.T3Assembly.T3Hypotheses p r`, and `LimitStepFactsRF` is proved by `Singularity.T3RankOneDefectless.limitStepFactsRF_holds` (tamnd/singularity-lean#1013). So the top theorems carry no open hypothesis.
8. Axioms: a search of `Singularity/` found no `sorry` and no `axiom` declaration. The pull requests report that `#print axioms` gives only `propext`, `Classical.choice` and `Quot.sound`. This reading did not run Lean (no Lean on the reading host).
9. Route: the Lean proof does not follow Corollary 7.4.48. It starts the tower with Theorem 7.4.19, and it uses Proposition 7.4.30, part 2, with the $n_0$ of that theorem. Corollary 7.4.48 is not in Lean. So the Lean proof is a second proof of Step 2, not a formal copy of it.
10. Documentation: `Singularity/Valuation/StepByPthRoot.lean`, lines 37, 65, 66, 266 and 273, still says that (UP) is not proved and that the isomorphism from $F(s^{1/p})$ onto $F^p(s)$ is not proved, and the docstring of `Singularity/Valuation/T2Proof.lean` says that Target T3 is open. These are stale since tamnd/singularity-lean#690, #1035 and #1065. The Lean repository is read only for this item, so this record only reports it.

## Gaps

1. Section 7.4, Theorem 7.4.47, Step D. The text said "$l$ is finite and separable over $\hat K_n$" with $l = \hat K_n$, which reads as a claim with content. Fix: write $l = \hat K_n$. Fixed in this pull request.
2. Section 7.4, Corollary 7.4.48. The statement assumes that $F | K$ is separable, and the proof uses an element $t$ with $F = K(t)$ that the statement does not name. Fix: name $t$ in the statement and point to the paragraph before Lemma 7.4.21. Fixed in this pull request.
3. Section 7.12, Theorem 7.12.17. The proof uses that $E_0$ is in the analytic regime when it applies Theorem 7.4.9, part 1, and does not say it. It follows from $d(E_0) = m + 1$ (Proposition 7.12.9, part 5). Fix: say it at that step. Fixed in this pull request.
4. Section 7.12, the introduction and the Status of Theorem 7.12.7, said that the section proves (UP$_m$) for each $m \ge 1$. The subsection "The proof in Lean" of the same section says that on paper the section alone does not prove (UP$_m$) for $m \ge 3$. The finitely generated case rests on Proposition 7.12.27, which is in Lean, or on paper under H3 and H6. Fix: say this in both places. Fixed in this pull request.
5. Section 7.12, "The whole proof in one place", and Section 7.14, the table row "3, the descent", cited "the facts of [Kuh-book] that H1 names". H1 names one such fact, and Lemma 7.5.45, part 3, has replaced it. The facts of [Kuh-book] still in use are in (Hen1), (Hen2) and (Hen5) of Section 7.5. Fix: cite these. Fixed in this pull request.
6. Section 7.13, after the proof of Theorem 7.4.41, said "uses two quoted inputs", and the next sentences said that both are now proved. Fix: use the past tense. Fixed in this pull request.
7. Section 7.13, before Temkin's first reduction, said that the proof in [Tem13] "does not show" that $k_m$ is algebraically closed in $K_m$. This reading did not check [Tem13]. Fix: say that we did not find a proof of this in [Tem13]. Fixed in this pull request. Theorem 7.13.36 proves the fact, so the correctness does not depend on it.
8. Section 7.4, the Status of Corollary 7.4.31, said that none of the four statements is known for any $m \ge 3$. Theorem 7.14.1 proves statements 1 and 4. Fix: point to Theorem 7.14.1. Fixed in this pull request.
9. Section 7.14, the list of links with no second check. Fix: add that this reading read them, and name the ones it did not read. Fixed in this pull request.
10. Lean module names and pull request numbers stand in the mathematical text of Section 7.12 ("The proof in Lean") and Section 7.13. They are not mathematics, and they are marked as such. Not changed.

No gap blocks the theorem. No gap needed an issue.

## Verdict

Sign-off with minor fixes. The proof of Theorem 7.14.1, part 1, is correct and complete at the level read, and each direct citation says what the step uses. Part 2 is correct by either proof, with the inputs that the paragraph after the proof names: the first proof needs Proposition 7.12.27 (Lean, or on paper under H3 and H6) in the finitely generated case, and the second proof needs Theorem 5.1.1. The minor gaps 1 to 9 are fixed in the pull request of issue #1255.

The status of Theorem 7.14.1 does not change. This reading is inside the project, and the convention of CONTRIBUTING.md asks for a person who has read the section before `status: reviewed`.

## What was not read

1. The outside sources: [Tem13], [Kuh-book], [Stacks], [EGA4], [Mat], [Har] and [Eis95].
2. The proofs of the results that H1, H2, H3 and H5 list, apart from those named above. In particular: Theorem 7.11.103, Lemma 7.11.97, Proposition 7.11.4, Theorem 7.4.5, Theorem 6.7.4, and the H1 results of Section 7.5.
3. Remark 7.4.49, Proposition 7.5.44, Lemma 7.5.45, the proof of Lemma 7.5.5, and Theorem 7.3.12 beyond its statement.
4. Section 7.12, the third route (Theorem 7.12.22) and the part after "The proof in Lean"; Proposition 7.12.27 and H6.
5. Sections 7.5 to 7.11 beyond the statements cited.
6. The Lean proofs. Only the statements and the top assembly were read, and Lean was not run.
