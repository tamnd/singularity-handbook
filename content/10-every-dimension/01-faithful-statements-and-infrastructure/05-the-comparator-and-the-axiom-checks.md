---
title: "The comparator and the axiom checks"
nodes: [SG00000006, SG00000004]
sources: [Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The comparator and the axiom checks

Sections 1.3 and 1.4 are about statements. This section is about proofs: what it means that the Lean project "proves" a theorem, which checks give that meaning, and which theorems of the tree they cover. The section states each guarantee as a mathematical claim, relative to the soundness of the kernels that do the checking. Chapter 13, Section 13.4, gives the procedure for running the checks. All facts are about Release 0.10.32 of tamnd/singularity-lean.

### What a Lean proof proves

Lean checks proofs in a dependent type theory with universes, inductive types and quotient types. Three further constants are axioms that Mathlib uses throughout: propositional extensionality `propext`, the soundness of quotients `Quot.sound`, and the axiom of choice `Classical.choice`. Together they give classical mathematics, with the law of the excluded middle as a theorem.

**Definition 1.5.1 (the permitted axioms).** The permitted axioms of the project are `propext`, `Quot.sound` and `Classical.choice`. A declaration is clean if the closure of its dependencies contains no axiom outside this list.

Status: a definition. The list is the value of `permitted_axioms` in `comparator.json` and of `STANDARD` in `scripts/axioms.py` of the Lean repository.

A theorem of the main tree that is clean is a theorem of ZFC with a sufficient supply of inaccessible cardinals, one for each universe that it uses. This is the standard reading of Lean with these three axioms, and we use it here without proof. It is the only place where this volume relies on the metatheory of Lean.

The project enforces cleanliness with three checks.

1. The scan. The script `scripts/scan.sh` searches the main tree for `sorry`, `admit`, a declaration `axiom`, `native_decide`, `implemented_by` and `@[extern]`. The folder `Singularity/WIP` is not scanned, because `Singularity.lean` does not import it. The scan runs on each pull request in the job "style, scan and hashes".
2. The build. The job "build" runs `lake build`. A proof that does not check stops the build.
3. The axiom record. After the build, `scripts/Export.lean` writes the file `records/lean.json` with each declaration of the main tree and its axioms, and `scripts/axioms.py` fails if a declaration uses an axiom outside the list of Definition 1.5.1.

The scan alone is not enough: a `sorry` can hide behind a macro, and `native_decide` adds an axiom through the compiler. The axiom record sees the elaborated terms, so it catches both. The scan is still useful, because it fails fast and names the line.

**Proposition 1.5.2 (the meaning of a proved theorem).** Assume the build and the axiom record pass at a commit $c$. Let `T` be a theorem of the main tree at $c$ with type $\tau$. Then $\tau$ is derivable in the type theory of Lean from the permitted axioms, provided that the kernel of Lean is sound.

Lean: the check is `scripts/axioms.py` on `records/lean.json`.

Status: a description of the checks, relative to the soundness of the kernel. The soundness of the kernel is an assumption, and the independent checkers below reduce the trust that it needs.

*Proof.* The build passes only if the kernel accepts the proof term of `T`. The axiom record lists the axioms in the closure of that term, and the check passes only if they are permitted. $\square$

The proposition is about $\tau$, a Lean type. What $\tau$ says in mathematics is the question of Sections 1.1 and 1.3. The cited theorems of the tree enter $\tau$ as hypotheses. A theorem that uses $\mathrm{Res}(p, 2)$ takes it as an argument `h2 : ResolutionInDim p 2`, and its type is an implication. The README of the Lean repository makes this a rule: a published theorem that the project uses is stated as a `def ... : Prop` and passed as a hypothesis, never as an axiom. So Proposition 1.5.2 never hides a cited theorem.

### The comparator

The build checks that each theorem has some type. It does not check that the type is the one the reviewer read. A change in a definition that the type uses can change the meaning of the theorem with no change in its name. The manifest of Section 1.4 guards the statement files. The comparator guards the link between the statements and the theorems.

**Definition 1.5.3 (the comparator check).** The comparator is the tool `lake comparator`. Its input is the file `comparator.json`, which names a challenge module (`Challenge`), a solution module (`Singularity`), a list of theorem names and the permitted axioms. The challenge file `comparator/Challenge.lean` imports only Mathlib and the statement files, and states each listed theorem again with the proof `sorry`. A definition of the package that a listed type uses is stated again in the challenge with the same name and the same body. The check passes if, for each listed name, the theorem of that name in `Singularity` has the same type as in the challenge, each definition that the type uses has the same body, the proof is clean, and the kernels accept the proof.

Status: a definition, the description of the tool and its input at the tag `v0.10.32`.

**Proposition 1.5.4 (what a pass guarantees).** Assume the comparator passes for a listed name `T`. Then the theorem `T` of the library proves the type written in `comparator/Challenge.lean`, read with the definitions written in that file, from the permitted axioms. This holds provided that the kernels used are sound.

Lean: the input is `comparator.json` at the root of the Lean repository.

Status: a description of the tool, relative to the soundness of the kernels.

*Proof.* The comparator compares the constants of the two modules by name. Equal types and equal bodies of the definitions that the type uses mean that the type of `T` in the library unfolds to the same term as in the challenge. The rest is Proposition 1.5.2 for the kernels of the comparator. $\square$

The value is that the reviewer reads one file. To check that a listed theorem says what the handbook says, it is enough to read its statement in `Challenge.lean`, with the definitions written there, and the statement files that it imports. The reviewer does not need to read the proof, nor the files of the library between the statements and the proof.

**Proposition 1.5.5 (the coverage of the comparator).** In Release 0.10.32 the file `comparator.json` lists 353 theorem names. Among them are these theorems of the tree.

1. `Singularity.resolutionInDim_dim_zero` and `Singularity.Curves.resolutionInDim_one`, the cases $n = 0$ and $n = 1$ of Proposition 1.1.4.
2. Fidelity lemmas for the other statement files, for example `Singularity.Fidelity.isEmbeddedResolution_id_top` and `Singularity.Fidelity.hasLocalUniformization_top`.
3. The assembly G2.1, `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim`, and `Singularity.General.G0_of_G4_G7_G8` (Theorem 0.3.2). These two came with tamnd/singularity-lean#1304 (G1.4-3). With them the definitions `rationalRank`, `residueTrdeg`, `LocalUniformizationAlgClosedInDim`, `LocalUniformizationCellAlgClosed`, `PatchInDim`, `T0OpenKernelsInDim`, `G0`, `G4`, `G7` and `G8` are compared by body.

Lean: the files `comparator.json` and `base/comparator.json` at the tag `v0.10.32`.

These theorems are not listed: `Singularity.Fidelity.isResolution_id` and `Singularity.Fidelity.not_isResolution_codiag` (Propositions 1.1.2 and 1.1.3), `Singularity.General.G7GroundField.g7_iff_ground` and `Singularity.General.G4_iff_kernelThreeEveryDim` (Proposition 1.2.4), and the discriminant of Section 2.4. The base package has its own file `base/comparator.json`, which lists `Singularity.resolutionInDim_charZero`.

Status: checked here by reading `comparator.json`, `base/comparator.json` and `comparator/Challenge.lean` at the tag `v0.10.32`.

`G0` is a definition, and the comparator accepts only theorems in `theorem_names`. So `G0` is compared through `G0_of_G4_G7_G8`: it is a dependency of that type, so its body must be equal in the two modules. This is the reason the list names a theorem about G0 and not G0 itself.

### The independent checkers

The weekly workflow `trust.yml` of the Lean repository runs the proofs through more than one kernel. Its jobs are these.

1. `leanchecker --fresh` on `Singularity` and on `SingularityBase`. It replays the compiled files in a fresh kernel. It is the same kernel as the build, so it guards against a fault of the build and not against a fault of the kernel.
2. `lean4lean` on the modules of `Singularity`. This is a second implementation of the kernel of Lean, written in Lean. It has the same design, so it is independent in code but not in theory.
3. `nanoda` on the export of `Singularity` and of `SingularityBase`. This is a checker in Rust, written apart from Lean. It checks the full export, Mathlib included.
4. `lake comparator --paranoid` on `Singularity`, and the comparator on the base package. The paranoid mode runs the bundled checkers in a sandbox.

The state of the last run must be part of the record. The last weekly run before this edition (2026-11-30, at commit `fa28e5f`) passed `leanchecker` for both packages, `nanoda` for both packages, and the comparator for the base package. It failed two jobs: the job of `lean4lean` stopped in its check step after about one hour, and the comparator job for `Singularity` failed in its compare step. That run is older than tamnd/singularity-lean#1304. For the entries of part 3 of Proposition 1.5.5 the record is this: `lake build Challenge` passed on a project server, and the full comparator run had not finished when the pull request was merged (comment on #1304). So the comparator check of the assembly and of `G0_of_G4_G7_G8` is set up but has no recorded pass.

Status: open. A recorded pass of `lake comparator --paranoid` on a commit that contains #1304 is part of G1.4.

### What the checks give for G0

**Theorem 1.5.6 (G0 from the open kernels, in Lean).** Assume that for every prime $p$ and every $n$ the structure `T0OpenKernelsInDim p n` has an element. Then G0 holds.

Lean: `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim`

Status: proved in Lean (Release 0.10.32), from the hypothesis named in the statement. The theorem is clean. It is listed for the comparator, with no recorded pass yet.

*Proof.* Let $p$ be a prime and $n \ge 0$. The theorem `resolutionInDim_of_openKernelsInDim` takes `hp : p.Prime` and `h : T0OpenKernelsInDim p n` and gives `ResolutionInDim p n`. This is the definition of G0. $\square$

Together with Theorem 1.3.5 (the faithfulness of `ResolutionInDim`), Theorem 1.5.6 is Theorem 2.1.2 for all $n$, given one more fact: that `T0OpenKernelsInDim` is faithful to $\mathrm{OK}(p, n)$. That fact is a review claim, in `reviews/general-cells.md` of the Lean repository (tamnd/singularity-lean#1297). Its fields include the cited theorems $\mathrm{LU}(p, 2)$ and $\mathrm{LU}(p, 3)$ as hypotheses, so G0 in Lean is open exactly through the open fields of the structure.

### Examples

**Example 1.5.7 (a proof by `native_decide`).** Suppose a lemma on a finite field, used in Chapter 11, is proved by `native_decide`. The scan fails on the line. If the tactic were hidden in a macro, the axiom record would list the axiom `Lean.ofReduceBool` for the lemma and for each theorem that uses it, and `axioms.py` would fail. The fix is to prove the lemma by `decide` or by hand.

**Example 1.5.8 (a changed definition).** Suppose a pull request changes `residueTrdeg` in `Valuation/LocalUniformizationCells.lean` and updates the manifest. The build passes, and the theorem `resolutionInDim_of_openKernelsInDim` keeps its name. The comparator compares the body of `residueTrdeg` in the library with the body in `Challenge.lean`, and fails. The pull request must also change the challenge, and so the reviewer of the challenge sees the change of the statement.

### Exercises

1. Give a Lean declaration that passes the scan but fails the axiom record. Give one that fails the scan but passes the axiom record.
2. Explain why `Singularity.Fidelity.isResolution_id` should be listed for the comparator. What does the listing add to the check of Proposition 1.1.2?
3. Write the entry that `Challenge.lean` needs for `Singularity.General.G7GroundField.g7_iff_ground`. Which definitions must it state again?
4. A checker that is independent in code but shares the design of the kernel can share a fault of the design. Give an example of a design fault that `nanoda` and `lean4lean` could both have, and say which check of this section would still catch a false theorem that it lets through.
5. Show that Theorem 1.5.6 implies G8 in the form of Definition 1.2.1 under the same hypothesis. Is the converse true?

### Status

- Definitions 1.5.1 and 1.5.3 are definitions, at the tag `v0.10.32`.
- Propositions 1.5.2 and 1.5.4 are descriptions of the checks, relative to the soundness of the kernels.
- Proposition 1.5.5 is a check of the sources at the tag `v0.10.32`.
- Theorem 1.5.6 is proved in Lean in Release 0.10.32, from the hypothesis named in it.
- A recorded pass of the comparator for the entries of #1304 is open. The last weekly run failed the comparator job for `Singularity` and the `lean4lean` job.

### Notes and references

- [Mathlib] The Mathlib Community, Mathlib, version v4.35.0. Mathlib uses the three permitted axioms, and its proofs are part of the export that `nanoda` checks.

The entries of tamnd/singularity-lean#1304 are the answer of the plan to risk R3 of project note 10 (the comparator did not list the general assembly). The checks of this section do not touch risk R4, that the hypotheses of `T0OpenKernelsInDim` could be false and make Theorem 1.5.6 vacuous. That is the question of non-vacuity in Section 1.1 and the converse B4. The procedures are in Sections 13.2 and 13.4.
