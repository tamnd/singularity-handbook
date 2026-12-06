---
title: "The dense purely inseparable step (Question 3.45.16) on the class (O)"
nodes: []
sources: [KK09, Kuh10b, Mat, KT18, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The dense purely inseparable step (Question 3.45.16) on the class (O)

Question 3.45.16 asks whether M moves up along a dense purely inseparable step: if $E$ is dense in $G = E(z)$, $z^p \in E$, $z \notin E$ and M($E$) holds, does M($G$) hold? Section 9.62 added a positive answer to this question as an extra tool (Proposition 9.62.6, part 6), and several sentences in Sections 9.18, 9.27, 9.46 and 9.62 say that M on parts of (O) might come "through Question 3.45.16". This section studies the question itself, and it finds where in Target T5 the question can matter.

The main tool is a count of $p$-degrees. If $E$ is dense in $G$ and $[G : E] = p$ with $G^p \subseteq E$, then the completion of $G$ has a smaller $p$-degree than $G$. For a field of the data of Target T5 this means that a dense purely inseparable step ends only at fields of deficient $p$-degree, where some derivation $\partial_i$ is not continuous.

We prove five main facts.

1. Every dense purely inseparable step with base $E$ lies in the completion $\hat E$, and the steps correspond to the elements of $(E \cap \hat E^p) \setminus E^p$ (Lemma 9.72.1). A field $G$ is the top of such a step exactly when $[\hat G : \hat G^p] < [G : G^p]$, for $k$ perfect (Proposition 9.72.2).
2. In Target T5 the tops are exactly the fields of deficient $p$-degree (Proposition 9.72.3). So at full $p$-degree no field of $\mathcal H(F)$ is a top, and a positive answer to Question 3.45.16 adds nothing to the tools of Proposition 9.62.6 (Corollary 9.72.4). On (O) the tops are, up to the swap, the fields of (O1-K), (O1-W, disc) and (O1-bi, disc), and never the fields of (O2) (Corollary 9.72.5).
3. A dense step is an immediate defect extension at distance $\infty$. It is never monogenic, and it is never a close purely inseparable partner of an Artin-Schreier defect (Proposition 9.72.6). Through the Frobenius map the question is a descent of M along the extension $E^{1/p}/G$ (Proposition 9.72.7). For a discrete value group and the residue field $k$ the answer is yes (Proposition 9.72.8).
4. A condition (T) at one state of the base gives M of the top (Theorem 9.72.10). An obstruction in the value group shows where (T) can hold (Proposition 9.72.11).
5. On (O), the ladder fields $P_{i, n}$ carry data of T5-R. On (O1-bi, disc) a positive answer and one ladder field outside (O) give M($F$) (Proposition 9.72.13). On the deficient fields of (O) that are not bi-closed, one ladder field outside (O) would give a negative answer (Corollary 9.72.14).

Fact 2 sharpens some sentences of the handbook. Sections 9.46 and 9.62 and the introduction of this chapter said that on (O1-bi, cont) the listed tools give no M "except through Question 3.45.16". This is true, but the exception never occurs: at full $p$-degree no chain can use the question. Sections 9.18 and 9.27 pointed to Question 3.45.16 for the step $K_0(t_1^q, t_2) \subset F$ on (O2), which is not dense (Proposition 9.27.28). We correct these sentences in place.

The section has five parts. Part A gives the base form of a dense step and the count of $p$-degrees. Part B places the tops in Target T5 and on (O). Part C describes the type of a dense step, the Frobenius form and one class with a positive answer. Part D proves the criterion (T) and its obstruction. Part E treats the ladder fields on (O) and gives a test for a negative answer.

The section does not answer Question 3.45.16. It proves no case of M on (O).

### Setting

Dense steps. Let $k$ be a field of characteristic $p > 0$. A *dense step* over $k$ is a triple $(E, z, G)$ with these properties: $(G, \nu)$ is a valued function field of rank one over $k$ (Definition 3.45.1); $E$ is a field with $k \subseteq E \subseteq G$ that is dense in $G$ (Definition 3.45.4); $z \in G$, $G = E(z)$, $z^p \in E$ and $z \notin E$. We call $E$ the *base* and $G$ the *top* of the step. A field $G$ is a *dense top* if it is the top of some dense step. Question 3.45.16 asks whether M($E$) implies M($G$) for each dense step $(E, z, G)$. A *positive answer* means that this holds for each dense step. A *negative answer* is a dense step with M($E$) and without M($G$). By Definition 3.45.1, part 3, the base of a dense step is again a valued function field over $k$. Since $G^p = E^p(z^p) \subseteq E$, each element of $G$ has its $p$-th power in $E$.

In rank one, $E$ is dense in $G$ if and only if for each $y \in G$ and each real number $\Lambda$ there is $c \in E$ with $\nu(y - c) > \Lambda$ (Lemma 3.45.5, part 4). Then $G$ and $E$ have the same completion, $\hat G = \hat E$. For a field $L$ of characteristic $p$ the number $[L : L^p]$ is the *$p$-degree* of $L$. If $G$ is finitely generated over a perfect field $k$ with $\operatorname{trdeg}_kG = n$, then $[G : G^p] = p^n$ (Section 9.62, Setting). For a complete field $L$ of rank one the field $L^p$ is complete (Section 9.62, Exercise 2), and a finite dimensional vector space over $L^p$ inside $L$ is closed in $L$ (proof of Lemma 9.62.1, part 1).

In Parts A, C and D the field $k$ is any field of characteristic $p$, unless a statement says that $k$ is perfect. In the rest of this chapter $k$ is algebraically closed (Section 9.1), so it is perfect.

The data of Target T5. In Parts B and E we use the setting and the notation of Sections 9.8, 9.10, 9.11, 9.46 and 9.62. So $(x, t_1, t_2)$ are data of Target T5 (Definition 9.1.1), $K_0 = k(x)$, $E = K_0(t_1)$ and $F = K_0(t_1, t_2)$. The letter $E$ then has this meaning, and we write $E'$ for other subfields of $F$. By Lemma 9.1.2, $F$ is a valued function field of rank one over $k$ with $\operatorname{trdeg}_kF = m + 2$, value group $\Gamma$ and residue field $k$, and $m \ge 1$ by Lemma 9.1.3. So $[F : F^p] = p^{m+2}$, and $[\hat F : \hat F^p] \le p^{m+2}$ by Lemma 9.62.1, part 1. We say that $F$ has *full $p$-degree* if $[\hat F : \hat F^p] = p^{m+2}$, and *deficient $p$-degree* if $[\hat F : \hat F^p] \le p^{m+1}$. Under T5-R, $F$ has full $p$-degree if and only if $\partial_1$ and $\partial_2$ are both continuous (Lemma 9.11.11, part 2). We fix a big field $\mathbb{M}$ (Section 9.8), and we take closures and henselizations in $\mathbb{M}$. For a field $B \subseteq \mathbb{M}$ the henselization $B^h$ lies in $\hat B$ (Theorem 4.2.11, part 3).

The ladder fields. For $n \ge 0$ we put
$$P_{1, n} = K_0(t_1^{p^n}, t_2), \qquad P_{2, n} = K_0(t_1, t_2^{p^n}).$$
So $P_{i, 0} = F$, and $P_{i, 1} = P_i$ is the field of Section 9.62. We also use the class $\mathcal H(F) = \{E' : k \subseteq E' \subseteq F,\ F \subseteq E'^h\}$ of Section 9.62.

The classes. We use the classes (O2), (O1), (O1-K), (O1-W), (O1-W, disc) and (O1-W, cont) of Sections 9.11, 9.13 and 9.46, bi-closed data and (O1-bi) of Section 9.46, and (O1-bi, cont) and (O1-bi, disc) of Section 9.62. In particular (O1) is the set of the fields of (O) with $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_2)$, and (O1-W, disc) is the set of the fields of (O1-W) on which $\partial_1$ is not continuous. *The swap* is the exchange of $t_1$ and $t_2$ of Theorem 9.11.10. It keeps (O) (Theorem 9.11.17), bi-closed data and the $p$-degree of $\hat F$.

### Part A. The base form and the $p$-degree of a dense step

A dense step is determined by its base and one element of the base. So Question 3.45.16 is a question about the base alone.

**Lemma 9.72.1 (the base form).** Let $(E, \nu)$ be a valued function field of rank one over $k$, with completion $\hat E$.

1. Let $(E, z, G)$ be a dense step. Then $[G : E] = p$, and $\nu$ on $G$ is the only extension of $\nu$ on $E$. There is exactly one field embedding of $G$ into $\hat E$ over $E$. It respects the valuations, and it maps $z$ to the $p$-th root $b$ of $a = z^p$ in $\hat E$. The element $a$ lies in $(E \cap \hat E^p) \setminus E^p$.
2. Let $a \in (E \cap \hat E^p) \setminus E^p$, and let $b \in \hat E$ with $b^p = a$. Then $(E, b, E(b))$ is a dense step, with the restriction of the valuation of $\hat E$.
3. So the dense steps $(E, z, G)$ with base $E$, up to an isomorphism of valued fields over $E$ that maps $z$ to $z'$, correspond one to one to the elements $a = z^p$ of $(E \cap \hat E^p) \setminus E^p$. Question 3.45.16 for the base $E$ asks: for which $a \in (E \cap \hat E^p) \setminus E^p$ does M($E$) imply M($E(a^{1/p})$)?

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean.

*Proof.* (1) Put $a = z^p \in E$. If $a = e^p$ with $e \in E$, then $(z - e)^p = 0$, so $z = e \in E$, which is false. So $a \notin E^p$. The minimal polynomial of $z$ over $E$ divides $X^p - a = (X - z)^p$, so it is $(X - z)^j$ with $1 \le j \le p$. If $j < p$, its coefficient of $X^{j-1}$ is $-jz$, which lies in $E$, and $j \ne 0$ in $k$, so $z \in E$. This is false. So $j = p$ and $[G : E] = p$. Let $\nu'$ be a valuation of $G$ that extends $\nu$ on $E$. For $y \in G$ we have $y^p \in E$, so $\nu'(y) = \nu(y^p)/p = \nu(y)$. So $\nu' = \nu$. Since $E$ is dense in $G$, the completion $\hat G$ is a completion of $E$, and the uniqueness of the completion gives an isomorphism $\hat G \to \hat E$ over $E$ that respects the valuations. Its restriction to $G$ is an embedding of $G$ into $\hat E$, and it maps $z$ to an element $b$ with $b^p = a$. So $a \in \hat E^p$. A field embedding of $G$ into $\hat E$ over $E$ maps $z$ to a root of $X^p - a$, and this polynomial has only the root $b$ in $\hat E$. So the embedding is unique.

(2) Since $a \notin E^p$, $b \notin E$. The field $G = E(b) \subseteq \hat E$ is finitely generated over $k$, and its value group is the value group of $E$, which is a nonzero subgroup of $\mathbb{R}$. So $(G, \nu)$ is a valued function field of rank one over $k$. The field $E$ is dense in $\hat E$, so it is dense in $G$. Also $b^p = a \in E$.

(3) By part 1, each dense step with base $E$ is isomorphic over $E$ to the step $(E, b, E(b))$ of part 2 with $a = z^p$, by an isomorphism that maps $z$ to $b$. The element $b$ is determined by $a$. Conversely part 2 gives a step for each $a$. $\square$

The next proposition counts $p$-degrees. Part 1 is the argument of Lemma 9.62.1, part 1, with the extra input $G^p \subseteq E$.

**Proposition 9.72.2 (the $p$-degree of a dense step).**

1. Let $(G, \nu)$ be a valued field of rank one and characteristic $p$ with $[G : G^p] = p^n < \infty$. Let $E \subseteq G$ be a dense subfield with $G^p \subseteq E$ and $[G : E] = p$. Then $[\hat G : \hat G^p] \le p^{n-1}$. This applies to the base $E$ of each dense step $(E, z, G)$ with $[G : G^p] = p^n$.
2. Let $k$ be perfect, and let $(G, \nu)$ be a valued function field of rank one over $k$ with $\operatorname{trdeg}_kG = n$. Then $[G : G^p] = p^n$ and $[\hat G : \hat G^p] \le p^n$. If $[\hat G : \hat G^p] < p^n$, then each $p$-basis $\mathcal B$ of $G$ has an element $c$ such that, with $E = G^p(\mathcal B \setminus \{c\})$, the triple $(E, c, G)$ is a dense step.
3. Let $k$ and $G$ be as in part 2. Then $G$ is a dense top if and only if $[\hat G : \hat G^p] < [G : G^p]$.

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean. Part 3 is the form that the report gives.

*Proof.* (1) We have $G^p \subseteq E \subseteq G$, $[G : G^p] = p^n$ and $[G : E] = p$, so $[E : G^p] = p^{n-1}$. Let $b_1, \dots, b_r$ with $r = p^{n-1}$ be a basis of $E$ over $G^p$. The space $W = \sum_j\hat G^pb_j$ is a finite dimensional vector space over the complete field $\hat G^p$, so it is closed in $\hat G$. It contains $\sum_jG^pb_j = E$, and $E$ is dense in $\hat G$. So $W = \hat G$, and $[\hat G : \hat G^p] \le r = p^{n-1}$. For a dense step, $G^p = E^p(z^p) \subseteq E$ and $[G : E] = p$ (Lemma 9.72.1, part 1).

(2) The first claim is the fact recalled in the Setting. The second is Lemma 9.62.1, part 1, with $E' = G$ and $L = \hat G$. Now let $[\hat G : \hat G^p] < p^n$, and let $\mathcal B$ be a $p$-basis of $G$, so $|\mathcal B| = n$. The field $\hat G^p(\mathcal B)$ is spanned over $\hat G^p$ by the $p^n$ monomials in $\mathcal B$ with exponents less than $p$, so it is closed in $\hat G$. It contains $G^p(\mathcal B) = G$, which is dense in $\hat G$. So $\hat G^p(\mathcal B) = \hat G$, and $\mathcal B$ contains a $p$-basis $\mathcal B'$ of $\hat G$ [Mat, Section 26]. Since $|\mathcal B'| < n = |\mathcal B|$, there is $c \in \mathcal B \setminus \mathcal B'$. Put $E = G^p(\mathcal B \setminus \{c\})$. Since $k$ is perfect, $k = k^p \subseteq G^p \subseteq E$. The element $c$ is not in $E$, because $\mathcal B$ is $p$-independent in $G$. Also $c^p \in G^p \subseteq E$ and $G = G^p(\mathcal B) = E(c)$. It remains to show that $E$ is dense in $G$. The closure $\bar E$ of $E$ in $\hat G$ is a field. For $y \in \hat G$ take $g_r \in G$ with $g_r \to y$. Then $\nu(g_r^p - y^p) = p\nu(g_r - y)$, so $g_r^p \to y^p$, and $y^p \in \bar E$. So $\hat G^p \subseteq \bar E$. Also $\mathcal B' \subseteq \mathcal B \setminus \{c\} \subseteq E$. So $\bar E \supseteq \hat G^p(\mathcal B') = \hat G$, and $E$ is dense in $G$.

(3) If $G$ is a dense top, part 1 gives $[\hat G : \hat G^p] \le p^{n-1} < [G : G^p]$. The converse is part 2. $\square$

Two earlier results are cases of this proposition. Proposition 9.48.6, part 3, says that $N_2$ has no dense immediate purely inseparable step at full $p$-degree. This is part 1 for the top $N_2(\eta)$, whose $p$-degree is $p^{m+2}$ by Lemma 9.8.18. Remark 9.62.2, part 1, from right to left, is a case of the proof of part 2. If $\partial_2$ is not continuous, then the $p$-basis $(x, t_1, t_2)$ of $F$ contains a $p$-basis $\mathcal B' \subseteq \{x, t_1\}$ of $\hat F$ (Lemma 9.11.11, part 1), and $c = t_2$ gives the base $P_2$.

### Part B. The dense tops in Target T5 and on (O)

We now apply Part A to the data of Target T5. The field $F$ and each field of $\mathcal H(F)$ have transcendence degree $m + 2$ and the completion $\hat F$, so Proposition 9.72.2 decides at once whether they are dense tops.

**Proposition 9.72.3 (dense tops in Target T5).** Assume the data of Target T5.

1. $F$ is a dense top if and only if $F$ has deficient $p$-degree.
2. Let $F$ have full $p$-degree. Let $G \subseteq \hat F$ be a field with $k \subseteq G$ that is finitely generated over $k$, with $\operatorname{trdeg}_kG = m + 2$ and $\hat G = \hat F$. Then $G$ is not a dense top. In particular no field of $\mathcal H(F)$ is a dense top.
3. Let $F$ have full $p$-degree, and let $E' \subseteq F$ be dense in $F$ with $k \subseteq E'$. Then $\operatorname{trdeg}_kE' = m + 2$, $F/E'$ is finite and separable, and $E' \in \mathcal H(F)$. So case 3 of Proposition 9.62.4 does not occur at full $p$-degree.
4. Let $F$ have deficient $p$-degree. Then each field of $\mathcal H(F)$ is a dense top.

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean.

*Proof.* (1) By Lemma 9.1.2, part 3, $[F : F^p] = p^{m+2}$. Proposition 9.72.2, part 3, says that $F$ is a dense top if and only if $[\hat F : \hat F^p] < p^{m+2}$, that is, $[\hat F : \hat F^p] \le p^{m+1}$.

(2) The field $G$ has rank one, because its value group is the value group of $\hat F$. Also $[G : G^p] = p^{m+2} = [\hat F : \hat F^p] = [\hat G : \hat G^p]$. By Proposition 9.72.2, part 1, $G$ is not a dense top. Let $G \in \mathcal H(F)$. Then $G \subseteq F \subseteq G^h \subseteq \hat G$, so $\hat G = \hat F$. The field $G$ is finitely generated over $k$ (Definition 3.45.1, part 3), and $F$ is algebraic over $G$, so $\operatorname{trdeg}_kG = m + 2$.

(3) Lemma 9.62.1, part 3, and the full $p$-degree give $p^{m+2} = [\hat F : \hat F^p] \le p^{\operatorname{trdeg}_kE'}$, and $\operatorname{trdeg}_kE' \le m + 2$, so $\operatorname{trdeg}_kE' = m + 2$. So $F$ is algebraic and finitely generated over $E'$, hence finite. Suppose that $F/E'$ is not separable. Let $E'_s$ be the separable closure of $E'$ in $F$. Then $F/E'_s$ is finite, purely inseparable and not trivial. Let $E''$ be a maximal proper subfield of $F$ with $E'_s \subseteq E''$, and let $z \in F \setminus E''$. Then $E''(z) = F$ by maximality. Let $e \ge 1$ be least with $z^{p^e} \in E''$. If $e \ge 2$, then $[E''(z^p) : E''] = p^{e-1}$, so $E''(z^p)$ lies strictly between $E''$ and $F$, against maximality. So $e = 1$. The field $E''$ contains $E'$, so it is dense in $F$ (Lemma 3.45.5, part 3). So $(E'', z, F)$ is a dense step, and $F$ is a dense top. This contradicts part 2 with $G = F$. So $F/E'$ is separable, and Proposition 9.62.4, part 2, gives $E' \in \mathcal H(F)$.

(4) Let $G \in \mathcal H(F)$. As in part 2, $G$ is a valued function field of rank one over $k$ with $\operatorname{trdeg}_kG = m + 2$ and $\hat G = \hat F$. So $[\hat G : \hat G^p] \le p^{m+1} < p^{m+2} = [G : G^p]$, and Proposition 9.72.2, part 3, applies. $\square$

The first consequence concerns the chains of tools of Proposition 9.62.6.

**Corollary 9.72.4 (a positive answer gives nothing at full $p$-degree).** Let $F$ lie in (O) with full $p$-degree. Add to the tools of Proposition 9.62.6 a positive answer to Question 3.45.16, as in part 6 of that proposition. Then no field $G_i$ of a chain lies in $\mathcal H(F)$. In particular no chain contains M($F$). The same holds for each added tool that concludes M($G$) only when $G$ is a dense top.

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean. It is relative to the list of tools of Proposition 9.62.6, as labelled there.

*Proof.* Suppose that some $G_i$ lies in $\mathcal H(F)$, and take the least such index $i$. By Proposition 9.62.6, part 6, M($G_i$) is the conclusion of the new tool. So $G_i = E''(z)$ with $E''$ dense in $G_i$, $z^p \in E''$ and $z \notin E''$. The field $G_i$ has rank one, because $\hat G_i = \hat F$. So $(E'', z, G_i)$ is a dense step, and $G_i$ is a dense top. This contradicts Proposition 9.72.3, part 2. The proof of Proposition 9.62.6, part 5, shows that none of the tools T1 to T6 concludes M($G_i$) for the least index $i$ with $G_i \in \mathcal H(F)$. So the same argument works for each added tool that concludes M only for dense tops. $\square$

So part 6 of Proposition 9.62.6 and the last sentence of Theorem 9.62.12, part 3, are true, but they never apply. By Corollary 9.12.3, part 4, the fields of (O) of full $p$-degree are the fields of (O2) and, after the swap, the fields of (O1-W) on which both derivations are continuous. These include (O1-bi, cont).

The second consequence locates the dense tops on (O).

**Corollary 9.72.5 (the dense tops on (O)).**

1. Assume the data of T5-R. Then $F$ is a dense top if and only if some $\partial_i$ is not continuous. In this case $F \subseteq \operatorname{cl}(t_{3-i})$, $\tau(F) = 1$, and $(P_i, t_i, F)$ is a dense step.
2. Let $F$ lie in (O). Then $F$ is a dense top if and only if, up to the swap, $F$ lies in (O1-K), in (O1-W, disc) or in (O1-bi, disc). No field of (O2) is a dense top.

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean. The proof has the wording of the report for the cases.

*Proof.* (1) By Proposition 9.72.3, part 1, and Lemma 9.11.11, part 2, $F$ is a dense top if and only if some $\partial_i$ is not continuous. Theorem 9.12.2, part 3, gives $F \subseteq \operatorname{cl}(t_{3-i})$ and $\tau(F) = 1$. By Remark 9.62.2, part 1, $P_i$ is dense in $F$. Also $F = P_i(t_i)$, $t_i^p \in P_i$, and $t_i \notin P_i$ because $t_i$ is transcendental over $K_0(t_{3-i})$.

(2) By Theorem 9.11.17, up to the swap $F$ lies in (O2) or in (O1). We go through the cases with Corollary 9.12.3.

- (O2). $F$ has full $p$-degree (Corollary 9.12.3, part 1). So it is not a dense top.
- (O1) and $F \not\subseteq \operatorname{cl}(t_1)$. If $F$ lies in (O1-K), it has deficient $p$-degree (Corollary 9.12.3, part 2). If $F$ lies in (O1-W), then $\partial_2$ is continuous, and $F$ has deficient $p$-degree if and only if $\partial_1$ is not continuous (Corollary 9.12.3, part 3). This is the part of (O1-W, disc) with $F \not\subseteq \operatorname{cl}(t_1)$.
- (O1) and $F \subseteq \operatorname{cl}(t_1)$. Then the data are bi-closed, and $F$ has deficient $p$-degree if and only if some $\partial_i$ is not continuous, that is, if and only if $F$ lies in (O1-bi, disc).

Conversely, a field of (O1-K) has deficient $p$-degree (Corollary 9.12.3, part 2), and so has a field of (O1-W, disc) or of (O1-bi, disc), by Lemma 9.11.11, part 2. Part 1 of this proposition ends the proof. $\square$

The three classes overlap: bi-closed fields of (O1-K) and of (O1-W, disc) lie in (O1-bi, disc). Conversely, a field of (O1-bi, disc) on which $\partial_1$ is not continuous lies in (O1-K) or in (O1-W, disc), and after the swap the same holds when $\partial_2$ is not continuous.

### Part C. The type of a dense step

A dense step is a degree $p$ extension. We describe it in the terms used for such extensions elsewhere in the handbook: defect, monogenic valuation rings, derivations, and the dependence of Artin-Schreier defects. In part 5 below we fix an algebraic closure $\hat E^{ac}$ of $\hat E$ with the unique extension of $\nu$, and we take algebraic elements over subfields of $\hat E$ in $\hat E^{ac}$.

**Proposition 9.72.6 (the type of a dense step).** Let $(E, z, G)$ be a dense step.

1. $G/E$ is immediate, and $\nu$ has exactly one extension from $E$ to $G$. So the defect of $G/E$ is $p$. No dense step is defectless, and $E$ is not a defectless field.
2. $\mathfrak{m}_E\mathcal{O}_G = \mathfrak{m}_G$, and $\mathcal{O}_G$ is not a finitely generated $\mathcal{O}_E$-module. In particular $\mathcal{O}_G \ne \mathcal{O}_E[\beta]$ for each $\beta \in \mathcal{O}_G$.
3. Each derivation $D$ of $G$ with $D(E) = 0$ and $Dz = 1$ is not continuous. Also $\operatorname{dist}(z, E) = \sup\nu(z - E) = \infty$.
4. Let $L = E^h \subseteq \hat E$. Then $z \notin L$, $[L(z) : L] = p$, $L(z)/L$ is immediate, and $\operatorname{dist}(z, L) = \infty$.
5. Let $\theta \in \hat E^{ac}$ with $\wp(\theta) = \theta^p - \theta \in L$, such that $L(\theta)/L$ is immediate of degree $p$, and put $d = \operatorname{dist}(\theta, L)$. Then the supremum $d$ is not attained, $d \le 0$, and $\nu(\theta - z) < d$.

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean. Part 5 has the citation that the report gives: the non-attainment comes from Lemma 9.2.2, part 1, and the bound $d \le 0$ has a direct proof; on the data of Target T5 both are Lemma 9.25.2.

*Proof.* (1) $G/E$ is immediate by Lemma 3.45.5, part 2. The extension of $\nu$ is unique by Lemma 9.72.1, part 1. So $[G : E] = p$ is the product of the defect with $e = f = 1$.

(2) Let $y \in \mathfrak{m}_G$. Since $\nu(E^\times) = \nu(G^\times)$, there is $e \in E$ with $\nu(e) = \nu(y) > 0$. Then $y = e \cdot (y/e)$ with $y/e \in \mathcal{O}_G$. So $\mathfrak{m}_E\mathcal{O}_G = \mathfrak{m}_G$, and $\mathcal{O}_G/\mathfrak{m}_E\mathcal{O}_G = \kappa_G = \kappa_E$ has dimension $1$ over $\kappa_E$. Suppose that $\mathcal{O}_G$ is a finitely generated $\mathcal{O}_E$-module. By Nakayama's lemma over the local ring $\mathcal{O}_E$, it is generated by $1$. Then $\mathcal{O}_G = \mathcal{O}_E$ and $G = E$, which is false. Let $\beta \in \mathcal{O}_G$. Then $\beta^p \in E$ and $\nu(\beta^p) \ge 0$, so $\beta^p \in \mathcal{O}_E$, and $\mathcal{O}_E[\beta] = \sum_{j < p}\mathcal{O}_E\beta^j$ is finitely generated. So $\mathcal{O}_E[\beta] \ne \mathcal{O}_G$.

(3) Take $e_r \in E$ with $e_r \to z$. If $D$ were continuous, then $Dz = \lim De_r = 0$. The distance is $\infty$ by density.

(4) The extension $L/E$ is separable algebraic. The element $z$ is purely inseparable over $E$ and not in $E$, and an element that is separable and purely inseparable over $E$ lies in $E$. So $z \notin L$. Then $z^p \in L$, and the argument of Lemma 9.72.1, part 1, with $L$ in place of $E$ gives $[L(z) : L] = p$. The field $L$ lies between $E$ and $\hat E$, so $\hat L = \hat E$, and $z \in \hat L$. So $L$ is dense in $L(z)$, and $L(z)/L$ is immediate (Lemma 3.45.5, part 2) with $\operatorname{dist}(z, L) = \infty$.

(5) Since $L(\theta)/L$ is immediate and $\theta \notin L$, the set $\nu(\theta - L)$ has no largest element (Lemma 9.2.2, part 1). So $d$ is not attained, and $\nu(\theta - c) < d$ for each $c \in L$. Suppose that $\nu(\theta - c) > 0$ for some $c \in L$, and put $\eta = \theta - c$ and $b = \wp(\theta) - \wp(c) \in L$. Then $\eta^p - \eta = b$ and $\nu(b) = \nu(\eta) > 0$. The polynomial $X^p - X - b$ has the roots $\eta + j$ with $j \in \mathbb{F}_p$, and only $\eta$ has a positive value. Its reduction $X^p - X$ has the simple root $0$, so the henselian field $L$ contains the root of positive value. So $\eta \in L$ and $\theta \in L$, which is false. So $d \le 0$. Now suppose that $\nu(\theta - z) \ge d$. By part 4 there is $c \in L$ with $\nu(z - c) > d$. Then $\nu(\theta - c) \ge \min(\nu(\theta - z), \nu(z - c)) \ge d$, against $\nu(\theta - c) < d$. $\square$

Proposition 14.12.6 treats a step $F(\alpha)/F$ of degree $p$ with $\alpha^p$ in the constant field, and it says that $\mathcal{O}' = \mathcal{O}[\beta]$ for some $\beta$ exactly when the step is residual, or ramified with a discrete value group. A dense step is immediate, so it is neither residual nor ramified, and part 2 agrees with that test.

The split of Artin-Schreier defects into dependent and independent ones (Definition 9.25.3) uses a purely inseparable partner $\eta$ of degree $p$ that is close to $\theta$. Part 5 shows that the element $z$ of a dense step is never such a partner, for either reading of "close" as $\nu(\theta - \eta) > d$ or $\nu(\theta - \eta) \ge d$. Each dense step has distance $\infty$ (parts 3 and 4), so the distance carries no information on a dense step, and the split does not transfer to it. Lemma 9.59.2 gives steps of the same kind: over a separable-algebraically maximal field, immediate algebraic elements are purely inseparable at distance $\infty$. The candidate analogue of Theorem 9.4.6 in The next step of Section 9.27 needs a bounded derivation $D$ with $D(E') = 0$ and $Dz = 1$, and $\operatorname{dist}(z, E') < \infty$. By part 3 both fail on each dense step. So that candidate and Question 3.45.16 concern disjoint kinds of steps, as Section 9.27 says.

The next proposition rewrites the question through the Frobenius map. For $k$ perfect the Frobenius map $\varphi(y) = y^p$ is a ring isomorphism from a field $G \supseteq k$ onto $G^p$, with $\varphi(k) = k$. It is semilinear over $k$, not $k$-linear: $\varphi(cy) = c^p\varphi(y)$ for $c \in k$.

**Proposition 9.72.7 (the Frobenius form).** Let $k$ be perfect.

1. For each valued function field $(G, \nu)$ over $k$, M($G$) holds if and only if M($G^p$) holds, with the restriction of $\nu$ to $G^p$.
2. Let $(E, z, G)$ be a dense step with $\operatorname{trdeg}_kE = n$, and let $E^{1/p} \subseteq \hat E^{ac}$ be the field of the $p$-th roots of the elements of $E$, with the unique extension of $\nu$. Then $G \subseteq E^{1/p}$, $[E^{1/p} : G] = p^{n-1}$, and M($E$) holds if and only if M($E^{1/p}$) holds. So for this step Question 3.45.16 asks whether M($E^{1/p}$) implies M($G$), a descent of M along the purely inseparable extension $E^{1/p}/G$ of degree $p^{n-1}$.
3. In part 2, $G$ is dense in $E^{1/p}$ if and only if $\hat G$ is perfect. If $\hat G = \hat F$ for a field $F$ of the data of Target T5, this does not happen: $[\hat F : \hat F^p] \ge p^m \ge p$.

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean. Part 3 has the bound that the report gives.

*Proof.* (1) The field $G^p$ contains $\varphi(k) = k$, and it is finitely generated over $k$, so $(G^p, \nu)$ is a valued function field over $k$. We have $\nu(\varphi(y)) = p\nu(y)$. So $\varphi(\mathcal{O}_G) = \mathcal{O}_{G^p}$ and $\varphi(\mathfrak{m}_G) = \mathfrak{m}_{G^p}$, and $\varphi$ maps local rings dominated by $\nu$ to local rings dominated by $\nu$. If $A = B_{\mathfrak{q}}$ with $B = k[g_1, \dots, g_r]$, then $\varphi(A) = k[g_1^p, \dots, g_r^p]_{\varphi(\mathfrak{q})}$, because $\varphi(k) = k$. As a ring isomorphism, $\varphi$ keeps regularity, regular systems of parameters, units, monomials and divisibility. So it maps states to states and keeps the relation "later". The same holds for $\varphi^{-1}$. So a state and a finite set of $G^p$ pull back to $G$, M($G$) applies there, and the result goes back to $G^p$. The converse is the same.

(2) $G^p \subseteq E$, so $G \subseteq E^{1/p}$. The Frobenius map is an isomorphism from $E^{1/p}$ onto $E$, so $[E^{1/p} : E] = [E : E^p] = p^n$, and $[G : E] = p$, so $[E^{1/p} : G] = p^{n-1}$. The field $E^{1/p}$ contains $k = k^{1/p}$ and is finitely generated over $k$. Part 1 with $E^{1/p}$ in place of $G$ gives the equivalence, since $(E^{1/p})^p = E$.

(3) Let $C$ be the completion of $\hat E^{ac}$. The map $y \mapsto y^p$ is a bijection of $C$ with $\nu(y^p - w^p) = p\nu(y - w)$. So it maps the closure of $E^{1/p}$ in $C$ onto the closure $\hat E$ of $E$, and the closure of $E^{1/p}$ is $\hat E^{1/p}$. The closure of $G$ is $\hat G = \hat E$. So $G$ is dense in $E^{1/p}$ if and only if $E^{1/p} \subseteq \hat E$, that is, $E \subseteq \hat E^p$. The field $\hat E^p$ is complete, so it is closed, and $E$ is dense in $\hat E$. So $E \subseteq \hat E^p$ if and only if $\hat E = \hat E^p$. On the data of Target T5, $x_1, \dots, x_m$ are $p$-independent in $\hat F$ (Lemma 9.8.19, as in Lemma 9.62.1, part 3), so $[\hat F : \hat F^p] \ge p^m$, and $m \ge 1$ by Lemma 9.1.3. $\square$

So Question 3.45.16 is a special case of the descent of M along purely inseparable extensions. Temkin's inseparable local uniformization (Theorem 2.7.15, [Tem13, Theorem 1.3.2]) goes up along such an extension and does not come down. The special feature here is that the larger field $E^{1/p}$ is isomorphic to the base $E$ through the Frobenius map. We have not found a way to use it, and we have not checked whether the methods of [Tem13] apply.

One class of steps has a positive answer for a simple reason: the top has a dense subfield that separably generates it.

**Proposition 9.72.8 (a discrete value group with residue field $k$).** Let $k$ be perfect, and let $(G, \nu)$ be a valued function field of rank one over $k$ with $\nu(G^\times) = \mathbb{Z}$ and residue field $k$. Then M($G$) holds. So Question 3.45.16 has a positive answer for each dense step with such a top.

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean.

*Proof.* Take $u \in G$ with $\nu(u) = 1$. The completion $\hat G$ has the value group $\mathbb{Z}$ and the residue field $k$. Let $f \in \mathcal{O}_{\hat G}$. There is $c_0 \in k$ with $\nu(f - c_0) > 0$, so $\nu(f - c_0) \ge 1$ and $(f - c_0)/u \in \mathcal{O}_{\hat G}$. We repeat this and get $c_0, c_1, \dots \in k$ with $\nu(f - \sum_{i < N}c_iu^i) \ge N$ for each $N$. For $f \in \hat G^\times$ we apply this to $u^{-\nu(f)}f$. So $k(u)$ is dense in $\hat G$, and hence in $G$. The valuation of $k(u)$ is trivial on $k$ with $\nu(u) = 1$. The terms of a nonzero polynomial $\sum_ia_iu^i$ have distinct values, so its value is the least $i$ with $a_i \ne 0$. So $\nu$ is the $u$-adic valuation of $k(u)$, and M($k(u)$) holds by the argument of Example 3.45.13, part 3. Since $\nu(u) = 1 \notin p\mathbb{Z} = \nu(G^{\times p})$, $u \notin G^p$. Since $k$ is perfect, $k(u)^{1/p} = k(u^{1/p})$ has degree $p$ over $k(u)$. So $G$ and $k(u)^{1/p}$ are linearly disjoint over $k(u)$ if and only if $[G(u^{1/p}) : G] = p$, and this holds because $u \notin G^p$. By MacLane's criterion [Mat, Section 26], $G/k(u)$ is separable. It is finitely generated, so it is separably generated [Mat, Section 26]. Theorem 3.45.12 with the base $k(u)$ gives M($G$). $\square$

This is the form of Theorem 2.7.7 ([KK09, Theorem 1.5]) that Theorem 3.45.12 gives: the top lies in the completion of a subfield on which $\nu$ is an Abhyankar valuation, and here we get M and not only local uniformization. It never applies in T5 for $m \ge 2$, where $\Gamma$ has rational rank $m$; the case $m = 1$ is settled in Section 9.2.

### Part D. A sufficient condition and its obstruction

We now try to move a state of the base to a state of the top. The tool is the Taylor bound of Lemma 3.45.9, which also works for a purely inseparable step. We use the Hasse derivatives $g^{[j]}$ of Section 3.45 and the rules (U), (C) and (D) of Definition 3.45.2.

**Lemma 9.72.9 (a Taylor center for $z$).** Let $(E, z, G)$ be a dense step, and let $Z \subseteq E[Y] \setminus \{0\}$ be finite with $\deg g < p$ for each $g \in Z$. Then there are $\mu \in E^\times$ and $c \in E$, with $t = (z - c)/\mu$, such that:

1. $\nu(\mu) > 0$ and $\nu(t) > 0$;
2. $g(z) = \sum_{0 \le j < p}g^{[j]}(c)\,\mu^jt^j$ for each $g \in Z$;
3. for each $g \in Z$: $g(c) \ne 0$, $\nu(g(c)) = \nu(g(z))$, and $\nu(g^{[j]}(c)\mu^j) \ge \nu(g(c))$ for each $j$.

Also, $G = E(t) = E[t]$, the element $a_t = t^p = (z^p - c^p)/\mu^p$ is a nonzero element of $E$ with $\nu(a_t) = p\nu(t) > 0$, and $T^p - a_t$ is the minimal polynomial of $t$ over $E$. We call $(\mu, c)$ a *Taylor center* for $Z$.

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean.

*Proof.* This is the proof of Lemma 3.45.9 for $s = 1$, with $y$ replaced by $z$. That proof uses the algebraic independence of $y$ at one point only: $h(y) \ne 0$ for each nonzero Hasse derivative $h$ of an element of $Z$. Here each such $h$ has degree less than $p$, and $1, z, \dots, z^{p-1}$ are linearly independent over $E$, because $[G : E] = p$ (Lemma 9.72.1, part 1). So $h(z) \ne 0$. The other inputs hold: $z \ne 0$ because $z \notin E$; $\nu$ is not trivial on $E$ by Lemma 3.45.5, part 1, since $G \ne E$; $E$ is dense in $G$, so Lemma 3.45.5, part 4, applies; and the Taylor identity is an identity of polynomials. So the proof gives $\mu$, $c$ and $t$ with properties 1 to 3. For the last claims: $t \notin E$ because $z \notin E$; $t^p = (z - c)^p/\mu^p = (z^p - c^p)/\mu^p \in E$; $E(t) = E(z) = G$; $t$ is purely inseparable of degree $p$ over $E$, so its minimal polynomial is $T^p - a_t$, and $E(t) = E[t]$. Since $t \ne 0$, $a_t \ne 0$. $\square$

The criterion asks for a state of $E$ in which the coefficients of the Taylor expansions and the element $a_t$ are monomials, and in which $a_t$ has the right exponents modulo $p$.

**Theorem 9.72.10 (the criterion (T)).** Let $(E, z, G)$ be a dense step. We say that *(T) holds* if the following is true. For each finite set $Z \subseteq E[Y] \setminus \{0\}$ of polynomials of degree less than $p$ with $1 \in Z$, there are a Taylor center $(\mu, c)$ for $Z$ (Lemma 9.72.9) and a state $(R_E, D_E)$ of $E$, with $D_E = \{s_1, \dots, s_r\}$, such that:

- (i) the set $\Sigma_E \cup \{a_t\}$, where $\Sigma_E = \{g^{[j]}(c)\mu^j : g \in Z,\ 0 \le j < p\} \setminus \{0\}$, consists of monomials of $(R_E, D_E)$ and is totally ordered by divisibility in $R_E$; we write $a_t = vs^\gamma$ with $v \in R_E^\times$ and $\gamma \in \mathbb{Z}^r$;
- (ii) $\gamma \equiv e_i \pmod p$ for some $i$, where $e_i$ is the $i$-th unit vector of $\mathbb{Z}^r$.

We say that *(T') holds* if the same is true with (ii) replaced by:

- (ii') $\gamma \equiv 0 \pmod p$, and the residue $\bar v$ of $v$ in the residue field $\kappa$ of $R_E$ is not a $p$-th power in $\kappa$.

If (T) or (T') holds, then M($G$) holds. If M($E$) holds, then for each Taylor center there is a state with property (i): apply M($E$) to the finite set $\Sigma_E \cup \{a_t\}$. So, given M($E$), the content of (T) is (ii), and the content of (T') is (ii').

(T) needs no M at the base. So for a field $F$ of (O1-bi, disc), (T) at the step $(P_i, t_i, F)$ alone gives M($F$) (Theorem 9.78.6, part 0).

Status: a result of this project from the q34516 research notes, checked by the referee report on them, with its repair: the element $a_t$ belongs to the totally ordered set of (i). Not in Lean.

*Proof.* Fix $Z$, $(\mu, c)$, $(R_E, D_E)$ and $i$ as in (T). Let $\mathfrak{m}$ be the maximal ideal of $R_E$, and extend $D_E$ to a regular system of parameters $s_1, \dots, s_d$ of $R_E$.

Step 0: $\gamma \ge 0$ and $\varepsilon = (\gamma - e_i)/p \ge 0$. The regular local ring $R_E$ is a UFD [Mat, Theorem 20.3]. Each $s_j$ is prime, because $R_E/(s_j)$ is a regular local ring [Mat, Theorem 14.2], hence a domain. The $s_j$ are pairwise not associate, because they are part of a minimal set of generators of $\mathfrak{m}$. The element $1 = 1^{[0]}(c)\mu^0$ lies in $\Sigma_E$. By (i), $a_t$ and $1$ are comparable for divisibility in $R_E$, and $\nu(a_t) > 0$, so $a_t \in R_E$ by rule (C). Write $\gamma = \gamma^+ - \gamma^-$ with $\gamma^\pm \ge 0$ of disjoint supports. If $\gamma^-_j > 0$, then $s_j$ divides $a_ts^{\gamma^-} = vs^{\gamma^+}$, but the prime $s_j$ divides neither $v$ nor $s_l$ for $l \ne j$. So $\gamma \ge 0$. Now $\gamma \equiv e_i \pmod p$ gives $\gamma_i \ge 1$ and $\gamma_l \in p\mathbb{Z}_{\ge 0}$ for $l \ne i$. So $\varepsilon \in \mathbb{Z}_{\ge 0}^r$.

Step 1: the ring. Put $t' = t/s^\varepsilon$. Then $t'^p = a_t/s^{p\varepsilon} = vs_i$, and $t' \notin E$ because $t \notin E$. So $T^p - vs_i$ is the minimal polynomial of $t'$ over $E$. The map $R_E[T]/(T^p - vs_i) \to R_E[t']$ is an isomorphism: if $f$ lies in the kernel, division by the monic polynomial gives $f = q \cdot (T^p - vs_i) + r$ with $\deg r < p$ and $r(t') = 0$, so $r = 0$. So $R' = R_E[t']$ is free of rank $p$ over $R_E$, and it is integral over $R_E$. Also $R'/\mathfrak{m}R' \cong \kappa[T]/(T^p - \bar v\bar s_i) = \kappa[T]/(T^p)$, because $s_i \in \mathfrak{m}$. This ring is local. Each maximal ideal of $R'$ lies over $\mathfrak{m}$, because $R'$ is integral over $R_E$. So $R'$ is local, with the maximal ideal $\mathfrak{n} = (\mathfrak{m}, t') = (\{s_j : j \ne i\}, t')$, because $s_i = v^{-1}t'^p$. The ring $R'$ is integral over $R_E$, so $\dim R' = \dim R_E = d$. The ideal $\mathfrak{n}$ has $d$ generators, so $R'$ is regular with the regular system of parameters $\{s_j : j \ne i\} \cup \{t'\}$. Write $R_E = C_{\mathfrak{q}}$ with $C$ a finitely generated $k$-algebra. Then $R'$ is the localization of $C[t']$ at the set $C \setminus \mathfrak{q}$, and it is local, so $R' = C[t']_{\mathfrak{n} \cap C[t']}$ is essentially of finite type over $k$. Its fraction field is $E(t') = G$. Also $\nu(t') = \nu(s_i)/p > 0$, so $R' \subseteq \mathcal{O}_G$ and $\mathfrak{n} \subseteq \mathfrak{m}_G$. The ideal $\mathfrak{m}_G \cap R'$ is proper and contains the maximal ideal $\mathfrak{n}$, so it is $\mathfrak{n}$, and $\nu$ dominates $R'$. Put $D' = (D_E \setminus \{s_i\}) \cup \{t'\}$. Then $(R', D')$ is a state of $G$.

Step 2: monomials go up. Both $R_E$ and $R'$ are dominated by $\nu$, so $R_E^\times \subseteq R'^\times$ (rule (D)). The element $s_i = v^{-1}t'^p$ is a monomial of $(R', D')$. So each monomial of $(R_E, D_E)$ is a monomial of $(R', D')$, and divisibility in $R_E$ gives divisibility in $R'$.

Step 3: each $g(z)$ with $g \in Z$ is a monomial of $(R', D')$. Put $b_j = g^{[j]}(c)\mu^j$. Then $b_0 = g(c) \ne 0$, and $\nu(b_j) \ge \nu(b_0)$ for $b_j \ne 0$ (Lemma 9.72.9, part 3). The elements $b_j$ and $b_0$ of $\Sigma_E$ are comparable in $R_E$, so $b_j/b_0 \in R_E$ by rule (C). By Lemma 9.72.9, part 2, and $t = s^\varepsilon t'$,
$$g(z) = b_0\Big(1 + \sum_{1 \le j < p}\frac{b_j}{b_0}\,s^{j\varepsilon}t'^j\Big).$$
The bracket lies in $1 + \mathfrak{n} \subseteq R'^\times$, because $\varepsilon \ge 0$ and $t' \in \mathfrak{n}$. So $g(z)$ is $b_0$, a monomial of $(R_E, D_E)$ and hence of $(R', D')$, times a unit.

Step 4: M($G$). The case $Z = \{1\}$ of Steps 0 and 1 gives a state of $G$. Let $(A_0, D_0)$ be a state of $G$, and let $\Sigma \subseteq G^\times$ be finite. Write $A_0 = B_{\mathfrak{q}_0}$ with $B = k[g_1, \dots, g_l]$ and nonzero $g_j \in A_0$. Since $G = E[z]$ and $[G : E] = p$, each element of $G$ is $a(z)$ for exactly one $a \in E[Y]$ with $\deg a < p$. Let $Z$ consist of $1$ and the polynomials $a$ for the elements of $\{g_j\} \cup D_0 \cup \Sigma$. Take $(\mu, c)$, $(R_E, D_E)$ and $i$ for this $Z$ by (T), and $(R', D')$ by Steps 0 and 1.

- By Step 3, each such element $a(z)$ is $a(c) \in \Sigma_E$ times a unit of $R'$. So the elements of $D_0$ and of $\Sigma$ are monomials of $(R', D')$.
- For $g_j = a(z)$ we have $\nu(a(c)) = \nu(g_j) \ge 0$, and $a(c)$ is comparable with $1$ in $R_E$, so $a(c) \in R_E$ by rule (C). Hence $g_j \in R'$ and $B \subseteq R'$. The elements of $B \setminus \mathfrak{q}_0$ are units of $A_0$, so they have the value $0$, and they are units of $R'$ by rule (U). So $A_0 \subseteq R'$, and $(R', D')$ is later than $(A_0, D_0)$.
- For $\sigma = a(z)$ and $\sigma' = a'(z)$ in $\Sigma$, the elements $a(c)$ and $a'(c)$ are comparable in $R_E$, hence in $R'$ (Step 2). So $\sigma$ and $\sigma'$ are comparable in $R'$, and $\Sigma$ is totally ordered by divisibility in $R'$.

So M($G$) holds under (T).

Under (T'), Step 0 gives $\gamma \ge 0$ in the same way, and we put $\varepsilon = \gamma/p \ge 0$ and $t' = t/s^\varepsilon$, so that $t'^p = v$ is a unit. Then $R' = R_E[t'] \cong R_E[T]/(T^p - v)$ has the fibre $\kappa[T]/(T^p - \bar v)$. This is a field, because $T^p - \bar v$ is irreducible over $\kappa$ when $\bar v \notin \kappa^p$. So $R'$ is local with the maximal ideal $\mathfrak{m}R'$, it is regular with the parameters $s_1, \dots, s_d$, it is dominated by $\nu$ because $\nu(t') = 0$, and $(R', D_E)$ is a state of $G$. In Step 3 the bracket lies in $R'$ and has the value $\nu(g(z)) - \nu(g(c)) = 0$, so it is a unit by rule (U). The rest is unchanged. $\square$

Since $G = E[z]$, no denominators occur in Step 4. So the products of Step 5 of the proof of Proposition 3.45.10 are not needed here. Condition (T') never applies when $\kappa_G$ is algebraic over $k$ and $k$ is perfect: then $\kappa \subseteq \kappa_G$ is algebraic over the perfect field $k$, so it is perfect, and $\bar v \in \kappa^p$. In particular (T') never applies on the data of Target T5, where $\kappa_F = k$ (Lemma 9.1.2, part 2). Exercise 4 shows why $a_t$ must lie in the totally ordered set of (i).

The value group shows where (ii) can hold. For a state $(R_E, D_E)$ as in (i), let $\Delta \subseteq \Gamma_E = \nu(E^\times)$ be the subgroup generated by the values $\nu(s_1), \dots, \nu(s_r)$.

**Proposition 9.72.11 (the obstruction to (T) and the improvement step).** Let $(E, z, G)$ be a dense step, let $(\mu, c)$ be a Taylor center for some $Z$, and let $(R_E, D_E)$ be a state of $E$ with property (i) of Theorem 9.72.10, with residue field $\kappa$.

1. If (ii) holds with the index $i$, then $\nu(s_i) \in p\Gamma_E$.
2. If $\nu(s_1), \dots, \nu(s_r)$ are linearly independent over $\mathbb{Z}$ and $\Delta \cap p\Gamma_E = p\Delta$, then $\gamma \equiv 0 \pmod p$, and (ii) fails at this state.
3. Let $\gamma = p\delta$ with $\delta \in \mathbb{Z}^r$, and let $\kappa$ be perfect. Choose $w \in R_E^\times$ with $\bar w^p = \bar v$, and put $c_1 = c + \mu ws^\delta \in E$. Then $\nu(z - c_1) > \nu(z - c)$.
4. On the data of Target T5, $\kappa = k$ is perfect. If (ii) holds at a state, then some $\nu(s_i)$ lies in $p\Gamma$. If the values $\nu(s_j)$ are linearly independent and generate a subgroup $\Delta$ with $\Delta \cap p\Gamma = p\Delta$, for example a basis of $\Gamma$, then (ii) fails, and part 3 gives a strictly better center.
5. In Example 3.45.14, with $E = k(u, w^p)$ and $G = k(u, w)$, each state of $E$ with $D_E \subseteq \{u\}$ has $\Delta = \Gamma$ or $\Delta = 0$, and both are $p$-pure in $\Gamma$. So (ii) fails at these states, although M($G$) holds.

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean. Part 4 omits a remark of the notes on monomial transformations, as the report allows, and part 5 has the precise form $\Delta = \Gamma$ or $\Delta = 0$ that the report gives.

*Proof.* (1) By Step 1 of the proof of Theorem 9.72.10, $\nu(s_i) = p\nu(t') - \nu(v) = p\nu(t')$, and $\nu(t') \in \nu(G^\times) = \Gamma_E$ (Proposition 9.72.6, part 1).

(2) We have $\nu(a_t) = p\nu(t) \in p\Gamma_E$, and $\nu(a_t) = \sum_j\gamma_j\nu(s_j) \in \Delta$. So $\nu(a_t) \in p\Delta$, and the independence of the values gives $\gamma \in p\mathbb{Z}^r$. Then $\gamma \not\equiv e_i$ for each $i$.

(3) Since $\bar v \ne 0$ and $\kappa$ is perfect, $\bar w$ exists and is not $0$, and any lift $w \in R_E$ is a unit. Then $(t - ws^\delta)^p = a_t - w^ps^{p\delta} = (v - w^p)s^{p\delta}$ with $v - w^p \in \mathfrak{m}$, so $\nu(v - w^p) > 0$. Hence $\nu((t - ws^\delta)^p) > \nu(s^{p\delta}) = \nu(a_t) = p\nu(t)$, and $\nu(t - ws^\delta) > \nu(t)$. Since $z - c_1 = \mu(t - ws^\delta)$ and $z - c = \mu t$, the claim follows.

(4) By Lemma 9.1.2, part 2, the residue field of $F$ is $k$. The ring $R_E$ contains $k$ and is dominated by $\nu$, so $k \subseteq \kappa \subseteq k$. The rest is parts 1, 2 and 3. If the values $\nu(s_j)$ form a basis of $\Gamma$, then $\Delta = \Gamma$ and $\Delta \cap p\Gamma = p\Delta$.

(5) The value group is $\Gamma = \mathbb{Z}$ with $\nu(u) = 1$. If $D_E = \emptyset$, then $\Delta = 0$ and (ii) has no index $i$. If $D_E = \{u\}$, then $\Delta = \Gamma$ and part 2 applies. M($G$) holds by Theorem 3.45.12 with the base $k(u)$, as Section 3.45 notes after Question 3.45.16. $\square$

So (T) is not necessary for M($G$) at a given state. Since $\operatorname{dist}(z, E) = \infty$ (Proposition 9.72.6, part 3), the distance does not stop the improvement of part 3. This is where the dense case differs from the defect steps of finite distance in Sections 9.25 and 9.27.

**Question 9.72.12 (the improvement loop).** Let $(E, z, G)$ be a dense step with M($E$), and with $\kappa_E$ perfect.

1. Start with a Taylor center, take a state with property (i) by M($E$), and test (ii). If $\gamma \equiv 0 \pmod p$, improve the center by Proposition 9.72.11, part 3, and repeat. Does this loop stop, for each $Z$, at a state where (ii) holds?
2. Is (T) necessary for M($G$): does M($G$) imply that (T) holds?
3. In Example 3.45.14, does (T) hold at some states of $E$ other than those of Proposition 9.72.11, part 5?

Status: open. It is the open part of the q34516 research notes, and the referee report on them added items 2 and 3. Part 1 is ambiguous. In its universal reading it has answer no (Proposition 9.78.8), and its existential reading is (T) itself. Part 3 has answer yes (Corollary 9.78.10). Part 2 is open.

### Part E. The ladder fields on (O)

On a field of (O) with a derivation that is not continuous, the fields $P_{i, n}$ form a tower of dense steps that ends at $F$. We show that they always carry data of T5-R, and we use them in both directions: towards M on (O1-bi, disc), and towards a negative answer on the deficient fields that are not bi-closed. Section 9.47 does not help here: none of its statements concludes M for a field of (O) or for $P_2$. Note a clash of labels: in Theorem 9.47.7 and Corollary 9.47.9 the label "(O1)" names the obstruction (O1) of Question 9.6.18, and not the class (O1) of Section 9.46.

**Proposition 9.72.13 (the ladders).** Let $F$ lie in (O).

1. For each $n \ge 1$, $(x, t_1, t_2^{p^n})$ are data of T5-R for $P_{2, n}$, and $(x, t_1^{p^n}, t_2)$ are data of T5-R for $P_{1, n}$. If $P_{i, n}$ does not lie in (O) for these data, then M($P_{i, n}$) holds.
2. Let $\partial_i$ be not continuous, with $i \in \{1, 2\}$, and let $n \ge 1$. Then:
   - (a) $P_{i, n}$ is dense in $F$, $\hat P_{i, n} = \hat F$, (C) fails for $P_{i, n}$, and $P_{i, n}$ has deficient $p$-degree;
   - (b) $P_{i, n} \notin \mathcal H(F)$;
   - (c) $F$ is reached from $P_{i, n}$ by the $n$ dense steps $(P_{i, j+1}, t_i^{p^j}, P_{i, j})$ with $0 \le j < n$;
   - (d) if $F$ is bi-closed and $P_{i, n}$ lies in (O), then $P_{i, n}$ lies in (O1-bi, disc), for the data of part 1.
3. Let $\partial_i$ be not continuous. If Question 3.45.16 has a positive answer and $P_{i, n}$ is not in (O) for some $n \ge 1$, then M($F$) holds. More generally, a positive answer and M($E'$) for the base $E'$ of a dense step whose top lies in $\mathcal H(F)$ give M($F$). Such steps exist for each field of $\mathcal H(F)$, by Proposition 9.72.3, part 4.

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean. The ladder for $\partial_1$ on (O1-K), with its data of T5-R, its density, the bi-closed case and the route through a positive answer, is in the o1k research notes. This proposition adds the ladder for $\partial_2$ and covers all of (O1-bi, disc).

*Proof.* (1) We check Definition 9.1.1 and $\lambda_2 < \infty$ for $P_{2, n}$. Its valuation is the restriction of $\nu$, of rank one and trivial on $k$. The coordinates $x$ and the field $E = K_0(t_1)$ are those of $F$, so $t_1$ is transcendental over $K_0$ and $E$ is immediate over $K_0$. The element $t_2^{p^n}$ is transcendental over $E$, because $t_2$ is. The field $P_{2, n} = E(t_2^{p^n})$ lies between $E$ and $F$, and $F$ is immediate over $E$, so $P_{2, n}$ is immediate over $E$: its value group and residue field lie between those of $E$ and $F$, which are equal. Now suppose that $\sup\nu(t_2^{p^n} - E) = \infty$. Then $t_2^{p^n} \in L_{t_1}$, so $t_2$ is algebraic over $L_{t_1}$, and $F = E(t_2)$ is algebraic over $L_{t_1}$. By Theorem 9.10.16, part 3, $t_1 \notin \operatorname{cl}(\emptyset)$, and $F$ is algebraic over no $L_u$ with $u \in \hat F \setminus \operatorname{cl}(\emptyset)$. This is a contradiction. For $P_{1, n}$: the field $K_0(t_1^{p^n})$ lies between $K_0$ and $E$, so it is immediate over $K_0$, and $t_1^{p^n}$ is transcendental over $K_0$. The element $t_2$ is transcendental over $K_0(t_1)$, hence over $K_0(t_1^{p^n})$. The field $P_{1, n}$ lies between $K_0(t_1^{p^n})$ and $F$, and both have the value group $\Gamma$ and the residue field $k$ (Lemma 9.1.2, parts 2 and 4), so $P_{1, n}$ is immediate over $K_0(t_1^{p^n})$. Finally $\sup\nu(t_2 - K_0(t_1^{p^n})) \le \sup\nu(t_2 - E) = \lambda_2 < \infty$. The last claim of part 1 is the proof of Theorem 9.46.5, part 1, which shows that M holds for each field of the data of T5-R that does not lie in (O).

(2)(a) Put $j = 3 - i$. For $i = 2$ the density is Remark 9.62.2, part 2. In general we show by induction on $n \ge 0$ that $P_{i, n}$ is dense in $F$; for $n = 0$ this is clear. By Lemma 9.11.11, part 1, $t_i \in \hat F^p(x, t_j)$. The $p^n$-th power gives
$$t_i^{p^n} \in \hat F^{p^{n+1}}(x^{p^n}, t_j^{p^n}).$$
The field on the right is finite over the complete field $\hat F^{p^{n+1}}$, so it is closed. The field $F^{p^{n+1}} = k(x^{p^{n+1}}, t_1^{p^{n+1}}, t_2^{p^{n+1}})$ is dense in $\hat F^{p^{n+1}}$, and it lies in $P_{i, n+1}$, since $k$ is perfect. Also $x^{p^n}, t_j^{p^n} \in P_{i, n+1}$. So the field on the right lies in the closure of $P_{i, n+1}$, and so does $t_i^{p^n}$. Hence $P_{i, n} = P_{i, n+1}(t_i^{p^n})$ lies in the closure of $P_{i, n+1}$, and so does $F$, by the induction hypothesis. So $\hat P_{i, n} = \hat F$. By Corollary 9.10.10, part 1, (C) for $P_{i, n}$ means $\hat P_{i, n} = L_V$ for some $V$, which is (C) for $F$, and (C) fails for $F$. The $p$-degree of $\hat P_{i, n} = \hat F$ is at most $p^{m+1}$ by Lemma 9.11.11, part 2.

(b) The extension $P_{i, n}^h/P_{i, n}$ is separable algebraic. The element $t_i^{p^{n-1}}$ is purely inseparable over $P_{i, n}$ and not in $P_{i, n}$, so it is not in $P_{i, n}^h$. So $F \not\subseteq P_{i, n}^h$. For $P_2$ this is Exercise 7 of Section 9.62.

(c) Put $y = t_i^{p^j}$. The field $P_{i, j}$ is $K_0(t_{3-i})(y)$, with $y$ transcendental over $K_0(t_{3-i})$, and $P_{i, j+1} = K_0(t_{3-i})(y^p)$. So $P_{i, j} = P_{i, j+1}(y)$, $y^p \in P_{i, j+1}$ and $y \notin P_{i, j+1}$. The field $P_{i, j+1}$ is dense in $F$ by (a), hence dense in $P_{i, j}$ (Lemma 3.45.5, part 3), and $P_{i, j}$ is a valued function field of rank one over $k$ (Lemma 9.1.2, part 4).

(d) Let $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$. Since $K_0(t)^{ac} = K_0(t^{p^n})^{ac}$, we have $\operatorname{cl}(t) = \operatorname{cl}(t^{p^n})$ for $t = t_1, t_2$. So $P_{i, n} \subseteq F$ lies in the closures of both of its generators, and its data are bi-closed. By (a) it has deficient $p$-degree, so some derivation of $P_{i, n}$ for its data is not continuous (Lemma 9.11.11, part 2). If $P_{i, n}$ lies in (O), it lies in (O1-bi, disc).

(3) By part 1, M($P_{i, n}$) holds. A positive answer, applied $n$ times along the tower of (2)(c), gives M($P_{i, n-1}$), ..., M($P_{i, 0}$) = M($F$). For the general claim, let $(E', z, G)$ be a dense step with $G \in \mathcal H(F)$ and M($E'$). A positive answer gives M($G$). The field $F \subseteq G^h$ is finitely generated and algebraic over $G$, so it is finite over $G$, and Lemma 3.45.8 gives M($F$). $\square$

So on (O1-bi, disc) Question 3.45.16 is a live route. If all $P_{i, n}$ lie in (O), then by (2)(d) they are again fields of (O1-bi, disc), with the same completion $\hat F$. Then M($P_{i, n}$) is again an instance of (N2-disc), and the route does not close by itself.

**Corollary 9.72.14 (a test for a negative answer).** Let $F$ lie in (O) with deficient $p$-degree, and let its data be not bi-closed. Then $F$ lies in exactly one of $\operatorname{cl}(t_1)$ and $\operatorname{cl}(t_2)$, and after the swap $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$. Then:

1. $\partial_2$ is continuous and $\partial_1$ is not. $F$ lies in (O1-K) or in (O1-W, disc), and M($F$) fails.
2. For each $n \ge 1$, $P_{1, n}$ is dense in $F$, it carries the data $(x, t_1^{p^n}, t_2)$ of T5-R, these data are not bi-closed, and $F$ is reached from $P_{1, n}$ by $n$ dense steps.
3. Let $E' \subseteq F$ be dense in $F$, with $k \subseteq E'$, $F/E'$ purely inseparable and M($E'$). Then Question 3.45.16 has a negative answer, and one of the steps of a tower of dense steps from $E'$ to $F$ is a counterexample. This applies in particular when $P_{1, n}$ is not in (O) for some $n \ge 1$.
4. So a positive answer implies that M($E'$) fails for each $E'$ as in part 3. In particular each $P_{1, n}$ lies in (O), and in (O1-K) or (O1-W, disc) for its data, and not in (O1-bi).

Status: a result of this project from the q34516 research notes, checked by the referee report on them. Not in Lean. The case $F \in$ (O1-K) of part 3 is in the o1k research notes. This corollary extends it to (O1-W, disc).

*Proof.* Some $\partial_i$ is not continuous (Lemma 9.11.11, part 2), so $F \subseteq \operatorname{cl}(t_{3-i})$ (Theorem 9.12.2, part 3). The data are not bi-closed, so $F$ does not lie in both closures. After the swap, $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$.

(1) If $\partial_2$ were not continuous, Theorem 9.12.2, part 3, would give $F \subseteq \operatorname{cl}(t_1)$. So $\partial_2$ is continuous, and $\partial_1$ is not. Also $\tau(F) = 1$ (Theorem 9.12.2, part 3), so $F$ lies in (O1), that is, in (O1-K) or (O1-W). In (O1-W) the derivation $\partial_1$ is not continuous, so $F$ lies in (O1-W, disc). M($F$) fails by Corollary 9.46.4, part 2.

(2) Proposition 9.72.13, parts 1 and 2, with $i = 1$, give the density, the data and the tower. If the data of $P_{1, n}$ were bi-closed, then $P_{1, n} \subseteq \operatorname{cl}(t_1^{p^n}) = \operatorname{cl}(t_1)$, so $t_2 \in \operatorname{cl}(t_1)$. The field $\operatorname{cl}(t_1)$ is algebraically closed and contains $K_0(t_1)$ (Lemma 9.8.2, part 1), so it would contain $F$, which is false.

(3) The extension $F/E'$ is purely inseparable and finitely generated, so it is finite. We build a tower $E' = B_0 \subset B_1 \subset \dots \subset B_r = F$. If $B_l \ne F$, take $y \in F \setminus B_l$, let $e \ge 1$ be least with $y^{p^e} \in B_l$, and put $z_l = y^{p^{e-1}}$ and $B_{l+1} = B_l(z_l)$. Then $z_l^p \in B_l$ and $z_l \notin B_l$. The degrees grow, so the tower reaches $F$. Each $B_l$ contains $E'$, so it is dense in $F$ and in $B_{l+1}$ (Lemma 3.45.5, part 3), and each $B_{l+1}$ is a valued function field of rank one over $k$. So each $(B_l, z_l, B_{l+1})$ is a dense step. M($B_0$) holds and M($B_r$) fails by part 1. Let $l$ be the largest index with M($B_l$). Then $l < r$, and $(B_l, z_l, B_{l+1})$ has M at the base and not at the top. If $P_{1, n}$ is not in (O), then M($P_{1, n}$) holds by Proposition 9.72.13, part 1, and $E' = P_{1, n}$ is such a field.

(4) The first claim is the contrapositive of part 3. So each $P_{1, n}$ lies in (O). It has deficient $p$-degree by part 2 and Proposition 9.72.13, part 2, its data are not bi-closed, and $P_{1, n} \subseteq F \subseteq \operatorname{cl}(t_2)$. Part 1, applied to $P_{1, n}$ with its data and without a swap, places it in (O1-K) or (O1-W, disc). $\square$

Each counterexample that part 3 produces from some $P_{1, n}$ not in (O) has its top at some $P_{1, j}$ with $j < n$. Since M fails at that top, it lies in (O) by Proposition 9.72.13, part 1, and part 1 of the corollary places it in (O1-K) or (O1-W, disc) for the data $(x, t_1^{p^j}, t_2)$. For a general dense base $E'$ the intermediate tops need not carry data of Target T5 in any given coordinates, so we claim nothing about them.

**Remark 9.72.15 (Question 3.45.16 in the proof tree of Target T5).** We collect what Parts B and E say about the role of the question for M on (O).

1. Full $p$-degree. These are the fields of (O2) and, after the swap, the fields of (O1-W) on which both derivations are continuous (Corollary 9.12.3, part 4). M fails on each such field whose data are not bi-closed (Corollary 9.46.4, part 2), in particular on (O2). So for M only (O1-bi, cont) matters, that is, (N2-cont). There Question 3.45.16 is not a route, even with a positive answer added as a tool (Corollary 9.72.4). (N2-cont) needs a tool outside the list of Proposition 9.62.6. Proposition 3.60.17 is the one listed candidate that nobody has checked on (O) (Section 9.62, What stays open, item 7).
2. (O1-bi, disc), that is, (N2-disc). Question 3.45.16 is a live route: a positive answer and one ladder field $P_{i, n}$ outside (O) give M($F$) (Proposition 9.72.13, part 3). If all ladder fields lie in (O), the route is self-similar. So (N2-disc) and (N2-cont) do not have the same status for the question.
3. The deficient fields that are not bi-closed, (O1-K) and (O1-W, disc). M fails there (Corollary 9.46.3). The question enters only negatively: one ladder field $P_{1, n}$ outside (O) refutes a positive answer (Corollary 9.72.14).
4. Under FIN at $k(x, t_1)$ and at $k(x, t_2)$, Theorem 9.46.5, part 4, for both orders of $t_1$ and $t_2$, Theorem 9.62.12, part 4, and Corollary 9.72.5 say that the deficient part of (O) is empty. This holds for the fields with $\delta = 1$ with no outside input: on such a field FIN fails at $k(x, t_2)$ or at $k(x, t_1)$ (Corollary 9.15.18, parts 1 and 2, which hold at $\delta = 1$ by Corollary 9.103.11 with Corollary 9.101.7, part 1). It is open at $\delta = 2$, because Section 9.104 refutes the direction of [KT18, Lemma 2.4] (b) that the old proofs used. So under FIN each field of (O) has full $p$-degree or $\delta = 2$. On the fields of full $p$-degree Question 3.45.16 gives nothing to Target T5. This is relative to the tools of Proposition 9.62.6 with a positive answer to Question 3.45.16 added. Proposition 3.60.17 is not in that list (Section 9.62, What stays open, item 7), and we do not check it here.
5. The step $K_0(t_1^q, t_2) \subset F$ on (O2) is not dense (Proposition 9.27.28), so Question 3.45.16 does not cover it. The candidate of The next step of Section 9.27 is the relevant tool there.

So Question 3.45.16 matters for Target T5 only on (O1-bi, disc), as a route to M, and on (O1-K) and (O1-W, disc), as a test for a negative answer.

Status: a remark of this project from the q34516 research notes, checked by the referee report on them. Item 4 has the qualification that the report asks for. Its claim under FIN holds at $\delta = 1$ and is open at $\delta = 2$ (Section 9.104). Not in Lean.

### What stays open

1. Question 3.45.16 itself, in general and on (O1-bi, disc) for the steps $(P_{i, n+1}, t_i^{p^n}, P_{i, n})$.
2. Whether $P_{2, n}$ (or $P_{1, n}$) lies in (O) for some $n$, or for all $n$, when $F$ lies in (O1-bi, disc). Theorem 9.78.6 splits (O1-bi, disc) by this question into EXIT and STAY.
3. Question 9.72.12, part 2: whether (T) is necessary for M of the top. Parts 1 and 3 are answered in Section 9.78 (Proposition 9.78.8 and Corollary 9.78.10).
4. A counterexample on (O1-K) or (O1-W, disc) through Corollary 9.72.14. No field of these classes is known.
5. Whether Proposition 3.60.17 can conclude M for a field of $\mathcal H(F)$ (Section 9.62, What stays open, item 7).

### Exercises

1. Let $k$ be perfect, and let $E = k(u)$ with the $u$-adic valuation. Show that $E$ is not the base of a dense step, that is, $E \cap \hat E^p = E^p$. Show also that $E$ is not a dense top. *Hint:* $\hat E = k((u))$ and $\hat E^p = k((u^p))$. Write $f \in E$ as $\sum_{i < p}f_i^pu^i$ with $f_i \in E$, and use the same decomposition of $k((u))$ over $k((u^p))$. For the second claim use Proposition 9.72.2, part 3.
2. In Example 3.45.14, show directly that $\mathfrak{m}_E\mathcal{O}_G = \mathfrak{m}_G$, and conclude that $\mathcal{O}_G$ is not a finitely generated $\mathcal{O}_E$-module. *Hint:* $u \in E$ has the value $1$, and $\nu(G^\times) = \mathbb{Z}$.
3. Let $(E, z, G)$ be a dense step. Show that $G \not\subseteq E^h$, so that Lemma 3.45.8 never moves M from $E$ to $G$. *Hint:* $E^h/E$ is separable algebraic, and $z$ is purely inseparable over $E$.
4. Let $p = 2$, let $D_E = \{s_1, s_2\}$, and let $a_t = s_1^2/s_2$ with $\nu(a_t) > 0$. Show that $\gamma = (2, -1) \equiv e_2 \pmod 2$, that $\varepsilon = (1, -1)$, and that $t' = ts_2/s_1$ has $t'^2 = s_2$. Show that the bracket in Step 3 of the proof of Theorem 9.72.10 contains the term $(b_1/b_0)(s_1/s_2)t'$, and that $s_1/s_2 \notin R_E$. Explain why property (i) puts $a_t$ into the totally ordered set. *Hint:* with $a_t$ comparable with $1$, Step 0 gives $\gamma \ge 0$.
5. Let $k$ be perfect. In Example 3.45.14, show that $G$ is not dense in $E^{1/p}$. *Hint:* $u^{1/p} \in E^{1/p}$, and $\hat G = k((u))$ is not perfect; use Proposition 9.72.7, part 3.
6. Assume the data of T5-R with full $p$-degree. Use Proposition 9.72.2, part 1, to show that $P_1$ and $P_2$ are not dense in $F$, and compare with Remark 9.62.2, part 1. *Hint:* $F^p \subseteq P_i$ and $[F : P_i] = p$.
7. Let $t \in \mathbb{M}$ be transcendental over $K_0$, and let $n \ge 1$. Show that $\operatorname{cl}(t^{p^n}) = \operatorname{cl}(t)$. Let $P_{1, n}$ be dense in $F$. Show that the data $(x, t_1^{p^n}, t_2)$ of $P_{1, n}$ are bi-closed if and only if the data of $F$ are bi-closed. *Hint:* $K_0(t)^{ac} = K_0(t^{p^n})^{ac}$, and $\operatorname{cl}(S)$ is complete, so it contains the closure of each of its subfields.

### What this section does not prove

1. It does not answer Question 3.45.16, in general or on (O1-bi, disc).
2. It does not prove that M fails on (O1-bi, cont), and it does not prove that M holds there. It shows only that a positive answer to Question 3.45.16 does not help there, relative to the tools of Proposition 9.62.6.
3. It says nothing about Proposition 3.60.17 as a tool on (O).
4. It does not decide whether the ladder fields $P_{i, n}$ lie in (O), and it constructs no field of (O).
5. It gives no counterexample to Question 3.45.16, and no dense step on (O) is known.
6. It does not prove M on any field of (O). Target T5 stays open.

### The next step

The test on Example 3.45.14 is done: (T) holds there (Corollary 9.78.10), but by a mechanism that is absent when (C) fails (Proposition 9.78.11). The test on examples of rank one with a value group of rational rank at least $2$ remains. It tests whether (T) can hold at some state where M of the top is known by another route, and so whether Theorem 9.72.10 can give new cases. A second step is to decide, for a field of (O1-bi, disc), whether some $P_{i, n}$ lies outside (O). By Proposition 9.72.13 this would reduce M($F$) to Question 3.45.16, or to the condition (T|M) of Definition 9.78.1, at the steps below the rung (Theorem 9.78.6).

### Status

- Lemmas 9.72.1 and 9.72.9, Propositions 9.72.2, 9.72.3, 9.72.6, 9.72.7, 9.72.8, 9.72.11 and 9.72.13, Corollaries 9.72.4, 9.72.5 and 9.72.14, Theorem 9.72.10 and Remark 9.72.15 are results of this project from the q34516 research notes, checked by the referee report on them. Question 9.72.12 is the open part of the same notes, with two items from the report.
- The section applies every repair of the report: $a_t$ in the totally ordered set of (i) in Theorem 9.72.10, also for (T'); the remark on (T') for residue fields algebraic over $k$; the citation in Proposition 9.72.6, part 5; the bound $[\hat F : \hat F^p] \ge p^m \ge p$ in Proposition 9.72.7, part 3, and the bound on $m$ in the remark after Proposition 9.72.8; the wording of the cases in the proof of Corollary 9.72.5; the restricted remark after Corollary 9.72.14; the credit to the o1k research notes in Proposition 9.72.13 and Corollary 9.72.14; the qualification in Remark 9.72.15, item 4; and the corrected list of places for the edits in other sections. The optional repair of Proposition 9.72.11, parts 4 and 5, is applied too.
- The ladder for $\partial_1$ on (O1-K) and the test for a negative answer on (O1-K) are in the o1k research notes, checked by the referee report on them. Proposition 9.72.13 and Corollary 9.72.14 state them in full, together with the extensions of this section.
- The report found that the clause "except through Question 3.45.16" in Sections 9.46 and 9.62 and in the introduction of this chapter never applies at full $p$-degree, and that Sections 9.18 and 9.27 pointed to the question for a step that is not dense. These sentences were true or harmless, and no proof used them. We corrected them in place, and we added pointers in Sections 3.45, 9.48 and 9.62.
- Left out: the readings of the literature that the notes mark as heuristic, on the types of steps in recent work on defect extensions and on counterexamples to local monomialization. The handbook has not checked them. Also left out: the class of steps in Setting H through Proposition 3.60.17, which the report did not check (Section 9.62, What stays open, item 7).
- Remark 9.72.15, item 4, holds at $\delta = 1$ with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). It is open at $\delta = 2$, because Section 9.104 refutes the direction of [KT18, Lemma 2.4] (b) that its old proof used.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. A dense purely inseparable step lowers the $p$-degree of the completion below the $p$-degree of the field. So such steps end only where a derivation is not continuous. On (O) this splits the role of Question 3.45.16: it is no help at full $p$-degree, a route to M on (O1-bi, disc), and a test for a negative answer on the deficient fields that are not bi-closed.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5, through Theorem 2.7.7, for comparison after Proposition 9.72.8.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used: the notion of dependence, through Definition 9.25.3, for comparison after Proposition 9.72.6.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases and MacLane's criterion) in Propositions 9.72.2 and 9.72.8, Theorem 14.2 (regular systems of parameters) and Theorem 20.3 (a regular local ring is a UFD) in Theorem 9.72.10.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Used: Lemma 2.4, through Theorems 9.46.5 and 9.62.12, in Remark 9.72.15, item 4. We have not checked the proof of Lemma 2.4. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Used: Theorem 1.3.2, through Theorem 2.7.15, for comparison after Proposition 9.72.7.
