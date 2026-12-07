---
title: "The fixed generator in the named case"
nodes: [SG0000001E]
sources: [KR23]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The fixed generator in the named case

Question 14.36.7 asks the following. Let $p \ge 3$, and assume that (Par) holds for a finite set $Z$. Is there a uniformizing model for $Z$ on which $dc$ itself is $p$-monomial? Section 14.36 also left open whether a pair of the setting can have a move of type (D) and $\rho = 0$ without being deeply ramified. This section tests both points on the pair of Theorem 14.27.4, which is the only pair of the setting where we know (Par). We find the following.

1. An explicit chain. In the named pair there is a chain of $p + 1$ polynomial rings $A_0 \subseteq A_1 \subseteq \cdots \subseteq A_p$ in four variables, each a uniformizing model of $\nu$. (Par) holds at the center of $A_0$, and for $p \ge 3$ the form $dc$ is not $p$-monomial there. (Par) fails at the centers of $A_1, \dots, A_{p-1}$. At the center of $A_p$ the form $dc$ is $p$-monomial, with the parameter $c\,t^{-p} - 1$ (Theorem 14.37.2). So the gap of Example 14.36.6 at a fixed ring occurs inside the setting, and it closes after $p$ blow-ups.
2. The answer to Question 14.36.7 for this pair is yes, for each $p$ and each $Z$, and each uniformizing model for $Z$ lies in a model on which $dc$ is $p$-monomial. This has the status of Theorem 3.48.7. For the sets $Z \subseteq A_p$ the model $A_p$ gives the answer with no use of Theorem 3.48.7 (Corollary 14.37.4).
3. The pair is not deeply ramified. Its completion $\hat F$ contains $\eta$, and $\hat F^p$ lies in the closure of $K = k(u, a_1, a_2, \dots)$, which does not contain $\eta$. So $\hat F$ is not perfect. The pair has $\rho = 0$ and a move of type (D), and its dependent defect length $\ell(h(F))$ is infinite (Theorem 14.37.3).

So the answer is the following. For the named pair, Question 14.36.7 has the answer yes, and the property M of $F$ is needed only for the sets $Z$ outside $A_p$. The named pair also shows that the case (D) with $\rho = 0$ does not imply deep ramification, so Theorem 14.36.10, part 1, has no converse. The pair lies in $\mathcal{D}_3$, so it is not a pair of the classes of Question 14.26.18, and it is not deeply ramified, so it says nothing on the deeply ramified case. Question 14.36.7 stays open for the pairs of the classes, part 1 of Question 14.26.18 stays open, and no case of kernel K3 is proved.

### The setting

Throughout, $k = \bar{\mathbb{F}}_p$, and we keep the notation of Example 14.27.3, Theorem 14.27.4 and Theorem 14.31.6. So $H = H_{\mathbb{Z}[1/p]}$, $K = k(u, a_1, a_2, \dots)$, $w = \sum_{i \ge 1}u^ia_i$, $E = k(u, w, \varphi)$, $t = \eta + \psi$, $F = E(t)$, $c = u^{-1}$ and $\eta = u^{-1/p}$. All fields lie in $H$, and $\bar A$ is the closure of a subfield $A$ in $H$. The terms *(Par) holds at $R$*, *$p$-monomial*, the set $V$, the cases (D), (N) and (R), and $\rho$ are as in Section 14.36. By Theorem 14.31.6, part 1, the pair is in the setting of Section 14.36.

Let $\varphi_0 \in k$ be the constant term of $\varphi \in k[[u]]$. We put
$$\tau = t^{-1}, \qquad \varphi' = \varphi - \varphi_0, \qquad u' = u\,t^p - 1, \qquad u_i = u\,\tau^{-i} \quad (1 \le i \le p - 1).$$

### An explicit chain of models

**Lemma 14.37.1 (the values and the relation).**

1. $\nu(u) = 1$, $\nu(w) = 1 - 1/p$, $\nu(\varphi')$ is a positive integer, $\nu(\tau) = 1/p$, and $\nu(u_i) = 1 - i/p$ for $1 \le i \le p - 1$.
2. $u' = u\,\psi^p$, so $\nu(u') \ge p + 1$, and $u = (1 + u')\,\tau^p$.
3. Each of the $p + 1$ sets $\{u, w, \varphi', \tau\}$, $\{u_i, w, \varphi', \tau\}$ for $1 \le i \le p - 1$, and $\{u', w, \varphi', \tau\}$ is algebraically independent over $k$ and generates $F$ as a field over $k$.

Status: proved here, given Example 14.27.3 and Theorem 14.27.4 and their proofs.

Lean: not in Lean.

*Proof.* (1) The value of $u$ is $1$. By Example 14.27.3, part 1, $\nu(a_i) = -p^{-i}$, so the term $u^ia_i$ of $w$ has the value $i - p^{-i}$. These values increase strictly with $i$, so $\nu(w) = \nu(ua_1) = 1 - 1/p$. The element $\varphi'$ lies in $uk[[u]]$, and it is not $0$, because $\varphi$ is transcendental over $k$. So its value is its order in $u$, which is a positive integer. We have $\nu(\eta) = -1/p$ and $\nu(\psi) \ge 1$, so $\nu(t) = -1/p$ and $\nu(\tau) = 1/p$. Then $\nu(u_i) = 1 - i/p$.

(2) We have $t^p = \eta^p + \psi^p = u^{-1} + \psi^p$, so $u\,t^p = 1 + u\psi^p$ and $u' = u\psi^p$. Its value is $1 + p\,\nu(\psi) \ge p + 1$. Multiply $u\,t^p = 1 + u'$ by $\tau^p$.

(3) By the proof of Theorem 14.27.4, $u, w, \varphi, t$ are algebraically independent over $k$, and $F = k(u, w, \varphi, t)$. Each of the $p + 1$ sets generates a field that contains $u$, $w$, $\varphi = \varphi' + \varphi_0$ and $t = \tau^{-1}$: for the second set use $u = u_i\tau^i$, and for the third set use part 2. So each set generates $F$. The field $F$ has the transcendence degree $4$ over $k$, and each set has four elements, so each set is algebraically independent. $\square$

**Theorem 14.37.2 (an explicit chain).** Put
$$A_0 = k[u, w, \varphi', \tau], \qquad A_i = k[u_i, w, \varphi', \tau] \quad (1 \le i \le p - 1), \qquad A_p = k[u', w, \varphi', \tau],$$
and let $R_i$ be the local ring of $A_i$ at the center of $\nu$.

1. Each $A_i$ is a polynomial ring over $k$ in the four given elements, and $A_0 \subseteq A_1 \subseteq \cdots \subseteq A_p \subseteq \mathcal{O}$. The center of $\nu$ on $A_i$ is the ideal generated by the four elements, and they form a regular system of parameters of $R_i$. So $A_i$ is a uniformizing model of $\nu$ for each finite set $Z \subseteq A_i$, and $R_i$ dominates $R_{i-1}$.
2. At $R_0$, (Par) holds, with the regular parameter $u = c^{-1} \in F^p(c) \setminus F^p$. We have $dc = -u^{-2}\,du$, and $dc$ is $p$-monomial at $R_0$ if and only if $p = 2$. For each $p$, $d(c^{p-1}) = u^{-p}\,du$ is $p$-monomial at $R_0$, with $\theta = (p - 1)c^{p-2} \in V$.
3. Let $1 \le i \le p - 1$. Then $c = u_i^{-1}\tau^{-i}$, and (Par) does not hold at $R_i$.
4. At $R_p$ we have
$$dc = -(1 + u')^{-2}\,t^p\,du',$$
so $dc$ is $p$-monomial at $R_p$, with $\mu = t$. The element $x = c\,\tau^p - 1 = (c - t^p)/t^p = -u'/(1 + u')$ lies in $F^p(c) \setminus F^p$, and it is a regular parameter of $R_p$.

Status: proved here, given Lemma 14.37.1, Theorem 14.31.6, part 1, Proposition 14.31.2 and Corollary 14.36.5.

Lean: not in Lean.

*Proof.* (1) By Lemma 14.37.1, part 3, each $A_i$ is a polynomial ring in the four elements, with the fraction field $F$. By Lemma 14.37.1, parts 1 and 2, the four elements have positive values, so $A_i \subseteq \mathcal{O}$, and the center $\mathfrak{m}_\nu \cap A_i$ contains the ideal $I_i$ that they generate. The ideal $I_i$ is maximal, because $A_i/I_i = k$, and the center is a proper ideal. So the center is $I_i$, and $R_i = (A_i)_{I_i}$ is a regular local ring of dimension $4$ with the residue field $k$ and the regular system of parameters given. For the inclusions, $u = u_1\tau$, $u_{i-1} = u_i\tau$ for $2 \le i \le p - 1$, and $u_{p-1} = u\,\tau^{1-p} = (1 + u')\tau$ by Lemma 14.37.1, part 2. Since $A_{i-1} \subseteq A_i$, we have $\mathfrak{m}_\nu \cap A_{i-1} = (\mathfrak{m}_\nu \cap A_i) \cap A_{i-1}$. So $R_{i-1} \subseteq R_i$, and $R_i$ dominates $R_{i-1}$.

(2) The element $c = u^{-1}$ is a monomial in the regular system $u, w, \varphi', \tau$, with the unit $1$ and the exponent vector $\alpha = (-1, 0, 0, 0)$. So the set $S$ of Proposition 14.31.2 is $\{1\}$. With $b = p - 1$ in Proposition 14.31.2, part 1, we get $z = u$. Directly, $u = c^{p-1}(c^{-1})^p \in F^p(c)$, and $u \notin F^p$ because $c \notin F^p$. By Corollary 14.36.5, part 3, $dc$ is $p$-monomial if and only if $-1 \equiv 1 \pmod p$, that is, $p = 2$. By Corollary 14.36.5, part 4, for $p \ge 3$, with $b = p - 1$, the form $d(c^{p-1}) = (p - 1)c^{p-2}\,dc$ is $p$-monomial. Directly, $c^{p-1} = u\cdot u^{-p}$, so $d(c^{p-1}) = u^{-p}\,du$, and $du$ is part of the basis $du, dw, d\varphi', d\tau$. This also holds for $p = 2$.

(3) We have $u = u_i\tau^i$, so $c = u_i^{-1}\tau^{-i}$. In the regular system $u_i, w, \varphi', \tau$ the exponent vector of $c$ is $(-1, 0, 0, -i)$, and both $1$ and $i$ are prime to $p$. So the set $S$ of Proposition 14.31.2 has two elements, and part 2 of that proposition says that (Par) does not hold at $R_i$.

(4) By Lemma 14.37.1, part 2, $c = u^{-1} = (1 + u')^{-1}t^p$. Since $d(t^p) = 0$, we get $dc = t^p\,d\big((1 + u')^{-1}\big) = -(1 + u')^{-2}t^p\,du'$. Here $-(1 + u')^{-2}$ is a unit of $R_p$, and $du'$ is part of the basis $du', dw, d\varphi', d\tau$ of $\Omega_{R_p}$. So $dc$ is $p$-monomial at $R_p$, with $\mu = t$. Next, $c\,\tau^p = (1 + u')^{-1}$, so $x = -u'/(1 + u')$, which is a unit times $u'$, and so a regular parameter of $R_p$. Also $x = c\,\tau^p - 1$ with $\tau^p, 1 \in F^p$, so $x \in F^p(c)$. If $x \in F^p$, then $c = (x + 1)\,t^p \in F^p$, which is false, because $\eta \notin F$. $\square$

The chain is a sequence of blow-ups. For $1 \le i \le p - 1$ the ring $A_i = A_{i-1}[u_{i-1}/\tau]$ is a chart of the blow-up of $A_{i-1}$ along the ideal $(u_{i-1}, \tau)$, with $u_0 = u$, and $A_p = A_{p-1}[u_{p-1}/\tau]$, where $u_{p-1}/\tau = 1 + u'$ has the residue $1$. At $R_0$ the parameter of (Par) is $u$ itself, and the exponent of $c$ in it is $-1$, which is $1$ modulo $p$ only for $p = 2$. At $R_p$ the element $c$ is the unit $(1 + u')^{-1}$ times the $p$-th power $t^p$. This is the case $S = \emptyset$ of Proposition 14.31.2, part 3, and the unit $(1 + u')^{-1}$ lies in $F^p(c) \setminus F^p$. In the notation of Theorem 14.36.3, part 2, the model $A_p$ uses $f = \mu = t$. The parameter of Theorem 14.31.6, part 3, uses $c_1, \mu \in k(w, t)$ with $\nu(\mu) > 0$, and here $\nu(t) = -1/p$ is negative.

**Theorem 14.37.3 (the named pair is not deeply ramified).** Let $\hat F = \bar F$ be the closure of $F$ in $H$.

1. $\hat F$ is a completion of $(F, \nu)$, and $\bar K(\eta) \subseteq \hat F$.
2. $\hat F^p \subseteq \bar K$, and $\eta \notin \bar K$. So $\eta \in \hat F \setminus \hat F^p$, and $\hat F$ is not perfect.
3. $F$ is not deeply ramified in the sense of [KR23], and $F^p$ is not dense in $F$.
4. $\rho = 0$, the move is of type (D), and $\ell(h(F)) = \infty$. So the case (D) and $\rho = 0$ together do not imply that $F$ is deeply ramified.

Status: proved here, given Example 14.27.3, Theorem 14.27.4, Lemma 14.27.1, Theorem 14.31.6, Lemma 14.33.1, Proposition 14.32.2, Corollary 14.35.15 and [KR23, Theorem 1.2, part 3].

Lean: not in Lean.

*Proof.* (1) By Lemma 14.27.1, part 1, $\bar F$ is a complete subfield of $H$, and $F$ is dense in it. The value group of $F$ is $\mathbb{Z}[1/p] \subseteq \mathbb{R}$ (Theorem 14.27.4, part 1), so $\nu$ has rank one, and $\bar F$ is a completion of $F$. By Example 14.27.3, part 4, $K \subseteq E_0^h$, and $E_0^h \subseteq \bar E_0$ by Lemma 14.27.1, part 3. Since $E_0 = k(u, w) \subseteq F$, we get $K \subseteq \bar F$, and so $\bar K \subseteq \bar F$. By Theorem 14.31.6, part 2, $\eta$ lies in the closure of $k(t) \subseteq F$, so $\eta \in \bar F$.

(2) We first show $F \subseteq \bar K(\eta)$. We have $u \in K$, and $w \in \bar K$ by Example 14.27.3, part 4. By Lemma 14.27.1, part 2, $\varphi$ and $\psi$ lie in the closure of $k(u) \subseteq K$, so $\varphi, \psi \in \bar K$. So $E = k(u, w, \varphi) \subseteq \bar K$ and $t = \eta + \psi \in \bar K(\eta)$. Hence $F^p \subseteq \bar K^p(\eta^p) = \bar K^p(u^{-1}) \subseteq \bar K$. Let $y \in \bar F$, and choose $f_n \in F$ with $f_n \to y$. Then $\nu(y^p - f_n^p) = p\,\nu(y - f_n)$, so $f_n^p \to y^p$. Each $f_n^p$ lies in $\bar K$, which is closed in $H$, so $y^p \in \bar K$. This shows $\bar F^p \subseteq \bar K$. By Example 14.27.3, part 3, $\nu(\eta - z) < 0$ for each $z \in \bar K$, so $\eta \notin \bar K$. With part 1, $\eta \in \bar F$ and $\eta \notin \bar F^p$.

(3) By [KR23, Theorem 1.2, part 3], a field of characteristic $p$ is deeply ramified if and only if its completion is perfect, and if and only if its subfield of $p$-th powers is dense in it. Part 2 shows that the completion of $F$ is not perfect.

(4) The value group $\mathbb{Z}[1/p]$ is $p$-divisible, so $\rho = 0$ by Lemma 14.33.1, part 1. By Theorem 14.31.6, part 2, the subfield $k(w, t)$ of $F$ is dense in $F^\natural$, so $F$ is dense in $F^\natural$, and Proposition 14.32.2 gives the case (D). By Corollary 14.35.15, part 1, $\ell(h(F)) = 0$ if and only if the completion of $F$ is perfect. By part 2 it is not, so $\ell(h(F)) = \infty$. $\square$

The proof shows where the named pair differs from a deeply ramified field. The element $\eta$ is a limit of elements of $F$, so $c$ is a limit of $p$-th powers of elements of $F$. But $u^{1/p} = \eta^{-1}$ has no $p$-th root in $\hat F$, so $\eta^{-1}$ is not a limit of $p$-th powers. The density of $F^p$ in $F$ fails at the element $\eta^{-1}$ of $\hat F$, which is not in $F$, and it fails also at elements of $F$, by part 3. The element $t$ of $F$ is an explicit example. Let $f \in F$. The proof of part 2 gives $f^p \in \bar K$, and $\psi \in \bar K$, so $t - f^p = \eta - (f^p - \psi)$ with $f^p - \psi \in \bar K$. By Example 14.27.3, part 3, $\nu(t - f^p) < 0$. So $\nu(t - F^p)$ is bounded above by $0$, and $t$ is not in the closure of $F^p$.

**Corollary 14.37.4 (Question 14.36.7 for the named pair).** Let $p$ be a prime, and let $Z \subseteq \mathcal{O}$ be finite.

1. If $Z \subseteq A_p$, then $A_p$ is a uniformizing model for $Z$ on which $dc$ is $p$-monomial. This uses no part of M($F$).
2. Let $A$ be a uniformizing model of $\nu$ for $Z$. Then there is a uniformizing model $A' \supseteq A$ of $\nu$ for $Z$ on which $dc$ is $p$-monomial. Its local ring at the center of $\nu$ dominates that of $A$. So Question 14.36.7 has the answer yes for this pair, for each $p$ and each $Z$.

Status: part 1 is proved here, given Theorem 14.37.2. Part 2 has the status of Theorem 3.48.7, given Theorem 14.31.6, part 3, and Remark 14.36.12.

Lean: not in Lean.

*Proof.* (1) This is Theorem 14.37.2, parts 1 and 4.

(2) Let $g_1, \dots, g_m$ generate $A$ as a $k$-algebra, and put $Z' = Z \cup \{g_1, \dots, g_m\}$. By Remark 14.36.12, which uses Theorem 14.31.6, part 3, there is a uniformizing model $A'$ for $Z'$ on which $dc$ is $p$-monomial. Then $Z \subseteq A \subseteq A'$, and the centers are $\mathfrak{m}_\nu \cap A$ and $\mathfrak{m}_\nu \cap A'$, so the local ring of $A'$ dominates that of $A$. $\square$

**Remark 14.37.5 (what the named pair says).** The named pair lies in $\mathcal{D}_3$, and $\nu$ has local uniformization on $F$ (Theorem 14.27.4, part 6). So Corollary 14.37.4 is no case of kernel K3, and it does not touch the classes of Question 14.26.18. Two points are new. First, Theorem 14.37.2, parts 2 and 4, shows that the gap between (Par) at a fixed ring and a $p$-monomial form of $dc$ occurs inside the setting, and not only in dimension $2$ as in Example 14.36.6. Second, Theorem 14.37.3 shows that the hypothesis of Theorem 14.36.10 is strictly stronger than the case (D) with $\rho = 0$. In Corollary 14.35.15, part 1, the alternative $\ell(h(F)) = \infty$ occurs together with the case (D). The move of the named pair is of type (D), and the deformed move of Proposition 14.33.5 is defined only in the case (N). So here $\ell(h(F)) = \infty$ does not come from a deformed move. It comes from the dependent Artin-Schreier defect extensions of $h(F)$ that Proposition 14.35.14, part 3, gives.

**Remark 14.37.6 (what stays open).** Question 14.36.7 stays open for each $p \ge 3$ and each pair of the classes, deeply ramified or not. The explicit chain uses two facts that we do not know for the pairs of the classes: an element $t$ of $F$ with $c\,t^{-p}$ a unit whose residue is $1$, and a regular system of parameters that contains $c\,t^{-p} - 1$ up to a unit. In the named pair both come from the relation $u = (1 + u')\tau^p$, that is, from the closeness of $t^p$ to $c$. For a pair of the classes, Theorem 14.36.3, part 2, asks for $f$ and $\mu$ in $F$ with $(c - f^p)/\mu^p$ a regular parameter, and this is open. We know no deeply ramified pair of the setting.

### Exercises

1. Let $p = 3$. Write the rings $A_0, A_1, A_2, A_3$ of Theorem 14.37.2, give the exponent vector of $c$ in the regular system of each $R_i$, and check the claims on (Par) with Proposition 14.31.2.
2. Let $p = 2$. Show that $dc$ is $2$-monomial at $R_0$, and give $\mu$ and $\omega_1$. Check that this agrees with Theorem 14.36.3, part 3.
3. Show that at $R_p$ the element $c$ is $v\,\tau^{-p}$ with $v = (1 + u')^{-1}$, that $v \in F^p(c) \setminus F^p$, and that $v - 1$ is a regular parameter of $R_p$.
4. Let $A \subseteq H$ be a subfield. Show that $\overline{A^p} = \bar A^{\,p}$. Hint: $y \mapsto y^p$ multiplies the values by $p$.
5. Show that $\bar K = \bar K^p(u)$. Deduce, with Theorem 14.37.3, that $\hat F = \bar K(\eta)$ and $[\hat F : \hat F^p] = p$. You may use that a finite extension of a complete field of rank one is complete.

### What this section does not prove

- It does not decide Question 14.36.7 for any pair other than the pair of Theorem 14.27.4.
- It does not prove (Par), (Stab), local uniformization or $\mathrm{D}^\natural$ for any pair of the classes. Part 1 of Question 14.26.18 stays open.
- It gives no deeply ramified pair of the setting, and it proves nothing on the deeply ramified case.
- Part 2 of Corollary 14.37.4 is not proved outright. It has the status of Theorem 3.48.7.
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six halves of Definition 14.14.17, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Lemma 14.37.1: proved here, given Example 14.27.3 and Theorem 14.27.4.
- Theorem 14.37.2: proved here, given Lemma 14.37.1, Theorem 14.31.6, part 1, Proposition 14.31.2 and Corollary 14.36.5.
- Theorem 14.37.3: proved here, given Example 14.27.3, Theorem 14.27.4, Lemma 14.27.1, Theorem 14.31.6, Lemma 14.33.1, Proposition 14.32.2, Corollary 14.35.15 and [KR23, Theorem 1.2, part 3].
- Corollary 14.37.4: part 1 proved here. Part 2 has the status of Theorem 3.48.7.
- Remarks 14.37.5 and 14.37.6: remarks. Question 14.36.7 stays open for the pairs of the classes, and Question 14.26.18 stays open for each prime $p$.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The explicit chain is a computation with the relation $t^p = u^{-1} + \psi^p$ of Theorem 14.27.4. We know no source that treats the $p$-monomial form of $dc$ for this pair. The example of Kuhlmann behind the pair is [Kuh10b, Example 4.19], as in Section 14.27.

- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used, with the numbering of the arXiv version: Theorem 1.2, part 3, a field of characteristic $p$ is deeply ramified if and only if its completion is perfect, and if and only if its subfield of $p$-th powers is dense in it, in Theorem 14.37.3, directly and through Corollary 14.35.15.
