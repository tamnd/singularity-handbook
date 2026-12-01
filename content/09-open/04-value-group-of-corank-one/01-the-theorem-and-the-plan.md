---
title: The theorem and the plan
nodes: []
sources: [KK09, KK05, Kap42, Kuh10, Kuh-book, Ful93, Har, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The theorem and the plan

This section states the main theorem of the chapter, Theorem 4.1.1, and two further forms of it, Theorems 4.1.2 and 4.1.3. It reduces Theorem 4.1.1 to Theorem 4.1.3 (Lemma 4.1.4). It then gives the plan of the proof, the dependence of its parts, and the complete list of the input that the chapter quotes. The proofs of Theorems 4.1.2 and 4.1.3 are in Sections 4.5 and 4.6. They use Theorem 4.4.4 of Section 4.4.

### The theorem

**Theorem 4.1.1 (a value group of corank one).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $F|k$ be a function field of transcendence degree $n$. Let $\nu$ be a valuation of $F|k$ of rank one, with residue field $k$ and with a value group isomorphic to $\mathbb{Z}^{n-1}$. Then $F$ has the property M (Definition 3.45.3), and $\nu$ has local uniformization on $F$.

Status: a result of this project with cited input (Theorem 4.4.4; Volume 5, Corollary 4.5.6, with [Kap42, Theorem 3] and [Kuh10, Theorem 1.1]; in the first route Theorems 3.47.2 and 3.52.13; in the second route Volume 5, Lemmas 2.1.2 and 2.1.4, and [Mat, Theorem 20.3]). The proof is new, and it is not yet in a journal. The last step has two routes (Remark 4.6.17). The first route uses Theorem 3.47.2. The second route (Theorem 4.6.15 and Proposition 4.6.16) does not use it. The reading status below is the one of the first route. The second route had a line by line check by its author and, for most of its steps, by one second reader of the project (Remark 4.6.17). Reading status: each step of the proof was read line by line by two readers of the project who did not write it; they found no false step; they found missing lines, and these lines are in this text; the text as one whole then had a new line by line check by two readers of the project, each on one half of the chapter; they found no false step; they found hypotheses that did not agree with their use, missing lines and one statement with too little credit to Kuhlmann and Vlahu, and these repairs are in this text; an outside expert has not read the proof; it is not in a journal. Until an outside reading, the reader must treat Theorem 4.1.1 as a claim with a written proof and not as an accepted theorem.

This statement is not in Lean.

Local uniformization is meant in the sense of Volume 3, Definition 4.1.1. Lemma 3.45.6 gives it from the property M. A valuation of $F|k$ is trivial on $k$. The value group of $\nu$ has the rational rank $n - 1$. The largest possible rational rank is $n$, and a valuation with the rational rank $n$ and the residue field $k$ is an Abhyankar valuation. So the valuations of Theorem 4.1.1 are one step away from the Abhyankar valuations, and this is the sense of the words "corank one". The rank is one, so $\Gamma \ne 0$ and $n \ge 2$.

The next two theorems are the forms that the proof uses. We write $x = (x_1, \dots, x_m)$, $K = k(x)$, and $K^h$ for a henselization of $K$. The distance of an element $u$ to a field $E$ is $\mathrm{dist}(u, E) = \sup\{\nu(u - c) : c \in E\}$, a real number or $\infty$. A good ring is in the sense of Definition 3.50.1.

**Theorem 4.1.2 (the henselian rational form).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $m \ge 2$. Let $\nu$ be a valuation of $k(x_1, \dots, x_m)$ that is trivial on $k$ and has real values, such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. Let $K^h = k(x)^h$. Let $t$ be transcendental over $K^h$, with $K^h(t)|K^h$ immediate and $\mathrm{dist}(t, K^h) < \infty$. Let $F$ be a finite separable extension of $k(x, t)$, with an extension of $\nu$ such that $F|k(x, t)$ is immediate. Then:

1. There is $V \in F^h$, transcendental over $k(x)$, with $F^h = k(x, V)^h$ and $\mathrm{dist}(V, k(x)) < \infty$.
2. $((V, x), \nu)$ is analytically bounded on $k(x, V)$ (Definition 3.52.3).
3. M($F$) holds, $F$ has a good ring, and $\nu$ has local uniformization on $F$.

Status: a result of this project with cited input (Theorem 4.4.4; Theorem 3.52.6; Lemma 3.52.12; Volume 5, Corollary 4.5.6; for part 3 in the first route Theorems 3.47.2 and 3.52.13, and in the second route Theorem 4.6.15 with [Mat, Theorem 20.3]). The proof is new, and it is not yet in a journal. Part 3 has two routes. The first route uses Theorem 3.47.2. The second route (Theorem 4.6.15) does not use it. The reading status below is the one of the first route. The second route had a line by line check by its author and, for most of its steps, by one second reader of the project (Remark 4.6.17). Reading status: each step of the proof was read line by line by two readers of the project who did not write it; they found no false step; they found missing lines, and these lines are in this text; the text as one whole then had a new line by line check by two readers of the project, each on one half of the chapter; they found no false step; they found hypotheses that did not agree with their use, missing lines and one statement with too little credit to Kuhlmann and Vlahu, and these repairs are in this text; an outside expert has not read the proof; it is not in a journal. Until an outside reading, the reader must treat Theorem 4.1.1 as a claim with a written proof and not as an accepted theorem.

This statement is not in Lean.

The hypotheses on $t$ depend only on the valued field $(k(x, t), \nu)$. The element $t$ is transcendental over $K^h$ if and only if it is transcendental over $k(x)$, because $K^h|k(x)$ is algebraic. The extension $K^h(t)|K^h$ is immediate if and only if $k(x, t)|k(x)$ is immediate, because $k(x, t) \subseteq K^h(t) \subseteq k(x, t)^h$ and a henselization is immediate. Lemma 4.5.1 gives $\mathrm{dist}(t, K^h) = \mathrm{dist}(t, k(x))$.

**Theorem 4.1.3 (the form M).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $m \ge 1$. Let $(F, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_kF = m + 1$, with a valuation of rank one, a finitely generated value group of rational rank $m$, and the residue field $k$. Then M($F$) holds, $F$ has a good ring, and $\nu$ has local uniformization on $F$.

Status: a result of this project with cited input (Theorem 4.1.2; Propositions 3.50.7, 3.55.3 and 3.55.7; or, in the second route, Proposition 4.6.16 in the place of Proposition 3.50.7 and Proposition 3.55.3, part 4). The proof is new, and it is not yet in a journal. The case where the element $t$ of the proof has an infinite distance is Proposition 3.55.3, and local uniformization in that case is known [KK09, Theorem 1.5]. The first route uses Theorem 3.47.2, through Proposition 3.50.7. The second route (Theorem 4.6.15 and Proposition 4.6.16) does not use it. The reading status below is the one of the first route. The second route had a line by line check by its author and, for most of its steps, by one second reader of the project. Proposition 4.6.16 and Lemma 4.6.10 have no second reader yet (Remark 4.6.17). Reading status: each step of the proof was read line by line by two readers of the project who did not write it; they found no false step; they found missing lines, and these lines are in this text; the text as one whole then had a new line by line check by two readers of the project, each on one half of the chapter; they found no false step; they found hypotheses that did not agree with their use, missing lines and one statement with too little credit to Kuhlmann and Vlahu, and these repairs are in this text; an outside expert has not read the proof; it is not in a journal. Until an outside reading, the reader must treat Theorem 4.1.1 as a claim with a written proof and not as an accepted theorem.

This statement is not in Lean.

**Lemma 4.1.4 (the reduction).** Let $n \ge 1$. Theorem 4.1.3 for $m = n - 1$ gives Theorem 4.1.1 for $n$.

Status: elementary. We give the proof.

This statement is not in Lean.

*Proof.* Let $(F, \nu)$ be as in Theorem 4.1.1. The valuation has rank one, so it is not trivial, and its value group $\Gamma_F$ is not $0$. So $n - 1 \ge 1$. Put $m = n - 1$. Then $\operatorname{trdeg}_kF = m + 1$, and $\Gamma_F \cong \mathbb{Z}^m$ is finitely generated of rational rank $m$. The residue field is $k$. So $(F, \nu)$ satisfies the hypotheses of Theorem 4.1.3, which gives M($F$) and local uniformization. $\square$

**Remark 4.1.5 (the place of the theorem in Section 2.7).** Let $n = 4$. Then the valuations of Theorem 4.1.1 have rank one, rational rank 3, residue field $k$ and value group $\mathbb{Z}^3$. This is the cell $(3, 1)$ with $\mathbb{Z}^3$ of the table of Section 2.7. The table splits this cell into the complete case, which is known by Theorem 2.7.7 [KK09, Theorem 1.5], and the case of a finite distance, which is kernel K1 (Conjecture 2.7.10). So, for $n = 4$, Theorem 4.1.1 is a claim on one cell of the table, and its case of a finite distance is a claim on kernel K1. This chapter does not change the status of Conjecture 2.7.10 in Section 2.7, because its proof has had no outside reading. The other cells of the table, with kernels K2 and K3 (Conjectures 2.7.11 and 2.7.12), are not treated here, and the patching statement of Section 2.9 is not treated here. Local uniformization does not give resolution (Section 2.9). So the chapter does not solve the open problem $\mathrm{Res}(p, 4)$. For $n = 3$ the same cell is the cell $(2, 1)$ with $\mathbb{Z}^2$, and local uniformization there is known by the theorem of Cossart and Piltant (Volume 3, Theorem 4.1.5). Section 4.7 uses this case as a test bed.

### The plan

The proof has five steps. The base of each step is a henselian monomial base: the henselization $k(z)^h$ of a rational function field $k(z_1, \dots, z_m)$ with a monomial valuation whose values $\nu(z_i)$ are linearly independent over $\mathbb{Q}$.

Step 1 (one defect step, Section 4.5). Theorem 4.4.4 says: one Artin-Schreier defect step over $K^h(t)^h$ is again of the form $K^h(t')^h$, with a new generator $t'$ of finite distance. Proposition 4.5.12 moves this statement to each henselian monomial base and to each generator of finite distance, by an embedding into a field of Hahn series.

Step 2 (the chain, Section 4.5). The finite extension $F^h|k(x, t)^h$ splits into a tame part and a chain of Artin-Schreier defect steps. For this we change the base: $K^h$ becomes $K' = k(y)^h$ with $y_i^{n_0} = x_i$ and $p \nmid n_0$. Step 1, applied to each step of the chain, gives $F^h(y) = K'(W)^h$ (Proposition 4.5.14).

Step 3 (the tame descent, Section 4.6). We go back from $K'$ to $K^h$. The Galois group of $K'|K^h$ acts on $F^h(y)$, and a grading by its characters gives $V \in F^h$ with $F^h = K^h(V)^h$ and $\mathrm{dist}(V, K^h) < \infty$ (Proposition 4.6.2). Without the formula for the distance, this is a case of [KV, Theorem 14.5] of Kuhlmann and Vlahu (item 7 below).

Step 4 (the analytic bound, Section 4.6). The pair $(V, x)$ is analytically bounded. Then Theorem 3.52.13 of the handbook gives M($F$), a good ring and local uniformization (Proposition 4.6.4). This proves Theorem 4.1.2. This is the first route, and it uses Theorem 3.47.2. The second route takes a perturbation $V_0 \in F$ of $V$, a rational chart of $k(x, V_0)$ and an explicit étale lift to $F$ (Theorem 4.6.15). It gives part 3 of Theorem 4.1.2 without Theorem 3.47.2.

Step 5 (the form M, Section 4.6). Proposition 3.55.7 gives a field $k(x, t) \subseteq F$ of the right kind. If $t$ has an infinite distance to $k(x)$, Proposition 3.55.3 applies, or Proposition 4.6.16 in the second route. If the distance is finite, then $m \ge 2$, and Theorem 4.1.2 applies. This proves Theorem 4.1.3, and Lemma 4.1.4 gives Theorem 4.1.1.

### The dependence of the parts

An arrow "X from Y" means that the proof of X uses Y.

- Lemma 4.5.1 (density) from Section 3.52 and the facts (a) and (b) of Section 3.45.
- Lemma 4.5.2 (no largest approximation) from Volume 5, Lemma 4.5.7, or from a direct argument.
- Lemma 4.5.3 (a sequence in $k(z)$) from Lemmas 4.5.1 and 4.5.2 and Volume 5, Corollary 4.5.6, or Proposition 4.2.41 in its place.
- Lemma 4.5.4 (the Kummer extension of the base) from the fundamental inequality.
- Lemma 4.5.5 (cosets) from Lemma 4.5.4.
- Lemma 4.5.6 (stable values) from Lemma 4.5.3 and Lemma 3.54.2, or from Proposition 4.2.41, part 1.
- Volume 9, Lemma 4.5.7 (Taylor value and distance) from Lemma 4.5.6.
- Lemma 4.5.8 (density of $B[W]$) from Lemma 4.5.1.
- Lemma 4.5.9 (perturbation) from Lemma 4.5.3, Lemma 3.52.12, Theorem 3.52.6 and Lemma 3.52.1. It needs $m \ge 2$.
- Lemma 4.5.10 (the swap) from Lemmas 4.5.6 and 4.5.7 and Krasner's lemma.
- Lemma 4.5.11 ($J = 1$ for two coordinates) from Lemmas 4.5.6, 4.5.7 and 4.5.8.
- Proposition 4.5.12 (one defect step) from Theorem 4.4.4, Lemmas 4.5.1 and 4.5.3, Volume 5, Corollary 4.5.6, and Lemmas 3.54.2 and 3.52.1.
- Proposition 4.5.14 (the chain) from Proposition 4.5.12, Lemmas 4.5.4 and 4.5.5, and the standard facts (St1) to (St6) of Section 4.5. The fact (St1) is Lemma 4.5.16.
- Lemma 4.5.18 (perturbation without analytic bounds) from Lemmas 4.5.2, 4.5.3, 4.5.6 and 4.5.8, Volume 9, Lemma 4.5.7, Lemmas 3.52.1 and 3.54.2, and Section 3.45, facts (a) to (c). It does not need $m \ge 2$, Theorem 3.52.6 or Lemma 3.52.12.
- Proposition 4.6.2 (the tame descent) from Lemmas 4.5.4, 4.5.5, 4.5.7 to 4.5.11 and Lemma 4.6.1. Through Lemma 4.5.9 it needs $m \ge 2$. With Lemma 4.5.18 in the place of Lemma 4.5.9 it does not.
- Proposition 4.6.4 (the analytic bound) from Proposition 4.6.2, Lemmas 4.5.1 and 4.5.3, Lemma 3.52.12 and Theorem 3.52.13, and through Theorem 3.52.13 from Lemma 3.45.5, Theorem 3.52.6, Proposition 3.50.7, Theorem 3.47.2, Lemma 3.45.8 and Lemma 3.45.6. Only its part 4, paragraph (5), uses Theorem 3.47.2. This is the first route.
- Lemma 4.6.10 (a chart of a monomial field) from Volume 5, Lemmas 2.1.2 and 2.1.4. Lemma 4.6.11 (M from finite sets) from Definition 3.45.3.
- Lemma 4.6.12 (one point for finitely many polynomials) from Lemmas 4.5.1, 4.5.2 and 4.5.6 and Volume 9, Lemma 4.5.7.
- Proposition 4.6.13 (a rational chart for a coordinate) from Lemmas 4.6.10 to 4.6.12.
- Lemma 4.6.14 (an explicit étale lift) from Section 3.45, fact (a), and [Mat, Theorem 20.3].
- Theorem 4.6.15 (the second route for a finite distance) from Propositions 4.6.2 and 4.6.4, parts 1 and 2, Lemma 4.5.9 or Lemma 4.5.18, Lemma 3.52.1, Lemmas 4.6.11 and 4.6.14, Proposition 4.6.13 and Lemma 3.45.6. It does not use Theorem 3.47.2.
- Proposition 4.6.16 (the second route for an infinite distance) from Propositions 3.55.3, parts 1 to 3, and 3.45.10, Lemmas 3.45.6, 3.45.8 and 3.50.6, and Lemmas 4.6.10 and 4.6.11. It does not use Theorem 3.47.2.
- Theorem 4.1.2 from Propositions 4.5.14, 4.6.2 and 4.6.4, or, for part 3, from Theorem 4.6.15.
- Theorem 4.1.3 from Theorem 4.1.2, Propositions 3.55.3, 3.55.7 and 3.50.7, and Lemma 4.5.2, or with Proposition 4.6.16 in the place of Propositions 3.55.3, part 4, and 3.50.7.
- Theorem 4.1.1 from Theorem 4.1.3 and Lemma 4.1.4.

In one line: Theorem 4.4.4 gives Proposition 4.5.12; with the base change it gives Proposition 4.5.14; the tame descent gives Proposition 4.6.2; the analytic bound and Theorem 3.52.13 give Theorem 4.1.2 (the first route), or Theorem 4.6.15 gives its part 3 (the second route); Propositions 3.55.3 and 3.55.7, or Proposition 4.6.16, give Theorem 4.1.3; and Lemma 4.1.4 gives Theorem 4.1.1.

### The quoted input of the chapter

This list has each result that the chapter uses without a proof in the chapter. Each item says whether the project compared the statement with its source text. "Compared with the source" means that the statement was read in the source and compared with the form used here. "Not compared" means that it was not.

1. Theorem 4.4.4 of Section 4.4. Sections 4.2 to 4.4 prove it. Its quoted input is Theorems 4.2.5 to 4.2.11, with the theorem of Lucas in Lemma 4.2.13. F.-V. Kuhlmann, "The defect", Theorems 2.3 and 5.1, and [Kuh10, Theorem 1.1] (Theorem 4.2.5): compared with the source (the arXiv texts). Kaplansky [Kap42, Theorem 3] (Theorem 4.2.6): not compared; it was checked only through secondary sources. The theorem of Krull that a Hahn field is maximal, and so henselian (Theorem 4.2.7): not compared. Hensel's lemma (Theorem 4.2.8), Krasner's lemma (Theorem 4.2.9), the fundamental inequality (Theorem 4.2.10), the standard facts on henselizations (Theorem 4.2.11) and the theorem of Lucas: standard; the section numbers in the textbooks were not compared. Remark 4.2.42 and Proposition 4.2.41 give a route through Sections 4.2 to 4.5 without [Kap42, Theorem 3]. Corollary 4.2.37 gives the main ends of Theorems 4.4.2 and 4.4.4 with finite sums and no quoted theorem other than Theorem 4.2.11.
2. Theorem 3.47.2, part 3 (the property M in Setting RF), through Proposition 3.50.7 and Theorem 3.52.13. In the first route, the last step of the case of a finite distance uses Theorem 3.47.2, part 3, for a field $E' = k(x', t')$ in case (b) at level 0, with a bounded plateau when $V \in F$ (as in both examples of Section 4.7). This case is not covered by [KK09, Theorem 1.5]: that theorem asks that the field lies in the completion of a subfunction field on which the place is an Abhyankar place, and Section 3.47 states that for this reason it covers case (b) at level 0 only with an unbounded plateau. The theorem [KK05, Theorem 1.1] is about the Abhyankar case. The lemma [KK09, Lemma 3.9] treats the step in another language (Remark 3.58.10). Section 4.6 gives the details (Remark 4.6.5). For case (b) at level 0 the handbook has two proofs that do not depend on each other: Proposition 3.47.8, and Theorem 3.58.7 with Remark 3.58.10. The second proof takes the property M of the base $k(x')$ from Theorem 3.47.2 in case V (Remark 4.6.5). An outside expert has not read either proof. So the first route depends on Theorem 3.47.2, and through it on Sections 3.45 and 3.46. These sections had one line by line check inside the project, with no gap found, and no outside reading. The second route (Theorem 4.6.15 and Proposition 4.6.16) does not use Theorem 3.47.2, Proposition 3.50.7 or Theorem 3.52.13 (Remark 4.6.17). The cited input of Theorem 3.47.2 ([Kuh10, Theorem 1.1], the chains of MacLane and Vaquié after Nart, Section 7 of the paper of Nart and Novacoski, [Ful93, Section 2.6] and [Har, Chapter I, Theorem 1.8A]) was not compared by this chapter.
3. Sections 3.45, 3.50, 3.52, 3.54 and 3.55 of the handbook: facts (a) and (b) of Section 3.45, Definition 3.45.3 and Lemmas 3.45.5, 3.45.6 and 3.45.8 and Proposition 3.45.10; Definitions 3.46.1 and 3.50.1, Lemma 3.50.6 and Proposition 3.50.7; Lemmas 3.52.1, 3.52.4, 3.52.11 and 3.52.12, Definition 3.52.3 and Theorems 3.52.6 and 3.52.13; Lemmas 3.54.1, 3.54.2, 3.54.6 and 3.54.10; Propositions 3.55.3 and 3.55.7. These are results of this project. Lemma 3.50.6 uses [Ful93, Section 2.6] through Lemma 3.50.2. The second route uses Proposition 3.45.10 and Lemma 3.50.6 in Proposition 4.6.16, Volume 5, Lemmas 2.1.2 and 2.1.4 (item 4) in Lemma 4.6.10, and [Mat, Theorem 20.3] (item 8) in Lemma 4.6.14. The proofs of Theorem 3.52.6 and Lemma 3.52.12 were read line by line in the project, with no fault found.
4. Volume 5: Corollary 4.5.6 (the henselization of a monomial field is defectless and algebraically maximal, and each pseudo Cauchy sequence in it with no limit is of transcendental type), with its inputs Theorem 4.5.3 ([Kap42, Theorem 3]), Theorem 4.5.4 ([Kuh10, Theorem 1.1]) and Lemma 4.5.5 ([Kuh-book]); Volume 5, Lemma 4.5.7; Lemma 4.7.1; Lemma 4.10.1 (Krasner's lemma); Lemmas 2.1.2 and 2.1.4 (a chart of a monomial field), in Lemma 4.6.10. [Kuh10, Theorem 1.1]: compared with the source. [Kap42, Theorem 3]: not compared. [Kuh-book]: not compared. Proposition 4.2.41 can replace Corollary 4.5.6 in Lemmas 4.5.3 and 4.5.6.
5. The standard facts (St1) to (St6) of Section 4.5: ramification theory over a henselian field with an algebraically closed residue field, Kummer theory, the theorem of Artin and Schreier, Hensel's lemma for roots of $1$-units, a chain of subgroups in a $p$-group (the proof is given), and the fundamental inequality. Lemma 4.5.16 proves (St1). Not compared: they are standard, and the section numbers in the textbooks were not compared.
6. The known case. If the element $t$ of Theorem 4.1.3 has an infinite distance to $k(x)$, then $F$ lies in the completion of the Abhyankar field $k(x)$, and local uniformization is a theorem of Knaf and Kuhlmann [KK09, Theorem 1.5] (Theorem 2.7.7): compared with the source. It gives local uniformization and not the property M. The chapter uses Proposition 3.55.3 in this case, or Proposition 4.6.16 in the second route. The Abhyankar case is [KK05, Theorem 1.1]: compared with the source. The chapter does not use it.
7. The published source of Step 3, not used in the proof: [HR] F.-V. Kuhlmann, "Elimination of ramification II: henselian rationality", Israel J. Math. 234 (2019), arXiv 1701.05508, Theorem 1.4, by F.-V. Kuhlmann alone. Its proof reduces to Theorem 14.5 of [KV], F.-V. Kuhlmann and I. Vlahu, "The relative approximation degree in valued function fields", Math. Z. 276 (2014), arXiv 1304.0200. Proposition 4.6.2, without the formula for the distance, is the case $K = K^h$, $L = K'$ of [KV, Theorem 14.5] (Remark 4.6.3 (2)). The statements of [HR, Theorem 1.4] and [KV, Theorem 14.5]: compared with the source. The project compared the hypotheses of [KV, Theorem 14.5] with the present setting (Remark 4.6.3 (2)). It did not check the proof of that theorem line by line. The chapter gives its own proof of Proposition 4.6.2.
8. [Mat, Theorem 20.3]: a regular local ring is a unique factorization domain. Used in Lemma 4.6.14, in the second route. Standard; the theorem number was not compared.

### What this section does not prove

- Local uniformization in characteristic $p$ in dimension 4 or more is open in general. This section does not prove it.
- The chapter treats one class of valuations: rank one, residue field $k$, and a value group $\mathbb{Z}^{n-1}$ of rational rank $n - 1$.
- Local uniformization does not give resolution of singularities (Section 2.9). The chapter proves nothing on resolution.
- This section proves only Lemma 4.1.4. The proofs of Theorems 4.1.1 to 4.1.3 are in Sections 4.2 to 4.6.

### Status

- Theorems 4.1.1, 4.1.2 and 4.1.3 are results of this project. The proofs are new, and they are not yet in a journal.
- Reading status: each step of the proof was read line by line by two readers of the project who did not write it; they found no false step; they found missing lines, and these lines are in this text; the text as one whole then had a new line by line check by two readers of the project, each on one half of the chapter; they found no false step; they found hypotheses that did not agree with their use, missing lines and one statement with too little credit to Kuhlmann and Vlahu, and these repairs are in this text; an outside expert has not read the proof; it is not in a journal. Until an outside reading, the reader must treat Theorem 4.1.1 as a claim with a written proof and not as an accepted theorem.
- In the first route, the last step of the case of a finite distance uses Theorem 3.47.2, part 3, for $E' = k(x', t')$ in case (b) at level 0, with a bounded plateau when $V \in F$. This case is not covered by [KK09, Theorem 1.5]. Theorem 3.58.7 gives a second proof of the property M in this case (Remark 3.58.10), and [KK09, Lemma 3.9] treats the step in another language. So the first route depends on Theorem 3.47.2, and through it on Sections 3.45 and 3.46. These sections had one line by line check inside the project, with no gap found, and no outside reading. The second route (Theorem 4.6.15 and Proposition 4.6.16) does not use Theorem 3.47.2. It has had fewer readings than the first route (Remark 4.6.17).
- Lemma 4.1.4 is elementary.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The question of henselian rationality, which is the core of Step 3, is due to F.-V. Kuhlmann. Proposition 4.6.2, without the formula for the distance, is a case of [KV, Theorem 14.5] of Kuhlmann and Vlahu, and the chapter adds the explicit element $V$ and the formula for the distance (Remark 4.6.3 (2)). The method of Steps 1 and 2 follows the method of Sections 3.52 to 3.54.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5 (Theorem 2.7.7), the known case of an infinite distance.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Used: Theorem 1.1, for comparison only.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through Volume 5, Corollary 4.5.6, and in Theorem 4.2.6. Remark 4.2.42 and Proposition 4.2.41 give a route without it.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, in Theorem 4.2.5 and Lemma 4.2.40, through Volume 5, Corollary 4.5.6, and in the first route through Theorem 3.47.2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Volume 5, Lemma 4.5.5.
- [Ful93] W. Fulton, Introduction to Toric Varieties. Used: Section 2.6, inside the proof of Theorem 3.47.2, and through Lemma 3.50.2 in Lemma 3.50.6, in the second route.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter I, Theorem 1.8A, inside the proof of Theorem 3.47.2.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 20.3 (a regular local ring is a unique factorization domain), in Lemma 4.6.14.
- F.-V. Kuhlmann, The defect, arXiv 1004.2135. Used: Theorems 2.3 and 5.1, in Sections 4.2 and 4.3.
- F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Theorem 1.4 is deduced from [KV, Theorem 14.5], and it gives the henselian rationality of Step 3 in a related setting. Not used in the proof.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Theorem 14.5 contains Proposition 4.6.2 without the formula for the distance (Remark 4.6.3 (2)). Not used in the proof.
