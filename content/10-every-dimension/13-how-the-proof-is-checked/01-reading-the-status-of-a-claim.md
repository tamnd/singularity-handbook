---
title: "Reading the status of a claim"
nodes: [SG00000006]
sources: [Mathlib, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Reading the status of a claim

Each claim of this volume carries a status. This section tells a reader how to read it: what the status words mean, what the Status line and the Lean line under a statement say, what a Lean theorem with hypotheses proves, and how to check that a Lean name is in a release. Sections 13.2 to 13.6 give the procedures behind the Lean part. The facts about the Lean repository are about Release 0.10.33 of tamnd/singularity-lean (tag `v0.10.33`, 2026-12-06) and about its main branch at commit `3312af9`.

### The three groups

The status words are defined in Section 0.1: Lean, paper, known, provable, open, conj, refuted and reserved. Section 0.3 puts each claim in one of three groups, and the words fall into them as follows.

| Group | Status words | What the reader can check |
|---|---|---|
| Proved | Lean, paper | a Lean name and a release, or the place of the proof in the handbook |
| Cited | known | an exact reference in the literature |
| Open | provable, open, conj | nothing yet; "provable" is a judgement on the remaining work |

The word "refuted" marks a statement that is false, with the place of the counterexample. The word "reserved" marks a slot of the tree with no statement. Neither is a claim that something holds.

The group "proved" has two kinds of proof of unequal weight. A Lean proof is checked by a machine, from a statement whose faithfulness is a separate question (Section 1.1). A paper proof in the handbook is written out, but in most cases no outside expert has read it. Section 0.3 asks that such a proof is marked so. For example, Section 0.4 says that Volume 9, Theorems 5.1.1, 7.14.1 and 13.9.7 are results of this project that no outside expert has read. A reader who wants to know how much weight a "paper" claim carries looks for this mark.

Project note 07 names three properties that make an argument count as a proof: it is written, it is checkable, and it is refereed. A Lean proof from a release is written and checkable by a machine. A paper proof of the handbook is written and checkable by a reader, and it is refereed only when an outside expert has read it. A cited theorem is refereed by its publication. The volume outline (project note 23, Appendix A) adds one condition for a proof of G0 itself: its statements must match the Lean statement layer, so that the faithfulness argument of Section 1.3 applies to it.

A status changes in one of four ways (Section 0.3): a Lean proof merges on main, a paper proof is written, a counterexample is found, or a reference is found and checked. A status never changes because a route looks promising.

### The Status line and the Lean line

Each theorem, proposition, lemma and corollary of the volume has a Status line, and a Lean line or a Node line, under it. The command `shb check` warns when a statement has neither a Lean line nor a Node line. The Status line gives the group and the evidence. The Lean line says what is in the Lean repository.

**Definition 13.1.1 (the forms of the Lean line).** The Lean line of a statement has one of these forms.

1. "Lean: `N` (Release 0.10.33).", or the same with another release. The declaration `N` is in the tree of the tag of that release, here `v0.10.33`, and it proves the statement, or states it if the line says so.
2. "Lean: `N` (on main, not yet in a release)." The declaration `N` was on the main branch when the section was written, and no release contained it yet.
3. "Lean: not in Lean." No declaration of the Lean repository states the claim. Some lines also name the Mathlib material that is missing.
4. "Node: TAG · Lean: `N`". The statement is the node TAG of the map tamnd/singularity, and `N` is the Lean name of the node.

Status: a definition of the conventions of the volume. The forms are the ones that occur in Chapters 0 to 14.

A line of form 1 or 2 is a claim about the repository at one time. Form 2 goes stale at the next release: the name is then in a release, but the line does not say so until a writer updates it. Example 13.1.5 shows such a line. A line of form 1 does not go stale in the same way, because a tag does not move.

The checks of the handbook test only part of these lines. The command `shb check` tests that the tag of a Node line is a node of the map, and it warns if the Lean name on a Node line is not the Lean name of the node in the map. It does not test the names on Lean lines of forms 1 and 2 against a release. If the map has a record of the Lean declarations (`records/lean.json`), `shb check` also tests the names on Node lines that say "the statement only". At the time of writing the record of the map was written from commit `48af6bd` of the Lean repository, built on 2026-12-03, which is older than Release 0.7.5. It has no names of `Singularity.General`. So the reader checks a Lean line by hand, as in Example 13.1.5, or against a record built from the release (Section 13.2).

### What a Lean theorem with hypotheses proves

Most theorems of the general tree in Lean are implications. Their hypotheses are the open targets and the cited theorems.

**Proposition 13.1.2 (the reading of a conditional theorem).** Let `T` be a clean theorem of the main tree (Definition 1.5.1) with type $H_1 \to \dots \to H_r \to C$, where $H_1, \dots, H_r$ and $C$ are propositions. Then `T` proves the implication $H_1 \wedge \dots \wedge H_r \Rightarrow C$. It proves $C$ only if each $H_i$ is proved. If some $H_i$ is open, then `T` gives no status to $C$ beyond that of the implication. If some $H_i$ is refuted, then `T` says nothing about $C$.

Status: proved here; it is a rule of logic, applied to Proposition 1.5.2.

Lean: not in Lean. It is a statement about Lean theorems, not a Lean theorem.

*Proof.* By Proposition 1.5.2 the type of `T` is derivable from the permitted axioms. A derivation of $H_1 \to \dots \to H_r \to C$ together with derivations of $H_1, \dots, H_r$ gives a derivation of $C$ by modus ponens. Without a derivation of some $H_i$ there is nothing to apply it to. If $H_i$ is false, then the implication holds for each $C$, true or false, so it carries no information on $C$. $\square$

The cited theorems enter Lean in the same way, as hypotheses. In Release 0.10.33 the theorems of transcendence degree 2 and 3 and the complete case [KK09, Theorem 1.5] are fields of the structure `Singularity.General.KnownInputs` (target G3), and the open kernels are fields of `Singularity.T0OpenInDim.T0OpenKernelsInDim`. No cited theorem is an `axiom` of the main tree (Section 13.4). Section 1.6, Proposition 1.6.4, gives the inventory of the hypotheses of G0.

**Example 13.1.3 (the arrow from G4, G7 and G8 to G0).** The file `Singularity/General/Targets.lean` of Release 0.10.33 has the theorem

```lean
theorem G0_of_G4_G7_G8 (h4 : G4.{u}) (h7 : G7.{u}) (h8 : G8.{u}) : G0.{u} :=
  fun p n hp => h8 p n hp fun m _ => h7 p m hp (h4 p m hp)
```

Its proof is one line, because G8 is defined as the statement "local uniformization in each transcendence degree $m \le n$ gives $\mathrm{Res}(p, n)$", and G4 with G7 gives that local uniformization. The theorem is in `comparator.json`, so the comparator checks its statement against the challenge (Section 13.4). G4, G7 and G8 are open, so by Proposition 13.1.2 the theorem proves no case of G0. The same holds for `Singularity.General.G0_of_G3_G5_G7_G8` in `G5DegreeP/Model.lean`, which adds the cited inputs G3 and replaces G4 by G5.

A reduction can also be true and useless in a second way: its hypothesis can be false. Section 1.1 calls a reduction $H \Rightarrow C$ non-vacuous if also $C \Rightarrow H$ (Definition 1.1.5), and Example 1.1.6 gives a vacuous one. Proposition 1.1.7 proves that the hypotheses of the main arrow follow from G0, given the bridge B3. The converse arrow in Lean, the bridge B4, is not in Lean in Release 0.10.33. This is risk R4 of project note 10, and the review record of Section 13.5 lists it as finding 9. So the reading rule is this: a Lean reduction to open hypotheses counts as progress only together with an argument that the hypotheses are not stronger than needed, and for the main arrow that argument is on paper only.

**Example 13.1.4 (a target with no hypothesis).** Target G11 has the status Lean. The Lean name is `Singularity.General.G11Arcs.g11`, in `Singularity/General/G11Arcs/PthPower.lean` of Release 0.10.33. Its type is the statement `Singularity.General.G11`, with no hypothesis. Here Proposition 13.1.2 applies with $r = 0$, and the theorem proves the statement. The status file gives the entry of `Singularity.General.G11` the status `proved` and names the theorem in its note (Section 1.6).

### Is a name in a release?

A reader who wants to check a Lean line needs a clone of the Lean repository and its tags. Then one command answers the question for a tag.

**Example 13.1.5 (a line that went stale).** Section 10.2 says that `Singularity.General.G10Invariants.mohBoundInDim_holds` is "on main, not yet in a release". The check is

```sh
git grep -n "theorem mohBoundInDim_holds" v0.10.33 -- Singularity
```

and it prints `v0.10.33:Singularity/General/G10Invariants/Moh.lean:63`. So the theorem is in Release 0.10.33, and the Lean line of Section 10.2 is stale. To find the first release that contains a name, find the commit that added it with `git log -S "theorem mohBoundInDim_holds" --oneline`, and then list the tags that contain this commit with `git tag --contains`. At the time of writing Volume 10 has 31 lines that say "not yet in a release", in Sections 2.2, 3.1, 7.1 and 10.1 to 10.5. Of these, 21 lines name declarations, and we checked each named declaration in the same way: each one is in the tree of the tag `v0.10.33`. The other 10 lines name no declaration. The lines are not yet updated.

A name in the tree of a tag is not yet a proof. The reader must also know that the build of the tag passed and that the declaration is clean. Section 13.2 gives the build, and Section 13.4 gives the checks of the axioms.

### Exercises

1. Let $H$ be the statement "each field of characteristic $p$ is algebraically closed". Prove $H \Rightarrow \mathrm{GF}_m(p)$ for each $m$, where $\mathrm{GF}_m(p)$ is G7 in transcendence degree $m$. Why does this proof give no evidence for G7? Which notion of Section 1.1 does the reduction fail?
2. Give the status group of each of these claims of the volume: Theorem 2.6.4, Proposition 2.7.4, Problem 2.7.5 and the target G12.
3. Read the type of `Singularity.General.G0_of_G3_G5_G7_G8`. Which of its hypotheses are cited, and which are open? By Proposition 13.1.2, what does it prove about $\mathrm{Res}(p, 4)$?
4. A Lean line of form 2 names a theorem `N`. Describe the commands that give the first release that contains `N`. What can go wrong if `N` was renamed between the commit and the release?
5. Show that a theorem with a refuted hypothesis can have any conclusion. Find in Section 1.6 an entry of the status file with the status `refuted`, and say what this means for the theorems that use it.

### Status

- Definition 13.1.1 is a definition of the conventions of the volume.
- Proposition 13.1.2 is proved here; it is a rule of logic.
- Examples 13.1.3 and 13.1.4 are checks of the sources at the tag `v0.10.33`.
- Example 13.1.5 is a check of the sources at the tag `v0.10.33`. The update of the 31 lines of Volume 10 that say "not yet in a release" is open work for the editors of those sections.
- The converse arrow B4 of the main reduction is not in Lean; on paper it follows from Proposition 1.1.7 given the bridge B3.

### Notes and references

- [Mathlib] The Mathlib Community, Mathlib, version v4.35.0. The cited theorems of the tree are not in Mathlib, so they enter the Lean project as hypotheses.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Cited: Theorem 1.5, the complete case, which is a field of `Singularity.General.KnownInputs`.

The status words and the rules for a change of status are those of Sections 0.1 and 0.3. Non-vacuity is Definition 1.1.5, and the inventory of the hypotheses of G0 is Proposition 1.6.4. Item A.1 of project note 10 asks for the generated inventory of hypotheses; Section 1.6 treats it.
