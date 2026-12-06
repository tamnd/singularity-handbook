---
title: "Degree p steps and their kinds"
nodes: [SG00000010]
sources: [Kuh10b, KR23]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Degree p steps and their kinds

This section sets up the objects of target G6 in each dimension $m \ge 2$. A pair $(F, \nu)$ with a valuation of rank one and residue field $k$ is approached through a *step* $(E, t)$: a subfield $E$ of codimension one with the full value group, and an element $t$ such that $F$ lies in the henselization of $E(t)$. The step gets one of five letters $\mathrm{C}$, $\mathrm{X}$, $\mathrm{H}$, $\mathrm{D}$, $\mathrm{I}$. The letters $\mathrm{D}$ (dependent) and $\mathrm{I}$ (independent) are the steps of degree $p$, which carry the defect. Volume 9, Section 14.26, made these definitions for the test class $\mathcal{K}_3(k)$ of function fields of dimension 4. Here we check that they make sense in each dimension, we compare them with the definitions of Kuhlmann [Kuh10b, Section 4], and we give the criterion in $E$ and $t$ (Proposition 6.1.6) that the later sections use. The section has no new mathematics beyond the remark that the Volume 9 proofs do not use the dimension.

### Setting

We keep the Setting of Sections 4.1 and 5.1: $p$ is a prime, $k$ is an algebraically closed field of characteristic $p$, and for $m \ge 1$ the class $\mathcal{C}(m, k)$ is the class of the pairs $(F, \nu)$ such that $F/k$ is a function field of dimension $m$ and $\nu$ is a valuation of $F/k$ of rank one with residue field $k$. We take values in $\mathbb{R}$ and write $\Gamma = \Gamma_F$ for the value group. For $(F, \nu) \in \mathcal{C}(m, k)$ we fix an algebraic closure $\Omega_F$ of $F$ and an extension of $\nu$ to $\Omega_F$, also written $\nu$. For a subfield $L \subseteq \Omega_F$ we write $h(L)$ or $L^h$ for the henselization of $L$ inside $\Omega_F$ (Volume 9, Theorem 4.2.11). For a subset $S \subseteq \Omega_F$ and $x \in \Omega_F$ we write $\nu(x - S) = \{\nu(x - s) : s \in S\}$. We use the words pseudo Cauchy sequence (pCs), limit, witness and approximation type as in Volume 9, Sections 3.58, 14.25 and 14.26.

Fix $m \ge 2$ in this section.

### Steps and their letters

**Definition 6.1.1 (a step and its distance).** Let $(F, \nu) \in \mathcal{C}(m, k)$. A *step* of $(F, \nu)$ is a pair $(E, t)$ of a field $E$ with $k \subseteq E \subseteq F$ and $\operatorname{trdeg}_kE = m - 1$, and an element $t \in F$ transcendental over $E$, such that $F \subseteq h(E(t))$ and $\Gamma_E = \Gamma$. The *distance* of the step is $\lambda = \sup\nu(t - E) \in \mathbb{R} \cup \{\infty\}$.

Status: a definition. For $m = 4$ it is Volume 9, Definition 14.14.3 (a step with the full group).

Lean: `Singularity.General.G6Defect.IsStep W F E t`, for fields inside one valued field `Ω`. For $m = 4$ the earlier form is `Singularity.T0TestValuations.IsStepWithFullGroup`.

**Lemma 6.1.2 (the basic facts on a step).** Let $(E, t)$ be a step of $(F, \nu) \in \mathcal{C}(m, k)$ with distance $\lambda$.

1. The extension $F/E$ is immediate, the set $\nu(t - E)$ has no largest element, and $\nu(t - E) = \nu(t - E^h)$.
2. The approximation type of $t$ over $E$ (Volume 9, Definition 3.58.2) is transcendental or algebraic. If $\lambda = \infty$, it is transcendental. If it is algebraic, then $\lambda < \infty$, and each pCs $(c_n)$ in $E$ with the limit $t$ and with $\nu(t - c_n)$ cofinal in $\nu(t - E)$ is of algebraic type over $L = E^h$ with no limit in $L$. Then $L$, $\Omega_F$ and $(c_n)$ satisfy the hypotheses of Volume 9, Definition 14.26.1, with $\sup_n\nu(c_{n+1} - c_n) = \lambda$, and the least degree $d$ of a witness is a power $p^e$ with $e \ge 1$.
3. In the algebraic case, $y \in \Omega_F$ is a limit of $(c_n)$ if and only if $\nu(t - y) \ge \lambda$. The degree $d$ is the least degree $[L(y) : L]$ of an element $y$ algebraic over $L$ with $\nu(t - y) \ge \lambda$, and a monic $P \in L[X]$ of degree $d$ is a first witness if and only if it has a root $y$ with $\nu(t - y) \ge \lambda$. So the limits, $d$ and the first witnesses depend only on $E$ and $t$.
4. The approximation type of $t$ over $E$ is algebraic if and only if there is an element $y \in \Omega_F$, algebraic over $E$, with $\nu(t - y) \ge \lambda$.

Status: proved here, given Volume 9, Lemmas 14.14.6, 3.58.5 and 14.26.7 and Theorem 14.14.7, part 2. The Volume 9 proofs are for $m = 4$; we check that they do not use the dimension. Part 4 is elementary.

Lean: not in Lean.

*Proof.* (1) The residue field of $E$ lies between $k$ and the residue field $k$ of $F$, and $\Gamma_E = \Gamma$, so $F/E$ is immediate. Volume 9, Lemma 14.14.6, shows that $\nu(t - E)$ has no largest element. Its proof uses only $\Gamma_E = \Gamma$, the residue field $k$ and $t \notin E$. The element $t$ is transcendental over $E$, so $t \notin E^h$, and Volume 9, Lemma 3.58.5, part 1, applied to the rank one valued field $F$, its subfield $E$ and the element $t$, gives $\nu(t - E) = \nu(t - E^h)$.

(2) By part 1 the approximation type is defined, and by Volume 9, Definition 3.58.2, it is transcendental or algebraic. Volume 9, Theorem 14.14.7, shows that it is transcendental if $t$ lies in the completion of $E$, that is, if $\lambda = \infty$. The proof of its part 2 shows the rest of the second sentence. That proof uses part 1 of this lemma, Volume 9, Lemma 3.58.4, and Theorem 4.2.11, and no fact on $\operatorname{trdeg}_kE$. The proof of Volume 9, Lemma 14.26.7, part 1, then shows that $L$, $\Omega_F$ and $(c_n)$ satisfy the hypotheses of Definition 14.26.1 and that $\sup_n\gamma_n = \lambda$. It uses only that $L$ is henselian of rank one with residue field $k$. Volume 9, Theorem 14.25.1, gives $d = p^e$ with $e \ge 1$.

(3) This is Volume 9, Lemma 14.26.7, parts 2 and 3. Their proofs cite only Lemma 14.26.2, parts 2 and 5, which are statements on $L$ and $(c_n)$.

(4) If the type is algebraic, a root $y$ of a first witness is algebraic over $E^h$, so over $E$, and $\nu(t - y) \ge \lambda$ by part 3. Conversely, let $y$ be algebraic over $E$ with $\nu(t - y) \ge \lambda$. Since $t$ is transcendental over $E$, $t \ne y$, so $\lambda < \infty$. Let $f \in E[X]$ be the minimal polynomial of $y$, with the roots $y = y_1, \dots, y_r$ in $\Omega_F$, and let $S = \{\nu(t - y_i) : 1 \le i \le r\}$. For $c \in E$ with $\gamma = \nu(t - c) \notin S$ we have $\nu(c - y_i) = \min(\gamma, \nu(t - y_i))$, so $\nu(f(c)) = \sum_i\min(\gamma, \nu(t - y_i))$. This is a nondecreasing function of $\gamma$, and the term for $y_1$ is $\gamma$, because $\gamma < \lambda \le \nu(t - y_1)$. So it is strictly increasing in $\gamma$. By part 1, each ball $\{c \in E : \nu(t - c) \ge \gamma_0\}$ with $\gamma_0 \in \nu(t - E)$ contains elements $c, c'$ with $\nu(t - c) < \nu(t - c')$, both values outside the finite set $S$, and then $\nu(f(c)) < \nu(f(c'))$. So no ball fixes the value of $f$, and the type is algebraic (Volume 9, Definition 3.58.2). $\square$

**Definition 6.1.3 (the letter of a step).** Let $(E, t)$ be a step of $(F, \nu) \in \mathcal{C}(m, k)$ with distance $\lambda$. The *letter* of the step is:

- $\mathrm{C}$ if $\lambda = \infty$, that is, $t$ lies in the completion of $E$;
- $\mathrm{X}$ if $\lambda < \infty$ and the approximation type of $t$ over $E$ is transcendental;
- $\mathrm{H}$ if the approximation type is algebraic and $d \ge p^2$;
- $\mathrm{D}$ if the approximation type is algebraic, $d = p$, and some limit $\eta \in \Omega_F$ has $\eta^p \in E^h$;
- $\mathrm{I}$ if the approximation type is algebraic, $d = p$, and the step is not of letter $\mathrm{D}$.

A step of letter $\mathrm{D}$ or $\mathrm{I}$ is a *step of degree $p$*, and we call it *dependent* or *independent*. By Lemma 6.1.2 each step has exactly one letter, and the letter depends only on $E$ and $t$. By Lemma 6.1.2, part 3, a step of degree $p$ is dependent if and only if there is $\eta \in \Omega_F$ with $\eta^p \in E^h$ and $\nu(t - \eta) \ge \lambda$.

Status: a definition. The letters $\mathrm{D}$ and $\mathrm{I}$ are Volume 9, Definition 14.26.8, for $m = 4$, and the pCs of Lemma 6.1.2 is dependent in the sense of Volume 9, Definition 14.26.1, part 3, if and only if the step has the letter $\mathrm{D}$. The other letters follow the plan of target G6.

Lean: the letters $\mathrm{D}$, $\mathrm{I}$, $\mathrm{X}$ and $\mathrm{C}$ are `Singularity.General.G6Defect.IsDependentStep`, `IsIndependentStep`, `IsTranscendentalStep` and `IsInCompletion`.

A step of letter $\mathrm{D}$ or $\mathrm{I}$ gives an immediate extension of degree $p$ of the henselian field $E^h$: for a root $a$ of a first witness, $E^h(a)/E^h$ is immediate of degree $p$ (Volume 9, Lemma 14.26.2, part 4). So the steps of degree $p$ are the place where the defect enters. Volume 9, Lemma 14.26.2, part 7, gives a separable first witness $P$, and the roots of $P$ have pairwise differences of one value $\mu(P) \ge \lambda$ (Volume 9, Lemma 14.26.3). By Volume 9, Theorem 14.26.5, the step is independent if and only if $\mu(P) = \lambda$.

### The definitions of Kuhlmann

We recall the definitions of [Kuh10b] in the notation of that paper, for a valued field $(K, v)$ of characteristic $p$ with a fixed extension of $v$ to the algebraic closure $\tilde K$, and we then compare them with Definition 6.1.3.

- [Kuh10b, Section 2.3]: for $z \in \tilde K$, the set $\Lambda^L(z, K) = \{v(z - c) : c \in K \text{ and } v(z - c) \in vK\}$ is an initial segment of $vK$ (Lemma 2.16 there), and $\Lambda^R(z, K) = vK \setminus \Lambda^L(z, K)$. The *distance* $\operatorname{dist}(z, K)$ is the cut $(\Lambda^L(z, K), \Lambda^R(z, K))^\uparrow$ in the divisible hull of $vK$. For $z, y \in \tilde K$ one writes $z \sim_K y$ if $v(z - y) > \operatorname{dist}(z, K)$, that is, if $v(z - y) > \Lambda^L(z, K)$ (the text before Lemma 2.17 there). By [Kuh10b, Lemma 2.17, part 1], $z \sim_K y$ implies $\Lambda^L(z, K) = \Lambda^L(y, K)$ and $\operatorname{dist}(z, K) = \operatorname{dist}(y, K)$.
- [Kuh10b, Section 4.1]: let $(L|K, v)$ be an Artin-Schreier defect extension, let $\vartheta \in L \setminus K$ be an Artin-Schreier generator, $a = \wp(\vartheta) = \vartheta^p - \vartheta \in K$, and $\delta = \operatorname{dist}(\vartheta, K)$. By [Kuh10b, Lemma 4.1], $\delta$ does not depend on the choice of $\vartheta$, and $\delta \le 0^-$ by [Kuh10b, Corollary 2.30]. For a henselian field $K$, an Artin-Schreier extension $L|K$ of degree $p$ has nontrivial defect if and only if it is immediate, because $v$ has a unique extension to $L$.
- [Kuh10b, Section 4.1, the definition with (4.2)]: $(L|K, v)$ is *dependent* if there is an immediate purely inseparable extension $K(\eta)|K$ of degree $p$ such that $\eta \sim_K \vartheta$. Otherwise it is *independent*.
- [Kuh10b, Proposition 4.2]: $(L|K, v)$ is independent if and only if $\delta = p\delta$. [Kuh10b, Corollary 4.3]: if $K$ has no proper immediate purely inseparable extension, then $K$ has no dependent Artin-Schreier defect extension.
- [KR23, Proposition 3.7]: part 1 repeats $\delta \le 0^-$. Parts 2 and 3 say that, if $vK$ is archimedean, $(L|K, v)$ is independent if and only if $\delta = 0^-$.

Status: cited, [Kuh10b, Section 2.3, Lemmas 2.16 and 2.17, Corollary 2.30, Section 4.1 with Lemma 4.1 and (4.2), Proposition 4.2 and Corollary 4.3] and [KR23, Proposition 3.7]. We checked each of these references against the arXiv versions 1003.5639 and 1811.04396.

**Proposition 6.1.4 (the two divisions agree).** Let $(E, t)$ be a step of degree $p$ of $(F, \nu) \in \mathcal{C}(m, k)$, let $L = E^h$, let $P$ be a separable first witness over $L$, and let $a$ be a root of $P$. Let $L^r$ be the absolute ramification field of $L$ inside $\Omega_F$.

1. If $L(a)/L$ is Galois, then $L(a)/L$ is an Artin-Schreier defect extension, and the step is dependent if and only if $L(a)/L$ is dependent in the sense of [Kuh10b, Section 4.1].
2. In general $L^r(a)/L^r$ is an Artin-Schreier defect extension, and the step is dependent if and only if $L^r(a)/L^r$ is dependent in the sense of [Kuh10b, Section 4.1].
3. The step is independent if and only if the distance $\delta$ of $L^r(a)/L^r$ satisfies $\delta = 0^-$.

Status: parts 1 and 2 are Volume 9, Proposition 14.26.6, applied to $L$, $\Omega_F$ and the pCs of Lemma 6.1.2, part 2. Part 3 follows with [Kuh10b, Proposition 4.2] and [KR23, Proposition 3.7, parts 2 and 3].

Lean: not in Lean.

*Proof.* By Lemma 6.1.2, part 2, the pCs $(c_n)$ satisfies the hypotheses of Volume 9, Definition 14.26.1, with degree $p$, and it is dependent there if and only if the step has the letter $\mathrm{D}$. Volume 9, Proposition 14.26.6, parts 1 and 2, gives parts 1 and 2. For part 3, the value group of $L^r$ is a subgroup of $\mathbb{R}$, so it is archimedean, and [KR23, Proposition 3.7, parts 2 and 3] says that $L^r(a)/L^r$ is independent if and only if $\delta = 0^-$. $\square$

The plan of target G6 uses the words of Definition 6.1.3 throughout. Proposition 6.1.4 says that they are the words of Kuhlmann, after the passage to $L^r$. Section 6.2 shows that this passage does not change the degree, the distance or the letter.

**Remark 6.1.5 (a correction).** The plan note on target G6 cites the definition of a dependent extension as "[Kuh10b, Section 2.5, the definition before Lemma 2.33]". The correct place is [Kuh10b, Section 4.1], the definition with (4.2), together with Proposition 4.2. Section 2.3 of [Kuh10b] defines the distance and the relation $\sim_K$.

### A criterion in E and t

**Proposition 6.1.6 (a criterion in $E$ and $t$).** Let $(E, t)$ be a step of degree $p$ of $(F, \nu) \in \mathcal{C}(m, k)$ with distance $\lambda$. Then $\nu(t^p - c) < p\lambda$ for each $c \in E^p$, and $\sup\nu(t^p - E) \ge p\lambda$. The step is dependent if and only if there is $c \in E$ with $\nu(t^p - c) \ge p\lambda$.

Status: proved here. For $m = 4$ it is Volume 9, Proposition 14.26.9, and the proof is the same.

Lean: not in Lean.

*Proof.* For $c' \in E$ we have $\nu(t^p - c'^p) = p\nu(t - c')$, and $\nu(t - c') < \lambda$ because $\nu(t - E)$ has no largest element (Lemma 6.1.2, part 1). This gives the first two claims. Let the step be dependent, with a limit $\eta$ such that $b = \eta^p \in E^h$. By Lemma 6.1.2, part 3, $\nu(t^p - b) = p\nu(t - \eta) \ge p\lambda$. The element $t^p$ is transcendental over $E$, so $t^p \notin E^h$, and Volume 9, Lemma 3.58.5, part 1, gives $\nu(t^p - E) = \nu(t^p - E^h)$. So there is $c \in E$ with $\nu(t^p - c) = \nu(t^p - b) \ge p\lambda$. Conversely, let $c \in E$ with $\nu(t^p - c) \ge p\lambda$, and let $\eta \in \Omega_F$ with $\eta^p = c$. Then $\nu(t - \eta) = \nu(t^p - c)/p \ge \lambda$, so $\eta$ is a limit, and $\eta^p \in E \subseteq E^h$. $\square$

Proposition 6.1.6 is the form of the dependent kind that the perfection tower of Section 6.3 uses: a dependent step is one where $t^p$ is closer to $E$ than $p\lambda$ allows for the $p$-th powers.

### Exercises

1. Let $(E, t)$ be a step of $(F, \nu)$ and let $e \in E$, $u \in E^\times$. Show that $(E, ut + e)$ is a step with the distance $\lambda + \nu(u)$ and the same letter.
2. Let $(E, t)$ be a step with $\lambda = \infty$. Show that $F$ lies in the completion of $E$. Hint: $t$ lies in the completion $\hat E$, so $E(t) \subseteq \hat E$; and $h(E(t))$ lies in the completion of $E(t)$ by Volume 9, Theorem 4.2.11, part 3.
3. Let $(E, t)$ be a step of degree $p$ with distance $\lambda$. Show that $\nu(t - e) < \lambda$ for each $e \in E^h$, and that $\lambda \le \nu(t - a) < \infty$ for each root $a$ of a first witness. Hint: Lemma 6.1.2, parts 1 and 3.
4. In the setting of [Kuh10b, Section 4.1], show directly that if $\eta^p \in K$ and $v(\vartheta - \eta) > \delta$, then $K(\eta)|K$ is immediate. Hint: [Kuh10b, Lemma 2.21].
5. Let $(E, t)$ be a dependent step, and let $c \in E$ with $\nu(t^p - c) \ge p\lambda$ (Proposition 6.1.6). Show that $X^p - c$ is a first witness over $E^h$. Hint: Lemma 6.1.2, part 3, and the fact that the pCs has no limit in $E^h$.
6. Let $L$ be as in Volume 9, Definition 14.26.1, and let $L$ be perfect. Show that each pCs of degree $p$ in $L$ is independent. Show that $E^h$ is never perfect for a step $(E, t)$. Hint: $E$ is finitely generated over $k$ of transcendence degree $m - 1 \ge 1$. Section 6.3 uses the first claim at the top of the perfection tower.

### What this section does not prove

- It proves no case of local uniformization.
- It does not decide which letters occur for a given pair. Section 6.5 gives steps of the letters $\mathrm{D}$ and $\mathrm{C}$, and Section 6.8 gives steps of the letter $\mathrm{H}$. This chapter gives no step of the letters $\mathrm{I}$ or $\mathrm{X}$.
- It does not show that the letter is an invariant of the pair. It is not: Example 6.5.2 gives one pair with steps of letters $\mathrm{D}$ and $\mathrm{C}$.

### Status

- Definitions 6.1.1 and 6.1.3 are definitions. For $m = 4$ they are Volume 9, Definitions 14.14.3 and 14.26.8.
- Lemma 6.1.2 is proved here, given Volume 9, Lemmas 14.14.6, 3.58.5 and 14.26.7 and Theorem 14.14.7.
- The definitions of Kuhlmann are cited, with exact references.
- Proposition 6.1.4 is proved here, given Volume 9, Proposition 14.26.6, [Kuh10b, Proposition 4.2] and [KR23, Proposition 3.7].
- Remark 6.1.5 corrects a reference of the plan.
- Proposition 6.1.6 is proved here, elementary given Lemma 6.1.2.

### Notes and references

- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used: Section 2.3 with Lemmas 2.16 and 2.17, part 1, the distance and the relation $\sim_K$; Corollary 2.30; Section 4.1 with Lemma 4.1 and the definition with (4.2), the dependent and the independent kinds; Proposition 4.2 and Corollary 4.3, in Proposition 6.1.4 and the recall before it.
- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used: Proposition 3.7, in Proposition 6.1.4, part 3.
- The other inputs are sections of this handbook: Volume 9, Definition 3.58.2, Lemmas 3.58.4 and 3.58.5, Theorem 4.2.11, Definition 14.14.3, Lemma 14.14.6, Theorem 14.14.7, Theorem 14.25.1, Definition 14.26.1, Lemmas 14.26.2, 14.26.3 and 14.26.7, Theorem 14.26.5, Proposition 14.26.6, Definition 14.26.8 and Proposition 14.26.9; and Sections 4.1 and 5.1 of this volume.
