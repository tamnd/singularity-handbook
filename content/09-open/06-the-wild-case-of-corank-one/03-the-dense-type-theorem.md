---
title: The dense type theorem
nodes: []
sources: [KK09, Kuh-book, Mat, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The dense type theorem

This section proves the main theorem of the chapter, Theorem 6.3.3. Let the completion $\hat F$ be finite and separable over a base $P_{x,S}$ of Section 6.2. Then a general element $t'$ of $F$ gives $F \subseteq k(x, t')^h$. So HR($F$) holds, and M($F$) follows from Proposition 3.50.7. The core of the proof is Lemma 6.2.3: the closure of $k(x, t')$ has finite index in $\hat F$ and contains a $p$-basis of $\hat F$, so it contains all the $p$-power roots of the $x_i$, $i \in S$. Three corollaries treat a field $E = k(x, t)$ that is dense in a base: its elements that are algebraic over $E$ (Corollary 6.3.5), its Artin-Schreier steps (Corollary 6.3.6) and its finite separable extensions (Corollary 6.3.7).

### The hypothesis

**Definition 6.3.1 (Hypothesis (H) and the dense type).** Let $(F, \nu)$ be a valued field over $k$ of rank one, let $x = (x_1, \dots, x_m) \in F^m$ have values that are linearly independent over $\mathbb{Q}$, and let $S \subseteq \{1, \dots, m\}$. Hypothesis (H$_{x,S}$) is this pair of conditions.

- (a) For each $i \in S$ and each $n \ge 0$, the field $\hat F$ contains $x_i^{1/p^n}$.
- (b) Let $P = P_{x,S}$ be the closure in $\hat F$ of $k(x_i^{1/p^n}, x_j : i \in S, j \notin S, n \ge 0)$. Then $\hat F | P$ is finite and separable.

A field $(F, \nu)$ in the Setting is of *dense type* if there are $x$ and $S$ with (a) such that $\hat F | P_{x,S}$ is finite. It is of *separable dense type* if there are $x$ and $S$ such that (H$_{x,S}$) holds and $x$ is $p$-independent in $F$.

**Lemma 6.3.2 (the $p$-basis of the completion).** Let $k$ be perfect, and assume (H$_{x,S}$). Then $\{x_j : j \notin S\}$ is a $p$-basis of $\hat F$, and $[\hat F : \hat F^p] = p^{m - |S|}$.

Status: elementary. We give the proof, and we do not claim it as a result of the project.

This statement is not in Lean.

*Proof.* By Lemma 6.2.6, part 3, the set $\{x_j : j \notin S\}$ is a $p$-basis of $P$. By part (b) of (H$_{x,S}$) and Lemma 6.2.2 it is a $p$-basis of $\hat F$. $\square$

### The theorem

**Theorem 6.3.3 (the dense type theorem).** Let $k$ be an infinite perfect field of characteristic $p$. Let $F$ be a finitely generated field over $k$ with $\operatorname{trdeg}_kF = m + 1$, and let $\nu$ be a valuation of $F$ of rank one. Let $x \in F^m$ have values that are linearly independent over $\mathbb{Q}$, let $x$ be $p$-independent in $F$, and assume (H$_{x,S}$) for some $S \subseteq \{1, \dots, m\}$. Then:

1. For each $t' \in F$ that is transcendental over $k(x)$, the closure $C_{t'}$ of $k(x, t')$ in $\hat F$ contains $P_{x,S}$, and $\hat F$ is finite over $C_{t'}$.
2. There are finitely many proper subfields $M_1, \dots, M_r$ of $F$, each containing $k$, such that each $t' \in F \setminus (F^p(x) \cup M_1 \cup \dots \cup M_r)$ has these properties: $k(x, t')$ is dense in $F$, $F | k(x, t')$ is finite and separable, and there is an embedding of $F$ in $k(x, t')^h$ over $k(x, t')$ that respects the valuations. Such elements $t'$ exist.
3. If $k$ is algebraically closed, then $(F, \nu)$ is in the Setting, and HR($F$) holds with the given $x$ and each $t'$ as in part 2.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after one repair (the hypothesis that $k$ is infinite, which part 2 needs). No outside expert has read it. The project does not know a source for the statement in this form, and this was not checked against the literature in full.

This statement is not in Lean.

*Proof.* Put $P = P_{x,S}$.

(1) Let $F' = k(x, t')$ and $C = C_{t'}$. The field $F'$ has the transcendence degree $m + 1$, so $F | F'$ is algebraic, and it is finitely generated, so it is finite: $F = F'(a_1, \dots, a_r)$. The field $C(a_1, \dots, a_r)$ is finite over the complete field $C$, so by (F1) it is complete and closed in $\hat F$. It contains $F$, and $F$ is dense in $\hat F$. So $\hat F = C(a_1, \dots, a_r)$, and $[\hat F : C]$ is finite. The set $B = \{x_j : j \notin S\}$ lies in $k(x) \subseteq C$, and it is a $p$-basis of $\hat F$ by Lemma 6.3.2. For $i \in S$ we have $x_i \in C$ and $x_i^{1/p^n} \in \hat F$ by part (a) of (H$_{x,S}$). Lemma 6.2.3, part 3, with $L = \hat F$ gives $x_i^{1/p^n} \in C$ for each $n$. So $C$ contains $k(x_i^{1/p^n}, x_j : i \in S, j \notin S, n \ge 0)$, and $C$ is closed, so $C \supseteq P$.

(2) The extension $\hat F | P$ is finite and separable, so it has finitely many intermediate fields. Let $\hat M_1, \dots, \hat M_r$ be the intermediate fields other than $\hat F$, and put $M_i = F \cap \hat M_i$. Each $\hat M_i$ is finite over the complete field $P$, so it is closed in $\hat F$ by (F1). If $F \subseteq \hat M_i$, then the closure $\hat F$ of $F$ lies in $\hat M_i$, which is false. So $M_i \ne F$. By (F3), $[F : F^p] = p^{m+1}$, and $[F^p(x) : F^p] = p^m$, because $x$ is $p$-independent. So $F^p(x) \ne F$. All these subfields contain $k$, because $k = k^p \subseteq F^p$ and $k \subseteq P$. They are proper $k$-subspaces of the $k$-vector space $F$, and $k$ is infinite, so by Lemma 6.2.5 their union is not $F$. Let $t'$ be an element of $F$ outside the union.

Since $t' \notin F^p(x)$ and $(t')^p \in F^p$, we get $[F^p(x, t') : F^p(x)] = p$, so $[F^p(x, t') : F^p] = p^{m+1}$, and $F = F^p(x, t')$. By (F3), $(x, t')$ is a $p$-basis and a separating transcendence basis of $F$. So $t'$ is transcendental over $k(x)$, and $F | k(x, t')$ is finite and separable. By part 1, $C_{t'}$ is an intermediate field of $\hat F | P$. It contains $t'$, and $t' \notin \hat M_i$ for each $i$, because $t' \in F$ and $t' \notin M_i$. So $C_{t'} = \hat F$, and $k(x, t')$ is dense in $\hat F$, so in $F$. Now (F2) gives an embedding of $F$ in $k(x, t')^h$ over $k(x, t')$ that respects the valuations.

(3) The field $\hat F$ is finite over $P$. By Lemma 6.2.6, part 2, $\Gamma_P = \Gamma_S$, and the residue field of $P$ is $k$. By (F4), $\Gamma_F/\Gamma_S$ is finite and the residue field of $F$ is finite over $k$. So $\Gamma_F$ has the rational rank $m$, and the residue field is $k$, because $k$ is algebraically closed. So $(F, \nu)$ is in the Setting. Part 2 gives statement 3 of Proposition 3.50.7 with $x$ and $t'$. $\square$

### Where each hypothesis is used

- Finite, in part (b) of (H$_{x,S}$): for the finitely many intermediate fields in part 2, and for Lemma 6.2.1 inside Lemma 6.2.3.
- Separable, in part (b): for the $p$-basis of $\hat F$ (Lemma 6.3.2), and for the finitely many intermediate fields.
- The $p$-independence of $x$ in $F$: for an element $t'$ with $F | k(x, t')$ separable, which (F2) needs.
- The independence of the values of $x$: for Lemma 6.2.6, for the transcendence degree of $k(x, t')$ in part 1, and for HR($F$).
- The infinite field $k$: for Lemma 6.2.5 in part 2.
- No hypothesis on the residue field, and no hypothesis on $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$, is used in parts 1 and 2.

**Corollary 6.3.4 (the property M for the dense type).** In Theorem 6.3.3, let $k$ be algebraically closed. Then M($F$) holds, $F$ has a good ring, and $\nu$ has local uniformization on $F$.

Status: a claim with a written proof, with quoted input of the project: Proposition 3.50.7 and, through it, Theorem 3.47.2, part 3, and Lemma 3.45.8. When $S \ne \emptyset$, the proof uses Theorem 3.47.2 in case (a). The project knows no literature support for this case. It had one line by line check inside the project, and no outside reading.

This statement is not in Lean.

*Proof.* By Theorem 6.3.3, part 3, $(F, \nu)$ is in the Setting and statement 3 of Proposition 3.50.7 holds. Proposition 3.50.7 gives statements 1 and 2, and local uniformization. Its proof applies Theorem 3.47.2, part 3, to the field $k(x, t')$ with the restricted valuation, which is in Setting RF, and then Lemma 3.45.8. The field $k(x, t')$ is dense in $F$, so its value group is $\Gamma_F$ by (F4). When $S \ne \emptyset$, the group $\Gamma_S$ is not finitely generated, and $\Gamma_F \supseteq \Gamma_S$ is not finitely generated either, because a subgroup of a finitely generated abelian group is finitely generated. Then Theorem 3.47.2 is used in case (a). $\square$

When $S = \emptyset$, the group $\Gamma_F$ contains $\Gamma_0$ with a finite index, so it is finitely generated, and $s = m$. So in the wild case $s < m$ each field of separable dense type has $S \ne \emptyset$ (see also Lemma 6.5.4), and Corollary 6.3.4 depends on case (a) of Theorem 3.47.2.

### A dense base field

In the rest of this section, $\gamma_1, \dots, \gamma_m$ are real numbers that are linearly independent over $\mathbb{Q}$, $S \subseteq \{1, \dots, m\}$, and $P = \Sigma_S$ is the field of Lemma 6.2.6, with the elements $x_1, \dots, x_m$, $\nu(x_i) = \gamma_i$. By (F5) the field $P$ is henselian, so $h_P(E)$ is defined for each subfield $E$.

**Corollary 6.3.5 (density for an algebraic element).** Let $t \in P$ be transcendental over $k(x)$, and assume that $E = k(x, t)$ is dense in $P$. Let $h \in P$ be algebraic over $E$ and transcendental over $k(x)$.

1. The field $k(x, h)$ is dense in $P$.
2. If $t$ is separable over $k(x, h)$, then $E \subseteq h_P(k(x, h))$. If also $h \in h_P(E)$, then $h_P(E) = h_P(k(x, h))$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) The field $k(x, t, h)$ is algebraic over $E$, so it has the transcendence degree $m + 1$, and so has $k(x, h)$. So $t$ is algebraic over $k(x, h)$. Let $C$ be the closure of $k(x, h)$ in $P$. The field $C(t)$ is finite over $C$, so it is closed in $P$ by (F1). It contains $E$, which is dense in $P$. So $C(t) = P$, and $[P : C]$ is finite. The set $\{x_j : j \notin S\}$ lies in $C$, and it is a $p$-basis of $P$ by Lemma 6.2.6, part 3. For $i \in S$, Lemma 6.2.3, part 3, with $L = P$ gives $x_i^{1/p^n} \in C$ for each $n$. So $C$ contains $K_S$, which is dense in $P$, and $C = P$.

(2) Let $K = k(x, h)$ and $E_2 = k(x, h, t)$. The extension $E_2 | K$ is finite and separable, and $K$ is dense in $E_2$, because it is dense in $P$. By (F2) there is an embedding of $E_2$ in $K^h$ over $K$ that respects the valuations. Lemma 3.52.1, part 4, with $H = P$ gives $E_2 \subseteq h_P(K)$ and $h_P(E_2) = h_P(K)$. So $E \subseteq h_P(K)$. If $h \in h_P(E)$, then $E \subseteq E_2 = E(h) \subseteq h_P(E)$, and Lemma 3.52.1, part 2, gives $h_P(E_2) = h_P(E)$. So $h_P(E) = h_P(K)$. $\square$

No separability of $P$ over $C$ is needed in part 1: Lemma 6.2.3 needs only a $p$-basis of $P$ inside $C$, and Lemma 6.2.6 gives one.

**Corollary 6.3.6 (Artin-Schreier steps over a dense base).** Let $t \in P$ be transcendental over $k(x)$, assume that $E = k(x, t)$ is dense in $P$, and let $g \in h_P(E)$. Then there is $c \in \{0, t\}$ such that $h = g - \wp(c)$ has these properties.

1. $h$ is transcendental over $k(x)$, and $t$ is separable over $k(x, h)$.
2. $h_P(E) = h_P(k(x, h))$.
3. Let $\theta$ be a root of $X^p - X - g$ in an algebraic closure of $h_P(E)$, and let $H' = h_P(E)(\theta)$ with the unique extension of the valuation. Then $H' = h_{H'}(k(x, \theta - c))$. In short, $E^h(\theta) = k(x, \theta - c)^h$.

This holds whether the step $\wp(\theta) = g$ splits over $E^h$, ramifies, or is a defect step.

Status: a claim with a written proof. Parts 1 and 2 had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. The proof of part 1 below uses a derivation in place of the module of differentials, and the proof of part 3 below had no check by a second person. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Let $L = E(g)$. It is finite and separable over $E$, because $h_P(E) | E$ is separable algebraic. The field $E = k(x, t)$ has $E = E^p(x, t)$, because $k$ is perfect, so $(x, t)$ is a $p$-basis of $E$ by (F3). By Lemma 6.2.2 it is a $p$-basis of $L$. So $t \notin L^p(x)$, and $L = L^p(x)(t)$ with the minimal polynomial $T^p - t^p$ of $t$ over $L^p(x)$. The derivation $d/dT$ of $L^p(x)[T]$ over $L^p(x)$ maps $T^p - t^p$ to $0$, so it maps the ideal $(T^p - t^p)$ into itself. So it gives a derivation $D$ of $L$ that is $0$ on $L^p(x)$ and has $D(t) = 1$. For $c \in L$ we have $D(c^p) = pc^{p-1}D(c) = 0$, so $D(\wp(c)) = -D(c)$, and $D(g - \wp(c)) = D(g) + D(c)$. For $c = 0$ this is $D(g)$, and for $c = t$ it is $D(g) + 1$. One of the two is not $0$. Choose that $c$, and put $h = g - \wp(c) \in L$. Then $D(h) \ne 0$, so $h \notin L^p(x)$. Since $h^p \in L^p$, we get $[L^p(x, h) : L^p(x)] = p$. Also $[L^p(x) : L^p] = p^m$, because $x$ is a part of a $p$-basis. So $[L^p(x, h) : L^p] = p^{m+1} = [L : L^p]$, and $L = L^p(x, h)$. The field $L$ is finitely generated over $k$ with the transcendence degree $m + 1$. By (F3), $(x, h)$ is a separating transcendence basis of $L$. So $h$ is transcendental over $k(x)$, and $L | k(x, h)$ is finite and separable, so $t$ is separable over $k(x, h)$.

(2) The element $h$ lies in $h_P(E)$, because $g$ and $c$ do. So $h$ is algebraic over $E$. Part 1 and Corollary 6.3.5, part 2, give $h_P(E) = h_P(k(x, h))$.

(3) The field $H'$ is henselian by (F5). The field $h_P(E)$ is a henselian subfield of $H'$, and it is a henselization of $E$. So the unique embedding of $E^h$ in $H'$ over $E$ has the image $h_P(E)$, that is, $h_{H'}(E) = h_P(E)$. By part 2, $h_P(k(x, h)) = h_P(E)$, so it is a henselian subfield of $H'$, and it is a henselization of $k(x, h)$. In the same way $h_{H'}(k(x, h)) = h_P(E)$. Put $\theta' = \theta - c$. Then $\wp(\theta') = g - \wp(c) = h$, so $k(x, h) \subseteq k(x, \theta') \subseteq H'$. By Lemma 3.52.1, part 1, $h_{H'}(k(x, h)) \subseteq h_{H'}(k(x, \theta'))$. So $h_{H'}(k(x, \theta'))$ contains $h_P(E)$, and it contains $\theta = \theta' + c$, because $c \in E$. So it contains $H' = h_P(E)(\theta)$. It is a subfield of $H'$ by definition. So $h_{H'}(k(x, \theta')) = H'$. $\square$

**Corollary 6.3.7 (each finite separable extension).** Let $k$ be algebraically closed. Let $t \in P$ be transcendental over $k(x)$, and assume that $E = k(x, t)$ is dense in $P$. Let $F | E$ be a finite separable extension with an extension of $\nu$. Then (H$_{x,S}$) holds for $F$, and $x$ is $p$-independent in $F$. So Theorem 6.3.3 applies: $(F, \nu)$ is in the Setting, HR($F$) holds with the given $x$ and each $t'$ outside the finite union of Theorem 6.3.3, part 2, and Corollary 6.3.4 gives M($F$).

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it.

This statement is not in Lean.

*Proof.* The closure of $E$ in $\hat F$ is a completion of $E$. So is $P$, because $E$ is dense in $P$. So the closure of $E$ in $\hat F$ is isomorphic to $P$ over $E$ with the valuations, and we identify the two. Then $\hat F$ contains $x_i^{1/p^n}$ for $i \in S$, and the closure of $K_S$ in $\hat F$ is $P$, because $K_S$ is dense in $P$ (Lemma 6.2.6, part 1). Let $F = E(\theta)$. The field $P(\theta)$ is finite over $P$, so it is closed in $\hat F$ by (F1). It contains $F$, so $\hat F = P(\theta)$, and $\hat F | P$ is finite and separable, because $\theta$ is separable over $E$. So (H$_{x,S}$) holds. As in the proof of Corollary 6.3.6, $(x, t)$ is a $p$-basis of $E$, and by Lemma 6.2.2 it is a $p$-basis of $F$. So $x$ is $p$-independent in $F$. The field $F$ is finitely generated over $k$ with the transcendence degree $m + 1$, and the extension of $\nu$ has rank one, because $\Gamma_F/\Gamma_E$ is finite by (F4). $\square$

No tame base change and no descent is used. Each tower of Artin-Schreier steps and of tame steps over such a field $E$ is a finite separable extension, so it is a case of Corollary 6.3.7.

### The link with Problem 3.50.20

Problem 3.50.20 asks: let $E$ be in the Setting with a good ring, and let $F = E(\theta)$ with $\wp(\theta) = f \in E$ be a defect step; show that $F$ has a good ring. Let $k$ be algebraically closed, and let $E = k(x, t)$ be as in Corollary 6.3.7. Then $E$ is in Setting RF, and Theorem 3.47.2 and Proposition 3.50.7 give a good ring of $E$. Corollary 6.3.7 gives HR($F$) for each Artin-Schreier step $F = E(\theta)$, so $F$ has a good ring by Proposition 3.50.7. So the conclusion of Problem 3.50.20 holds for these fields $E$. Corollary 6.3.6 gives in addition an explicit element: for $F$ inside $H'$, the field $k(x, \theta - c)$ with $c \in \{0, t\}$ has $k(x, \theta - c) \subseteq F \subseteq k(x, \theta - c)^h$. Problem 3.50.20 stays open for the other fields $E$ in the Setting.

### What this section does not prove

- Local uniformization in characteristic $p$ in dimension 4 or more is open in general. This section does not prove it, and it does not solve Problem 6.1.2. It treats only the fields of separable dense type.
- It does not prove M($F$) without Theorem 3.47.2 for the rational field $k(x, t')$. When $S \ne \emptyset$ this is case (a) of that theorem, which has no literature support known to the project.
- It does not treat the fields of dense type for which $\hat F | P_{x,S}$ is not separable, or for which no choice of $x$ is $p$-independent in $F$.
- It does not show that a given field in the Setting is of dense type. Section 6.5 gives examples and lists what stays open.

### Status

- Theorem 6.3.3 and Corollaries 6.3.4 to 6.3.7 are claims with a written proof. Each had one line by line check inside the project by a reader of the project who did not write it, and no false step was found, except the proof of Corollary 6.3.6, part 3, which had no check by a second person. No outside expert has read them. They are not in a journal.
- Corollary 6.3.4 depends on Proposition 3.50.7 and, through it, on Theorem 3.47.2, part 3, in case (a) when $S \ne \emptyset$, and on Lemma 3.45.8. The project knows no literature support for case (a), and it had one check inside the project.
- Lemma 6.3.2 is elementary.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The proof of Theorem 6.3.3 ends with the Krasner step, Lemma 3.45.11, as the proof of [KK09, Proposition 3.11] does. The theorem [KK09, Theorem 1.5] treats a field that lies in the completion of a subfield with an Abhyankar valuation. Here the field $k(x, t')$ has the rational rank $m$ and the transcendence degree $m + 1$, so its valuation is not an Abhyankar valuation, and [KK09, Theorem 1.5] does not apply. The project does not know a source for Theorem 6.3.3 in this form, and this was not checked against the literature in full.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5 and Proposition 3.11, for comparison only.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and the fundamental inequality, through (F1), (F4) and (F5).
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through Lemma 3.55.5 and Lemma 6.2.2.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter II, Theorem 8.6A, through Lemma 3.55.5.
