---
title: "Existential closure and the question (Q-EC)"
nodes: []
sources: [Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Existential closure and the question (Q-EC)

Section 9.113 shows that HR-NG2 holds under (TERM)$_{\tau=2}$, which is R-CP1 together with (MG)$_2$. By Corollary 9.118.12, part 3, (MG)$_2$ is the narrow statement (MG)$_2^{\rm free}$, and it says that the class $X_x$ is empty for each value basis $x$. Section 9.124 split $X_x$ into $X^{\rm nb}$ and $X^{\rm b}$, and Corollary 9.124.17 says that (NB) and (PQ$_{\rm b}$) together give (MG)$_2$. On $X^{\rm b}$ a first entry $u$ satisfies (b) and has no partner. Sections 9.124 and 9.128 excluded many shapes of the steps from the first level $H$ to $N$. After Section 9.128, three configurations stay open on $X^{\rm b}$: the tie of Case II (Theorem 9.128.19), part 3 of Theorem 9.124.36 when the constant term is outside $\mathrm{AS}_a(H) + A'H^p$, and the boundary of the shape $As^{p^2}$ (Theorem 9.128.9, part 4).

This section shows that the three configurations have one common form. In each of them an explicit existential sentence with parameters in $H$ holds in $N$ and fails in $H$. So $H$ is not existentially closed in $N$. On the other side, under (b) the field $H$ is existentially closed in each henselian subfield $h(H(y))$ of $N$. This is a lemma of Kuhlmann, applied through the transcendental type that (b) gives. So the failure cannot be seen inside one field $h(H(y))$, and a positive answer to one question, (Q-EC), would remove all three configurations.

We prove these things.

- Background (Part A). The language of valued fields with the predicate $\mathrm{Div}$, existential closure, and the facts from model theory that the proofs use: compactness, saturation, and the transfer of existential sentences.
- Kuhlmann's lemma at the first level (Lemma 9.134.5 to Corollary 9.134.10). Under (b), $H$ is existentially closed in $h(H(y))$ for each $y \in N \setminus H$. This is Lemma 26 of Kuhlmann [Kuh01], applied through (TT). It is not new. We give the proof by saturation as a check.
- Three explicit sentences (Proposition 9.134.11 to Proposition 9.134.17). In Case II, in part 3 of Theorem 9.124.36 with $E \notin \mathrm{AS}_a(H) + A'H^p$, and on the boundary of the shape $As^{p^2}$, the field $H$ is not existentially closed in $N$. On the boundary the set of $c \in H$ with $Ac^{p^2} \in \mathrm{AS}_a(H)$ is rigid (Theorem 9.134.14). Under (b), a step with a representative $As^p + Bs + E$ is of the form $h(H(T))$ if and only if $E \in \mathrm{AS}_a(H) + A'H^p$ (Corollary 9.134.13).
- The structural statement and the question (Theorem 9.134.18 to Remark 9.134.21). A positive answer to (Q-EC) at a witness of $X^{\rm b}$ excludes Case II, the shape (C) and every one-step representative $As^p + Bs + E$ of $N$.
- Dependent and independent twisted steps (Theorem 9.134.22 to Proposition 9.134.24). A twisted step is dependent if and only if it meets a purely inseparable defect ball of $L'$. Under (b), for Galois steps, this is $D < 0$ in the frame $(H, L', s)$.
- The two-index tie (Proposition 9.134.25). The test elements of the proof of Theorem 9.128.19, part 2, give no contradiction in a tie at two indices.

None of this proves (MG)$_2$, M2, HR-NG2 or $\mathrm{Res}(p, 4)$. The question (Q-EC) is open. It is not a reduction to an easier statement, and no known general theorem gives it. What stays open is listed at the end of the section.

No proof here uses SecondLevelExchange, the degree reduction of Remark 9.86.16, (LOC*), or any statement that Section 9.104 refutes.

### Setting

We keep the setting of Sections 9.124 and 9.128. So $k$ is algebraically closed of characteristic $p > 0$, $x = (x_1, \dots, x_m)$ is a value basis, $K_0 = k(x)$, and $\Gamma = \nu(K_0^\times)$ is free of rank $m$ on $\nu(x_1), \dots, \nu(x_m)$. The field $F = K_0(t_1, t_2)$ is a datum of T5-R for $x$ with $\tau(F) = 2$, and $N = F^h$. All fields lie in the algebraically closed field $\mathbb M$ of Section 9.124. The element $u \in N$ is transcendental over $K_0$, $B = K_0(u)$, and $H = h(B)$ is the first level of $u$. We use $\mathrm{AS}_a(X) = X^p - aX$ for $a \in K_0^\times$, $\kappa = p\nu(a)/(p - 1)$, $\operatorname{dist}(y, S)$, $D(H)$, partners, $X^{\rm b}$, $X^{\rm nb}$, (NB) and (PQ$_{\rm b}$) of Section 9.124, and the facts (I), (HF) and (PB) of its Setting. For $h \in H$, $\rho(h) = \operatorname{dist}(h, H^p)$, and we say that $\rho(h)$ is attained if $\rho(h) = \nu(h - c^p)$ for some $c \in H$.

Steps. As in Section 9.128, for $s \in N$ transcendental over $H$ we put $L' = h(H(s))$ and $\delta = \delta_s = \operatorname{dist}(s, H)$. A step over $L'$ is a henselian field $N' = L'(\psi)$ with $L' \subseteq N' \subseteq N$, $\psi \notin L'$ and $\mathrm{AS}_a(\psi) \in L'$ for some $a \in K_0^\times$. Its class is $C_a(\psi) = \mathrm{AS}_a(\psi) + \mathrm{AS}_a(L')$, and a representative is an $f \in H[X]$ with $f(s) \in C_a(\psi)$.

Standing facts. When $u$ satisfies (b), we use the three facts of Section 9.128.

- (TT) Each $y \in N$ transcendental over $H$ has a finite distance to $H$, this distance is not attained, and $y$ has the transcendental type over $H$ (Proposition 9.124.27, part 1). So $y$ is a t-element over $H$ (Definition 9.26.2).
- (AC) No element of $N \setminus H$ is algebraic over $H$ (Corollary 9.124.19).
- (I) Every nonzero element of $N$ has its value in $\Gamma$, and $N/H$ is immediate.

A *witness of* $X^{\rm b}$ is a pair $(F, u)$ with $F \in X_x$ and $u$ satisfying (b). Then $u$ has no partner (Theorem 9.124.15, part 1).

The shapes. We recall the three shapes of Section 9.128.

- (C) $s \in N$ is transcendental over $H$, $L' = h(H(s))$, $\psi \in N \setminus L'$ with $N = L'(\psi)$, and $\psi^p - a\psi = As^{p^2}$ with $a \in K_0^\times$ and $A \in H^\times$. We put $\Theta = \nu(a)/(p(p - 1)) - \nu(A)/p^2$ and $\rho_A = \rho(A)$. For $t \in \{s\} \cup (s + H)$ we put $V'(t) = \nu(a) + \nu(A)/p - p(p - 1)\nu(t)$, $V_1(t) = \nu(a) + V'(t)/p$ and $Q_1(t) = \{q \in H : \nu(A - q^p) \ge V'(t)\}$. The numbers $R_1$, $\rho_1$, $D_2 = A - q_1^p$ and $D_1 = aq_1$ are those of Part C of Section 9.128. We write $\rho_1(t)$ when we need to name the coordinate.
- The linear shape: $N' = L'(\psi)$ is a step with $\psi^p - a\psi = As^p + Bs + E$ and $A, B, E \in H$. We put $A' = A + (B/a)^p$, $\rho = \rho(A')$, $R = \nu(a) + \nu(A')/p - (p - 1)\delta$ and
$$W = \mathrm{AS}_a(H) + A'H^p.$$
- Case II of Proposition 9.124.24: $u \in N^p(x)$, with the expansion $u = \sum_ix^iw_i^p$, $w_i \in N$, over the multi-indices $i \in \{0, \dots, p - 1\}^m$. We put $\delta_i = \operatorname{dist}(w_i, H)$ and $m_0 = \min_i(\nu(x^i) + p\delta_i)$, as in Theorem 9.128.19.

For (C) we also put
$$S_A = \{c \in H : Ac^{p^2} \in \mathrm{AS}_a(H)\}.$$

### Part A. Existential closure

This part collects the facts from model theory that the section uses. All of them are standard. We state them for valued fields, with proofs or exact references, so that the later proofs can cite them.

**Definition 9.134.1 (the language and existential closure).**

1. The language $\mathcal L_{\rm div}$ of valued fields is the language of rings, with the symbols $+$, $-$, $\cdot$, $0$ and $1$, together with a binary predicate $\mathrm{Div}$. A valued field $(L, \nu)$ is an $\mathcal L_{\rm div}$-structure, with $\mathrm{Div}(x, y)$ interpreted as $\nu(x) \le \nu(y)$, where $\nu(0) = \infty$.
2. A formula is *existential* if it has the form $\exists y_1 \cdots \exists y_n\,\varphi$, where $\varphi$ has no quantifiers. A sentence with parameters in a subset $S$ of $L$ is a formula whose free variables are replaced by elements of $S$.
3. Let $L \subseteq L'$ be valued fields, with the valuation of $L$ the restriction of the valuation of $L'$. Then $L$ is *existentially closed* in $L'$ if each existential sentence with parameters in $L$ that holds in $L'$ also holds in $L$.

Status: standard definitions [Mar02, Chapter 1 and Section 3.2], in our words. Proposition 9.59.13 and Question 9.59.27 use the same notion.

This statement is not in Lean.

The language with a unary predicate $\mathcal O$ for the valuation ring is also common. The next lemma shows that the two languages give the same notion of existential closure.

**Lemma 9.134.2 (the predicates $\mathrm{Div}$ and $\mathcal O$).** In every valued field the following equivalences hold.

1. $\mathcal O(z)$ holds if and only if $\mathrm{Div}(1, z)$ holds.
2. $\mathrm{Div}(x, y)$ holds if and only if there is $z$ with $xz = y$ and $\mathcal O(z)$.
3. $\mathrm{Div}(x, y)$ fails if and only if $y \ne 0$ and there is $z$ with $yz = x$ and $z$ in the maximal ideal.
4. $z$ lies in the maximal ideal if and only if $z = 0$, or there is $w$ with $zw = 1$ and not $\mathcal O(w)$.

So each existential formula in one language is equivalent, in all valued fields, to an existential formula in the other. A subfield is existentially closed in $\mathcal L_{\rm div}$ if and only if it is existentially closed in the language with $\mathcal O$.

Status: elementary. A remark of this project from the mg2h research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) $\nu(1) = 0 \le \nu(z)$ means $z \in \mathcal O$. (2) If $x \ne 0$, then $\nu(x) \le \nu(y)$ means $y/x \in \mathcal O$, and $z = y/x$ is the only solution of $xz = y$. If $x = 0$, then $\mathrm{Div}(0, y)$ means $y = 0$, and $xz = y$ has a solution if and only if $y = 0$, with $z = 0 \in \mathcal O$. (3) $\nu(x) > \nu(y)$ forces $\nu(y) < \infty$, so $y \ne 0$, and then it means that $x/y$ lies in the maximal ideal. (4) A nonzero $z$ lies in the maximal ideal if and only if $1/z \notin \mathcal O$.

For the last claim, write the quantifier-free part of an existential formula in disjunctive normal form. Each literal is an atomic formula or its negation. Replace each literal of one language by the existential formula of parts 1 to 4 in the other language, with new bound variables. Atomic ring formulas stay the same. Then move the new existential quantifiers to the front, which is allowed because they pass through $\wedge$ and $\vee$. $\square$

**Lemma 9.134.3 (transfer of existential sentences).** Let $L \subseteq L' \subseteq L''$ be valued fields, each with the restriction of the valuation of $L''$.

1. Let $\iota : L' \to M$ be an embedding of valued fields, that is, a field embedding with $\nu(\iota(x)) \le \nu(\iota(y))$ if and only if $\nu(x) \le \nu(y)$. If an existential sentence with parameters $c_1, \dots, c_r \in L'$ holds in $L'$, then the same sentence with the parameters $\iota(c_1), \dots, \iota(c_r)$ holds in $M$.
2. If $L$ is existentially closed in $L''$, then $L$ is existentially closed in $L'$.
3. $L$ is existentially closed in $L''$ if and only if $L$ is existentially closed in $L(z_1, \dots, z_n)$ for each finite family $z_1, \dots, z_n$ in $L''$.
4. Let $L^*$ be an elementary extension of $L$ in $\mathcal L_{\rm div}$. If a sentence with parameters in $L$ holds in $L^*$, then it holds in $L$.

Status: standard [Mar02, Chapters 1 and 2]. We give the short proofs.

This statement is not in Lean.

*Proof.* (1) A quantifier-free formula is a Boolean combination of ring equations and of $\mathrm{Div}$ statements. A field embedding preserves the ring equations and their negations, and $\iota$ preserves $\mathrm{Div}$ and its negation by hypothesis. So a witness $(z_1, \dots, z_n)$ in $L'$ maps to a witness $(\iota(z_1), \dots, \iota(z_n))$ in $M$. (2) If an existential sentence with parameters in $L$ holds in $L'$, it holds in $L''$ by part 1 with the inclusion, so it holds in $L$. (3) If an existential sentence $\exists z\,\varphi(z)$ holds in $L''$ with a witness $z = (z_1, \dots, z_n)$, then $\varphi(z)$ holds in $L(z_1, \dots, z_n)$, since $\varphi$ has no quantifiers and the valuation is the restriction. So the sentence holds in $L(z_1, \dots, z_n)$. This gives one direction, and part 2 gives the other. (4) This is the definition of an elementary extension. $\square$

We now recall compactness and saturation, in the form that the proof of Theorem 9.134.7 uses.

**Remark 9.134.4 (compactness, saturation and henselian fields).** Let $L$ be a valued field.

- A *type* over $L$ in one variable is a set $\Sigma(X)$ of formulas of $\mathcal L_{\rm div}$ with one free variable $X$ and parameters in $L$. It is *finitely satisfiable* in $L$ if each finite subset of $\Sigma(X)$ has a common solution in $L$.
- Compactness. If $\Sigma(X)$ is finitely satisfiable in $L$, then some elementary extension $L^*$ of $L$ contains an element $c^*$ that satisfies all formulas of $\Sigma(X)$. To see this, add a new constant $c$, and take the elementary diagram of $L$ (all sentences with parameters in $L$ that hold in $L$) together with $\Sigma(c)$. Each finite subset has a model, namely $L$ with $c$ interpreted by a common solution. By the compactness theorem the whole set has a model $L^*$. Then $L$ embeds elementarily in $L^*$, and $c^*$, the interpretation of $c$, satisfies $\Sigma$ [Mar02, Theorem 2.1.4 and Section 2.3].
- Saturation. A $|L|^+$-saturated elementary extension $L^*$ of $L$ satisfies each finitely satisfiable type over $L$ at once. Such an extension exists [Mar02, Chapter 4]. For one type, compactness is enough, and we use saturation only as a convenient packaging of the same idea.
- Henselian fields. A valued field is henselian if and only if, for each $n \ge 1$, each monic polynomial $f$ of degree $n$ over the valuation ring and each $b$ in the valuation ring with $\nu(f(b)) > 0$ and $\nu(f'(b)) = 0$, there is a root $c$ of $f$ with $\nu(c - b) > 0$ [EnP, Section 4.1]. For each $n$ this is one sentence of $\mathcal L_{\rm div}$. So an elementary extension of a henselian field is henselian, also when its value group is larger than $\Gamma$ and of rank greater than one.
- The universal property of the henselization (fact (a) of Section 3.45). Let $L'$ be a valued field, and let $\iota : L' \to M$ be an embedding of valued fields into a henselian valued field $M$. Then $\iota$ extends to exactly one embedding of valued fields $h(L') \to M$. The target can have any value group.

Status: standard facts of model theory and valuation theory [Mar02], [EnP], recalled for this section.

This statement is not in Lean.

### Part B. The approximation principle and Kuhlmann's lemma

The first-order tests of Sections 9.124 and 9.128 compare a value $\nu(g(y))$ for $y \in N$ with the values $\nu(g(c))$ for $c \in H$. Under (b) such a comparison has a simple form. Near $y$, every polynomial over $H$ has the same value at a point of $H$ as at $y$, up to a $1$-unit.

**Lemma 9.134.5 (the approximation principle).** Assume that $u$ satisfies (b). Let $y \in N \setminus H$, and let $g_1, \dots, g_r \in H[X]$ be nonzero. Then there is $\gamma < \operatorname{dist}(y, H)$ such that each $c \in H$ with $\nu(y - c) > \gamma$ satisfies, for each $l$: $g_l(c) \ne 0$, $g_l(y) \ne 0$, and $g_l(c)/g_l(y)$ is a $1$-unit. In particular $\nu(g_l(c)) = \nu(g_l(y))$.

Status: a restatement of Lemma 9.6.1, parts 1 and 2, with a refinement: the ratio is a $1$-unit, not only a unit. The same $1$-unit argument is the core of Lemma 9.124.25, and the claim is also part 1 of Lemma 3.58.4. From the mg2h research notes, checked by the referee report on them, which found the proof correct, with its repair R2, which we apply: we cite Lemma 9.6.1 for the bound on the roots.

This statement is not in Lean.

*Proof.* By (AC), $y$ is transcendental over $H$, so $g_l(y) \ne 0$. By (TT), $\delta_y = \operatorname{dist}(y, H)$ is finite and not attained, and $y$ has the transcendental type over $H$. Write $g_l = e_l\prod_r(X - r)$ over $\mathbb M$, with $e_l \in H^\times$. Each root $r$ is algebraic over $H$, so $\nu(y - r) < \delta_y$ by Lemma 9.6.1, part 1, with $L = H$. Let $\gamma$ be the largest of the finitely many numbers $\nu(y - r)$, over all roots of all the $g_l$. Then $\gamma < \delta_y$. Let $c \in H$ with $\nu(y - c) > \gamma$. Such $c$ exist, because $\nu(y - c)$ increases strictly to $\delta_y$ along a suitable sequence in $H$. For each root $r$,
$$\frac{c - r}{y - r} = 1 + \frac{c - y}{y - r}, \qquad \nu(c - y) > \gamma \ge \nu(y - r),$$
so $(c - r)/(y - r)$ is a $1$-unit. In particular $c \ne r$, and $g_l(c) \ne 0$. The quotient $g_l(c)/g_l(y)$ is the product of these $1$-units, so it is a $1$-unit. $\square$

**Corollary 9.134.6 (the one-variable test).** Assume that $u$ satisfies (b). For each $y \in N$ and each $g \in H[X]$,
$$\nu(g(y)) \le \sup_{c \in H}\nu(g(c)),$$
and equality holds only if the supremum is attained.

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* If $y \in H$, take $c = y$. If $g = 0$, both sides are $\infty$ and $c = 0$ attains the supremum. If $g$ is a nonzero constant, every $c$ attains it. Otherwise Lemma 9.134.5 gives $c \in H$ with $\nu(g(c)) = \nu(g(y))$. So the supremum is at least $\nu(g(y))$, and if they are equal, this $c$ attains the supremum. $\square$

For $g = X^p - h$ with $h \in H$, the supremum is $\rho(h)$, and Corollary 9.134.6 is Lemma 9.128.4, part 2, for all $y \in N$ at once. The proof here uses (TT) and (AC) in place of Corollary 9.124.11 and Lemma 9.128.4, part 1. (TT) itself rests on Theorem 9.124.5, so this is not a shorter route from (b).

The scope of this remark is narrow. Corollary 9.134.6 contains the tests that apply Lemma 9.128.4, part 2, to an explicit $y \in N$. These are part 3 of Theorem 9.124.36, parts 2 and 3 of Theorem 9.128.9, Proposition 9.128.11, part 3 of Proposition 9.128.16 and part 2 of Theorem 9.128.19. Other first-order arguments of the earlier sections are of a different kind, and Corollary 9.134.6 does not contain them. Lemma 9.128.4, part 1, and its use in Proposition 9.128.12, use (I) and the perfect residue field, not (b). Theorem 9.128.1, the twisted bound, uses (AC) and the Hensel step of Lemma 9.124.32. The weight computations of Propositions 9.26.6 and 9.26.18 are of another kind again.

Corollary 9.134.6 is a statement about one variable. The next theorem is the same statement for all existential sentences. It is a lemma of Kuhlmann.

**Theorem 9.134.7 (Kuhlmann's lemma at the first level).** Assume that $u$ satisfies (b). Then for each $y \in N \setminus H$ the first level $H$ is existentially closed in $h(H(y))$, in the language $\mathcal L_{\rm div}$.

Status: known, and not new. This is Lemma 26 of Kuhlmann [Kuh01] (preprint numbering; Section 2.6 cites this paper as [EP]), which the handbook quotes in the proof of Proposition 2.6.24: if $(L, \nu)$ is henselian and $L(y)/L$ is immediate, with $y$ a limit of a pseudo Cauchy sequence of transcendental type in $L$, then $L$ is existentially closed in $h(L(y))$. We apply it with $L = H$. The extension $H(y)/H$ is immediate by (I), and $y$ is a limit of a pseudo Cauchy sequence of transcendental type in $H$ by (TT) and Lemma 3.58.4, part 2. The proof below is the standard proof by saturation. It is from the mg2h research notes, checked by the referee report on them, which found it correct, with its repair R1, which we apply: Theorem 9.134.7 is attributed to [Kuh01], and the saturation proof is kept as a check.

This statement is not in Lean.

*Proof.* Let $\Sigma(X)$ be the set of the following formulas with parameters in $H$ that $y$ satisfies:

- $g(X) \ne 0$, for each nonzero $g \in H[X]$;
- $\mathrm{Div}(g_1(X), g_2(X))$ or its negation, for $g_1, g_2 \in H[X]$, whichever holds at $y$.

Finite satisfiability. A finite subset of $\Sigma(X)$ mentions finitely many polynomials. Lemma 9.134.5, applied to the nonzero ones among them, gives $c \in H$ at which each of them is nonzero and has the same value as at $y$. A zero polynomial has the value $\infty$ at $c$ and at $y$. So each formula of the finite subset has the same truth value at $c$ as at $y$, and $c$ satisfies the subset.

Realization. By Remark 9.134.4 there is an elementary extension $H^*$ of $H$ and $c^* \in H^*$ that satisfies all of $\Sigma(X)$.

The embedding. Since $g(c^*) \ne 0$ for each nonzero $g \in H[X]$, the element $c^*$ is transcendental over $H$. So $y \mapsto c^*$ defines a field embedding $\iota : H(y) \to H^*$ over $H$. It preserves $\mathrm{Div}$ and its negation on polynomials, because these formulas lie in $\Sigma(X)$. It preserves them on quotients, because for nonzero $h_1, h_2$ we have $\nu(g_1/h_1) \le \nu(g_2/h_2)$ if and only if $\nu(g_1h_2) \le \nu(g_2h_1)$. So $\iota$ is an embedding of valued fields.

Extension to the henselization. $H$ is henselian, so $H^*$ is henselian by Remark 9.134.4. By the universal property of the henselization, $\iota$ extends to an embedding of valued fields $h(H(y)) \to H^*$ over $H$.

Transfer. Let an existential sentence with parameters in $H$ hold in $h(H(y))$. By Lemma 9.134.3, part 1, it holds in $H^*$, with the same parameters, since the embedding is the identity on $H$. By Lemma 9.134.3, part 4, it holds in $H$. $\square$

**Remark 9.134.8 (the role of algebraic maximality in Proposition 2.6.24).** The proof of Proposition 2.6.24 uses the algebraic maximality of the base only once: by Kaplansky's Theorem 3 [Kap42], it makes the pseudo Cauchy sequence of $y$ of transcendental type. Then Lemma 26 of [Kuh01] needs only the transcendental type. Proposition 9.59.13, part 3, uses the same argument. Under (b) the transcendental type comes from (TT) instead, at every $y \in N \setminus H$, whether or not $D(H)$ is empty. So (b) gives the hypothesis of Lemma 26 at every element of $N \setminus H$, even when $H$ is not algebraically maximal.

Status: a remark of this project from the mg2h research notes, rewritten as the repair R1 of the referee report on them asks.

This statement is not in Lean.

Corollary 9.134.6 is the one-variable case of Theorem 9.134.7 in this sense. If $\nu(g(y)) \ge \nu(h)$ with $h \in H$, then the sentence "there is $X$ with $\mathrm{Div}(h, g(X))$" holds in $h(H(y))$, so it holds in $H$, and the supremum is at least $\nu(h)$.

**Corollary 9.134.9 (simple henselian subfields).** Assume that $u$ satisfies (b).

1. If $N = h(H(T))$ for some $T \in N$, then $H$ is existentially closed in $N$. In particular, this holds if $u$ has a partner $v'$, since then $N = h(K_0(u, v')) = h(H(v'))$.
2. Let $N'$ be a field with $H \subseteq N' \subseteq N$, and assume that $H$ is not existentially closed in $N'$. Then no field $N''$ with $N' \subseteq N'' \subseteq N$ has the form $h(H(T))$ with $T \in N''$. In particular $N'$ is not of this form.

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found the proof correct, with its repair R3, which we apply: the case $T \in H$ is treated.

This statement is not in Lean.

*Proof.* (1) $N$ has transcendence degree $1$ over $H$, so $T \notin H$. Theorem 9.134.7 applies with $y = T$. If $v'$ is a partner, then $h(H(v')) = h(K_0(u, v')) = N$ by (HF). (2) Suppose that $N'' = h(H(T))$ with $T \in N''$. If $T \in H$, then $N'' = H$, so $N' = H$, and $H$ is existentially closed in $H$, against the hypothesis. If $T \notin H$, then $H$ is existentially closed in $N''$ by Theorem 9.134.7, so it is existentially closed in $N'$ by Lemma 9.134.3, part 2, against the hypothesis. $\square$

Existential closure also gives a simple necessary condition. If $H$ is existentially closed in a field $N'$, then $H$ is relatively algebraically closed in $N'$ (Exercise 2). Under (b) this is (AC), and Theorem 9.134.7 is much more.

**Corollary 9.134.10 (reduction to finitely generated subfields).** Assume that $u$ satisfies (b). Each subfield $H(z_1, \dots, z_n)$ of $N$ other than $H$ is an immediate function field of transcendence degree $1$ over $H$. $H$ is existentially closed in $N$ if and only if it is existentially closed in each of these function fields.

Status: a result of this project from the referee report on the mg2h research notes, which states it in its repair R7.

This statement is not in Lean.

*Proof.* $N$ has transcendence degree $2$ over $K_0$, and $H$ has transcendence degree $1$. So $H(z_1, \dots, z_n)$ has transcendence degree at most $1$ over $H$. If it is $0$, each $z_l$ is algebraic over $H$, so $z_l \in H$ by (AC). The extension is immediate by (I). The last claim is Lemma 9.134.3, part 3. $\square$

### Part C. Three explicit sentences

We now show that each open configuration of Section 9.128 comes with an existential sentence that holds in $N$ and fails in $H$.

**Proposition 9.134.11 (Case II).** Let $u$ be in Case II of Proposition 9.124.24, so $u = \sum_ix^iw_i^p$ with $w_i \in N$. Then the existential sentence
$$\exists (Y_i)_{i \in \{0, \dots, p-1\}^m}\ \ u = \sum_ix^iY_i^p,$$
with the parameters $u, x_1, \dots, x_m \in H$, holds in $N$ and fails in $H$. So $H$ is not existentially closed in $N$, already in the language of rings. This does not use (b).

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found the proof correct. It is the elementary form of the fact that $N/H$ is not separable in Case II (Proposition 9.128.18).

This statement is not in Lean.

*Proof.* The sentence holds in $N$ with $Y_i = w_i$. The field $k(x, u)$ is purely transcendental over the perfect field $k$, so $(x, u)$ is a $p$-basis of it. $H$ is a separable algebraic extension of $k(x, u)$, so by Lemma 3.60.3, part 3, $(x, u)$ is a $p$-basis of $H$, as in the proof of Proposition 9.128.18. So $u \notin H^p(x)$. A solution $(Y_i)$ in $H$ would put $u$ in $H^p(x)$. $\square$

**Example 9.134.12 (the smallest Case II sentence).** Let $m = 1$ and $p = 2$, and let $u = w_0^2 + x_1w_1^2$ with $w_0, w_1 \in N$. The sentence of Proposition 9.134.11 is "there are $Y_0, Y_1$ with $u = Y_0^2 + x_1Y_1^2$". It holds in $N$. It fails in $H$, because $\{1, x_1, u, x_1u\}$ is a basis of $H$ over $H^2$, so $u$ is not in $H^2 + x_1H^2$. By Theorem 9.128.19, if $u$ satisfies (b), then $\delta_0 = \delta_1 + \nu(x_1)/2$. Theorem 9.134.7 says that no single element $y \in N \setminus H$ sees this sentence: it fails in each $h(H(y))$. So a solution in $N$ needs both $w_0$ and $w_1$, and they do not lie in one field $h(H(y))$.

Status: an example written for this section. It is an instance of Proposition 9.134.11 and Theorem 9.134.7, and it does not claim that such a $u$ with (b) exists.

This statement is not in Lean.

For the linear shape, Corollary 9.128.7 already handles the constant terms $E \in W$. The rest is a sentence.

**Proposition 9.134.13 (constant terms outside $W$).** Let $N' = L'(\psi) \subseteq N$ be a step with $\psi^p - a\psi = f(s)$, where $f(X) = AX^p + BX + E$ and $A, B, E \in H$.

1. For each $c \in H$, $f(c) - (A'c^p + E) = -\mathrm{AS}_a((B/a)c)$. So $f(c) \in \mathrm{AS}_a(H)$ for some $c \in H$ if and only if $E \in W$.
2. If $E \notin W$, then the existential sentence
$$\exists X_0\,\exists X_1\ \ X_0^p - aX_0 = AX_1^p + BX_1 + E,$$
with parameters in $H$, holds in $N'$ and fails in $H$. So $H$ is not existentially closed in $N'$ or in $N$. This does not use (b).
3. Assume that $u$ satisfies (b) and that $E \notin W$. Then no field $N''$ with $N' \subseteq N'' \subseteq N$ is of the form $h(H(T))$, and $\rho \le R$.

Under (b), $N' = h(H(T))$ for some $T \in N'$ if and only if $E \in W$.

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found the proof correct. The last sentence is the addition that the report suggests. It combines Corollary 9.128.7 with parts 2 and 3.

This statement is not in Lean.

*Proof.* (1) $\mathrm{AS}_a((B/a)c) = (B/a)^pc^p - Bc$, so $f(c) - A'c^p - E = Bc - (B/a)^pc^p = -\mathrm{AS}_a((B/a)c)$. Hence $f(c) \in \mathrm{AS}_a(H)$ if and only if $E + A'c^p \in \mathrm{AS}_a(H)$, that is, $E \in \mathrm{AS}_a(H) - A'c^p$. Since $c \mapsto -c$ is a bijection of $H$ and $(-c)^p = -c^p$ in characteristic $p$, the union of these sets over $c \in H$ is $W$.

(2) The sentence holds in $N'$ with $(X_0, X_1) = (\psi, s)$. A solution $(e, c)$ in $H$ gives $f(c) = \mathrm{AS}_a(e) \in \mathrm{AS}_a(H)$, so $E \in W$ by part 1. If $H$ were existentially closed in $N$, it would be existentially closed in $N'$ by Lemma 9.134.3, part 2.

(3) The first claim is Corollary 9.134.9, part 2, with part 2. If $\rho > R$, then Theorem 9.128.5, part 5, gives $\beta$ with $N' = h(H(T_\beta))$, which the first claim excludes. So $\rho \le R$.

For the last sentence: if $E \in W$, then $f(c) \in \mathrm{AS}_a(H)$ for some $c \in H$ by part 1, and Corollary 9.128.7 with (b) gives $N' = h(H(T))$ for an explicit $T$. If $E \notin W$, part 3 excludes it. $\square$

For $N' = N$ the case $E \in W$ would give a partner, by (HF). So, at a witness of $X^{\rm b}$, a one-step representative $As^p + Bs + E$ of $N$ itself has $E \notin W$ and $\rho \le R$.

The boundary of the shape (C) needs a new argument. Its core is a rigidity statement: on the boundary, no $c \in H$ with $Ac^{p^2} \in \mathrm{AS}_a(H)$ is closer to $s$ than $0$ is.

**Theorem 9.134.14 (rigidity of the boundary).** Let $(F, u)$ be a witness of $X^{\rm b}$, let (C) hold, and let $\rho_A$ be finite.

1. $S_A$ is an $\mathbb F_p$-subspace of $H$. It contains each $c \in H$ with $\nu(c) > \Theta$.
2. Each $c \in S_A$ satisfies $\nu(s - c) = \nu(s)$. Equivalently, each $c \in S_A$ has $\nu(c) \ge \nu(s)$, and if $\nu(c) = \nu(s)$, the residue of $c/s$ is not in $\mathbb F_p^\times$.
3. If $\rho_A$ and $\rho_1$ are both attained, then each nonzero $c \in S_A$ has $\nu(c) > \nu(s)$.

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found the proof correct, relative to Corollary 9.128.2, Lemma 9.128.4, Lemma 9.128.8, Theorem 9.128.9 and, for part 3, Proposition 9.128.12. The value arithmetic was also checked by computer (see the Status at the end).

This statement is not in Lean.

*Proof.* (1) The maps $X \mapsto AX^{p^2}$ and $\mathrm{AS}_a$ are additive, and $n^{p^2} = n$ for $n \in \mathbb F_p$. So $S_A$ is closed under sums and under multiplication by $\mathbb F_p$. Let $h \in H$ with $\nu(h) > \kappa$. Step 1 of Lemma 9.124.32, applied in the henselian field $H$, gives $e \in H$ with $\mathrm{AS}_a(e) = h$. (The Newton polygon of $X^p - aX - h$ has one root of value $\nu(h) - \nu(a)$ and $p - 1$ roots of value $\nu(a)/(p - 1)$, and the root of the larger value is unique, so it lies in $H$.) Now $\nu(A) + p^2\Theta = p\nu(a)/(p - 1) = \kappa$. So $\nu(c) > \Theta$ gives $\nu(Ac^{p^2}) > \kappa$, and $c \in S_A$.

(2) The new coordinate. Let $c \in S_A$, take $e \in H$ with $\mathrm{AS}_a(e) = Ac^{p^2}$, and put $s' = s - c$ and $\psi' = \psi - e$. Since $X^{p^2}$ and $\mathrm{AS}_a$ are additive, $\mathrm{AS}_a(\psi') = As^{p^2} - Ac^{p^2} = As'^{p^2}$. Also $h(H(s')) = L'$, $\psi' \notin L'$, $N = L'(\psi')$, and $\delta_{s'} = \delta_s$. So (C) holds for $(s', \psi')$, with the same $a$, $A$, $\delta$, $\Theta$, $R_1$ and $\rho_A$. Since $u$ has no partner, part 4 of Theorem 9.128.9 applies to both coordinates $t \in \{s, s'\}$:
$$\rho_1(t) = \rho_A + p(p - 1)\nu(t) \le R_1 < V_1(t),$$
and by Lemma 9.128.8, part 2, $\rho(aq) = \rho_1(t)$ for every $q \in Q_1(t)$.

Equal values. Let $t_1 \in \{s, s'\}$ have the smaller value (either one if the values are equal), and let $t_2$ be the other. Then $V'(t_1) \ge V'(t_2)$, so $Q_1(t_1) \subseteq Q_1(t_2)$. By Lemma 9.128.4, applied to the coordinate $t_1$ as in Part C of Section 9.128, $\rho_A \ge V'(t_1)$, with attainment in the case of equality, so $Q_1(t_1)$ is not empty. Fix $q \in Q_1(t_1)$. Then $\rho(aq) = \rho_1(t_1)$. Also $q \in Q_1(t_2)$, so $\rho(aq) = \rho_1(t_2)$. Hence $\rho_A + p(p - 1)\nu(t_1) = \rho_A + p(p - 1)\nu(t_2)$. Since $\rho_A$ is finite, $\nu(s') = \nu(s)$, that is, $\nu(s - c) = \nu(s)$.

The equivalent form. If $\nu(c) < \nu(s)$, then $\nu(s - c) = \nu(c) \ne \nu(s)$. If $\nu(c) > \nu(s)$, then $\nu(s - c) = \nu(s)$. Let $\nu(c) = \nu(s)$, and let $r$ be the residue of $c/s$. Then $\nu(s - c) = \nu(s)$ says $r \ne 1$. If $r \in \mathbb F_p^\times$, take $n \in \{1, \dots, p - 1\}$ with $nr = 1$ in $\mathbb F_p$. Then $nc \in S_A$ by part 1, and the residue of $nc/s$ is $1$, so $\nu(s - nc) > \nu(s)$, against what we just proved. Conversely, the two conditions give $\nu(s - c) = \nu(s)$ by the same case split.

(3) Let both radii be attained, and suppose that $c \in S_A$ has $\nu(c) = \nu(s)$. Let $s'$ be as in part 2, so $\nu(s') = \nu(s)$. Then $V'(s') = V'(s)$ and $Q_1(s') = Q_1(s)$. Take $q_1 \in Q_1(s)$ with $\nu(A - q_1^p) = \rho_A$, and $e_1 \in H$ with $\nu(aq_1 - e_1^p) = \rho_1$. The elements $D_2 = A - q_1^p$ and $D_1 = aq_1$ are the same for both coordinates, and by part 2 $\rho_1(s') = \rho_1(s)$, attained by the same $e_1$. Proposition 9.128.12, applied to $s$ and to $s'$, gives
$$\nu(D_1 - e_1^p + D_2s^{p(p-1)}) > \rho_1, \qquad \nu(D_1 - e_1^p + D_2s'^{p(p-1)}) > \rho_1.$$
Subtract: $\nu(D_2) + \nu(s^{p(p-1)} - s'^{p(p-1)}) > \rho_1 = \nu(D_2) + p(p - 1)\nu(s)$. So $(s'/s)^{p(p-1)}$ is a $1$-unit. Let $r$ be the residue of $c/s$. The residue of $s'/s = 1 - c/s$ is $1 - r$, so $(1 - r)^{p(p-1)} = 1$ in $k$. This is $((1 - r)^{p-1})^p = 1$, and the Frobenius map of $k$ is injective, so $(1 - r)^{p-1} = 1$. The roots of $X^{p-1} - 1$ in $k$ are the elements of $\mathbb F_p^\times$. So $1 - r \in \mathbb F_p^\times$, and $r \in \mathbb F_p$. Also $r \ne 0$, since $\nu(c) = \nu(s)$. So $r \in \mathbb F_p^\times$, against part 2. Hence no element of $S_A$ has the value $\nu(s)$, and with part 2 each nonzero $c \in S_A$ has $\nu(c) > \nu(s)$. $\square$

**Corollary 9.134.15 (the boundary is a failure of existential closure).** Let $(F, u)$ be a witness of $X^{\rm b}$, and let (C) hold. Then $\rho_A$ is finite, the conclusions of Theorem 9.134.14 hold, and $H$ is not existentially closed in $N$. More precisely:

1. Take $c_0 \in H$ with $\nu(s - c_0) > \nu(s)$, and $d \in H$ with $\nu(d) = \nu(s - c_0)$. The existential sentence
$$\exists X_0\,\exists X_1\ \ \big(X_0^p - aX_0 = AX_1^{p^2}\ \wedge\ \mathrm{Div}(d, X_1 - c_0)\big)$$
holds in $N$ and fails in $H$.
2. If $\rho_A$ and $\rho_1$ are both attained, take $g \in H$ with $\nu(g) = \nu(s)$. The existential sentence
$$\exists X_0\,\exists X_1\ \ \big(X_0^p - aX_0 = AX_1^{p^2}\ \wedge\ X_1 \ne 0\ \wedge\ \mathrm{Div}(X_1, g)\big)$$
holds in $N$ and fails in $H$.

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found the proof correct, relative to the results that Theorem 9.134.14 uses and to Corollary 9.124.39, Remark 9.124.43 and Theorem 9.124.15, part 1.

This statement is not in Lean.

*Proof.* Suppose that $\rho_A = \infty$. Then $A = \beta^p$ with $\beta \in H^\times$, and Corollary 9.124.39 gives $N = h(H(T'))$ for an explicit $T'$, since (b) holds (Remark 9.124.43). By (HF), $T'$ is a partner of $u$, against Theorem 9.124.15, part 1. So $\rho_A$ is finite, and Theorem 9.134.14 applies.

(1) By (TT), $\nu(s) < \delta$, so some $c_0 \in H$ has $\nu(s - c_0) > \nu(s)$. By (I), $\nu(s - c_0) \in \Gamma$, so there is $d \in K_0$ with this value. The sentence holds in $N$ with $(X_0, X_1) = (\psi, s)$. Let $(e, c)$ be a solution in $H$. Then $c \in S_A$, and $\nu(s - c) \ge \min(\nu(s - c_0), \nu(c_0 - c)) \ge \nu(d) > \nu(s)$. This contradicts Theorem 9.134.14, part 2.

(2) Again $g$ exists by (I). The sentence holds in $N$ with $(\psi, s)$, since $s \ne 0$. A solution $(e, c)$ in $H$ has $c \in S_A$, $c \ne 0$ and $\nu(c) \le \nu(s)$. This contradicts Theorem 9.134.14, part 3. $\square$

Why do the values alone not decide whether $S_A$ has elements of value between $\nu(s)$ and $\Theta$? The next identity shows where the threshold $\Theta$ comes from.

**Remark 9.134.16 (the linear term).** Let $q_0, q_1 \in H$, and put $D_2 = A - q_1^p$, $D_1 = aq_1$ and $D_1' = D_1 - q_0^p$. Then for each $c \in H$,
$$Ac^{p^2} = \mathrm{AS}_a(q_1c^p + q_0c) + D_2c^{p^2} + D_1'c^p + aq_0c.$$
Let $q_0^p$ approximate $D_1$, so that $\nu(q_0) = \nu(D_1)/p$. Then the linear term $aq_0c$ has the value $\nu(a) + \nu(D_1)/p + \nu(c)$, and this exceeds $\kappa$ if and only if $\nu(c) > \Theta$. So the argument of Theorem 9.134.14, part 1, produces no element of $S_A$ with value at most $\Theta$. Whether a $c$ of smaller value lies in $S_A$ depends on the class of $aq_0c$ modulo $\mathrm{AS}_a(H)$, not only on values. This last sentence is a heuristic, not a theorem.

Status: the identity and the threshold are from the mg2h research notes, checked by the referee report on them, which found them correct and checked both by computer. The conclusion is a heuristic, and the report says so.

This statement is not in Lean.

*Proof of the identity.* $\mathrm{AS}_a(q_1c^p + q_0c) = q_1^pc^{p^2} + q_0^pc^p - aq_1c^p - aq_0c$. Add $D_2c^{p^2} = (A - q_1^p)c^{p^2}$, then $D_1'c^p = (aq_1 - q_0^p)c^p$, then $aq_0c$. The sum is $Ac^{p^2}$. For the threshold, $\nu(D_1) = \nu(a) + \nu(A)/p$, so $\nu(a) + \nu(D_1)/p + \nu(c) - \kappa = \nu(c) - \nu(a)/(p(p - 1)) + \nu(A)/p^2 = \nu(c) - \Theta$. $\square$

If $H$ were existentially closed in $N$, every additive step could be moved to a coordinate as close to $s$ as we like, with the constant term removed. For the shape (C), Theorem 9.134.14 says exactly that this move is impossible.

**Proposition 9.134.17 (the move under existential closure).** Assume that $H$ is existentially closed in $N$. Let $N' = L'(\psi) \subseteq N$ be a step with $\mathrm{AS}_a(\psi) = f_0(s) + E$, where $f_0 = \sum_iD_iX^{p^i}$ is additive with $D_i \in H$, and $E \in H$. Then for each $\gamma < \delta$ there are $c, e \in H$ with $\nu(s - c) \ge \gamma$ and $\mathrm{AS}_a(\psi - e) = f_0(s - c)$.

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found the proof correct. It is conditional on the hypothesis that $H$ is existentially closed in $N$, which is open.

This statement is not in Lean.

*Proof.* Since $\gamma < \delta$, some $c_0 \in H$ has $\nu(s - c_0) \ge \gamma$. If $s - c_0$ is not $0$, by (I) some $d \in K_0$ has $\nu(d) = \nu(s - c_0)$; take $d$ with $\nu(d) \ge \gamma$ in any case. The sentence "there are $X_0, X_1$ with $\mathrm{AS}_a(X_0) = f_0(X_1) + E$ and $\mathrm{Div}(d, X_1 - c_0)$" holds in $N$ with $(\psi, s)$. So it has a solution $(e, c)$ in $H$. Then $\nu(s - c) \ge \min(\nu(s - c_0), \nu(c_0 - c)) \ge \nu(d) \ge \gamma$, and since $f_0$ is additive, $f_0(s) + E - \mathrm{AS}_a(e) = f_0(s) + E - f_0(c) - E = f_0(s - c)$. $\square$

### Part D. The structural statement and the question (Q-EC)

**Theorem 9.134.18 (the common obstruction).** Let $(F, u)$ be a witness of $X^{\rm b}$.

1. $H$ is existentially closed in $h(H(y))$ for each $y \in N \setminus H$. Also $N \ne h(H(y))$ for each $y \in N$.
2. If $u$ is in Case II, then $H$ is not existentially closed in $N$. By Theorem 9.128.19, part 2, the expansion of $u$ then has a tie.
3. If $N = L'(\psi)$ has the shape (C) for some $s$ and $\psi$, then $H$ is not existentially closed in $N$.
4. If $N = L'(\psi)$ has a representative $As^p + Bs + E$ for some $s$ and $\psi$, then $E \notin W$, $\rho \le R$, and $H$ is not existentially closed in $N$.

So if $H$ is existentially closed in $N$, then $u$ is in Case I, and $N$ has no one-step presentation over any $L' = h(H(s))$ of the shape (C) or with a representative $As^p + Bs + E$.

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found the proof correct. Parts 1 and 2 need nothing from Section 9.128 except Theorem 9.128.19 for the tie. Parts 3 and 4 are relative to Theorems 9.128.5 and 9.128.9, Lemma 9.128.8, Corollary 9.128.7 and Proposition 9.128.12.

This statement is not in Lean.

*Proof.* (1) The first claim is Theorem 9.134.7. If $N = h(H(y))$, then $y$ is a partner of $u$ by (HF), against Theorem 9.124.15, part 1. (2) This is Proposition 9.134.11. (3) This is Corollary 9.134.15. (4) A representative means that $\mathrm{AS}_a(\psi + c') = As^p + Bs + E$ for some $c' \in L'$, and $\psi + c'$ generates the same step $N = L'(\psi + c')$. If $E \in W$, the last sentence of Proposition 9.134.13 gives $N = h(H(T))$, and then $T$ is a partner by (HF), against Theorem 9.124.15, part 1. So $E \notin W$, and Proposition 9.134.13, parts 2 and 3, with $N' = N$, gives the rest. $\square$

So the three configurations that Section 9.128 leaves open on $X^{\rm b}$ are one configuration. At a witness of $X^{\rm b}$ in any of them, existential closure of $H$ in $N$ fails, and by part 1 the failure cannot be seen inside one field $h(H(y))$.

**Question 9.134.19 ((Q-EC)).** Let $F$ be a datum of T5-R in cell 4 with $\tau(F) = 2$, and let $u \in N$ satisfy (b). Is $H = h(K_0(u))$ existentially closed in $N$, in the language $\mathcal L_{\rm div}$?

Status: open. A question of this project from the mg2h research notes, checked by the referee report on them. When $D(H)$ is empty, it is the first question of Question 9.59.27 at $s_1 = u$ (Proposition 9.134.20). When $D(H)$ is not empty, $u$ does not satisfy condition (i) of Section 9.59, and (Q-EC) is a new question, not recorded before in the handbook. No known general theorem gives a positive answer. Kuhlmann's theorems that a tame field is existentially closed in each extension with a torsion-free quotient of value groups and a separable residue extension [Kuh16], and the analogue for separably tame fields and separable extensions [KP16], need a $p$-divisible value group, and $\Gamma \cong \mathbb Z^m$ is not $p$-divisible. A positive answer is a reformulation that collects three configurations, not a reduction to an easier statement. The converse is also open: under (b), if $H$ is existentially closed in $N$, does $u$ have a partner? Corollary 9.134.9 proves only that a partner gives existential closure.

This statement is not in Lean.

A positive answer to (Q-EC) at a witness of $X^{\rm b}$ excludes Case II, with or without a tie, the shape (C) in both subcases of the boundary, and every one-step representative $As^p + Bs + E$ of $N$ (Theorem 9.134.18). It does not exclude $X^{\rm b}$ by itself: the general representatives of item 5 of "What stays open" remain.

**Proposition 9.134.20 (empty $D(H)$ and Question 9.59.27).** Let $(F, u)$ be a witness of $X^{\rm b}$ with $D(H)$ empty. Then $u$ satisfies (FD) and (i) (Proposition 9.128.17, part 1), so $s_1 = u$ is admissible in Question 9.59.27, with $E_{s_1} = H$ and $N_2 = N$. Also:

1. If $u$ is in Case II, or $N$ has the shape (C), or $N$ has a one-step representative $As^p + Bs + E$, then the first question of Question 9.59.27 has a negative answer at $s_1 = u$.
2. If $u$ is in Case I, then $F$ gives a positive answer to Question 9.59.28 at $F$ and a negative answer to Question 9.59.26 (Proposition 9.128.17, part 3).
3. So if the first question of Question 9.59.27 has a positive answer at $s_1 = u$ for each such witness, then every witness of $X^{\rm b}$ with $D(H)$ empty is in Case I, avoids the shape (C) and the one-step representatives $As^p + Bs + E$, and answers Question 9.59.28 positively and Question 9.59.26 negatively at $F$.

By Remark 9.128.13, when $D(H)$ is empty only the boundary subcase with both radii attained is left for the shape (C), and Theorem 9.134.14, part 3, applies to it.

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found the proof correct, relative to Proposition 9.128.17 (and so to Theorem 9.59.22 and Corollary 9.70.4) and to Theorem 9.134.18.

This statement is not in Lean.

*Proof.* Proposition 9.128.17, part 1, gives (FD) and (i) for $s_1 = u$. Then $E_{s_1} = h(k(x, u)) = H$, and $N_2 = N$. Part 1 is Theorem 9.134.18, parts 2 to 4. For Case II only Proposition 9.134.11 is needed. Part 2 is Proposition 9.128.17, part 3, which applies because $F \in X_x$. Part 3 combines parts 1 and 2. $\square$

**Remark 9.134.21 (the second question of Question 9.59.27).** When $D(H)$ is empty, $H$ is algebraically maximal (Theorem 9.124.28), and $s_1 = u$ is admissible in Question 9.59.27. The second question there asks whether $E_{s_1} = H$ is existentially closed in each immediate function field of transcendence degree $1$ over it. Its Status says that it is the question after Proposition 2.6.24, with $E_{s_1}$ as the base in place of $K_0^h$. By Corollary 9.134.10, $H$ is existentially closed in $N$ if and only if it is existentially closed in each finitely generated subfield $H(z_1, \dots, z_n)$ of $N$, and these are immediate function fields of transcendence degree $1$ over $H$ or $H$ itself. So a positive answer to the second question of Question 9.59.27 at $s_1 = u$ implies (Q-EC) at $u$. When $D(H)$ is not empty, Theorem 9.134.7 is the strongest form proved here: it gives existential closure in each $h(H(y))$, but not in $N$.

Status: a remark of this project from the mg2h research notes, checked by the referee report on them, with its repair R7, which we apply: the remark refers to the second question of Question 9.59.27, and it adds the reduction to finitely generated subfields.

This statement is not in Lean.

### Part E. Dependent and independent twisted steps

Kuhlmann divides Artin-Schreier defect extensions into dependent and independent ones. The next theorem gives the twisted form for the steps of $N$. The dichotomy is about the distance $\mu$ from the generator to $L'$.

**Theorem 9.134.22 (the twisted dichotomy).** Let $N' = L'(\psi) \subseteq N$ be a step with $\psi^p - a\psi = b \in L'$ and $a \in K_0^\times$. Put $\mu = \operatorname{dist}(\psi, L')$.

1. $\mu \le \nu(a)/(p - 1)$, and $\mu$ is not attained.
2. (Dependent.) Let $\mu < \nu(a)/(p - 1)$. Let $c \in L'$ with $g = \nu(\psi - c) > p\mu - \nu(a)$, and such $c$ exist. Put $\eta_c = (b + ac)^{1/p}$. Then $\eta_c$ is purely inseparable of degree $p$ over $L'$, $\operatorname{dist}(\eta_c, L') = \mu$ is not attained, so $\eta_c$ is a defect center of $L'$ (Definition 9.124.1), and $\nu(\psi - \eta_c) = (\nu(a) + g)/p > \mu$. So $\psi$ lies in a purely inseparable defect ball of $L'$.
3. (Independent.) Let $\mu = \nu(a)/(p - 1)$. Then $\nu(\psi - \eta) \le \mu$ for each $\eta \in L'^{1/p}$. So $\psi$ lies in no defect ball of $L'$ whose center is purely inseparable of degree $p$ over $L'$.
4. Assume that $u$ satisfies (b). If $a = 1$, then $D = D_H(b) = p\mu$ in the frame $(H, L', s)$. If the step is Galois and $\lambda \in H$ with $\lambda^{p-1} = a$ (Lemma 9.128.15), then the class $[b/\lambda^p]_{L'}$ has $D = p(\mu - \nu(a)/(p - 1))$. In both cases, "independent" means $D = 0$, and "dependent" means $D < 0$.

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found parts 1 to 3 correct, and part 4 correct with its repair R5, which we apply: part 4 is proved under (b) through (AC), (TT), Theorem 9.128.1 and Lemma 9.6.4, not through Lemma 9.75.1, which needs an algebraically maximal base, and after the rescaling by $\lambda$ it reads $D = p(\mu - \nu(a)/(p - 1))$. For $a = 1$ this is Kuhlmann's distinction between dependent and independent Artin-Schreier defect extensions [Kuh10b], in the frame $(H, L', s)$.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.124.31, $(p - 1)\nu(\psi - c) < \nu(a)$ for each $c \in L'$, so $\mu \le \nu(a)/(p - 1)$. Also $\mu \ge \nu(\psi)$ is finite. $N'/L'$ is immediate by (I), so $\mu$ is not attained by Lemma 9.124.2.

(2) First, $(\psi - \eta_c)^p = \psi^p - \eta_c^p = (a\psi + b) - (b + ac) = a(\psi - c)$, so $\nu(\psi - \eta_c) = (\nu(a) + g)/p$. This is greater than $\mu$ if and only if $g > p\mu - \nu(a)$. Now $p\mu - \nu(a) < \mu$ is the hypothesis $\mu < \nu(a)/(p - 1)$, and $\nu(\psi - c)$ comes as close to $\mu$ as we like, so such $c$ exist. For $c' \in L'$, $\nu(\psi - c') < \mu < \nu(\psi - \eta_c)$, so $\nu(\eta_c - c') = \nu(\psi - c')$. Hence $\operatorname{dist}(\eta_c, L') = \mu$, and it is not attained. In particular $\eta_c \notin L'$. Since $\eta_c^p \in L'$, $\eta_c$ is purely inseparable of degree $p$ over $L'$. It is algebraic over $L'$ with a finite distance that is not attained, so it is a defect center, and $\nu(\psi - \eta_c) > \mu$ puts $\psi$ in its ball.

(3) Let $\eta \in L'^{1/p}$ with $\nu(\psi - \eta) > \mu$, and put $c'' = \eta^p - b \in L'$. Then $a\psi - c'' = \psi^p - \eta^p = (\psi - \eta)^p$ has a value greater than $p\mu = \nu(a) + \mu$. So $\nu(\psi - c''/a) > \mu$, against the definition of $\mu$. Each element that is purely inseparable of degree $p$ over $L'$ lies in $L'^{1/p}$.

(4) Let $a = 1$. The class is $[b]_{L'} = \{\wp(\theta') : \theta' \in \psi + L'\}$. Each $\theta' \in \psi + L'$ lies in $N \setminus L'$, so it is transcendental over $H$ by (AC), and a t-element over $H$ by (TT). Theorem 9.128.1 with $a = 1$ gives $\operatorname{dist}(\wp(\theta'), H) \le 0$. So Lemma 9.6.4, with $L = H$ and $\vartheta = \theta'$, gives $\operatorname{dist}(\wp(\theta'), H) = p\operatorname{dist}(\theta', H)$. By Definition 9.32.1, part 3, $D = \sup_{\theta'}\operatorname{dist}(\wp(\theta'), H) = p\sup_{\theta'}\operatorname{dist}(\theta', H)$. For $\theta' = \psi + c$, $\operatorname{dist}(\theta', H) \ge \nu(\theta')$, using the point $0 \in H$, and $\sup_c\nu(\psi + c) = \mu$. Also $\operatorname{dist}(\theta', H) \le \operatorname{dist}(\theta', L') = \mu$, since $H \subseteq L'$. So $D = p\mu$. With $a = 1$, part 1 gives $\mu \le 0$, and $\mu = 0$ is the independent case.

For a Galois step, Lemma 9.128.15 gives $\lambda \in H$ with $\lambda^{p-1} = a$, and $\varphi = \psi/\lambda$ satisfies $\wp(\varphi) = b/\lambda^p$, with $N' = L'(\varphi)$. Then $\operatorname{dist}(\varphi, L') = \mu - \nu(\lambda) = \mu - \nu(a)/(p - 1)$, and the case $a = 1$ applied to $\varphi$ gives $D = p(\mu - \nu(a)/(p - 1))$. $\square$

**Remark 9.134.23 (the first-order tests as rescaled centers).** In the shape (C), take $c = 0$ in Theorem 9.134.22, part 2. Then $\eta_0 = (As^{p^2})^{1/p} = A^{1/p}s^p$, and for $y = \psi/s^p$, the element after Lemma 9.128.4, we have
$$y - A^{1/p} = \frac{\psi - \eta_0}{s^p}.$$
The center $A^{1/p}$ lies in $H^{1/p}$. So the test of $y$ against $A$ in Section 9.128 is a dependent center of $L'$, rescaled by a power of $s$ to a center over $H$. This identity is exact. The reading that the tests of Theorem 9.128.9 and Proposition 9.128.16 all arise in this way, and that the boundary is where the best rescaled center sits exactly at its radius, is an interpretation, not a theorem.

Status: the identity is from the mg2h research notes, checked by the referee report on them, which found it correct. The rest is labelled as an interpretation.

This statement is not in Lean.

**Proposition 9.134.24 (independence does not give a generator by itself).** Assume that $u$ satisfies (b). Let $N' = L'(\psi)$ be a step with $\wp(\psi) = b$, and let it be independent, so $D = 0$. Then $\psi + L'$ contains some $T$ with $N' = h(H(T))$ if and only if $D = 0$ is attained and $\delta \in \Gamma$. When $D(H)$ is empty, the only ways in which an independent step can fail to have such a $T$ are (F-u), $D$ not attained, and (F-0), $D = 0$ attained and $\delta \notin \Gamma$.

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found the proof correct, relative to Proposition 9.128.14 and Theorems 9.75.2 and 9.75.8.

This statement is not in Lean.

*Proof.* By Proposition 9.128.14, such a $T$ exists if and only if (C-step) holds for $[b]_{L'}$: $D$ is attained, $D - \delta \in \Gamma$, and, if $D < 0$, a condition on the polynomial maximizers. At $D = 0$ the last condition is empty and $D - \delta \in \Gamma$ means $\delta \in \Gamma$. When $D(H)$ is empty, $H$ is algebraically maximal (Theorem 9.124.28), and Theorem 9.75.8 lists the failures of (C-step) as (F-u), (F-0) and (F-P). The failure (F-P) needs $D < 0$. $\square$

So independence, $\mu = \nu(a)/(p - 1)$, is the twisted form of $D = 0$, and it does not give a generator from the distance alone. Dependence, $\mu < \nu(a)/(p - 1)$, gives purely inseparable defect centers of $L'$ that $N$ meets. Condition (b) speaks only of the defect centers of $H$, so it does not exclude these. Whether (b) forces one of the two cases at the steps of a witness of $X^{\rm b}$ is open.

### Part F. The two-index tie

Theorem 9.128.19 shows that in Case II with (b) the minimum $m_0$ is attained at two or more indices. Its proof uses one test element $h'$, built from the expansion with one index removed. The next proposition shows that the analogous test elements give no contradiction when the minimum is attained at exactly two indices.

**Proposition 9.134.25 (the test elements in a two-index tie).** Assume that $u$ satisfies (b) and is in Case II. Let the minimum $m_0$ be attained at exactly two indices $i \ne j$. For $l \notin \{i, j\}$ fix $c_l \in H$ with $\nu(x^l) + p\nu(w_l - c_l) > m_0$, and put
$$h' = \frac{u - \sum_{l \notin \{i, j\}}x^lc_l^p}{x^i} \in H.$$
For $c_j \in H$ put $h'' = h' - x^{j-i}c_j^p$ and $r_j = \nu(x^{j-i}) + p\nu(w_j - c_j)$. Then:

1. $\nu(w_i^p - h'') = r_j$;
2. $\rho(h'') = r_j$, and it is attained;
3. $r_j \notin p\Gamma$.

So for each $c_j$, the element $y = w_i$ and $h = h''$ satisfy Lemma 9.128.4, part 2, with equality at an attained radius, and part 1 of that lemma holds too. These test elements give no contradiction.

Status: a result of this project from the mg2h research notes, checked by the referee report on them, which found the proof correct, with its repair R6, which we apply: the statement covers only the test elements of the proof of Theorem 9.128.19, part 2, and only ties at two indices. It does not say that every one-variable test is consistent with a tie, and it says nothing about ties at three or more indices. The coset step was also checked by computer.

This statement is not in Lean.

*Proof.* The numbers $c_l$ exist as in the proof of Theorem 9.128.19, part 2. By Theorem 9.128.19, part 1, $m_0 = r$ is finite. So $\delta_i$ and $\delta_j$ are finite, and $w_i, w_j \notin H$. By (AC) and (TT) they are t-elements over $H$, so $\nu(w_j - c_j) < \delta_j$ and $\nu(w_i - c) < \delta_i$ for all $c, c_j \in H$.

Put $R' = \sum_{l \notin \{i, j\}}x^{l-i}(w_l^p - c_l^p)$. Each term has a value greater than $m_0 - \nu(x^i) = p\delta_i$, so $\nu(R') > p\delta_i$. The tie says $\nu(x^{j-i}) + p\delta_j = p\delta_i$, so $r_j < p\delta_i < \nu(R')$. Since $u = \sum_lx^lw_l^p$, we have $h' = w_i^p + x^{j-i}w_j^p + R'$.

(1) $w_i^p - h'' = -\big(x^{j-i}(w_j^p - c_j^p) + R'\big)$. The first term has the value $r_j < \nu(R')$, so the sum has the value $r_j$.

(2) For $c \in H$,
$$h'' - c^p = (w_i^p - c^p) + x^{j-i}(w_j^p - c_j^p) + R'.$$
By (I), the first term has a value in $p\Gamma$, and the second has its value in $\nu(x^{j-i}) + p\Gamma$. The entries of $j - i$ lie strictly between $-p$ and $p$ and are not all $0$, and $\nu(x_1), \dots, \nu(x_m)$ is a basis of $\Gamma$. So $\nu(x^{j-i}) \notin p\Gamma$, and the two cosets differ. Both values are less than $p\delta_i < \nu(R')$. So $\nu(h'' - c^p) = \min(p\nu(w_i - c), r_j) \le r_j$. Since $r_j/p < \delta_i$, some $c \in H$ has $\nu(w_i - c) > r_j/p$, and for it $\nu(h'' - c^p) = r_j$. So $\rho(h'') = r_j$, and it is attained.

(3) $r_j \in \nu(x^{j-i}) + p\Gamma$, and this coset is not $p\Gamma$. $\square$

So the test elements of Theorem 9.128.19 do not decide the two-index tie. Existential closure does: Proposition 9.134.11 needs no (b) and no tie. A positive answer to (Q-EC) excludes Case II outright. Whether (b) can hold in Case II with a tie, at two indices or at more, is open. A move from $u$ to a Case I element, such as $u + ct_1$, gives no uniform control of (b), and we claim nothing for it.

### What stays open

M2 (Definition 9.113.1, part 2) is not proved. HR-NG2 is not proved. Target T5 is not proved, and the open problem of this volume, $\mathrm{Res}(p, 4)$ (Definition 2.2.1, Conjecture 2.2.2), is not proved. These items stay open.

1. (Q-EC) (Question 9.134.19): under (b), is $H$ existentially closed in $N$?
   - When $D(H)$ is empty, it is the first question of Question 9.59.27 at $s_1 = u$ (Proposition 9.134.20). When $D(H)$ is not empty, it is a new question.
   - No known general theorem gives it. The theorems for tame and separably tame fields need a $p$-divisible value group, and $\Gamma \cong \mathbb Z^m$ is not $p$-divisible.
   - A positive answer to the second question of Question 9.59.27 at $s_1 = u$ implies (Q-EC) at $u$ (Remark 9.134.21). This section does not say that Question 9.59.27 is expected to have a positive answer.
   - The literal questions of Question 9.59.27 may fail. Existential closure forces $N_2/E_{s_1}$ to be separable (compare Exercise 3), so the useful form of these questions adds the hypothesis that $N_2/E_{s_1}$ is separable. A later analysis treats this.
   - The converse is open: under (b), does existential closure of $H$ in $N$ give a partner?
   - A positive answer does not exclude $X^{\rm b}$ by itself, because the general representatives of item 5 remain.
2. The boundary of the shape (C), now constrained by Theorem 9.134.14:
   - (a) both radii attained: $S_A$ has no nonzero element of value at most $\nu(s)$;
   - (b) both radii not attained: $S_A$ has no element of value less than $\nu(s)$, and none of value $\nu(s)$ whose residue against $s$ lies in $\mathbb F_p^\times$.
   It is open whether either subcase occurs in a field of $X^{\rm b}$, and whether $S_A$ can have nonzero elements with value in $(\nu(s), \Theta]$. No field that realizes (C) is known.
3. Part 3 of Theorem 9.124.36 when $E \notin W$. It is reduced to (b), $\rho \le R$ and $H$ not existentially closed in $N'$ (Proposition 9.134.13). Whether this occurs is open.
4. Whether (b) forces the twisted steps to be dependent or independent (Theorem 9.134.22). For independent Galois steps, a generator in $\psi + L'$ still needs (C-step) (Proposition 9.134.24). For non-Galois steps, the frame theory over $H(\lambda)$ and the descent are open, as in Section 9.128.
5. (PQ$_{\rm b}$) for general representatives, as in item 4 of "What stays open" in Section 9.128:
   - (a) additive representatives with $n \ge 2$ beyond the shape (C). If $H$ is existentially closed in $N$, they can be moved to $E = 0$ with $\delta - \nu(s')$ as small as we like (Proposition 9.134.17), but no rigidity is known outside (C);
   - (b) representatives that are not additive;
   - (c) a failure of (C-step) at a step of a witness of $X^{\rm b}$;
   - (d) partners outside the cosets $\psi + L'$;
   - (e) steps of degree $p^e$ with $e \ge 2$ that do not split.
6. Case II: whether (b) can hold with a tie, at two indices or at three or more. Proposition 9.134.25 covers only the test elements of the proof of Theorem 9.128.19, part 2, and only ties at two indices. A positive answer to (Q-EC) closes this item.
7. Whether $D(H)$ is empty for some first entry of Case I of a witness of $X^{\rm b}$. If it is, Question 9.59.28 has a positive answer and Question 9.59.26 a negative answer at that $F$ (Proposition 9.128.17), and the first question of Question 9.59.27 at $s_1 = u$ has a negative answer unless the witness avoids every shape of Theorem 9.134.18.
8. $n \ge 3$: the tie at both levels (item 2 of "What stays open" in Section 9.128) remains a heuristic. No analogue of Theorem 9.134.14 is proved for $n \ge 3$.
9. (NB): whether $X^{\rm nb}$ is empty. Nothing here decides it.
10. (MG)$_2$ itself, through Corollary 9.124.17.

### Exercises

1. Show that $\mathrm{Div}(x, y)$ is equivalent to "there is $z$ with $xz = y$ and $\mathrm{Div}(1, z)$" in every valued field, including the case $x = 0$. *Hint:* if $x = 0$, both sides say $y = 0$.
2. Let $L \subseteq L'$ be fields, and let $L$ be existentially closed in $L'$ in the language of rings. Show that $L$ is relatively algebraically closed in $L'$. *Hint:* if $z \in L'$ is algebraic over $L$ with minimal polynomial $g$ of degree at least $2$, the sentence "there is $X$ with $g(X) = 0$" holds in $L'$.
3. Let $L$ be existentially closed in $L'$, in the language of rings. Show that $L'/L$ is separable. *Hint:* if $(b_1, \dots, b_n)$ in $L$ is $p$-independent over $L^p$ but $p$-dependent in $L'$, write a sentence with the unknowns $Y_i$ and the parameters $b_1, \dots, b_n$. Compare Proposition 9.134.11.
4. In Lemma 9.134.5, let $g = X - r_0$ with $r_0 \in H$. Find the best $\gamma$, and check that the conclusion says $\nu(c - r_0) = \nu(y - r_0)$ when $\nu(y - c) > \nu(y - r_0)$. *Hint:* there is one root.
5. Check the identity of Remark 9.134.16 for $p = 2$ by expanding both sides. *Hint:* $\mathrm{AS}_a(q_1c^2 + q_0c) = q_1^2c^4 + q_0^2c^2 - aq_1c^2 - aq_0c$.
6. Show that the solutions of $(1 - r)^{p(p-1)} = 1$ in an algebraically closed field of characteristic $p$ are exactly the $r \in \mathbb F_p$ with $r \ne 1$. *Hint:* the Frobenius map is injective, and $X^{p-1} - 1$ has the $p - 1$ roots $\mathbb F_p^\times$.
7. In Proposition 9.134.25 with $m = 1$ and $p = 2$, let $i = 0$ and $j = 1$. Write $h''$, and check that $r_1 = \nu(x_1) + 2\nu(w_1 - c_1)$ is not in $2\Gamma$. *Hint:* $\Gamma = \mathbb Z\nu(x_1)$.
8. In Theorem 9.134.22, part 4, with $p = 3$ and $a = x_1^2$, write $\lambda$ and the formula for $D$. *Hint:* Lemma 9.128.15 and Exercise 6 of Section 9.128.

### What this section does not prove

1. It does not prove M2 (Definition 9.113.1, part 2). It does not prove (MG)$_2$, HR-NG2 or Target T5.
2. It does not prove $\mathrm{Res}(p, 4)$. The open problem of this volume (Definition 2.2.1, Conjecture 2.2.2) stays open.
3. It does not prove (NB) or (PQ$_{\rm b}$).
4. It does not answer (Q-EC), in either direction. It does not answer Question 9.59.27.
5. It does not show that $H$ is existentially closed in $N$ for any witness of $X^{\rm b}$. Theorem 9.134.7 reaches only the fields $h(H(y))$.
6. It does not close the boundary of the shape (C), and it constructs no field that realizes (C).
7. It does not prove part 3 of Theorem 9.124.36 when $E \notin W$.
8. It does not decide whether the twisted steps of a witness of $X^{\rm b}$ are dependent or independent.
9. It does not decide whether (b) can hold in Case II, with a tie at two or at more indices.
10. The reading of Remark 9.134.23 and the last sentence of Remark 9.134.16 are heuristics, not theorems.
11. It does not change the earlier sections. It does not formalize any statement in Lean.

### The next step

The tests come in this order.

1. (Q-EC) for one witness of $X^{\rm b}$, if one can be built. A sentence that holds in $N$ and fails in $H$ needs at least two elements of $N$ that do not lie in one field $h(H(y))$ (Theorem 9.134.7). Look for such a pair in the boundary subcase with both radii attained, where Theorem 9.134.14, part 3, gives the gap in $S_A$.
2. Whether $S_A$ can contain an element of value in $(\nu(s), \Theta]$. This is a question about the class of $aq_0c$ modulo $\mathrm{AS}_a(H)$ (Remark 9.134.16).
3. The second question of Question 9.59.27 at an algebraically maximal first level, with the added hypothesis that the extension is separable. A positive answer of this form would give (Q-EC) at $u$ whenever $N/H$ is separable, by the argument of Remark 9.134.21, since each subfield of $N$ that contains $H$ is then separable over $H$. In Case II, $N/H$ is not separable (Proposition 9.128.18), and (Q-EC) fails there by Proposition 9.134.11.
4. Whether (b) forces dependence or independence at the steps of a witness of $X^{\rm b}$ (Theorem 9.134.22).

### Status

- Lemma 9.134.2, Lemma 9.134.5, Corollary 9.134.6, Theorem 9.134.7, Remark 9.134.8, Corollary 9.134.9, Propositions 9.134.11 and 9.134.13, Theorem 9.134.14, Corollary 9.134.15, Remark 9.134.16, Proposition 9.134.17, Theorem 9.134.18, Question 9.134.19, Proposition 9.134.20, Remark 9.134.21, Theorem 9.134.22, Remark 9.134.23 and Propositions 9.134.24 and 9.134.25 come from the safe list of the referee report on the mg2h research notes. The report found no false claim and no gap that affects a stated result. Its repairs, which we apply: Theorem 9.134.7 is Lemma 26 of [Kuh01], quoted in the proof of Proposition 2.6.24 and applied through (TT), and Remark 9.134.8 is rewritten (R1); Lemma 9.134.5 cites Lemma 9.6.1, parts 1 and 2, and Lemma 9.124.25, and the distances increase strictly to $\delta_y$ (R2); Corollary 9.134.9, part 2, treats $T \in H$ (R3); the claim after Corollary 9.134.6 is restricted to the tests that apply Lemma 9.128.4, part 2, and Lemma 9.128.4, part 1, Proposition 9.128.12, Theorem 9.128.1 and Propositions 9.26.6 and 9.26.18 are named as tests of another kind (R4); Theorem 9.134.22, part 4, is proved under (b) through Lemma 9.6.4, and the rescaled form is $D = p(\mu - \nu(a)/(p - 1))$ (R5); Proposition 9.134.25 covers only the test elements of Theorem 9.128.19, part 2, and only two-index ties (R6); Remark 9.134.21 refers to the second question of Question 9.59.27 and adds the reduction to finitely generated subfields (R7); the citations are to the numbers of Section 9.128 (R8). We also add, from the report, the criterion at the end of Proposition 9.134.13, Corollary 9.134.10, and the cautions in the Status of Question 9.134.19.
- Dropped from the notes: the claim that HR-NG2 is equivalent to the narrow statement (MG)$_2^{\rm free}$ (Section 9.113 shows only that (TERM)$_{\tau=2}$ makes HR-NG2 hold, and Corollary 9.118.12, part 3, identifies (MG)$_2$ with the narrow statement); the claim that a Taylor argument gives the upper bound of Proposition 9.26.6, which the notes do not prove; the claim that every earlier first-order test is a case of Corollary 9.134.6; and the claim that the Case II tie is consistent with every one-variable test.
- Written for this section: Part A (Definition 9.134.1, Lemma 9.134.3 and Remark 9.134.4, as a summary of standard facts), Example 9.134.12, the exercises, and the motivation of each part.
- Computation: the value arithmetic of Theorem 9.134.14 was checked with exact rationals by a python3 script of the mg2h research notes (server1, `~/t5-mg2h/rigidity.py`, 1834 cases), and, independently, by a script of the referee report (server1, `~/t5-mg2href/check.py`, seed 77123). The second script also checked the identities of Proposition 9.134.13, part 1, Remark 9.134.16 and Theorem 9.134.22, parts 2 and 3, the residue step of Theorem 9.134.14, part 3, over the fields $\mathrm{GF}(p^k)$ with $p \le 7$ and $p^k \le 400$, and the coset step of Proposition 9.134.25 for all 136670 pairs $i \ne j$ with $p^m \le 400$. Both scripts passed all their assertions. They cover only values and identities, not the field theory, and no proof here depends on them.
- Relativity: Theorem 9.134.7 rests on [Kuh01] or on the saturation proof, and on (TT), (AC) and (I). Theorem 9.134.14, Corollary 9.134.15 and parts 3 and 4 of Theorem 9.134.18 are relative to Section 9.128 (Corollary 9.128.2, Lemmas 9.128.4 and 9.128.8, Theorems 9.128.5 and 9.128.9, Corollary 9.128.7, Proposition 9.128.12). Proposition 9.134.20 is relative to Proposition 9.128.17, hence to Theorem 9.59.22 and Corollary 9.70.4. Proposition 9.134.24 is relative to Proposition 9.128.14 and Theorems 9.75.2 and 9.75.8. Everything uses Section 9.124.
- No proof uses SecondLevelExchange, AlgebraicTypeTermination, Remark 9.86.16, (LOC*), Lemma 9.8.13 or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one theme. Under (b), the first level $H$ looks the same as $N$ from each single element of $N$: by Kuhlmann's lemma, $H$ is existentially closed in each $h(H(y))$. The open configurations of Section 9.128 all need two elements of $N$ at once, and in each of them an explicit existential sentence separates $N$ from $H$. So (Q-EC) collects them in one question. The question has the same form as the questions of Section 2.6 and Section 9.59 on existential closure in immediate function fields, which are open, and the known theorems on tame fields do not reach it, because $\Gamma$ is not $p$-divisible.

- [Kuh01] F.-V. Kuhlmann, Elementary properties of power series fields over finite fields, J. Symbolic Logic 66 (2001), 771-791. Section 2.6 cites this paper as [EP], in its preprint of 28 March 2001. Used: Lemma 26 (preprint numbering), in Theorem 9.134.7 and Remark 9.134.8.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, in Remark 9.134.8, through the proof of Proposition 2.6.24.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used as background only: the notion of dependent and independent defect, in Theorem 9.134.22.
- [Kuh16] F.-V. Kuhlmann, The algebra and model theory of tame valued fields, J. reine angew. Math. 719 (2016), 1-43. Mentioned: the existential closure theorem for tame fields, in the Status of Question 9.134.19, as a result that does not apply here.
- [KP16] F.-V. Kuhlmann and K. Pal, The model theory of separably tame valued fields, J. Algebra 447 (2016), 74-108. Mentioned: the analogue for separably tame fields, in the Status of Question 9.134.19, as a result that does not apply here.
- [EnP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Section 9.128 cites this book as [EP], and Section 3.45 as [EP05]. Used: the characterization of henselian fields by Hensel's lemma (Section 4.1), in Remark 9.134.4.
- [Mar02] D. Marker, Model Theory: An Introduction, Graduate Texts in Mathematics 217, Springer, 2002. Used as background only: existential formulas, elementary extensions, the compactness theorem and saturated models, in Part A.

Cross-references: Section 2.2 (Definition 2.2.1, Conjecture 2.2.2), Section 2.6 (Proposition 2.6.24), Section 3.45 (fact (a)), Section 3.58 (Definition 3.58.2, Lemma 3.58.4), Section 3.60 (Lemma 3.60.3), Section 9.6 (Lemmas 9.6.1 and 9.6.4), Section 9.26 (Definition 9.26.2, Propositions 9.26.6 and 9.26.18), Section 9.32 (Definition 9.32.1), Section 9.59 (conditions (i) and (FD), Proposition 9.59.13, Theorem 9.59.22, Questions 9.59.26, 9.59.27 and 9.59.28), Section 9.70 (Corollary 9.70.4), Section 9.75 (Theorems 9.75.2 and 9.75.8), Section 9.113 (Definition 9.113.1), Section 9.118 (Corollary 9.118.12), Section 9.124 (Definition 9.124.1, Lemmas 9.124.2, 9.124.25, 9.124.31 and 9.124.32, Theorems 9.124.5, 9.124.15, 9.124.28 and 9.124.36, Corollaries 9.124.11, 9.124.17, 9.124.19 and 9.124.39, Propositions 9.124.24 and 9.124.27, Remark 9.124.43), Section 9.128 (Theorem 9.128.1, Corollaries 9.128.2 and 9.128.7, Lemmas 9.128.4, 9.128.8 and 9.128.15, Theorems 9.128.5, 9.128.9 and 9.128.19, Propositions 9.128.11, 9.128.12, 9.128.14, 9.128.16, 9.128.17 and 9.128.18, Remark 9.128.13).
