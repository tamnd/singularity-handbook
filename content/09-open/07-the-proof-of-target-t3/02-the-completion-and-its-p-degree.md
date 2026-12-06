---
title: The completion and its p-degree
nodes: []
sources: [Kuh-book, Mat, Lan02, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The completion and its p-degree

This section studies the completion $\hat F$ of a field $F$ of the Setting and its $p$-degree $[\hat F : \hat F^p] = p^d$. The integer $d$ decides which case of Theorem 7.1.3 applies to $F$. We prove the bounds $s \le d \le m + 1$ (Lemma 7.2.3). We prove that $d \le m$ when $F$ lies in the closure of the algebraic closure of a subfield $k(z)$ with $m$ generators (Corollary 7.2.13). We prove that $d = m + 1$ exactly when the generators of $F^h$ are analytically bounded (Theorem 7.2.15), and we give five equivalent forms of $d \le m$ (Corollary 7.2.18). We compute $s$ and $d$ for examples with $m = 1$.

The numbered statements come from Sections 6.1 and 6.8, and each one names the statement that it restates. Every proof is written out here in full, in more steps than the first version in Chapter 6 had. This section is now the only home of these proofs, and Chapter 6 points here. Three gaps of the earlier proofs in Chapter 6 are closed by Remarks 7.2.17 and 7.2.19 and by the proof of Proposition 7.2.11.

### Setting and notation

The Setting is that of Definition 7.1.1. So $k$ is an algebraically closed field of characteristic $p$, and $(F, \nu)$ is a valued function field over $k$. Its transcendence degree over $k$ is $m + 1$, the valuation has rank one, the value group $\Gamma_F$ has rational rank $m$, and the residue field is $k$. Let $s$ denote $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$.

Some statements hold in more generality. Then they say so. A *valued field of rank one* in this section has a valuation $\nu$ with real values that is not trivial, unless the statement says otherwise.

Let $L$ be a field of characteristic $p$. The set $L^p = \{a^p : a \in L\}$ is a subfield of $L$, since $(a + b)^p = a^p + b^p$. We call $[L : L^p]$ the *$p$-degree* of $L$. Let $c = (c_1, \dots, c_e)$ be a finite family in $L$, and look at the $p^e$ monomials $c^\alpha = \prod_ic_i^{\alpha_i}$ with exponents $\alpha \in \{0, \dots, p - 1\}^e$. The family $c$ is *$p$-independent* in $L$ when these monomials are linearly independent over $L^p$, and it is a *$p$-basis* of $L$ when they form a basis of $L$ over $L^p$. If $A$ is a subset of a valued field and $c$ is an element of that field, then $\operatorname{dist}(c, A) = \sup_{a \in A}\nu(c - a)$, a value in $\mathbb{R} \cup \{\infty\}$.

Fix an algebraic closure of $\hat F$ with the extension of $\nu$, and let $\Omega$ be its completion. All closures are closures in $\Omega$. For a subfield $L$ of $\Omega$, $\tilde L$ denotes the algebraic closure of $L$ in $\Omega$. For $z \in F^m$, $C_z$ denotes the closure of $\widetilde{k(z)}$. If $H$ is a henselian field and $E$ is a subfield of $H$, then $h_H(E)$ is the henselization of $E$ inside $H$ (Lemma 3.52.1). Finally $F^h = h_\Omega(F)$.

### The quoted facts

We use these facts. We do not prove them.

- (F1) Let $N$ be a complete valued field of rank one. Each finite extension of $N$ is complete, and $\nu$ extends to it in exactly one way [Kuh-book]. It follows that a subfield of a complete field $N$ that is finite over a complete subfield of $N$ is complete and closed in $N$.
- (F2) A complete valued field of rank one is henselian. A henselization of a valued field $K$ exists, it is unique up to a unique isomorphism over $K$, and it is separable algebraic and immediate over $K$ (Section 3.45, facts (a) and (b), [Kuh-book]).
- (F3) Lemma 3.55.5: let $F$ be finitely generated over $k$ with $\operatorname{trdeg}_kF = n$. Then $[F : F^p] = p^n$. If $F = F^p(z_1, \dots, z_n)$, then $z$ is a $p$-basis and a separating transcendence basis of $F$. Each $p$-independent family of $F$ is a part of a $p$-basis (part 3). The proof there quotes [Mat, Section 26] and [Har, Chapter II, Theorem 8.6A].
- (F4) For a finite extension $L | K$ of valued fields, $[L : K] \ge e(L | K)f(L | K)$. This is the fundamental inequality [Kuh-book]. A dense subfield and the whole field have equal value groups and equal residue fields (Lemma 3.45.5, part 2).
- (F5) Lemma 3.45.5, part 4: if $E$ is dense in a valued field $L$ of rank one, then for each $z \in L$ and each real number $B$ there is $c \in E$ with $\nu(z - c) > B$.
- (F6) Take a valued field $L$ of rank one and an algebraic closure $\bar L$ with an extension of $\nu$. The value group of $\bar L$ is $\mathbb{Q}\Gamma_L$, and the residue field of $\bar L$ is an algebraic closure of that of $L$. If a valued field of rank one is algebraically closed, then so is its completion [Kuh-book]. Proposition 7.3.18 proves this last claim.

By (F6) the field $\Omega$ is algebraically closed, and each $C_z$ is algebraically closed: it is the closure of the algebraically closed field $\widetilde{k(z)}$, so it is a completion of it. The field $\hat F$ is complete, so it is closed in $\Omega$, and it is the closure of $F$. By (F2) the field $\hat F$ is henselian, so $F^h \subseteq \hat F$ by Lemma 3.52.1, part 1. So $F$ is dense in $F^h$.

One more input is Lemma 6.2.1. It says that two fields $C \subseteq L$ of characteristic $p$ with $[L : C] < \infty$ have the same $p$-degree.

### The wild case and the monomials

The first lemma explains why the wild case is hard. The proofs of Chapters 4 and 5 start with monomials $x_1, \dots, x_m$ such that each element of $\Gamma_F/\Gamma_0$ has an order prime to $p$, where $\Gamma_0$ is the group that their values generate. In the wild case no such monomials exist.

**Lemma 7.2.1 (the wild case and the monomials; Lemma 6.1.1).** Let $(F, \nu)$ be in the Setting with $s < m$.

1. The group $\Gamma_F$ is not finitely generated.
2. Take $x_1, \dots, x_m \in F^\times$ whose values are linearly independent over $\mathbb{Q}$, and put $\Gamma_0 = \sum_i\mathbb{Z}\nu(x_i)$. Each element of $\Gamma_F/\Gamma_0$ has finite order, and some element has order $p$.

Status: elementary. The proof is written out here, and the project does not claim the result as its own. The argument for part 2 avoids Lemma 5.1.2. That argument is new in this text, and no second person has checked it.

Lean: part 1 is `Singularity.T3Assembly.not_finite_of_wild` (on `main`, tamnd/singularity-lean#720). Its proof uses `Singularity.isIndependentModP_of_linearEquiv` (on `main`): a basis of $\mathbb{Z}^m$ is independent modulo $p$. Part 2 is not in Lean.

The idea. If no element of $\Gamma_F/\Gamma_0$ has an order divisible by $p$, then multiplication by $p$ is a bijection of $\Gamma_F/\Gamma_0$. Then $\Gamma_F/p\Gamma_F$ is the same as $\Gamma_0/p\Gamma_0$, which has the dimension $m$.

*Proof.* Write $G = \Gamma_F$.

(1) Assume that $G$ is finitely generated. It is a subgroup of $\mathbb{R}$, so it has no torsion, and so it is free. Its rank is its rational rank $m$. So $G \cong \mathbb{Z}^m$, $G/pG \cong (\mathbb{Z}/p)^m$, and $s = m$. This is false.

(2) The values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$, so $\Gamma_0 \cong \mathbb{Z}^m$. Let $\gamma \in G$. The $m + 1$ elements $\gamma, \nu(x_1), \dots, \nu(x_m)$ lie in a group of rational rank $m$, so they are linearly dependent over $\mathbb{Q}$. In a relation the coefficient of $\gamma$ is not $0$, because the $\nu(x_i)$ are independent. Clear the denominators. This gives $n \ge 1$ with $n\gamma \in \Gamma_0$. So $G/\Gamma_0$ is a torsion group.

Assume that no element of $Q = G/\Gamma_0$ has an order divisible by $p$. We show that $s = m$, which is false. Multiplication by $p$ on $Q$ is injective, because $Q$ has no element of order $p$. It is surjective: let $q \in Q$ have the order $n$. Then $p \nmid n$, so there is an integer $a$ with $ap \equiv 1$ modulo $n$, and $p(aq) = q$. Now consider the map $\Gamma_0/p\Gamma_0 \to G/pG$ that the inclusion gives. It is injective: let $\gamma \in \Gamma_0$ with $\gamma = pg$ for some $g \in G$. Then $p$ times the class of $g$ in $Q$ is $0$, so the class of $g$ is $0$, and $g \in \Gamma_0$. So $\gamma \in p\Gamma_0$. It is surjective: let $g \in G$. The class of $g$ in $Q$ is $p$ times the class of some $h \in G$. So $g - ph \in \Gamma_0$, and $g$ is congruent modulo $pG$ to an element of $\Gamma_0$. So $G/pG \cong \Gamma_0/p\Gamma_0 \cong (\mathbb{Z}/p)^m$, and $s = m$.

So some $q \in Q$ has an order $pn$ with $n \ge 1$. Then $nq$ has the order $p$. $\square$

So in the wild case each choice of monomials leaves a class of order $p$, and a field with a value in this class has a $p$-th root of a monomial "inside" it in the sense of the values. This is why Chapter 6 uses the completion. In $\hat F$ we can take limits, and the $p$-degree of $\hat F$ measures how many independent $p$-th roots are missing.

### Complete fields and p-th powers

We collect three facts on $p$-th powers. They are used many times below.

**Lemma 7.2.2 (complete fields and $p$-th powers).**

1. Let $N$ be a complete valued field of rank one and characteristic $p$. Then $N^p$ is complete, and it is closed in $N$.
2. Let $N$ be as in part 1, let $E \subseteq N$ be a dense subfield, and let $B$ be a finite family in $E$ with $E = E^p(B)$. Then $N = N^p(B)$.
3. Let $L$ be a field of characteristic $p$, and let $c$ be a finite family in $L$. Then $[L^p(c) : L^p] \le p^{|c|}$, with equality if and only if $c$ is $p$-independent in $L$. If $c$ is $p$-independent and $y \in L \setminus L^p(c)$, then the family $(c, y)$ is $p$-independent. If $L = L^p(b)$ for a finite family $b$, then each maximal $p$-independent subfamily of $b$ is a $p$-basis of $L$.

Status: elementary. The proof is written out here, and the project does not claim the result as its own. Part 2 is Lemma 6.10.5. No second person has checked this text of the proof.

Lean: in the module `T3CompletionDegree` (tamnd/singularity-lean#709, on `main`), for a valued field with values in the nonnegative real numbers and a valuation that is not trivial. Part 1 is `Singularity.T3CompletionDegree.isClosed_pthPowers` and `Singularity.T3CompletionDegree.completeSpace_pthPowers`. Part 2 is `Singularity.T3CompletionDegree.span_image_eq_top`, in the form of a span: if a finite set spans $E$ over $E^p$, then its image spans $N$ over $N^p$. Part 3 is `isPBasis_of_maximal`, `exists_isPBasis_subset` and `pDegree_eq_pow_card_iff` in the same namespace, in the module `T3CompletionPBasis` (tamnd/singularity-lean#734). That module also proves part 2 for the $p$-monomials (`span_pMonomial_image_eq_top`). No named hypothesis.

*Proof.* (1) The Frobenius map $\varphi(a) = a^p$ is an injective ring map of $N$ onto $N^p$, and $\nu(\varphi(a)) = p\nu(a)$. Let $(a_n^p)$ be a Cauchy sequence in $N^p$. Then $\nu(a_n - a_{n'}) = \nu(a_n^p - a_{n'}^p)/p$, so $(a_n)$ is a Cauchy sequence in $N$. It has a limit $a$, and $a_n^p \to a^p \in N^p$. So $N^p$ is complete. Let $y \in N$ be a limit of a sequence in $N^p$. This sequence is a Cauchy sequence, so it has a limit in $N^p$, and limits in $N$ are unique. So $y \in N^p$, and $N^p$ is closed.

(2) Each $b \in B$ has $b^p \in N^p$, so $N^p(B)$ is finite over $N^p$. By part 1 and (F1) it is closed in $N$. It contains $E^p$ and $B$, so it contains $E^p(B) = E$. It is closed and contains a dense subfield, so it is $N$.

(3) Each $c_i$ has $c_i^p \in L^p$. So $L^p(c) = L^p[c]$ is spanned over $L^p$ by the $p^{|c|}$ monomials $c^\alpha$ with exponents less than $p$. So $[L^p(c) : L^p] \le p^{|c|}$, with equality if and only if these monomials are linearly independent, that is, if and only if $c$ is $p$-independent. Let $c$ be $p$-independent and $y \notin L^p(c)$. The element $y$ is a root of $X^p - y^p$, and $y^p \in L^p$. Over $L^p(c)$ this polynomial is $(X - y)^p$, so the minimal polynomial of $y$ is $(X - y)^j$ for some $j \le p$, and its coefficient of $X^{j-1}$ is $-jy$. If $j < p$, this gives $y \in L^p(c)$, which is false. So $[L^p(c, y) : L^p(c)] = p$, and $[L^p(c, y) : L^p] = p^{|c|+1}$. So $(c, y)$ is $p$-independent. Let $L = L^p(b)$, and let $c$ be a maximal $p$-independent subfamily of $b$. By the last claim each element of $b$ lies in $L^p(c)$. So $L = L^p(b) = L^p(c)$, the monomials in $c$ span $L$ over $L^p$, and they are linearly independent. So $c$ is a $p$-basis. $\square$

### The bounds for d

**Lemma 7.2.3 (bounds for the $p$-degree of the completion; Lemma 6.1.3).** Let $(F, \nu)$ be in the Setting, and let $z$ be a $p$-basis of $F$.

1. The family $z$ has $m + 1$ elements, and $\hat F = \hat F^p(z)$.
2. Each maximal subfamily of $z$ that is $p$-independent in $\hat F$ is a $p$-basis of $\hat F$. So $[\hat F : \hat F^p] = p^d$ with $d \le m + 1$, and $d = m + 1$ if and only if $z$ is $p$-independent in $\hat F$.
3. $s \le d$.

Status: elementary. The proof is written out here, and the project does not claim the result as its own. Part 2 holds what was the first paragraph of the earlier proof of Lemma 6.8.1 in Chapter 6.

Lean: the lemma in full, for the completion `UniformSpace.Completion F` of Mathlib. The bound of parts 1 and 2 is on `main` (tamnd/singularity-lean#709): if $[F : F^p]$ is finite, then $[\hat F : \hat F^p]$ is finite and $[\hat F : \hat F^p] \le [F : F^p]$ (`Singularity.T3CompletionDegree.pDegree_completion_le`). For $[F : F^p] = p^{m+1}$ this is the bound $d \le m + 1$ (`Singularity.T3CompletionDegree.pDegree_completion_le_of_isAnalyticRegime`). The rest is in the module `T3CompletionPBasis` (tamnd/singularity-lean#734), in the same namespace. Parts 1 and 2 are `pBasis_completion`: $\hat F = \hat F^p(z)$, a maximal subfamily of $z$ that is $p$-independent in $\hat F$ is a $p$-basis of $\hat F$, and $[\hat F : \hat F^p] = p^{|z|}$ if and only if $z$ is $p$-independent in $\hat F$. The number of elements of $z$ is `card_pBasis_eq_of_isAnalyticRegime`. Part 3 is `pow_card_le_pDegree_completion`, `card_le_of_pDegree_completion_eq` and `exists_pDegree_completion_eq_pow`, with $\Gamma_{\hat F} = \Gamma_F$ from `valueGroup_completion`. Part 2 as a family $c_1, \dots, c_d$ in $F$ is `Singularity.T3PBasisChoice.exists_completion_family` (tamnd/singularity-lean#843). No named hypothesis.

The idea. The $p$-basis of $F$ still generates $\hat F$ over $\hat F^p$, because the field that it generates is closed. So $d \le m + 1$. Some of the monomials may become dependent over the larger field $\hat F^p$, so $d$ can be smaller. On the other side, the values of $\hat F$ modulo the values of $\hat F^p$ give a lower bound.

*Proof.* (1) By (F3), $[F : F^p] = p^{m+1}$, so $z$ has $m + 1$ elements, and $F = F^p(z)$. The field $F$ is dense in $\hat F$. Lemma 7.2.2, part 2, with $N = \hat F$, $E = F$ and $B = z$ gives $\hat F = \hat F^p(z)$.

(2) This is Lemma 7.2.2, part 3, for $L = \hat F$ and $b = z$. A $p$-basis with $d$ elements gives $[\hat F : \hat F^p] = p^d$, and $d \le m + 1$.

(3) The value group of $\hat F$ is $\Gamma_F$ by (F4), and the value group of $\hat F^p$ is $p\Gamma_F$, because $\nu(a^p) = p\nu(a)$. The extension $\hat F | \hat F^p$ is finite by part 2. By (F4), $p^d = [\hat F : \hat F^p] \ge [\Gamma_F : p\Gamma_F] = p^s$. So $s \le d$. $\square$

For $m = 1$ we have $s \in \{0, 1\}$ (Lemma 3.55.6, part 1) and $s \le d \le 2$. So the possible pairs $(s, d)$ are $(0, 0)$, $(0, 1)$, $(0, 2)$, $(1, 1)$ and $(1, 2)$. Section 6.10 shows that all five occur. We give three of them now and one more in Example 7.2.22. In the examples $H = k((x^{\mathbb{Q}}))$ is the Hahn field of the series with rational exponents and well ordered support (Section 6.10), with $\nu$ the least exponent.

**Example 7.2.4 (a cyclic value group).** Let $(F, \nu)$ be in the Setting with $m = 1$ and $\Gamma_F = \mathbb{Z}\gamma$, $\gamma > 0$. Let $\pi \in F$ with $\nu(\pi) = \gamma$. Then $\hat F \cong k((T))$ by $T \mapsto \pi$, the element $\pi$ is a $p$-basis of $\hat F$, and $(s, d) = (1, 1)$.

Status: elementary. This is Lemma 6.10.3, and its proof is there.

This statement is not in Lean.

We sketch the proof. Each $w \in \hat F^\times$ has a value $n\gamma$, and its residue after division by $\pi^n$ is some $a \in k^\times$, so $\nu(w - a\pi^n) \ge (n + 1)\gamma$. Repeat this. It writes $w$ as a convergent series $\sum a_n\pi^n$. In $k((T))$ we have $k((T))^p = k((T^p))$, because $k$ is perfect. Split a series by its exponents modulo $p$. This gives $k((T)) = \bigoplus_{i < p}T^ik((T^p))$, so $\{T\}$ is a $p$-basis and $d = 1$. Also $\mathbb{Z}\gamma/p\mathbb{Z}\gamma$ has $p$ elements, so $s = 1$.

**Example 7.2.5 (a $p$-basis of $F$ that is not $p$-independent in $\hat F$).** Let $u = \sum_{n \ge 1}x^{n!} \in k((x))$, and let $F = k(x, u)$ with the valuation of $k((x))$. Then $F$ is in the Setting with $m = 1$, $\hat F = k((x))$, $(s, d) = (1, 1)$ and $F \subseteq C_x$. The pair $(x, u)$ is a $p$-basis of $F$, and

$$u = \sum_{n = 1}^{p-1}x^{n!} + \Bigl(\sum_{n \ge p}x^{n!/p}\Bigr)^p \in \hat F^p(x).$$

Status: elementary. Proposition 6.10.21, part 2, gives the first claims. The formula is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* The element $u$ is transcendental over $k(x)$ by Example 6.6.10. So $\operatorname{trdeg}_kF = 2$. The field $k((x))$ is complete, it contains $F$, and $k(x) \subseteq F$ is dense in it. So $\hat F = k((x))$, and by (F4) $\Gamma_F = \mathbb{Z}$ and the residue field is $k$. So $F$ is in the Setting with $m = 1$, and Example 7.2.4 gives $(s, d) = (1, 1)$. The field $k((x))$ is the closure of $k(x) \subseteq \widetilde{k(x)}$, so $F \subseteq C_x$. We have $F = F^p(x, u)$, because $k = k^p$. So $(x, u)$ is a $p$-basis of $F$ by (F3). For $n \ge p$ the prime $p$ divides $n!$, so $x^{n!} = (x^{n!/p})^p$. The series $\sum_{n \ge p}x^{n!/p}$ lies in $k((x))$, and the Frobenius map is continuous. This gives the formula. $\square$

In this example $u \notin F^p(x)$, because $(x, u)$ is $p$-independent in $F$, but $u \in \hat F^p(x)$. The relation between $x$ and $u$ appears only after completion. So the inequality $d \le m + 1$ of Lemma 7.2.3 can be strict, and $d = m$ here.

**Example 7.2.6 (a perfect completion).** Let $u = \sum_{i \ge 1}x^{i - p^{-i}} \in H$ and $F = k(x, u)$. Then $F$ is in the Setting with $m = 1$, $\Gamma_F = \mathbb{Z}[1/p]$, and $\hat F$ is the closure $P$ of the perfect closure $k(x^{1/p^n} : n \ge 0)$ of $k(x)$. So $\hat F$ is perfect, and $(s, d) = (0, 0)$.

Status: a claim with a written proof. This is Example 6.10.22, and its proof is there.

This statement is not in Lean.

The idea of the proof is this. The elements $u^{p^N}$ minus finitely many monomials lie in $F$, and after a division by a power of $x$ they converge to $x^{-1/p^{n+1}}$, once $x^{1/p^n} \in \hat F$. So $\hat F$ contains all $p$-power roots of $x$. The field $P$ is perfect, so $d = 0$, and $\mathbb{Z}[1/p] = p\mathbb{Z}[1/p]$, so $s = 0$. This field is wild ($s = 0 < 1 = m$), and $d = 0$.

### The p-degree in a completed perfect closure

We now prove that a complete field between $M$ and the completion of the perfect closure of $M$ has a $p$-degree at most that of $M$ (Theorem 7.2.9). It is the main tool for the bound $d \le m$ in Theorem 7.2.12. In Lemmas 7.2.7 and 7.2.8 and in Theorem 7.2.9 a valued field has characteristic $p$ and rank one. It need not be in the Setting.

The idea. If a family $b$ is $p$-independent in a complete field $N$, then the equivalence of norms on the finite dimensional space $N^p(b)$ shows that the coordinates in the basis $b^\alpha$ depend continuously on the vector. Lemma 7.2.7 turns this into an inequality. Lemma 7.2.8 shows that an element of the completed perfect closure that is not in any $M^{1/p^n}$ breaks this inequality.

**Lemma 7.2.7 (the distances to the $p$-th powers are comparable; Lemma 6.8.4).** Let $M \subseteq N$ be an extension of valued fields, where $N$ is complete. Let $b = (b_1, \dots, b_e)$ be a finite family in $M$ such that $M = M^p(b)$ and $b$ is $p$-independent in $N$. Then some real number $C$ has this property: for all $c \in M$ and $y \in N$,

$$\nu(c - y^p) \le \operatorname{dist}(c, M^p) + C.$$

Status: a claim with a written proof. The equivalence of norms is a quoted fact. In its form in Chapter 6 the proof was read line by line by one reader of the project, not its writer, who found no false step. No outside expert has read it.

Lean: `Singularity.T3CompletionDegree.exists_valuation_sub_pow_le` (tamnd/singularity-lean#709, on `main`), in multiplicative form, for the family $w$ of the monomials $b^\alpha$ with exponents less than $p$, which is linearly independent over $N^p$ and contains $1$. The equivalence of norms in the proof is `Singularity.T3CompletionDegree.exists_valuation_coeff_le`.

*Proof.* By Lemma 7.2.2, part 1, $N^p$ is complete, and its valuation is not trivial. Let $V = N^p(b)$. By the hypothesis the $p^e$ monomials $b^\alpha$, $\alpha \in \{0, \dots, p - 1\}^e$, are a basis of the $N^p$-vector space $V$. Fix a real number $\rho > 1$, and give $N^p$ the absolute value $|a| = \rho^{-\nu(a)}$. Then $v \mapsto \rho^{-\nu(v)}$ is a norm on $V$, and so is $\sum_\alpha n_\alpha b^\alpha \mapsto \max_\alpha\rho^{-\nu(n_\alpha)}$. Two norms on a vector space of finite dimension over a complete field with a nontrivial absolute value are equivalent (quoted: N. Bourbaki, Topological Vector Spaces, Chapter I, Section 2, Theorem 2; S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Section 2.3.3). So there is a real number $C_1$ with

$$\min_\alpha\nu(n_\alpha) \ge \nu\Bigl(\sum_\alpha n_\alpha b^\alpha\Bigr) - C_1 \quad \text{for all } n_\alpha \in N^p.$$

Let $c \in M$ and $y \in N$. Since $M = M^p(b)$ and $b_i^p \in M^p$, we can write $c = \sum_\alpha m_\alpha^pb^\alpha$ with $m_\alpha \in M$. Then $c - y^p = (m_0^p - y^p) + \sum_{\alpha \ne 0}m_\alpha^pb^\alpha$ is the expansion of $c - y^p \in V$ in the basis, with coefficients in $N^p$. So $\nu(m_\alpha^p) \ge \nu(c - y^p) - C_1$ for each $\alpha \ne 0$. Let $C_2 = \max_\alpha(-\nu(b^\alpha))$. Then

$$\nu(c - m_0^p) = \nu\Bigl(\sum_{\alpha \ne 0}m_\alpha^pb^\alpha\Bigr) \ge \nu(c - y^p) - C_1 - C_2.$$

Since $m_0^p \in M^p$, we get $\operatorname{dist}(c, M^p) \ge \nu(c - y^p) - C_1 - C_2$. So $C = C_1 + C_2$ has the property. $\square$

**Lemma 7.2.8 (an element of the completed perfect closure; Lemma 6.8.5).** Let $M$ be a complete valued field, and let $b$ be a finite family in $M$ with $M = M^p(b)$. Give the perfect closure $M^{1/p^\infty}$ of $M$ the unique extension of the valuation, and let $P$ be the completion of $M^{1/p^\infty}$. Take $u \in P$ that lies in none of the fields $M^{1/p^n}$, $n \ge 0$, and take a complete field $N$ with $M(u) \subseteq N \subseteq P$. Then the family $b$ is not $p$-independent in $N$.

Status: a claim with a written proof. In its form in Chapter 6 the proof was read line by line by one reader of the project, not its writer, who found no false step. No outside expert has read it.

Lean: `Singularity.T3PDegreeAtMostM.not_linearIndependent_of_mem_closure` (tamnd/singularity-lean#789), in a stronger form: it needs only $u \notin M$, not that $u$ lies in none of the fields $M^{1/p^n}$. No named hypothesis.

*Proof.* The $n$-th power of the Frobenius map is an isomorphism of $M^{1/p^n}$ onto $M$, and it multiplies the values by $p^n$. So $M^{1/p^n}$ is complete, as in Lemma 7.2.2, part 1, and it is closed in $P$. So $D_n = \operatorname{dist}(u, M^{1/p^n})$ is a real number, since $u \notin M^{1/p^n}$. The sequence $(D_n)$ is increasing, not necessarily strictly, and $D_n \to \infty$, because $u$ lies in the closure of the union of the fields $M^{1/p^n}$.

Let $B$ be a real number. If $p^{j+1}(D_{j+1} - D_j) \le 2B$ for each $j \ge 0$, then $D_n \le D_0 + 2B\sum_{j \ge 0}p^{-j-1}$ for each $n$, and $(D_n)$ is bounded. This is false. So there is $j$ with $p^{j+1}(D_{j+1} - D_j) > 2B$. Fix this $j$, and put $\eta = (D_{j+1} - D_j)/2 > 0$. Take $a \in M^{1/p^{j+1}}$ with $\nu(u - a) > D_j + \eta$. Put $c = a^{p^{j+1}} \in M$ and $y = u^{p^j} \in N$. Then $c - y^p = (a - u)^{p^{j+1}}$, so

$$\nu(c - y^p) > p^{j+1}(D_j + \eta).$$

Each element of $M^p$ is $m^p = (m')^{p^{j+1}}$ with $m' = m^{1/p^j} \in M^{1/p^j}$, and each element of $M^{1/p^j}$ is such an $m'$. Then $c - m^p = (a - m')^{p^{j+1}}$. We have $\nu(u - m') \le D_j < \nu(u - a)$, so $\nu(a - m') = \nu(u - m')$. So $\operatorname{dist}(c, M^p) = p^{j+1}\operatorname{dist}(u, M^{1/p^j}) = p^{j+1}D_j$, and

$$\nu(c - y^p) - \operatorname{dist}(c, M^p) > p^{j+1}\eta > B.$$

So for each $B$ there are $c \in M$ and $y \in N$ with this property. If $b$ were $p$-independent in $N$, then Lemma 7.2.7 would give a constant $C$, and the case $B = C$ would contradict it. $\square$

**Theorem 7.2.9 (the $p$-degree in the completed perfect closure; Theorem 6.8.6).** Let $M$ be a complete valued field of rank one and characteristic $p$, with finite $p$-degree $[M : M^p] = p^e$. Write $P$ for the completion of the perfect closure $M^{1/p^\infty}$. Each complete field $N$ with $M \subseteq N \subseteq P$ satisfies $[N : N^p] \le p^e$.

Status: a claim with a written proof. In its form in Chapter 6 the proof was read line by line by one reader of the project, not its writer, who found no false step. No outside expert has read it.

Lean: `Singularity.T3PDegreeAtMostM.finiteDimensional_and_pDegree_le` (tamnd/singularity-lean#789). Cases 1 and 2 of the proof are `pDegree_adjoinClosure_le`. An induction on finite sets, `exists_le_of_finset`, replaces Zorn's lemma. No named hypothesis.

The idea. Take a maximal complete field $M^*$ between $M$ and $N$ with the $p$-degree at most $p^e$. If $M^* \ne N$, add one element $u$ of $N$. If $u$ is a $p$-power root of an element of $M^*$, the $p$-degree does not change. If not, Lemma 7.2.8 says that the old $p$-basis loses one degree, and $u$ adds at most one. In both cases we get a larger field in the family.

*Proof.* Let $\mathcal{S}$ be the set of the complete fields $M'$ with $M \subseteq M' \subseteq N$ and $[M' : M'^p] \le p^e$. It contains $M$. Let $(M_i)$ be a chain in $\mathcal{S}$, let $U$ be its union, and let $\hat U$ be the closure of $U$ in $N$. It is complete. Each $e + 1$ elements of $U$ lie in one $M_i$, so they are not $p$-independent in $M_i$, and since $M_i^p \subseteq U^p$, they are not $p$-independent in $U$. So a $p$-independent family $c$ in $U$ of the largest size has at most $e$ elements, and $U = U^p(c)$ by Lemma 7.2.2, part 3. By Lemma 7.2.2, part 2, $\hat U = \hat U^p(c)$. So $\hat U \in \mathcal{S}$, and it is an upper bound of the chain. By Zorn's lemma $\mathcal{S}$ has a maximal element $M^*$. Let $p^{e^*}$ be its $p$-degree, with $e^* \le e$, and let $b^*$ be a $p$-basis of $M^*$.

The field $P$ is perfect. Indeed, $P^p$ is complete, so it is closed in $P$, and it contains the dense subfield $(M^{1/p^\infty})^p = M^{1/p^\infty}$. So $P^p = P$. The field $P$ is perfect and complete, and it contains $M^*$. So it contains $M^{*1/p^\infty}$ and its closure. This closure contains $M^{1/p^\infty}$, which is dense in $P$. So $P$ is also the completion of $M^{*1/p^\infty}$.

Assume that $N \ne M^*$, and take $u \in N \setminus M^*$.

Case 1: $u \in M^{*1/p^n}$ for some $n$. Then $M^*(u)$ is finite over $M^*$. It is complete by (F1), and it has the $p$-degree $p^{e^*}$ by Lemma 6.2.1. So $M^*(u) \in \mathcal{S}$. This contradicts the maximality of $M^*$.

Case 2: $u \notin M^{*1/p^n}$ for each $n$. If $e^* = 0$, then $M^*$ is perfect and complete, and it contains $M$. So it contains $M^{1/p^\infty}$ and its closure $P$, and $M^* = N = P$. Then there is no $u$. So $e^* \ge 1$. Let $N'$ be the closure of $M^*(u)$ in $N$. It is complete, and $M^*(u) \subseteq N' \subseteq P$. By Lemma 7.2.8 for $M^*$, the family $b^*$ is not $p$-independent in $N'$. So $[N'^p(b^*) : N'^p] \le p^{e^* - 1}$ by Lemma 7.2.2, part 3, and $[N'^p(b^*, u) : N'^p] \le p^{e^*}$. The field $N'^p(b^*, u)$ is finite over the complete field $N'^p$, so it is closed. It contains $M^{*p}(b^*) = M^*$ and $u$. So it contains $M^*(u)$ and its closure $N'$, and so it is $N'$. So $[N' : N'^p] \le p^{e^*} \le p^e$, and $N' \in \mathcal{S}$. Since $u \in N' \setminus M^*$, this contradicts the maximality of $M^*$.

So $N = M^*$, and $[N : N^p] = p^{e^*} \le p^e$. $\square$

For $M = k((x))$ the theorem says that each complete field between $k((x))$ and the field $P$ of Example 7.2.6 has the $p$-degree $1$ or $p$.

### The closure of an algebraic closure

The next result is a form in characteristic $p$ of the theorem of Ax, Sen and Tate. Let $H$ be henselian, and let $K \subseteq H$. If each element of $H$ is a limit of elements algebraic over $K$, then each element of $H$ is a limit of elements of the perfect closure of $\tilde K \cap H$. So limits of algebraic elements can be taken inside $H$, up to $p$-power roots. The tool is an "almost trace".

**Lemma 7.2.10 (the almost trace; Lemma 6.8.7).** Let $M'$ be a perfect henselian valued field of characteristic $p$ and rank one. Fix an algebraic closure $\bar M$ of $M'$ with the extension of $\nu$. For $\alpha \in \bar M$ put $\Delta = \min_\sigma\nu(\sigma\alpha - \alpha)$, where $\sigma$ runs over $\operatorname{Aut}(\bar M | M')$. Then for every $\varepsilon > 0$ some $a \in M'$ satisfies $\nu(\alpha - a) \ge \Delta - \varepsilon$.

Status: a known fact, with a proof here. In its form in Chapter 6 the proof was read line by line by one reader of the project, not its writer, who found no false step.

Lean: `Singularity.T3AxSenTate.exists_valuation_sub_le_two_mul` (tamnd/singularity-lean#800). No named hypothesis.

The idea. In characteristic $0$ we would take the average $\frac1n\operatorname{Tr}(\alpha)$ of the conjugates. In characteristic $p$ we cannot divide by $n$. Instead we use $\operatorname{Tr}(c\alpha)$ for an element $c$ of trace $1$. A perfect field has such elements with a value as close to $0$ as we like, because we can take $p$-th roots.

*Proof.* The element $\alpha$ has finitely many conjugates over $M'$, so the minimum exists. If $\alpha \in M'$, take $a = \alpha$. Let $L = M'(\alpha)$. It is finite over $M'$, and separable, because $M'$ is perfect. It is perfect, because it is algebraic over a perfect field. The trace $\operatorname{Tr} = \operatorname{Tr}_{L | M'}$ is $M'$-linear and not the zero map [Lan02, Chapter VI, Section 5]. So there is $c_1 \in L$ with $\operatorname{Tr}(c_1) = 1$. For $n \ge 0$ let $c = c_1^{1/p^n} \in L$. The trace is the sum $\sum_\sigma\sigma$ over the embeddings $\sigma$ of $L$ in $\bar M$ over $M'$. So $\operatorname{Tr}(c)^{p^n} = \sum_\sigma\sigma(c_1) = 1$, and $\operatorname{Tr}(c) = 1$, because $\operatorname{Tr}(c) \in M'$ and the Frobenius map is injective. Also $\nu(c) = \nu(c_1)/p^n$. Take $n$ with $\nu(c) \ge -\varepsilon$. Put $a = \operatorname{Tr}(c\alpha) \in M'$. Then

$$a - \alpha = \sum_\sigma\sigma(c)\,\sigma(\alpha) - \alpha\sum_\sigma\sigma(c) = \sum_\sigma\sigma(c)(\sigma\alpha - \alpha).$$

Each embedding $\sigma$ is the restriction of an element of $\operatorname{Aut}(\bar M | M')$. The field $M'$ is henselian, so the valuation has exactly one extension to $\bar M$, and $\nu \circ \sigma = \nu$. So $\nu(\sigma c) = \nu(c) \ge -\varepsilon$ and $\nu(\sigma\alpha - \alpha) \ge \Delta$. So $\nu(a - \alpha) \ge \Delta - \varepsilon$. $\square$

**Proposition 7.2.11 (the invariants of the closure; Proposition 6.8.8).** Let $(H, \nu)$ be a henselian valued field of characteristic $p$ and rank one. Fix an algebraic closure $\bar H$ of $H$, and write $\Omega_H$ for its completion. For a subfield $K$ of $H$, write $\tilde K$ for the algebraic closure of $K$ in $\Omega_H$ and $C$ for the closure of $\tilde K$ in $\Omega_H$, and put $M = \tilde K \cap H$. Assume that $H \subseteq C$. Then $H$ is contained in the closure of $M^{1/p^\infty}$, the perfect closure of $M$ inside $\tilde K$.

Status: a claim with a written proof. It is a version of the theorem of Ax, Sen and Tate for characteristic $p$. In its form in Chapter 6 the proof was read line by line by one reader of the project, not its writer, who found no false step. Step 1 now shows that the image is closed. That argument is new in this text, and no second person has checked it. No outside expert has read it.

Lean: `Singularity.T3AxSenTate.subset_closure_rootSet` (tamnd/singularity-lean#800), for a subfield $H$ of a complete algebraically closed field that is henselian in the form of the definition `IsHenselianIn`: conjugates over $H$ have the same value. The lemma `isConjRoot_of_isConjRoot` replaces Step 1 and its infinite Galois theory. No named hypothesis.

The idea. Each automorphism of $\tilde K$ over $M$ extends to the closure $C$, and it fixes $H$ pointwise (Step 1). So an element $\alpha \in \tilde K$ near $u \in H$ is moved only a little by these automorphisms. Lemma 7.2.10 then gives an element of $M^{1/p^\infty}$ near $\alpha$ (Step 2).

*Proof.* The field $\bar H$ is algebraically closed, so each element of $\Omega_H$ that is algebraic over $H$ lies in $\bar H$. So $\tilde K \subseteq \bar H$. An element of $H$ that is algebraic over $M$ is algebraic over $K$, so it lies in $M$. So $M$ is relatively algebraically closed in the henselian field $H$, and so $M$ is henselian (quoted [Kuh-book]). Let $M' = M^{1/p^\infty}$. It is a subfield of $\tilde K$, because $\tilde K$ is perfect. It is perfect, and it is henselian, because it is algebraic over $M$: an algebraic closure of $M'$ is an algebraic closure of $M$, and the valuation of $M$ has exactly one extension to it. Let $G_M = \operatorname{Aut}(\tilde K | M)$. Each element of $G_M$ fixes $M'$, because an element of $M'$ is the only root of its minimal polynomial over $M$. So $G_M = \operatorname{Aut}(\tilde K | M')$, and $\tilde K$ is an algebraic closure of $M'$. Each $\sigma \in G_M$ is an isometry, because $M$ is henselian. So $\sigma$ is uniformly continuous, and since $\tilde K$ is dense in the complete field $C$, it has exactly one continuous extension $\hat\sigma \colon C \to C$, which is an isometry.

Step 1: $\hat\sigma$ fixes $H$ pointwise. Let $M^s$ be the separable closure of $M$ in $\tilde K$. Then $M^s | M$ is a Galois extension, possibly infinite, and $\tilde K$ is purely inseparable over $M^s$. We have $M^s \cap H = M$. Let $M^sH$ be the compositum in $\bar H$. It is Galois over $H$, and restriction gives a homomorphism $r \colon \operatorname{Gal}(M^sH | H) \to \operatorname{Gal}(M^s | M)$. It is injective, because $M^s$ and $H$ generate $M^sH$. It is surjective. Indeed, $r$ is continuous for the Krull topologies, and $\operatorname{Gal}(M^sH | H)$ is compact, so the image of $r$ is compact, and so it is closed. The field of the elements of $M^s$ fixed by the image is $M^s \cap H = M$, because $H$ is the fixed field of $\operatorname{Gal}(M^sH | H)$. By the main theorem of infinite Galois theory a closed subgroup is the group of its fixed field, so the image is $\operatorname{Gal}(M^s | M)$ [Lan02, Chapter VI, Sections 1 and 14]. Let $\tau_0 \in \operatorname{Gal}(M^sH | H)$ be the element with $r(\tau_0) = \sigma|_{M^s}$, and extend $\tau_0$ to an automorphism $\tau$ of $\bar H$ over $H$. The field $H$ is henselian, so $\tau$ is an isometry. The map $\tau$ fixes $K$, so it maps $\tilde K$ onto $\tilde K$. We have $\tau|_{\tilde K} = \sigma$. Indeed, both agree on $M^s$, and for $y \in \tilde K$ there is $e$ with $y^{p^e} \in M^s$, so $\tau(y)^{p^e} = \sigma(y)^{p^e}$, and $\tau(y) = \sigma(y)$. The isometry $\tau$ has a continuous extension $\hat\tau$ to $\Omega_H$, because $\bar H$ is dense in $\Omega_H$. The maps $\hat\tau$ and $\hat\sigma$ are continuous on $C$ and agree on the dense subset $\tilde K$, so they agree on $C$. For $u \in H \subseteq C$ we get $\hat\sigma u = \tau u = u$.

Step 2. Let $u \in H$, and let $B$ be a real number. Take $\alpha \in \tilde K$ with $\nu(u - \alpha) > B$. For $\sigma \in G_M$ we have $\sigma\alpha - \alpha = \hat\sigma(\alpha - u) + (u - \alpha)$ by Step 1. Both terms have a value greater than $B$, because $\hat\sigma$ is an isometry. So $\Delta > B$ in Lemma 7.2.10, for the field $M'$, its algebraic closure $\tilde K$ and the element $\alpha$. The lemma with $\varepsilon = 1$ gives $a \in M'$ with $\nu(\alpha - a) > B - 1$. So $\nu(u - a) > B - 1$. This holds for each $B$, so $u$ lies in the closure of $M'$. $\square$

The earlier proof in Chapter 6 took the restriction isomorphism from [Lan02, Chapter VI, Section 1]. When the Galois extension is infinite, the map is onto only if its image is closed. The compactness argument in Step 1 gives this. The point is small, and the statement stays the same.

**Theorem 7.2.12 (the closure bounds the $p$-degree; Theorem 6.8.9).** Let $k$ be a perfect field of characteristic $p$. Let $(H, \nu)$ be a henselian valued field of rank one with $k \subseteq H$ and $\nu$ trivial on $k$, and take $z_1, \dots, z_m \in H$. Put $K = k(z)$, use the notation of Proposition 7.2.11 for this $K$, and assume that $H \subseteq C$. Write $\hat H$, $\hat M$ and $P$ for the closures in $\Omega_H$ of $H$, of $M$ and of $M^{1/p^\infty}$. Then $\hat M \subseteq \hat H \subseteq P$, and

$$[\hat H : \hat H^p] \le [\hat M : \hat M^p] \le [M : M^p] \le p^m.$$

Status: a claim with a written proof. In its form in Chapter 6 the proof was read line by line by one reader of the project, not its writer, who found no false step. The line that shows that $\nu$ is not trivial on $K$ was not part of that check, and no second person has checked it. No outside expert has read it.

Lean: `Singularity.T3ClosurePDegree.finiteDimensional_and_pDegree_closure_le` (tamnd/singularity-lean#811). The fact (F2) for a closed subfield is `isHenselianIn_of_isClosed`, Lemma 6.2.1 for subfields is `pDegree_eq_of_relfinrank_ne_zero`, and the line that shows that $\nu$ is not trivial on $M$ is `exists_mem_of_subset_closure_rootSet`. No named hypothesis.

*Proof.* The valuation is not trivial on $K$. Indeed, otherwise it is trivial on $\tilde K$, because $\tilde K$ is algebraic over $K$ (Exercise 5). Then $\tilde K$ is closed in $\Omega_H$ (Exercise 5), so $C = \tilde K$, and the valuation of $H \subseteq C$ is trivial. This is false. So $M \supseteq K$ has rank one, and so have all fields below.

The field $M$ is algebraic over $K$. Let $u_0, \dots, u_m \in M$. Let $z'$ be a subfamily of $z$ that is a transcendence basis of $K$ over $k$, with $r \le m$ elements. The field $M_0 = K(u_0, \dots, u_m)$ is finite over $k(z')$, and $k(z')^p = k(z'^p)$ because $k$ is perfect, so $[k(z') : k(z')^p] = p^r$. By Lemma 6.2.1, $[M_0 : M_0^p] = p^r \le p^m$. So $u_0, \dots, u_m$ are not $p$-independent in $M_0$, and since $M_0^p \subseteq M^p$, they are not $p$-independent in $M$. So a $p$-independent family $c$ of $M$ of the largest size has at most $m$ elements, and $M = M^p(c)$ by Lemma 7.2.2, part 3. So $[M : M^p] \le p^m$. By Lemma 7.2.2, part 2, $\hat M = \hat M^p(c)$, so $[\hat M : \hat M^p] \le p^{|c|} = [M : M^p]$.

By Proposition 7.2.11, $H \subseteq P$, so $\hat H \subseteq P$. Also $M \subseteq H$ gives $\hat M \subseteq \hat H$. The field $\Omega_H$ is algebraically closed by (F6), so it is perfect. The inverse of its Frobenius map multiplies the values by $1/p$, so it is continuous. It maps $M^{1/p^\infty}$ onto itself, so it maps $P$ into $P$, and $P$ is perfect. The field $P$ is perfect and closed, and it contains $\hat M$, so it contains $\hat M^{1/p^\infty}$. So $M^{1/p^\infty} \subseteq \hat M^{1/p^\infty} \subseteq P$, and $P$ is the completion of $\hat M^{1/p^\infty}$. Theorem 7.2.9 for $\hat M \subseteq \hat H \subseteq P$ gives $[\hat H : \hat H^p] \le [\hat M : \hat M^p]$. $\square$

**Corollary 7.2.13 (the closure and the $p$-degree; Corollary 6.8.10).** Let $(F, \nu)$ be in the Setting. If $F \subseteq C_z$ for some $z \in F^m$, then $d \le m$.

Status: a claim with a written proof. In its form in Chapter 6 the proof was read line by line by one reader of the project, not its writer, and the repair from that reading is kept here. No outside expert has read it.

Lean: `Singularity.T3ClosurePDegree.finiteDimensional_and_pDegree_closure_le_of_subset` (tamnd/singularity-lean#811). It applies Theorem 7.2.12 to the closure of $F$, which is henselian, and not to the henselization $F^h$. No named hypothesis.

*Proof.* Let $H = F^h$. It is algebraic over $F$, and $C_z$ is algebraically closed, so $H \subseteq C_z$. Let $\bar H$ be the algebraic closure of $H$ in $\Omega$, and let $\Omega_H$ be the closure of $\bar H$ in $\Omega$. Then $\Omega_H$ is complete, and $\bar H$ is dense in it, so $\Omega_H$ is a completion of an algebraic closure of $H$. The field $\widetilde{k(z)}$ is algebraic over $k(z) \subseteq H$, so it lies in $\bar H$. So it is the algebraic closure of $k(z)$ in $\Omega_H$, and its closure in $\Omega_H$ is $C_z$. The field $F$ is dense in $H$, so the closure of $H$ is $\hat F$. The field $k$ is algebraically closed, so it is perfect. Theorem 7.2.12 with this $\Omega_H$ gives $[\hat F : \hat F^p] \le p^m$. $\square$

The corollary does not ask that the values of $z$ are linearly independent over $\mathbb{Q}$, or that $z$ is algebraically independent over $k$. In Example 7.2.5 we have $F \subseteq C_x$ and $d = 1 = m$, and in Example 7.2.6 we have $F \subseteq C_x$ and $d = 0$.

### Analytically bounded generators

We use the notions of Section 3.52. Let $\zeta = (\zeta_0, \dots, \zeta_n)$ be algebraically independent over a field $k$, let $E = k(\zeta)$ with a valuation $\nu$ of rank one, and let $L = E^h$. The Hasse derivatives $\partial^{[\alpha]}$ of $E$ with respect to $\zeta$ extend to $L$ (Lemma 3.52.2). The pair $(\zeta, \nu)$ is *analytically bounded* if there is $C \in \mathbb{R}^{n+1}$, a *bound*, with $\nu(\partial^{[\alpha]}g) \ge \nu(g) - C \cdot \alpha$ for each $g \in L$ and each $\alpha \in \mathbb{N}^{n+1}$ (Definition 3.52.3). It is enough to check this for $g \in E$ (Lemma 3.52.4). With $g = \zeta_i$ and $\alpha = e_i$ we get $C_i \ge \nu(\zeta_i)$ for each bound.

Two results of Section 3.52 are the tools. Theorem 3.52.6 (perturbation of generators): if $C$ is a bound and $\zeta' \in L^{n+1}$ has $\nu(\zeta'_i - \zeta_i) > C_i$ for each $i$, then $\zeta'$ is algebraically independent over $k$ and $h_L(k(\zeta')) = L$. Lemmas 3.52.9 and 3.52.10: let $K_i = k(\zeta_j : j \ne i)$, and let $\Lambda_i = \sup_a\tilde\nu(\zeta_i - a)$, the supremum over the elements $a$ of an algebraic closure $\bar K_i$ of $K_i$, for a valuation $\tilde\nu$ of $\bar K_i(\zeta_i)$ that extends $\nu$. If each $\Lambda_i$ is finite, then $\Lambda = (\Lambda_0, \dots, \Lambda_n)$ is a bound.

So a bound exists when no $\zeta_i$ is a limit of elements algebraic over the field of the other variables. Theorem 7.2.15 shows that in the Setting this happens exactly when $d = m + 1$.

**Proposition 7.2.14 (bounded generators are $p$-independent in the completion; Proposition 6.8.11).** Let $k$ be a perfect field of characteristic $p$, and let $E = k(\zeta)$, where $\zeta = (\zeta_0, \dots, \zeta_n)$ is algebraically independent over $k$. Let $\nu$ be a valuation of $E$ of rank one that is trivial on $k$, and assume that $(\zeta, \nu)$ is analytically bounded. Then $\zeta$ is $p$-independent in the completion $\hat E$ of $E$, and $\hat E$ has the $p$-degree $p^{n+1}$.

Status: a claim with a written proof, from Theorem 3.52.6. In its form in Chapter 6 the proof was read line by line by one reader of the project, not its writer, who found no false step. No outside expert has read it.

Lean: `Singularity.T3BoundedPIndependent.pDegree_closure_eq_of_isAnalyticBound` (tamnd/singularity-lean#941), with no named hypothesis, for a valuation of rank one that is not trivial on $E$. The main step, that no $\zeta_i$ lies in $\hat E^p(\zeta_j : j \ne i)$, is `notMem_closure_of_isAnalyticBound`. Lean takes $\hat E$ as the closure of $E$ in a complete algebraically closed field $\Omega$, and the bound as the values $\nu(c_i)$ of elements $c_i$ of $\Omega$, checked on $E$ (`Singularity.T3QuotedInputs.IsAnalyticBound`). The proof uses the separability step of Theorem 3.52.6 and no completion of an algebraic closure.

The idea. If $\zeta_0$ were in $\hat E^p(\zeta_1, \dots, \zeta_n)$, we could approximate it by an element $\zeta'_0$ of $E^p(\zeta_1, \dots, \zeta_n)$. Theorem 3.52.6 would make $L$ separable over $k(\zeta'_0, \zeta_1, \dots, \zeta_n)$. But $\zeta_0$ is purely inseparable over this field.

*Proof.* We have $E = E^p(\zeta)$, because $k = k^p$. By Lemma 7.2.2, part 2, $\hat E = \hat E^p(\zeta)$. By Lemma 7.2.2, part 3, $[\hat E : \hat E^p] \le p^{n+1}$, with equality if and only if $\zeta$ is $p$-independent in $\hat E$.

Assume that $\zeta$ is not $p$-independent in $\hat E$. Then some $\zeta_i$ lies in $\hat E^p(\zeta_j : j \ne i)$, by Lemma 7.2.2, part 3, applied to a maximal $p$-independent subfamily. Definition 3.52.3 does not change when we renumber the $\zeta_j$, so we can take $i = 0$. Write $\zeta'' = (\zeta_1, \dots, \zeta_n)$ and $\zeta_0 = \sum_\beta b_\beta^p\,\zeta''^\beta$ with $b_\beta \in \hat E$, the sum over $\beta \in \{0, \dots, p - 1\}^n$. Let $C$ be a bound. The field $E$ is dense in $\hat E$, so by (F5) there are $a_\beta \in E$ with $\nu((a_\beta^p - b_\beta^p)\zeta''^\beta) > C_0$ for each $\beta$. Let $\zeta'_0 = \sum_\beta a_\beta^p\,\zeta''^\beta$. Then $\nu(\zeta'_0 - \zeta_0) > C_0$, and $\zeta'_0$ lies in $E_1 = E^p(\zeta'') = k(\zeta_0^p, \zeta_1, \dots, \zeta_n)$. Theorem 3.52.6 applies to $\zeta' = (\zeta'_0, \zeta_1, \dots, \zeta_n) \in L^{n+1}$ and gives $h_L(k(\zeta')) = L$. We have $k(\zeta') \subseteq E_1 \subseteq L$, so $h_L(E_1) = L$ by Lemma 3.52.1, part 2. So $L$ is a henselization of $E_1$, and it is separable algebraic over $E_1$ by (F2). So $\zeta_0$ is separable over $E_1$. But $\zeta_0^p \in E_1$ and $\zeta_0 \notin E_1$, because $E_1$ is a rational function field in $\zeta_0^p, \zeta_1, \dots, \zeta_n$. So $\zeta_0$ is purely inseparable of degree $p$ over $E_1$. This is a contradiction. $\square$

**Theorem 7.2.15 (the analytic bound and the $p$-degree; Theorem 6.8.12).** Let $(F, \nu)$ be in the Setting. Let $\zeta = (\zeta_0, \dots, \zeta_m)$ be a family in $F^h$ that is algebraically independent over $k$, and give $E = k(\zeta)$ the restricted valuation. The pair $(\zeta, \nu)$ is analytically bounded exactly when $d = m + 1$. Assume $d = m + 1$, and for each $i$ put $K_i = k(\zeta_j : j \ne i)$ and $\Lambda_i = \sup_{a \in \tilde K_i}\nu(\zeta_i - a)$. Then each $\Lambda_i$ is finite, and $\Lambda = (\Lambda_0, \dots, \Lambda_m)$ is a bound.

Status: a claim with a written proof, from Theorem 7.2.12, Lemma 3.52.10 and Proposition 7.2.14. In its form in Chapter 6 the proof was read line by line by one reader of the project, not its writer, and the repair from that reading is kept here. No second person has checked the first paragraph of the proof. No outside expert has read it.

Lean: the claim for $d = m + 1$ is proved. `Singularity.T3AnalyticBound.exists_pos_le_valuation_sub` (tamnd/singularity-lean#866) proves that each $\Lambda_i$ is finite when $[\hat F : \hat F^p] = p^{m+1}$. The fact (F6) that its proof uses is `mem_closure_algClosure_of_isIntegral` and `algClosure_le_topologicalClosure` in the same module. `Singularity.T3OneVariableBound.exists_pos_valuation_hasseDeriv_eval_mul_le` (tamnd/singularity-lean#870) gives Lemma 3.52.9 for the polynomials in $\zeta_i$. `Singularity.T3DistanceBound.exists_isAnalyticBound` and `exists_isAnalyticBound_valuationSubring` (tamnd/singularity-lean#889) prove that $\Lambda$ is a bound, with Lemma 3.52.10 (`isAnalyticBound_of_distance`). The direction "bounded implies $d = m + 1$" is `Singularity.T3BoundedPDegree.pDegree_closure_eq_of_isAnalyticBound` (tamnd/singularity-lean#942), with Lemma 6.2.1 and Proposition 7.2.14 (tamnd/singularity-lean#941). Lean takes $\zeta$ in the closure $\hat F$, which contains $F^h$. These results have no named hypothesis. So the theorem is in Lean in both directions.

The idea. The completion $\hat F$ is finite over $\hat E$, so both have the same $p$-degree. If $\zeta$ is bounded, Proposition 7.2.14 gives $d = m + 1$. If $d = m + 1$ and some $\Lambda_i$ is infinite, then $E$ lies in the closure of the algebraic closure of a field with $m$ generators, and Theorem 7.2.12 gives $d \le m$.

*Proof.* The field $F^h$ is algebraic over $F$, so $\operatorname{trdeg}_kF^h = m + 1$, and $\zeta$ is a transcendence basis of $F^h$ over $k$. So $F^h$ is algebraic over $E$. If the valuation were trivial on $E$, it would be trivial on $F^h$ (Exercise 5), and so on $F$, which is false. So the valuation of $E$ has rank one, as Section 3.52 asks. The field $F_1 = F(\zeta) \subseteq F^h$ is finite over $F$. It is finitely generated over $k$ and algebraic over $E$, so it is finite over $E$, say $F_1 = E(y_1, \dots, y_r)$. We have $F \subseteq F_1 \subseteq F^h \subseteq \hat F$, so the closure of $F_1$ is $\hat F$. Let $\hat E$ be the closure of $E$. The field $\hat E(y_1, \dots, y_r)$ is finite over $\hat E$, so it is closed by (F1). It contains $F_1$, so it is $\hat F$. So $\hat F$ is finite over $\hat E$, and $[\hat E : \hat E^p] = [\hat F : \hat F^p] = p^d$ by Lemma 6.2.1.

If $(\zeta, \nu)$ is analytically bounded, then $[\hat E : \hat E^p] = p^{m+1}$ by Proposition 7.2.14. So $d = m + 1$.

Let $d = m + 1$. Fix $i$. Lemma 3.52.9 defines $\Lambda_i$ with an algebraic closure $\bar K_i$ of $K_i$ and a valuation $\tilde\nu$ of $\bar K_i(\zeta_i)$ that extends $\nu$, and Lemmas 3.52.9 and 3.52.10 hold for each such choice. We choose $\tilde\nu$ as follows. The field $\bar K_i(\zeta_i)$ is algebraic over $E$, and $\Omega$ is algebraically closed, so there is an embedding $\varphi$ of $\bar K_i(\zeta_i)$ in $\Omega$ over $E$. Put $\tilde\nu = \nu \circ \varphi$. The image $\varphi(\bar K_i)$ is algebraically closed and algebraic over $K_i$, so it is $\tilde K_i$. So $\Lambda_i$ is the supremum in the statement.

Assume that $\Lambda_i = \infty$. Then $\zeta_i$ lies in the closure $C$ of $\tilde K_i$. The field $C$ is closed and algebraically closed by (F6), so $E = K_i(\zeta_i) \subseteq C$, and $H = h_\Omega(E) \subseteq C$, because $H$ is algebraic over $E$. Let $\Omega_H$ be the closure in $\Omega$ of the algebraic closure of $H$ in $\Omega$, as in the proof of Corollary 7.2.13. Then $\tilde K_i$ is the algebraic closure of $K_i$ in $\Omega_H$, and its closure in $\Omega_H$ is $C$. Theorem 7.2.12, for $H$ and the $m$ elements $\zeta_j$ with $j \ne i$, gives $[\hat H : \hat H^p] \le p^m$. The field $\hat E$ is complete, so it is henselian by (F2), and $H \subseteq \hat E$ by Lemma 3.52.1, part 1. So $\hat H = \hat E$, and $[\hat E : \hat E^p] \le p^m$. This contradicts $d = m + 1$. So each $\Lambda_i$ is finite, and Lemma 3.52.10 gives the bound $\Lambda$. $\square$

The second half of the proof does not use the Setting or the value $m + 1$ of the number of generators. For $N$ algebraically independent elements of a complete algebraically closed field, if one of them lies in the closure of the algebraic closure of the others, then the completion of the field they generate has $p$-degree at most $p^{N-1}$. Theorem 9.93.1 states this general form, and Section 9.93 uses it to show that full $p$-degree forces $\tau = 2$ for the data of Target T5.

So in the open case $d = m + 1$ we have a strong tool: each transcendence basis of $F^h$ can be moved by a small amount without a change of the henselization. The next corollary uses it.

**Corollary 7.2.16 (the perturbation theorem when $d = m + 1$; Corollary 6.8.13).** Let $(F, \nu)$ be in the Setting with $d = m + 1$.

1. Suppose that some $\zeta \in (F^h)^{m+1}$ is algebraically independent over $k$, satisfies $h_{F^h}(k(\zeta)) = F^h$, and has values $\nu(\zeta_1), \dots, \nu(\zeta_m)$ that are linearly independent over $\mathbb{Q}$. Then both HR($F$) and M($F$) hold.
2. If HR($F'$) holds for a field $F'$ with $F \subseteq F' \subseteq F^h$ that is finite over $F$, then HR($F$) holds.
3. HR($F$) is equivalent to the existence of a family $\zeta$ as in part 1.

Status: a claim with a written proof. In their form in Chapter 6, parts 1 and 2 were read line by line by one reader of the project, not their writer. The proof of HR($F$) in part 1 is direct here (Remark 7.2.17). That proof and part 3 are new in this text, and no second person has checked them. The claim M($F$) rests on the quoted Proposition 3.50.7. No outside expert has read it.

Lean: parts 1 and 3 are in the module `T3RationalGenerators` (tamnd/singularity-lean#866). Part 1, HR($F$), is `Singularity.T3RationalGenerators.hasRationalHenselianSubfield_of_isHenselianGeneratingFamily`, with no named hypothesis. The claim M($F$) of part 1 is `hasPropertyM_of_isHenselianGeneratingFamily`, with the named hypothesis `RationalM`. Part 3 is `exists_isHenselianGeneratingFamily` and `hasRationalHenselianSubfield_iff`. Part 2 is `Singularity.T3RationalHenselian.hasRationalHenselianSubfield_of_le_henselization` (tamnd/singularity-lean#847), with no named hypothesis. `Singularity.T3DenseRationalAll.hasRationalHenselianSubfield_of_le_henselization` (tamnd/singularity-lean#973) proves part 2 for each $d$, also for $d \le m$ (Exercise 6), without the condition that $F'$ is finite over $F$. For $d \le m$ it uses Theorem 7.3.12 with the named hypothesis `Singularity.T3HRSmall.CompletionIsAlgClosed`.

*Proof.* (1) By Theorem 7.2.15, $(\zeta, \nu)$ is analytically bounded. Let $C$ be a bound. The hypothesis says that $F^h$ is a henselization of $k(\zeta)$, so we can take $L = F^h$ in Section 3.52. The field $F$ is dense in $F^h$. By (F5) there are $\zeta'_i \in F$ with $\nu(\zeta'_i - \zeta_i) > C_i$ for each $i$. Since $C_i \ge \nu(\zeta_i)$, we get $\nu(\zeta'_i) = \nu(\zeta_i)$. Theorem 3.52.6 shows that $\zeta'$ is algebraically independent over $k$ and $h_{F^h}(k(\zeta')) = F^h$. Put $t = \zeta'_0$ and $x_i = \zeta'_i$ for $1 \le i \le m$. Then $x, t \in F$, the values $\nu(x_i) = \nu(\zeta_i)$ are linearly independent over $\mathbb{Q}$, and $F^h$ is a henselization of $k(x, t)$ that contains $F$. So $k(x, t) \subseteq F \subseteq k(x, t)^h$, with the inclusion of $F$ in $F^h$ as the embedding. This is HR($F$). Proposition 3.50.7 gives M($F$).

(2) The field $F'$ is finite over $F$ and lies in $F^h$, which is immediate over $F$. So $F'$ is in the Setting. HR($F'$) gives $x' \in F'^m$ with values that are linearly independent over $\mathbb{Q}$ and $t' \in F'$ with an embedding of $F'$ in $k(x', t')^h$ over $k(x', t')$ that respects the valuations. So $F'$ is algebraic over $k(x', t')$, and $x', t'$ are algebraically independent over $k$. Lemma 3.52.1, part 4, with $H = F^h$, $E_1 = k(x', t')$ and $E_2 = F'$, gives $h_{F^h}(k(x', t')) = h_{F^h}(F')$. By Lemma 3.52.1, parts 0 and 2, $h_{F^h}(F') = h_{F^h}(F) = F^h$. So part 1 applies to $\zeta = (t', x')$, and it gives HR($F$).

(3) If $\zeta$ exists, part 1 gives HR($F$). Conversely, HR($F$) is the hypothesis of part 2 with $F' = F$, and the proof of part 2 gives $\zeta = (t, x)$ as in part 1. $\square$

So when $d = m + 1$, HR($F$) depends only on the henselian valued field $F^h$ over $k$. Section 7.4 proves more: it depends only on $\hat F$ (Theorem 7.4.9).

**Remark 7.2.17 (HR without Theorem 3.47.2).** The earlier proof in Chapter 6 reached part 1 of Corollary 7.2.16 in the other order. It first got M($F$) from Theorem 3.52.13 and then HR($F$) from M($F$) by Proposition 3.50.7. That last step of Proposition 3.50.7 is free of Theorem 3.47.2. But Theorem 3.52.13 itself derives M($F$) from HR($F$) by the step from statement 3 to statement 1 of Proposition 3.50.7, and that step needs Theorem 3.47.2, part 3, and Lemma 3.45.8. So the earlier proof made HR($F$) in Corollary 6.8.13 depend on Theorem 3.47.2. In case (a) the project knows no literature support for that theorem. The proof above uses only the first half of the proof of Theorem 3.52.13, which gives HR($F$) at once. Thus HR($F$) in parts 1 to 3 of Corollary 7.2.16 needs only Section 3.52 and Theorem 7.2.15, and Proposition 3.50.7 enters only for M($F$). The earlier proof had no false step. It had a dependence that it did not need, and this matters because Theorem 7.1.3 puts HR at the center.

Status: a remark on the proofs. New in this text, with no check by a second person.

This statement is not in Lean.

### Five equivalent conditions

**Corollary 7.2.18 (the case $d \le m$; Corollary 6.8.14).** Let $(F, \nu)$ be in the Setting. These conditions are equivalent.

1. $d \le m$.
2. Some $x \in F^m$ has values that are linearly independent over $\mathbb{Q}$ and satisfies $F \subseteq C_x$.
3. Some $z \in F^m$ satisfies $F \subseteq C_z$.
4. There is a transcendence basis $\zeta$ of $F^h$ over $k$ for which $(\zeta, \nu)$ is not analytically bounded. This is the same as saying that $(\zeta, \nu)$ is analytically bounded for no transcendence basis $\zeta$ of $F^h$ over $k$.
5. The extension $\hat F | F$ is not separable.

Under these conditions both HR($F$) and M($F$) hold.

Status: a claim with a written proof. In its form in Chapter 6 the proof was read line by line by one reader of the project, not its writer, who found items 1 to 4 correct. The proof of item 5 is corrected here (Remark 7.2.19), and no second person has checked the corrected proof. The step from item 1 to item 2 and the last claim are Theorem 7.3.12 (Theorem 6.8.3), and Section 7.3 proves them. No outside expert has read it.

Lean: only the first step of the proof that items 1 and 5 are equivalent, `Singularity.T3CompletionDegree.pDegree_completion_eq_iff_linearIndependent` (tamnd/singularity-lean#736): $[\hat F : \hat F^p] = [F : F^p]$ if and only if a basis of $F$ over $F^p$ stays linearly independent over $\hat F^p$. The form for $[F : F^p] = p^{m+1}$ is `isAnalyticRegime_completion_iff`. No named hypothesis. Items 2 to 4, the step of item 5 that uses the criterion of MacLane, and the last claim are not joined in Lean.

Here "separable" is meant in the sense of MacLane for extensions that need not be algebraic: $\hat F | F$ is separable if $\hat F$ and $F^{1/p}$ are linearly disjoint over $F$ inside a common field. The criterion of MacLane says that this is the same as the separability of each finitely generated subextension [Mat, Section 26].

*Proof.* Item 1 gives item 2 by Theorem 7.3.12. Item 2 gives item 3. Item 3 gives item 1 by Corollary 7.2.13. A transcendence basis of $F^h$ over $k$ has $m + 1$ elements, so items 1 and 4, in both forms, are equivalent by Theorem 7.2.15.

Items 1 and 5. Let $z$ be a $p$-basis of $F$. By Lemma 7.2.3, $d = m + 1$ if and only if $z$ is $p$-independent in $\hat F$. The monomials $z^\alpha$ with exponents less than $p$ are a basis of $F$ over $F^p$. So $z$ is $p$-independent in $\hat F$ if and only if this basis stays linearly independent over $\hat F^p$, that is, if and only if $F$ and $\hat F^p$ are linearly disjoint over $F^p$ [Lan02, Chapter VIII, Section 3]. All these fields lie in $\Omega$. The field $\Omega$ is algebraically closed by (F6), so it is perfect, and its Frobenius map $\varphi(a) = a^p$ is an automorphism of $\Omega$. Its inverse $\varphi^{-1}$ maps $F^p$ onto $F$, $F$ onto $F^{1/p} = \{a \in \Omega : a^p \in F\}$, and $\hat F^p$ onto $\hat F$. A field automorphism keeps linear disjointness. So $F$ and $\hat F^p$ are linearly disjoint over $F^p$ if and only if $F^{1/p}$ and $\hat F$ are linearly disjoint over $F$. By the criterion of MacLane [Mat, Section 26], this holds if and only if $\hat F$ is separable over $F$. So $d = m + 1$ if and only if $\hat F | F$ is separable. This is the equivalence of items 1 and 5.

The last claim is Theorem 7.3.12. $\square$

**Remark 7.2.19 (a gap in the earlier proof of item 5 in Chapter 6).** The earlier proof of Corollary 6.8.14 in Section 6.8 said that "the Frobenius map is an isomorphism of $\hat F$ onto $\hat F^p$, and it maps $F^{1/p}$ onto $F$". As written, this was wrong. The field $\hat F$ does not contain $F^{1/p}$. For example, $x_1^{1/p}$ is not in $\hat F$ if $\nu(x_1) \notin p\Gamma_F$. So the Frobenius map of $\hat F$ cannot act on $F^{1/p}$. The proof above repairs this: it works in the perfect field $\Omega$, which contains both $\hat F$ and $F^{1/p}$, and it uses the inverse of the Frobenius automorphism of $\Omega$. Corollary 6.8.14 keeps its statement.

Status: a remark on the proofs. New in this text, with no check by a second person.

This statement is not in Lean.

The five conditions show that $d \le m$ is a "smallness" condition from several points of view. In terms of approximation, $F$ is a limit of algebraic elements over $m$ of its elements (item 3). In terms of derivatives, the Hasse derivatives along some generator are not bounded (item 4). In terms of field theory, $\hat F$ is inseparable over $F$ (item 5). Example 7.2.5 shows item 5 at work: the $p$-basis $(x, u)$ of $F$ becomes $p$-dependent in $\hat F$.

**Remark 7.2.20 (a condition that is stronger; Remark 6.8.15).** If $F \cap \hat F^p \ne F^p$, then $d \le m$. Indeed, take $u \in F \cap \hat F^p$ with $u \notin F^p$. By (F3), part 3, $u$ is a part of a $p$-basis $(u, c_1, \dots, c_m)$ of $F$. By Lemma 7.2.3 this $p$-basis generates $\hat F$ over $\hat F^p$, and $u \in \hat F^p$. So $\hat F = \hat F^p(c_1, \dots, c_m)$, and $d \le m$.

Status: elementary. The proof had no check by a second person.

Lean: `Singularity.T3CompletionDegree.exists_pDegree_completion_eq_pow_le_of_mem` (tamnd/singularity-lean#736). No named hypothesis.

The converse is false. A field with $d \le m$ can have $F \cap \hat F^p = F^p$. Then the inseparability of $\hat F | F$ is not seen by single elements of $F$, only by the linear relations between them.

**Example 7.2.21 (a field with $d = m$ and $F \cap \hat F^p = F^p$; Remark 6.8.15).** Let $p = 2$ and $m = 1$. Let $e_0, e_1 \in k[[x]]$ be such that $x, e_0, e_1$ are algebraically independent over $k$. Put $t = e_0^2 + xe_1^2$ and $F = k(x, t) \subseteq k((x))$, with the valuation of $k((x))$. Then $F$ is in the Setting with $m = 1$, $d = 1 = m$, and $F \cap \hat F^2 = F^2$.

Status: a claim with a written proof. The reader who checked Section 6.8 line by line found this example. The writer of Chapter 6 did the computation once more, and no other second person has checked it.

This statement is not in Lean.

*Proof.* The elements $e_0, e_1$ exist, because the transcendence degree of $k((x))$ over $k(x)$ is infinite. The element $e_1^2 = (t + e_0^2)/x$ lies in $k(x, t, e_0)$, so $k(x, t, e_0)$ has the transcendence degree 3 over $k$. So $x, t$ are algebraically independent, and $e_0$ is transcendental over $F$. The field $k(x)$ is dense in $k((x))$, so $\hat F = k((x))$, $\Gamma_F = \mathbb{Z}$, and the residue field is $k$. So $F$ is in the Setting with $m = 1$, and $d = 1$ by Example 7.2.4.

The field $k$ is perfect, so $\hat F^2 = k((x^2))$, and $k((x)) = k((x^2)) \oplus x\,k((x^2))$. Let $u \in F$. The elements $1, x, t, xt$ are a basis of $F$ over $F^2$, because $(x, t)$ is a $p$-basis of $F$ by (F3). So $u = a + bx + ct + gxt$ with $a, b, c, g \in F^2 \subseteq k((x^2))$. Also $e_0^2, e_1^2 \in k((x^2))$. So

$$u = (a + ce_0^2 + gx^2e_1^2) + x(b + ce_1^2 + ge_0^2),$$

and the first summand lies in $k((x^2))$. So $u \in \hat F^2$ if and only if $b + ce_1^2 + ge_0^2 = 0$. Let $\beta, \gamma, \delta \in F$ be the square roots of $b, c, g$. Then the condition is $(\beta + \gamma e_1 + \delta e_0)^2 = 0$, that is, $\beta + \gamma e_1 + \delta e_0 = 0$.

Assume that $\gamma \ne 0$. Then $e_1 = (\beta + \delta e_0)/\gamma$, so $e_1^2 = (\beta^2 + \delta^2e_0^2)/\gamma^2$. Also $e_1^2 = (t + e_0^2)/x$. Both sides are polynomials in $e_0$ over $F$, and $e_0$ is transcendental over $F$. The coefficients of $e_0^2$ give $\delta^2/\gamma^2 = 1/x$. So $\delta \ne 0$ and $x = (\gamma/\delta)^2 \in F^2$. This is false, because $\nu(x) = 1$ is odd. So $\gamma = 0$. Then $\beta + \delta e_0 = 0$, and so $\delta = 0$ and $\beta = 0$, because $e_0$ is transcendental over $F$. So $b = c = g = 0$, and $u = a \in F^2$. $\square$

### The pair (1, 2) and the derivation test

The last example shows the other side of Theorem 7.2.15: a field with $d = m + 1$, and a generator with a finite distance $\Lambda_0$.

**Example 7.2.22 (the pair (1, 2); Theorem 6.10.25).** Let $\ell \ne p$ be a prime, let $u = \sum_{i \ge 1}x^{1 - \ell^{-i}} \in H$, and let $F = k(x, u)$. Then $F$ is in the Setting with $m = 1$, $s = 1$ and $d = 2$, and $F \not\subseteq C_x$. For $\zeta = (u, x)$ we have $\Lambda_0 = 1$, with $\Lambda_0$ computed in the completion $\Omega_H$ of an algebraic closure of $H$, and $\Lambda_1$ is finite.

Status: a claim with a written proof, from Lemma 6.10.24, which rests on Lemma 6.10.23. In Chapter 6 the proof of $d = 2$ was read line by line by one reader of the project, not its writer, who found no false step. The claim on $\Lambda_0$ and $\Lambda_1$ is new in this text, and no second person has checked it. No outside expert has read it.

This statement is not in Lean.

The idea. The element $u$ has the distance $1$ to the algebraic closure of $k(x)$. So the derivation $d/du$ of $k(x, u)$ lowers values by at most $1$. Such a derivation extends to $\hat F$ and kills $\hat F^p$ and $x$, but not $u$. So $u \notin \hat F^p(x)$.

*Proof.* We quote Lemma 6.10.24: each $\alpha \in \Omega_H$ that is algebraic over $k(x)$ has $\nu(u - \alpha) < 1$, and $u$ is transcendental over $k(x)$. The truncations $T_r = \sum_{i < r}x^{1 - \ell^{-i}}$ are algebraic over $k(x)$, and $\nu(u - T_r) = 1 - \ell^{-r} \to 1$. So $\operatorname{dist}(u, \widetilde{k(x)}) = 1$ in $\Omega_H$. This is $\Lambda_0 = 1$ for $\zeta_0 = u$ and $K_0 = k(x)$, with the valuation $\tilde\nu$ that $\Omega_H$ gives.

The field $F$ has $\operatorname{trdeg}_kF = 2$. The exponents of $x$ and of $u$ lie in $\mathbb{Z}[1/\ell]$, so $1 \in \Gamma_F \subseteq \mathbb{Z}[1/\ell]$, and the residue field is $k$. The other conditions of the Setting hold as in the proof of Theorem 6.10.15, part 1. We have $1 \notin p\Gamma_F$, because $1/p \notin \mathbb{Z}[1/\ell]$. So $s \ge 1$, and $s = 1 = m$ by Lemma 3.55.6, part 1. By (F4), $\Gamma_{\hat F} = \Gamma_F$, so $x$ is not a $p$-th power in $\hat F$.

Let $D$ be the $k(x)$-linear derivation of $F = k(x)(u)$ with $Du = 1$. Let $g \in k(x)[X]$ be nonconstant, and write $g = e\prod_j(X - \alpha_j)$ in $\Omega_H$. Then $g'(u) = g(u)\sum_j(u - \alpha_j)^{-1}$, and each term has the value $-\nu(u - \alpha_j) > -1$. So $\nu(D(g(u))) = \nu(g'(u)) \ge \nu(g(u)) - 1$, and by the quotient rule $\nu(Dh) \ge \nu(h) - 1$ for each $h \in F^\times$ (Lemma 6.10.7). So $D$ is uniformly continuous, and it extends to a continuous derivation $\bar D$ of $\hat F$ (Lemma 6.10.6). It is $0$ on $\hat F^p$, because $\bar D(h^p) = ph^{p-1}\bar Dh = 0$, and $\bar Dx = 0$. Its kernel is a subfield, so it contains $\hat F^p(x)$. But $\bar Du = 1$. So $u \notin \hat F^p(x)$. By Lemma 7.2.2, part 3, $(x, u)$ is $p$-independent in $\hat F$, so $d \ge 2$, and $d = 2$ by Lemma 7.2.3.

Lemma 6.10.24 gives $u \notin C_x$, so $F \not\subseteq C_x$. Finally $d = m + 1$, so Theorem 7.2.15 says that $(\zeta, \nu)$ is analytically bounded and that $\Lambda_1$, computed in $\Omega$, is finite. The field $\Omega_H$ contains $F$, and it is complete and algebraically closed, so the proof of Theorem 7.2.15 works with $\Omega_H$ in place of $\Omega$. So $\Lambda_1$ computed in $\Omega_H$ is finite too. $\square$

In this example the derivative bound of Lemma 3.52.9 for $i = 0$ and $l = 1$ is the bound $\nu(Dh) \ge \nu(h) - 1$ above. The field $F$ is a rational function field, so HR($F$) holds trivially. The example illustrates Theorem 7.2.15. It gives no new case of HR.

**Remark 7.2.23 (the pairs for $m = 1$).** For $m = 1$ the pairs $(s, d)$ that occur are these (Section 6.10).

| $(s, d)$ | occurs | example | $F \subseteq C_x$ for the $x$ of the example |
|---|---|---|---|
| $(1, 0)$ | no | Lemma 7.2.3 | |
| $(1, 1)$ | yes | Examples 7.2.4 and 7.2.5 | yes |
| $(1, 2)$ | yes | Example 7.2.22 | no |
| $(0, 0)$ | yes | Example 7.2.6 | yes |
| $(0, 1)$ | yes | Theorem 6.10.20 | yes |
| $(0, 2)$ | yes | Theorem 6.10.15 | no |

The last column agrees with Corollary 7.2.18: for $m = 1$ a field with $d = 2$ lies in no $C_z$ with $z \in F$, and a field with $d \le 1$ lies in some $C_x$. For each $m \ge 1$, Corollary 6.10.17 gives a field with $s = m - 1$ and $d = m + 1$. So the open case $s < m$, $d = m + 1$ of Theorem 7.1.3 is not empty for any $m$.

Status: a summary of Section 6.10, with its status. Each field in the table is a rational function field $k(x, t)$, so HR holds for it trivially.

This statement is not in Lean.

### Exercises

1. Let $L$ be a field of characteristic $p$, and let $c = (c_1, \dots, c_e)$ be a family in $L$. Show that $c$ is $p$-independent in $L$ if and only if $c_i \notin L^p(c_j : j < i)$ for each $i$. Hint: Lemma 7.2.2, part 3, and the tower $L^p \subseteq L^p(c_1) \subseteq \dots$.
2. Show that $k((x))^p = k((x^p))$ and that $\{x\}$ is a $p$-basis of $k((x))$. Hint: $k$ is perfect, and the Frobenius map is continuous; split a series by its exponents modulo $p$.
3. Without Lemma 7.2.3, show that $s = 1$ and $d = 0$ cannot both hold. Hint: an element of $\hat F$ whose value is not in $p\Gamma_F$ is not a $p$-th power.
4. In Example 7.2.5, show that $u \notin F^p(x)$ but $u \in \hat F^p(x)$. Write down an element $w \in k((x))$ with $u - \sum_{n < p}x^{n!} = w^p$. Hint: $(x, u)$ is a $p$-basis of $F$ by (F3).
5. Let $(L, \nu)$ be a valued field, and let $K \subseteq L$ be a subfield with $\nu$ trivial on $K$. (a) Show that $\nu$ is trivial on each element of $L$ that is algebraic over $K$. (b) Show that $K$ is closed in $L$ when $\nu$ is trivial on $K$ and has real values. Hint: (a) if $\nu(a) < 0$ and $a^n + c_{n-1}a^{n-1} + \dots + c_0 = 0$ with $c_j \in K$, then the term $a^n$ has the smallest value; for $\nu(a) > 0$ use $1/a$. (b) A Cauchy sequence in $K$ is constant from some index on.
6. Show that part 2 of Corollary 7.2.16 also holds when $d \le m$. Hint: Theorem 7.3.12.
7. Let $C$ be a bound for $(\zeta, \nu)$. Show that $C_i \ge \nu(\zeta_i)$, and that $\nu(\zeta'_i - \zeta_i) > C_i$ gives $\nu(\zeta'_i) = \nu(\zeta_i)$. Hint: $g = \zeta_i$ and $\alpha = e_i$ in Definition 3.52.3.
8. In Example 7.2.22, show directly that $x \notin \hat F^p$. Hint: $\Gamma_{\hat F} = \Gamma_F \subseteq \mathbb{Z}[1/\ell]$.
9. Let $F$ be in the Setting with $d = m + 1$, and let $z$ be a $p$-basis of $F$. Show that $z$ is a $p$-basis of $\hat F$, and that an element of $F$ lies in $\hat F^p$ only if it lies in $F^p$. Hint: Lemma 7.2.3, and the uniqueness of the coordinates in the basis $z^\alpha$. Compare with Remark 7.2.20.
10. Let $M = k((x))$, and let $P$ be the field of Example 7.2.6. Give a complete field $N$ with $M \subseteq N \subseteq P$ and $[N : N^p] = p$ that is not $M$, and one with $[N : N^p] = 1$. Hint: $k((x^{1/p}))$, and $P$ itself; Theorem 7.2.9 says that no other value occurs.

### What this section does not prove

- It does not prove HR($F$) when $d = m + 1$. That is the case of Theorem 7.1.3 that needs (UP$_m$). For $m \ge 3$, (UP$_m$) and HR($F$) are proved in Theorem 7.14.1, a result of this project that no outside expert has read. The Lean form of (UP$_m$) is proved in Lean (tamnd/singularity-lean#1035).
- It does not prove Target T3, local uniformization in characteristic $p$ in dimension 4 or more, or $\mathrm{Res}(p, 4)$.
- It does not prove Theorem 7.3.12 (Theorem 6.8.3), which gives the implication from item 1 to item 2 of Corollary 7.2.18 and HR($F$) when $d \le m$. Section 7.3 proves it.
- It does not remove the cited input of Proposition 3.50.7 from M($F$) in Corollaries 7.2.16 and 7.2.18. Remark 7.2.17 removes it only from HR($F$).
- It does not compute $d$ for a given field in general. Example 7.8.5 gives a field in the Setting with $s < d \le m$ for each $m \ge 2$.
- It does not check the quoted facts (F1) to (F6), the equivalence of norms, the criterion of MacLane, or the results of Section 3.52 again. Section 7.3 proves the last claim of (F6) in Proposition 7.3.18.

### Status

- Lemmas 7.2.1 to 7.2.3 and Remark 7.2.20 are elementary, with proofs. Lemma 7.2.10 is a known fact with a proof. The other statements are claims of this project with written proofs, taken from Sections 6.1, 6.8 and 6.10.
- The proofs of Lemmas 7.2.7, 7.2.8 and 7.2.10, Theorems 7.2.9, 7.2.12 and 7.2.15, Propositions 7.2.11 and 7.2.14, Corollary 7.2.13, parts 1 and 2 of Corollary 7.2.16 and items 1 to 4 of Corollary 7.2.18 had one line by line check inside the project, in their form in Section 6.8, by a reader who did not write them.
- These parts are new in this text and had no check by a second person: the proof of Lemma 7.2.1, part 2, without Lemma 5.1.2; Lemma 7.2.2 in this form; the closed image in Step 1 of the proof of Proposition 7.2.11; the direct proof of HR($F$) in Corollary 7.2.16, part 1, and Remark 7.2.17; the corrected proof of item 5 of Corollary 7.2.18 and Remark 7.2.19; the formula of Example 7.2.5; the claim on $\Lambda_0$ and $\Lambda_1$ in Example 7.2.22; the exercises.
- This section closes three gaps of the earlier proofs in Chapter 6. The earlier proof of item 5 of Corollary 6.8.14 applied the Frobenius map of $\hat F$ to $F^{1/p}$, which is not inside $\hat F$ (Remark 7.2.19). The earlier proof of HR($F$) in Corollary 6.8.13, part 1, went through M($F$), and so through Theorem 3.47.2, with no need (Remark 7.2.17). Step 1 of the earlier proof of Proposition 6.8.8 used the restriction isomorphism for a Galois extension that may be infinite, but did not show that the image is closed (proof of Proposition 7.2.11). No statement of Chapter 6 changes because of them.
- M($F$) in Corollaries 7.2.16 and 7.2.18 depends on Proposition 3.50.7, Theorem 3.47.2 in case (a) and Lemma 3.45.8.
- No outside expert has read this section. Part 1 of Lemma 7.2.1 is in Lean (tamnd/singularity-lean#720). Parts 1 and 2 of Lemma 7.2.2, the bound of Lemma 7.2.3 and Lemma 7.2.7 are in Lean in the module `T3CompletionDegree` (tamnd/singularity-lean#709). All are on `main`. Section 7.9 describes them. Later Lean work proves more. Lemma 7.2.2, part 3, and Lemma 7.2.3 in full are in Lean (tamnd/singularity-lean#734). Lemmas 7.2.8 and 7.2.10, Theorems 7.2.9 and 7.2.12, Proposition 7.2.11 and Corollary 7.2.13 are in Lean with no named hypothesis (tamnd/singularity-lean#789, tamnd/singularity-lean#800, tamnd/singularity-lean#811). Theorem 7.2.15 for $d = m + 1$ is in Lean (tamnd/singularity-lean#866, tamnd/singularity-lean#870, tamnd/singularity-lean#889), and Proposition 7.2.14 and the direction "bounded implies $d = m + 1$" are in Lean as well (tamnd/singularity-lean#941, tamnd/singularity-lean#942). So Theorem 7.2.15 is in Lean in full. Corollary 7.2.16, parts 1 and 3, is in Lean (tamnd/singularity-lean#866), and part 2 is in Lean (tamnd/singularity-lean#847). Part 2 for each $d$, which is Exercise 6, is in Lean with the named hypothesis `CompletionIsAlgClosed` (tamnd/singularity-lean#973). The fact (F2) for a closed subfield of a complete algebraically closed field, and Lemma 3.52.1, part 1, are `Singularity.T3HenselComplete.henselianLocalRing_of_isClosed`, `isHenselianIn_of_isClosed` and `henselization_le_of_isClosed` (tamnd/singularity-lean#892). Remark 7.2.20 and the first step of the proof of items 1 and 5 of Corollary 7.2.18 are in Lean (tamnd/singularity-lean#736). The rest of Corollary 7.2.18 is not joined in Lean.

### Notes and references

Proposition 7.2.11 is a version for characteristic $p$ of the theorem of Ax, Sen and Tate, which describes the Galois invariants in the completion of an algebraic closure. Ax gives a proof in J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Our proof uses an almost trace. It works since a perfect field of characteristic $p$ contains elements of trace $1$ whose values are close to $0$. We have not compared our proof with that of Ax. For Theorems 7.2.9, 7.2.12 and 7.2.15 in this form we know no source. We did not search the literature in full, so this does not show that they are new.

- N. Bourbaki, Topological Vector Spaces, Chapter I, Section 2, Theorem 2. Used: the equivalence of norms in Lemma 7.2.7.
- S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984, Section 2.3.3. Used: the equivalence of norms in Lemma 7.2.7, as a second source.
- J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Cited for Proposition 7.2.11.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations, the fundamental inequality and algebraic closures, through (F1), (F2), (F4) and (F6), and the fact that a relatively algebraically closed subfield of a henselian field is henselian, in Proposition 7.2.11.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: Chapter VI, Sections 1 and 14 (the restriction of Galois groups and infinite Galois theory) in Proposition 7.2.11, Chapter VI, Section 5 (the trace) in Lemma 7.2.10, and Chapter VIII, Section 3 (linear disjointness) in Corollary 7.2.18.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases and the criterion of MacLane for separability), through (F3) and in Corollary 7.2.18.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter II, Theorem 8.6A, through Lemma 3.55.5 and (F3).
