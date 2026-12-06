---
title: "The tree and the statuses"
nodes: [SG00000006]
sources: [KK09, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The tree and the statuses

Section 0.1 gives the top level of the tree. This section gives the second level, the arrows between the targets, the Lean index of the tree and the rules for a change of status. The section proves one formal statement, Theorem 0.3.2. Each other statement here is a summary, and it has the status of the section that treats it. Where a summary repeats a claim that has no checked proof, it says so.

### How a status is given and changed

The status words are those of Section 0.1: Lean, paper, known, provable, open, conj, refuted and reserved. Each claim in this volume is in one of three groups.

- Proved: in Lean, with the Lean name and the release of tamnd/singularity-lean that contains it, or on paper in the handbook, with the place of the proof. A paper proof that no outside reader has checked is marked so.
- Cited: a theorem of the literature, with an exact reference.
- Open: no proof is known to the project. A statement that the project believes but has not proved is stated as a claim, a conjecture or a question, never as a theorem.

A status changes in one of four ways: a Lean proof merges on main, a paper proof is written in the handbook, a counterexample is found, or a reference is found and checked. The pull request that makes the change also updates this section and the checklist of the tracking issue of the target. A status never changes because a route looks promising.

### The second level

The table gives the sub-targets that carry the arrows of the tree, with their status. A sub-target G$k.j$ is treated in Chapter $k$. The table omits the sub-targets that carry no arrow, for example the trust tooling G1.4 and the test bank G1.6.

| Sub-target | Statement (summary) | Status |
|--|-------|----|
| G1.1 | the named statement G0, and G0 is equivalent to its cases $n \ge 4$ | the statement is in Lean (`Singularity.General.G0`, Release 0.10.31); the equivalence is provable |
| G1.2 | the variants of G0 and their implications (Section 0.2) | provable; the projective variants wait for G1.5 |
| G1.3 | the bridges B1 to B6; B4 is the converse of the main arrow | provable |
| G2.1 | the main arrow in dimension $n$ (Theorem 0.1.4) | Lean |
| G2.2 | the reduction to rank one, the arrows (a) and (b), the cells | Lean |
| G2.3 | the Frobenius sandwich: given inseparable local uniformization, local uniformization on a cell is the ascent along the degree $p$ steps of the cell | paper, a claim with no written proof in the handbook (Section 2.3) |
| G2.4 | the reductions by alterations | provable or paper, with unchecked steps |
| G2.5 | localization and completion | provable |
| G2.6 | the discriminant of the Artin-Schreier core | Lean (Section 2.4) |
| G2.7 | the split of the ground field step into an inseparable and a Galois half | paper |
| G2.8 | spreading out (it is also G7.4) | paper, with an unchecked step |
| G3 | the cited inputs | known |
| G4.1 | the cells with $s \le 1$ in every dimension, including the kernel K2 | Lean |
| G4.2 | the complete part of the cells with $s \ge 2$ | known [KK09, Theorem 1.5] |
| G4.3 | the parts $\mathrm{Z}(r, s)$ with $r \ge 2$ and $s \ge 2$ | open |
| G4.4 | the parts $\mathrm{N}(r, s)$ with $1 \le r \le m - 2$ | open |
| G4.5 | the monomial case in valuative form | known for $m \le 3$; open for $m \ge 4$ |
| G4.9 | the monomial Jacobian condition | a recorded dead end, not pursued (Section 0.6) |
| G5 | the degree $p$ step | open for $m \ge 4$ |
| G6 | defect | open |
| G7.1 | the descent form of the ground field step | the reduction is paper; the descent is open |
| G7.2 | the inseparable half and the Galois half | open |
| G7.5 | the quasi-excellent route, including $\mathrm{G0} \Rightarrow \mathrm{G0}^{\mathrm{qe}}$ | open |
| G8.1 | local uniformization and the fundamental theorem give resolution | paper |
| G8.2 | the fundamental theorem from principalization | paper for $n = 4$; open in general |
| G8.3 | principalization from embedded resolution in one dimension less | known for $n = 3$; open in general |
| G8.4 | an isomorphism over the regular locus | known for $n = 3$; open in general |
| G9 | resolution by alteration and descent | open; the route does not bypass G5 and G6 (Section 9.3) |
| G9.4 | the wild-tame splitting | paper, given G9.2 and G9.6 (Section 9.1) |
| G9.5(a)' | an action of order $p$ reaches (E1) or the state (T) of Totaro | open; Lean `Singularity.General.G9` (Release 0.10.36), in local form (Section 9.2) |
| G9.5(a) | an action of order $p$ reaches (E1) | false for $n = 2$ and $p \ge 5$ (Theorem 9.2.13); replaced by G9.5(a)' |
| G9.5(b) | reduction of $p$-closed foliations | known for $n \le 3$ in the forms of Theorem 3.6.1; open for $n \ge 4$ (Section 9.3) |
| G10 | resolution by an invariant that drops | open; known for $n \le 2$ and in the form of Cossart-Piltant for $n = 3$ |
| G10.3 | the containment $\pi^* I_C \cdot \pi^* \Theta_E(f) \subseteq \Theta_{E'}(\pi^* f)$ | paper, for each $n$ and $p$ (Section 10.4) |
| G10.5 | the monomial case | open for $n \ge 4$; the case of non-degenerate faces (Theorem B) is paper (Section 10.6) |
| G11 | invariants of jets and arcs | open |

### The arrows

These are the arrows of the tree. Each arrow is treated in the chapter of its source.

1. The main arrow, G2.1 (Lean): $\mathrm{G4} \wedge \mathrm{G7} \wedge \mathrm{G8} \Rightarrow \mathrm{G0}$, given the cited inputs of G3. Its sharp form is Theorem 0.1.4.
2. The converse, B4 of G1.3 (paper, not in Lean): $\mathrm{Res}(p, n)$ implies $\mathrm{K3}_m(p)$ and $\mathrm{GF}_m(p)$ for $4 \le m \le n$, and $\mathrm{Patch}(p, n)$ (Volume 9, Proposition 14.7.6).
3. The sandwich, G2.3 (paper, a claim): given the theorem of Temkin on inseparable local uniformization [Tem13, Theorem 1.3.2], G5 for every $m$ is equivalent to G4. So the open content of Layer I is the degree $p$ step.
4. Defect, G6, is the case of G5 where the degree $p$ step is immediate with defect $p$. It is not an arrow of its own. It is the hard part of G5.
5. The ground field split, G2.7 (paper): given $\mathrm{LU}^{\mathrm{ac}}(p, m)$, $\mathrm{LU}(p, m)$ is equivalent to the inseparable half and the Galois half of G7.2 (Volume 9, Theorem 14.10.3).
6. Spreading out, G2.8 (paper, with an unchecked step): resolution over perfect fields in every dimension gives resolution over the fields of finite $p$-degree.
7. The three other routes G9, G10 and G11 each have an arrow into G0 or into G5. All these arrows are open. Each chapter states them as targets.

The arrows show one bottleneck. By arrows 1 and 3, the direct path to G0 goes through G5, the degree $p$ step, and then through G7 and G8. Each of the other routes also meets a form of the degree $p$ step. This is a judgement of the project, and it is not a theorem.

### The Lean index

The Lean file `Singularity/General/Targets.lean` is the index of the tree. It defines the propositions `Singularity.General.G0`, `G4`, `G7` and `G8`, and it lists the other targets with the issues that will state them. The file is in Release 0.10.31 of tamnd/singularity-lean.

**Definition 0.3.1 (the Lean forms of G0, G4, G7 and G8).** Let $\mathrm{LU}^{\mathrm{ac}}(p, m)$ and $\mathrm{LU}(p, m)$ be as in Section 0.1, and let $\mathrm{PatchInDim}(p, n)$ be the statement: if $\mathrm{LU}(p, m)$ holds for each $m \le n$, then $\mathrm{Res}(p, n)$ holds.

1. $\mathrm{G0}$: for every prime $p$ and every $n$, $\mathrm{Res}(p, n)$.
2. $\mathrm{G4}$: for every prime $p$ and every $m$, $\mathrm{LU}^{\mathrm{ac}}(p, m)$.
3. $\mathrm{G7}$: for every prime $p$ and every $m$, $\mathrm{LU}^{\mathrm{ac}}(p, m)$ implies $\mathrm{LU}(p, m)$.
4. $\mathrm{G8}$: for every prime $p$ and every $n$, $\mathrm{PatchInDim}(p, n)$.

Node: SG00000006 · Lean: `Singularity.ResolutionInDim`

The Lean names are `Singularity.General.G0`, `Singularity.General.G4`, `Singularity.General.G7`, `Singularity.General.G8` and `Singularity.T0Statements.PatchInDim`. In the tree, G4 is $\mathrm{K3}_m(p)$ for every $m \ge 4$. The Lean form asks $\mathrm{LU}^{\mathrm{ac}}(p, m)$ for every $m$. The two agree given the reduction G2.2 and the proved cells G4.1. The Lean form of $\mathrm{PatchInDim}$ assumes local uniformization in each transcendence degree $m \le n$ over each field, and it covers each variety of dimension at most $n$. The statement $\mathrm{Patch}(p, n)$ of Section 0.1 covers the integral varieties of dimension $n$, and it assumes local uniformization only for the function field of $X$.

**Theorem 0.3.2 (G4, G7 and G8 give G0).** In the forms of Definition 0.3.1, $\mathrm{G4} \wedge \mathrm{G7} \wedge \mathrm{G8} \Rightarrow \mathrm{G0}$.

Status: proved here, and in Lean. The proof is formal.

Lean: `Singularity.General.G0_of_G4_G7_G8`, in Release 0.10.31 of tamnd/singularity-lean.

*Proof.* Let $p$ be a prime and let $n \ge 0$. For each $m$, G4 gives $\mathrm{LU}^{\mathrm{ac}}(p, m)$, and G7 turns it into $\mathrm{LU}(p, m)$. So the hypothesis of $\mathrm{PatchInDim}(p, n)$ holds, and G8 gives $\mathrm{Res}(p, n)$. $\square$

Theorem 0.3.2 uses more than it needs. The main arrow (Theorem 0.1.4) asks G7 only for $4 \le m \le n$ and the cells only with $s \ge 2$.

### Worked example: the open parts up to dimension $n$

**Example 0.3.3 (the count of the open parts).** Fix a prime $p$ and $m \ge 3$. The kernel $\mathrm{K3}_m(p)$ is local uniformization on the parts $\mathrm{N}(r, m - r)$ for $1 \le r \le m - 2$ and $\mathrm{Z}(r, m - r)$ for $2 \le r \le m - 2$ (Volume 9, Definition 14.11.1 and Lemma 14.11.2). That is $(m - 2) + (m - 3) = 2m - 5$ parts. For $m = 4$ they are $\mathrm{N}(1, 3)$, $\mathrm{N}(2, 2)$ and $\mathrm{Z}(2, 2)$. For $m = 5$ they are $\mathrm{N}(1, 4)$, $\mathrm{N}(2, 3)$, $\mathrm{N}(3, 2)$, $\mathrm{Z}(2, 3)$ and $\mathrm{Z}(3, 2)$. By Theorem 0.1.4, $\mathrm{Res}(p, n)$ for $n \ge 4$ follows from cited input, from the parts of $\mathrm{K3}_m(p)$ for $4 \le m \le n$, from $\mathrm{GF}_m(p)$ for $4 \le m \le n$, and from $\mathrm{Patch}(p, n)$. The number of open parts of the kernels is
$$\sum_{m=4}^{n} (2m - 5) = n^2 - 4n + 3 = (n - 1)(n - 3).$$
For $n = 4$ it is 3, and for $n = 5$ it is 8. Together with the $n - 3$ statements $\mathrm{GF}_m(p)$ and the one statement $\mathrm{Patch}(p, n)$, there are $(n - 1)(n - 3) + n - 2$ open statements up to dimension $n$, for each $p$.

### Tracking

The umbrella issue of the tree is tamnd/singularity-handbook#1227, with the same number tamnd/singularity-lean#1227. Each target G$k$ with $1 \le k \le 11$ has a milestone "G$k$. Name", a label `target/Gk` and a tracking issue with the checklist of its sub-targets. In tamnd/singularity-handbook the tracking issues are #1237 (G1), #1238 (G2), #1239 (G3), #1240 (G4), #1241 (G5), #1242 (G6), #1243 (G7), #1244 (G8), #1245 (G9), #1246 (G10) and #1247 (G11). In tamnd/singularity-lean they are #1232 (G1) to #1242 (G11), in the same order. G12 has no milestone.

### Exercises

1. Check the sum of Example 0.3.3 by induction on $n$.
2. Show that $\mathrm{Patch}(p, m)$ for each $m \le n$ gives $\mathrm{PatchInDim}(p, n)$ of Definition 0.3.1. Hint: let $X_1, \dots, X_c$ be the irreducible components of $X$ with their reduced structure, and let $Y_i \to X_i$ be resolutions. A point that lies on two components is not regular, because its local ring is not a domain. Use this to show that $\coprod_i Y_i \to X$ is a resolution of $X$.
3. Use the table of the second level to list the sub-targets that are open and that the main arrow needs for $n = 4$.

### Status

- The second level and the arrows are a summary of the chapters that treat them.
- Theorem 0.3.2 is proved here and in Lean, in Release 0.10.31.
- Example 0.3.3 is an elementary count.
- That the degree $p$ step is the common bottleneck of the routes is a judgement of the project, not a theorem.

### Notes and references

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Cited: Theorem 1.5, the complete part of the cells.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Cited: Theorem 1.3.2, used in the sandwich G2.3.
