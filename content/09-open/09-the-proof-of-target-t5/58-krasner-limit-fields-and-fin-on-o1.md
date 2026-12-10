---
title: "Krasner limit fields and FIN on (O1)"
nodes: []
sources: [Kuh-book, Lan02, Du, KT18, Ax70]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Krasner limit fields and FIN on (O1)

Section 9.11 splits the open class (O) into three parts: (O2), (O1-K) and (O1-W). Question 9.11.19 asks whether (O1-K) is empty. The only fields of the right shape that we know how to build are Krasner limit fields. Over a base $N(U)$ with an infinite tower of finite separable immediate extensions, Proposition 9.5.11 builds a limit $t$ of Krasner approximants, and Proposition 9.16.24, part 3, shows that $t$ is Krasner approximable and transcendental over the completion of the base. The remark after Proposition 9.16.24 named three things that the construction does not control: condition (C), cell 4 and the datum of Theorem 9.4.6.

This section removes the first of the three. The key is a short argument on $p$-degrees (Theorem 9.58.2). If $t_i$ lies in $\hat F^p(x, t_{3-i})$ and (C) holds, then $t_{3-i}$ is not in $\hat F^p(x)$, so by Theorem 9.11.3, part 3, the completion $\hat F$ is finite and separable over $L_{t_{3-i}}$, and $t_i$ is algebraic over $L_{t_{3-i}}$. A Krasner limit lies in $\hat F^p$ of the other generator, because the separable elements over a completion $L_u$ lie in $\hat F^p(x, u)$ (Lemma 9.58.1). So a Krasner limit that is transcendental over $L_u$ makes (C) fail. This holds for every Krasner limit field (Corollary 9.58.3).

With this, the class (O1-K) has an exact description (Theorem 9.58.6). It is the class of the fields of cell 4 with no datum of Theorem 9.4.6 in which $t_1$ is Krasner approximable and transcendental over $L_{t_2}$. All the other properties of (O1-K) follow from these. In particular FIN fails at $k(x, t_2)$ on each such field, inside or outside (O) (Proposition 9.58.5). The Krasner approximants can be taken in the implicit constant field $A(U)$ (Theorem 9.58.4).

We then build an explicit Krasner limit field that is symmetric in its two generators (Theorem 9.58.7). Over the base of the affine tower of Theorem 9.5.48 we choose the multipliers of Proposition 9.5.11 small enough. Then each generator is a Krasner limit over the completion of the other, the field is bi-closed, (C) fails and FIN fails at both $k(x, t_1)$ and $k(x, t_2)$. Such a field lies in (O) if and only if it lies in cell 4 and has no datum, and then it lies in (O1-K) for both orders and in (O1-bi). A choice of the first exponent of the tower answers part 1 of Question 9.12.10 with yes (Corollary 9.58.8).

The last part compares the results with the Galois bound of Section 9.53. That bound can never prove FIN at $k(x, t_2)$ on (O1) (Proposition 9.58.9). It gives FIN at the one-class bases of Section 9.44 under a hypothesis on defects that is open (Corollary 9.58.10).

The section has five parts. Part A proves the $p$-degree criterion and its consequence for Krasner limit fields. Part B moves the Krasner approximants into $A(U)$ and relates Krasner approximability to FIN. Part C describes (O1-K). Part D builds the symmetric candidate and answers Question 9.12.10, part 1. Part E compares the results with the Galois bound and states what is left.

### Setting

We keep the data of Target T5 with $\lambda_2 < \infty$, that is the data of T5-R, and the notation of Sections 9.8, 9.10, 9.11 and 9.16. So $k$ is algebraically closed of characteristic $p$, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, and $F = k(x, t_1, t_2)$ (Definition 9.1.1). The big field $\mathbb{M}$ is complete and algebraically closed, and $\hat F$ is the closure of $F$ in it. For a set $S$, $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$, and for $u \in \mathbb{M}$, $L_u$ is the closure of $K_0(u)$ (Definition 9.8.1). By Lemma 9.8.2, part 1, each $\operatorname{cl}(S)$ is complete and algebraically closed. Henselizations of subfields of $\hat F$ are taken in $\hat F$. By Theorem 4.2.11, part 1, the henselization of a field inside $\mathbb{M}$ lies in each henselian subfield of $\mathbb{M}$ that contains the field, so it does not depend on the henselian field in which we take it.

The derivations. $\partial_1$ is the derivation of $F$ over $k(x, t_2)$ with $\partial_1t_1 = 1$, and $\partial_2$ is the derivation of $F$ over $k(x, t_1)$ with $\partial_2t_2 = 1$ (Section 9.11). By Lemma 9.11.11, part 1, $\partial_1$ is continuous if and only if $t_1 \notin \hat F^p(x, t_2)$, and $\partial_2$ is continuous if and only if $t_2 \notin \hat F^p(x, t_1)$.

Separable elements and Krasner approximants. For $u \in \hat F$ let $S_{L_u}$ be the set of elements of $\hat F$ that are separable algebraic over $L_u$. It is a field. For a henselian field $K \subseteq \mathbb{M}$ and an element $a$ that is separable algebraic over $K$, let $\kappa_K(a)$ be the largest value $\nu(a - a')$ over the $K$-conjugates $a' \ne a$ of $a$, and put $\kappa_K(a) = -\infty$ if $a \in K$. An element $y \in \mathbb{M}$ is *Krasner approximable over $K$* if there are $a_n \in \mathbb{M}$, separable algebraic over $K$, with $\nu(y - a_n) > \kappa_K(a_n)$ for each $n$ and $\nu(y - a_n) \to \infty$. For $K = L_{t_2}$ this is the definition of Section 9.11. A henselian valuation has a unique extension to each algebraic extension (Theorem 4.2.11, part 4), so each $K$-embedding of an algebraic extension of $K$ into $\mathbb{M}$ preserves $\nu$.

The base fields. Put $U = k(x, t_2)$ and $L = L_{t_2}$. As in Lemma 9.7.3, $N(U) = h(U)$, and $A(U)$ is the set of elements of $F^h$ that are algebraic over $U$. FIN holds at $U$ if $[A(U) : N(U)] < \infty$ (Question 9.7.4). We use the same notation for any field $U = k(x, u)$ with $u \in F^h$. We use these facts of Section 9.16: Fact A (a henselian field $H$ is separably closed in $\hat H$), Fact B (continuity of roots), Lemma 9.16.1, part 2 (linear disjointness), and Theorem 9.16.2 (the separable part of $\hat F$ over $L$). Krasner's lemma is Theorem 4.2.9.

The classes. Condition (C), cell 4, a datum of Theorem 9.4.6 and the class (O) are as in Definition 9.10.15. The classes (O2), (O1-K) and (O1-W) are those of Theorem 9.11.17, with the normalisation $F \subseteq \operatorname{cl}(t_2)$ on the part with $\tau(F) = 1$, and (O1) is the union of (O1-K) and (O1-W). The classes (O1-W, disc) and (O1-W, cont) are the parts of (O1-W) where $\partial_1$ is not continuous and where it is continuous (Section 9.13). The data are *bi-closed* if $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$, and (O1-bi) is the set of fields of (O) whose data are bi-closed. The statements (N1) and (N2) are those of Section 9.46.

### Part A. Separable elements, $p$-th powers and condition (C)

The first lemma says that every separable element over a completion $L_u$ lies in the field $\hat F^p(x, u)$, and that this field is closed. So every limit of such elements lies there too.

**Lemma 9.58.1 (separable elements lie in $\hat F^p(x, u)$).** Assume the data of T5-R, and let $u \in \hat F$.

1. $L_u = L_u^p(x, u)$, and $L_u \subseteq \hat F^p(x, u)$.
2. Each element of $\hat F$ that is separable algebraic over $L_u$ lies in $\hat F^p(x, u)$. So $S_{L_u} \subseteq \hat F^p(x, u)$.
3. The field $\hat F^p(x, u)$ is closed in $\hat F$. So the closure of $S_{L_u}$ lies in $\hat F^p(x, u)$.

Status: a result of this project from the referee report on the fin-o1 research notes. Not in Lean.

This statement is not in Lean.

*Proof.* (1) The first claim is Proposition 9.8.20. The field $L_u$ lies in $\hat F$, because $u \in \hat F$ and $\hat F$ is closed. So $L_u^p \subseteq \hat F^p$, and $L_u = L_u^p(x, u) \subseteq \hat F^p(x, u)$.

(2) Let $a \in \hat F$ be separable algebraic over $L_u$. Then $L_u(a) = L_u(a^p)$. Indeed, $a$ is separable over $L_u(a^p)$, because it is separable over $L_u$, and it is purely inseparable over $L_u(a^p)$, because it is a root of $X^p - a^p$. An element that is both separable and purely inseparable over a field lies in it. Now $a^p \in \hat F^p$, and $L_u \subseteq \hat F^p(x, u)$ by part 1. So $a \in L_u(a^p) \subseteq \hat F^p(x, u)$.

(3) The field $\hat F^p$ is complete. Indeed, let $(b_n^p)$ be a Cauchy sequence in $\hat F^p$. The map $b \mapsto b^p$ multiplies values by $p$, so $(b_n)$ is a Cauchy sequence in $\hat F$, with a limit $b$, and $b_n^p \to b^p \in \hat F^p$. By Theorem 9.11.3, part 1, $\hat F = \hat F^p(x, t_1, t_2)$. Each generator has its $p$-th power in $\hat F^p$, so $\hat F$ is finite over $\hat F^p$, and so is its subfield $\hat F^p(x, u)$. A vector space of finite dimension over a complete field of rank one is complete [Kuh-book]. So $\hat F^p(x, u)$ is complete, hence closed in $\hat F$. $\square$

The main result of the section is the next theorem. Theorem 9.11.3, part 2, says that (C) holds if and only if one generator is algebraic over the completion of the other, when $\lambda_1 < \infty$. The theorem says which generator it must be when one of the derivations is not continuous.

**Theorem 9.58.2 (condition (C) when a generator lies in $\hat F^p$ of the other).** Assume the data of T5-R, let $i \in \{1, 2\}$, and let $t_i \in \hat F^p(x, t_{3-i})$. By Lemma 9.11.11, part 1, this holds if and only if $\partial_i$ is not continuous. It holds in particular if $t_i$ is Krasner approximable over $L_{t_{3-i}}$, or if $t_i$ lies in the closure of $S_{L_{t_{3-i}}}$.

1. If (C) holds, then $t_{3-i} \notin \hat F^p(x)$, the field $\hat F$ is finite and separable over $L_{t_{3-i}}$, and $t_i$ is algebraic over $L_{t_{3-i}}$.
2. Let $t_{3-i} \notin \operatorname{cl}(\emptyset)$. If $t_i$ is algebraic over $L_{t_{3-i}}$, then (C) holds. The hypothesis $t_{3-i} \notin \operatorname{cl}(\emptyset)$ always holds for $i = 1$, and for $i = 2$ it holds if $\lambda_1 < \infty$.
3. If $t_i$ is transcendental over $L_{t_{3-i}}$, then (C) fails. If also $t_i \notin \operatorname{cl}(\emptyset)$, then $t_{3-i}$ is transcendental over $L_{t_i}$.

Status: a result of this project from the referee report on the fin-o1 research notes.

Lean: part 1 with $i = 1$ is in Lean only for the field $F_{ex}$ of the Lean form of Setting 9.71.6: `Singularity.T5ExchangeFailureHahn.FexSetting.criterion_first` (tamnd/singularity-lean#1192). In this form, $\hat F$ is the closure of $F$ in `HahnSeries ℝ k`, (C) is the condition $F \subseteq L_V$ for an element $V \in \hat F$, and "finite" means that $L_{t_2}(\hat F)$ is finite over $L_{t_2}$. The proof takes Theorem 9.11.3, part 3, in the parts that it uses, as the named statement `Singularity.T5ExchangeFailureHahn.CriterionPartThree`, and `Singularity.T5ExchangeFailureHahn.criterionPartThree_holds` proves it. `Singularity.T5Unconditional.ExchangeFailure.criterion_first` (tamnd/singularity-lean#2995) is part 1 with $i = 1$ for $F_{ex}$ with this proof supplied, with no named hypothesis. The general theorem, part 1 with $i = 2$, and parts 2 and 3 are not in Lean.

*Proof.* The sufficient conditions. Let $t_i$ be Krasner approximable over $L_{t_{3-i}}$, with approximants $a_n$. Lemma 9.11.1, with the complete field $N = \hat F$, the field $L_{t_{3-i}}$ and the element $t_i \in \hat F$, gives $a_n \in \hat F$. So $a_n \in S_{L_{t_{3-i}}}$, and $t_i = \lim a_n$ lies in the closure of $S_{L_{t_{3-i}}}$. By Lemma 9.58.1, part 3, with $u = t_{3-i}$, this closure lies in $\hat F^p(x, t_{3-i})$.

(1) Let (C) hold. By Theorem 9.11.3, part 3, some $j \in \{1, 2\}$ has $t_j \notin \hat F^p(x)$, and for such $j$ the field $\hat F$ is finite and separable over $L_{t_j}$. Assume that $t_{3-i} \in \hat F^p(x)$. Then $\hat F^p(x, t_{3-i}) = \hat F^p(x)$, and the hypothesis gives $t_i \in \hat F^p(x)$ too. So no $j$ has $t_j \notin \hat F^p(x)$, a contradiction. So $t_{3-i} \notin \hat F^p(x)$, and Theorem 9.11.3, part 3, with $j = 3 - i$ gives that $\hat F$ is finite and separable over $L_{t_{3-i}}$. The element $t_i$ lies in $\hat F$, so it is algebraic over $L_{t_{3-i}}$.

(2) The field $F = K_0(t_{3-i})(t_i)$ is algebraic over $L_{t_{3-i}}$. Theorem 9.10.9 with $u = t_{3-i}$ gives (C). By Proposition 9.8.6, $t_2 \notin \operatorname{cl}(\emptyset)$, and $t_1 \notin \operatorname{cl}(\emptyset)$ if $\lambda_1 < \infty$.

(3) If $t_i$ is transcendental over $L_{t_{3-i}}$, then (C) fails by part 1. Let also $t_i \notin \operatorname{cl}(\emptyset)$, and assume that $t_{3-i}$ is algebraic over $L_{t_i}$. Then $F = K_0(t_i)(t_{3-i})$ is algebraic over $L_{t_i}$, and Theorem 9.10.9 with $u = t_i$ gives (C), a contradiction. $\square$

The proof of part 1 uses only Theorem 9.11.3, parts 1 and 3, and the hypothesis. It needs no bound on $\lambda_1$. There is a second way to see the contradiction in it. If $t_1, t_2 \in \hat F^p(x)$, then $\hat F = \hat F^p(x)$ by Theorem 9.11.3, part 1, and $[\hat F^p(x) : \hat F^p] = p^m$ because $x$ is $p$-independent (Lemma 9.8.19). But (C) gives $[\hat F : \hat F^p] = p^{m+1}$.

We add three comments on the theorem.

1. Lemma 9.11.11, part 3, says: if (C) holds and $t_i \notin \hat F^p(x)$, then $\partial_{3-i}$ is not continuous. Theorem 9.58.2 is the complementary statement. If $\partial_i$ is not continuous and (C) holds, then the separable side of Theorem 9.11.3, part 3, is the other one, $t_{3-i}$.
2. Theorem 9.11.3, part 2, says that (C) holds if and only if some $t_j$ is algebraic over the completion of the other, when $\lambda_1 < \infty$. Theorem 9.58.2 says which $j$ it must be: $j = i$.
3. The hypothesis $t_i \notin \operatorname{cl}(\emptyset)$ in the second sentence of part 3 can be dropped. For $i = 2$ it holds by Proposition 9.8.6. For $i = 1$, let $t_1 \in \operatorname{cl}(\emptyset)$. Then $L_{t_1} \subseteq \operatorname{cl}(\emptyset)$. The field $\operatorname{cl}(\emptyset)$ is algebraically closed (Lemma 9.8.2, part 1), and $t_2 \notin \operatorname{cl}(\emptyset)$ (Proposition 9.8.6). So $t_2$ is not algebraic over $L_{t_1}$.

Now we apply the theorem to the fields of Proposition 9.5.11. Recall that Proposition 9.5.11 starts from $E = k(x, u)$ with $\operatorname{dist}(u, K_0) < \infty$ and a base $K = N(U)$ that satisfies (IT'), and builds $t$ as the limit of elements $a_n$ with $\nu(t - a_n) > \kappa_K(a_n)$.

**Corollary 9.58.3 (Krasner limit fields fail (C)).** Let $u \in \mathbb{M}$ be transcendental over $K_0$ with $K_0(u)/K_0$ immediate and $\operatorname{dist}(u, K_0) < \infty$, and let $U = k(x, u)$ satisfy (IT') at $N(U)$. Let $F' = k(x, u, t)$ be built as in the proof of Proposition 9.5.11 with $K = N(U)$, so that $F'$ is a field of Proposition 9.16.24, part 3. With $t_1 := u$ and $t_2 := t$ these are data of T5-R, (C) fails for $F'$, and $u$ is transcendental over $L_t$. So $F'$ lies in (O) if and only if $F'$ lies in cell 4 and has no datum of Theorem 9.4.6.

The same holds, with the same proof, for every field of the data of T5-R in which $t_2$ is Krasner approximable and transcendental over $L_{t_1}$.

Status: a result of this project from the referee report on the fin-o1 research notes. Not in Lean.

This statement is not in Lean.

*Proof.* The hypotheses of Proposition 9.5.11 hold with $t_1 = u$ and $\lambda_1 = \operatorname{dist}(u, K_0) < \infty$, and its part 1 gives data of Target T5 with $\lambda_2 < \infty$. So these are data of T5-R. By Proposition 9.16.24, part 3, $t$ is Krasner approximable and transcendental over $L_u$. Theorem 9.58.2 with $i = 2$ applies: its part 3 gives that (C) fails. By Proposition 9.8.6, $t = t_2 \notin \operatorname{cl}(\emptyset)$, so the second sentence of part 3 gives that $u$ is transcendental over $L_t$. The last claim is Definition 9.10.15, because condition 2 there holds. The same proof works for every field of the data of T5-R in which $t_2$ is Krasner approximable and transcendental over $L_{t_1}$. $\square$

So, of the three gaps named after Proposition 9.16.24, condition (C) is closed. Cell 4 and the datum remain.

### Part B. Krasner approximants in the implicit constant field

The definition of Krasner approximable over $L = L_{t_2}$ allows any separable elements over $L$. The next theorem shows that we may take them algebraic over $U$, in $A(U)$, and that the Krasner bound does not change when we pass from $L$ to $N(U)$.

**Theorem 9.58.4 (the Krasner approximants lie in $A(U)$).** Assume the data of T5-R, and put $U = k(x, t_2)$ and $L = L_{t_2}$.

1. Let $a \in A(U)$. Then the $L$-conjugates of $a$ are exactly its $N(U)$-conjugates. So $\kappa_L(a) = \kappa_{N(U)}(a)$.
2. Let $a$ be separable algebraic over $N(U)$ with $\nu(t_1 - a) > \kappa_{N(U)}(a)$. Then $a \in A(U)$.
3. The following are equivalent.
   - (a) $t_1$ is Krasner approximable over $L$.
   - (b) $t_1$ is Krasner approximable over $N(U)$.
   - (c) There are $a_n \in A(U)$ with $\nu(t_1 - a_n) > \kappa_{N(U)}(a_n)$ for each $n$ and $\nu(t_1 - a_n) \to \infty$.

Status: a result of this project from the fin-o1 research notes, checked by the referee report on them. Not in Lean.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.16.2, part 1, $a$ is separable over $N(U)$. By Fact A, $N(U)$ is separably closed in its completion $L$. Lemma 9.16.1, part 2, with the separable extension $N(U)(a)$ of $N(U)$, gives $[L(a) : L] = [N(U)(a) : N(U)]$. So the minimal polynomial $P$ of $a$ over $N(U)$ stays irreducible over $L$. The $L$-conjugates and the $N(U)$-conjugates of $a$ are both the roots of $P$.

(2) The field $F^h$ is henselian and contains $N(U)$ and $t_1$. The element $a$ is separable over $F^h$, and its $F^h$-conjugates are among its $N(U)$-conjugates. So $\kappa_{F^h}(a) \le \kappa_{N(U)}(a) < \nu(t_1 - a)$. Krasner's lemma over $F^h$ gives $a \in F^h(t_1) = F^h$. The element $a$ is algebraic over $U$, so $a \in A(U)$.

(3) (c) implies (b), because $A(U)$ is separable over $N(U)$ (Theorem 9.16.2, part 1).

(b) implies (a). Let $a$ be separable algebraic over $N(U)$. It is separable algebraic over $L$. Each $L$-embedding of $L(a)$ into $\mathbb{M}$ restricts to an $N(U)$-embedding of $N(U)(a)$. So the $L$-conjugates of $a$ are among its $N(U)$-conjugates, and $\kappa_L(a) \le \kappa_{N(U)}(a)$. So Krasner approximants over $N(U)$ are Krasner approximants over $L$.

(a) implies (c). Let $s_n$ be Krasner approximants of $t_1$ over $L$. By the first paragraph of the proof of Theorem 9.58.2, $s_n \in \hat F$, so $s_n \in S_L$. Fix $n$. We find $a_n \in A(U)$ with $\nu(t_1 - a_n) > \kappa_{N(U)}(a_n)$ and $\nu(t_1 - a_n) \ge \min(\nu(t_1 - s_n), n)$.

First let $s_n \in L$. The field $U$ is dense in $L$, so there is $a_n \in U \subseteq N(U) \subseteq A(U)$ with $\nu(s_n - a_n) \ge n$. Then $\kappa_{N(U)}(a_n) = -\infty$, and $\nu(t_1 - a_n) \ge \min(\nu(t_1 - s_n), n)$.

Now let $s_n \notin L$, and let $P$ be its minimal polynomial over $L$, of degree $d$. Then $\kappa_L(s_n)$ is a real number. As in the proof of Theorem 9.16.2, part 2, choose a monic $g \in U[X]$ of degree $d$ with nonzero discriminant whose coefficients are so close to those of $P$ that, by Fact B, $g$ has a root $s'$ with
$$\nu(s_n - s') > \max(\kappa_L(s_n), n).$$
That proof shows that $L(s') = L(s_n)$ and $s' \in A(U)$. Let $\sigma$ be an $L$-embedding of $L(s_n)$ into $\mathbb{M}$. It moves $s_n$ if and only if it moves $s'$, because $L(s_n) = L(s')$. It preserves $\nu$, so $\nu(\sigma s_n - \sigma s') = \nu(s_n - s') > \kappa_L(s_n)$. If $\sigma s_n \ne s_n$, then $\nu(s_n - \sigma s_n) \le \kappa_L(s_n)$, and
$$s' - \sigma s' = (s' - s_n) + (s_n - \sigma s_n) + (\sigma s_n - \sigma s')$$
gives $\nu(s' - \sigma s') = \nu(s_n - \sigma s_n)$. So $\kappa_L(s') = \kappa_L(s_n)$. Put $a_n = s'$. Both $\nu(t_1 - s_n)$ and $\nu(s_n - s')$ are greater than $\kappa_L(s_n)$, so $\nu(t_1 - a_n) > \kappa_L(s_n) = \kappa_L(a_n)$, and $\kappa_L(a_n) = \kappa_{N(U)}(a_n)$ by part 1. Also $\nu(t_1 - a_n) \ge \min(\nu(t_1 - s_n), n)$.

In both cases $\nu(t_1 - a_n) \ge \min(\nu(t_1 - s_n), n) \to \infty$. $\square$

When $t_1$ is Krasner approximable, FIN at $U$ is decided by the transcendence of $t_1$ over $L$. We also show that $A(U)$ is the least algebraic field whose completion contains $t_1$.

**Proposition 9.58.5 (Krasner approximability, FIN and the least field).** Assume the data of T5-R, and put $U = k(x, t_2)$ and $L = L_{t_2}$.

1. Let $t_1$ be Krasner approximable over $L$. Then the following are equivalent: $[A(U) : N(U)] = \infty$, that is, FIN fails at $U$; $[S_L : L] = \infty$; $t_1$ is transcendental over $L$. In this case (C) fails and $t_2$ is transcendental over $L_{t_1}$.
2. Let $L'$ be a field with $N(U) \subseteq L' \subseteq U^{ac}$ and $t_1 \in \hat{L'}$. Then $A(U) \subseteq L' \cap U^{sep}$. If $t_1$ is Krasner approximable over $L$, then $t_1 \in \widehat{A(U)}$, so $A(U)$ is the least field $L'$ of this kind, and it is the intersection of all of them.
3. If $t_1$ is transcendental over $L$, then no field $L'$ as in part 2 is finite over $N(U)$.

Status: a result of this project from the fin-o1 research notes, checked by the referee report on them. Not in Lean.

This statement is not in Lean.

*Proof.* (1) The first two conditions are equivalent by Theorem 9.16.2, part 3. If $[S_L : L] < \infty$, then Proposition 9.11.14, part 2, gives $\hat F = S_L$, which is finite over $L$, so $t_1$ is algebraic over $L$. Conversely, let $t_1$ be algebraic over $L$. The field $L(t_1)$ is finite over the complete field $L$, so it is complete. It contains $F$ and lies in $\hat F$, so $\hat F = L(t_1)$. Then $S_L \subseteq \hat F$ is finite over $L$. In the transcendental case, (C) fails by Theorem 9.58.2, part 3, with $i = 1$, and $t_2$ is transcendental over $L_{t_1}$ by the third comment after Theorem 9.58.2.

(2) The field $\hat{L'}$ is complete of rank one, hence henselian. It contains $U$ and $t_1$, so it contains $F$, and by Theorem 4.2.11, part 1, it contains the henselization $F^h$, the same field as the one inside $\hat F$. So $A(U) \subseteq \hat{L'}$. The field $L'$ is algebraic over the henselian field $N(U)$, so it is henselian (Theorem 4.2.11, part 4). Let $a \in A(U)$. It is separable algebraic over $N(U)$ (Theorem 9.16.2, part 1), hence over $L'$, and it lies in $\hat{L'}$. By Fact A, $a \in L'$. Also $A(U)$ is separable over $U$, so $A(U) \subseteq U^{sep}$. If $t_1$ is Krasner approximable over $L$, Theorem 9.58.4, part 3, gives $a_n \in A(U)$ with $a_n \to t_1$. So $t_1 \in \widehat{A(U)}$, and $A(U)$ is one of the fields $L'$. By the first claim it lies in all of them.

(3) Let $L'$ be finite over $N(U)$. Then $L \cdot L'$ is finite over the complete field $L$, so it is complete, and it contains $L'$. So $\hat{L'} \subseteq L \cdot L'$, and each element of $\hat{L'}$ is algebraic over $L$. So $t_1 \notin \hat{L'}$. $\square$

The implication "$t_1$ algebraic over $L$ implies FIN at $U$" in part 1 needs no Krasner hypothesis: its proof uses only $\hat F = L(t_1)$ and Theorem 9.16.2, part 3. The Krasner hypothesis is used only for the converse. Part 1 also shows that Proposition 9.11.14, part 3, needs only that $t_1$ is transcendental over $L$, and not that $F$ lies in (O). Every Krasner approximable $t_1$ that is transcendental over $L_{t_2}$ makes FIN fail at $k(x, t_2)$, inside or outside (O).

### Part C. The class (O1-K)

We can now say exactly what a field of (O1-K) is.

**Theorem 9.58.6 (the class (O1-K)).** Let $F$ be a field of the data of T5-R, and put $U = k(x, t_2)$ and $L = L_{t_2}$. Then $F$ lies in (O1-K), in the normalisation of Theorem 9.11.17, if and only if the following hold:

- (i) $t_1$ is Krasner approximable over $L$, equivalently over $N(U)$ by elements of $A(U)$ (Theorem 9.58.4, part 3), and $t_1$ is transcendental over $L$;
- (ii) $F$ lies in cell 4;
- (iii) $F$ has no datum of Theorem 9.4.6.

Under (i) alone, $F \subseteq \operatorname{cl}(t_2)$, $\tau(F) = 1$, (C) fails, $t_2$ is transcendental over $L_{t_1}$, $[A(U) : N(U)] = \infty$, $\partial_1$ is not continuous, and $S_L$ is dense in $\hat F$. Also, under (i), after we pass to a subsequence of the approximants $a_n \in A(U)$ of Theorem 9.58.4, part 3, the fields $N(U)(a_1, \dots, a_n)$ form a strictly increasing tower of finite separable immediate extensions of $N(U)$ inside $A(U)$, and $t_1$ is its Krasner limit.

Status: a result of this project from the fin-o1 research notes, checked by the referee report on them. Not in Lean.

This statement is not in Lean.

*Proof.* Consequences of (i). By Proposition 9.11.14, part 1, $F \subseteq \operatorname{cl}(t_2)$, $S_L$ is dense in $\hat F$ and $\partial_1$ is not continuous. By Proposition 9.8.6, $t_2 \notin \operatorname{cl}(\emptyset)$, so $F \not\subseteq \operatorname{cl}(\emptyset)$, and $\tau(F) = 1$ (Definition 9.8.1). By Proposition 9.58.5, part 1, $[A(U) : N(U)] = \infty$, (C) fails, and $t_2$ is transcendental over $L_{t_1}$.

"If". Let (i), (ii) and (iii) hold. Then (C) fails, so $F$ lies in (O) (Definition 9.10.15). Also $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$ and $t_1$ is Krasner approximable over $L$. This is (O1-K).

"Only if". Let $F$ lie in (O1-K). Conditions (ii) and (iii) hold by Definition 9.10.15. By Theorem 9.10.16, part 3, $\lambda_1 < \infty$. Condition (C) fails, so Theorem 9.11.3, part 2, shows that $t_1$ is transcendental over $L$. By the definition of (O1-K), $t_1$ is Krasner approximable over $L$. This is (i).

The tower. The fields $T_n = N(U)(a_1, \dots, a_n)$ lie in $A(U)$, so they are finite and separable over $N(U)$ (Theorem 9.16.2, part 1), and immediate, because $A(U) \subseteq F^h$ and $F^h/K_0$ is immediate. If they all lay in one finite extension $T$ of $N(U)$, then $t_1 = \lim a_n$ would lie in $\hat T$, against Proposition 9.58.5, part 3. So the union of the $T_n$ is infinite over $N(U)$, and a subsequence gives a strictly increasing tower. A subsequence of Krasner approximants is still a sequence of Krasner approximants. $\square$

The tower of the last claim is not claimed to come from the construction of Proposition 9.5.11, with its multipliers $c_n = \alpha y^N$. But the proof of Proposition 9.16.24, part 3, uses only the Krasner bounds and the unbounded degrees, so it applies to this tower word for word. In particular $N(U)$ satisfies (IT'), as Proposition 9.16.24, part 1, also shows. So the construction of Proposition 9.16.24, part 3, is the general shape of (O1-K), and the only conditions on (O1-K) that the base and the limit do not decide are cell 4 and the absence of a datum.

Condition (i) holds on the field of Theorem 9.58.7 and on the field of Theorem 9.71.8, which is not bi-closed (Theorem 9.71.10).

### Part D. A bi-closed Krasner limit field

We now build a Krasner limit field in which each generator is a Krasner limit over the completion of the other. The base is the field $h(k(x, g_0))$ of Theorem 9.5.48, and the limit is built as in Proposition 9.5.11, with multipliers that are small enough.

*The tower.* We keep the situation of Theorem 9.5.48. So $m \ge 2$, $H = k((t^\Gamma))$ is the field of Hahn series with $K_0 \subseteq H$, $z \in \{x_1, x_1^{-1}\}$ has $\zeta = \nu(z) > 0$, $A(X) = X^p - zX$, and $\mu \le \zeta$ is real. The letter $t$ is the variable of $H$, so we write $t_2$, and never $t$, for the limit that we build. We fix a sequence $(\varepsilon_j)$ as in Theorem 9.5.48, part 1, and we use the elements $g_n$, the monomials $c_n \in K_0$ and the roots $s_n$ of that theorem, with $s_0 = g_0$ and $A(s_n) = s_{n-1} - c_n$. Put $K^{(n)} = h(K_0(s_n))$. By Theorem 9.5.48, part 3, $K^{(n)} = K^{(n-1)}(s_n)$ has degree $p$ over $K^{(n-1)}$. Put $u = g_0$, $U = k(x, u)$ and $K = N(U) = K^{(0)}$. As in the proof of Corollary 9.5.49, we take the big field $\mathbb{M}$ to be the completion $C$ of the algebraic closure of $N(U)$ in an algebraic closure of $H$.

*The polynomials.* Let $A^{(k)}$ be the $k$-fold composite of $A$, with $A^{(0)}(X) = X$. It is additive, monic of degree $p^k$, and its linear coefficient is $(-z)^k$. For $0 \le j \le n$ define $S_{n,j} \in K_0[X]$ by
$$S_{n,n}(X) = X, \qquad S_{n,j}(X) = A(S_{n,j+1}(X)) + c_{j+1} \quad (0 \le j < n).$$
By downward induction on $j$, using $A(s_{j+1}) + c_{j+1} = s_j$ and the additivity of $A$,
$$S_{n,j}(s_n) = s_j, \qquad S_{n,j}(X + Y) = S_{n,j}(X) + A^{(n-j)}(Y).$$

*The multipliers.* Put $m_0 = 1$, and for $n \ge 1$ put $m_n = \alpha_nz^{N_n}$ with $\alpha_n \in k^\times$ and $N_n \ge 0$ to be chosen. For $n \ge 1$ put
$$a_n = \sum_{j=1}^nm_{j-1}s_j, \qquad D_n(X) = \sum_{j=1}^nm_{j-1}A^{(n-j)}(X), \qquad R_n(X) = \sum_{j=1}^nm_{j-1}S_{n,j}(X).$$
So $a_1 = s_1$ and $a_{n+1} = a_n + m_ns_{n+1}$. The polynomials $D_n$ and $R_n$ lie in $K_0[X]$. The polynomial $D_n$ is additive, and $R_n(X + Y) = R_n(X) + D_n(Y)$ and $R_n(s_n) = a_n$. Let $W_n$ be the set of roots of $D_n$. Let $\omega_n$ be the largest value of a nonzero element of $W_n$, and let $\beta_n$ be the largest value of a nonzero element $A^{(n)}(w')$ with $w' \in W_n$. Each is $-\infty$ if its set is empty. Both depend only on $m_0, \dots, m_{n-1}$.

For $n \ge 1$ we ask:

- (M1) $K(a_{n+1}) = K^{(n+1)}$, and $\nu(m_ns_{n+1}) > \max(n, \kappa_K(a_1), \dots, \kappa_K(a_n), \nu(m_{n-1}s_n))$;
- (M2) $\nu(m_n) > n\zeta$;
- (M3) $\nu(m_ns_{n+1}) > (n - 1)\zeta + \max(\zeta/(p - 1), \omega_n)$ and $\nu(m_ns_{n+1}) > \beta_n - \zeta$.

These choices are possible. The value $\nu(s_{n+1})$ is a fixed real number, so $\nu(m_ns_{n+1}) = N_n\zeta + \nu(s_{n+1})$, and each inequality holds for all large $N_n$, given the earlier choices. For fixed $N_n$, the condition $K(a_{n+1}) = K^{(n+1)}$ excludes only finitely many $\alpha_n$, by the proof of Proposition 9.5.11, and $k$ is infinite. This is the construction of the proof of Proposition 9.5.11 with $y = z$, $a_1 = s_1$, $b_n = s_{n+1}$ and $c_n = m_n$: indeed $K(s_1) = K^{(1)}$ and $K^{(n+1)} = K^{(n)}(s_{n+1})$. So the limit $t_2 = \lim a_n$ exists, and Proposition 9.5.11, Corollary 9.5.49 and Proposition 9.16.24, part 3, apply to $F = k(x, u, t_2)$ with $t_1 := u$. They give:

- $x, t_1, t_2$ are data of Target T5 in Setting S, with $\lambda_1 = \mu < \infty$ and $\lambda_2 < \infty$, so they are data of T5-R (Corollary 9.5.49, part 1);
- FIN fails at $k(x, t_1)$, and each $s_n$ lies in $F^h$ (Corollary 9.5.49, parts 1 and 2);
- $\nu(t_2 - a_n) = \nu(m_ns_{n+1})$ for each $n$ (proof of Proposition 9.5.11);
- $t_2$ is Krasner approximable and transcendental over $L_{t_1}$, $F \subseteq \operatorname{cl}(t_1)$, and $\partial_2$ is not continuous (Proposition 9.16.24, part 3).

We write $\epsilon_n = t_2 - a_n$. So $\nu(\epsilon_n) = \nu(m_ns_{n+1})$, and $\nu(\epsilon_n) \to \infty$.

**Theorem 9.58.7 (a bi-closed Krasner limit field).** Let $F = k(x, t_1, t_2)$ with $t_1 = u = g_0$ and $t_2 = \lim a_n$ be built as above, with (M1) to (M3). Put $U' = k(x, t_2)$.

1. For each $n \ge 1$ there is a root $r_n$ of $R_n(X) - t_2$ with $r_n \in A(U')$, separable over $K_0(t_2)$ of degree at most $p^{n-1}$, and with
$$\nu(r_n - s_n) = \nu(\epsilon_n) - (n - 1)\zeta.$$
2. For $0 \le j \le n$ we have $\nu(s_j - S_{n,j}(r_n)) = \nu(\epsilon_n) - (j - 1)\zeta$. So each $s_j$ lies in $\operatorname{cl}(t_2)$, and the data are bi-closed: $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$.
3. The elements $u'_n = S_{n,0}(r_n)$ lie in $F^h$, are separable algebraic over $K_0(t_2)$, and are Krasner approximants of $t_1$ over $L_{t_2}$. So $t_1$ is Krasner approximable over $L_{t_2}$.
4. $t_1$ is transcendental over $L_{t_2}$, $t_2$ is transcendental over $L_{t_1}$, and (C) fails.
5. FIN fails at $k(x, t_1)$ and at $k(x, t_2)$. Neither $\partial_1$ nor $\partial_2$ is continuous. The elements $r_n$ lie in no finite extension of $N(U')$.
6. $F$ lies in (O) if and only if it lies in cell 4 and has no datum of Theorem 9.4.6. If $F$ lies in (O), then it lies in (O1-K) for both orders of the generators, and in (O1-bi).

Status: a result of this project from the fin-o1 research notes, checked by the referee report on them. Not in Lean. Whether $F$ lies in cell 4, and whether it has a datum of Theorem 9.4.6, is open (Question 9.11.21).

This statement is not in Lean.

*Proof.* Step 1: the linear coefficient of $D_n$. The linear coefficient of $A^{(k)}$ is $(-z)^k$, so the linear coefficient of $D_n$ is
$$e_n = \sum_{j=1}^nm_{j-1}(-z)^{n-j}.$$
The term $j = 1$ has the value $(n - 1)\zeta$. For $j \ge 2$, (M2) gives $\nu(m_{j-1}(-z)^{n-j}) > (j - 1)\zeta + (n - j)\zeta = (n - 1)\zeta$. So $\nu(e_n) = (n - 1)\zeta$, and $e_n \ne 0$. The term $j = 1$ is $A^{(n-1)}$, which is monic of degree $p^{n-1}$, and the other terms have smaller degree. So $D_n$ is monic of degree $p^{n-1}$. It is additive, so its derivative is the constant $e_n \ne 0$. So $D_n$ is separable, $W_n$ has $p^{n-1}$ elements, and
$$D_n(Y) = \prod_{w' \in W_n}(Y - w') = e_nY\prod_{w' \in W_n, w' \ne 0}(1 - Y/w').$$
The second form holds because the product of the $-w'$ over the nonzero roots is $D_n'(0) = e_n$.

Step 2: the root $r_n$ (part 1, without $r_n \in A(U')$). The roots of $D_n(Y) = \epsilon_n$ form a coset $y + W_n$, because $D_n$ is additive. Choose $y$ with the largest value in this finite coset. For $w' \in W_n$ the element $y - w'$ lies in the coset, so $\nu(y - w') \le \nu(y)$. Let $w' \ne 0$. Then $\nu(1 - y/w') = \nu(w' - y) - \nu(w') \le 0$. Indeed, if $\nu(w') > \nu(y)$, it is $\nu(y) - \nu(w') < 0$; if $\nu(w') < \nu(y)$, it is $0$; and if $\nu(w') = \nu(y)$, it is at most $\nu(y) - \nu(w') = 0$. So
$$\nu(\epsilon_n) = \nu(e_n) + \nu(y) + \sum_{w' \ne 0}\nu(1 - y/w') \le (n - 1)\zeta + \nu(y).$$
With (M3) we get $\nu(y) \ge \nu(\epsilon_n) - (n - 1)\zeta > \omega_n$. So $\nu(y) > \nu(w')$ for each nonzero $w' \in W_n$, each term of the sum is $0$, and $\nu(y) = \nu(\epsilon_n) - (n - 1)\zeta$. Put $r_n = s_n + y$. Then $R_n(r_n) = R_n(s_n) + D_n(y) = a_n + \epsilon_n = t_2$. The polynomial $R_n(X) - t_2$ lies in $K_0(t_2)[X]$, has degree $p^{n-1}$, and its derivative is the constant $e_n \ne 0$. So $r_n$ is separable over $K_0(t_2)$, of degree at most $p^{n-1}$, and $\nu(r_n - s_n) = \nu(y) = \nu(\epsilon_n) - (n - 1)\zeta$. By (M3) also $\nu(y) > \zeta/(p - 1)$.

Step 3: part 2. Let $v \in \mathbb{M}$ with $\nu(v) > \zeta/(p - 1)$. Then $\nu(v^p) = p\nu(v) > \zeta + \nu(v) = \nu(zv)$, so $\nu(A(v)) = \zeta + \nu(v) > \zeta/(p - 1)$. By induction, $\nu(A^{(k)}(v)) = k\zeta + \nu(v)$ for each $k \ge 0$. Now
$$s_j - S_{n,j}(r_n) = S_{n,j}(s_n) - S_{n,j}(s_n + y) = -A^{(n-j)}(y),$$
and its value is $(n - j)\zeta + \nu(\epsilon_n) - (n - 1)\zeta = \nu(\epsilon_n) - (j - 1)\zeta$. The element $S_{n,j}(r_n)$ lies in $K_0(r_n)$, which is algebraic over $K_0(t_2)$, and $\nu(\epsilon_n) \to \infty$ as $n \to \infty$. So $s_j$ lies in the closure of $K_0(t_2)^{ac}$, which is $\operatorname{cl}(t_2)$. In particular $t_1 = s_0 \in \operatorname{cl}(t_2)$, and $F \subseteq \operatorname{cl}(t_2)$. With $F \subseteq \operatorname{cl}(t_1)$ from Proposition 9.16.24, part 3, the data are bi-closed.

Step 4: $r_n \in A(U')$. The field $F^h$ is henselian and contains $s_n$ (Corollary 9.5.49, part 2) and $t_2$. The $F^h$-conjugates of $r_n$ are roots of $R_n(X) - t_2$, whose coefficients lie in $F^h$, so they have the form $r_n + w'$ with $w' \in W_n$. So $\kappa_{F^h}(r_n) \le \omega_n < \nu(y) = \nu(r_n - s_n)$. Krasner's lemma over $F^h$ gives $r_n \in F^h(s_n) = F^h$. The element $r_n$ is algebraic over $U' = K_0(t_2)$, so $r_n \in A(U')$. This finishes part 1.

Step 5: part 3. The element $u'_n = S_{n,0}(r_n)$ lies in $K_0(r_n) \subseteq F^h$, and it is separable algebraic over $K_0(t_2)$, because $r_n$ is. By Step 3 with $j = 0$, $\nu(t_1 - u'_n) = \nu(\epsilon_n) + \zeta \to \infty$. Let $\sigma$ be an $L_{t_2}$-embedding of $L_{t_2}(r_n)$ into $\mathbb{M}$. Then $\sigma r_n$ is a root of $R_n(X) - t_2$, so $\sigma r_n = r_n + w'$ with $w' \in W_n$, and
$$\sigma u'_n = S_{n,0}(r_n + w') = u'_n + A^{(n)}(w').$$
So each $L_{t_2}$-conjugate of $u'_n$ other than $u'_n$ differs from it by a nonzero $A^{(n)}(w')$, and $\kappa_{L_{t_2}}(u'_n) \le \beta_n$. By (M3), $\beta_n < \nu(\epsilon_n) + \zeta = \nu(t_1 - u'_n)$. So the $u'_n$ are Krasner approximants of $t_1$ over $L_{t_2}$.

Step 6: part 4. By Proposition 9.16.24, part 3, $t_2$ is Krasner approximable and transcendental over $L_{t_1}$. Theorem 9.58.2 with $i = 2$ gives, by its part 3, that (C) fails. Since $t_2 \notin \operatorname{cl}(\emptyset)$ (Proposition 9.8.6), the same part gives that $t_1$ is transcendental over $L_{t_2}$.

Step 7: part 5. FIN fails at $k(x, t_1)$ by Corollary 9.5.49, part 1. By part 3 and part 4, $t_1$ is Krasner approximable and transcendental over $L_{t_2}$, so FIN fails at $k(x, t_2)$ by Proposition 9.58.5, part 1. By Proposition 9.11.14, part 1, $\partial_1$ is not continuous, and $\partial_2$ is not continuous by Proposition 9.16.24, part 3. Assume that all $r_n$ lie in a finite extension $A'$ of $N(U')$. Then all $u'_n = S_{n,0}(r_n)$ lie in $A'$, and $t_1 = \lim u'_n$ lies in $\hat{A'}$. This contradicts Proposition 9.58.5, part 3, applied to the data $x, t_1, t_2$ and the field $L' = A'$.

Step 8: part 6. Condition (C) fails, so by Definition 9.10.15 the field $F$ lies in (O) if and only if it lies in cell 4 and has no datum. Let $F$ lie in (O). The data are bi-closed, and $\tau(F) = 1$ because $F \subseteq \operatorname{cl}(t_2)$ and $t_2 \notin \operatorname{cl}(\emptyset)$ (Definition 9.8.1 and Proposition 9.8.6). So $F$ lies in (O1-bi). The field satisfies $F \subseteq \operatorname{cl}(t_2)$, and $t_1$ is Krasner approximable over $L_{t_2}$, so $F$ lies in (O1-K) in the given order (Theorem 9.11.17). By Theorem 9.11.10, parts 1 and 3, the swapped data $(x, t_2, t_1)$ are data of T5-R for the same field, and the field lies in (O) for them. For these data $F \subseteq \operatorname{cl}(t_1)$, and $t_2$ is Krasner approximable over $L_{t_1}$. So $F$ lies in (O1-K) also for the swapped order. $\square$

The first two steps of the construction show how the polynomials look. For $n = 1$ we have $D_1(X) = X$ and $R_1(X) = X$, so $r_1 = t_2$, and part 2 says $\nu(s_0 - A(t_2) - c_1) = \nu(\epsilon_1) + \zeta$. For $n = 2$ we have
$$D_2(Y) = A(Y) + m_1Y = Y^p - (z - m_1)Y, \qquad R_2(X) = A(X) + c_2 + m_1X.$$
So $r_2$ is a root of $X^p - (z - m_1)X + c_2 - t_2$, and $e_2 = -(z - m_1)$ has the value $\zeta$, because $\nu(m_1) > \zeta$ by (M2). A nonzero $w' \in W_2$ has $w'^{p-1} = z - m_1$, so $\omega_2 = \zeta/(p - 1)$. For such $w'$ we have $A(w') = w'(w'^{p-1} - z) = -m_1w'$, with the value $\nu(m_1) + \zeta/(p - 1) > \zeta/(p - 1)$. So $\nu(A^{(2)}(w')) = \nu(m_1) + \zeta/(p - 1) + \zeta$, and $\beta_2 = \nu(m_1) + \zeta + \zeta/(p - 1)$. Condition (M3) for $n = 2$ asks $\nu(m_2s_3) > \zeta + \zeta/(p - 1)$ and $\nu(m_2s_3) > \nu(m_1) + \zeta/(p - 1)$. Without (M2) the choice $m_1 = z$ would give $D_2 = Y^p$, which is not separable (Exercise 4).

The fast choice of the multipliers is not a restriction on the shape of the field. Conditions (M2) and (M3) are only lower bounds on $N_n$, so every choice with $N_n$ large enough gives a bi-closed field.

A choice of the first exponent of the tower now answers part 1 of Question 9.12.10.

**Corollary 9.58.8 (an answer to Question 9.12.10, part 1).** In Theorem 9.58.7, choose $\varepsilon_0 \in \Gamma \setminus p\Gamma$ with $\mu - \zeta < \varepsilon_0 < \mu$, and then $\varepsilon_j \in p^j\Gamma$ for $j \ge 1$ as in the proof of Theorem 9.5.48, part 1. Then $F$ is a field of the data of T5-R with $\lambda_1 = \mu < \infty$, condition (C) fails, and
$$t_1 \in \hat F^p(x, t_2) \setminus \hat F^p.$$
So Question 9.12.10, part 1, and the first sentence of Question 9.13.13, part 1, have the answer yes.

Status: a result of this project from the referee report on the fin-o1 research notes. Not in Lean.

This statement is not in Lean.

*Proof.* The choice is possible. The group $\Gamma$ has rank $m \ge 2$, with generators that are linearly independent over $\mathbb{Q}$. So $p\Gamma$ is a subgroup of $\mathbb{R}$ that is not cyclic, and it is dense in $\mathbb{R}$. The element $\nu(x_1)$ is not in $p\Gamma$, and the coset $\nu(x_1) + p\Gamma$ is dense too. So it meets the interval $(\mu - \zeta, \mu)$, and each element of the coset lies in $\Gamma \setminus p\Gamma$. Each $p^j\Gamma$ is dense, so the $\varepsilon_j$ with $j \ge 1$ can be chosen as in the proof of Theorem 9.5.48, part 1, inside $(\varepsilon_0, \mu)$. Theorem 9.5.48 asks nothing else of the sequence.

By Corollary 9.5.49, part 1, these are data of T5-R with $\lambda_1 = \mu < \infty$. By Theorem 9.58.7, part 4, (C) fails. By Theorem 9.58.7, part 3, $t_1$ is Krasner approximable over $L_{t_2}$, so $t_1 \in \hat F^p(x, t_2)$ by Theorem 9.58.2. Finally $\nu(t_1) = \nu(g_0) = \varepsilon_0 \notin p\Gamma$. If $t_1$ were in $\hat F^p$, Theorem 9.12.7, part 1, with $c = 0 \in K_0^p$, would give $\nu(t_1) \in p\Gamma$. So $t_1 \notin \hat F^p$. $\square$

Parts 2 and 3 of Question 9.12.10 stay open: is there such a field in (O), and does M hold on it? The sentences of Question 9.13.13, part 1, on cell 4 and on (O) stay open too. The field of Corollary 9.58.8 is the field of Theorem 9.58.7, so it lies in (O) exactly when it lies in cell 4 and has no datum.

Remark 9.71.16 gives a second answer yes to Question 9.12.10, part 1, with a field that has $F \not\subseteq \operatorname{cl}(t_1)$.

There is a second route, with the roles of the generators exchanged. If $\varepsilon_1 \notin p^2\Gamma$, then $\nu(s_1) = \varepsilon_1/p \notin p\Gamma$, and $t_2$ is close to $s_1$. But this route needs the swap of $t_1$ and $t_2$ in the data of Target T5, and Theorem 9.11.10 gives the swap only in cell 4. So we do not use it.

### Part E. The Galois bound and what is left

Section 9.53 proves a Galois bound for the implicit constant field. We recall it in the frame of Part A of Section 9.53: $K_0 \subseteq K \subseteq \mathbb{M}$, $z \in \mathbb{M}$ is transcendental over $K$, $L = h(K)$, $A(K) = K^{ac} \cap h(K(z))$ and $\Lambda^{ac} = \operatorname{dist}(z, K^{ac})$. If $L'$ is a field with $L \subseteq L' \subseteq K^{ac}$ and $\operatorname{dist}(z, L') = \Lambda^{ac}$, then $A(K) \subseteq L' \cap L^{sep}$ (Theorem 9.53.2). If such an $L'$ is finite over $L$, then FIN holds at $K$ (Corollary 9.53.3, part 1). The distance condition holds if $z$ has transcendental type over $L'$, or if $z$ lies in the completion of $L'$ (Corollary 9.53.3, part 2).

**Proposition 9.58.9 (the Galois bound cannot give FIN on (O1)).** Let $F$ lie in (O1), with $F \subseteq \operatorname{cl}(t_2)$, and put $U = k(x, t_2)$. Use Theorem 9.53.2 with $K = U$ and $z = t_1$, so that $L = N(U)$. Then $\Lambda^{ac} = \operatorname{dist}(t_1, U^{ac}) = \infty$, because $t_1 \in \operatorname{cl}(t_2)$ (Lemma 9.8.2, part 3).

1. The hypothesis $\operatorname{dist}(t_1, L') = \Lambda^{ac}$ says that $t_1 \in \hat{L'}$. So on (O1) Theorem 9.53.2 is Proposition 9.58.5, part 2.
2. No field $L'$ that is finite over $N(U)$ has $t_1 \in \hat{L'}$. Indeed, on (O1) the element $t_1$ is transcendental over $L_{t_2}$ (Theorem 9.10.16, part 4), and Proposition 9.58.5, part 3, applies. So Corollary 9.53.3, part 1, never applies on (O1).
3. If $t_1$ had transcendental type over $L'$, with $\operatorname{dist}(t_1, L') < \infty$, then Corollary 9.53.3, part 2, would give $\Lambda^{ac} = \operatorname{dist}(t_1, L') < \infty$, which is false. The dense case, $t_1 \in \hat{L'}$, is the completion clause of Corollary 9.53.3, part 2, and it is item 1.
4. On (O1-K) the bound is attained: the least admissible field $L'$ is $A(U)$ itself (Proposition 9.58.5, part 2), and it is infinite over $N(U)$ (Proposition 9.58.5, part 1).

So the Galois bound in its distance form can never prove FIN at $k(x, t_2)$ on (O1), on (O1-K) and on (O1-W) alike. The exact criterion for FIN on (O1) stays Theorem 9.17.16, part 3: FIN holds at $U$ if and only if $t_1$ is algebraic over $\hat K^*$, relative to [Ax70].

Status: a result of this project from the fin-o1 research notes, checked by the referee report on them. Not in Lean.

This statement is not in Lean.

*Proof.* Lemma 9.8.2, part 3, gives $\Lambda^{ac} = \infty$. Item 1: $\operatorname{dist}(t_1, L') = \infty$ means that $t_1$ lies in the closure of $L'$. Item 2 is Proposition 9.58.5, part 3, with the transcendence of $t_1$ over $L_{t_2}$ from Theorem 9.10.16, part 4. Item 3 is the computation in its statement. Item 4 is Proposition 9.58.5, parts 1 and 2, because a field of (O1-K) has $t_1$ Krasner approximable and transcendental over $L_{t_2}$ (Theorem 9.58.6). $\square$

The bound can apply on the other side. On a field of (O1) that is not bi-closed, $\operatorname{dist}(t_2, k(x, t_1)^{ac})$ is finite. But M fails on these fields (Corollary 9.46.4, part 2), so there the question is whether they exist, which is (N1). We do not pursue this.

Section 9.53 also moves FIN at a one-class base of Section 9.44 to a defect question on the field $E = L(Z)$ of that setting, where $L = h(K_0(Y))$. By Corollary 9.53.7, part 2, if $E$ is separably defectless, then every finite immediate separable extension of $L$ has degree $1$ or $p$.

**Corollary 9.58.10 (FIN at the one-class bases, conditionally).** Let $F$ be a field of the data of T5-R whose second generator $t_2$ is the element $Y$ of a one-class setting (S1), (S2) or (S3) of Section 9.44, and let $L = h(K_0(Y))$ and $E = L(Z)$ be as there. Assume that $E$ is separably defectless. Then:

1. $[A(U) : N(U)] \le p$ at $U = k(x, t_2)$, so FIN holds at $U$;
2. $F$ does not lie in (O1-K) with this $t_2$;
3. if $F$ lies in (O1) with this $t_2$ and $\delta(F) = 1$, where $\delta(F)$ is the deficit of Definition 9.78.1, then $\partial_1$ is continuous, so $F$ does not lie in (O1-W, disc) either. At $\delta(F) = 2$ this is open (Section 9.104).

Whether $E$ is separably defectless is open, and the corollary says nothing without it.

Status: a result of this project from the fin-o1 research notes, checked by the referee report on them. Not in Lean. It is conditional on the hypothesis that $E$ is separably defectless, which is open. Item 3 needs no other outside input. Its old form had no hypothesis on $\delta(F)$, and it was relative to [KT18, Lemma 2.4] through Corollary 9.15.18, part 1. That corollary holds at $\delta = 1$ with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). At $\delta = 2$ it is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that its proof used.

This statement is not in Lean.

*Proof.* The field $A(U)$ is separable over $N(U) = L$ (Theorem 9.16.2, part 1). It is algebraic over $L$, and it is immediate over $L$, because it lies in $F^h$, which is immediate over $K_0$. Each finite subextension of $A(U)/L$ is a finite immediate separable extension of $L$, so by Corollary 9.53.7, part 2, it has degree $1$ or $p$. An algebraic extension whose finite subextensions all have degree at most $p$ has degree at most $p$: otherwise finitely many of its elements generate a subextension of degree greater than $p$. This is item 1. Item 2 follows from item 1 and Theorem 9.58.6, or from Corollary 9.16.4, part 1. For item 3, let $\partial_1$ be not continuous. Since $\delta(F) = 1$, Corollary 9.103.11 shows that the set of the elements of $\hat F$ that are separable algebraic over $L_{t_2}$ is dense in $\hat F$. Here $L_{t_2}$ is the closure of $K_0(t_2)$, not the field $L$ of the statement. The element $t_1$ is transcendental over $L_{t_2}$ (Theorem 9.10.16, part 4). So Corollary 9.101.7, part 1, shows that FIN fails at $U$. But FIN holds at $U$ by item 1. $\square$

This is the only use of the transfer to $E$ for (O1). It applies only to fields whose second generator is the $Y$ of a one-class base.

**Remark 9.58.11 (the data of Theorem 9.53.5 have the shape of (O1-K)).** Let $B = K_0(Y)$ with $Y$ as in Definition 9.37.1, part 1, and $L = h(B)$. For an infinite strictly increasing chain $L = L_0 \subset L_1 \subset \dots$ of finite immediate separable extensions of $L$, the proof of Theorem 9.53.5 builds a generalized Hahn datum $(Y, z)$ with $z = w + s$. Here $s = \lim a_J$ for elements $a_J$ with $L(a_J) = L_J$ and $\nu(s - a_J) > \kappa_L(a_J)$, and $w \in \hat K_0$ is transcendental over $K_0(Y, s)$. That proof calls $w$ by the letter $x$, which we use for the generators of $K_0$. Then $z$ is Krasner approximable over $L_Y = \hat B$, with the approximants $a_J + w_N$, where the $w_N \in K_0$ are partial sums of $w$ with $\nu(w - w_N) \to \infty$. The element $z$ is transcendental over $L_Y$, and $K_0(Y, z) \subseteq \operatorname{cl}(Y)$. If these data are data of T5-R, then (C) fails for them (Theorem 9.58.2, part 3). If they lie in (O), they lie in (O1-K) with $t_1 := z$ and $t_2 := Y$. So these data add nothing new for Question 9.11.19. They are a second construction of the data of Proposition 9.16.24, parts 2 and 3, and their membership in (O) has the same two gaps: cell 4 and the datum.

Status: a result of this project from the fin-o1 research notes, checked by the referee report on them. Not in Lean.

This statement is not in Lean.

*Proof.* Krasner approximability. The element $w_N$ lies in $K_0 \subseteq L_Y$, so $\kappa_{L_Y}(a_J + w_N) = \kappa_{L_Y}(a_J)$. The $L_Y$-conjugates of $a_J$ are among its $L$-conjugates, so $\kappa_{L_Y}(a_J) \le \kappa_L(a_J)$. Now $z - w_N - a_J = (w - w_N) + (s - a_J)$, and $\nu(s - a_J) > \kappa_L(a_J)$. So for each $J$ there is $N$ with $\nu(z - w_N - a_J) > \kappa_L(a_J)$, and these values tend to $\infty$ with $J$, because $\nu(s - a_J) \to \infty$.

Transcendence. The element $w$ lies in $L_Y$, so $z$ is algebraic over $L_Y$ if and only if $s$ is. By Fact A, $L$ is separably closed in $L_Y$, so Lemma 9.16.1, part 2, gives $[L_Y(a_J) : L_Y] = [L(a_J) : L] = [L_J : L]$, which is unbounded. The $a_J$ are Krasner approximants of $s$ over $L_Y$. If $s$ were algebraic over $L_Y$, Krasner's lemma over the complete field $L_Y(s)$ would put every $a_J$ into it, which is impossible.

Closure. Each $a_J$ is algebraic over $B$, so $s \in \operatorname{cl}(Y)$, and $w \in \hat K_0 \subseteq \operatorname{cl}(Y)$. So $z \in \operatorname{cl}(Y)$, and $K_0(Y, z) \subseteq \operatorname{cl}(Y)$. The claim on (O1-K) follows from the definition of (O1-K) in Theorem 9.11.17, because $\tau = 1$ when the field lies in $\operatorname{cl}(Y)$ and $Y \notin \operatorname{cl}(\emptyset)$ (Proposition 9.8.6). $\square$

**Remark 9.58.12 (what is left for (O1-K)).**

1. By Theorem 9.58.6, the class (O1-K) is empty if and only if every field of the data of T5-R in which $t_1$ is Krasner approximable and transcendental over $L_{t_2}$ is not in cell 4 or has a datum of Theorem 9.4.6. Condition (i) of Theorem 9.58.6 can be met whenever some base $h(k(x, u))$ satisfies (IT'): Corollary 9.5.49, part 1, and Proposition 9.16.24, part 1, give such bases. So Question 9.11.19 is exactly the question whether every Krasner limit field over an (IT') base, with the limit transcendental over $L_u$, fails to be in cell 4 or has a datum.
2. For the field of Theorem 9.58.7, a datum would give M($F$) (Theorem 9.4.6). If the field lies in cell 4 and has no datum, then it lies in (O1-bi), and M($F$) is the statement (N2) for it. So it is the first explicit test case for (N2). It does not test (N1), because its data are bi-closed. It has no dense subfield of transcendence degree $m + 1$, and (C) fails for all coordinates (Proposition 9.65.9). Theorem 9.71.8 gives a second explicit field of the data of T5-R where $t_1$ is Krasner approximable and transcendental over $L_{t_2}$ (Theorem 9.71.10). It is not bi-closed. It lies in (O) exactly when M fails for it, and then it lies in (O1-K) (Corollary 9.71.11). So it is the first explicit test case for (N1) on (O1-K).
3. Question 9.11.19 used to say "Equivalently" before its second form. Let $\mathcal{K}$ be the class of the fields of cell 4 in which $t_1$ is Krasner approximable and transcendental over $L_{t_2}$. On $\mathcal{K}$ the conditions $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_2)$ hold automatically, FIN fails at $k(x, t_2)$ and (C) fails (Theorem 9.58.6). So the second form asks whether $\mathcal{K}$ is empty. If $\mathcal{K}$ is empty, then (O1-K) is empty, because (O1-K) lies in $\mathcal{K}$. The converse needs that each field of $\mathcal{K}$ lies in (O). By Theorem 9.58.6 the fields of $\mathcal{K}$ that are not in (O) are exactly those with a datum of Theorem 9.4.6. Nothing known decides whether such fields exist, so the equivalence is not proved. Question 9.11.19 now states the sufficient condition and the description.

Status: a result of this project from the fin-o1 research notes, checked by the referee report on them. Not in Lean. Items 2 and 3 apply repairs of the referee report.

This statement is not in Lean.

### What stays open

1. Is the class (O1-K) empty (Question 9.11.19)? By Theorem 9.58.6 and Remark 9.58.12, item 1, this asks whether a Krasner limit field over an (IT') base, with a transcendental limit, can lie in cell 4 and have no datum of Theorem 9.4.6. The tree of Target T5 does not need this: it needs M on (O1-K), which is M on all fields of condition (i) (Proposition 9.69.2).
2. Does the field of Theorem 9.58.7 lie in cell 4? Does it have a datum of Theorem 9.4.6? If it lies in (O), does M($F$) hold? The last question is (N2) for this field. It is now answered: M($F$) holds for every $m \ge 2$ (Theorem 9.97.2). Whether the field lies in (O) stays open.
3. Question 9.12.10, parts 2 and 3, and the sentences of Question 9.13.13, part 1, on cell 4 and on (O).
4. Is every field of (O1-K) bi-closed? This is the part of (N1) on (O1-K). Theorem 9.58.7 shows that the additive towers of Theorem 9.5.48 with small multipliers give bi-closed fields. The field $F_{ex}$ of Theorem 9.71.8 satisfies condition (i) and its data are not bi-closed, so this question includes M($F_{ex}$) (Corollary 9.71.11, part 3). Section 9.69 calls it (N1-K) and studies it.
5. Is the field $E = L(Z)$ of a one-class setting separably defectless? Corollary 9.58.10 needs it.
6. Does FIN hold at $k(x, t_2)$ on (O1-W)? The Galois bound cannot prove it (Proposition 9.58.9), and (O1-K) empty would not give it. It fails on the fields of (O1-W, disc) with $\delta(F) = 1$, so on the class Q3 of Section 9.101, with no outside input (Corollary 9.103.16, part 1). On the fields of (O1-W, disc) with $\delta(F) = 2$ it is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that the proof of Corollary 9.101.7, part 2, used.

### Exercises

1. Let $K$ be a field of characteristic $p$, and let $a$ be separable algebraic over $K$. Show that $K(a) = K(a^p)$. *Hint:* $a$ is separable over $K(a^p)$ and is a root of $X^p - a^p$ over it.
2. In Theorem 9.58.2, part 1, derive the contradiction from $t_1, t_2 \in \hat F^p(x)$ by counting $p$-degrees. *Hint:* Theorem 9.11.3, parts 1 and 3, and Lemma 9.8.19 give $p^m$ and $p^{m+1}$ for the same degree.
3. Let $F$ be data of T5-R with $t_1$ algebraic over $L_{t_2}$. Show that FIN holds at $k(x, t_2)$, with no Krasner hypothesis. *Hint:* $\hat F = L_{t_2}(t_1)$ is finite over $L_{t_2}$, and Theorem 9.16.2, part 3, gives $[A(U) : N(U)] = [S_L : L]$.
4. In the construction of Part D, compute the linear coefficient $e_2$ of $D_2$, and show that without (M2) the choice $m_1 = z$ makes $D_2 = Y^p$. Explain which steps of the proof of Theorem 9.58.7 fail then. *Hint:* the root $r_2$ is no longer separable over $K_0(t_2)$, so Krasner's lemma in Step 4 does not apply.
5. Show that $A(U)$ is the intersection of all fields $L'$ of Proposition 9.58.5, part 2, when $t_1$ is Krasner approximable over $L_{t_2}$. *Hint:* $A(U)$ is one of them, and it lies in each of them.
6. Let $m \ge 2$. Show that each coset $\gamma + p\Gamma$ is dense in $\mathbb{R}$, and that $\Gamma \setminus p\Gamma$ meets each open interval. *Hint:* a subgroup of $\mathbb{R}$ that is not cyclic is dense; $\nu(x_1) \notin p\Gamma$.
7. In Step 5 of the proof of Theorem 9.58.7, show that the $L_{t_2}$-conjugates of $u'_n$ are among the $K_0(t_2)$-conjugates, and compute them for $n = 2$. *Hint:* use the example after the proof; $\sigma u'_2 = u'_2 + A^{(2)}(w')$, and $A^{(2)}(w')$ has the value $\nu(m_1) + \zeta + \zeta/(p - 1)$.

### What this section does not prove

- It does not decide whether (O1-K) is empty, and it does not decide Question 9.11.19 or Question 9.11.21.
- It does not show that the field of Theorem 9.58.7 lies in cell 4, or that it has no datum of Theorem 9.4.6. So it does not give a field of (O).
- It does not prove M on any field of (O), and it does not prove (N1) or (N2).
- It does not prove FIN of Question 9.7.4 at any base without a hypothesis. Corollary 9.58.10 is conditional on an open defect hypothesis.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.

### The next step

The proved part is this. A generator that lies in $\hat F^p$ of the other cannot be the separable side of (C), so a transcendental Krasner limit always makes (C) fail (Theorem 9.58.2 and Corollary 9.58.3). The class (O1-K) is the class of the fields of cell 4 with no datum in which $t_1$ is a transcendental Krasner limit over $L_{t_2}$ (Theorem 9.58.6). There is an explicit bi-closed Krasner limit field over the bases of Theorem 9.5.48 (Theorem 9.58.7), and it answers Question 9.12.10, part 1 (Corollary 9.58.8).

So the open questions on (O1-K) are now questions about cell 4 and about the datum of Theorem 9.4.6, for an explicit family of fields. The first test is the field of Theorem 9.58.7: does it have a good pair, or a datum $(B, \eta)$ with a base $B$ other than $k(x, t_1)$ and $k(x, t_2)$? Lemma 9.11.8 gives the distance condition only off $\operatorname{cl}(B)$, and the field is bi-closed, so the bases $k(x, t_1)$ and $k(x, t_2)$ never give a datum. By Corollary 9.46.3, if M($F$) holds and $F$ lies in (O), then the data of every generating pair are bi-closed.

The rest of this paragraph states expectations, not results. The construction is symmetric in the two generators, and nothing in it separates them. We expect that the cell 4 question for this family is a question about good pairs built from the elements $s_n$ and $r_n$, and that it can be attacked with the move towers of Section 9.5.

### Status

- Lemma 9.58.1, Theorem 9.58.2, Corollary 9.58.3 and Corollary 9.58.8 come from the referee report on the fin-o1 research notes. The report proved them, as a decision of a dichotomy that the notes left open. Theorems 9.58.4, 9.58.6 and 9.58.7, Propositions 9.58.5 and 9.58.9, Corollary 9.58.10 and Remarks 9.58.11 and 9.58.12 come from the fin-o1 research notes, and the referee report checked them. The third comment after Theorem 9.58.2 is a direct check from Lemma 9.8.2 and Proposition 9.8.6.
- The section uses every repair of the report: the approximants of Theorem 9.58.4, part 3, with the bound $\max(\kappa_L(s), n)$ and the case $s \in L$; the remark on the direction of Proposition 9.58.5, part 1, that needs no Krasner hypothesis; the citation of Theorem 9.10.16, part 3, for $\lambda_1 < \infty$ in Theorem 9.58.6, and the removal of a condition that follows from condition (i), that $t_2$ is transcendental over $L_{t_1}$; the tower of Theorem 9.58.6, not claimed to come from Proposition 9.5.11; the henselization in Proposition 9.58.5, part 2; case B of the candidate, proved through Theorem 9.58.2, in the place of a dichotomy; the datum read as a sufficient condition for M (Remark 9.58.12, item 2); the statement of Question 9.11.19 as a question on cell 4 and the datum; the separation of the dense case and the case of transcendental type in Proposition 9.58.9; "the same two gaps" in Remark 9.58.11; the status of Corollary 9.58.10; and the new wording of Question 9.11.19.
- Proposition 9.58.9, Corollary 9.58.10 and Remark 9.58.11 use Theorems 9.53.2 and 9.53.5 and Corollaries 9.53.3 and 9.53.7. Corollary 9.58.10 is conditional on an open hypothesis.
- Left out: the earlier form of the candidate theorem, with a case A in which (C) holds, because case A never occurs (Theorem 9.58.7, part 4); the heuristic for case B, because case B is now proved; the bookkeeping of the notes on the plan of the project; and the remarks of the notes on the open map of the project, which the project has already applied.
- In Lean (tamnd/singularity-lean#1192): Theorem 9.58.2, part 1, with $i = 1$, only for the field $F_{ex}$ of the Lean form of Setting 9.71.6, and from the named statement `Singularity.T5ExchangeFailureHahn.CriterionPartThree` (Theorem 9.11.3, part 3), which is not proved. The other statements of this section are not in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. A Krasner limit over a completion $L_u$ lies in $\hat F^p(x, u)$, because separable elements over $L_u$ lie there and the field is closed. A generator in $\hat F^p$ of the other cannot be the separable side of (C), and only the separable side can carry (C). So transcendental Krasner limits never satisfy (C). The rest of the section uses this to describe (O1-K) and to build a symmetric candidate.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the completeness of finite extensions of a complete field of rank one, in Lemma 9.58.1 and Proposition 9.58.5, and Krasner's lemma and the facts on henselizations, through Theorems 4.2.9 and 4.2.11.
- [Lan02] S. Lang, Algebra, revised third edition, Springer (2002). Used: the theorem of the primitive element for separable extensions, through the proof of Proposition 9.5.11, and separable and purely inseparable elements in Lemma 9.58.1.
- [Du] A. Dutta, Extensions of valuations to rational function fields over completions, arXiv 2203.04801. Not used. Proposition 1.5 of [Du] is no longer needed for the statements of Section 9.11 on (O1-K) (Corollary 9.16.4), and this section uses Theorem 9.16.2 in its place.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Not used. Earlier versions used Lemma 2.4, through Corollary 9.15.18, in Corollary 9.58.10, item 3. That item now has the hypothesis $\delta(F) = 1$ and uses Section 9.103 in its place, and it is open at $\delta = 2$. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Used: through Theorem 9.17.16, part 3, in Proposition 9.58.9, as the exact criterion for FIN on (O1).
