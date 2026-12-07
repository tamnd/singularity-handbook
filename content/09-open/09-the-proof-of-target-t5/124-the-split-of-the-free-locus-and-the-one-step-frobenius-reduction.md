---
title: "The split of the free locus and the one-step Frobenius reduction"
nodes: []
sources: [Kap42, EP, Lan02, ER2]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The split of the free locus and the one-step Frobenius reduction

Section 9.118 showed that (MG)$_2$ is the statement that the class $X_x$ is empty for each value basis $x$ (Definition 9.118.3, part 4, and Corollary 9.118.12). A field $F$ of $X_x$ is a datum of T5-R with $\tau(F) = 2$ and M, and its henselization $N = F^h$ has no henselian good pair. By Theorem 9.113.21, part 3, a pair $(u, v)$ with $N = h(K_0(u, v))$ is a henselian good pair if and only if its first entry $u$ satisfies the condition (b): no element of $N$ that is transcendental over $K_0(u)$ has the algebraic type over $K_0(u)$. So a field of $X_x$ can fail in two ways. Each $u$ can fail (b), or some $u$ satisfies (b) and has no second entry. This section studies the two ways.

The first tool is a criterion for (b). Put $H = h(K_0(u))$. An element $a$ algebraic over $H$ is a defect center if its distance to $H$ is finite and not attained. Its defect ball is the closed ball around $a$ with this distance as radius. Then (b) fails if and only if $F$ meets a defect ball of $H$ (Theorem 9.124.5). This splits $X_x$ into two parts. In the part $X^{\rm nb}$ each $u$ fails (b). In the part $X^{\rm b}$ some $u$ satisfies (b), and then $N$ is a finite immediate extension of the henselization of a cell 2 field (Theorem 9.124.15). The second tool is the $p$-degree. At $\tau = 2$ each first level $H$ has full $p$-degree in its closure, so $H$ is relatively algebraically closed in $\hat H$ (Theorem 9.124.18). The third tool is a one-step form of the Frobenius reduction of Section 4.3 over the base $H$ (Theorem 9.124.36).

We prove these things.

- Defect balls (Theorem 9.124.5 and Corollaries 9.124.7 to 9.124.13). For $u \in N$ transcendental over $K_0$, condition (b) fails if and only if $F$ meets a defect ball of $H$, if and only if $N$ or $\hat F$ does. Each defect ball has a center $a$ with $H(a)/H$ immediate. So (b) depends only on $H$ and $\hat F$, and membership in $X_x$ is a test by elements of $F$.
- The split (Theorem 9.124.15, Proposition 9.124.16 and Corollary 9.124.17). $X_x$ is the disjoint union of $X^{\rm nb}$ and $X^{\rm b}$. In $X^{\rm b}$ the first entry has no partner, and a partner is the same as a dense field $H(v')$. (MG)$_2$ holds if (NB) and (PQ$_{\rm b}$) hold.
- The $p$-degree of the first level (Theorem 9.124.18 and Corollaries 9.124.19 to 9.124.21). Each first level $H$ has the $p$-degree $p^{m+1}$ in its closure, and each second level has $p^{m+2}$. So (b) forces $A_N(u) = H$, and in cell 4 condition (b) fails at each $u \in F$ with $F$ rational over $A_F(u)$. Part 2 of Theorem 9.124.18 is in Section 9.59. We give a second proof.
- Partners (Lemma 9.124.23 to Proposition 9.124.27). A first entry in $N^p(x)$ has no partner. Under (b), partners are stable under small perturbations, can be taken in $F$, and are defect centers of the second level.
- Algebraic maximality (Theorem 9.124.28). At $\tau = 2$, the first level is separable-algebraically maximal if and only if it has no defect center.
- The one-step Frobenius reduction (Proposition 9.124.30 to Corollary 9.124.40). Each separable immediate step of degree $p$ has a twisted Artin-Schreier generator. For a step with the representative $As^p + Bs + E$, there is an explicit partner, or (b) fails. This settles the representatives of degree $< p$ and the monomial representatives $As^n$ with $v_p(n) \le 1$, under the stated conditions on $E$.
- The shape $As^{p^2}$ (Propositions 9.124.41 and 9.124.42, Remark 9.124.43). We find a range with a partner, a range where (b) fails, and the exact gap between them.

None of this proves (MG)$_2$, M2, HR-NG2 or $\mathrm{Res}(p, 4)$. What stays open is listed at the end of the section.

No proof here uses SecondLevelExchange, the degree reduction of Remark 9.86.16, (LOC*), or any statement that Section 9.104 refutes.

### Setting

We keep the setting of Sections 9.113 and 9.118. So $k$ is algebraically closed of characteristic $p > 0$, $x = (x_1, \dots, x_m)$ is a value basis, $K_0 = k(x)$, and $\Gamma = \nu(K_0^\times)$ is free of rank $m$ on $\nu(x_1), \dots, \nu(x_m)$. The valuation $\nu$ has rank one and real values. $F = K_0(t_1, t_2)$ is a datum of T5-R for $x$ with $\tau(F) = 2$. The field $\tilde\Omega$ is an algebraic closure of $\hat F$, and $\mathbb M$ is its completion. All henselizations are taken in $\tilde\Omega$, and all closures in $\mathbb M$. We write $h(B)$ for the henselization of $B$ and $\hat A$ for the closure of a subfield $A \subseteq \mathbb M$. We put $N = F^h$. Section 9.113 writes $N_2$ for this field. By Theorem 9.113.16, part 1, $N = F^{ac} \cap \hat F$, so $N \subseteq \hat F$. We use the facts (H), (Fact A), (T) and (P) of Section 9.113.

Let $u \in N$ be transcendental over $K_0$. We put $B = K_0(u)$ and $H = h(B)$, and we call $H$ the *first level* of $u$. We write $A_N(u)$ for the relative algebraic closure of $B$ in $N$, and $A_F(u)$ for that of $B$ in $F$. Condition (b) for $u$ is condition (b) of Theorem 9.113.21: no $w \in N$ that is transcendental over $B$ has the algebraic type over $B$. An element $\eta$ is *good* over a field $B'$ if it is transcendental over $B'$, and dense over $B'$ or of transcendental type over $B'$ (Section 9.1, and (T) of Section 9.113). A *partner* of $u$ is an element $v' \in N$ with $N = h(K_0(u, v'))$. For $a \in K_0^\times$ we put $\mathrm{AS}_a(X) = X^p - aX$. This map is additive. For a subset $S \subseteq \mathbb M$ and $y \in \mathbb M$ we write $\nu(y - S) = \{\nu(y - c) : c \in S\}$ and $\operatorname{dist}(y, S) = \sup \nu(y - S)$.

We use three more facts.

- (I) Each field between $K_0$ and $\hat F$ has the value group $\Gamma$ and the residue field $k$, because $\hat F$ has those of $F$, and these are those of $K_0$. So each extension between such fields is immediate.
- (HF) For $T \in N$, $h(H(T)) = h(K_0(u, T))$. Indeed $K_0(u, T) \subseteq H(T)$, and $H \subseteq h(K_0(u, T))$ by (H), so each of the two henselizations contains the other.
- (PB) $N$ has the $p$-basis $(x, t_1, t_2)$, and $H$ has the $p$-basis $(x, u)$. So $[N : N^p] = p^{m+2}$ and $[H : H^p] = p^{m+1}$. This is (P) of Section 9.113 for $k(x, t_1, t_2)$ and $k(x, u)$, with Lemma 3.60.3, part 3, for the separable algebraic extensions $N/k(x, t_1, t_2)$ and $H/k(x, u)$.

Some $t_j$ with $j \in \{1, 2\}$ is transcendental over $B$, since otherwise $F$ would be algebraic over $B$, which has transcendence degree $m + 1 < m + 2$. We fix such a $j$, we let $i$ be the other index, and we put $L = h(H(t_j)) = h(K_0(u, t_j))$. The field $L(t_i)$ is finite over the henselian field $L$, so it is henselian, and it contains $F$. So $N = L(t_i)$, and $N/L$ is finite and immediate.

### Part A. Defect balls

**Definition 9.124.1 (defect centers and defect balls).** Let $L' \subseteq \mathbb M$ be a subfield. An element $a \in \mathbb M$ is a *defect center* of $L'$ if $a$ is algebraic over $L'$, the distance $\delta_{L'}(a) = \operatorname{dist}(a, L')$ is finite, and the supremum is not attained: $\nu(a - c) < \delta_{L'}(a)$ for each $c \in L'$. Its *defect ball* is $\mathrm{Ball}_{L'}(a) = \{y \in \mathbb M : \nu(y - a) \ge \delta_{L'}(a)\}$. We write $D(L')$ for the set of defect centers of $L'$.

Status: a definition of this project from the mg2e research notes, checked by the referee report on them.

This statement is not in Lean.

A defect ball does not meet $L'$, since $\nu(a - c) < \delta_{L'}(a)$ for $c \in L'$. It does not meet $\hat L'$, since the distance is finite.

**Lemma 9.124.2 (no attained distance in an immediate extension).** Let $L' \subseteq L''$ be subfields of $\mathbb M$ with $L''/L'$ immediate, and let $y \in L'' \setminus L'$. Then $\nu(y - L')$ has no largest element.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct. It is the standard argument.

This statement is not in Lean.

*Proof.* Let $c \in L'$. Then $y - c \ne 0$ lies in $L''$, so $\gamma = \nu(y - c) \in \nu(L''^\times) = \nu(L'^\times)$. Take $d \in L'$ with $\nu(d) = \gamma$. The element $(y - c)/d$ has the value $0$, and its residue lies in the residue field of $L''$, which is that of $L'$. So there is $e \in L'$ with $\nu((y - c)/d - e) > 0$. Then $\nu(y - (c + de)) > \gamma$, and $c + de \in L'$. $\square$

By (I), Lemma 9.124.2 applies to $\hat F/H$, $N/H$, $N/B$ and $N/L$.

**Lemma 9.124.3 (finite distances over a first level).** Let $w \in N$ be transcendental over $B$. Then $\operatorname{dist}(w, B) = \operatorname{dist}(w, H)$ is finite, and neither $\nu(w - B)$ nor $\nu(w - H)$ has a largest element. So $w$ is not dense over $B$. It is good over $B$ if and only if it has the transcendental type over $B$, and otherwise it has the algebraic type over $B$. The same holds over $H$.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, with its repair R5, which we apply: "good" is cited from Section 9.1 and (T) of Section 9.113.

This statement is not in Lean.

*Proof.* Lemma 9.24.15 gives $\operatorname{dist}(w, B) = \operatorname{dist}(w, H)$, and it says that the types over $B$ and over $H$ agree. Suppose that the distance is infinite. Then $w \in \hat B \subseteq \operatorname{cl}(u)$, and $\operatorname{cl}(u)$ is closed and algebraically closed (Definition 9.8.1, Lemma 9.8.2). The field $K_0(u, w)$ has transcendence degree $m + 2$ over $k$, as $N$ has, so $N$ is algebraic over $K_0(u, w) \subseteq \operatorname{cl}(u)$. So $F \subseteq N \subseteq \operatorname{cl}(u)$ and $\tau(F) \le 1$, a contradiction. Lemma 9.124.2 for $N/H$ shows that $\nu(w - H)$ has no largest element. The set $\nu(w - B)$ is a subset of $\nu(w - H)$ with the same supremum. If it had a largest element, this element would be $\operatorname{dist}(w, H)$, and it would be attained in $\nu(w - H)$. So $\nu(w - B)$ has no largest element. A finite distance excludes density. By Definition 3.58.2 the type over $B$ is then transcendental or algebraic, and by (T) of Section 9.113 the element is good if and only if the type is transcendental. $\square$

**Lemma 9.124.4 (ball transfer).** Let $L' \subseteq \mathbb M$ be a subfield, let $a, y \in \mathbb M$, and let $\lambda = \operatorname{dist}(a, L')$ be finite and not attained. If $\nu(y - a) \ge \lambda$, then $\nu(y - c) = \nu(a - c)$ for each $c \in L'$. So $\nu(y - L') = \nu(a - L')$, $\operatorname{dist}(y, L') = \lambda$ is not attained, and $\mathrm{Ball}_{L'}(y) = \mathrm{Ball}_{L'}(a)$ when $y$ is algebraic over $L'$. The statement is symmetric in $a$ and $y$.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* For $c \in L'$ we have $\nu(a - c) < \lambda \le \nu(y - a)$, so $\nu(y - c) = \nu(a - c)$. The two balls have the same radius $\lambda$, and each center lies in the ball of the other. $\square$

**Theorem 9.124.5 (the defect-ball criterion).** Let $u \in N$ be transcendental over $K_0$, with $B = K_0(u)$ and $H = h(B)$. The following are equivalent.

1. Condition (b) fails for $u$.
2. $N$ meets $\mathrm{Ball}_H(a)$ for some $a \in D(H)$.
3. $F$ meets $\mathrm{Ball}_H(a)$ for some $a \in D(H)$.
4. $\hat F$ meets $\mathrm{Ball}_H(a)$ for some $a \in D(H)$.
5. $N$ meets $\mathrm{Ball}_H(a)$ for some $a \in D(H)$ such that $H(a)/H$ is immediate.

Also, an element $w \in N$ that is transcendental over $B$ has the algebraic type over $B$ if and only if $w \in \mathrm{Ball}_H(a)$ for some $a \in D(H)$, and then $\operatorname{dist}(w, B) = \delta_H(a)$.

Finally let $a_0 \in D(H)$, and let $(c_i)$ be a pseudo Cauchy sequence in $H$ whose set of limits in $\mathbb M$ is $\mathrm{Ball}_H(a_0)$. Such sequences exist. A nonzero $g \in H[X]$ has $\nu(g(c_i))$ not eventually constant if and only if $g$ has a root in $\mathrm{Ball}_H(a_0)$. So the set of these $g$ does not depend on the sequence. Its least degree $d$ is the least degree $[H(b) : H]$ for $b \in \mathrm{Ball}_H(a_0)$ algebraic over $H$. Each such $g$ of degree $d$ is irreducible, and each root $a$ of it lies in $\mathrm{Ball}_H(a_0)$ and in $D(H)$, with $\mathrm{Ball}_H(a) = \mathrm{Ball}_H(a_0)$ and $H(a)/H$ immediate.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct, with its repair R5, which we apply: the last paragraph says that the set of polynomials does not depend on the sequence, and it gives the least degree. It uses Kaplansky's theorem [Kap42, Theorem 3] (Theorem 4.2.6).

This statement is not in Lean.

*Proof.* Step 1. Let $w \in N$ be transcendental over $B$ with the algebraic type over $B$. By Lemma 9.124.3, $\lambda = \operatorname{dist}(w, H)$ is finite and not attained, and the type of $w$ over $H$ is not transcendental. By Lemma 9.6.1, part 2, with $\Omega' = \mathbb M$ and $L = H$, there is $a \in \mathbb M$ algebraic over $H$ with $\nu(w - a) \ge \lambda$. By Lemma 9.124.4, $\operatorname{dist}(a, H) = \lambda$ is finite and not attained. So $a \in D(H)$ and $w \in \mathrm{Ball}_H(a)$. Also $\operatorname{dist}(w, B) = \lambda$ by Lemma 9.124.3.

Step 2. Let $w \in N$ be transcendental over $B$, with $w \in \mathrm{Ball}_H(a)$ and $a \in D(H)$. By Lemma 9.124.4, $\operatorname{dist}(w, H) = \delta_H(a)$, and $\nu(w - a) \ge \delta_H(a)$ with $a$ algebraic over $H$. By Lemma 9.6.1, part 1, the type of $w$ over $H$ is not transcendental. By Lemma 9.124.3, $w$ has the algebraic type over $B$. Steps 1 and 2 prove the claim after the list.

Step 3, the perturbation. Let $a \in D(H)$ with $\delta = \delta_H(a)$, and let $n \in F \cap \mathrm{Ball}_H(a)$. Since $\Gamma = \nu(K_0^\times)$ is a nontrivial group, there is $c \in K_0^\times$ with $\nu(c) + \nu(t_j) \ge \delta$. Put $n' = n + ct_j$. Then $\nu(n' - a) \ge \min(\nu(n - a), \nu(ct_j)) \ge \delta$, so $n' \in F \cap \mathrm{Ball}_H(a)$. If $n$ is algebraic over $B$, then $n'$ is transcendental over $B$. So $F \cap \mathrm{Ball}_H(a)$ contains an element that is transcendental over $B$.

1 implies 2 is Step 1. 2 implies 4 holds because $N \subseteq \hat F$. 4 implies 3: let $y \in \hat F$ with $\nu(y - a) \ge \delta$. Since $F$ is dense in $\hat F$, there is $n \in F$ with $\nu(n - y) \ge \delta$, and then $\nu(n - a) \ge \delta$. 3 implies 1: by Step 3 there is $w \in F \subseteq N$, transcendental over $B$, in $\mathrm{Ball}_H(a)$. By Step 2, $w$ has the algebraic type over $B$, so (b) fails. 5 implies 2 is clear.

The last paragraph. Let $a_0 \in D(H)$ with $\delta = \delta_H(a_0)$. Choose $c_i \in H$ with $\gamma_i = \nu(a_0 - c_i)$ strictly increasing to $\delta$. This is possible because the supremum is $\delta$ and is not attained. For $i < l$, $\nu(c_l - c_i) = \nu((c_l - a_0) - (c_i - a_0)) = \gamma_i$, so $(c_i)$ is a pseudo Cauchy sequence. If $\nu(y - a_0) \ge \delta$, then $\nu(y - c_i) = \gamma_i$ for each $i$. If $\nu(y - c_i) = \gamma_i$ for each large $i$, then $\nu(y - a_0) \ge \min(\nu(y - c_i), \gamma_i) = \gamma_i$ for each large $i$, so $\nu(y - a_0) \ge \delta$. So the set of limits is $\mathrm{Ball}_H(a_0)$, and such sequences exist.

Now let $(c_i)$ be any pseudo Cauchy sequence in $H$ whose set of limits is $\mathrm{Ball}_H(a_0)$, and put $\gamma_i = \nu(c_{i+1} - c_i)$. Then $\nu(a_0 - c_i) = \gamma_i$ for large $i$, and $\gamma_i < \delta$ since $c_i \in H$. Also $\sup_i \gamma_i = \delta$. Indeed, if $\gamma^* = \sup_i \gamma_i < \delta$, pick $z \in \mathbb M$ with $\gamma^* \le \nu(z) < \delta$. Then $a_0 + z$ is a limit, since $\nu(a_0 + z - c_i) = \min(\nu(z), \gamma_i) = \gamma_i$ for large $i$, and it lies outside the ball. Let $g = e\prod_r (X - r)$ in $\mathbb M[X]$, with multiplicities and $e \in H^\times$. For a root $r$ with $\nu(r - a_0) \ge \delta$ we get $\nu(c_i - r) = \gamma_i$ for large $i$. For a root with $\nu(r - a_0) < \delta$ we get $\gamma_i > \nu(r - a_0)$ for large $i$, and then $\nu(c_i - r) = \nu(a_0 - r)$. So $\nu(g(c_i))$ is a constant plus $J\gamma_i$ for large $i$, where $J$ is the number of roots in $\mathrm{Ball}_H(a_0)$. It is not eventually constant if and only if $J \ge 1$. This proves the first two claims of the paragraph. The minimal polynomial of each $b$ in the ball has the root $b$ in the ball, and a $g$ with a root $b$ in the ball has degree at least $[H(b) : H]$. This gives the value of $d$. If a $g$ of degree $d$ were reducible, one factor would have a root in the ball and a smaller degree. So $g$ is irreducible. Its degree is at least $2$, since the ball does not meet $H$.

The sequence $(c_i)$ has no limit in $H$, since the ball does not meet $H$. The minimal polynomial of $a_0$ shows that it is of algebraic type. By Kaplansky's theorem [Kap42, Theorem 3], for a root $\alpha$ of $g$ there is an extension of $\nu|_H$ to $H(\alpha)$ such that $H(\alpha)/H$ is immediate and $\alpha$ is a limit of $(c_i)$. Let $a \in \mathbb M$ be any root of $g$. Since $g$ is irreducible, there is an $H$-isomorphism $H(\alpha) \to H(a)$ with $\alpha \mapsto a$. The field $H$ is henselian, so $\nu|_H$ has a unique extension to $H(a)$ (Theorem 4.2.11, part 4). So the isomorphism carries Kaplansky's valuation to the restriction of $\nu$. Hence $H(a)/H$ is immediate and $a$ is a limit of $(c_i)$, that is, $a \in \mathrm{Ball}_H(a_0)$. By Lemma 9.124.4, $a \in D(H)$ and $\mathrm{Ball}_H(a) = \mathrm{Ball}_H(a_0)$.

2 implies 5: let $n \in N \cap \mathrm{Ball}_H(a_0)$ with $a_0 \in D(H)$. Take $g$ and $a$ as in the last paragraph. Then $H(a)/H$ is immediate, and $n \in \mathrm{Ball}_H(a_0) = \mathrm{Ball}_H(a)$. $\square$

**Remark 9.124.6 (the name, and the form of Kaplansky's theorem).** Let $a$ be a center as in part 5. The extension $H(a)/H$ is a proper immediate algebraic extension of a henselian field, so its defect is its degree, which is greater than $1$. So each defect ball has a defect extension at a center, which explains the name. Kaplansky's Theorem 3 of [Kap42] holds for each valued field. It puts no condition on the characteristic, on the residue field, or on the value group. The hypothesis A of [Kap42] (a $p$-closed residue field and a $p$-divisible value group) enters only his Theorem 5, on the uniqueness of maximal immediate extensions, and Section 9.23 says the same for (K6). We use only Theorem 3. So Theorem 9.124.5 holds for each $p$, including $p = 2$ with $\Gamma = \mathbb Z + \mathbb Z\sqrt2$, where the hypothesis A fails. Kaplansky gives some extension of the valuation to $H(\alpha)$, not the one induced from $\mathbb M$. Since $H$ is henselian, the two agree after an $H$-embedding, and the proof uses this transfer.

**Corollary 9.124.7 ((b) lives in the completion).** Let $F'$ be a second datum of T5-R for $x$ with $\tau(F') = 2$ and $\hat F' = \hat F$, and let $u \in N \cap F'^h$ be transcendental over $K_0$. Then (b) holds for $u$ relative to $N$ if and only if it holds relative to $F'^h$.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Apply part 4 of Theorem 9.124.5 to $F$ and to $F'$. The defect balls of $H$ and the field $\hat F$ are the same for both. $\square$

This adds to Corollary 9.113.22, part 1, which says that (b) depends only on $H$, the fact that it depends on the datum only through its completion.

**Corollary 9.124.8 (one test element in $F$).** Condition (b) fails for $u$ if and only if some $w \in F$ that is transcendental over $B$ has the algebraic type over $B$.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* The direction "if" holds since $F \subseteq N$. Conversely, use part 3 of Theorem 9.124.5, then Step 3 inside $F$, then Step 2 of its proof. $\square$

**Corollary 9.124.9 (no defect center gives (b)).** $D(H)$ is empty if and only if each $a$ algebraic over $H$ with $H(a)/H$ immediate lies in $\hat H$. If $D(H)$ is empty, then (b) holds for $u$. In particular (b) holds if $H$ is algebraically maximal.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct. The last claim is the remark after Theorem 9.113.21, which uses Lemma 9.59.3. Here it follows from the weaker hypothesis $D(H) = \emptyset$.

This statement is not in Lean.

*Proof.* Let $a_0 \in D(H)$. The last paragraph of Theorem 9.124.5 uses only $a_0$, and it gives $a \in D(H)$ with $H(a)/H$ immediate. Since $\delta_H(a)$ is finite, $a \notin \hat H$. Conversely, let $a$ be algebraic over $H$ with $H(a)/H$ immediate and $a \notin \hat H$. Then $\operatorname{dist}(a, H)$ is finite, and by Lemma 9.124.2 it is not attained. So $a \in D(H)$. If $D(H)$ is empty, part 4 of Theorem 9.124.5 fails, so (b) holds. $\square$

**Corollary 9.124.10 ((b) and the algebraic elements).** If (b) holds for $u$, then each element of $\hat F$ that is algebraic over $H$ lies in $\hat H$. These elements form $A_N(u)$. So $A_N(u) \subseteq \hat H$, and $A_N(u)/H$ is purely inseparable.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct. Corollary 9.124.19 sharpens it to $A_N(u) = H$.

This statement is not in Lean.

*Proof.* Let $y \in \hat F$ be algebraic over $H$ with $y \notin \hat H$. Then $\operatorname{dist}(y, H)$ is finite, and it is not attained by Lemma 9.124.2 for $\hat F/H$. So $y \in D(H)$ and $y \in \hat F \cap \mathrm{Ball}_H(y)$. By part 4 of Theorem 9.124.5, (b) fails. Next, $H \subseteq N \subseteq F^{ac}$, so the elements of $\hat F$ algebraic over $H$ lie in $\hat F \cap F^{ac} = N$ (Theorem 9.113.16, part 1). So they form $A_N(u)$. Finally an element of $\hat H$ that is separable algebraic over $H$ lies in $H$ by (Fact A) of Section 9.113. $\square$

**Corollary 9.124.11 (the inseparable test).** Let $h_0 \in H$, let $\rho = \operatorname{dist}(h_0, H^p) = \sup_{c \in H}\nu(h_0 - c^p)$, and assume that $\rho$ is finite and not attained. Then $\eta = h_0^{1/p}$ lies in $D(H)$, with $\delta_H(\eta) = \rho/p$. An element $y \in \mathbb M$ lies in $\mathrm{Ball}_H(\eta)$ if and only if $\nu(y^p - h_0) \ge \rho$. So (b) fails for $u$ as soon as some $y \in \hat F$ satisfies $\nu(y^p - h_0) \ge \rho$.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* For $c \in H$, $(\eta - c)^p = h_0 - c^p$, so $\nu(\eta - c) = \nu(h_0 - c^p)/p$. So $\delta_H(\eta) = \rho/p$, and it is not attained. Also $\nu(y - \eta) \ge \rho/p$ if and only if $\nu(y^p - h_0) \ge \rho$. Apply part 4 of Theorem 9.124.5. $\square$

**Corollary 9.124.12 (Artin-Schreier centers).** Let $\eta \in D(H)$ with $\eta^p \in H$, and let $\hat F$ meet $\mathrm{Ball}_H(\eta)$. Then $\hat F$ also meets the defect ball of some $\theta \in D(H)$ such that $H(\theta)/H$ is an immediate Artin-Schreier extension of degree $p$.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Put $D = \delta_H(\eta)$. Since $\Gamma$ is unbounded below, there is $t \in K_0^\times$ with $(p - 1)\nu(t) \le \nu(\eta) - pD$. Theorem 9.44.2 is stated for each henselian subfield $L \subseteq \mathbb M$. We apply it with $L = H$. Parts 1, 3 and 4 give $\theta$ with $\nu(\theta - d) = \nu(t\eta - d)$ for each $d \in H$, $\operatorname{dist}(\theta, H) = \nu(t) + D$ finite and not attained, $H(\theta)/H$ immediate Artin-Schreier of degree $p$, and $\nu(\theta - t\eta) = \nu(\theta_1) \ge \nu(t) + D$. So $\theta \in D(H)$, and $\mathrm{Ball}_H(\theta) = \mathrm{Ball}_H(t\eta)$ by Lemma 9.124.4. If $y \in \hat F \cap \mathrm{Ball}_H(\eta)$, then $ty \in \hat F$ and $\nu(ty - t\eta) \ge \nu(t) + D$. So $ty \in \mathrm{Ball}_H(\theta)$. $\square$

**Corollary 9.124.13 (membership in $X_x$ by elements of $F$).** Let $F$ lie in cell 4. Call $(s_1, s_2) \in F^2$ a *class II pair* if $F \subseteq h(K_0(s_1, s_2))$ and $K_0(s_1, s_2) \ne F$ (Remark 9.113.29). Then $F \in X_x$ if and only if M($F$) holds and, for each class II pair $(s_1, s_2)$, $F$ meets a defect ball of $h(K_0(s_1))$.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct, with its repair R1, which we apply: the test is a test by elements of $F$, not a finite test. It ranges over all class II pairs and all defect centers.

This statement is not in Lean.

*Proof.* By Definition 9.118.3, part 4, $F \in X_x$ if and only if M($F$) holds and $N$ has no HGP$_x$. By Remark 9.113.29, $N$ has an HGP if and only if some class I or class II pair is an HGP, and in cell 4 no class I pair is one. For a class II pair, $h(K_0(s_1, s_2))$ is a henselian subfield of $N$ that contains $F$, so it is $N$. By Theorem 9.113.21, part 3, the pair is an HGP if and only if (b) holds for $s_1$. By part 3 of Theorem 9.124.5, this holds if and only if $F$ meets no defect ball of $h(K_0(s_1))$. $\square$

So membership in $X_x$ depends only on the first entries of the class II pairs. The second entry does not enter the test.

### Part B. The split of $X_x$

**Definition 9.124.14 (the two parts of $X_x$).** Let $F \in X_x$. Then $F \in X^{\rm b}$ if some $u \in N$ that is transcendental over $K_0$ satisfies (b). Otherwise $F \in X^{\rm nb}$. Write (NB) for the statement that $X^{\rm nb}$ is empty, and (PQ$_{\rm b}$) for the statement: for each datum $F$ of T5-R for $x$ in cell 4 with $\tau = 2$ and M, each $u \in N$ that satisfies (b) has a partner.

Status: a definition of this project from the mg2e research notes, checked by the referee report on them.

This statement is not in Lean.

By Theorem 9.124.5, $F \in X^{\rm nb}$ if and only if, for each $u \in N$ transcendental over $K_0$, $F$ meets a defect ball of $h(K_0(u))$. In cell 4 the element $u = t_1$ always fails (b), since $t_2$ has the algebraic type over $E = K_0(t_1)$ (Section 9.1). So the content of $X^{\rm nb}$ lies in the other first entries.

**Theorem 9.124.15 (the split).** $X_x$ is the disjoint union of $X^{\rm nb}$ and $X^{\rm b}$. Let $F \in X^{\rm b}$, let $u \in N$ satisfy (b), and take $j$, $i$ and $L$ as in the Setting. Then:

1. $u$ has no partner.
2. $K' = K_0(u, t_j) = k(x, u, t_j)$ is a datum of T5-R for $x$ with $\tau(K') = 2$. The pair $(u, t_j)$ is a good pair that generates $K'$, so $K'$ lies in cell 2. The field $L = h(K')$ has the HGP$_x$ $(u, t_j)$, so $K' \in \mathcal Y$.
3. $N = L(t_i)$, and $N/L$ is a finite immediate extension of degree at least $2$.
4. Each element of $N$ that is transcendental over $H$ has the transcendental type over $H$. Also $A_N(u) \subseteq \hat H$, and $A_N(u)/H$ is purely inseparable.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* The union is disjoint by definition. (1) If $v'$ were a partner, Theorem 9.113.21, part 3, would make $(u, v')$ an HGP, against $F \in X_x$.

(2) The field $K'$ lies between $K_0$ and $N$, so it has the value group $\Gamma$ and the residue field $k$ by (I), and $x, u, t_j$ are algebraically independent over $k$. So $(x, u, t_j)$ are data of Target T5 for $K'$ (Definition 9.1.1). The field $F$ is algebraic over $K'$, since both have transcendence degree $m + 2$. Lemma 9.24.16 gives $\tau(K') = 2$ and finite distances, so $(x, u, t_j)$ are data of T5-R (Definition 9.1.4). The element $t_j \in N$ is transcendental over $B$. By (b) it does not have the algebraic type over $B$, so by Lemma 9.124.3 it has the transcendental type and is good over $B$. With $\lambda_1 = \operatorname{dist}(u, K_0) < \infty$, this is cell 2. By Lemma 9.24.15, $t_j$ is good over $h(B)$, so $(u, t_j)$ is an HGP$_x$ of $h(K') = L$. By Lemma 9.118.1, $K'$ has full $p$-degree, so $K' \in \mathcal Y$ (Definition 9.118.3, part 3).

(3) The Setting gives $N = L(t_i)$, finite and immediate over $L$. The field $L$ has an HGP$_x$ and $N$ has none, so $N \ne L$.

(4) The first claim is (b) with Lemma 9.124.3, over $B$ and over $H$. The second is Corollary 9.124.10. $\square$

**Proposition 9.124.16 (a partner is a dense field).** Let $v' \in N$. The following are equivalent: (i) $N = h(K_0(u, v'))$; (ii) $K_0(u, v')$ is dense in $\hat F$; (iii) $H(v')$ is dense in $\hat F$. So $u$ has a partner if and only if $\hat F$ is the closure of $H(v')$ for some $v' \in N$. If (b) holds, each such $v'$ makes $(u, v')$ an HGP.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* (i) if and only if (ii) is Theorem 9.113.21, part 3, in its dense form at $\tau = 2$. (ii) implies (iii) because $K_0(u, v') \subseteq H(v')$. (iii) implies (ii): $H \subseteq \hat B$, since the henselization of a field of rank one lies in its closure (Theorem 4.2.11, part 3). So the closure of $K_0(u, v')$ is a closed field that contains $H$ and $v'$. It contains $H(v')$, and so it contains $\hat F$. The last claim is Theorem 9.113.21, part 3. $\square$

So the question left by $X^{\rm b}$ is a topological primitive element question. The field $\hat F$ is the closure of $L(t_i) = H(t_j, t_i)$. Is it the closure of $H(v')$ for a single $v' \in N$? By (b), each candidate $v'$ that is transcendental over $H$ has the transcendental type over $H$. This is the setting of Kuhlmann's henselian rationality theorem (Theorem 2.6.6, [ER2, Theorems 1.2 and 1.3]), but that theorem needs a tame or separably tame base, and such a base has a $p$-divisible value group. The value group $\Gamma$ of $H$ is free of rank $m$, so it is not $p$-divisible, and $H$ is neither tame nor separably tame. So Theorem 2.6.6 does not apply. Lemma 9.113.11 does not help here either: it concerns the first levels of presentations of $N$, and a first entry of a field of $X^{\rm b}$ that satisfies (b) is the first entry of no presentation. Whether $H$ is separable-algebraically maximal for such a $u$ is open. Theorem 9.124.28 shows that this is the question whether $D(H)$ is empty.

**Corollary 9.124.17 (the two halves of (MG)$_2$).** (MG)$_2$ holds for the value basis $x$ if and only if $X^{\rm nb}$ and $X^{\rm b}$ are both empty. (NB) together with (PQ$_{\rm b}$) implies (MG)$_2$ for $x$.

Status: a result of this project from the mg2e research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* By Theorem 9.113.9, parts 1 and 2, and Definition 9.118.3, part 4, (MG)$_2$ holds for $x$ if and only if $X_x$ is empty. Theorem 9.124.15 gives the first claim. If (PQ$_{\rm b}$) holds and $F \in X^{\rm b}$, then part 1 of Theorem 9.124.15 fails. So $X^{\rm b}$ is empty. $\square$

(PQ$_{\rm b}$) is not known to follow from (MG)$_2$. A field with an HGP $(u_0, v_0)$ may contain a second $u$ that satisfies (b) and has no partner. So the second claim is only a sufficient condition.

### Part C. The $p$-degree of the first level

**Theorem 9.124.18 (the $p$-degree of the first and second levels).** Let $u \in N$ be transcendental over $K_0$, let $s \in N$ be transcendental over $H$, and put $L' = h(H(s)) = h(K_0(u, s))$.

1. $[\hat L' : \hat L'^p] = p^{m+2}$. The extension $\hat L'/L'$ is separable, and $L'$ is relatively algebraically closed in $\hat L'$.
2. $[\hat H : \hat H^p] = p^{m+1}$. The extension $\hat H/H$ is separable, and $H$ is relatively algebraically closed in $\hat H$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct. Part 2 is in the handbook: Corollary 9.59.5, part 1, with Lemma 9.59.1, relative to Corollary 9.24.8 and Lemma 9.24.16. We give that proof first, and then a second proof that uses Theorems 9.93.7, 9.85.3 and 9.113.15 and Lemma 9.113.14 in place of Corollary 9.24.8.

This statement is not in Lean.

*Proof.* (1) The field $L'$ is algebraic over $K_0(u, s)$, and $x, u, s$ are algebraically independent over $k$. So $N$ is algebraic over $L'$, and $L'(t_1, t_2)$ is a finite extension of $L'$. It is henselian and contains $F$, so $N = L'(t_1, t_2)$. The field $\hat L'(t_1, t_2)$ is finite over the complete field $\hat L'$, so it is complete and closed (Lemma 9.85.1). It contains $F$ and lies in $\hat F$, so it equals $\hat F$. So $\hat F/\hat L'$ is finite. By Theorem 9.93.7, (a) implies (b), $[\hat F : \hat F^p] = p^{m+2}$. By Lemma 6.2.1, $[\hat L' : \hat L'^p] = p^{m+2}$. By (P) of Section 9.113 and Lemma 3.60.3, part 3, $L'$ has the $p$-basis $(x, u, s)$, so $[L' : L'^p] = p^{m+2}$. Lemma 9.113.14 applies to the complete field $\hat L'$ and its dense subfield $L'$. The $p$-degrees are equal, so $\hat L'/L'$ is separable. Theorem 9.113.15 applies to the same pair, since $L'$ is henselian. So $L'$ is relatively algebraically closed in $\hat L'$.

(2) The proof from Section 9.59. By Theorem 9.59.4, part 2, $\operatorname{dist}(u, K_0) < \infty$. Corollary 9.59.5, part 1, with $s_1 = u$ and $N' = E_u = H$, says that $(x, u)$ is a $p$-basis of $\hat H$ and of $H$. So $[\hat H : \hat H^p] = p^{m+1}$, and $\hat H/H$ is separable by Lemma 3.60.3, part 4. Let $a \in \hat H$ be algebraic over $H$. Some power $a^{p^e}$ is separable over $H$, and it lies in $\hat H$, so it lies in $H$ by (Fact A). Lemma 9.59.1 with $L = H$, the $p$-basis $(x, u)$ and the field $\hat H$ gives $\hat H \cap H^{1/p^e} = H$. So $a \in H$.

(2) The second proof. Lemma 9.113.14, for the complete field $\hat H$ and its dense subfield $H$, gives $[\hat H : \hat H^p] \le [H : H^p] = p^{m+1}$. For the lower bound, apply Theorem 9.85.3 with $L'$ in the place of its field $F$, with $K = H$, $r = 1$ and $y_1 = s$. Its hypotheses hold: $k \subseteq H \subseteq \hat L'$, $[\hat H : \hat H^p]$ is finite by the upper bound, $s \in \hat L'$, and $L'$ lies in the closure of $H(s)$ by Theorem 4.2.11, part 3. So $p^{m+2} = [\hat L' : \hat L'^p] \le [\hat H : \hat H^p]\cdot p$ by part 1, and $[\hat H : \hat H^p] \ge p^{m+1}$. Equality holds in Lemma 9.113.14, so $\hat H/H$ is separable. Theorem 9.113.15 shows that $H$ is relatively algebraically closed in $\hat H$. $\square$

The main case of part 1 is $L = h(H(t_j))$.

**Corollary 9.124.19 ((b) forces $A_N(u) = H$).** If (b) holds for $u$, then $A_N(u) = H$. So no element of $N \setminus H$ is algebraic over $H$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* By Corollary 9.124.10, $A_N(u) \subseteq \hat H$. Each element of $A_N(u)$ is algebraic over $H$, and $H$ is relatively algebraically closed in $\hat H$ by Theorem 9.124.18, part 2. $\square$

So (b) alone gives the equality $h(B) = A_N(u)$ of Theorem 9.113.21, part 1, with no partner. Under (b), the step $N/L$ is not obtained by adjoining to $L$ an element algebraic over $H$.

**Corollary 9.124.20 ($p$-th powers in the first level).** $H \cap \hat H^p = H^p$, and the closure of $H^p$ is $\hat H^p$, so $H \cap \widehat{H^p} = H^p$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct. The first equality is in the handbook: it is Lemma 9.59.1 with $e = 1$, applied as in the first proof of Theorem 9.124.18, part 2. The proof below is a second proof.

This statement is not in Lean.

*Proof.* Let $h_0 \in H$ with $h_0 = y^p$ and $y \in \hat H$. Then $y$ is algebraic over $H$, so $y \in H$ by Theorem 9.124.18, part 2. The Frobenius map is a field isomorphism of $\mathbb M$ onto $\mathbb M$ that multiplies values by $p$, so it is a homeomorphism, and it maps $\hat H$ onto the closure of $H^p$. $\square$

**Corollary 9.124.21 ((b) fails when $F$ is rational over $A_F(u)$).** Let $F$ lie in cell 4. Let $u \in F$ be transcendental over $K_0$, with $F = A_F(u)(v')$ for some $v' \in F$. Then (b) fails for $u$. So $F$ meets $\mathrm{Ball}_H(a)$ for some $a \in D(H)$ (Theorem 9.124.5).

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct, with its repair 1, which we apply: the last sentence says that $F$ meets a defect ball. The element $u$ itself lies in $H$, and no defect ball meets $H$.

This statement is not in Lean.

*Proof.* Suppose that (b) holds. By Corollary 9.124.19, $A_F(u) = F \cap A_N(u) \subseteq H$. So $F = A_F(u)(v') \subseteq H(v') \subseteq N$. Hence the closure of $H(v')$ contains $\hat F$, so it equals $\hat F$. By Proposition 9.124.16, $v'$ is a partner of $u$, and $(u, v')$ is an HGP. Corollary 9.113.27 says that $u$ is the first entry of no HGP. This is a contradiction. $\square$

So Corollary 9.113.27 ("not a first entry") becomes "(b) fails" at $\tau = 2$. Each such $u$ is a witness of the kind of $X^{\rm nb}$, not of $X^{\rm b}$.

**Lemma 9.124.22 (the degree of a second level).** Let $v' \in N$ be transcendental over $H$, and put $L'' = h(K_0(u, v'))$. Then $[\hat F : \hat L''] = [N : L'']$. So $v'$ is a partner of $u$ if and only if the closure of $H(v')$ is $\hat F$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct. It refines Proposition 9.124.16 by the equality of degrees.

This statement is not in Lean.

*Proof.* By (HF), $L'' = h(H(v'))$. By Theorem 9.124.18, part 1, with $s = v'$, the extension $\hat L''/L''$ is separable and $L''$ is relatively algebraically closed in $\hat L''$. So $\hat L''/L''$ is regular. A regular extension is linearly disjoint from each algebraic extension of the base [Lan02, Chapter VIII, Theorem 4.12]. By the proof of Theorem 9.124.18, part 1, $N = L''(t_1, t_2)$ and $\hat F = \hat L''(t_1, t_2)$. Linear disjointness gives $[\hat L''(t_1, t_2) : \hat L''] = [L''(t_1, t_2) : L'']$. Finally $\hat L''$ is the closure of $H(v')$, since $H(v') \subseteq L''$ lies in the closure of $H(v')$ (Theorem 4.2.11, part 3). So $v'$ is a partner if and only if $N = L''$, if and only if $\hat F = \hat L''$. $\square$

The same argument gives $[\hat F : \hat L] = [N : L]$. So $\hat L \ne \hat F$ whenever $L \ne N$.

### Part D. Partners

**Lemma 9.124.23 (a partner gives a $p$-basis).** If $v'$ is a partner of $u$, then $(x, u, v')$ is a $p$-basis of $N$. In particular $v' \notin N^p(x, u)$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct, with its repair 2, which we apply: the second sentence is a consequence, not an equivalent form.

This statement is not in Lean.

*Proof.* $N = h(k(x, u, v'))$, and $x, u, v'$ are algebraically independent over $k$, since $N$ has transcendence degree $m + 2$. Apply (P) of Section 9.113 and Lemma 3.60.3, part 3. $\square$

**Proposition 9.124.24 (two cases of a first entry).** Exactly one of the following holds.

- Case I: $u \notin N^p(x)$. Then $(x, u, t_v)$ is a $p$-basis of $N$ for some $v \in \{1, 2\}$. This $t_v$ is transcendental over $B$, and $N/h(H(t_v))$ is separable. So we may take $j = v$ in the Setting, and then $N/L$ is a finite separable immediate extension.
- Case II: $u \in N^p(x)$. Then $u$ has no partner.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Case II: if $v'$ were a partner, Lemma 9.124.23 would make $(x, u)$ $p$-independent in $N$, and then $u \notin N^p(x)$ by Lemma 3.60.3, part 0.

Case I. By (PB), $[N : N^p(x)] = p^2$, and $N = N^p(x)(t_1, t_2)$. Since $u \notin N^p(x)$ and $u^p \in N^p$, $[N^p(x, u) : N^p(x)] = p$, so $[N : N^p(x, u)] = p$. Not both $t_1$ and $t_2$ lie in $N^p(x, u)$, so $N = N^p(x, u, t_v)$ for some $v$. A family of $m + 2$ elements that generates $N$ over $N^p$ in a field of $p$-degree $p^{m+2}$ is a $p$-basis.

Suppose that $t_v$ were algebraic over $B$. Then $H(t_v)$ is finite over $H$, so $[H(t_v) : H(t_v)^p] = p^{m+1}$ by Lemma 3.60.3, part 1. But $x, u, t_v$ lie in $H(t_v)$, and they are $p$-independent there, because $H(t_v)^p \subseteq N^p$ and they are $p$-independent in $N$. This makes $m + 2$ $p$-independent elements in a field of $p$-degree $p^{m+1}$, which is impossible.

Put $L_v = h(H(t_v))$ and $y = (x, u, t_v) \subseteq L_v$. Then $N = N^p(y)$. Applying the Frobenius map, $N^p = N^{p^2}(y^p)$, so $N = N^{p^2}(y)$, and by induction $N = N^{p^e}(y)$ for each $e \ge 1$. Let $L_s$ be the separable closure of $L_v$ in the finite extension $N$. Then $N/L_s$ is purely inseparable and finite, so $N^{p^e} \subseteq L_s$ for some $e$. Hence $N = N^{p^e}(y) \subseteq L_s(y) = L_s$, and $N/L_v$ is separable. $\square$

Whether (b) can hold at some $u$ of Case II is open. For example $u = t_1^p$ fails (b) by Corollary 9.124.19, since $t_1 \in A_N(u) \setminus H$ (Exercise 4).

**Lemma 9.124.25 (the gain estimate).** Let $v' \in \mathbb M$ have the transcendental type over $H$: the distance $\delta = \operatorname{dist}(v', H)$ is finite and not attained, and $\nu(v' - r) < \delta$ for each $r \in \mathbb M$ algebraic over $H$ (Lemma 9.6.1). Let $w \in \mathbb M$ with $\nu(w - v') = \delta + \epsilon$ and $\epsilon > 0$. Then $w$ is transcendental over $H$, the $H$-isomorphism $\sigma \colon H(v') \to H(w)$ with $\sigma(v') = w$ keeps $\nu$, and $\nu(\sigma(b) - b) > \nu(b) + \epsilon$ for each $b \in H(v')^\times$. The map $\sigma$ extends to a valued field embedding of the closure of $H(v')$ into the closure of $H(w)$, with $\nu(\sigma(b) - b) \ge \nu(b) + \epsilon$ for each nonzero $b$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Let $P \in H[X]$ be nonzero, and write $P = c\prod_r (X - r)$ in $\mathbb M[X]$. For each root, $\nu(v' - r) < \delta$, and $(w - r)/(v' - r) = 1 + (w - v')/(v' - r)$, where the second term has the value $\delta + \epsilon - \nu(v' - r) > \epsilon$. So $\nu(P(w)/P(v') - 1) > \epsilon$. In particular $P(w) \ne 0$, so $w$ is transcendental over $H$, and $\nu(P(w)) = \nu(P(v'))$. For $b = P(v')/Q(v')$, the quotient $\sigma(b)/b$ is the quotient of two such $1$-units, so $\nu(\sigma(b)/b - 1) > \epsilon$, and $\nu(\sigma(b) - b) > \nu(b) + \epsilon$. The map $\sigma$ keeps distances, so it extends by continuity to the closures as a field embedding that keeps $\nu$. If $b_n \to b \ne 0$, then $\nu(b_n) = \nu(b)$ for large $n$, so the estimate passes to the limit with $\ge$. $\square$

**Lemma 9.124.26 (the contraction lemma).** Let $C \subseteq \mathbb M$ be a complete subfield, and let $\sigma \colon C \to C$ be a field embedding with $\nu(\sigma(b)) = \nu(b)$ and $\nu(\sigma(b) - b) \ge \nu(b) + \epsilon$ for each $b \in C^\times$, for a fixed $\epsilon > 0$. Then $\sigma$ is surjective.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Let $c \in C^\times$. Put $b_0 = c$, and recursively $e_n = c - \sigma(b_n)$ and $b_{n+1} = b_n + e_n$. Then $e_{n+1} = c - \sigma(b_n) - \sigma(e_n) = e_n - \sigma(e_n)$, so $\nu(e_{n+1}) \ge \nu(e_n) + \epsilon$ when $e_n \ne 0$. Also $\nu(e_0) \ge \nu(c) + \epsilon$. So $e_n \to 0$, and $(b_n)$ is a Cauchy sequence with a limit $b \in C$. The map $\sigma$ is continuous, so $\sigma(b) = \lim \sigma(b_n) = \lim (c - e_n) = c$. $\square$

**Proposition 9.124.27 (partners under (b)).** Assume that (b) holds for $u$. Let $v' \in N$ be transcendental over $H$, and put $\delta = \operatorname{dist}(v', H)$.

1. $\delta$ is finite and not attained, and $v'$ has the transcendental type over $H$.
2. (Locality) Let $w \in \hat F$ with $\nu(w - v') > \delta$. Then the closure of $H(w)$ is $\hat F$ if and only if the closure of $H(v')$ is $\hat F$. If $w \in N$, then $w$ is a partner if and only if $v'$ is one.
3. If $u$ has a partner, then it has one in $F$.
4. Let $v'$ be a partner, and let $N \ne L$. Then $v' \in N \setminus L$ and $\operatorname{dist}(v', L) = \delta$. So $v' \in D(L)$ and $\delta_L(v') = \operatorname{dist}(v', H)$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct, with its repair 10, which we apply: in part 4 the number $\operatorname{dist}(v', H)$ is the distance of a transcendental element, not the radius of a defect center of $H$.

This statement is not in Lean.

*Proof.* (1) This is Lemma 9.124.3 with (b).

(2) Put $\epsilon = \nu(w - v') - \delta > 0$. Let the closure of $H(v')$ be $\hat F$. Lemma 9.124.25 gives a valued embedding of $\hat F$ into the closure of $H(w)$, which lies in $\hat F$, with the gain $\epsilon$. By Lemma 9.124.26 it maps $\hat F$ onto $\hat F$, so the closure of $H(w)$ is $\hat F$. Conversely, for $c \in H$ and for $c$ algebraic over $H$ we have $\nu(v' - c) < \delta < \nu(w - v')$, so $\nu(w - c) = \nu(v' - c)$. So $\operatorname{dist}(w, H) = \delta$, and $w$ has the transcendental type over $H$ by Lemma 9.6.1, part 2. The argument is symmetric in $v'$ and $w$. For $w \in N$, use Lemma 9.124.22.

(3) The field $F$ is dense in $\hat F$, so some $w \in F$ has $\nu(w - v') > \delta$. Apply part 2.

(4) By Lemma 9.124.22, $\hat L \ne \hat F$. If $v' \in L$, the closure of $H(v')$ would lie in $\hat L$. So $v' \notin L$. Next $\operatorname{dist}(v', L) \ge \delta$, since $H \subseteq L$. If some $s \in L$ had $\nu(v' - s) > \delta$, then by part 2 the closure of $H(s)$ would be $\hat F$, but it lies in $\hat L$. So $\operatorname{dist}(v', L) = \delta$. The extension $N/L$ is immediate and $v' \notin L$, so the distance is not attained (Lemma 9.124.2), and $v'$ is algebraic over $L$. $\square$

So a partner lies in $N \setminus L$, as far from $L$ as from $H$. No element of $L$ is a partner, and neither is any element of a ball of radius greater than $\operatorname{dist}(s, H)$ around some $s \in L$ that is transcendental over $H$.

### Part E. Algebraic maximality of the first level

**Theorem 9.124.28 (the first level at $\tau = 2$).** Let $u \in N$ be transcendental over $K_0$. The following are equivalent.

1. $H$ is separable-algebraically maximal: it has no proper finite separable immediate extension.
2. $H$ is algebraically maximal.
3. $D(H)$ is empty.

If they hold, then (b) holds for $u$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct. The equivalence of 1 and 2 is in the handbook: it is Corollary 9.59.5, part 2, with $s_1 = u$, relative to Corollary 9.24.8 and Lemma 9.24.16. The new content is condition 3. Our proof of 1 implies 2 passes through 3 and is a second proof.

This statement is not in Lean.

*Proof.* 2 implies 1 is clear.

3 implies 2. Let $H'/H$ be a proper finite immediate extension. Since $H$ is henselian, $H'$ embeds over $H$ into $\tilde\Omega$, and the valuation of $H'$ is the restriction of $\nu$. Take $a \in H' \setminus H$. Then $H(a)/H$ is immediate. By Corollary 9.124.9, $D(H) = \emptyset$ gives $a \in \hat H$. By Theorem 9.124.18, part 2, $a \in H$, a contradiction.

1 implies 3. Let $D(H) \ne \emptyset$. By Corollary 9.124.9 there is $a$ algebraic over $H$ with $H(a)/H$ immediate and $a \notin \hat H$. The separable closure of $H$ in $H(a)$ is immediate over $H$, so it is $H$ by condition 1. So $H(a)/H$ is purely inseparable. Let $e \ge 1$ be least with $a^{p^e} \in H$, and put $a'' = a^{p^{e-1}}$. Then $a''^p \in H$, $a'' \notin H$, and $H(a'')/H$ is immediate. If $a''$ were in $\hat H$, Theorem 9.124.18, part 2, would put it in $H$. So $\operatorname{dist}(a'', H)$ is finite, and it is not attained by Lemma 9.124.2. So $a'' \in D(H)$. Apply Theorem 9.44.2 with $L = H$, $\eta = a''$ and $D = \delta_H(a'')$, with $t \in K_0^\times$ such that $(p - 1)\nu(t) \le \nu(a'') - pD$. Part 4 gives an immediate Artin-Schreier extension $H(\theta)/H$ of degree $p$. It is separable and proper, against condition 1.

The last claim is Corollary 9.124.9. $\square$

So the question whether $H$ is separable-algebraically maximal for a first entry of a field of $X^{\rm b}$ is the question whether $D(H)$ is empty. This is open. Theorem 9.124.28 does not settle it in either direction. If $D(H)$ is empty, then $H$ is algebraically maximal, but $u$ still has no partner, and Proposition 9.48.8 needs $u$ to be the first entry of a pair of generators. Remark 9.59.7 already says that at a finite distance, hence at $\tau = 2$, part (b) of Proposition 9.48.8 follows from part (a) with no input from Lemma 2.6.11. We do not restate it.

**Remark 9.124.29 (the defect of $H^{1/p}/H$).** The extension $H^{1/p}/H$ has the defect $p$. Indeed $H^{1/p} = H(x^{1/p}, u^{1/p})$ has degree $p^{m+1}$ over $H$ by (PB). Its value group is $\frac1p\Gamma$, of index $p^m$ over $\Gamma$. Its residue field is $k$, which is perfect. Since $H$ is henselian, the defect is $p^{m+1}/p^m = p$ (Volume 3, Theorem 3.1.4). In particular $H$ has no $p$-basis $(y_1, \dots, y_{m+1})$ whose $p^{m+1}$ monomials $y^\alpha$, with $0 \le \alpha_l < p$, have values in distinct classes modulo $p\Gamma$, since $\Gamma/p\Gamma$ has only $p^m$ classes. Over $K_0^h$, by contrast, the $p$-basis $x$ has this property (Lemma 4.2.18). The defect of $H^{1/p}/H$ does not give an immediate purely inseparable extension of $H$ of degree $p$, and we do not claim that $H$ always has a defect center $a$ with $a^p \in H$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

### Part F. Degree-$p$ steps and the one-step Frobenius reduction

In this part $u \in N$ is transcendental over $K_0$. Let $s \in N$ be transcendental over $H$, put $L' = h(H(s))$ and $\delta_s = \operatorname{dist}(s, H)$, and let $N'$ be a henselian field with $L' \subseteq N' \subseteq N$. By Lemma 9.124.3, $\delta_s$ is finite and not attained, and $\nu(s) < \delta_s$ since $0 \in H$. By (I), $N'/L'$ is immediate.

**Proposition 9.124.30 (twisted Artin-Schreier generators).** Let $N'/L'$ be separable of degree $p$. Then $N' = L'(\psi)$ for some $\psi \in N'$ with $\psi^p - a\psi = b$, where $a \in K_0^\times$ and $b \in L'$. If $N'/L'$ is Galois, we can take $a = 1$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct. It uses ramification theory [EP, Chapter 5], and Kummer and Artin-Schreier theory [Lan02, Chapter VI, Section 6].

This statement is not in Lean.

*Proof.* Let $N''$ be a Galois closure of $N'/L'$, let $G = \mathrm{Gal}(N''/L')$, and let $G_1 = \mathrm{Gal}(N''/N')$, of index $p$. The group $G$ acts faithfully and transitively on the $p$ cosets of $G_1$, so it is a transitive subgroup of $S_p$.

Step 1, the wild part. Let $L'^r$ be the ramification field of $L'$ in a separable closure. The group $V = \mathrm{Gal}(L'^{sep}/L'^r)$ is a normal pro-$p$ subgroup, and each finite subextension of $L'^r/L'$ is tame, hence without defect [EP, Chapter 5]. The extension $N'/L'$ is immediate of degree $p$, so its defect is $p$, and $N' \not\subseteq L'^r$. So the image $P$ of $V$ in $G$ is a nontrivial normal $p$-subgroup. A nontrivial normal subgroup of a transitive group of prime degree $p$ is transitive, since its orbits are blocks of equal size. So $p$ divides $|P|$. A $p$-subgroup of $S_p$ has order at most $p$. So $|P| = p$, and $P = \langle \tau \rangle$ acts regularly. Hence $G$ lies in the normalizer of $P$ in $S_p$, which is the affine group $\mathrm{AGL}(1, p)$. Also $G_1 \cap P = 1$ and $G = PG_1$, so $G_1 \cong G/P$ is cyclic of an order $r$ that divides $p - 1$. Let $g$ generate $G_1$.

Step 2, the tame part. Let $L''$ be the fixed field of $P$ in $N''$. It is cyclic of degree $r$ over $L'$, and $\mu_r \subseteq \mathbb F_p^\times \subseteq L'$. By Kummer theory, $L'' = L'(\xi)$ with $\xi^r = c \in L'$. Since $L'/K_0$ is immediate, write $c = c_0w$ with $c_0 \in K_0^\times$ and $w$ a unit. Since $k$ is algebraically closed, the residue of $w$ is the residue of $v^r$ for some $v \in k^\times$. Then $w/v^r$ is a $1$-unit, so it is an $r$-th power $z^r$ in the henselian field $L'$, because $p$ does not divide $r$. Replacing $\xi$ by $\xi/(vz)$, we may take $c = c_0 \in K_0^\times$.

Step 3, the averaging. The extension $N''/L''$ is cyclic of degree $p$ with group $P$, so by Artin-Schreier theory $N'' = L''(\theta)$ with $\tau(\theta) = \theta + 1$. Write $g(\xi) = \zeta\xi$, where $\zeta \in \mathbb F_p^\times$ is a primitive $r$-th root of unity. Since $P$ is normal, $g^{-1}\tau g = \tau^{s'}$ with $s' \in \mathbb F_p^\times$. From $g^r = 1$ we get $s'^r = 1$, so $s'^{-1} = \zeta^{n_0}$ for some integer $n_0 \ge 0$. Put $\kappa = r\xi^{n_0}$, which is nonzero and lies in $L''$, and put $\Psi = \sum_{l=0}^{r-1}g^l(\xi^{n_0}\theta)$. Then $g(\Psi) = \Psi$, so $\Psi \in N'$. Since $g^{-l}\tau g^l = \tau^{s'^l}$, we get $\tau(g^l(\xi^{n_0}\theta)) = g^l(\xi^{n_0}(\theta + s'^l)) = g^l(\xi^{n_0}\theta) + \zeta^{ln_0}s'^l\xi^{n_0}$. Since $\zeta^{n_0}s' = 1$, summing over $l$ gives $\tau(\Psi) = \Psi + \kappa$. So $\Psi \notin L'$, and $N' = L'(\Psi)$ because $[N' : L'] = p$ is prime. The conjugates of $\Psi$ under $P$ are $\Psi + l\kappa$ with $l \in \mathbb F_p$. So $\Psi$ is a root of $\prod_{l \in \mathbb F_p}(X - \Psi - l\kappa) = (X - \Psi)^p - \kappa^{p-1}(X - \Psi)$. So $\Psi^p - a\Psi = b$ with $a = \kappa^{p-1}$ and $b = \Psi^p - a\Psi$. Here $a = r^{p-1}\xi^{n_0(p-1)} = \xi^{n_0(p-1)} = c^{n_0(p-1)/r}$, since $r^{p-1} = 1$ in $\mathbb F_p$. So $a \in K_0^\times$. The element $b$ is fixed by $\tau$, since $(\Psi + \kappa)^p - a(\Psi + \kappa) = b + \kappa^p - \kappa^{p-1}\kappa$. It is fixed by $g$, which fixes $\Psi$ and $a$, since $g(a) = \zeta^{n_0(p-1)}a = a$. So $b \in L'$. Put $\psi = \Psi$. If $N'/L'$ is Galois, then $r = 1$, $\xi = 1$ and $a = 1$. $\square$

The proof also shows that $L''/L'$ is tame and that $N''/L''$ is an Artin-Schreier extension of degree $p$.

**Lemma 9.124.31 (the defect regime).** Let $\psi \in N' \setminus L'$ with $\mathrm{AS}_a(\psi) \in L'$, where $a \in K_0^\times$. Then for each $c \in L'$, $(p - 1)\nu(\psi - c) < \nu(a)$ and $\nu(\mathrm{AS}_a(\psi - c)) = p\nu(\psi - c)$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Let $\lambda \in \mathbb M$ with $\lambda^{p-1} = a$. The roots of $X^p - aX - \mathrm{AS}_a(\psi)$ are $\psi + l\lambda$ with $l \in \mathbb F_p$. They are distinct, so $\psi$ is separable over $L'$, and its conjugates other than $\psi$ lie at the distance $\nu(\lambda) = \nu(a)/(p - 1)$ from $\psi$. If some $c \in L'$ had $\nu(\psi - c) > \nu(\lambda)$, Krasner's lemma (Theorem 4.2.9) over the henselian field $L'$ would give $\psi \in L'$. So $\operatorname{dist}(\psi, L') \le \nu(a)/(p - 1)$. The extension $N'/L'$ is immediate and $\psi \notin L'$, so the distance is not attained (Lemma 9.124.2). This gives the strict inequality for each $c$. Then $\nu(a(\psi - c)) > p\nu(\psi - c)$, which gives the second claim. $\square$

**Lemma 9.124.32 (polynomial representatives under (b)).** Assume that (b) holds for $u$, and let $N' = L'(\psi)$ with $\mathrm{AS}_a(\psi) = b \in L'$ and $a \in K_0^\times$. Then there are $c \in L'$ and $f \in H[X]$ with $\mathrm{AS}_a(\psi - c) = f(s)$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct. The threshold in Step 1 is written for this section (see the Status at the end).

This statement is not in Lean.

*Proof.* Step 1: elements of large value lie in $\mathrm{AS}_a(L')$. Let $d \in L'$ with $\nu(d) > p\nu(a)/(p - 1)$. Let $\lambda^{p-1} = a$ as before. If $\rho_0$ is one root of $X^p - aX - d$, the roots are $\rho_0 + l\lambda$ with $l \in \mathbb F_p$. The product of the roots is $\pm d$, so the sum of their values is $\nu(d)$. If each root had a value at most $\nu(\lambda)$, this sum would be at most $p\nu(a)/(p - 1) < \nu(d)$. So some root $\rho$ has $\nu(\rho) > \nu(\lambda)$, and then each other root $\rho + l\lambda$ has the value $\nu(\lambda)$. So $\rho$ is the only root with a value greater than $\nu(\lambda)$. The conjugates of $\rho$ over the henselian field $L'$ are roots of the same polynomial with the same value (Theorem 4.2.11, part 4). So $\rho$ is its only conjugate, and since the polynomial is separable, $\rho \in L'$. So $d = \mathrm{AS}_a(\rho) \in \mathrm{AS}_a(L')$.

Step 2: polynomials in $s$ are dense in $L'$. By (b) and Proposition 9.124.27, part 1, $s$ has the transcendental type over $H$. Let $Q \in H[X]$ be nonzero. By Lemma 9.6.1, part 1, each root $r$ of $Q$ has $\nu(s - r) < \delta_s$, so there is $c_s \in H$ with $\nu(s - c_s) > \nu(s - r)$ for each root $r$. Then $Q(c_s) \ne 0$, and $Q(s)/Q(c_s) = \prod_r(1 + (s - c_s)/(c_s - r))$ with each term $(s - c_s)/(c_s - r)$ of positive value. So $Z = Q(s)/Q(c_s) - 1 \in H[s]$ has $\nu(Z) > 0$. The series $Q(c_s)^{-1}\sum_{n \ge 0}(-Z)^n$ converges to $1/Q(s)$, and its partial sums lie in $H[s]$. So $H[s]$ is dense in $H(s)$, and $H(s)$ is dense in $L'$ by Theorem 4.2.11, part 3. So $H[s]$ is dense in $L'$.

Step 3. Choose $f \in H[X]$ with $\nu(b - f(s)) > p\nu(a)/(p - 1)$. By Step 1, $b - f(s) = \mathrm{AS}_a(c)$ for some $c \in L'$. Then $\mathrm{AS}_a(\psi - c) = f(s)$. $\square$

With Proposition 9.124.30, Lemma 9.124.32 applies to each separable step $N'/L'$ of degree $p$. In Case I of Proposition 9.124.24 the step $N/L$ is separable.

**Lemma 9.124.33 (the swap lemma over a henselian base).** Let $f \in H[X]$ with $f'(s) \ne 0$, put $\sigma = f(s)$, and assume that each root $r \ne s$ of $f(X) - \sigma$ has $\nu(s - r) < \delta_s$. Then $s \in h(H(\sigma))$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Put $K = h(H(\sigma))$. The element $s$ is a simple root of $f(X) - \sigma \in K[X]$. So $s$ is separable over $K$, and its conjugates over $K$ other than $s$ are among the roots $r \ne s$. Choose $c \in H \subseteq K$ with $\nu(s - c) > \max_r \nu(s - r)$. This is possible since each $\nu(s - r)$ is less than $\delta_s = \sup \nu(s - H)$. Krasner's lemma (Theorem 4.2.9) over the henselian field $K$ gives $s \in K$. $\square$

**Lemma 9.124.34 (the swap in degree less than $p$).** Let $f \in H[X]$ with $1 \le \deg f < p$, and put $\sigma = f(s)$. Then $h(H(\sigma)) = L'$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct. It uses the theorem of Ostrowski (Volume 3, Theorem 3.1.4).

This statement is not in Lean.

*Proof.* The field $K = h(H(\sigma))$ lies in $L'$. The field $K(s)$ is finite over $K$, so it is henselian, and it contains $H(s)$, so it contains $L'$. So $L' = K(s)$, and $[L' : K] \le \deg f < p$, since $s$ is a root of $f(X) - \sigma \in K[X]$. The extension $L'/K$ is a finite immediate extension of a henselian field, so its degree is a power of $p$ by the theorem of Ostrowski. So $[L' : K] = 1$. $\square$

**Corollary 9.124.35 (two kinds of representatives give a generator).** Let $N' = L'(\psi)$ with $\mathrm{AS}_a(\psi) \in L'$ and $a \in K_0^\times$. Let $c \in L'$ and $T = \psi - c$, and let $\mathrm{AS}_a(T) = f(s)$ with $f \in H[X]$ of one of these kinds: (i) $1 \le \deg f < p$; (ii) $f = AX^n + E$ with $A \in H^\times$, $E \in H$ and $p \nmid n$. Then $N' = h(H(T))$. If $N' = N$, then $T$ is a partner of $u$. Neither part uses (b).

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* The element $\sigma = \mathrm{AS}_a(T)$ lies in $H(T)$, since $a \in K_0$. In case (i), Lemma 9.124.34 gives $L' = h(H(\sigma)) \subseteq h(H(T))$. In case (ii), $s^n = (\sigma - E)/A \in H(T)$. The roots of $X^n - s^n$ are $\zeta s$ with $\zeta^n = 1$. For $\zeta \ne 1$, $1 - \zeta$ is a unit because $p \nmid n$, so $\nu(s - \zeta s) = \nu(s) < \delta_s$. The derivative $ns^{n-1}$ is nonzero. Lemma 9.124.33 gives $s \in h(H(s^n)) \subseteq h(H(T))$. In both cases $L' \subseteq h(H(T))$. Since $c \in L'$, $\psi = T + c \in h(H(T))$, so $N' = L'(\psi) \subseteq h(H(T)) \subseteq N'$. If $N' = N$, then $N = h(K_0(u, T))$ by (HF). $\square$

**Theorem 9.124.36 (the one-step Frobenius reduction).** Let $N' = L'(\psi) \subseteq N$ with $\psi \notin L'$ and $\psi^p - a\psi = As^p + Bs + E$, where $a \in K_0^\times$, $A, B \in H$, and $E = \mathrm{AS}_a(e)$ with $e \in H$. Put $A' = A + (B/a)^p$, $\rho = \operatorname{dist}(A', H^p) = \sup_{c \in H}\nu(A' - c^p)$ and $R = \nu(a) + \nu(A')/p - (p - 1)\delta_s$.

1. $\delta_s$ is finite and $\nu(s) < \delta_s$. Also $A' \ne 0$ and $\nu(A') \in p\Gamma$.
2. If $\rho > R$, including $\rho = \infty$, there is $\beta \in H^\times$ such that $T = \psi - e + (B/a - \beta)s$ satisfies $N' = h(H(T))$. If $N' = N$, then $T$ is a partner of $u$. This part does not use (b).
3. If $\rho \le R$, then $\rho$ is finite and not attained, and $A'^{1/p} \in D(H)$. The element $y = (\psi - e + (B/a)s)/s$ of $N'$ lies in $\mathrm{Ball}_H(A'^{1/p})$, so (b) fails for $u$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct, including the threshold $\rho$ against $R$.

This statement is not in Lean.

*Proof.* Put $\psi_1 = \psi - e + (B/a)s$, which lies in $N' \setminus L'$. Since $\mathrm{AS}_a$ is additive, $\mathrm{AS}_a(\psi_1) = As^p + Bs + E - \mathrm{AS}_a(e) + (B/a)^ps^p - Bs = A's^p$.

(1) The first claim was shown before Proposition 9.124.30. By Lemma 9.124.31 with $c = 0$, $\nu(A') + p\nu(s) = p\nu(\psi_1)$. If $A' = 0$, then $\psi_1 = 0$ or $\psi_1^{p-1} = a$. The first is excluded since $\psi_1 \notin L'$, and the second contradicts $(p - 1)\nu(\psi_1) < \nu(a)$. So $A' \ne 0$, and $\nu(A') = p(\nu(\psi_1) - \nu(s)) \in p\Gamma$.

(2) For $\beta \in H^\times$ put $T_\beta = \psi_1 - \beta s$. Then $\sigma_\beta = \mathrm{AS}_a(T_\beta) = Q_\beta(s)$ with $Q_\beta(X) = (A' - \beta^p)X^p + a\beta X$. This is an additive polynomial over $H$ with $Q_\beta' = a\beta \ne 0$, and the roots of $Q_\beta(X) - \sigma_\beta$ are $s + Y$ with $Q_\beta(Y) = 0$.

Case $\rho = \infty$. Then $A'$ lies in $H$ and in the closure of $H^p$, so $A' = \beta_0^p$ with $\beta_0 \in H$ by Corollary 9.124.20, and $\beta_0 \ne 0$ by part 1. Then $\sigma_{\beta_0} = a\beta_0s$, so $s \in H(T_{\beta_0})$.

Case $R < \rho < \infty$. Let $S = \{\beta \in H : \nu(\beta) = \nu(A')/p\}$. It is not empty, since $\nu(A')/p \in \Gamma$. For $c \in H \setminus S$, $\nu(A' - c^p) \le \nu(A')$. For $\beta \in S$, $\nu(A' - \beta^p) \ge \nu(A')$. So $\rho = \sup_{\beta \in S}\nu(A' - \beta^p)$. Choose $\beta \in S$ with $\nu(A' - \beta^p) > R$. Then $A' \ne \beta^p$, since $\rho$ is finite. The nonzero roots $Y$ of $Q_\beta$ satisfy $Y^{p-1} = -a\beta/(A' - \beta^p)$, so $(p - 1)\nu(Y) = \nu(a) + \nu(A')/p - \nu(A' - \beta^p) < \nu(a) + \nu(A')/p - R = (p - 1)\delta_s$. So each root $r \ne s$ of $Q_\beta(X) - \sigma_\beta$ has $\nu(s - r) < \delta_s$. Lemma 9.124.33 gives $s \in h(H(\sigma_\beta)) \subseteq h(H(T_\beta))$.

In both cases put $T = T_\beta$. Then $L' = h(H(s)) \subseteq h(H(T))$. Since $\psi = T + e - (B/a - \beta)s$, we get $N' = L'(\psi) \subseteq h(H(T)) \subseteq N'$. If $N' = N$, then $N = h(K_0(u, T))$ by (HF), so $T$ is a partner.

(3) The number $R$ is finite, and $\rho \ge \nu(A')$ (take $c = 0$), so $\rho$ is finite. Put $y = \psi_1/s$. Then $y^p - A' = (\psi_1^p - A's^p)/s^p = a\psi_1/s^p$. With $p\nu(\psi_1) = \nu(A') + p\nu(s)$, we get $\nu(y^p - A') = \nu(a) + \nu(A')/p - (p - 1)\nu(s) > R \ge \rho$, since $\nu(s) < \delta_s$. Suppose that $\rho$ were attained, $\rho = \nu(A' - \beta_0^p)$ with $\beta_0 \in H$. Then $y^p - \beta_0^p = (y^p - A') + (A' - \beta_0^p)$ has the value $\rho$, so $\rho = p\nu(y - \beta_0) \in p\Gamma$, since $y \in N$. Take $d \in K_0^\times$ with $p\nu(d) = \rho$. Then $(A' - \beta_0^p)/d^p$ is a unit of $H$, and its residue is the $p$-th power of the residue of some $e' \in k$, since $k$ is perfect. Then $\nu(A' - (\beta_0 + de')^p) = \nu(A' - \beta_0^p - (de')^p) > \rho$, against the choice of $\beta_0$. So $\rho$ is finite and not attained. By Corollary 9.124.11, $A'^{1/p} \in D(H)$ with $\delta_H(A'^{1/p}) = \rho/p$, and $y \in N' \subseteq N$ satisfies $\nu(y^p - A') \ge \rho$, so $y \in \mathrm{Ball}_H(A'^{1/p})$. By Theorem 9.124.5, part 2, (b) fails. $\square$

So a coefficient $A'$ in $H^p$ is reduced exactly, as in the Frobenius reduction of Section 4.3. A coefficient close to $H^p$ is reduced approximately, and it still gives a generator. A coefficient far from $H^p$ puts an element of $N'$ into a defect ball.

**Corollary 9.124.37 (no such step in $X^{\rm b}$).** Let $F \in X_x$, and let $u \in N$ satisfy (b). Then there are no $s$, $a$, $\psi$, $A$, $B$, $E$ as in Theorem 9.124.36 with $N' = N$. In particular, no step $N = L(\psi)$ has such a representative in $s = t_j$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct.

This statement is not in Lean.

*Proof.* Part 3 of Theorem 9.124.36 contradicts (b). Part 2 gives a partner $T$, and with (b), Theorem 9.113.21, part 3, makes $(u, T)$ an HGP, against $F \in X_x$. $\square$

**Example 9.124.38 (the first entries with $\mathrm{AS}(t_2) = ut_1^p$).** Let $F \in X_x$, and let $u \in F$ be transcendental over $K_0$ with $t_2^p - t_2 = ut_1^p$. Assume that $t_1$ is transcendental over $B$ and that $t_2 \notin h(H(t_1))$. Then (b) fails for $u$. So such a $u$ never shows that $F$ lies in $X^{\rm b}$. Whether some other $u$ does is not decided by this.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct, with its repair 9, which we apply: the sample family below already fails (b) by Corollary 9.124.19.

This statement is not in Lean.

*Proof.* Take $j = 1$ and $s = t_1$, so $L = h(H(t_1))$ and $N = L(t_2)$ by the Setting, with $t_2 \notin L$. Then $\psi = t_2$ satisfies $\psi^p - \psi = ut_1^p$, which is the form of Theorem 9.124.36 with $a = 1$, $A = u$, $B = 0$ and $E = 0 = \mathrm{AS}(0)$. If (b) held, Corollary 9.124.37 would give a contradiction. $\square$

A sample identity: if $u = w^p$ with $w \in F$ and $t_2 = wt_1 + \theta''$ with $\theta''^p - \theta'' = wt_1$, then $t_2^p - t_2 = w^pt_1^p - wt_1 + wt_1 = ut_1^p$. But this $u$ already fails (b) by Corollary 9.124.19: $w \in A_N(u)$, and $w \notin H$, since $u$ is part of the $p$-basis $(x, u)$ of $H$. So the sample illustrates the identity and gives no new exclusion.

**Corollary 9.124.39 (monomial representatives).** In the setting of Corollary 9.124.35, let $\mathrm{AS}_a(\psi - c) = As^n + E$ with $A \in H^\times$ and $v_p(n) \le 1$, where $E \in H$ if $p \nmid n$ and $E \in \mathrm{AS}_a(H)$ if $p \mid n$. Then $N' = h(H(T'))$ for an explicit $T' \in N'$, or (b) fails for $u$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct. The condition $E \in \mathrm{AS}_a(H)$ for $p \mid n$ is needed.

This statement is not in Lean.

*Proof.* If $p \nmid n$, apply Corollary 9.124.35, case (ii). Let $n = pn''$ with $p \nmid n''$, and put $s'' = s^{n''}$. Then $s''$ is transcendental over $H$. The swap of Corollary 9.124.35, case (ii), for $X^{n''}$ gives $s \in h(H(s''))$, so $h(H(s'')) = L'$. Apply Theorem 9.124.36 to $\psi - c$, with $s''$ in the place of $s$, with $A$, $B = 0$ and the given $E$. $\square$

**Corollary 9.124.40 (towers).** Let $L = L_0 \subsetneq L_1 \subsetneq \dots \subsetneq L_n = N$ be henselian fields. Assume that for each $l < n$ and each $s \in L_l$ with $h(H(s)) = L_l$, the step $L_{l+1}/L_l$ has a generator $\psi_l$ with a representative in $s$ of the form in Theorem 9.124.36. Then $u$ has a partner, or (b) fails for $u$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct. The hypothesis is used only for the elements $s_l$ that the proof constructs.

This statement is not in Lean.

*Proof.* Start with $s_0 = t_j$. At the step $l$, Theorem 9.124.36 with $L' = L_l$ and $N' = L_{l+1}$ shows that (b) fails, or it gives $T_l$ with $h(H(T_l)) = L_{l+1}$. In the second case $T_l$ is transcendental over $H$, since $L_{l+1}$ has transcendence degree $m + 2$ over $k$, and we put $s_{l+1} = T_l$. After $n$ steps, $h(H(s_n)) = N$, so $s_n$ is a partner by (HF). $\square$

The hypothesis of Corollary 9.124.40 is strong. A step of degree $p^e$ with $e \ge 2$ over $L$ need not split into steps of degree $p$ over $L$. The tower of Proposition 9.124.30 exists over the tame field $L''$, not over $L$, and the descent of a partner from $L''$ to $L$ is open.

### Part G. The shape $As^{p^2}$

Theorem 9.124.36 and Corollary 9.124.39 settle the monomial representatives $As^n$ with $v_p(n) \le 1$, under their conditions on $E$. The smallest monomial shape that they do not settle is the following.

(C) $s \in N$ is transcendental over $H$, $L' = h(H(s))$, $\psi \in N \setminus L'$ with $N = L'(\psi)$, and $\psi^p - a\psi = As^{p^2}$ with $a \in K_0^\times$ and $A \in H^\times$.

Put $\Theta = \nu(a)/(p(p - 1)) - \nu(A)/p^2$. By Lemma 9.124.31 with $c = 0$, $p\nu(\psi) = \nu(A) + p^2\nu(s)$ and $(p - 1)\nu(\psi) < \nu(a)$. These give $\nu(s) < \Theta$.

**Proposition 9.124.41 (the shape $As^{p^2}$: the range with a partner).** In (C), let $\gamma \in H^\times$ satisfy $M_\gamma < \delta_s$, where $M_\gamma = \max(\nu(a)/(p - 1) - \nu(\gamma),\ (\nu(a) + \nu(\gamma) - \nu(A))/(p^2 - 1))$. Then $T = \psi + \gamma s$ satisfies $N = h(H(T))$, so $T$ is a partner of $u$. If $\Gamma$ is dense in $\mathbb R$, for instance if $m \ge 2$, such a $\gamma$ exists as soon as $\Theta < \delta_s$.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct. The direct bound on the roots in the proof is written for this section. It does not use (b).

This statement is not in Lean.

*Proof.* $\mathrm{AS}_a(T) = As^{p^2} + \gamma^ps^p - a\gamma s = g(s)$ with $g(X) = AX^{p^2} + \gamma^pX^p - a\gamma X$. This polynomial is additive, and $g' = -a\gamma \ne 0$. The roots of $g(X) - g(s)$ are $s + Y$ with $g(Y) = 0$. A nonzero root $Y$ satisfies $AY^{p^2-1} + \gamma^pY^{p-1} = a\gamma$. Suppose that $\nu(Y) > M_\gamma$. Then $\nu(\gamma^pY^{p-1}) > p\nu(\gamma) + \nu(a) - (p - 1)\nu(\gamma) = \nu(a\gamma)$, and $\nu(AY^{p^2-1}) > \nu(A) + \nu(a) + \nu(\gamma) - \nu(A) = \nu(a\gamma)$. So the left side has a value greater than $\nu(a\gamma)$, a contradiction. So $\nu(Y) \le M_\gamma < \delta_s$, and each root $r \ne s$ of $g(X) - g(s)$ has $\nu(s - r) < \delta_s$. Lemma 9.124.33 gives $s \in h(H(g(s))) \subseteq h(H(T))$. Then $N = L'(\psi) \subseteq h(H(T))$, and $T$ is a partner by (HF).

The first term of $M_\gamma$ decreases in $\nu(\gamma)$ and the second increases. They are equal at $\nu(\gamma) = (p\nu(a) + \nu(A))/p^2$, and there the common value is $\nu(a)/(p - 1) - \nu(a)/p - \nu(A)/p^2 = \Theta$. So $\Theta$ is the least value of $M_\gamma$ as a function of $\nu(\gamma) \in \mathbb R$, and this function is continuous. If $\Gamma$ is dense, a value $\nu(\gamma) \in \Gamma$ near this point gives $M_\gamma < \delta_s$. A subgroup of $\mathbb R$ that is not cyclic is dense, and $\Gamma$ is free of rank $m$ in $\mathbb R$. $\square$

**Proposition 9.124.42 (the shape $As^{p^2}$: no partner of a simple form, and the range where (b) fails).** In (C):

1. $\psi + h_1$ is never a partner for $h_1 \in N^p(x, u)$. In particular $\psi - \beta s^p$ is never a partner, for each $\beta \in H$.
2. Put $y = \psi/s^p$, $V' = \nu(a) + \nu(A)/p - p(p - 1)\nu(s)$ and $\rho_A = \operatorname{dist}(A, H^p)$. Then $\nu(y^p - A) = V' > \nu(A)$. If $\rho_A \le V'$, and $\rho_A$ is finite and not attained, then (b) fails for $u$. If $\rho_A < V'$, then $\rho_A$ is not attained.

Status: a result of this project from the mg2f research notes, checked by the referee report on them, which found the proof correct. The last sentence of part 2 is the improvement that the report gives, with the argument of Theorem 9.124.36, part 3.

This statement is not in Lean.

*Proof.* (1) $H = H^p(x, u)$ by (PB), so $A$ and $a$ lie in $N^p(x, u)$. Hence $\psi = (\psi^p - As^{p^2})/a \in N^p(x, u)$, and so is $\psi + h_1$. Apply Lemma 9.124.23. Also $\beta s^p \in N^p(x, u)$ for $\beta \in H$.

(2) $y^p - A = (\psi^p - As^{p^2})/s^{p^2} = a\psi/s^{p^2}$, whose value is $\nu(a) + \nu(\psi) - p^2\nu(s) = \nu(a) + \nu(A)/p - p(p - 1)\nu(s) = V'$. The inequality $V' > \nu(A)$ is equivalent to $\nu(s) < \Theta$. Corollary 9.124.11 and Theorem 9.124.5 give the first conclusion. Let $\rho_A < V'$, and suppose that $\rho_A = \nu(A - \beta_0^p)$ with $\beta_0 \in H$. Then $y^p - \beta_0^p = (y^p - A) + (A - \beta_0^p)$ has the value $\rho_A$, so $\rho_A = p\nu(y - \beta_0) \in p\Gamma$. As in the proof of Theorem 9.124.36, part 3, the perfect residue field $k$ gives $\beta_1 \in H$ with $\nu(A - \beta_1^p) > \rho_A$, a contradiction. $\square$

**Remark 9.124.43 (the gap for the shape $As^{p^2}$).** The case $\rho_A = \infty$ is settled. Then $A = \beta^p$ with $\beta \in H^\times$ (Corollary 9.124.20), and $\mathrm{AS}_a(\psi - \beta s^p) = a\beta s^p$ is a monomial representative with $n = p$ and $E = 0 \in \mathrm{AS}_a(H)$. So Corollary 9.124.39 applies: $N = h(H(T'))$ for an explicit $T'$, or (b) fails. By Proposition 9.124.42, part 2, an attained $\rho_A$ satisfies $\rho_A \ge V'$. So the remaining range, which we call the gap, is this: no $\gamma$ as in Proposition 9.124.41 exists (for instance $\Theta \ge \delta_s$, or $\Gamma$ is discrete and no value works), and $V' < \rho_A < \infty$ or $\rho_A = V'$ is attained. In this range choose $\beta \in H$ with $\nu(A - \beta^p) > V'$. Then $\mathrm{AS}_a(\psi - \beta s^p) = (A - \beta^p)s^{p^2} + a\beta s^p$ is a representative with two terms, and neither Theorem 9.124.36 nor Proposition 9.124.41 applies to it directly. This is the smallest explicit configuration in which a field of $X^{\rm b}$ could sit. No field that realizes (C) inside a datum of T5-R in cell 4 with $\tau = 2$ and M, with $u$ satisfying (b), has been constructed.

Status: a remark of this project from the mg2f research notes, with its repair 7 from the referee report on them, which we apply: the case $\rho_A = \infty$ is excluded from the gap, and attainment forces $\rho_A \ge V'$.

**Remark 9.124.44 (what is known about a first entry with (b)).** Let $F$ lie in cell 4 with $\tau = 2$. The list below says which $u$ fail (b), and what (b) gives.

- $u = t_1$ fails (b) (after Definition 9.124.14).
- Each $u \in F$ with $F = A_F(u)(v')$ fails (b) (Corollary 9.124.21). So a $u \in F$ with (b) has $F$ not rational over $A_F(u)$. By the remark after Corollary 9.113.27, this means that $F/A_F(u)$ is not separable, or has a positive genus, or has genus $0$ and no rational point.
- Each $u$ with $A_N(u) \ne H$ fails (b) (Corollary 9.124.19). For example $u = w^p$ with $w \in N$ transcendental over $K_0$ fails (b).
- If $H$ is separable-algebraically maximal, equivalently $D(H) = \emptyset$ (Theorem 9.124.28), then (b) holds.
- Let $u$ satisfy (b) and lie in Case I. Then each step $N'/L'$ of degree $p$ over a level $L' = h(H(s))$ has a polynomial representative $f(s)$ with $f \in H[X]$ (Lemma 9.124.32). If $f$ has degree $< p$ (Corollary 9.124.35), or $f = AX^n + E$ with $v_p(n) \le 1$ and $E \in \mathrm{AS}_a(H)$ when $p \mid n$ (Corollary 9.124.39), or $f = AX^p + BX + E$ with $E \in \mathrm{AS}_a(H)$ (Theorem 9.124.36), then $N' = h(H(T))$ for an explicit $T$, which is a partner when $N' = N$, or (b) fails. Towers need Corollary 9.124.40 and its hypothesis.

So a field of $X^{\rm nb}$ needs a defect ball over each first level, and a field of $X^{\rm b}$ needs a $u$ with (b) and a step whose representatives all lie outside the shapes above. Neither has been found.

Status: a remark of this project from the mg2f research notes, with its repair 5 from the referee report on them, which we apply: the condition $E \in \mathrm{AS}_a(H)$ where $p$ divides the degree, and "$N' = h(H(T))$, a partner when $N' = N$" in place of "a partner".

### What stays open

M2 (Definition 9.113.1, part 2) is not proved. HR-NG2 is not proved. Target T5 is not proved, and the open problem of this volume, $\mathrm{Res}(p, 4)$ (Definition 2.2.1, Conjecture 2.2.2), is not proved. These items stay open.

1. (MG)$_2$ for a fixed value basis $x$, that is $X_x = \emptyset$. By Corollary 9.124.17 it is equivalent to $X^{\rm nb} = \emptyset$ and $X^{\rm b} = \emptyset$.
2. (NB): that no datum of T5-R for $x$ in cell 4 with $\tau = 2$ and M has the property that $F$ meets a defect ball of $h(K_0(u))$ for each $u \in N$ transcendental over $K_0$. Remark 9.124.44 lists the $u$ that are excluded as witnesses for (b).
3. (PQ$_{\rm b}$) in general. It is proved here for each step of degree $p$ whose representative has degree $< p$, is a monomial $As^n$ with $v_p(n) \le 1$ (with $E \in \mathrm{AS}_a(H)$ when $p \mid n$), or has the form $As^p + Bs + E$ with $E \in \mathrm{AS}_a(H)$. These cases stay open:
   - (a) representatives of degree $\ge p$ outside these shapes, the smallest being $As^{p^2}$ in the gap of Remark 9.124.43;
   - (b) representatives $As^p + Bs + E$ with $E \in H \setminus \mathrm{AS}_a(H)$. For these, neither part 2 nor part 3 of Theorem 9.124.36 is proved here. The proof of part 2 uses part 1, and part 1 uses $E \in \mathrm{AS}_a(H)$. The referee report on the mg2f notes sketches an argument for part 2 when $\Gamma$ is dense. We do not include it, and we do not claim part 2 in this case;
   - (c) steps of degree $p^e$ with $e \ge 2$ that do not split over $L$, that is, the descent of a partner from the tame field $L''$ of Proposition 9.124.30 to $L$.
4. Whether $D(H)$ is empty, equivalently whether $H$ is separable-algebraically maximal (Theorem 9.124.28), for some first entry $u$ with (b) of a field of $X^{\rm b}$.
5. The gap of Remark 9.124.43: no $\gamma$ as in Proposition 9.124.41, together with $V' < \rho_A < \infty$, or $\rho_A = V'$ attained.

Smaller questions also stay open: whether (b) can hold for some $u$ of Case II (Proposition 9.124.24), the converse of Corollary 9.124.10 in the form "$A_N(u) = H$ implies (b)", whether the shape (C) is realized inside a datum of T5-R in cell 4 with $\tau = 2$ and M, and the test cases, which are the data of case 2 of Proposition 9.44.12 left open by Remark 9.61.5 and a one-class base at $p = 2$ with $\Gamma = \mathbb Z + \mathbb Z\sqrt2$. A test case needs an explicit first entry with (b), or its class II pairs, and neither is known. (RD$_2$) off $\mathcal Y$, Question 9.8.26 and R-CP1 stay open as in Section 9.118.

### Exercises

1. Show that $\prod_{l \in \mathbb F_p}(Z - lc) = Z^p - c^{p-1}Z$ for each $c$ in a field of characteristic $p$. *Hint:* both sides are monic of degree $p$ in $Z$, and the right side vanishes at each $lc$ because $l^p = l$.
2. Let $a, d \in \mathbb M$ with $\nu(d) > p\nu(a)/(p - 1)$. Show that $X^p - aX - d$ has exactly one root of value greater than $\nu(a)/(p - 1)$, and that this value is $\nu(d) - \nu(a)$. *Hint:* the roots are $\rho + l\lambda$ with $\lambda^{p-1} = a$, and the sum of their values is $\nu(d)$.
3. Show that $\max(\nu(a)/(p - 1) - v,\ (\nu(a) + v - \nu(A))/(p^2 - 1))$ has the least value $\Theta = \nu(a)/(p(p - 1)) - \nu(A)/p^2$ at $v = (p\nu(a) + \nu(A))/p^2$. *Hint:* the first term decreases and the second increases in $v$.
4. Show that $u = t_1^p$ fails (b) when $t_1$ is transcendental over $K_0$. *Hint:* $t_1 \in A_N(u)$. If $t_1 \in H$, then $u \in H^p$, against the $p$-basis $(x, u)$ of $H$. Use Corollary 9.124.19.
5. In Proposition 9.124.42, check that $V' > \nu(A)$ is equivalent to $\nu(s) < \Theta$. *Hint:* subtract $\nu(A)$ from $V'$ and divide by $p(p - 1)$.
6. Show that $\Gamma/p\Gamma$ has $p^m$ elements, and conclude the last claim of Remark 9.124.29 about monomials. *Hint:* $\Gamma$ is free of rank $m$.

### What this section does not prove

1. It does not prove M2 (Definition 9.113.1, part 2). It does not prove (MG)$_2$, HR-NG2 or Target T5.
2. It does not prove $\mathrm{Res}(p, 4)$. The open problem of this volume (Definition 2.2.1, Conjecture 2.2.2) stays open.
3. It does not prove (NB) or (PQ$_{\rm b}$).
4. It does not prove part 2 or part 3 of Theorem 9.124.36 when $E \in H \setminus \mathrm{AS}_a(H)$.
5. It does not decide whether $D(H)$ is empty for the first entries with (b) of a field of $X^{\rm b}$.
6. It does not close the gap of Remark 9.124.43, and it constructs no field that realizes the shape (C).
7. It does not exhibit a field of $X_x$, and it does not answer Question 9.8.26.
8. It does not change the earlier sections. It does not formalize any statement in Lean.

### The next step

The tests come in this order.

1. Close the gap of Remark 9.124.43, either by a partner for the two-term representative $(A - \beta^p)s^{p^2} + a\beta s^p$, or by a field that realizes (C) with (b).
2. Treat the representatives $As^p + Bs + E$ with $E \in H \setminus \mathrm{AS}_a(H)$, first for dense $\Gamma$, then for discrete $\Gamma$.
3. Test (NB) on the test cases of "What stays open", once a first entry with (b) or the class II pairs are known.

### Status

- Definition 9.124.1, Lemmas 9.124.2 to 9.124.4, Theorem 9.124.5, Remark 9.124.6, Corollaries 9.124.7 to 9.124.13, Definition 9.124.14, Theorem 9.124.15, Proposition 9.124.16 and Corollary 9.124.17 come from the mg2e research notes, checked by the referee report on them. The report found no false claim. Its repairs, which we apply: "a test by elements of $F$" in place of "a finite test" in Corollary 9.124.13 (R1); the reason why $H$ is not tame is that $\Gamma$ is not $p$-divisible, and Lemma 9.113.11 concerns only first levels of presentations, in the paragraph after Proposition 9.124.16, where we also state as open whether $H$ is separable-algebraically maximal (R2); and the citation of "good" in Lemma 9.124.3 and the form of the last paragraph of Theorem 9.124.5 (R5). The repairs R3, R4, R6, R7 and R8 concern statements of the notes that this section does not include.
- Theorem 9.124.18 to Remark 9.124.44 come from the safe list of the referee report on the mg2f research notes, with its repairs 1 to 11: the wording of Corollary 9.124.21 (1); "In particular" in Lemma 9.124.23 (2); the citation of Corollary 9.59.5, parts 1 and 2, and Lemma 9.59.1 as prior results for Theorem 9.124.18, part 2, Corollary 9.124.20 and Theorem 9.124.28, whose proofs here are second proofs (3); Remark 9.59.7 in place of a new corollary on Proposition 9.48.8 (4); the conditions on $E$ and the word "partner" in Remark 9.124.44 (5); item 3(b) of "What stays open" is stated as open, and the dense case argument of the report is not included (6); the sharpened gap in Remark 9.124.43 (7); the heuristic remark of the notes on Theorem 4.4.4 is left out (8); the sample in Example 9.124.38 (9); the meaning of $\operatorname{dist}(v', H)$ in Proposition 9.124.27, part 4 (10); and Theorem 9.44.2 is used as the handbook states it, for each henselian subfield of $\mathbb M$ (11).
- Written for this section: the motivation of each part, the exercises, the proof of the last paragraph of Theorem 9.124.5 in the form of repair R5, the separability argument at the end of Proposition 9.124.24, the direct bound on the roots in Proposition 9.124.41, and the list in "What stays open". In Step 1 of Lemma 9.124.32 the notes use the threshold $\nu(d) > (p + 2)\nu(a)/p$ with Hensel's lemma. That form of Hensel's lemma needs an integral approximate root, and for $p \ge 3$ and $\nu(a) < 0$ the threshold is too weak. We use the threshold $\nu(d) > p\nu(a)/(p - 1)$ and a count of the root values, which works for each sign of $\nu(a)$. Step 3 of the proof uses the same threshold, and nothing else changes.
- Relativity: the results rest on the cited handbook statements, each with its own status. In particular they use Sections 9.8, 9.24, 9.44, 9.85, 9.93, 9.113 and 9.118. The first proof of Theorem 9.124.18, part 2, is relative to Corollary 9.24.8 and Lemma 9.24.16, through Corollary 9.59.5. Theorem 9.124.15, part 2, uses Lemma 9.24.16. The outside inputs are Kaplansky's Theorem 3 [Kap42], Krasner's lemma, the theorem of Ostrowski, ramification theory [EP], Kummer and Artin-Schreier theory, and the linear disjointness of regular extensions [Lan02].
- No proof uses SecondLevelExchange, AlgebraicTypeTermination, Remark 9.86.16, (LOC*), Lemma 9.8.13 or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two themes. The first is that condition (b) is a statement about defect: it fails exactly when $F$ meets a defect ball of the first level, and each defect ball has a defect extension at a center. This uses Kaplansky's theorem on pseudo Cauchy sequences of algebraic type, which needs no hypothesis on the value group, so it applies to the free group $\Gamma$. The second theme is that the Frobenius reduction of Section 4.3 survives one step over the first level $H$, although $H$ has no valued $p$-basis. The reason is that $H$ is relatively algebraically closed in its closure (Theorem 9.124.18), so a coefficient in the closure of $H^p$ is already a $p$-th power in $H$. A coefficient that is not close to $H^p$ gives a defect ball, and then condition (b) fails. Kuhlmann's henselian rationality theorem [ER2] would give partners over a tame base, but the base $H$ is not tame.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, on pseudo Cauchy sequences of algebraic type, in Theorem 9.124.5.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Hensel's lemma and ramification theory (Chapter 5), in Proposition 9.124.30.
- [Lan02] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics 211, Springer, 2002. Used: Kummer and Artin-Schreier theory (Chapter VI, Section 6) in Proposition 9.124.30, and the linear disjointness of a regular extension (Chapter VIII, Theorem 4.12) in Lemma 9.124.22.
- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: the hypotheses of Theorem 2.6.6, in the paragraph after Proposition 9.124.16.

Cross-references: Section 2.2 (Definition 2.2.1, Conjecture 2.2.2), Section 2.6 (Theorem 2.6.6, Lemma 2.6.11), Section 3.58 (Definition 3.58.2), Section 3.60 (Lemma 3.60.3), Section 4.2 (Theorems 4.2.6, 4.2.9 and 4.2.11, Lemma 4.2.18), Section 4.3, Section 6.2 (Lemma 6.2.1), Section 9.1 (Definitions 9.1.1 and 9.1.4), Section 9.6 (Lemma 9.6.1), Section 9.8 (Definition 9.8.1, Lemma 9.8.2, Question 9.8.26), Section 9.23, Section 9.24 (Corollary 9.24.8, Lemmas 9.24.15 and 9.24.16), Section 9.44 (Theorem 9.44.2, Proposition 9.44.12), Section 9.48 (Proposition 9.48.8), Section 9.59 (Lemmas 9.59.1 and 9.59.3, Theorem 9.59.4, Corollary 9.59.5, Remark 9.59.7), Section 9.61 (Remark 9.61.5), Section 9.85 (Lemma 9.85.1, Theorem 9.85.3), Section 9.93 (Theorem 9.93.7), Section 9.113 (Definition 9.113.1, Theorem 9.113.9, Lemma 9.113.11, Lemma 9.113.14, Theorems 9.113.15, 9.113.16 and 9.113.21, Corollaries 9.113.22 and 9.113.27, Remark 9.113.29), Section 9.118 (Lemma 9.118.1, Definition 9.118.3, Corollary 9.118.12), Volume 3, Section 3.1 (Theorem 3.1.4).
