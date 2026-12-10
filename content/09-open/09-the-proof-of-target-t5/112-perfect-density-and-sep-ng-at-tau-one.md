---
title: "Perfect density and (SEP-NG) at tau = 1"
nodes: []
sources: [EP, Lan02, Kuh10, KT18]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Perfect density and (SEP-NG) at $\tau = 1$

Section 9.102 gave a method for the separable steps over an NG base $F' = k(x, s_1, s_2)$ with $\tau(F') = 1$. A finite separable step $L$ over $N' = h(F')$ descends to the first level $h(K_0(s_i))$ of one coordinate, and Theorem 4.1.2 then gives $L$ a henselian rational form. The descent needs one input: the field $A_{N'}(s_i)$ of the elements of $N'$ that are algebraic over $K_0(s_i)$ must be dense in $N'$ (Corollary 9.102.22). This density holds at $\delta = 1$ (Corollary 9.103.14) and on the Krasner class (Proposition 9.102.24). Section 9.104 showed that it can fail at $\delta = 2$. So (SEP-NG)$_{\tau=1}$ and Question 9.99.18 stayed open at $\delta = 2$ outside the Krasner class.

This section closes that case. The main observation is that the descent does not need density. It needs only that each element of $N'$ is a limit of elements that are purely inseparable over the algebraic part. We call this *perfect density*. Purely inseparable elements are invisible to separable extensions: the Frobenius map $y \mapsto y^{p^e}$ moves them back into the algebraic part and does not change a separable step. Section 9.103 proved, with no outside input, that perfect density always holds in an order where $\partial_1$ is not continuous. Together these two facts give (SEP-NG) at every NG base with $\tau = 1$, for every $p$ and every $\delta$.

We prove these things.

- The class where density can fail (Proposition 9.112.1). At the NG bases with $\tau = 1$ and $\delta = 2$ outside the Krasner class, both derivations are not continuous and the data are bi-closed. The part of this class inside (O) is R_bi. No member of the class is known.
- Perfect descent (Lemma 9.112.3). Let $N'$ be henselian, let $A = A_{N'}(K_1)$, and let $N'$ lie in the closed perfect hull $P(\hat A)$. Then each finite separable extension $L$ of $N'$ is $N'(\beta)$, with $\beta \in L$ a root of a monic separable polynomial over $A$ of degree $[L : N']$. Remark 9.112.4 gives a second proof by absolute Galois groups.
- Theorem S with perfect density (Theorem 9.112.6). Theorem 9.102.3 holds with its condition (ii) replaced by $N' \subseteq P(\hat A_{N'}(s_i))$.
- Perfect density at $\tau = 1$ (Proposition 9.112.7). For data of T5-R with $\partial_1$ not continuous, $\hat F' \subseteq P(\hat A_{N'}(s_2))$.
- (SEP-NG)$_{\tau=1}$ (Theorem 9.112.9). Each finite separable immediate extension of $h(F')$ is HR, at every NG base $F'$ with $\tau = 1$, for every $p$ and every $\delta$. So (HR-R) holds for all data of T5-R with $\tau = 1$, and Question 9.99.18 has the answer yes (Corollary 9.112.11).
- The converse of the descent lemma fails (Corollary 9.112.12). At the swapped data of $F_\pi$ every finite separable step descends to one coordinate, but the algebraic part over that coordinate is not dense. So Question 9.102.37 has the answer no. Example 9.112.13 checks one Artin-Schreier step by hand.
- The limits of the method (Proposition 9.112.14). At $\tau = 2$ perfect density fails for every coordinate, so the method gives nothing for (SEP-NG)$_{\tau=2}$ or (SEP). At $\delta = 1$ perfect density is density.

No proof here uses [KT18, Lemma 2.4], (LOC), (LOC*), Proposition 9.55.7, part 2, the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes. No proof uses property M or the Krasner class.

### Setting

We keep the setting of Sections 9.102 and 9.103. So $k$ is algebraically closed of characteristic $p > 0$, $x = (x_1, \dots, x_m)$ has values that form a basis of $\Gamma$, and $K_0 = k(x)$. The valuation $\nu$ has rank one and real values. The field $\tilde\Omega$ is an algebraic closure of $\hat F$ with the unique extension of $\nu$, and $\mathbb{M}$ is its completion. It is complete and algebraically closed. All henselizations are taken in $\tilde\Omega$, and all closures in $\mathbb{M}$. We write $h(B)$ for the henselization of a field $B \subseteq \tilde\Omega$ and $\hat B$ for its closure. HR, the NG bases and (SEP-NG) are as in Definition 9.99.1. For data of T5-R we have $m \ge 2$ (Theorem 9.2.4). The deficit is $\delta(F) = m + 2 - \log_p[\hat F : \hat F^p]$ (Definition 9.78.1).

The algebraic part. For a field $L \subseteq \mathbb{M}$ and a subfield $K_1 \subseteq L$ we put

$$A_L(K_1) = \{a \in L : a \text{ is algebraic over } K_1\},$$

and $A_L(u) = A_L(K_0(u))$, as in Part F of Section 9.102. This is a field.

Hulls. For a subfield $L_0 \subseteq \mathbb{M}$ we write $L_0^a$ for its algebraic closure in $\mathbb{M}$, $L_0^s$ for its separable closure in $\mathbb{M}$, and $L_0^{1/p^\infty} = \bigcup_{e \ge 0}L_0^{1/p^e}$ for its perfect hull. We put $C(L_0) = \overline{L_0^a}$. If $L_0$ is complete, $P(L_0)$ is the closure of $L_0^{1/p^\infty}$, the closed perfect hull of Definition 9.80.1. It is a closed and perfect field (Lemma 9.80.2, part 1). For $S \subseteq \mathbb{M}$, $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$, and $L_u$ is the closure of $K_0(u)$ (Definition 9.8.1). The field $\operatorname{cl}(S)$ is complete and algebraically closed (Lemma 9.8.2, part 1).

The Krasner class. For data $(x, t_1, t_2)$ of T5-R and $L = L_{t_2}$, the element $t_1$ is Krasner approximable over $L$ if there are $a_n \in \mathbb{M}$, separable algebraic over $L$, with $\nu(t_1 - a_n) \to \infty$ and $\nu(t_1 - a_n) > \kappa_L(a_n)$ for each $n$. An NG base $F' = k(x, s_1, s_2)$ with $\tau(F') = 1$ lies in the *Krasner class* if, for one order $(s_a, s_b)$ of its coordinates, $s_a$ is Krasner approximable over $L_{s_b}$ (the text before Proposition 9.102.24). As in Section 9.107, $t_1$ is *weak* over $L$ if it is not Krasner approximable over $L$.

We use these standard facts.

- (K) Krasner's lemma over a henselian field, in the form of Lemma 9.5.27. Let $H$ be henselian, let $B \subseteq H$, let $g \in B[X]$ be separable with a root $\eta$, and let $y \in H$ satisfy $\nu(y - \eta) > \nu(\eta' - \eta)$ for each root $\eta' \ne \eta$ of $g$. Then $\eta \in H$. This is a form of Theorem 4.2.9.
- (H) A henselian subfield of $\tilde\Omega$ contains $h(B)$ for each subfield $B$ of it. A field algebraic over a henselian field is henselian. A complete field of rank one is henselian, and a finite extension of it is complete. If $N$ is dense in $\hat N$ and $L = N(w)$ is finite over $N$, then $\hat N(w)$ is the closure of $L$ (Setting of Section 9.102).
- (Fact A) If $H \subseteq \mathbb{M}$ is henselian, then each element of $\hat H$ that is separable algebraic over $H$ lies in $H$ (Section 9.16, Fact A).
- (Frob) For $y, z \in \mathbb{M}$ and $e \ge 0$, $\nu(y^{p^e} - z^{p^e}) = p^e\nu(y - z)$. The map $y \mapsto y^{p^e}$ is an injective ring map of $\mathbb{M}$ into itself, and it is a bijection, since $\mathbb{M}$ is perfect.

### Part A. Why density failed at $\delta = 2$

We first recall where the method of Section 9.102 stopped. Let $F' = k(x, s_1, s_2)$ be an NG base with $\tau(F') = 1$, and put $N' = h(F')$. Theorem S (Theorem 9.102.3) makes a finite separable immediate extension $L$ of $N'$ HR when $\operatorname{dist}(s_i, K_0) < \infty$ and when $N'$ lies in the closure of $A_L(s_i)$. By Theorem 9.102.21 and Corollary 9.102.22, this second condition is the density of $A = A_{N'}(s_i)$ in $N'$, for one $L$ or for all of them. In an order where $\partial_1 = d/ds_1$ over $K_0(s_2)$ is not continuous, Theorem 9.102.25 gives a dichotomy: either $A_{N'}(s_2)$ is dense, or its closure $L'$ and $s_1$ are a counterexample to the local statement (LOC*).

Section 9.103 studied the second case. Let $L'$ be the closure of $A_{N'}(s_2)$, and let $L' \ne \hat F'$. Then $s_1 \in P(L') \setminus L'$ (Corollary 9.103.13). At $\delta = 1$ this is impossible, so the density holds (Corollary 9.103.11). At $\delta = 2$ the field $\hat F'$ is the closure of an infinite tower $F_0 = L' \subseteq F_1 \subseteq \cdots$ of purely inseparable steps of degree $p$ (Theorem 9.103.19). This is the exceptional tower.

Section 9.104 showed that the tower occurs. Take the field $F_\pi$ of Setting 9.80.11 with $q_n = p$ for all $n$, in the order $(s_1, s_2) = (t_2, t_1)$. Then $F_\pi$ is an NG base with $\tau = 1$ in both orders, and both derivations are not continuous (Theorem 9.104.7). The closure of $A_{h(F_\pi)}(t_1)$ is $L_{t_1}$, and it is not dense in $\hat F_\pi$ (Theorem 9.104.8, part 1). The steps of the tower are $F_j = L_{t_1}(\sigma_j)$, where $\sigma_j$ is the element $s_j$ of Setting 9.80.11 and $\sigma_j^{p^j} = t_1 - d_j$ (Theorem 9.104.8, part 3). We write $\sigma_j$ here to avoid a clash with the coordinates $s_1, s_2$. So (LOC*), (LOC) and Proposition 9.55.7, part 2, are false, and the route of Section 9.102 through density is closed at $\delta = 2$.

The swapped $F_\pi$ itself was not a problem: in the order $(t_1, t_2)$ it lies in the Krasner class, so (SEP-NG) holds at it by Proposition 9.102.24. The open class was the class of the NG bases with $\tau = 1$ and $\delta = 2$ outside the Krasner class. The next proposition collects what is known about it. Its parts are not inputs of the main theorem. They show why a direct attack on this class was hard: its members, if any exist, have the exceptional tower in both orders, and inside (O) they are exactly the fields of the bi-closed residue R_bi of Section 9.107.

Let $\mathcal N_2$ be the class of the NG bases $F' = k(x, s_1, s_2)$ with $\tau(F') = 1$ and $\delta(F') = 2$ that lie outside the Krasner class. So $s_1$ is not Krasner approximable over $L_{s_2}$, and $s_2$ is not Krasner approximable over $L_{s_1}$. The class is defined through a presentation of the base.

**Proposition 9.112.1 (the class $\mathcal N_2$).** Let $F' = k(x, s_1, s_2) \in \mathcal N_2$, and put $N' = h(F')$.

1. Both derivations $\partial_1 = d/ds_1$ over $K_0(s_2)$ and $\partial_2 = d/ds_2$ over $K_0(s_1)$ are not continuous, and the data are bi-closed: $F' \subseteq \operatorname{cl}(s_1) \cap \operatorname{cl}(s_2)$. Also $[\hat F' : \hat F'^p] = p^m$ and $\hat F' = \hat F'^p(x)$, so $s_1, s_2 \in \hat F'^p(x)$.
2. The swapped data $(x, s_2, s_1)$ are again data of T5-R, and they give again a member of $\mathcal N_2$.
3. In each order in which the algebraic part over the second coordinate is not dense, the conclusions of Theorem 9.103.19 hold. In particular $\hat F' \subseteq P(L')$, where $L'$ is the closure of that algebraic part, and the exceptional tower occurs.
4. $\mathcal N_2 \cap (O) = $ R_bi. Each field of R_bi lies in (O1-bi, disc).
5. $\mathcal N_2 \setminus (O)$ is the set of the members of $\mathcal N_2$ that have a datum of Theorem 9.4.6.
6. No member of $\mathcal N_2$ is known. The field $F_\pi$ lies in the Krasner class for every $p$ and every admissible choice. The field $F_{ex}$ lies in the Krasner class and has $\delta = 1$. The fields of (O1-K) and their swapped data lie in the Krasner class.

Status: a result of this project from the ng1d2 research notes, checked by the second referee report on them, with its repairs, which we apply: part 2 cites Corollary 9.10.10, part 1, and Definition 9.8.1 for the order independence of (C) and $\tau$, and the status names the inputs of parts 4 and 6. The results that we cite carry the status given there. Part 4 uses Theorem 9.107.4 and Corollary 9.105.53, part 3. In the notes the inclusion of R_bi in the class came from a corollary of the cp3h research notes with the status of Corollary 9.101.27, so relative to Lemma 9.100.5. The handbook form Corollary 9.105.53, part 3, needs no outside input beyond [EP]. Part 6 at $p = 2$ is Theorem 9.107.54 and Corollaries 9.107.55 and 9.107.56, with the status given there. Whether $\mathcal N_2$ is empty is open (Question 9.112.15).

This statement is not in Lean.

*Proof.* (1) The data of an NG base are data of T5-R (Definition 9.99.1). By the first paragraph of the proof of Theorem 9.102.17, the swapped data are data of T5-R with the same $\hat F'$ and $\tau$. By Theorem 9.93.7, $\tau(F') = 1$ means that $\partial_1$ or $\partial_2$ is not continuous. After a swap, if needed, $\partial_1$ is not continuous. Corollary 9.103.20, part 1, with $\delta = 2$, then gives that both derivations are not continuous and that the data are bi-closed. By the definition of $\delta$, $\delta = 2$ means $[\hat F' : \hat F'^p] = p^m$. Theorem 9.12.2, part 4, gives $s_1, s_2 \in \hat F'^p(x)$. The field $\hat F'^p(x)$ is finite over the complete field $\hat F'^p$, so it is closed by (H). It contains $K_0(s_1, s_2)$, so it contains $\hat F'$, and $\hat F' = \hat F'^p(x)$.

(2) The swapped data are data of T5-R by Corollary 9.11.6, part 1, as in the first paragraph of the proof of Theorem 9.102.17. Condition (C) means $\hat F' = L_V$ for some $V$ (Corollary 9.10.10, part 1), and this does not refer to the order. The invariant $\tau$ is defined from $F'$ and $\mathbb{M}$ only (Definition 9.8.1). The deficit depends only on $\hat F'$ and $m$ (Proposition 9.101.9, part 3). The henselization $N'$ is the same, so it has no henselian good pair. The condition "outside the Krasner class" is stated for both orders, so it is symmetric.

(3) Theorem 9.103.19 needs data of T5-R, $\partial_1$ not continuous, $\delta = 2$, and an algebraic part that is not dense. By parts 1 and 2 the first three hold in both orders.

(4) Let $F' \in \mathcal N_2 \cap (O)$. Then $\delta(F') = 2$, $F'$ lies in (O), $s_1$ is weak over $L_{s_2}$ and $s_2$ is weak over $L_{s_1}$. By Theorem 9.107.4, $F'$ lies in R_bi. Conversely, let $F'$ lie in R_bi. By Corollary 9.105.53, part 3, $\delta(F') = 2$, the data are bi-closed, and $F'$ lies in (O1-bi, disc). Theorem 9.107.4 gives that $F'$ lies in (O) and that it is weak in both orders. The data are bi-closed, so $F' \subseteq \operatorname{cl}(s_2)$, and $\tau(F') \le 1$ by Definition 9.8.1. By Proposition 9.8.6, $\tau(F') \ne 0$. So $\tau(F') = 1$. A field of (O) has data of T5-R, and (C) fails for it (Definition 9.10.15). By Lemma 9.99.3, part 2, $F'$ is an NG base. It is weak in both orders, so it lies outside the Krasner class. So $F' \in \mathcal N_2$.

(5) A field of (O) is a field of cell 4 where (C) fails and no datum of Theorem 9.4.6 exists (Definition 9.10.15). Each NG base lies in cell 4, and (C) fails for it (Lemma 9.99.3, parts 1 and 2). So a member of $\mathcal N_2$ lies outside (O) exactly when it has a datum of Theorem 9.4.6.

(6) For $p \ge 3$, $t_1$ is Krasner approximable over $L_{t_2}$ at $F_\pi$ by Proposition 9.80.15. For every $p$, and in particular for $p = 2$, this is Theorem 9.107.54 and Corollary 9.107.56, and Corollary 9.107.55 adds that $F_\pi$ is not in R_bi. The field $F_{ex}$ is in the Krasner class (Theorem 9.71.10), and $\delta(F_{ex}) = 1$ (the proof of Corollary 9.102.18). The fields of (O1-K) and their swapped data are in the Krasner class (Proposition 9.102.24). $\square$

So the open class of Section 9.102 is small and rigid, but we cannot show that it is empty. The rest of this section does not need to know.

### Part B. The idea of perfect density

Look again at the swapped $F_\pi$. The algebraic part $A = A_{h(F_\pi)}(t_1)$ is not dense. But each element of $\hat F_\pi$ is a limit of elements of the fields $K_0(\sigma_j)$, and $\sigma_j^{p^j} = t_1 - d_j$. So each element of $\hat F_\pi$ is a limit of elements $y$ with $y^{p^j} \in K_0(t_1)$ for some $j$. In the language of Section 9.80, $\hat F_\pi \subseteq P(\hat A)$.

Now let $L = N'(\alpha)$ be a separable step over $N' = h(F_\pi)$. The proof of the descent lemma (Lemma 9.102.2) replaces the minimal polynomial $f$ of $\alpha$ by a nearby polynomial $g$ with coefficients in $A$, and Krasner's lemma moves a root of $g$ into $L$. Here we cannot find coefficients in $A$. But we can find coefficients $g_j$ with $g_j^{p^e} \in A$ for one $e$. The polynomial $g$ is then no longer over $N'$. It is over a purely inseparable extension $K_e$ of $\hat N'$. Krasner's lemma still works over $K_e$, because $K_e$ is henselian. It gives a root $\alpha'$ of $g$ with $\alpha \in K_e(\alpha')$. Now apply the Frobenius map $y \mapsto y^{p^e}$. It sends $g$ to a polynomial $g^\sharp$ with coefficients in $A$, it sends $\alpha'$ to a root $\beta$ of $g^\sharp$, and it sends $K_e$ into $\hat N'$. A separable extension does not see the Frobenius map, because $\alpha$ lies in $\hat N'(\alpha^{p^e})$. So $\beta$ generates the same separable step.

The simplest case shows the mechanism with no Krasner argument. Let $\alpha^p - \alpha = a$ with $a \in N'$, let $q = p^e$, and suppose that $b \in A^{1/q}$ is close to $a$. Then $\alpha^q$ is a root of $X^p - X - a^q$, and $a^q - b^q$ lies in $N'$ and has positive value. By Hensel's lemma there is $z \in N'$ with $z^p - z = a^q - b^q$. So $\beta = \alpha^q - z$ satisfies $\beta^p - \beta = b^q$, with $b^q \in A$, and $N'(\beta) = N'(\alpha^q) = N'(\alpha)$. Exercise 3 asks for the details.

This suggests the following definition. It weakens the density of the algebraic part to the density of its perfect hull.

**Definition 9.112.2 (perfect density).** Let $N' \subseteq \tilde\Omega$ be a henselian field, let $K_1 \subseteq N'$ be a subfield, and put $A = A_{N'}(K_1)$. We say that $A$ is *perfectly dense* in $N'$ if

$$\text{(PD)} \qquad N' \subseteq P(\hat A).$$

Status: a definition written for this section. The condition (PD) is the condition of the perfect descent lemma of the ng1d2 research notes.

This statement is not in Lean.

If $A$ is dense in $N'$, then $N' \subseteq \hat A \subseteq P(\hat A)$, so $A$ is perfectly dense. The converse fails: at the swapped $F_\pi$ the field $A_{h(F_\pi)}(t_1)$ is perfectly dense and not dense (Corollary 9.112.12). The closure $\hat A$ is complete (Lemma 9.102.20), so $P(\hat A)$ is defined. Since $P(\hat A)$ is closed, (PD) holds if and only if $\hat N' \subseteq P(\hat A)$.

### Part C. Perfect descent

**Lemma 9.112.3 (perfect descent).** Let $N' \subseteq \tilde\Omega$ be a henselian field, let $K_1 \subseteq N'$ be a subfield, put $A = A_{N'}(K_1)$, and assume (PD): $N' \subseteq P(\hat A)$. Let $L \subseteq \tilde\Omega$ be a finite separable extension of $N'$, and put $n = [L : N']$. Then there are a monic separable polynomial $g^\sharp \in A[X]$ of degree $n$ and a root $\beta \in L$ of $g^\sharp$ with $L = N'(\beta)$. In particular $\beta$ is separable algebraic over $A$, so it is algebraic over $K_1$.

Status: a result of this project from the ng1d2 research notes, checked by the first referee report on them, with its repairs R1, R2 and R3, which we apply: Step 3 cites Lemma 9.5.27 with its parameters, Step 3 contains the proof of the linear disjointness and says that only one inclusion is needed, and the statement no longer names the exponent $e$. It is elementary, and it needs no outside input. It does not use immediacy, finite $p$-degree, or the data of T5-R.

This statement is not in Lean.

*Proof.* If $n = 1$, take $\beta = 0$ and $g^\sharp = X$. Let $n \ge 2$.

Step 0 (the approximating fields). Let $e \ge 0$. By (Frob), $\nu(y^{1/p^e} - z^{1/p^e}) = \nu(y - z)/p^e$ for $y, z \in \mathbb{M}$. The field $A$ is dense in $\hat A$, so $A^{1/p^e}$ is dense in $\hat A^{1/p^e}$. So $\hat A^{1/p^\infty}$ lies in the closure of $\bigcup_eA^{1/p^e}$, and $P(\hat A)$ is the closure of $\bigcup_eA^{1/p^e}$. This union is increasing.

Step 1 (the degree does not drop over $\hat N'$). Choose $\alpha$ with $L = N'(\alpha)$, and let

$$f = X^n + \sum_{j<n}f_jX^j \in N'[X]$$

be its minimal polynomial over $N'$. It is separable. Let $\alpha = \alpha_1, \alpha_2, \dots, \alpha_n$ be its roots in $\tilde\Omega$. Let $M \subseteq \tilde\Omega$ be the splitting field of $f$ over $N'$. It is finite and Galois over $N'$. The field $M \cap \hat N'$ is separable algebraic over $N'$, and it lies in $\hat N'$. So $M \cap \hat N' = N'$ by (Fact A). By the theorem on natural irrationalities [Lan02, Chapter VI, Theorem 1.12], restriction is an isomorphism of $\operatorname{Gal}(M\hat N'/\hat N')$ onto $\operatorname{Gal}(M/M \cap \hat N') = \operatorname{Gal}(M/N')$. The group $\operatorname{Gal}(M/N')$ acts transitively on the roots of the irreducible polynomial $f$. So $\operatorname{Gal}(M\hat N'/\hat N')$ does too, and $f$ is irreducible over $\hat N'$. So $[\hat N'(\alpha) : \hat N'] = n$. By (H), $\hat N'(\alpha)$ is the closure $\hat L$ of $L$.

Step 2 (approximation). Put $\kappa = \max_{j \ge 2}\nu(\alpha - \alpha_j)$. It is a real number, since the roots are distinct. Put $c = \min(0, \nu(\alpha))$. The discriminant is a polynomial with integer coefficients in the coefficients, and $\operatorname{disc}(f) \ne 0$. So there is a real $M_1$ such that each monic $g = X^n + \sum_jg_jX^j \in \mathbb{M}[X]$ with $\nu(g_j - f_j) > M_1$ for all $j$ has $\operatorname{disc}(g) \ne 0$. Choose a real $M_0 > \max(M_1, n\kappa - nc)$. Each $f_j$ lies in $N' \subseteq P(\hat A)$. By Step 0, and since the union there is increasing, there are one $e \ge 0$ and elements $g_j \in A^{1/p^e}$ with $\nu(g_j - f_j) > M_0$ for $j = 0, \dots, n - 1$. Put $g = X^n + \sum_jg_jX^j$. Then $\operatorname{disc}(g) \ne 0$. Since $f(\alpha) = 0$,

$$g(\alpha) = g(\alpha) - f(\alpha) = \sum_{j<n}(g_j - f_j)\alpha^j.$$

Here $\nu(\alpha^j) = j\nu(\alpha) \ge jc \ge nc$ for $j < n$, since $c \le 0$. So $\nu(g(\alpha)) > M_0 + nc > n\kappa$. Write $g = \prod_{l=1}^n(X - \gamma_l)$ with $\gamma_l \in \tilde\Omega$. Then $\sum_l\nu(\alpha - \gamma_l) > n\kappa$, so some root $\alpha'$ of $g$ has $\nu(\alpha - \alpha') > \kappa$.

Step 3 (Krasner over a purely inseparable extension of $\hat N'$). Put $K_e = \hat N'(A^{1/p^e})$, a subfield of $\mathbb{M}$. Each element of $A^{1/p^e}$ is purely inseparable over $A \subseteq \hat N'$. So $K_e$ is algebraic and purely inseparable over the complete field $\hat N'$, and it is henselian by (H). The polynomial $g$ lies in $K_e[X]$, so $\alpha'$ is algebraic over $K_e$, and $H = K_e(\alpha')$ is henselian by (H). It contains $N'$. Apply (K), that is Lemma 9.5.27, with $H = K_e(\alpha')$, $B = N'$, the separable polynomial $f$, the root $\eta = \alpha$ and $y = \alpha'$. Its hypothesis says $\nu(\alpha' - \alpha) > \nu(\alpha_j - \alpha)$ for each root $\alpha_j \ne \alpha$ of $f$. This is $\nu(\alpha' - \alpha) > \kappa$, which is Step 2. So

$$\alpha \in K_e(\alpha').$$

Only this inclusion is used below. In fact $K_e(\alpha) = K_e(\alpha')$. Indeed, $f$ stays irreducible over $K_e$. The coefficients of a monic factor of $f$ in $K_e[X]$ are polynomials in roots of $f$, so they are separable algebraic over $\hat N'$. They lie in $K_e$, so they are purely inseparable over $\hat N'$. So they lie in $\hat N'$, and $f$ is irreducible over $\hat N'$ by Step 1. So $[K_e(\alpha) : K_e] = n$. Also $[K_e(\alpha') : K_e] \le \deg g = n$, and $K_e(\alpha) \subseteq K_e(\alpha')$.

Step 4 (the Frobenius map). Put $q = p^e$, $\beta = \alpha'^q$ and

$$g^\sharp = X^n + \sum_{j<n}g_j^qX^j.$$

Each $g_j^q$ lies in $A$, so $g^\sharp \in A[X]$ is monic of degree $n$. The map $y \mapsto y^q$ is a ring map, so $g^\sharp(\beta) = g(\alpha')^q = 0$. The discriminant is a polynomial with integer coefficients in the coefficients, so $\operatorname{disc}(g^\sharp) = \operatorname{disc}(g)^q \ne 0$. So $g^\sharp$ is separable, and $\beta$ is separable algebraic over $A$.

The map $y \mapsto y^q$ is an injective ring map. It maps the field $K_e(\alpha')$ onto the field $K_e^q(\beta)$. By Step 3, $\alpha^q \in K_e^q(\beta)$. Here $K_e^q = \hat N'^q(A)$, since $(A^{1/q})^q = A$. This field lies in $\hat N'$, because $A \subseteq \hat N'$. So $\alpha^q \in \hat N'(\beta)$. The element $\alpha$ is separable over $\hat N'$, so it is separable over $\hat N'(\alpha^q)$. It is a root of $X^q - \alpha^q$, so it is also purely inseparable over $\hat N'(\alpha^q)$. So $\alpha \in \hat N'(\alpha^q) \subseteq \hat N'(\beta)$. Hence $\hat L = \hat N'(\alpha) \subseteq \hat N'(\beta)$. Also $[\hat N'(\beta) : \hat N'] \le \deg g^\sharp = n = [\hat L : \hat N']$ by Step 1. So $\hat N'(\beta) = \hat L$.

Step 5 ($\beta \in L$). We have $\beta \in \hat L$. The element $\beta$ is separable algebraic over $A$, and $A \subseteq N' \subseteq L$, so $\beta$ is separable algebraic over $L$. The field $L$ is algebraic over the henselian field $N'$, so it is henselian by (H). By (Fact A), $\beta \in L$.

Step 6 ($L = N'(\beta)$). We have $N'(\beta) \subseteq L$. The degree of $\beta$ over $N'$ is at least its degree over $\hat N'$, which is $[\hat N'(\beta) : \hat N'] = n$ by Step 4. So $[N'(\beta) : N'] \ge n = [L : N']$, and $N'(\beta) = L$. $\square$

The proof also shows that $g^\sharp$ is the minimal polynomial of $\beta$ over $N'$ and over $A$ (Exercise 5). If $A$ is dense, Step 2 works with $e = 0$, the field of Step 3 is $\hat N'$, and $g^\sharp = g$. Then the lemma is a form of Lemma 9.102.2. The new steps are Step 3 and Step 4. The coefficients $g_j$ lie in the base $K_e$ of the Krasner step, so the bound $[K_e(\alpha') : K_e] \le n$ is valid. The proof of Lemma 9.102.2 needs the same care: the base of the Krasner step must contain the coefficients of the approximating polynomial. The Frobenius map then brings the purely inseparable base $K_e$ back inside $\hat N'$.

**Remark 9.112.4 (a second proof by Galois groups).** Lemma 9.112.3 is the elementary form of three standard facts on absolute Galois groups. For a field $E \subseteq \mathbb{M}$ write $G_E$ for the Galois group of $E^s/E$.

1. If $H \subseteq \mathbb{M}$ is henselian, then restriction $G_{\hat H} \to G_H$ is an isomorphism. Injectivity: $H$ is separably closed in $\hat H$ by (Fact A), and natural irrationalities apply. Surjectivity: each finite separable extension of $\hat H$ is generated by a root of a separable polynomial close to one over $H$, by (K) and the density of $H$ in $\hat H$.
2. If $E$ is a field of characteristic $p$, then restriction $G_{E^{1/p^\infty}} \to G_E$ is an isomorphism, since $E^{1/p^\infty}/E$ is purely inseparable.
3. If $K$ is complete, then $G_{P(K)} \cong G_{K^{1/p^\infty}} \cong G_K$ by restriction. This is item 1 for the henselian field $K^{1/p^\infty}$, whose closure is $P(K)$, and item 2.

Now assume (PD). By Lemma 9.102.20, $\hat A \subseteq \hat N'$. By (PD), $\hat N' \subseteq P(\hat A)$, and $P(\hat A)$ is closed and perfect, so $P(\hat N') = P(\hat A)$. By item 3, restriction gives isomorphisms $G_{P(\hat A)} \to G_{\hat N'}$ and $G_{P(\hat A)} \to G_{\hat A}$, so restriction $G_{\hat N'} \to G_{\hat A}$ is an isomorphism. The field $A$ is relatively algebraically closed in the henselian field $N'$, so it is henselian. By item 1 for $N'$ and for $A$, restriction $G_{N'} \to G_A$ is an isomorphism. That this map is injective means that $N'A^s = N'^s$. So each finite separable extension $L$ of $N'$ is $N'A'$ for the finite separable extension $A' = L \cap A^s$ of $A$, with $[A' : A] = [L : N']$. A primitive element $\beta$ of $A'/A$ is the element of Lemma 9.112.3.

Status: a remark of this project from the first referee report on the ng1d2 research notes, which gives this second proof and finds that it agrees with the first. The ng1d2 research notes state it as a heuristic comparison. Items 1 to 3 are standard, and we use them only in this remark. The second referee report gives the same check in a short form.

This statement is not in Lean.

The descent of Lemma 9.112.3 does not put $N'$ in the closure of the algebraic part of $L$. The next remark makes this exact. It shows that there is no conflict with Theorem 9.102.21.

**Remark 9.112.5 (relation to Theorem 9.102.21).** Keep the setting of Lemma 9.112.3, and let $A$ be not dense in $N'$. The element $\beta$ lies in $A_L(K_1)$. By Theorem 9.102.21, part 1, $A_L(K_1) = A(b)$ for some $b$ with $[A(b) : A] \le n$. The polynomial $g^\sharp$ is the minimal polynomial of $\beta$ over $N'$, so it is irreducible over $A$, and $[A(\beta) : A] = n$. So $A(\beta) = A_L(K_1)$. By Theorem 9.102.21, part 2, the closure of $A_L(K_1)$ is $\hat A(\beta)$. By Theorem 9.102.21, part 3, $N'$ does not lie in $\hat A(\beta)$, since $A$ is not dense. So $L$ is generated over $N'$ by an element of $A_L(K_1)$, but condition (ii) of Theorem 9.102.3 fails for $L$. Lemma 9.112.3 avoids condition (ii). It does not prove it. Condition (ii) concerns the closure of $A_L(K_1)$, and (PD) concerns the larger field $P(\hat A)$.

Status: a remark of this project from the ng1d2 research notes, checked by the first referee report on them, with its repair R4, which we apply: the equality $A_L(K_1) = A(\beta)$ is derived from Theorem 9.102.21, part 1. It needs no outside input.

This statement is not in Lean.

### Part D. Theorem S with perfect density

The proof of Theorem S uses its condition (ii) only once: to get the output of Lemma 9.102.2. Lemma 9.112.3 gives the same output under (PD). So Theorem S holds with (PD) in place of (ii).

**Theorem 9.112.6 (Theorem S with perfect density).** Let $(x, s_1, s_2)$ be data of Target T5 with $m \ge 2$. Put $F' = k(x, s_1, s_2)$ and $N' = h(F')$, and let $L$ be a finite separable immediate extension of $N'$ in $\tilde\Omega$. Let $i \in \{1, 2\}$, put $A = A_{N'}(s_i)$, and assume:

- (i) $\operatorname{dist}(s_i, K_0) < \infty$;
- (ii$^\sharp$) $N' \subseteq P(\hat A)$, that is, $A$ is perfectly dense in $N'$.

Then there are $V \in L$ and a finite separable immediate extension $F_1$ of $K_0(s_i)$ inside $L$ with these properties.

1. $L = N'(\beta)$ for some $\beta \in F_1$.
2. $h(F_1) = h(k(x, V))$, and $\operatorname{dist}(V, K_0) < \infty$.
3. $L = h(k(x, V, s_{3-i}))$, and $x, V, s_{3-i}$ are algebraically independent over $k$. So $L$ is HR.

Also $L = N'L'$, where $L' = h(K_0(s_i))(\beta)$ is a finite separable extension of $h(K_0(s_i))$ inside $L$.

Status: a result of this project from the ng1d2 research notes, checked by the first referee report on them, with its repair R5, which we apply: the status names all inputs. It is relative to Theorem 4.1.2, so to [Kuh10], as Theorem 9.102.3 is. Its other inputs are Lemma 9.102.1, Lemma 9.112.3 and the text of the proof of Theorem 9.102.3, which need no outside input. The proof in this section has not had an outside reading.

This statement is not in Lean in general. The case $i = 2$, in the form that the proof of Theorem 9.112.9 uses, is `Singularity.T5PerfectDensity.exists_isHenselizationIn_of_isAlgebraic_holds` (tamnd/singularity-lean#2995), with no named hypothesis.

*Proof.* Let $n = [L : N']$. The proof of Theorem 9.102.3 begins with $\alpha^*$ and $f^*$ from Lemma 9.102.2. After that it uses only these properties: $\alpha^* \in L$, $f^*$ is a monic separable polynomial of degree $n$ with coefficients in $A_L(s_i)$, $f^*(\alpha^*) = 0$, and $L = N'(\alpha^*)$. Condition (ii) enters nowhere else.

The field $N'$ is henselian, and $K_1 = K_0(s_i) \subseteq N'$. By (ii$^\sharp$), Lemma 9.112.3 applies. It gives $\beta \in L$ and a monic separable $g^\sharp \in A[X]$ of degree $n$ with $g^\sharp(\beta) = 0$ and $L = N'(\beta)$. The coefficients of $g^\sharp$ lie in $A \subseteq A_L(s_i)$, and $\beta$ is algebraic over $K_0(s_i)$, so $\beta \in A_L(s_i)$. Put $\alpha^* = \beta$ and $f^* = g^\sharp$. By Lemma 9.102.1, $\beta$ and the coefficients of $g^\sharp$ are separable over $K_0(s_i)$.

The rest of the proof of Theorem 9.102.3 now applies word for word. The field $F_1 = K_0(s_i)(\text{the coefficients of } g^\sharp, \beta)$ lies in $L$, and it is finite and separable over $K_0(s_i)$. The extensions $L/N'$, $N'/F'$ and $F'/K_0$ are immediate, so $F_1/K_0(s_i)$ is immediate. This gives part 1. Theorem 4.1.2, part 1, with $t = s_i$ and $F_1$, has the same hypotheses as in Theorem 9.102.3, by (i) and $m \ge 2$. It gives $V$ with $h(F_1) = h(k(x, V))$ and $\operatorname{dist}(V, K_0) < \infty$. This is part 2. The field $G = h(k(x, V, s_{3-i}))$ lies in $L$ by (H). It contains $h(F_1)$, so it contains $s_i$ and $\beta$, and it contains $F'$, so $N'$. So $G \supseteq N'(\beta) = L$, and $G = L$. The field $L$ has transcendence degree $m + 2$ over $k$, so $x, V, s_{3-i}$ are algebraically independent. This is part 3.

The last claim is the last paragraph of the proof of Lemma 9.102.2 with $\alpha^* = \beta$: the field $L' = h(K_0(s_i))(\beta)$ is finite and separable over $h(K_0(s_i))$, it lies in $L$ by (H), and $N'L'$ contains $N'(\beta) = L$. $\square$

If $A_{N'}(s_i)$ is dense in $N'$, then (ii$^\sharp$) holds, and Theorem 9.112.6 gives Theorem 9.102.3. Corollary 9.112.12 shows that (ii$^\sharp$) is strictly weaker than density.

### Part E. Perfect density at $\tau = 1$

The perfect density that Theorem 9.112.6 needs is a theorem of Section 9.103. It holds in every order where $\partial_1$ is not continuous.

**Proposition 9.112.7 (perfect density at $\tau = 1$).** Let $(x, s_1, s_2)$ be data of T5-R such that $\partial_1 = d/ds_1$ over $K_0(s_2)$ is not continuous. Put $F' = k(x, s_1, s_2)$, $N' = h(F')$, $A = A_{N'}(s_2)$ and $L' = \hat A$. Then $\hat F' \subseteq P(L')$. So $A$ is perfectly dense in $N'$, and (ii$^\sharp$) of Theorem 9.112.6 holds with $i = 2$.

Status: a result of this project from the ng1d2 research notes, checked by the second referee report on them. It is relative to Theorem 9.12.2, part 3, which is a result of this project with the inputs listed there and has had no outside reading. The second referee report checked Theorem 9.12.2, part 3, by its own reading and found it correct (Remark 9.112.8). The other inputs, Lemma 9.102.20 and Theorem 9.103.4, need no outside input and are refereed.

Lean: the proposition for data of T5-R with $F \subseteq \operatorname{cl}(k(x, t_2))$ is the named statement `PerfectDensityOfClosure p`, and `Singularity.T5PerfectDensity.perfectDensityOfClosure_holds` proves it with no named hypothesis.

*Proof.* By Theorem 9.12.2, part 3, $F' \subseteq \operatorname{cl}(s_2)$. By Lemma 9.102.20 with $K_1 = K_0(s_2)$, the field $L'$ is complete, $L' \subseteq \hat N' = \hat F'$, and each element of $\hat F'$ that is separable algebraic over $L'$ lies in $L'$. The field $L'$ contains $K_0(s_2)$, so $K_0(s_2)^{ac} \subseteq L'^a$, and $\operatorname{cl}(s_2) \subseteq C(L')$. So $s_1 \in C(L')$.

Let $N$ be the closure of $L'(s_1)$. It lies in $\hat F'$. It contains $K_0(s_1, s_2) = F'$, so $N = \hat F'$. So $L'^s \cap N = L'$. Theorem 9.103.4 with $L_0 = L'$ and $t = s_1$ gives $s_1 \in P(L')$.

The field $P(L')$ is closed (Lemma 9.80.2, part 1). It contains $L'$, so it contains $K_0$ and $s_2$, and it contains $s_1$. So it contains $F'$ and its closure $\hat F'$. Finally $N' \subseteq \hat F'$, so (PD) holds. $\square$

Proposition 9.112.7 does not use $\delta$, $p$, the Krasner class, or (O). It is not new mathematics. Under $F' \subseteq \operatorname{cl}(s_2)$, Corollary 9.103.13 says that $A$ is not dense if and only if $s_1 \in P(L') \setminus L'$, and in the dense case $L' = \hat F'$. At $\delta = 2$ with $A$ not dense it is Theorem 9.103.19, part 4. The new idea of this section is to use it in place of density in Theorem S.

The only input of Proposition 9.112.7 that has had no referee report of its own is Theorem 9.12.2, part 3. Its "more exactly" part, the part that we use, has a short proof. We give it, so that the reader can check the whole chain.

**Remark 9.112.8 (a short proof of Theorem 9.12.2, part 3, in the form we use).** Let $(x, t_1, t_2)$ be data of T5-R, put $F = K_0(t_1, t_2)$, and let $\partial_1$ be the derivation of $F$ over $K_0(t_2)$ with $\partial_1t_1 = 1$. We show: if $F \not\subseteq \operatorname{cl}(t_2)$, then $\partial_1$ is continuous. The contrapositive is the claim that we use: if $\partial_1$ is not continuous, then $F \subseteq \operatorname{cl}(t_2)$.

So let $F \not\subseteq \operatorname{cl}(t_2)$. The field $\operatorname{cl}(t_2)$ is closed and contains $K_0(t_2)$, so $t_1 \notin \operatorname{cl}(t_2)$ (Lemma 9.8.2, part 3). So $t_1$ is not a limit of elements of $K_0(t_2)^{ac}$, and $\delta_1 = \operatorname{dist}(t_1, K_0(t_2)^{ac})$ is finite (Proposition 9.12.1, part 2). Let $0 \ne y \in F$, and write $y = f(t_1)/g(t_1)$ with $f, g \in K_0(t_2)[X]$. Split $f = c\prod_i(X - a_i)$ and $g = c'\prod_j(X - b_j)$ over $K_0(t_2)^{ac}$. The constants $c, c'$ are killed by $\partial_1$, so

$$\frac{\partial_1y}{y} = \sum_i\frac{1}{t_1 - a_i} - \sum_j\frac{1}{t_1 - b_j}.$$

Each term has value $-\nu(t_1 - a_i) \ge -\delta_1$ or $-\nu(t_1 - b_j) \ge -\delta_1$. So $\nu(\partial_1y) \ge \nu(y) - \delta_1$. This is Lemma 9.4.2 with $l = 1$, and Proposition 9.12.1, part 1. So $\partial_1$ is bounded with the constant $\delta_1$, and a bounded derivation is continuous (Lemma 9.11.2, part 1).

The argument is symmetric in the two coordinates, and it uses only that $t_1$ is transcendental over $K_0(t_2)$. It uses no $\delta$, no $p$, no Krasner class and no (O). It does not need Lemma 9.11.11, which enters only the first sentence of Theorem 9.12.2, part 3.

Status: a remark of this project from the second referee report on the ng1d2 research notes, which checks Theorem 9.12.2, part 3, by its own reading and finds it correct. It is a reading of the proof of Theorem 9.12.2 in Section 9.12 through Proposition 9.12.1 and Lemma 9.4.2, not a new result. It is not an outside reading.

This statement is not in Lean.

### Part F. (SEP-NG) at $\tau = 1$

Now the main theorem follows in a few lines. Every NG base with $\tau = 1$ has an order where $\partial_1$ is not continuous. In that order Proposition 9.112.7 gives perfect density, and Theorem 9.112.6 gives the HR form.

**Theorem 9.112.9 ((SEP-NG)$_{\tau=1}$).** Let $F' = k(x, s_1, s_2)$ be an NG base with $\tau(F') = 1$, for any $p$ and any $\delta(F')$, and put $N' = h(F')$. Then each finite separable immediate extension $L$ of $N'$ in $\tilde\Omega$ is HR. More exactly, in an order of the coordinates where $\partial_1$ is not continuous, there are $V \in L$ and $\beta \in L$, separable algebraic over $K_0(s_2)$, with

$$L = N'(\beta) = h(k(x, V, s_1)),$$

and $h(K_0(s_2))(\beta) \subseteq L$. Such an order exists. So (SEP-NG)$_{\tau=1}$ holds.

Status: a result of this project from the ng1d2 research notes, checked by the two referee reports on them. It is relative to Theorem 4.1.2, so to [Kuh10]; to Corollary 9.11.6, part 1, and so to Theorem 9.11.3 and Section 9.10, as in the proof of Theorem 9.102.17; to Theorem 9.93.7; and to Theorem 9.12.2, part 3, through Proposition 9.112.7. These are the inputs of Theorem 9.102.17 at $\delta = 1$, together with Theorem 9.12.2, part 3. Theorem 9.12.2 has had no outside reading, and the second referee report checked part 3 of it as correct (Remark 9.112.8). The proof uses no [KT18], no (LOC) or (LOC*), no Proposition 9.55.7, part 2, no property M and no Krasner class. The proof in this section has not had an outside reading.

Lean: the theorem is the named statement `SeparableNoGoodPairTauOne p`, and `Singularity.T5PerfectDensity.separableNoGoodPairTauOne_holds` proves it for each $p$ with no named hypothesis. The case $F \subseteq \operatorname{cl}(b)$ for one order of the coordinates is `Singularity.T5PerfectDensity.exists_isHenselizationIn_of_isInClosure_holds` (tamnd/singularity-lean#2995), with no named hypothesis.

*Proof.* The data of $F'$ are data of T5-R (Definition 9.99.1). By the first paragraph of the proof of Theorem 9.102.17, which uses Corollary 9.11.6, part 1, the swapped data $(x, s_2, s_1)$ are data of T5-R too, and $\operatorname{dist}(s_1, K_0) < \infty$ and $\operatorname{dist}(s_2, K_0) < \infty$. The swap does not change $N'$, $\hat F'$ or $\tau$.

By Theorem 9.93.7, $\tau(F') = 2$ if and only if $\partial_1$ and $\partial_2$ are both continuous. Here $\tau(F') = 1$, so $\partial_1$ or $\partial_2$ is not continuous. If $\partial_1$ is continuous, we use the swapped data, whose derivation $\partial_1$ is the old $\partial_2$. So we can assume that $\partial_1$ is not continuous.

Proposition 9.112.7 gives (ii$^\sharp$) of Theorem 9.112.6 with $i = 2$, and (i) holds with $i = 2$, since $\operatorname{dist}(s_2, K_0) < \infty$. Also $m \ge 2$ (Theorem 9.2.4). Theorem 9.112.6 with $i = 2$ gives $V$ and $\beta$ with the stated properties. The element $\beta$ is separable algebraic over $K_0(s_2)$ by Lemma 9.102.1. $\square$

The swap is not even needed. Theorem 9.12.2, part 3, is symmetric, so if $\partial_2$ is not continuous, Proposition 9.112.7 for the swapped data gives (ii$^\sharp$) with $i = 1$, and (i) with $i = 1$ holds since $\operatorname{dist}(s_1, K_0) = \lambda_1(F') < \infty$ (Lemma 9.99.3, part 1).

The new data $F'' = k(x, V, s_1)$ have $h(F'') = L$. By Corollary 9.102.6, $F''$ is again an NG base with $\tau = 1$. So Theorem 9.112.9 applies again to the finite separable immediate extensions of $L$. This matches the induction of Theorem 9.99.7.

**Remark 9.112.10 (no case by $p$, and no use of property M).** Theorem 9.112.9 holds for every $p$. None of its inputs depends on $p$. Lemma 9.112.3 uses only (K), (Fact A) and (Frob). Theorem 9.103.4 and its Ax lemma (Lemma 9.103.3) need only a perfect base field, and they hold at $p = 2$. Lemma 9.102.20 and Theorem 9.12.2, part 3, have no hypothesis on $p$. So there is no special shape of a counterexample to (SEP-NG)$_{\tau=1}$ at $p = 2$.

The theorem does not use the Krasner class at any $p$. Proposition 9.102.24 is now one special case of it. At $p = 2$ the field $F_\pi$ lies in the Krasner class for every choice (Theorem 9.107.54), so Proposition 9.102.24 already covered it. Questions on the structure of $F_\pi$, such as Question 9.80.18, are not answered here.

The theorem does not use property M on R_bi, or the laws for budgets and depths of Sections 9.105 and 9.107. Conversely, it says nothing about M. By Corollary 9.105.53, part 1, CP3' is equivalent to M on R_bi. Property M asks for the density of $S_L$ in $\hat F$, and Theorem 9.112.9 replaces density by perfect density. So this section does not change the status of CP3'.

Status: a remark of this project from the ng1d2 research notes, checked by the second referee report on them. The claim on $F_\pi$ at $p = 2$ has the status of Theorem 9.107.54.

This statement is not in Lean.

### Part G. The corollaries

The first corollary answers Question 9.99.18. Theorem 9.99.7 reduces (HR-R) at $\tau = 1$ to (SEP-NG)$_{\tau=1}$.

**Corollary 9.112.11 ((HR-R) at $\tau = 1$).** (HR-R) holds for all data of T5-R with $\tau = 1$. So Question 9.99.18 has the answer yes, for every $\delta$ and every $p$.

Status: a result of this project from the ng1d2 research notes, checked by the second referee report on them, with its repair, which we apply: the result has the status of Theorem 9.99.7, together with that of Theorem 9.112.9.

This statement is not in Lean.

*Proof.* Theorem 9.99.7 with $\tau_0 = 1$, direction (b) implies (a). Statement (b) at $\tau_0 = 1$ is (SEP-NG)$_{\tau=1}$, which is Theorem 9.112.9. $\square$

The second corollary answers Question 9.102.37. That question asks whether a descent of all separable steps to one coordinate forces the density of the algebraic part over this coordinate. The swapped $F_\pi$ answers no.

**Corollary 9.112.12 (Question 9.102.37 has the answer no).** Let $F_\pi$ be the field of Setting 9.80.11 with $q_n = p$ for all $n$, and take the order $(s_1, s_2) = (t_2, t_1)$. Put $N' = h(F_\pi)$ and $A = A_{N'}(t_1)$. Then each finite separable extension $L$ of $N'$ in $\tilde\Omega$ has the form

$$L = N'(\beta) = N'L', \qquad L' = h(K_0(t_1))(\beta),$$

with $\beta \in L$ separable algebraic over $K_0(t_1)$ and $L'$ finite and separable over $h(K_0(t_1))$. But $A$ is not dense in $N'$. So the hypothesis of Question 9.102.37 holds for these data and $i = 2$, and its conclusion fails.

Status: a result of this project from the ng1d2 research notes, checked by the two referee reports on them. It is relative to the facts on $F_\pi$ of Section 9.104, with the status given there (the deficit-two note and its referee reports). It needs no outside input beyond them. Example 9.112.13 checks one Artin-Schreier step by hand.

This statement is not in Lean.

*Proof.* The choice $q_n = p$ satisfies the growth condition (Q) (the text after Definition 9.104.5). The swapped data are data of T5-R (Theorem 9.104.7, part 2), so they are data of Target T5. By Theorem 9.104.8, part 1, the closure of $A$ is $L_{t_1}$, and it is not dense in $\hat F_\pi$. So $A$ is not dense in $N'$. By Theorem 9.104.6, part 3, $\hat F_\pi \subseteq P(L_{t_1}) = P(\hat A)$. So $N' \subseteq P(\hat A)$, which is (PD) with $K_1 = K_0(t_1)$. Lemma 9.112.3 gives $\beta \in L$ with $L = N'(\beta)$, and $\beta$ is algebraic over $K_0(t_1)$. The elements $x, t_1, t_2$ are algebraically independent, so Lemma 9.102.1 shows that $\beta$ is separable over $K_0(t_1)$. The rest is the last paragraph of the proof of Lemma 9.102.2: $L' = h(K_0(t_1))(\beta)$ is finite and separable over $h(K_0(t_1))$, it lies in $L$ by (H), and $N'L' = L$. $\square$

The proof uses only Theorems 9.104.6, 9.104.7 and 9.104.8, part 1, which hold for every admissible choice with (Q). So the same conclusion holds for these choices. In the order $(t_1, t_2)$ the field $F_\pi$ lies in the Krasner class, and Proposition 9.102.24 gives the HR property through density of the other algebraic part. In the order $(t_2, t_1)$ the HR property now also follows from Theorem 9.112.6 with $i = 2$. The two routes agree on the conclusion.

The next example follows Lemma 9.112.3 on one Artin-Schreier step and makes each element explicit. Here the approximants come from the fields $K_0(\sigma_e)$ of Part A, and the Frobenius map sends them into $K_0(t_1)$.

**Example 9.112.13 (an Artin-Schreier step over the swapped $F_\pi$).** Keep Corollary 9.112.12, so $q_n = p$ and $\sigma_e^{p^e} = t_1 - d_e$ with $d_e \in K_0$. Write $\wp(Y) = Y^p - Y$. Let $c \in N'$, let $\alpha \in \tilde\Omega$ be a root of $\wp(Y) - c$, and put $L = N'(\alpha)$.

1. Choose $e \ge 0$ and $c' \in K_0(\sigma_e)$ with $\nu(c' - c) > 0$. This is possible, since $\bigcup_jK_0(\sigma_j)$ is an increasing union of fields that is dense in $\hat F_\pi$ (Theorem 9.104.6, part 3).
2. Put $b = c'^{p^e}$. Then $b \in K_0^{p^e}(\sigma_e^{p^e}) = K_0^{p^e}(t_1 - d_e) \subseteq K_0(t_1)$. Let $\beta$ be a root of $\wp(Y) - b$. It is separable algebraic over $K_0(t_1)$.
3. Put $w = \sum_{i=0}^{e-1}c'^{p^i}$. Then $\wp(w) = c'^{p^e} - c'$, so $\wp(\beta - \alpha - w) = b - c - (b - c') = c' - c$.
4. The value $\nu(c' - c)$ is positive. By Hensel's lemma in the complete field $\hat F_\pi$, the polynomial $\wp(Y) - (c' - c)$ has a root $z \in \hat F_\pi$, and its roots are $z + j$ with $j \in \mathbb{F}_p$. So $\beta - \alpha - w \in \hat F_\pi$. Also $w \in K_0(\sigma_e) \subseteq \hat F_\pi$ (Theorem 9.104.6, part 2). So $\beta - \alpha \in \hat F_\pi = \hat N'$.
5. The element $\beta - \alpha$ is separable algebraic over $N'$, since $\alpha$ and $\beta$ are. By (Fact A), $\beta - \alpha \in N'$. So $N'(\beta) = N'(\alpha) = L$.

So $L$ is generated over $N'$ by a root of $Y^p - Y - b$ with $b \in K_0(t_1)$. This is the conclusion of Corollary 9.112.12 for $L$, with $g^\sharp = Y^p - Y - b$. The proof uses neither density, nor (LOC), nor (LOC*), nor Proposition 9.55.7, part 2.

Status: an example of this project from the second referee report on the ng1d2 research notes, which gives it as an explicit test of Corollary 9.112.12. It is relative to Theorem 9.104.6, with the status given there.

This statement is not in Lean.

### Part H. What the method cannot do at $\tau = 2$

The method of this section has the same two halves as the method of Section 9.102: a descent to one coordinate, and Theorem 4.1.2 at the first level. Only the first half has changed. At $\tau = 2$ the new first half fails for the same reason as the old one, and at $\delta = 1$ it is the old one.

**Proposition 9.112.14 (perfect density at $\tau = 2$ and at $\delta = 1$).** Let $F' = k(x, s_1, s_2)$ be data of T5-R, and put $N' = h(F')$.

1. Let $\tau(F') = 2$. For each $u \in \mathbb{M}$ and each subfield $B$ of $\operatorname{cl}(u)$ with $B$ complete, $N' \not\subseteq P(B)$. In particular, for each $i \in \{1, 2\}$, $A_{N'}(s_i)$ is not perfectly dense in $N'$, and (ii$^\sharp$) of Theorem 9.112.6 fails for $s_i$. The same holds for every presentation $F''$ of Target T5 with $h(F'') = N'$.
2. Let $\tau(F') = 1$, $\delta(F') = 1$, and let $\partial_1$ be not continuous. Then $\hat A_{N'}(s_2) = \hat F'$. So (ii$^\sharp$) with $i = 2$ is the same as condition (ii) of Theorem 9.102.3, and Theorem 9.112.9 at these bases is the route of Theorem 9.102.17.

Status: a result of this project from the ng1d2 research notes, checked by the second referee report on them, where it is a consistency check. The general form of part 1 and the last sentence of part 1 are written for this section. Part 1 needs no outside input beyond Corollary 9.102.30 for the last sentence. Part 2 has the status of Corollary 9.103.14.

This statement is not in Lean.

*Proof.* (1) The field $\operatorname{cl}(u)$ is closed and algebraically closed (Lemma 9.8.2, part 1), so it is perfect. So $B^{1/p^\infty} \subseteq \operatorname{cl}(u)$, and $P(B) \subseteq \operatorname{cl}(u)$, since $\operatorname{cl}(u)$ is closed. If $N' \subseteq P(B)$, then $F' \subseteq \operatorname{cl}(u)$, and $\tau(F') \le 1$ by Definition 9.8.1. This contradicts $\tau(F') = 2$. The field $A_{N'}(s_i)$ lies in $K_0(s_i)^{ac} \subseteq \operatorname{cl}(s_i)$, so its closure lies in $\operatorname{cl}(s_i)$, and we can take $B = \hat A_{N'}(s_i)$ and $u = s_i$. For another presentation $F''$ with $h(F'') = N'$, Corollary 9.102.30 gives $\tau(F'') = 2$, and the same argument applies.

(2) Corollary 9.103.14, part 1, gives the density of $A_{N'}(s_2)$ in $\hat F'$. So $\hat A_{N'}(s_2) = \hat F'$ and $P(\hat A_{N'}(s_2)) \supseteq \hat F' \supseteq N'$. By Corollary 9.102.22, condition (ii) holds too. $\square$

So at $\tau = 2$ the first half of the method gives nothing, as Theorem 9.102.28 and Remark 9.102.31 lead one to expect. A form of the descent at $\tau = 2$ would need a coordinate $u$ and a complete field $B \subseteq \operatorname{cl}(u)$ with $N' \subseteq P(B)$, and part 1 excludes this. So Question 9.102.36 needs a different idea. For (SEP-NG)$_{\tau=2}$ and (SEP) this section changes nothing.

The class $\mathcal N_2$ of Part A no longer matters for (SEP-NG). It is still a natural object, since inside (O) it is R_bi.

**Question 9.112.15 (is the class $\mathcal N_2$ empty?).** Is there an NG base with $\tau = 1$ and $\delta = 2$ that lies outside the Krasner class?

Status: open. A question of this project from the ng1d2 research notes, checked by the second referee report on them. By Theorem 9.112.9 the answer does not matter for (SEP-NG)$_{\tau=1}$. By Proposition 9.112.1, part 4, a member inside (O) is a field of R_bi, so a negative answer would make R_bi empty, and CP3' would hold by Corollary 9.105.53, part 1. A member outside (O) has a datum of Theorem 9.4.6 (Proposition 9.112.1, part 5).

This statement is not in Lean.

### What stays open

1. (SEP-NG)$_{\tau=2}$ (Question 9.99.19) and (SEP) on cell 2. Perfect density fails at $\tau = 2$ for every coordinate and every presentation (Proposition 9.112.14, part 1). A descent at $\tau = 2$ is Question 9.102.36, and it needs a different idea.
2. Whether the class $\mathcal N_2$ is empty (Question 9.112.15). It no longer matters for (SEP-NG), but a negative answer would give CP3'.
3. Whether $F_{ex}^h$ has a proper finite separable immediate extension (Question 9.102.32).
4. The density questions of Section 9.102 as questions in their own right: the density of an algebraic part outside the Krasner class (Question 9.102.33), and a presentation in the Krasner class (Question 9.102.35). They are no longer needed for (SEP-NG).
5. An outside reading of Lemma 9.112.3, of Theorem 9.12.2, part 3, on which Theorem 9.112.9 rests, of Theorem 4.1.2, and of Section 9.10.
6. The Lean form of the statements of this section other than Theorem 9.112.6 with $i = 2$, Proposition 9.112.7 and Theorem 9.112.9.

### Exercises

1. Let $L_0 \subseteq \mathbb{M}$ be complete, and let $A_0$ be a dense subfield of $L_0$. Show that $P(L_0)$ is the closure of $\bigcup_eA_0^{1/p^e}$. *Hint:* (Frob) gives $\nu(y^{1/p^e} - z^{1/p^e}) = \nu(y - z)/p^e$. This is Step 0 of the proof of Lemma 9.112.3.
2. Let $u \in \mathbb{M}$, and let $B \subseteq \operatorname{cl}(u)$ be complete. Show that $P(B) \subseteq \operatorname{cl}(u)$. *Hint:* $\operatorname{cl}(u)$ is closed and algebraically closed (Lemma 9.8.2, part 1), so it contains $B^{1/p^e}$ for every $e$.
3. Let $N'$ be henselian, let $A \subseteq N'$ be a subfield, let $q = p^e$, and let $\alpha^p - \alpha = a$ with $a \in N'$. Let $b \in A^{1/q}$ with $\nu(b - a) > 0$. Show that $N'(\alpha) = N'(\beta)$ for a root $\beta$ of $Y^p - Y - b^q$. *Hint:* $\alpha^q$ is a root of $Y^p - Y - a^q$, and $a^q - b^q \in N'$ has positive value, so $Y^p - Y - (a^q - b^q)$ has a root $z \in N'$ by Hensel's lemma. Put $\beta = \alpha^q - z$. Then use that $\alpha$ is separable and purely inseparable over $N'(\alpha^q)$.
4. Let $K = k((t))$ with the $t$-adic valuation, inside a complete algebraically closed field. Let $u = \sum_{n \ge 1}t^{n - 1/p^n}$. Show that $u \in P(K)$ and that $u \notin K^{1/p^e}$ for every $e$. Then show that $N' = h(k(t, u))$ and $K_1 = k(t)$ satisfy (PD). *Hint:* the partial sums lie in $K^{1/p^n}$, and $\nu(u - \text{partial sum}) \to \infty$. The exponents of an element of $K^{1/p^e}$ lie in $p^{-e}\mathbb{Z}$. For (PD), the closure of $A_{N'}(k(t))$ contains the closure of $h(k(t))$, which is $K$.
5. In Lemma 9.112.3, show that $g^\sharp$ is the minimal polynomial of $\beta$ over $N'$, and over $A$. *Hint:* Step 6 gives $[N'(\beta) : N'] = n = \deg g^\sharp$. A polynomial over $A$ that is irreducible over $N'$ is irreducible over $A$.
6. Check the identity $\wp\big(\sum_{i=0}^{e-1}c^{p^i}\big) = c^{p^e} - c$ of Example 9.112.13. *Hint:* the map $\wp$ is additive, and $\wp(c^{p^i}) = c^{p^{i+1}} - c^{p^i}$, so the sum telescopes.
7. In Example 9.112.13, let $e = 0$, so $c' \in K_0(t_1)$. Show that then $w = 0$ and $\beta - \alpha$ is a root of $\wp(Y) - (c' - c)$. Why does this case not occur for every $c$? *Hint:* $K_0(t_1)$ is not dense in $\hat F_\pi$, since its closure is $L_{t_1}$ (Theorem 9.104.8, part 1).
8. Let $F'$ be an NG base with $\tau = 1$, and let $L$ and $V$ be as in Theorem 9.112.9. Show that Theorem 9.112.9 applies to the data $(x, V, s_1)$ and to each finite separable immediate extension of $L$. *Hint:* Corollary 9.102.6 shows that $k(x, V, s_1)$ is an NG base with $\tau = 1$.

### What this section does not prove

1. It does not prove or refute (SEP-NG)$_{\tau=2}$, (SEP) or Question 9.99.19. Proposition 9.112.14 shows only that perfect density does not reach them.
2. It does not decide whether the class $\mathcal N_2$ is empty, and it does not decide whether R_bi is empty.
3. It does not prove density of an algebraic part at the NG bases outside the Krasner class, so it does not answer Questions 9.102.33 and 9.102.35. It shows that (SEP-NG) does not need them.
4. It does not claim property M for any field, and it does not change the status of CP3'.
5. It does not decide whether $F_{ex}^h$ has a proper finite separable immediate extension (Question 9.102.32).
6. It does not rewrite the earlier sections. It adds status notes to Theorem 9.102.17, Corollary 9.102.18, Questions 9.99.18 and 9.102.37, and the lists of open items of Sections 9.99, 9.102, 9.103 and 9.104.
7. Its text gives no Lean proof. The Lean forms of Theorem 9.112.6 with $i = 2$, Proposition 9.112.7 and Theorem 9.112.9 are in their Lean lines.

### The next step

With (SEP-NG)$_{\tau=1}$ and (HR-R)$_{\tau=1}$ proved, the open part of T5-HR is the case $\tau = 2$: (SEP-NG)$_{\tau=2}$ and (SEP) on cell 2 (Theorem 9.99.7 with $\tau_0 = 2$). Proposition 9.112.14 shows that a descent to one coordinate cannot work there, for any presentation. So the next step needs a different first half: a way to make a separable step over a base with $\tau = 2$ HR without passing through a field of transcendence degree $m + 1$ that is dense in the perfect sense. A second task is an outside reading of the chain that Theorem 9.112.9 rests on: Lemma 9.112.3, Theorem 9.12.2, part 3, Theorem 9.103.4 and Lemma 9.102.20, together with Theorem 4.1.2.

### Status

- Proposition 9.112.1, Lemma 9.112.3, Remark 9.112.5, Theorem 9.112.6, Proposition 9.112.7, Theorem 9.112.9, Remark 9.112.10, Corollaries 9.112.11 and 9.112.12, Proposition 9.112.14 and Question 9.112.15 are results of this project from the ng1d2 research notes. The first referee report on them checked Lemma 9.112.3 and Theorem 9.112.6, and the second checked the rest. Both found no error.
- The repairs of the first referee report, which we apply: R1, the citation of Lemma 9.5.27 with its parameters in Step 3 of the proof of Lemma 9.112.3; R2, the proof of the linear disjointness and the remark that one inclusion is enough; R3, the exponent $e$ removed from the statement of Lemma 9.112.3; R4, the derivation of $A_L(K_1) = A(\beta)$ in Remark 9.112.5; R5, the inputs Lemma 9.102.1 and Lemma 9.112.3 in the status of Theorem 9.112.6.
- The repairs of the second referee report, which we apply: the citation of Corollary 9.10.10, part 1, and Definition 9.8.1 in part 2 of Proposition 9.112.1; the status of part 4 of Proposition 9.112.1, which names the dependence of the source on Corollary 9.101.27 and Lemma 9.100.5; part 6 of Proposition 9.112.1 at $p = 2$, which now cites Theorem 9.107.54 and Corollaries 9.107.55 and 9.107.56; the status of Corollary 9.112.11, which now has the status of Theorem 9.99.7.
- From the referee reports: the second proof of Lemma 9.112.3 by Galois groups (Remark 9.112.4, first report), the short proof of Theorem 9.12.2, part 3 (Remark 9.112.8, second report), the explicit test on the swapped $F_\pi$ (Example 9.112.13, second report), and the test field of Exercise 4 (first report).
- Written for this section: Definition 9.112.2, the general form of part 1 of Proposition 9.112.14, the exercises, Parts A and B as motivation, and the comparisons with Sections 9.102 to 9.104.
- Relativity: Theorem 9.112.6 is relative to Theorem 4.1.2, so to [Kuh10]. Theorem 9.112.9 is also relative to Corollary 9.11.6, part 1 (so Theorem 9.11.3 and Section 9.10), to Theorem 9.93.7, and to Theorem 9.12.2, part 3. Corollary 9.112.11 has the status of Theorem 9.99.7. Corollary 9.112.12 is relative to Section 9.104. Lemma 9.112.3 and Proposition 9.112.7, apart from Theorem 9.12.2, part 3, need no outside input.
- No proof uses [KT18, Lemma 2.4], (LOC), (LOC*), Proposition 9.55.7, part 2, Remark 9.86.16, or any statement that Section 9.104 refutes.
- Lean: Theorem 9.112.6 with $i = 2$, Proposition 9.112.7 and Theorem 9.112.9 are in Lean with no named hypothesis, in the forms of their Lean lines. The other statements of this section are not in Lean.
- No outside expert has read this section.

### Notes and references

Section 9.104 closed the route to (SEP-NG)$_{\tau=1}$ through density: at the swapped $F_\pi$ the algebraic part over one coordinate is not dense. But Section 9.103 had already shown that the algebraic part is always dense in the perfect sense, in an order where $\partial_1$ is not continuous. The perfect descent lemma shows that this is all that the descent needs. Purely inseparable approximations are harmless for separable steps: Krasner's lemma works over the purely inseparable extension $K_e$ of $\hat N'$, and the Frobenius map brings the result back. In the language of absolute Galois groups, $N'$, its completion, the closed perfect hull of its algebraic part and the algebraic part all have the same absolute Galois group (Remark 9.112.4). So (SEP-NG)$_{\tau=1}$ holds for every $p$ and every $\delta$, and the class of bases where density fails is no obstruction.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: a complete field of rank one is henselian, a field algebraic over a henselian field is henselian, and Hensel's lemma, in Lemma 9.112.3 and Example 9.112.13; through Corollary 9.105.53, part 3, in Proposition 9.112.1.
- [Lan02] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics 211, Springer, 2002. Used: Chapter VI, Theorem 1.12 (natural irrationalities), in Step 1 of the proof of Lemma 9.112.3 and in Remark 9.112.4; through Theorem 9.103.4 in Proposition 9.112.7.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.1.2, in Theorem 9.112.6 and the results that depend on it.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Not used as an input. Named because earlier forms of Theorem 9.102.17 and Corollary 9.102.18 used its Lemma 2.4, and Section 9.104 refutes the direction of that lemma that they used.

Cross-references: Section 4.1 (Theorem 4.1.2), Section 4.2 (Theorem 4.2.9), Section 9.4 (Lemma 9.4.2, Theorem 9.4.6), Section 9.5 (Lemma 9.5.27), Section 9.8 (Definition 9.8.1, Lemma 9.8.2, Proposition 9.8.6), Section 9.10 (Corollary 9.10.10, Definition 9.10.15), Section 9.11 (Lemma 9.11.2, Corollary 9.11.6), Section 9.12 (Proposition 9.12.1, Theorem 9.12.2), Section 9.16 (Fact A), Section 9.71 (Theorem 9.71.10), Section 9.78 (Definition 9.78.1), Section 9.80 (Definition 9.80.1, Lemma 9.80.2, Setting 9.80.11, Proposition 9.80.15), Section 9.93 (Theorem 9.93.7), Section 9.99 (Definition 9.99.1, Lemma 9.99.3, Theorem 9.99.7, Question 9.99.18), Section 9.101 (Proposition 9.101.9, Corollary 9.101.27), Section 9.102 (Lemmas 9.102.1, 9.102.2 and 9.102.20, Theorems 9.102.3, 9.102.17, 9.102.21 and 9.102.25, Corollaries 9.102.6, 9.102.18, 9.102.22 and 9.102.30, Proposition 9.102.24, Questions 9.102.33, 9.102.35, 9.102.36 and 9.102.37), Section 9.103 (Theorem 9.103.4, Lemma 9.103.3, Corollaries 9.103.11, 9.103.13, 9.103.14 and 9.103.20, Theorem 9.103.19), Section 9.104 (Definition 9.104.5, Theorems 9.104.6, 9.104.7 and 9.104.8), Section 9.105 (Corollary 9.105.53), Section 9.107 (Theorem 9.107.4, Theorem 9.107.54, Corollaries 9.107.55 and 9.107.56).
