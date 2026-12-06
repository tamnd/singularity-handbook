---
title: "Referee reading of Theorem 5.1.1 (Target T2)"
item: G4.1-1
target: G4.1
theorem: "Volume 9, Theorem 5.1.1 (the tame case of corank one)"
handbook_path: content/09-open/05-the-tame-case-of-corank-one/01-the-theorem-and-the-plan.md
handbook_commit: 05ed9ce8
lean_statements:
  - Singularity.LocalUniformizationTameCorankOne
  - Singularity.PropertyMTameCorankOne
lean_proofs:
  - Singularity.T2Proof.localUniformizationTameCorankOne_holds
  - Singularity.T2Proof.propertyMTameCorankOne_holds
  - Singularity.T2Proof.t2Hypotheses_holds
lean_commit: e0d589bd8d3373ef7a605e9c9f1be65e5fa67690
reviewers: ["referee agent of the project (Claude)"]
kind: referee reading inside the project, not an outside expert reading
date: 2026-12-06
verdict: sign-off with minor fixes
issue: 1255
---

# Referee reading of Theorem 5.1.1 (Target T2)

## Scope

Theorem 5.1.1 is the tame case of corank one. Let $k$ be algebraically closed of characteristic $p > 0$, and let $(F, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_kF = m + 1$, rank one, residue field $k$, rational rank $m$ and $\dim_{\mathbb{F}_p}G/pG = m$. Then M($F$) holds and $\nu$ has local uniformization on $F$.

The reading covers the proof of Theorem 5.1.1 at the end of Section 5.5, steps (i) to (vi), and the results that these steps cite directly. It also covers the Lean statements of Target T2 in tamnd/singularity-lean.

This is a referee reading by an agent inside the project. It is not the outside expert reading that CONTRIBUTING.md asks for before `status: reviewed`. So this record does not change `reviewed_by` or the status of Theorem 5.1.1.

## What was checked

Each step was read line by line. For each citation, the reader checked that the cited result exists with that number, that its hypotheses hold at that point, and that its conclusion is what the step uses.

1. Step (i): Lemma 5.1.2 and the choice of $x_1, \dots, x_m$ with $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$. Correct.
2. Step (ii): Proposition 3.55.7, part 1, and Lemma 3.55.5. Correct.
3. Step (iii): Lemma 3.55.11 (the map $\varphi$ and $x^g = \varphi(g)$), Lemma 5.4.1, part 3 ($B = h(K_G) = K_\infty$). Correct.
4. Step (iv), the case $\lambda = \infty$: Proposition 3.55.19 up to its last sentence, Lemma 3.55.18, Lemma 3.55.15, part 4, Lemma 3.55.5, part 2, and Proposition 5.12.5, which removes Theorem 3.55.13 and [Kuh10b, Proposition 2.8] from this route. Correct, with gap 2 below.
5. Step (v), the case $\lambda < \infty$: Lemma 5.4.1, part 3, Lemmas 5.4.2 and 5.4.3, Propositions 5.4.10 and 5.4.12, Lemma 5.5.1, part 2, Lemma 5.5.2 and Theorem 5.5.3 (with Step 3 of its proof, $G_{V''} = G$). Correct.
6. Step (vi), $G$ not finitely generated: Lemma 5.5.6 (facts used in its parts 1 to 3, with Lemma 3.46.9 (iii')), Lemma 5.13.7, Lemma 5.13.8, part 1 (Setting C), Theorem 5.13.10 (level $0$ and steps (a) to (g)), Theorem 5.13.11, part 3. Correct, with gap 1 below.
7. Step (vi), $G$ finitely generated: Lemmas 5.14.1 and 5.14.2, Theorems 5.14.3 and 5.14.4, Corollaries 5.14.5 and 5.14.6. Correct, with gap 5 below. Corollary 5.14.6 covers $W$ from step (iv) and from step (v), because it needs only $k(x, W) \subseteq F \subseteq k(x, W)^h$ and $\Gamma_F = \bigoplus_i\mathbb{Z}\nu(x_i)$.
8. The end of step (vi): Corollary 5.10.4 with Theorem 5.10.3 (Steps 1 to 7) and Lemma 5.10.1, which move M from $E'$ to $F$, and Lemma 3.45.6, which gives local uniformization. Correct. Corollary 5.10.4 applies because $F \subseteq E'^h = F^h$ and the valuation has rank one.
9. The Status text of Theorem 5.1.1, of Section 5.5, of Remark 5.12.6, of Remark 5.13.13 and of Section 3.55 was compared with the present proof (gaps 3, 4, 6, 7 and 8).

No step of the proof is false, and no citation points to a result that does not give what the step uses.

### Lean faithfulness (checklist after note 10 of the program)

1. Declaration names: `Singularity.LocalUniformizationTameCorankOne p r` and `Singularity.PropertyMTameCorankOne p r` in `Singularity/Valuation/TameCorankOne.lean`, proved by `Singularity.T2Proof.localUniformizationTameCorankOne_holds` and `Singularity.T2Proof.propertyMTameCorankOne_holds` in `Singularity/Valuation/T2Proof.lean` (tamnd/singularity-lean#698). The files are the same at `e4552464` (#1259) as at the commit above.
2. Field and base: `k` algebraically closed with `CharP k p`, `K` a function field over `k` with `Algebra.trdeg k K = r + 1`. This matches $k$, $F$ and $\operatorname{trdeg}_kF = m + 1$ with $r = m$.
3. Valuation: `ringKrullDim V = 1` is rank one. The surjective map from `k` to the residue field of `V` is the residue field $k$. `rationalRank V = r` is the rational rank $m$.
4. Tame condition: `∃ g : Fin r → Additive V.ValueGroupˣ, IsIndependentModP p g`, that is $\dim_{\mathbb{F}_p}G/pG \ge r$. For a torsion free group of rational rank $r$ this dimension is at most $r$, so the condition is $\dim_{\mathbb{F}_p}G/pG = m$. Faithful.
5. Conclusions: `HasLocalUniformization k V` and `HasPropertyM k V`. `Singularity.HasPropertyM` (`Singularity/Valuation/PropertyM.lean`, tamnd/singularity-lean#433) was compared with Definition 3.45.3: states, monomials, total order by divisibility and later states agree. Faithful.
6. Characteristic: the Lean theorems need `[Fact p.Prime]`. The variants `_of_ne_zero` cover each $p \ne 0$ by the empty case. Theorem 5.1.1 asks $p > 0$. Faithful.
7. Inputs that are hypotheses: the fourteen fields B1 to B14 of `Singularity.T2Assembly.T2Hypotheses p r` are each proved by `t2Hypotheses_holds`, and the T1 input is `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`. So the top theorems carry no open hypothesis.
8. Axioms: a search of `Singularity/` found no `sorry` and no `axiom` declaration. The pull requests report that `#print axioms` gives only `propext`, `Classical.choice` and `Quot.sound`. This reading did not run Lean (no Lean on the reading host).
9. Route: the Lean proof does not follow steps (iii) to (vi) line by line. For a finitely generated $G$ it goes through Target T1 (tamnd/singularity-lean#667 and #712). This is a second proof, not a formal copy of the handbook proof.
10. Documentation: the docstring of `Singularity/Valuation/T2Proof.lean` still says that Target T3 is open, and `Singularity/Valuation/StepByPthRoot.lean` (lines 37, 65, 66, 266 and 273) says that the step by a $p$-th root is not proved. Both are stale since tamnd/singularity-lean#690, #1035 and #1065. The Lean repository is read only for this item, so this record only reports it.

## Gaps

1. Section 5.5, Lemma 5.5.6, the sentence "The field $E' = k(x, W)$ is in Setting RF". The text gives no reason. Fix: say that $k$ is algebraically closed of characteristic $p > 0$ (Theorem 5.1.1), that $E' \subseteq F^h$ has rank one and the residue field $k$ by restriction, and that $x_1, \dots, x_m$ are algebraically independent because their values are linearly independent over $\mathbb{Q}$. Fixed in this pull request.
2. Section 5.5, step (iv). Lemma 3.55.15, part 4, computes $\nu(t' - \sum_{i \le n}c_ix^{a_i})$ in $\hat F$, and Lemma 5.5.6 needs the value in $F^h$. Fix: add that $t'$ and its partial sums lie in $F^h \subseteq \hat F$, as in the proof of Corollary 5.9.4, part 1. Fixed in this pull request.
3. Section 5.13, Remark 5.13.5, cites "Definition 3.47.1" for the property M. Theorem 5.1.1 and Lemma 3.45.6 use Definition 3.45.3. Fix: cite Definition 3.45.3 and say that Definition 3.47.1 restates it. Fixed in this pull request.
4. Section 5.13, Remark 5.13.13, said that steps (iv) and (v) get M($E'$) from Proposition 5.5.8 and that Lemma 3.45.8 moves M to $F$. The present proof does this in step (vi) with Theorem 5.13.11, part 3, and Corollary 5.10.4, and uses Corollary 5.14.6 for a finitely generated $G$. Fix: rewrite the remark for the present step (vi). Fixed in this pull request.
5. Section 5.14, Corollary 5.14.5, does not say that $k$ is algebraically closed of characteristic $p > 0$. The section works in Setting RF, so this holds, but the statement does not say it. Fix: add it to the statement. Fixed in this pull request.
6. Section 5.12, Remark 5.12.6. Item 5 said that Proposition 3.50.7 enters in steps (iv) and (v). The next paragraph said that steps (iv) and (v) get M($E'$) from Proposition 5.5.8. The paragraph "The proof of Theorem 5.1.1 still has these outside inputs" listed the inputs of the two cases as present inputs. All three describe an earlier form of the proof. Fix: say that these are the earlier routes and name the present ones. Fixed in this pull request.
7. Section 3.55, the Status of Proposition 3.55.19 and the Status list of the section, cite [Kuh10b, Proposition 2.8] with no pointer to Proposition 5.12.5, which removes it. Fix: add the pointer. Fixed in this pull request.
8. Section 5.5, the Status list, said that the proof rests on [Kap42, Theorem 3] "through Lemma 5.5.2". The input also enters through Section 5.3, Lemma 5.4.2, part 1, and Lemma 5.4.3, as the Status of Theorem 5.1.1 says. Fix: list all of them. Fixed in this pull request.
9. Section 5.5, the Lean line of Theorem 5.5.3 and the Status list, said that `SupportFiniteIndex` is a hypothesis and that Target T2 is not proved in Lean. tamnd/singularity-lean#631 proves it for $p$ prime, and #698 proves Target T2. Fix: update both lines. Fixed in this pull request.
10. Section 3.45, Definitions 3.45.2 and 3.45.3, and Section 3.47, Definition 3.47.1, said "This statement is not in Lean". tamnd/singularity-lean#433 has `Singularity.IsState`, `Singularity.IsMonomial`, `Singularity.IsLaterState` and `Singularity.HasPropertyM`. Fix: give the Lean names. Fixed in this pull request.
11. Section 5.14, Theorem 5.14.3, Step 1, writes $f'_\sigma$, which reads like a derivative. Cosmetic. Not changed.

No gap blocks the theorem. No gap needed an issue.

## Verdict

Sign-off with minor fixes. The proof of Theorem 5.1.1 is correct and complete at the level read, and each direct citation says what the step uses. The minor gaps 1 to 10 are fixed in the pull request of issue #1255.

The status of Theorem 5.1.1 stays "a claim with a written proof". This reading is inside the project, and the convention of CONTRIBUTING.md asks for a person who has read the section before `status: reviewed`.

## What was not read

1. The outside sources: [Kap42], [Har], [Mat], [Kuh10] and [Kuh10b].
2. Volume 5, Theorem 4.5.24, and Lemma 6.23.3, which Section 5.11 uses.
3. The proofs in Section 5.11 (Lemma 5.11.1 and Theorems 5.11.3 and 5.11.9), the rest of Section 5.3, and Lemmas 4.5.4, 4.5.18 (second proof of parts (iv) and (v)) and 4.6.1.
4. The proofs of Lemmas 3.52.1, 3.54.2, 3.55.15 and 3.55.17, Proposition 3.55.16, Theorem 3.55.13, Lemma 3.46.12 and Theorem 3.46.15 (so Lemma 5.13.8, part 2, which step (vi) does not use, is not checked).
5. The proofs of Proposition 5.5.8, Lemma 5.4.1 and Lemma 5.14.9, and the charts of Section 3.47, which the present proof does not use.
6. The Lean proofs. Only the statements and the top assembly were read, and Lean was not run.
