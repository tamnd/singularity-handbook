---
title: "Separable steps over the NG bases with tau = 1"
nodes: []
sources: [EP, KT18, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Separable steps over the NG bases with $\tau = 1$

Section 9.99 reduced Target T5-HR to separable statements on minimal steps. One of them is (SEP-NG)$_{\tau=1}$ (Definition 9.99.1, part 3). It asks that each finite separable immediate extension of $h(F')$ is HR when $F'$ is an NG base with $\tau(F') = 1$. Question 9.99.18 asks whether it holds, and What stays open, item 3, of Section 9.99 proposes a first test at the field $F_{ex}$ of Setting 9.71.6: find a separable step over $F_{ex}^h$ that is not of the kinds of Proposition 9.24.34, part 1, and decide whether it is HR. This section carries out that test, and it gives a general method for all NG bases with $\tau = 1$.

The method rests on one observation. Let $L$ be a finite separable extension of $N' = h(k(x, s_1, s_2))$. Suppose that the elements of $L$ that are algebraic over $K_0(s_i)$ come arbitrarily close to each element of $N'$. Then the minimal polynomial of a generator of $L$ can be replaced by a nearby polynomial with coefficients algebraic over $K_0(s_i)$, and Krasner's lemma moves a root of the new polynomial into $L$. So $L$ is generated over $N'$ by an element that is algebraic over $K_0(s_i)$. The step "descends" to the first level $h(K_0(s_i))$, and there Theorem 4.1.2 gives a henselian rational form.

We prove these things.

- The descent lemma (Lemma 9.102.2) and Theorem S (Theorem 9.102.3). If $N'$ lies in the closure of the algebraic part of $L$ over $K_0(s_i)$, and $\operatorname{dist}(s_i, K_0) < \infty$, then $L$ is HR, relative to Theorem 4.1.2.
- Separable steps keep the class of NG bases with $\tau = 1$ (Proposition 9.102.5 and Corollary 9.102.6). So such a step never has a henselian good pair, and kind (c) of Proposition 9.24.34, part 1, never occurs over these bases (Remark 9.102.7).
- At $F_{ex}$: each finite separable immediate step over $F_{ex}^h$ is HR, and it descends to $h(K_0(t_2))$ (Corollary 9.102.10 and Proposition 9.102.11). We do not know whether such a step exists (Question 9.102.32). We give the Artin-Schreier steps an explicit form over the rational fields $k(x, r_n)$ (Proposition 9.102.12 and Example 9.102.13). Each finite immediate step $L$ with $\hat L$ separable over $\hat F$, separable or not, is HR (Theorem 9.102.15).
- (SEP-NG) holds at the NG bases with $\tau = 1$ and $\delta = 1$, on (O1-K) and its swapped form, and at $F_{ex}$ (Theorem 9.102.17). (HR-R) holds at the data of T5-R with $\tau = 1$ and $\delta = 1$ (Corollary 9.102.18, from Section 9.103). An earlier proof for all NG bases with $\tau = 1$ used [KT18, Lemma 2.4]. Section 9.104 refutes the direction of that lemma that the proof used. So (SEP-NG)$_{\tau=1}$ and Question 9.99.18 are open at $\delta = 2$ outside the Krasner class. Status note (Section 9.112): (SEP-NG)$_{\tau=1}$ and Question 9.99.18 now hold at every NG base with $\tau = 1$, for every $\delta$ and every $p$, by perfect density in place of density (Theorem 9.112.9 and Corollary 9.112.11).
- Condition (ii) of Theorem S, for one $L$, is the density of $A_{N'}(s_i)$ (Theorem 9.102.21 and Corollary 9.102.22). With no outside input, (SEP-NG) holds on the Krasner class, which contains (O1-K) and $F_{ex}$ (Proposition 9.102.24). At the other NG bases with $\tau = 1$, the density fails only at a counterexample to a case (LOC*) of the statement (LOC) of Section 9.55, and (LOC*) is equivalent to Proposition 9.55.7, part 2 (Theorem 9.102.25 and Corollaries 9.102.26 and 9.102.27). So (LOC) implies Proposition 9.55.7, part 2, with no FIN hypothesis. Section 9.104 shows that (LOC*), (LOC) and Proposition 9.55.7, part 2, are all false: the swapped data of the field $F_\pi$ are a counterexample.
- At $\tau = 2$, no subfield of $\hat F'$ of transcendence degree at most $m + 1$ over $k$ is dense, for any presentation, and $\tau$ does not drop along the reduction of Theorem 9.99.7 (Theorem 9.102.28, Lemma 9.102.29 and Corollary 9.102.30). So the descent half of the method gives nothing for Question 9.99.19 or for (SEP) (Remark 9.102.31).

### Setting

We keep the setting of Section 9.99. So $k$ is algebraically closed of characteristic $p > 0$, $x = (x_1, \dots, x_m)$ has values that form a basis of $\Gamma$, and $K_0 = k(x)$. The field $\tilde\Omega$ is an algebraic closure of $\hat F$ with the unique extension of $\nu$, and $\mathbb{M}$ is its completion. The valuation has rank one and real values. All henselizations are taken in $\tilde\Omega$, and all closures in $\mathbb{M}$. For a subfield $B \subseteq \tilde\Omega$ we write $h(B)$ for its henselization. For data $(x, t_1, t_2)$ of Target T5 we write $E = K_0(t_1)$, $U = K_0(t_2)$, $N_1 = h(E)$, $N(U) = h(U)$ and $N_2 = h(F)$. HR, the NG bases and (SEP-NG) are as in Definition 9.99.1. For data of T5-R we have $m \ge 2$ (Theorem 9.2.4).

The algebraic part over one coordinate. Let $L$ be a subfield of $\tilde\Omega$ with $K_0 \subseteq L$, and let $u \in L$. Put

$$A_L(u) = \{a \in L : a \text{ is algebraic over } K_0(u)\}.$$

This is a subfield of $L$ (Exercise 1). The set $A(U)$ of Section 9.15 is $A_{N_2}(t_2)$, and $A(E)$ is $A_{N_2}(t_1)$. For a subset of $N_2$, "dense in $N_2$" and "dense in $\hat F$" mean the same, because $F$ is dense in both.

We use these standard facts.

- (K) Krasner's lemma over a henselian field, in the form of Lemma 9.5.27 (see also Theorem 4.2.9). It needs only that the polynomial is separable. It holds for defect extensions as well.
- (V) Let $H$ be henselian, and let $\alpha \in \tilde\Omega$ be algebraic over $H$. Then all conjugates of $\alpha$ over $H$ have the same value, because the valuation of $H$ has a unique extension to $H(\alpha)$ and to its normal hull [EP].
- (P) Let $M/B$ be a finite extension of fields of characteristic $p$ with $[B : B^p]$ finite. Then $[M : M^p] = [B : B^p]$. If $M/B$ is also separable, then $M = B(M^p)$.
- (H) A henselian subfield $H$ of $\tilde\Omega$ contains $h(B)$ for each subfield $B \subseteq H$. A field algebraic over a henselian field is henselian. A complete field of rank one is henselian, and a finite extension of it is complete [Kuh-book]. If $N$ is dense in $\hat N$ and $L = N(w_1, \dots, w_r)$ is finite over $N$, then $\hat N(w_1, \dots, w_r)$ is the closure of $L$.

### Part A. The descent lemma and Theorem S

First we show that an element algebraic over one coordinate is separable over it, as soon as it lies in a separable extension of the henselization.

**Lemma 9.102.1 (separability over one coordinate).** Let $x, s_1, s_2 \in \tilde\Omega$ be algebraically independent over $k$, put $F' = k(x, s_1, s_2)$ and $N' = h(F')$, and let $L$ be a finite separable extension of $N'$ in $\tilde\Omega$. Let $i \in \{1, 2\}$. Then each $a \in A_L(s_i)$ is separable over $K_0(s_i)$.

Status: a result of this project from the sepng1 research notes, checked by the referee report on them. It is elementary.

This statement is not in Lean.

*Proof.* Let $P$ be the minimal polynomial of $a$ over $K_0(s_i)$. The element $s_{3-i}$ is transcendental over $K_0(s_i)$, and $F' = K_0(s_i)(s_{3-i})$. Let $Q$ be a monic factor of $P$ in $F'[X]$. The coefficients of $Q$ are polynomials in some roots of $P$, so they are algebraic over $K_0(s_i)$. A field is algebraically closed in a purely transcendental extension of it. So the coefficients of $Q$ lie in $K_0(s_i)$, and $P$ is irreducible over $F'$. So $P$ is the minimal polynomial of $a$ over $F'$. The extension $N'/F'$ is separable algebraic, and $L/N'$ is separable. So $a$ is separable over $F'$, and $P$ is separable. $\square$

The proof needs $L/N'$ separable. We do not use the lemma for inseparable $L$.

Now the main lemma. It says that a closure condition on the algebraic part forces each separable step to descend to the first level of one coordinate.

**Lemma 9.102.2 (the descent lemma).** Keep the setting of Lemma 9.102.1, and let $n = [L : N']$. Assume that $N'$ lies in the closure of $A_L(s_i)$. Then there are $\alpha^* \in L$ and a monic separable polynomial $f^* \in A_L(s_i)[X]$ of degree $n$ with $f^*(\alpha^*) = 0$ and $L = N'(\alpha^*)$. So $\alpha^*$ is separable algebraic over $K_0(s_i)$, and $L = N'L'$ with $L' = h(K_0(s_i))(\alpha^*)$, a finite separable extension of $h(K_0(s_i))$ inside $L$.

Status: a result of this project from the sepng1 research notes, checked by the referee report on them. We use the repair R1 of the report, which we apply: the proof matches the roots of $f$ and $f^*$ one to one, and it applies Krasner's lemma first over $L$ and then over $N'$. The lemma does not use immediacy.

This statement is not in Lean.

*Proof.* If $n = 1$, take $\alpha^* = 0$ and $f^* = X$. Let $n \ge 2$. Choose $\alpha$ with $L = N'(\alpha)$, and let

$$f = X^n + f_{n-1}X^{n-1} + \dots + f_0 \in N'[X]$$

be its minimal polynomial over $N'$. It is separable. Let $\alpha_1 = \alpha, \alpha_2, \dots, \alpha_n$ be its roots in $\tilde\Omega$. They are distinct, so

$$\delta = \max_{j \ne l}\nu(\alpha_j - \alpha_l)$$

is a real number. The discriminant is a polynomial in the coefficients, and $\operatorname{disc}(f) \ne 0$. So there is a real $M_1$ such that each monic $g = X^n + \sum_jg_jX^j$ with $\nu(g_j - f_j) > M_1$ for all $j$ has $\operatorname{disc}(g) \ne 0$. Put $c = \min(0, \nu(\alpha))$, and choose a real $M_0 > \max(M_1, n\delta - nc)$. By hypothesis each $f_j$ is a limit of elements of $A_L(s_i)$. So there are $f^*_j \in A_L(s_i)$ with $\nu(f^*_j - f_j) > M_0$ for $j = 0, \dots, n - 1$. Put $f^* = X^n + \sum_jf^*_jX^j$. Then $\operatorname{disc}(f^*) \ne 0$, so $f^*$ is separable. Let $\beta_1, \dots, \beta_n$ be its roots in $\tilde\Omega$. They are distinct.

Step 1 (each root of $f$ has a close root of $f^*$). The field $N'$ is henselian, so $\nu(\alpha_j) = \nu(\alpha)$ for all $j$ by (V). So $\nu(\alpha_j^l) = l\nu(\alpha) \ge lc \ge nc$ for $0 \le l \le n - 1$, since $c \le 0$. Since $f(\alpha_j) = 0$,

$$f^*(\alpha_j) = f^*(\alpha_j) - f(\alpha_j) = \sum_{l=0}^{n-1}(f^*_l - f_l)\alpha_j^l,$$

so $\nu(f^*(\alpha_j)) > M_0 + nc > n\delta$. Also $f^*(\alpha_j) = \prod_l(\alpha_j - \beta_l)$, so $\sum_l\nu(\alpha_j - \beta_l) > n\delta$. So some root $\beta$ of $f^*$ has $\nu(\alpha_j - \beta) > \delta$. Choose one, and call it $\varphi(\alpha_j)$.

Step 2 ($\varphi$ is a bijection). Let $\varphi(\alpha_j) = \varphi(\alpha_l)$ with $j \ne l$. Then $\nu(\alpha_j - \alpha_l) \ge \min(\nu(\alpha_j - \varphi(\alpha_j)), \nu(\varphi(\alpha_l) - \alpha_l)) > \delta$, against the definition of $\delta$. So $\varphi$ is injective. Both sets of roots have $n$ elements, so $\varphi$ is a bijection.

Step 3 ($\alpha^*$ is closer to $\alpha$ than to its other conjugates). Put $\alpha^* = \varphi(\alpha)$. Let $\beta_l \ne \alpha^*$ be a root of $f^*$. By Step 2, $\beta_l = \varphi(\alpha_j)$ for some $j \ne 1$. Write

$$\alpha^* - \beta_l = (\alpha^* - \alpha) + (\alpha - \alpha_j) + (\alpha_j - \beta_l).$$

The first and the third term have value $> \delta$, and the middle term has value $\le \delta$. So $\nu(\alpha^* - \beta_l) = \nu(\alpha - \alpha_j) \le \delta < \nu(\alpha^* - \alpha)$.

Step 4 ($\alpha^* \in L$). The field $L$ is algebraic over $N'$, so it is henselian by (H). The polynomial $f^*$ is separable, and its coefficients lie in $A_L(s_i) \subseteq L$. By Step 3, $\nu(\alpha - \alpha^*) > \nu(\beta_l - \alpha^*)$ for each root $\beta_l \ne \alpha^*$ of $f^*$, and $\alpha \in L$. So Lemma 9.5.27, with $H = B = L$, $g = f^*$, $\eta = \alpha^*$ and $y = \alpha$, gives $\alpha^* \in L$.

Step 5 ($L = N'(\alpha^*)$). The field $H = N'(\alpha^*)$ is henselian by (H), and $f \in N'[X]$ is separable. For each root $\alpha_j \ne \alpha$ of $f$ we have $\nu(\alpha_j - \alpha) \le \delta < \nu(\alpha^* - \alpha)$. So Lemma 9.5.27, with $H = N'(\alpha^*)$, $B = N'$, $g = f$, $\eta = \alpha$ and $y = \alpha^*$, gives $\alpha \in N'(\alpha^*)$. So $L = N'(\alpha) \subseteq N'(\alpha^*) \subseteq L$, by Step 4.

The rest. The element $\alpha^*$ is a root of $f^*$, whose coefficients are algebraic over $K_0(s_i)$. So $\alpha^*$ is algebraic over $K_0(s_i)$, and $\alpha^* \in A_L(s_i)$. By Lemma 9.102.1 it is separable over $K_0(s_i)$. So $L' = h(K_0(s_i))(\alpha^*)$ is finite and separable over $h(K_0(s_i))$, and $L' \subseteq L$ by (H). Finally $N'L' \subseteq L$, and $N'L'$ contains $N'(\alpha^*) = L$. $\square$

The only analytic input is that each coefficient $f_j$ is a limit of elements of $A_L(s_i)$. The bound in Step 1 uses $c \le 0$. Exercise 3 works out the case $n = 2$.

Once a step descends to a first level, Theorem 4.1.2 gives it a henselian rational form. This is Theorem S.

**Theorem 9.102.3 (Theorem S).** Let $(x, s_1, s_2)$ be data of Target T5 with $m \ge 2$. Put $F' = k(x, s_1, s_2)$ and $N' = h(F')$, and let $L$ be a finite separable immediate extension of $N'$ in $\tilde\Omega$. Let $i \in \{1, 2\}$, and assume:

- (i) $\operatorname{dist}(s_i, K_0) < \infty$;
- (ii) $N'$ lies in the closure of $A_L(s_i)$.

Then there are $V \in L$ and a finite separable immediate extension $F_1$ of $K_0(s_i)$ inside $L$ with these properties.

1. $L = N'(\alpha^*)$ for some $\alpha^* \in F_1$.
2. $h(F_1) = h(k(x, V))$, and $\operatorname{dist}(V, K_0) < \infty$.
3. $L = h(k(x, V, s_{3-i}))$, and $x, V, s_{3-i}$ are algebraically independent over $k$. So $L$ is HR.

In particular, (ii) holds for every such $L$ if $A_{N'}(s_i)$ is dense in $N'$.

Status: a result of this project from the sepng1 research notes, checked by the referee report on them, with its repair R1 of Lemma 9.102.2, which we apply. It is relative to Theorem 4.1.2, so to [Kuh10]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Take $\alpha^*$ and $f^* = X^n + \sum_jf^*_jX^j$ from Lemma 9.102.2, and put

$$F_1 = K_0(s_i)(f^*_0, \dots, f^*_{n-1}, \alpha^*).$$

It lies in $L$. It is finitely generated and algebraic over $K_0(s_i)$, so it is finite over $K_0(s_i)$. Its generators lie in $A_L(s_i)$, so they are separable over $K_0(s_i)$ by Lemma 9.102.1, and $F_1/K_0(s_i)$ is separable. The extensions $L/N'$, $N'/F'$ and $F'/K_0$ are immediate. So each field between $K_0$ and $L$ has the value group $\Gamma$ and the residue field $k$, and $F_1/K_0(s_i)$ and $K_0(s_i)/K_0$ are immediate. This gives part 1.

Apply Theorem 4.1.2, part 1, with $t = s_i$ and with $F_1$. By the text after Theorem 4.1.2 and Lemma 4.5.1, its hypotheses on $t$ can be read on $k(x, t)$. They hold: $k$ is algebraically closed, $m \ge 2$, the values of $x$ are a basis of $\Gamma$, so they are linearly independent over $\mathbb{Q}$, $s_i$ is transcendental over $K_0$, $k(x, s_i)/k(x)$ is immediate, $\operatorname{dist}(s_i, K_0) < \infty$ by (i), and $F_1$ is finite, separable and immediate over $k(x, s_i)$. So there is $V \in h(F_1)$ with $h(F_1) = h(k(x, V))$ and $\operatorname{dist}(V, K_0) < \infty$. By (H), $h(F_1) \subseteq L$. This is part 2.

Put $G = h(k(x, V, s_{3-i}))$. It lies in $L$ by (H). It contains $h(k(x, V)) = h(F_1)$, which contains $s_i$ and $\alpha^*$. So $G$ contains $F'$, hence $N'$ by (H), and $\alpha^*$, hence $N'(\alpha^*) = L$. So $L = G$. The field $L$ has transcendence degree $m + 2$ over $k$, and it is algebraic over $k(x, V, s_{3-i})$. So $x, V, s_{3-i}$ are algebraically independent. This is part 3.

The last claim holds because $A_{N'}(s_i) \subseteq A_L(s_i)$. $\square$

By Corollary 9.102.22 in Part F, condition (ii) for one $L$ is equivalent to the density of $A_{N'}(s_i)$ in $N'$. So (ii) does not depend on $L$, and in each case below we verify it through this density.

**Remark 9.102.4 (relation to Corollary 9.24.27).** Theorem 9.102.3 also follows from Lemma 9.102.2 and Corollary 9.24.27, applied to the data in the order $(x, s_i, s_{3-i})$. These are data of Target T5, since all the fields lie in the immediate extension $L$ of $K_0$. Their first distance is $\operatorname{dist}(s_i, K_0) < \infty$, and $L = N'L'$ with $L'$ finite over $h(K_0(s_i))$, the first level for this order. Corollary 9.24.27 allows an infinite second distance, so we need no condition on the second coordinate. The proof above is the proof of Proposition 9.24.26 and Corollary 9.24.27, written out for this case. So the new content of Part A is Lemma 9.102.2: under (ii), each separable step descends to the first level of $s_i$.

Status: a remark of this project from the sepng1 research notes, checked by the referee report on them.

This statement is not in Lean.

### Part B. Separable steps keep the class of NG bases with $\tau = 1$

Theorem S produces new data $(x, V, s_{3-i})$ with $h(k(x, V, s_{3-i})) = L$. In the induction of Theorem 9.99.7 the new data become the next base. So we must know what kind of base they are. The answer is that a separable step over an NG base with $\tau = 1$ gives again an NG base with $\tau = 1$. The proof uses the étale exchange of Section 9.10.

**Proposition 9.102.5 (no closure form after a separable step).** Let $F' = k(x, s_1, s_2)$ be data of T5-R with $\tau(F') = 1$ such that (C) fails for $F'$. Let $L$ be a finite separable extension of $N' = h(F')$ in $\tilde\Omega$. Then there is no $V \in \hat L$ with $\hat L = L_V$.

Status: a result of this project from the sepng1 research notes, checked by the referee report on them. It is relative to Section 9.10, which has had no outside reading (Section 9.99, What stays open, item 5). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Write $L = N'(\alpha)$ with $\alpha$ separable over $N'$. By (H), $\hat L = \hat F'(\alpha)$, and this is finite and separable over $\hat F' = \hat N'$. Suppose that $\hat L = L_V$ with $V \in \hat L$.

Step 1 ($V \notin \operatorname{cl}(\emptyset)$). If $V \in \operatorname{cl}(\emptyset)$, then $L_V \subseteq \operatorname{cl}(V) = \operatorname{cl}(\emptyset)$ (Lemma 9.8.2, parts 1 and 4). So $F' \subseteq \operatorname{cl}(\emptyset)$, and $\tau(F') = 0$ (Definition 9.8.1). This is against $\tau(F') = 1$.

Step 2 (an element of $\hat F'$ outside $M^p(x)$). Put $M = L_V$. By Lemma 9.10.1, part 2, $[M : M^p(x)] = p$, so $M^p(x) \ne M$. The extension $M/\hat F'$ is finite and separable, so $M = \hat F'(M^p)$ by (P). If $\hat F' \subseteq M^p(x)$, then $M \subseteq M^p(x)$, a contradiction. So there is $\ell \in \hat F'$ with $\ell \notin M^p(x)$.

Step 3 (the closure form). Theorem 9.10.3, parts 3 and 4, applied to $V$ and $\ell$, gives: $M/L_\ell$ is finite and separable, and $\ell \notin \operatorname{cl}(\emptyset)$. So $F' \subseteq M$ is algebraic over $L_\ell$, with $\ell \in \hat F' \setminus \operatorname{cl}(\emptyset)$. This is form (d) of Corollary 9.10.10, part 1. So (C) holds for $F'$, a contradiction. $\square$

**Corollary 9.102.6 (the new data are again an NG base with $\tau = 1$).** In Proposition 9.102.5, let $L$ also be immediate over $N'$, and let $L = h(F'')$ for data $F'' = k(x, s''_1, s''_2)$ of Target T5 in $\tilde\Omega$. Then $F''$ is data of T5-R, $\tau(F'') = 1$, and (C) fails for $F''$. So $F''$ is an NG base with $\tau = 1$ (Lemma 9.99.3, part 2), and $L$ has no henselian good pair.

Status: a result of this project from the sepng1 research notes, checked by the referee report on them. It is relative to Section 9.10, which has had no outside reading. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* First, $\hat F'' = \hat L$, because $L = h(F'')$ lies in $\hat F''$ (the valuation has rank one) and is dense in $\hat L$ (Exercise 8).

$\tau(F'') = 1$. Since $\tau(F') = 1$, $F' \subseteq \operatorname{cl}(u)$ for some $u \in \mathbb{M}$, and $\hat F' \subseteq \operatorname{cl}(u)$ because $\operatorname{cl}(u)$ is closed. By Lemma 9.8.2, part 1, $\operatorname{cl}(u)$ is complete and algebraically closed. So it contains $\hat F'(\alpha) = \hat L$, which contains $F''$. If $F'' \subseteq \operatorname{cl}(\emptyset)$, then $L$, which is algebraic over $F''$, lies in $\operatorname{cl}(\emptyset)$, and so does $F'$. This is against $\tau(F') = 1$.

Both distances are finite. Let $\operatorname{dist}(s''_1, K_0) = \infty$. Then $s''_1 \in \hat K_0 \subseteq L_{s''_2}$. So $F'' \subseteq L_{s''_2}$, and since $L_{s''_2}$ is complete, $\hat L = \hat F'' \subseteq L_{s''_2}$. Also $s''_2 \in \hat L$, so $L_{s''_2} \subseteq \hat L$. So $\hat L = L_{s''_2}$, against Proposition 9.102.5. Let $\operatorname{dist}(s''_2, K_0(s''_1)) = \infty$. Then $s''_2 \in L_{s''_1}$, and the same argument gives $\hat L = L_{s''_1}$, against Proposition 9.102.5. So $F''$ is data of T5-R.

(C) fails for $F''$. Form (b) of Corollary 9.10.10, part 1, for $F''$ says that $\hat F'' = L_V$ for some $V \in \hat F''$. This is against Proposition 9.102.5. The forms (a) to (d) are equivalent, so (C) fails.

No henselian good pair. A henselian good pair $(u, v)$ of $L$ gives data $(x, u, v)$ of Target T5 with $h(k(x, u, v)) = L$ (Definition 9.24.17, part 1). By what we proved, applied to $F'' = k(x, u, v)$, these data are an NG base. So $h(k(x, u, v)) = L$ has no henselian good pair (Definition 9.99.1, part 2), a contradiction. $\square$

So, at $\tau = 1$, the tower in the proof of Theorem 9.99.7 stays among the NG bases once it is there, as long as the steps are separable. Each proof of (SEP-NG)$_{\tau=1}$ must therefore produce HR presentations that are again of pure Type I. Theorem S does this. There is no conflict with Remark 9.99.10, part 2, and Remark 9.24.35: they say that at $\tau = 1$ a change of base can produce data with an infinite distance. Corollary 9.102.6 excludes this only for separable steps over NG bases.

**Remark 9.102.7 (kind (c) is empty over NG bases with $\tau = 1$).** Let $F'$ be an NG base with $\tau(F') = 1$, and let $L$ be a finite separable extension of $h(F')$ that lies in the closure $L_t$ of $K_0(t)$ for some $t \in \hat L$. By Definition 9.99.1, part 2, $F'$ is data of T5-R, and (C) fails for $F'$ by Lemma 9.99.3, part 2. The field $L_t$ is closed, it lies in $\hat L$, and it contains $L$. So $\hat L = L_t$, against Proposition 9.102.5. So kind (c) of Proposition 9.24.34, part 1, gives no separable $L$ over an NG base with $\tau = 1$, not even $L = h(F')$.

Status: a remark of this project from the sepng1 research notes, checked by the referee report on them, with its repair R5, which we apply: the citation of Lemma 9.99.3, part 2. It is relative to Section 9.10.

This statement is not in Lean.

**Remark 9.102.8 (Theorem S stays in the class).** Let $F'$ be an NG base with $\tau(F') = 1$, and let $L$, $i$ and $V$ be as in Theorem 9.102.3. Put $F'' = k(x, V, s_{3-i})$. Then $(x, V, s_{3-i})$ are data of Target T5: $V$ and $s_{3-i}$ are algebraically independent over $K_0$ by Theorem 9.102.3, part 3, and all the fields lie in $L$, which is immediate over $K_0$. Also $L = h(F'')$. So Corollary 9.102.6 shows that $F''$ is again an NG base with $\tau = 1$. Its first distance $\operatorname{dist}(V, K_0)$ is finite by Theorem 9.102.3, part 2.

Status: a remark of this project, added by the referee report on the sepng1 research notes. It is relative to Theorem 4.1.2 and to Section 9.10.

This statement is not in Lean.

### Part C. The field $F_{ex}$

Now we test Theorem S at $F_{ex}$, the NG base with $\tau = 1$ of Example 9.99.5. We keep Setting 9.71.6. So $t_1 = g_0$, $t_2$ is the pseudo-limit of $(a_n)$, $U = K_0(t_2)$, and $r_n, b_n, R_n, S_{n,0}$ are as in Step 8 of the proof of Theorem 9.71.8. We recall what we use: $r_n \in A(U) \subseteq N_2$, $R_n(r_n) = t_2$ and $b_n = S_{n,0}(r_n)$ with $R_n, S_{n,0} \in K_0[X]$, and $\nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1}$ (Theorem 9.71.8, part 6). For $n = 1$, $r_1 = t_2$ and $b_1 = a^* = t_2^{q_1} - zt_2 + c_1$ (Step 10 of the same proof). The extensions $K^{(n)}$ of Theorem 9.71.8, part 1, and $h(K_0(r_n))$ of Theorem 9.71.9, part 2, lie in $N_2$ (Theorem 9.71.8, part 5, and Step 8 of its proof), so they give no proper step over $N_2$. They give the approximants that we use.

**Lemma 9.102.9 (three finite distances).** In Setting 9.71.6, $\operatorname{dist}(t_2, K_0) < \infty$, $\operatorname{dist}(t_1, K_0) < \infty$ and $\operatorname{dist}(t_1, K_0(t_2)) < \infty$.

Status: a result of this project from the sepng1 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* If $\operatorname{dist}(t_2, K_0) = \infty$, then $t_2$ is a limit of elements of $K_0$, so $t_2 \in \hat K_0 \subseteq L_{t_1}$. This is against Theorem 9.71.9, part 4: $t_2$ is transcendental over $L_{t_1}$. The second claim is $\lambda_1 = \zeta < \infty$ (Theorem 9.71.8, part 4). If $\operatorname{dist}(t_1, K_0(t_2)) = \infty$, then $t_1 \in L_{t_2}$, against Theorem 9.71.9, part 4. $\square$

**Corollary 9.102.10 ((SEP-NG) at $F_{ex}$).** In Setting 9.71.6, let $L$ be a finite separable immediate extension of $N_2 = F_{ex}^h$ in $\tilde\Omega$, of degree $n$. Then $L = N_2(\alpha^*)$ with $\alpha^*$ separable algebraic over $U$, and

$$L = h(k(x, V, t_1)), \qquad h(k(x, V)) = h(K_0(t_2, f^*_0, \dots, f^*_{n-1}, \alpha^*)),$$

with $f^*$ as in Lemma 9.102.2 for $s_i = t_2$. So $L$ is HR, and (SEP-NG) and (SEP-NG)$^{\min}$ hold at the NG base $F_{ex}$.

Status: a result of this project from the sepng1 research notes, checked by the referee report on them, with its repair R1 of Lemma 9.102.2, which we apply. It is relative to Theorem 4.1.2, so to [Kuh10]. The statement may be vacuous: we do not know whether $N_2$ has any proper finite separable immediate extension (Question 9.102.32). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The data $(x, t_1, t_2)$ are data of Target T5 with $m \ge 2$ (Theorem 9.71.8, part 4). Lemma 9.102.9 gives (i) of Theorem 9.102.3 for $i = 2$. By Theorem 9.71.8, part 7, $A(U) = A_{N_2}(t_2)$ is dense in $\hat F$, hence in $N_2$, and this gives (ii). Theorem 9.102.3 with $i = 2$ gives the claim. $\square$

The Kuhlmann type of an Artin-Schreier defect step, dependent or independent defect, plays no role here.

The test of Section 9.99 asks for a step that is not of the kinds of Proposition 9.24.34, part 1. The next proposition shows that, once we allow a swap of the coordinates, every step at $F_{ex}$ is of kind (b).

**Proposition 9.102.11 (each step descends to $h(K_0(t_2))$).** In Setting 9.71.6, let $L$ be a finite separable immediate extension of $N_2$.

1. The swapped data $(x, t_2, t_1)$ are data of T5-R, with first distance $\operatorname{dist}(t_2, K_0) < \infty$. Their first level is $N(U) = h(K_0(t_2))$.
2. $L = N_2L'$ with $L' = N(U)(\alpha^*)$ finite and separable over $N(U)$. So $L$ is of kind (b) of Proposition 9.24.34, part 1, for the swapped data, and Corollary 9.24.27 for the swapped data gives $L = h(k(x, V, t_1))$.
3. For the given data $(x, t_1, t_2)$, kind (c) does not occur (Remark 9.102.7). If $L$ is of none of the kinds (a) to (f) for the given order, it is still HR by Corollary 9.102.10.

Status: a result of this project from the sepng1 research notes, checked by the referee report on them, with its repair R1 of Lemma 9.102.2, which we apply. It is relative to Theorem 4.1.2, so to [Kuh10]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The extension $F/K_0$ is immediate, so $K_0(t_2)/K_0$ and $F/K_0(t_2)$ are immediate. So $(x, t_2, t_1)$ are data of Target T5. Both distances are finite by Lemma 9.102.9.

(2) Lemma 9.102.2 with $s_i = t_2$, with (ii) checked as in the proof of Corollary 9.102.10, and Remark 9.102.4.

(3) Remark 9.102.7, since $F_{ex}$ is an NG base with $\tau = 1$ (Example 9.99.5), and Corollary 9.102.10. $\square$

So the test of Section 9.99, What stays open, item 3, has this answer. Every separable immediate step over $F_{ex}^h$ is HR, relative to Theorem 4.1.2, and it cannot give a counterexample to Target T5-HR. After a swap of the coordinates, every such step is of kind (b): it descends to $h(K_0(t_2))$. For the given order, the route through density does not reach $N_1 = h(E)$. Indeed $\partial_2$ is continuous at $F_{ex}$ (Theorem 9.71.9, part 5), and $\partial_2$ is the derivation $\partial_1$ of the swapped data. So Proposition 9.55.7, part 1, for the swapped data shows that $A(E)$ is not dense in $\hat F$. So the density of $A(E)$ fails, and by Corollary 9.102.22 condition (ii) fails for $t_1$ and every $L$. We know no descent of a step to $N_1$. This is why the steps can look new in the order $(t_1, t_2)$.

Now we make the steps explicit. The Artin-Schreier steps are the minimal separable immediate steps of degree $p$. We write $\wp(y) = y^p - y$.

**Proposition 9.102.11 (the Artin-Schreier form at $F_{ex}$).** In Setting 9.71.6, let $L = N_2(\theta)$ with $\wp(\theta) = g \in N_2$, and let $L/N_2$ be immediate of degree $p$. Then for all large $n$ there is $G_n \in K_0(X)$ with these properties.

1. $g - G_n(r_n) \in \wp(N_2)$. So $L = N_2(\theta_n)$ with $\wp(\theta_n) = G_n(r_n)$.
2. $r_n$ is transcendental over $K_0$, with $\operatorname{dist}(r_n, K_0) < \infty$. The field $F_1 = K_0(r_n, \theta_n)$ is finite, separable and immediate over the rational function field $k(x, r_n)$: it equals $k(x, r_n)$, or it is an Artin-Schreier extension of $k(x, r_n)$ of degree $p$. Under the hypothesis $[L : N_2] = p$, the second case holds (Exercise 9).
3. Theorem 4.1.2 gives $V_n$ with $h(F_1) = h(k(x, V_n))$, and $L = h(k(x, V_n, t_1))$.

Status: a result of this project from the sepng1 research notes, checked by the referee report on them, with its repair R4, which we apply: part 2 allows $F_1 = k(x, r_n)$. The remark that the second case holds when $[L : N_2] = p$ was written for this section. The result is relative to Theorem 4.1.2, so to [Kuh10]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $F$ is dense in $N_2$, so there is $g_0 \in F$ with $\nu(g - g_0) > 0$. Write $g_0 = A(t_1)/B(t_1)$ with $A, B \in U[X]$ and $B(t_1) \ne 0$. By Theorem 9.71.8, part 6, $b_n \in A(U)$ and $\nu(t_1 - b_n) \to \infty$. A rational function is continuous at each point where its denominator does not vanish. So for large $n$ we have $B(b_n) \ne 0$ and $\nu(g_0 - A(b_n)/B(b_n)) > 0$. The coefficients of $A$ and $B$ lie in $U = K_0(t_2)$. Substitute $t_2 = R_n(r_n)$ in them, and $b_n = S_{n,0}(r_n)$. The denominators of the coefficients do not vanish at $R_n(r_n) = t_2$. This gives $G_n \in K_0(X)$ with $G_n(r_n) = A(b_n)/B(b_n)$. Put $u = g - G_n(r_n)$. Then $\nu(u) > 0$. The polynomial $X^p - X - u$ has the reduction $X^p - X$, with the simple root $0$, and $N_2$ is henselian. So there is $y \in N_2$ with $\wp(y) = u$. Put $\theta_n = \theta - y$. Then $\wp(\theta_n) = g - u = G_n(r_n)$, and $N_2(\theta_n) = N_2(\theta) = L$.

(2) If $r_n$ were algebraic over $K_0$, then $t_2 = R_n(r_n)$ would be algebraic over $K_0$. If $\operatorname{dist}(r_n, K_0) = \infty$, then $r_n \in \hat K_0$, so $t_2 = R_n(r_n) \in \hat K_0$, against Lemma 9.102.9. The field $F_1$ is generated over $k(x, r_n)$ by a root of the separable polynomial $X^p - X - G_n(r_n)$. So $F_1$ equals $k(x, r_n)$, or it is an Artin-Schreier extension of degree $p$ (Exercise 10). It lies in $L$, which is immediate over $K_0$, so $F_1/k(x, r_n)$ is immediate.

(3) Theorem 4.1.2, part 1, with $t = r_n$ gives $V_n$. Its hypotheses hold by part 2, as in the proof of Theorem 9.102.3. Then $t_2 = R_n(r_n)$ and $\theta_n$ lie in $h(F_1)$. So $G = h(k(x, V_n, t_1))$ lies in $L$ and contains $x$, $t_1$, $t_2$ and $\theta_n$. Hence $G$ contains $N_2$ and $\theta_n$, and $G = L$. $\square$

So the explicit step lives over the rational field $k(x, r_n)$ of the tower of Theorem 9.71.9, part 2. The approximant $b_n$ of $t_1$ does the work, and $L' = N(U)(r_n, \theta_n)$ is the descended form of Proposition 9.102.11. Proposition 9.6.10 is the analogue over $N_1$: there an Artin-Schreier step descends to $N_1$ through an equation over $N_1$. Proposition 9.102.12 does the same over $h(K_0(r_n))$.

For $n = 1$ the recipe needs nothing beyond Theorem 9.71.8, part 8. Here is a concrete case.

**Example 9.102.12 (an explicit Artin-Schreier step over $F_{ex}$).** In Setting 9.71.6, choose $\gamma \in \Gamma$ with $\varepsilon_0 < \gamma < \zeta + \rho_1$. Such $\gamma$ exists because $\Gamma$ is dense in $\mathbb{R}$. The monomial $d = t^{-\gamma}$ lies in $K_0$. Put

$$g = t^{-\gamma}t_1 \in F, \qquad G(X) = t^{-\gamma}(X^{q_1} - zX + c_1) \in K_0[X].$$

Then $G(t_2) = t^{-\gamma}a^*$, and $\nu(g) = \varepsilon_0 - \gamma < 0$, since $\nu(t_1) = \sigma_0 = \varepsilon_0$. By Theorem 9.71.8, part 8,

$$\nu(g - G(t_2)) = -\gamma + \nu(t_1 - a^*) = \zeta + \rho_1 - \gamma > 0.$$

So, as in the proof of Proposition 9.102.12, part 1, $g - G(t_2) = \wp(y)$ for some $y \in N_2$. Let $\theta$ be a root of $X^p - X - g$, and put $\theta_1 = \theta - y$. Then

$$\theta_1^p - \theta_1 = t^{-\gamma}\big(t_2^{q_1} - zt_2 + c_1\big), \qquad N_2(\theta) = N_2(\theta_1).$$

So the step $N_2(\theta)$, defined by an equation with the coefficient $g \in F$ that involves $t_1$, is defined by an equation over $U = K_0(t_2)$. Now let $L = N_2(\theta)$ be immediate of degree $p$ over $N_2$. Then $L = N_2L'$ with $L' = N(U)(\theta_1)$. The field $F_1 = K_0(t_2, \theta_1)$ is an Artin-Schreier extension of degree $p$ of the rational function field $k(x, t_2)$, since $\theta_1 \notin N_2 \supseteq K_0(t_2)$. It is immediate, because it lies in $L$. By Lemma 9.102.9, $\operatorname{dist}(t_2, K_0) < \infty$. So Theorem 4.1.2 gives $V$ with $h(K_0(t_2, \theta_1)) = h(k(x, V))$, and $L = h(k(x, V, t_1))$. This is the case $n = 1$ of Proposition 9.102.12, with $r_1 = t_2$ and $G_1 = G$.

We do not decide whether this $L$ is immediate, or even whether $\theta \in N_2$. If $\nu(g) \notin p\Gamma$, the step is ramified (Exercise 5). So an immediate step of this form needs $\gamma - \varepsilon_0 \in p\Gamma$, for example $\gamma = \varepsilon_0 + p\beta$ with $\beta \in \Gamma$ and $0 < p\beta < \zeta + \rho_1 - \varepsilon_0$. Exercise 4 simplifies the right side further when $\gamma \in q_1\Gamma$.

Status: an example written for this section, from the recipe of Proposition 9.102.12 of the sepng1 research notes. It has not been refereed separately. Its last claim is relative to Theorem 4.1.2, so to [Kuh10].

This statement is not in Lean.

The new first level is far from maximal. This matters because Proposition 9.99.16 shows that the method of Section 9.76 cannot reach (SEP-NG) with a first level that is separable-algebraically maximal.

**Remark 9.102.13 (the new first level is not separable-algebraically maximal).** Let $M = h(F_1) = h(k(x, V))$ be the new first level of Corollary 9.102.10 or of Proposition 9.102.12. Then $M$ has a proper finite separable immediate extension. Indeed, $F_1$ is finite over $U$, so $M = N(U)F_1$ is finite over $N(U)$ (Exercise 6). By Theorem 9.71.9, part 3, $[A(U) : N(U)] = \infty$. So some $a \in A(U)$ does not lie in $M$. The element $a$ lies in $N_2 \subseteq L$, and it is separable over $U$ by Lemma 9.102.1. So $M(a) \subseteq L$ is a proper finite separable extension of $M$, and it is immediate because $L$ is immediate over $K_0$. Proposition 9.99.16 and What stays open, item 4, of Section 9.99 ask for a method with exactly such a first coordinate. Theorem S gives one at $F_{ex}$.

Status: a remark of this project from the sepng1 research notes, checked by the referee report on them. It is relative to Theorem 4.1.2, through the field $M$.

This statement is not in Lean.

### Part D. Inseparable steps at $F_{ex}$

Theorem S needs a separable step. With one more hypothesis, a $p$-basis condition, it also treats inseparable steps whose completion stays separable. The idea is to change the base so that the step becomes separable (Proposition 9.24.31), and to keep $t_2$ as a coordinate of the new base.

**Theorem 9.102.14 (finite immediate steps with $\hat L$ separable over $\hat F$).** Let $(x, t_1, t_2)$ be data of Target T5 with $m \ge 2$. Assume, for one $i \in \{1, 2\}$: $\operatorname{dist}(t_i, K_0) < \infty$, $A_{N_2}(t_i)$ is dense in $N_2$, and $(x, t_i)$ is a $p$-basis of $\hat F$. Let $L$ be a finite immediate extension of $N_2$ in $\tilde\Omega$, separable or not, such that $\hat L$ is separable over $\hat F$. Then $L$ is HR. In Setting 9.71.6 the hypotheses hold with $i = 2$.

Status: a result of this project from the sepng1 research notes, checked by the referee report on them, with its repair R1 of Lemma 9.102.2, which we apply. It is relative to Theorem 4.1.2, so to [Kuh10]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We write the proof for $i = 2$. The case $i = 1$ is the same with the roles of $t_1$ and $t_2$ exchanged. Let $L_s$ be the separable closure of $N_2$ in $L$.

Step 1 ($\hat L = \hat L_s$). By (H), $\hat L_s = \hat FL_s$ and $\hat L = \hat L_sL$. The extension $L/L_s$ is purely inseparable, so $\hat L/\hat L_s$ is purely inseparable. It is also separable, because $\hat L/\hat F$ is separable. So $\hat L = \hat L_s$ (Exercise 7).

Step 2 (the closure of $A_L(t_2)$). Lemma 9.102.2 for $L_s$ over $N_2$, with $s_i = t_2$, gives $L_s = N_2(\alpha^*)$ with $\alpha^* \in A_{L_s}(t_2)$. So $A_L(t_2)$ contains $A(U)$ and $\alpha^*$. Its closure is a closed field. It contains $\hat F$, since $A(U)$ is dense in $\hat F$, and it contains $\alpha^*$. So it contains $\hat F(\alpha^*)$, which is $\hat L_s = \hat L$ by (H) and Step 1.

Step 3 (a base with the coordinate $t_2$). Write $L = N_2(w_1, \dots, w_r)$ and $F_2 = F(w_1, \dots, w_r)$. By the proof of Proposition 9.24.31, $L = h(F_2)$, and $F_2$ is finitely generated over $k$ of transcendence degree $m + 2$, with the value group $\Gamma$ and the residue field $k$. By (P), $[\hat L : \hat L^p] = [\hat F : \hat F^p] = p^{m+1}$, and since $\hat L/\hat F$ is finite and separable,

$$\hat L = \hat F(\hat L^p) = \hat L^p(x, t_2),$$

because $\hat F = \hat F^p(x, t_2)$. If $t_2 \in \hat L^p(x)$, then $\hat L = \hat L^p(x)$ and $[\hat L : \hat L^p] \le p^m$, a contradiction. So $t_2 \notin \hat L^p(x)$, and hence $t_2 \notin F_2^p(x)$. The values of $x$ are a basis of the free group $\Gamma$, so their classes in $\Gamma/p\Gamma$ are independent, and $x$ is $p$-independent in $F_2$ by Lemma 3.55.4. Since $t_2 \notin F_2^p(x)$, the family $(x, t_2)$ is $p$-independent in $F_2$. By Lemma 3.55.5, part 3, there is $s \in F_2$ such that $(x, t_2, s)$ is a $p$-basis of $F_2$. By Lemma 3.55.5, part 2, $x, t_2, s$ are algebraically independent, and $F_2/k(x, s, t_2)$ is finite and separable. Put $F' = k(x, s, t_2)$ and $N' = h(F')$. Then $N' \subseteq L$ by (H). As in the proof of Proposition 9.24.31, $L$ is generated over $N'$ by elements of $F_2$, which are separable over $F'$. So $L/N'$ is finite and separable. All the fields lie in $L$, which is immediate over $K_0$. So $(x, s, t_2)$ are data of Target T5, and $L/N'$ is immediate.

Step 4 (Theorem S). Apply Theorem 9.102.3 to the data $(x, s, t_2)$ and to $L$, with $s_2 = t_2$. Condition (i) is the hypothesis $\operatorname{dist}(t_2, K_0) < \infty$. For (ii): the set $A_L(t_2)$ does not depend on the presentation, and $N' \subseteq L \subseteq \hat L$, which lies in the closure of $A_L(t_2)$ by Step 2. So $L$ is HR.

For Setting 9.71.6, the hypotheses with $i = 2$ are Lemma 9.102.9, Theorem 9.71.8, part 7, and Theorem 9.71.9, part 6. $\square$

**Remark 9.102.15 (where the proof stops when $\hat L$ is inseparable over $\hat F$).** Let $L$ be a finite immediate extension of $N_2$ at $F_{ex}$ with $\hat L$ inseparable over $\hat F$. For example, let $L = N_2(a^{1/p})$ be immediate with $a \in N_2$ and $a \notin \hat F^p$. The proof of Theorem 9.102.15 breaks at Step 3. As in Step 3, $x$ is $p$-independent in $\hat L$ and $[\hat L : \hat L^p] = p^{m+1}$. So $\hat L = \hat L^p(x, t_2)$ if and only if $t_2 \notin \hat L^p(x)$. Also $\hat L^p(x, t_2) = \hat F(\hat L^p)$, and for a finite extension $\hat L/\hat F$ the equality $\hat L = \hat F(\hat L^p)$ holds if and only if $\hat L/\hat F$ is separable. So here $t_2 \in \hat L^p(x)$, and Step 3 gives no $p$-basis of $F_2$ of the form $(x, t_2, s)$. Step 2 can still hold. For example, if $u^{1/p} \in L \setminus \hat F$ for some $u \in U$, then $u^{1/p} \in A_L(t_2)$, and the closure of $A_L(t_2)$ contains $\hat F(u^{1/p})$, which is $\hat L$ when $[\hat L : \hat F] = p$. We do not use Lemma 9.102.1 here, since it needs a separable extension. Question 9.102.34 asks about this case.

Status: a remark written for this section from the repair R3 of the referee report on the sepng1 research notes, which we apply. It replaces the paragraph of the notes on this case.

This statement is not in Lean.

### Part E. NG bases with $\tau = 1$ where the density is known

At $F_{ex}$ the density of $A(U)$ is a theorem (Theorem 9.71.8, part 7). At an NG base with $\tau = 1$ and $\delta = 1$ it comes from Corollary 9.103.11, with no outside input. With this input Theorem S gives (SEP-NG) at these bases. At $\delta = 2$ the density is not known in general. Proposition 9.55.7, part 2, which an earlier form of this part used, is false at $\delta = 2$ (Section 9.104).

**Theorem 9.102.16 ((SEP-NG)$_{\tau=1}$ where the density is known).** Let $F'$ be an NG base with $\tau(F') = 1$. Assume that $\delta(F') = 1$, or that $F'$ or its swapped data lie in (O1-K), or that $F' = F_{ex}$. Then each finite separable immediate extension $L$ of $h(F')$ in $\tilde\Omega$ is HR. At the NG bases with $\tau = 1$ and $\delta = 2$ outside the Krasner class, this is open (Section 9.104).

Status: a result of this project from the sepng1 research notes, checked by the referee report on them, with its repair R1 of Lemma 9.102.2, which we apply. The notes stated the theorem for all NG bases with $\tau = 1$, relative to [KT18, Lemma 2.4], through Proposition 9.55.7, part 2. Section 9.104 refutes the forward direction of [KT18, Lemma 2.4](b) in characteristic $p$, and it shows that Proposition 9.55.7, part 2, is false at $\delta = 2$. So the general statement has lost its proof. It holds at $\delta = 1$ by Corollary 9.103.11 (see also Corollary 9.103.14), and on the Krasner class by Proposition 9.102.24. It is open at $\delta = 2$ outside the Krasner class. The result is relative to Theorem 4.1.2, so to [Kuh10], to Section 9.10, and to Theorem 9.11.3, through Corollary 9.11.6. The proof in this section has not had an outside reading. Status note (Section 9.112): the general statement, for all NG bases with $\tau = 1$, every $\delta$ and every $p$, now holds by a new proof that does not use density (Theorem 9.112.9). That proof has the inputs named here and, in addition, Theorem 9.12.2, part 3, and Theorem 9.103.4.

This statement is not in Lean.

*Proof.* Let $F' = k(x, s_1, s_2)$ be an NG base with $\tau(F') = 1$, and put $N' = h(F')$. By Lemma 9.99.3, (C) fails for $F'$ and $\lambda_1(F') < \infty$. By Corollary 9.11.6, part 1, $s_1$ is transcendental over $L_{s_2}$, and $s_2$ is transcendental over $L_{s_1}$. If $\operatorname{dist}(s_2, K_0) = \infty$, then $s_2 \in \hat K_0 \subseteq L_{s_1}$, a contradiction. If $\operatorname{dist}(s_1, K_0(s_2)) = \infty$, then $s_1 \in L_{s_2}$, a contradiction. So the swapped data $(x, s_2, s_1)$ are data of T5-R: they are data of Target T5, because all the fields lie in the immediate extension $F'$ of $K_0$, and both distances are finite. Condition (C), $\tau$ and $\hat F'$ do not depend on the order. By Corollary 9.11.6, part 1, both orders are in the setting of Section 9.15, where the first coordinate is transcendental over $L$ of the second. Proposition 9.55.7, part 2, uses this setting through Theorem 9.15.17, part 5. Also $m \ge 2$ (Theorem 9.2.4).

The case $\delta(F') = 1$. By Theorem 9.93.7, $\tau(F') = 1$ means that $\partial_1 = d/ds_1$ over $K_0(s_2)$ or $\partial_2 = d/ds_2$ over $K_0(s_1)$ is not continuous. If $\partial_1$ is not continuous, Corollary 9.103.11 shows that $A_{N'}(s_2)$ is dense in $\hat F'$. Then Theorem 9.102.3 applies with $i = 2$, since $\operatorname{dist}(s_2, K_0) < \infty$. If $\partial_2$ is not continuous, then $\partial_2$ is the derivation $\partial_1$ of the swapped data. These data have the same $\hat F'$, so the same $\delta$ (Proposition 9.101.9, part 3). Corollary 9.103.11 for the swapped data shows that $A_{N'}(s_1)$ is dense. Then Theorem 9.102.3 applies with $i = 1$, since $\operatorname{dist}(s_1, K_0) = \lambda_1(F') < \infty$. The earlier proof used Proposition 9.55.7, part 2, at this point for every $\delta$. At $\delta = 2$ that step fails (Section 9.104).

The cases of (O1-K) and of $F_{ex}$. If $F'$ lies in (O1-K), the text after Proposition 9.55.7 shows that $A_{N'}(s_2)$ is dense, through Proposition 9.11.14, part 1, with no outside input. If the swapped data lie in (O1-K), the same holds for $A_{N'}(s_1)$. Theorem 9.102.3 then applies as above. At $F_{ex}$ this is Corollary 9.102.10. $\square$

Part F extends the theorem to the Krasner class (Proposition 9.102.24). It also shows that the missing density is the statement (LOC*), which is the same as Proposition 9.55.7, part 2 (Corollary 9.102.26). Section 9.104 shows that (LOC*) is false. So the open class is the class of the NG bases with $\tau = 1$ and $\delta = 2$ outside the Krasner class.

**Corollary 9.102.17 (Question 9.99.18 at deficit one).** (HR-R) holds for all data of T5-R with $\tau = 1$ and $\delta = 1$. This includes the inseparable steps over $F_{ex}^h$ that Theorem 9.102.15 leaves open, since $\delta(F_{ex}) = 1$. For the data of T5-R with $\tau = 1$ and $\delta = 2$, (HR-R) is open (Section 9.104).

Status: a result of this project from the sepng1 research notes, checked by the referee report on them. The notes stated it for all data of T5-R with $\tau = 1$, relative to [KT18, Lemma 2.4], through Theorem 9.102.17. Section 9.104 refutes the direction of [KT18, Lemma 2.4](b) that this proof used, so the general claim is open at $\delta = 2$. At $\delta = 1$ it is Theorem 9.103.15, with the status given there. Question 9.99.18 is open at $\delta = 2$ outside the Krasner class. Status note (Section 9.112): (HR-R) now holds for all data of T5-R with $\tau = 1$, for every $\delta$ (Corollary 9.112.11), with the status of Theorem 9.99.7 and of Theorem 9.112.9.

This statement is not in Lean.

*Proof.* Theorem 9.103.15. The field $F_{ex}$ has $\tau = 1$ and $F_{ex} \not\subseteq \operatorname{cl}(t_1)$ (Theorem 9.71.8, parts 3 and 6), so $\delta(F_{ex}) = 1$ by Remark 9.103.12. $\square$

**Remark 9.102.18 (the method gives nothing at $\tau = 2$).** Let $F$ be data of T5-R with $\tau(F) = 2$. By Theorem 9.93.7, $\partial_1$ and $\partial_2$ are both continuous. By Proposition 9.55.7, part 1, $A(U)$ is not dense in $\hat F$. When the swapped data are data of T5-R, Proposition 9.55.7, part 1, for them shows that $A(E)$ is not dense in $\hat F$ either. So the density of $A_{N_2}(t_i)$ in $N_2$ fails for both given coordinates, and the route of Theorem 9.102.17 does not apply. In this form, Theorem S does not help (SEP) or Question 9.99.19. Part G shows more: no presentation of $N_2$ has a coordinate with this density (Corollary 9.102.30).

Status: a remark of this project from the sepng1 research notes, checked by the referee report on them, with its repair R2, which we apply: the statement is about the density of $A_{N_2}(t_i)$, not about hypothesis (ii) of Theorem 9.102.3. By Corollary 9.102.22 the two wordings are equivalent, so the caution of R2 is no longer needed.

This statement is not in Lean.

### Part F. Condition (ii) is density, and what is missing at $\tau = 1$

Condition (ii) of Theorem S is stated for one extension $L$. In each case above we verified it through the density of $A_{N'}(s_i)$, which looks stronger. In this part we show that the two conditions are the same. The key fact is that the closure of an algebraic part is separably closed in the completion. Then we use this to say exactly what is missing for (SEP-NG)$_{\tau=1}$. On one class, the Krasner class, nothing is missing. On the rest, the missing input is a case of the statement (LOC) of Section 9.55, and it is equivalent to Proposition 9.55.7, part 2. Section 9.104 shows that this case of (LOC) is false in general.

The first three results hold for any henselian subfield of $\mathbb{M}$. For a field $L \subseteq \mathbb{M}$ and a subfield $K_1 \subseteq L$ we put

$$A_L(K_1) = \{a \in L : a \text{ is algebraic over } K_1\},$$

the relative algebraic closure of $K_1$ in $L$. So $A_L(u) = A_L(K_0(u))$, and $A_L(K_1)$ is a field (Exercise 1). We use Fact A of Section 9.16: if $H \subseteq \mathbb{M}$ is henselian, then each element of $\hat H$ that is separable algebraic over $H$ lies in $H$. We also use this form of the continuity of roots.

- (R) Let $P = X^d + \sum_{j<d}p_jX^j \in \mathbb{M}[X]$ be separable, let $y$ be a root of $P$, and let $\delta$ be a real number. Then there is a real number $M_0$ such that each monic $Q = X^d + \sum_{j<d}q_jX^j \in \mathbb{M}[X]$ with $\nu(q_j - p_j) > M_0$ for all $j$ is separable and has a root $y'$ with $\nu(y - y') > \delta$.

The proof of (R) is the paragraph before Step 1 and Step 1 of the proof of Lemma 9.102.2, with $c = \min(0, \nu(y))$ (Exercise 11).

**Lemma 9.102.19 (the closure of the algebraic part is separably closed).** Let $N'$ be a henselian subfield of $\mathbb{M}$, let $K_1$ be a subfield of $N'$, put $A = A_{N'}(K_1)$, and let $\hat A$ be the closure of $A$. Then $\hat A$ is a complete field, $\hat A \subseteq \hat N'$, and each $y \in \hat N'$ that is separable algebraic over $\hat A$ lies in $\hat A$.

Status: a result of this project from the sepng2 research notes, checked by the referee report on them, with its repair R6, which we apply: the proof cites Fact A of Section 9.16. It is elementary, and it needs no outside input.

This statement is not in Lean.

*Proof.* The closure $\hat A$ of the field $A$ is a closed subfield of $\mathbb{M}$, so it is complete. It lies in the closure $\hat N'$ of $N'$.

Let $y \in \hat N'$ be separable algebraic over $\hat A$, and let $P = X^d + \sum_jp_jX^j$ be its minimal polynomial over $\hat A$. If $d = 1$, then $y \in \hat A$. Let $d \ge 2$, let $y_2, \dots, y_d$ be the other roots of $P$, and put $\delta = \max_j\nu(y - y_j)$. Take $M_0$ for $P$, $y$ and $\delta$ as in (R). The field $A$ is dense in $\hat A$, so there are $q_j \in A$ with $\nu(q_j - p_j) > M_0$ for all $j$. Put $Q = X^d + \sum_jq_jX^j \in A[X]$. By (R), $Q$ is separable and has a root $y'$ with $\nu(y - y') > \delta$.

The field $\hat A$ is complete, so it is henselian by (H), and so is $\hat A(y')$. For each root $y_j \ne y$ of $P$ we have $\nu(y_j - y) \le \delta < \nu(y' - y)$. So Lemma 9.5.27, with $H = \hat A(y')$, $B = \hat A$, $g = P$, $\eta = y$ and the approximant $y'$, gives $y \in \hat A(y')$. Also $[\hat A(y') : \hat A] \le \deg Q = d = [\hat A(y) : \hat A]$, since $Q \in \hat A[X]$. So $\hat A(y') = \hat A(y)$, and this field lies in $\hat N'$, because $y$ and $\hat A$ do.

The polynomial $Q$ is separable, and its coefficients lie in $A \subseteq N'$. So $y'$ is separable algebraic over $N'$, and $y' \in \hat N'$. By Fact A of Section 9.16, $y' \in N'$. The element $y'$ is algebraic over $A$, so it is algebraic over $K_1$. So $y' \in A \subseteq \hat A$. Then $\hat A(y) = \hat A(y') = \hat A$, and $y \in \hat A$. $\square$

**Theorem 9.102.20 (condition (ii) is density).** Let $N'$ be a henselian subfield of $\mathbb{M}$, let $K_1$ be a subfield of $N'$, and let $L$ be a finite separable extension of $N'$ in $\mathbb{M}$, with $n = [L : N']$. Put $A = A_{N'}(K_1)$, and let $\hat A$ be its closure.

1. The minimal polynomial over $N'$ of each $c \in A_L(K_1)$ lies in $A[X]$. The field $A_L(K_1)$ is a finite separable extension of $A$ of degree at most $n$, and $A_L(K_1) = A(b)$ for some $b \in A_L(K_1)$.
2. The closure of $A_L(K_1)$ is $\hat A(b)$.
3. $N'$ lies in the closure of $A_L(K_1)$ if and only if $A$ is dense in $N'$.

Status: a result of this project from the sepng2 research notes, checked by the referee report on them. It is elementary, and it needs no outside input.

This statement is not in Lean.

*Proof.* Write $A_L = A_L(K_1)$.

(1) Let $c \in A_L$, and let $g$ be its minimal polynomial over $N'$. Then $g$ divides the minimal polynomial of $c$ over $K_1$, so all roots of $g$ are algebraic over $K_1$. The coefficients of $g$ are polynomials in these roots, so they are algebraic over $K_1$. They lie in $N'$, so $g \in A[X]$. The polynomial $g$ is irreducible over $N'$, so it is irreducible over the subfield $A$. So $[A(c) : A] = \deg g = [N'(c) : N'] \le n$. The extension $L/N'$ is separable, so $g$ is separable, and $c$ is separable over $A$. So $A_L/A$ is separable algebraic, and each element of $A_L$ has degree at most $n$ over $A$. Choose $b \in A_L$ with $[A(b) : A]$ maximal. For $c \in A_L$, the extension $A(b, c)/A$ is finite and separable, so it has a primitive element $e \in A_L$. By the maximality, $[A(b) : A] \le [A(e) : A] \le [A(b) : A]$. So $A(b, c) = A(b)$ and $c \in A(b)$. So $A_L = A(b)$.

(2) The field $A$ is dense in $\hat A$, and $b$ is algebraic over $A$. By (H), the closure of $A(b)$ is $\hat A(b)$.

(3) If $A$ is dense in $N'$, then $N'$ lies in the closure of $A$, and $A \subseteq A_L$. Conversely, let $N'$ lie in the closure of $A_L$, which is $\hat A(b)$ by part 2. This field is finite over the complete field $\hat A$, so it is complete by (H), and it is closed. So $\hat N' \subseteq \hat A(b)$. Also $\hat A \subseteq \hat N'$ by Lemma 9.102.20. The minimal polynomial of $b$ over $N'$ is separable, and it lies in $A[X]$ by part 1. So $b$ is separable over $\hat A$, and $\hat A(b)/\hat A$ is finite and separable. Each element of the intermediate field $\hat N'$ is separable algebraic over $\hat A$. By Lemma 9.102.20, $\hat N' = \hat A$. So $A$ is dense in $\hat N'$, and in $N'$. $\square$

**Corollary 9.102.21 (condition (ii) does not depend on $L$).** In Theorem 9.102.3, condition (ii) holds for one finite separable extension $L$ of $N'$ if and only if $A_{N'}(s_i)$ is dense in $N'$. Then it holds for every finite separable extension of $N'$. If $(x, s_1, s_2)$ are data of T5-R and $i = 2$, this is the density of the field $A(U)$ of these data in $\hat F'$.

Status: a result of this project from the sepng2 research notes, checked by the referee report on them. It needs no outside input.

This statement is not in Lean.

*Proof.* Theorem 9.102.21, part 3, with $K_1 = K_0(s_i)$. The field $N'$ is dense in $\hat N' = \hat F'$, and $A(U) = A_{N'}(s_2)$. $\square$

So the cautious wording of Remark 9.102.19 and of the text after Proposition 9.102.11 is equivalent to a wording with (ii). Also, Lemma 9.102.2 holds through (ii) for all $L$ at a base as soon as it holds through (ii) for one $L$. Extending Theorem 9.102.17 to all NG bases with $\tau = 1$ along this route is exactly the problem of proving the density of $A_{N'}(s_i)$ for one coordinate.

The finiteness FIN of Question 9.7.4 blocks a coordinate. The next remark is a consequence of results that we already have.

**Remark 9.102.22 (FIN blocks the coordinate).** Let $F' = k(x, s_1, s_2)$ be data of T5-R such that $s_1$ is transcendental over $L_{s_2}$, put $U' = K_0(s_2)$, and let FIN hold at $U'$: $[A_{N'}(s_2) : h(U')] < \infty$. By Corollary 9.101.7, part 1, for these data, the field $S_L$ of separable algebraic elements of $\hat F'$ over $L = L_{s_2}$ is not dense in $\hat F'$. It contains $A_{N'}(s_2)$ (Theorem 9.16.2, part 2). So $A_{N'}(s_2)$ is not dense, and by Corollary 9.102.22 condition (ii) fails for $s_2$ and every $L$. At an NG base with $\tau = 1$, the element $s_1$ is transcendental over $L_{s_2}$ (Corollary 9.11.6, part 1). So FIN at $K_0(s_2)$ excludes the coordinate $s_2$ for Theorem S.

Status: a remark of this project from the sepng2 research notes, checked by the referee report on them, with its repair R6, which we apply: it is a consequence of Corollary 9.101.7, part 1, and Corollary 9.102.22, and not a new result.

This statement is not in Lean.

Now the class where the density needs no outside input. Recall from Section 9.11 that, for data $(x, t_1, t_2)$ of T5-R and $L = L_{t_2}$, the element $t_1$ is Krasner approximable over $L$ if there are $a_n \in \mathbb{M}$, separable algebraic over $L$, with $\nu(t_1 - a_n) \to \infty$ and $\nu(t_1 - a_n) > \kappa_L(a_n)$ for each $n$. We say that an NG base $F' = k(x, s_1, s_2)$ with $\tau(F') = 1$ lies in the *Krasner class* if, for one order $(s_a, s_b)$ of its coordinates, $s_a$ is Krasner approximable over $L_{s_b}$.

**Proposition 9.102.23 ((SEP-NG) on the Krasner class).** Let $F' = k(x, s_1, s_2)$ be an NG base with $\tau(F') = 1$ in the Krasner class, with the order $(s_a, s_b)$, and put $N' = h(F')$. Then $A_{N'}(s_b)$ is dense in $\hat F'$, and each finite separable immediate extension of $N'$ in $\tilde\Omega$ is HR. So (SEP-NG) holds at $F'$. The Krasner class contains each field of (O1-K) and the swapped data of each field of (O1-K), and it contains $F_{ex}$.

Status: a result of this project from the sepng2 research notes, checked by the referee report on them, with its repair R3, which we apply: it is relative to Theorem 4.1.2, so to [Kuh10], and to Section 9.10, through Theorem 9.10.9 in Proposition 9.11.14, part 1. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By the proof of Theorem 9.102.17, both orders of the coordinates give data of T5-R, and $\operatorname{dist}(s_1, K_0)$ and $\operatorname{dist}(s_2, K_0)$ are finite. Put $L_b = L_{s_b}$, and let $S_{L_b}$ be the field of the elements of $\hat F'$ that are separable algebraic over $L_b$. Proposition 9.11.14, part 1, for the data $(x, s_a, s_b)$ shows that $S_{L_b}$ is dense in $\hat F'$. Theorem 9.16.2, part 2, for these data gives $S_{L_b} = L_b \cdot A_{N'}(s_b)$. The closure of $A_{N'}(s_b)$ is a closed field. It contains $K_0(s_b)$, so it contains $L_b$. It contains $A_{N'}(s_b)$. So it contains $S_{L_b}$, and the closure of $S_{L_b}$, which is $\hat F'$. This is the density. It is the argument of the proof of Proposition 9.55.7, part 2, with Proposition 9.11.14, part 1, in place of Theorem 9.15.17, part 5.

Theorem 9.102.3 with $i = b$ now applies: (i) holds, (ii) holds by Corollary 9.102.22, and $m \ge 2$ (Theorem 9.2.4).

A field of (O1-K) has $\tau = 1$, and (C) fails for it (Definition 9.10.15, part 2). So it is an NG base with $\tau = 1$ by Lemma 9.99.3, part 2, and it lies in the Krasner class with the order $(t_1, t_2)$ by the definition of (O1-K). The same holds for the swapped data. The field $F_{ex}$ is an NG base with $\tau = 1$ (Example 9.99.5), and $t_1$ is Krasner approximable over $L_{t_2}$ (Theorem 9.71.10). $\square$

So the case of Theorem 9.102.17 with no outside input extends from (O1-K) to all NG bases with $\tau = 1$ in the Krasner class, also outside (O). At $F_{ex}$ this gives a second proof of Corollary 9.102.10.

Outside the Krasner class and at $\delta = 2$ we do not know the density. We now show that what is missing is a case of (LOC), with no FIN hypothesis. Recall (LOC) from Section 9.55, before Remark 9.55.8, and write (LOC*) for this special case of it.

(LOC*) Let $(x, s_1, s_2)$ be data of T5-R such that $\partial_1 = d/ds_1$ over $K_0(s_2)$ is not continuous and $F' = k(x, s_1, s_2) \subseteq \operatorname{cl}(s_2)$. Put $N' = h(F')$, and let $L'$ be the closure of $A_{N'}(s_2)$. Assume that $s_1$ is transcendental over $L'$, and that each element of $\hat F'$ that is separable algebraic over $L'$ lies in $L'$. Then $s_1$ is not in the closure of $L'(s_1^p)$.

*Correction.* (LOC*) is false. Section 9.104 gives a counterexample: the field $F_\pi$ of Setting 9.80.11 with $q_n = p$, in the order $(t_2, t_1)$. Write $L_{t_1}$ for the closure of $K_0(t_1)$. In this order the derivation $d/dt_2$ over $K_0(t_1)$ is not continuous, $t_2 \in P(L_{t_1})$ is transcendental over $L_{t_1}$, and the closure of the algebraic part $A_{h(F_\pi)}(t_1)$ is $L_{t_1}$, so it is not dense in $\hat F_\pi$. So the swapped data of $F_\pi$ are case 2 of Theorem 9.102.25, with $s_1 = t_2$, $s_2 = t_1$ and $L' = L_{t_1}$. Theorem 9.102.25 needs no outside input. So these data satisfy every hypothesis of (LOC*), and by the next paragraph its conclusion fails for them. Since (LOC*) is a case of (LOC), (LOC) is false too. The field $F_\pi$ has $\delta = 2$. At $\delta = 1$ the hypotheses of (LOC*) never hold together (Corollary 9.103.14, part 1), so (LOC*) holds there.

(LOC*) is a case of (LOC) with $t = s_1$. Indeed, $L'$ is complete, it contains $K_0(s_2)$, so it contains $K_0$, and it lies in $\hat F'$. The closure $N$ of $L'(s_1)$ contains $F'$ and lies in $\hat F'$, so $N = \hat F'$, and the hypothesis on $N$ in (LOC) is the hypothesis on $\hat F'$ in (LOC*). Also $s_1$ lies in $\operatorname{cl}(s_2)$, the closure of $K_0(s_2)^{ac}$, which lies in the closure of $L'^{ac}$. This is the extra hypothesis that Remark 9.55.8 names. On the other hand, $\partial_1$ is not continuous, so Lemma 9.13.6, part 3, puts $s_1$ in the closure of $L_{s_2}(s_1^p)$, which lies in the closure of $L'(s_1^p)$. So the conclusion of (LOC*) never holds, and (LOC*) says that its hypotheses never hold together.

**Theorem 9.102.24 (the density, or a counterexample to (LOC*)).** Let $(x, s_1, s_2)$ be data of T5-R such that $\partial_1$ is not continuous. Put $F' = k(x, s_1, s_2)$, $N' = h(F')$ and $A = A_{N'}(s_2)$, and let $L'$ be the closure of $A$. Then exactly one of the following holds.

1. $A$ is dense in $\hat F'$.
2. $L'$ and $s_1$ satisfy all hypotheses of (LOC*). So they are a counterexample to (LOC*) and to (LOC).

If $F'$ is an NG base with $\tau = 1$, then in case 1 each finite separable immediate extension of $N'$ in $\tilde\Omega$ is HR.

Status: a result of this project from the sepng2 research notes, checked by the referee report on them, with its repairs R1 and R2, which we apply: the theorem is stated for all data of T5-R with $\partial_1$ not continuous, and the dichotomy needs no outside input. The dichotomy uses only Lemma 9.102.20, Lemma 9.13.6, part 3, and Theorem 9.12.2, part 3, with the status given there. It needs no FIN hypothesis. The last claim is relative to Theorem 4.1.2, so to [Kuh10]. Case 2 occurs: the swapped data of $F_\pi$ with $q_n = p$ are an example (Section 9.104). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The two cases exclude each other: in case 2, $s_1 \notin L'$, so $L' \ne \hat F'$. By Theorem 9.12.2, part 3, $F' \subseteq \operatorname{cl}(s_2)$. By Lemma 9.102.20 with $K_1 = K_0(s_2)$, the field $L'$ is complete, $L' \subseteq \hat F'$, and each element of $\hat F'$ that is separable algebraic over $L'$ lies in $L'$. The field $L'$ is closed and contains $K_0(s_2)$, so it contains $L = L_{s_2}$.

Step 1 (the iterated criterion). For each $e \ge 1$, $s_1$ lies in the closure $C_e$ of $L(s_1^{p^e})$. We use induction on $e$. For $e = 1$ this is Lemma 9.13.6, part 3. Let $s_1 \in C_e$. The map $y \mapsto y^p$ has $\nu(y^p - z^p) = p\nu(y - z)$, so it is continuous. It maps $L(s_1^{p^e})$ into $L^p(s_1^{p^{e+1}}) \subseteq L(s_1^{p^{e+1}})$. So $s_1^p \in C_{e+1}$. The field $C_{e+1}$ is closed, and it contains $L$ and $s_1^p$. So it contains $L(s_1^p)$ and its closure $C_1$, which contains $s_1$.

Step 2. Let $s_1 \in L'$. Then $L'$ contains $K_0(s_1, s_2) = F'$, and $L'$ is closed, so $L' = \hat F'$. So case 1 holds.

Step 3. Let $s_1 \notin L'$. Suppose that $s_1$ is algebraic over $L'$. The separable closure of $L'$ in $L'(s_1)$ lies in $\hat F'$, so it is $L'$ by Lemma 9.102.20. So $L'(s_1)/L'$ is purely inseparable, and $s_1^{p^e} \in L'$ for some $e \ge 1$. Then $L(s_1^{p^e}) \subseteq L'$, and $C_e \subseteq L'$, since $L'$ is closed. By Step 1, $s_1 \in L'$, a contradiction. So $s_1$ is transcendental over $L'$.

Step 4. In the situation of Step 3, the data $(x, s_1, s_2)$ are data of T5-R with $\partial_1$ not continuous and $F' \subseteq \operatorname{cl}(s_2)$, the element $s_1$ is transcendental over $L'$, and each element of $\hat F'$ that is separable algebraic over $L'$ lies in $L'$. These are the hypotheses of (LOC*). So case 2 holds. By the text before the theorem, the conclusion of (LOC*) and of (LOC) fails for $L'$ and $s_1$.

The last claim. Let $F'$ be an NG base with $\tau = 1$. By the proof of Theorem 9.102.17, $\operatorname{dist}(s_2, K_0) < \infty$. In case 1, Corollary 9.102.22 gives (ii), and Theorem 9.102.3 with $i = 2$ gives the claim. $\square$

**Corollary 9.102.25 ((LOC*) is Proposition 9.55.7, part 2).** (LOC*) holds if and only if Proposition 9.55.7, part 2, holds for all data of T5-R: for all data of T5-R with $\partial_1$ not continuous, $A(U)$ is dense in $\hat F$. In particular, (LOC) implies Proposition 9.55.7, part 2, with no FIN hypothesis.

Status: a result of this project, added by the referee report on the sepng2 research notes as its repair R1, which we apply. It needs no outside input. The equivalence stays true, but both sides are now known to be false: Section 9.104 refutes (LOC*), and with it Proposition 9.55.7, part 2, at $\delta = 2$.

This statement is not in Lean.

*Proof.* Let (LOC*) hold, and let $(x, t_1, t_2)$ be data of T5-R with $\partial_1$ not continuous. Theorem 9.102.25 for these data excludes case 2, so case 1 holds, and $A(U) = A_{N_2}(t_2)$ is dense in $\hat F$. Conversely, let Proposition 9.55.7, part 2, hold, and let $(x, s_1, s_2)$ and $L'$ be as in (LOC*). Then $A_{N'}(s_2)$ is dense in $\hat F'$, so $L' = \hat F'$ contains $s_1$. So the hypothesis of (LOC*) that $s_1$ is transcendental over $L'$ fails, and (LOC*) holds for these data. The last claim holds because (LOC*) is a case of (LOC). $\square$

So (LOC*) is not a new and smaller local statement. It is Proposition 9.55.7, part 2, in a local form. The gain is in the comparison with Remark 9.55.8, which needs FIN at $U$ to reduce to (LOC). Lemma 9.102.20 replaces FIN in the check that $L'$ is separably closed in $\hat F'$, and Step 3 of the proof of Theorem 9.102.25 replaces it in the check that $s_1$ is transcendental over $L'$. If FIN holds at $U$, then $L' = S_L$, and case 2 of Theorem 9.102.25 is the reduction of Remark 9.55.8 with $L' = S_L$.

**Corollary 9.102.26 ((SEP-NG)$_{\tau=1}$ relative to (LOC*)).** Relative to (LOC*), equivalently to Proposition 9.55.7, part 2, (SEP-NG)$_{\tau=1}$ holds, and (HR-R) holds for all data of T5-R with $\tau = 1$. So Question 9.99.18 has a positive answer relative to (LOC*).

Status: a result of this project from the sepng2 research notes, checked by the referee report on them, with its repairs R2 and R3, which we apply. It is conditional on (LOC*), that is, on Proposition 9.55.7, part 2, at the NG bases with $\tau = 1$. Section 9.104 shows that (LOC*) is false, so the corollary is vacuous. Its conclusion holds at $\delta = 1$ with no use of (LOC*) (Corollary 9.103.14 and Theorem 9.103.15), and it is open at $\delta = 2$. It is relative to Theorem 4.1.2, so to [Kuh10], and to Theorem 9.11.3, through Corollary 9.11.6. The claim on (HR-R) is also relative to Theorem 9.99.7, with the status of that theorem. The proof in this section has not had an outside reading. Status note (Section 9.112): its conclusion now holds with no hypothesis (Theorem 9.112.9 and Corollary 9.112.11).

This statement is not in Lean.

*Proof.* Let $F'$ be an NG base with $\tau = 1$. By Theorem 9.93.7, $\partial_1$ or $\partial_2$ is not continuous. After a swap of the coordinates, which gives data of T5-R by the proof of Theorem 9.102.17, $\partial_1$ is not continuous. (LOC*) excludes case 2 of Theorem 9.102.25, so case 1 holds, and each finite separable immediate extension of $h(F')$ is HR. For (HR-R), Theorem 9.99.7, (b) implies (a), with $\tau_0 = 1$ needs only (SEP-NG)$_{\tau=1}$. $\square$

### Part G. Nothing at $\tau = 2$

At $\tau = 2$ the situation is the opposite. Remark 9.102.19 showed that the density fails for both given coordinates. With Theorem 9.102.21 we can say much more: no subfield of transcendence degree at most $m + 1$ over $k$ has a dense algebraic part, for any presentation, and $\tau$ cannot drop along the reduction of Theorem 9.99.7. First note that data of Target T5 with $\tau = 2$ are data of T5-R. Indeed, if $\lambda_1 = \infty$, then $\tau = 1$ (the text after Proposition 9.8.6). If $\lambda_2 = \infty$, then $t_2$ is a limit of elements algebraic over $E$, so $F \subseteq \operatorname{cl}(t_1)$, and $\tau \le 1$.

**Theorem 9.102.27 (no small dense subfield at $\tau = 2$).** Let $F' = k(x, s_1, s_2)$ be data of T5-R with $\tau(F') = 2$, and put $N' = h(F')$.

1. No subfield $P$ of $\hat F'$ with $\operatorname{trdeg}_kP \le m + 1$ is dense in $\hat F'$.
2. Let $K_1$ be a subfield of $N'$ with $\operatorname{trdeg}_kK_1 \le m + 1$, and let $L$ be a finite separable extension of $N'$ in $\mathbb{M}$. Then $A_{N'}(K_1)$ is not dense in $\hat F'$, and $N'$ does not lie in the closure of $A_L(K_1)$.

Status: a result of this project from the sepng2 research notes, checked by the referee report on them, with its repair R5, which we apply. The notes prove part 2 for the subfields $K_1$ with $\operatorname{trdeg}(K_0K_1/K_0) \le 1$. The report gives the argument of part 1, which proves part 2 for all $K_1$ with $\operatorname{trdeg}_kK_1 \le m + 1$. The theorem rests on Theorem 9.12.2, part 2, and Lemma 9.62.1, part 1, with the status given there.

This statement is not in Lean.

*Proof.* (1) Let $b_1, \dots, b_r \in P$ be $p$-independent in $P$. They are $p$-independent in the subfield $k(b_1, \dots, b_r)$, since $k(b_1, \dots, b_r)^p \subseteq P^p$. This field is finitely generated over the perfect field $k$. Let $d$ be its transcendence degree over $k$. Then $d \le r$, and its $p$-degree is $p^d$ (Lemma 3.55.5, part 1), so $r \le d$. So $d = r$, and $b_1, \dots, b_r$ are algebraically independent over $k$. So $r \le \operatorname{trdeg}_kP \le m + 1$, and $[P : P^p] \le p^{m+1}$. Suppose that $P$ is dense in $\hat F'$. The field $\hat F'$ is complete with a nontrivial valuation, so Lemma 9.62.1, part 1, gives $[\hat F' : \hat F'^p] \le p^{m+1}$. But $[\hat F' : \hat F'^p] = p^{m+2}$ by Theorem 9.12.2, part 2. This is a contradiction.

(2) The field $A_{N'}(K_1)$ lies in $\hat F'$, and it is algebraic over $K_1$. So its transcendence degree over $k$ is at most $m + 1$, and part 1 shows that it is not dense. Theorem 9.102.21, part 3, gives the last claim. $\square$

For $K_1 = K_0(u)$ there is a shorter proof that uses only Definition 9.8.1. The field $A_{N'}(u)$ lies in $K_0(u)^{ac}$, so its closure lies in $\operatorname{cl}(u)$. If it were dense in $\hat F'$, then $F' \subseteq \operatorname{cl}(u)$, and $\tau(F') \le 1$. Exercise 12 gives a third proof for the coordinates, through the continuous derivations. Part 1 also extends Proposition 9.62.4, part 1, which treats the finitely generated dense subfields of a field of (O), to all subfields of $\hat F'$ at $\tau = 2$.

**Lemma 9.102.28 ($\tau$ is constant under algebraic changes of data).** Let $F'$ and $F''$ be data of Target T5 with $F''$ algebraic over $F'$. Then $\tau(F'') = \tau(F')$. In particular, $\tau$ keeps its value along the changes of base in the proof of Theorem 9.99.7 and in Proposition 9.24.31.

Status: a result of this project from the sepng2 research notes, checked by the referee report on them. It is elementary.

This statement is not in Lean.

*Proof.* The field $F'F''$ is algebraic over $F'$, so it has transcendence degree $m + 2$ over $k$. The field $F''$ also has transcendence degree $m + 2$ over $k$, so $F'F''$ is algebraic over $F''$, and $F'$ is algebraic over $F''$. For $S \subseteq \mathbb{M}$, the field $\operatorname{cl}(S)$ is algebraically closed (Lemma 9.8.2, part 1). So $F' \subseteq \operatorname{cl}(S)$ if and only if $F'' \subseteq \operatorname{cl}(S)$, and Definition 9.8.1 gives $\tau(F'') = \tau(F')$. In the proof of Theorem 9.99.7, $F$ is algebraic over each base that occurs. The new base of Proposition 9.24.31 lies in $L$, which is algebraic over $F$. $\square$

**Corollary 9.102.29 (condition (ii) fails at $\tau = 2$ for every presentation).** Let $F'$ be data of T5-R with $\tau(F') = 2$, and let $F'' = k(x, s''_1, s''_2)$ be data of Target T5 with $h(F'') = h(F') = N'$. Then $\tau(F'') = 2$, and $F''$ is data of T5-R. For each finite separable extension $L$ of $N'$ and each $i \in \{1, 2\}$, condition (ii) of Theorem 9.102.3 fails for $F''$, $L$ and $s''_i$. This holds at each NG base with $\tau = 2$, so at each field of (O2), and at each datum of T5-R in cell 2 with $\lambda_1 < \infty$.

Status: a result of this project from the sepng2 research notes, checked by the referee report on them. It is relative to Theorem 9.102.28, and, for cell 2, to (T2) of Section 9.99, with the status given there.

This statement is not in Lean.

*Proof.* The field $N'$ is algebraic over $F'$ and over $F''$, so $F''$ is algebraic over $F'$. Lemma 9.102.29 gives $\tau(F'') = 2$, and the text before Theorem 9.102.28 shows that $F''$ is data of T5-R. Theorem 9.102.28, part 2, for $F''$, with $K_1 = K_0(s''_i)$ of transcendence degree $m + 1$ over $k$, gives the claim on (ii). An NG base is data of T5-R by Definition 9.99.1, part 2. Each field of (O2) is an NG base with $\tau = 2$ (Lemma 9.99.3, part 3). A datum of T5-R in cell 2 with $\lambda_1 < \infty$ has $\tau = 2$ by (T2) of Section 9.99. $\square$

**Remark 9.102.30 (the descent method and Question 9.99.19).** The method of this section has two halves. The first half is the descent of Lemma 9.102.2. It needs (ii), which is the density of an algebraic part (Corollary 9.102.22). The second half is Theorem 4.1.2, or Corollary 9.24.27, at the first level: a step that descends is HR. By Theorem 9.102.28 and Corollary 9.102.30, the first half gives nothing at $\tau = 2$: not for (SEP-NG)$_{\tau=2}$ (Question 9.99.19), and not for (SEP) on cell 2. No change of presentation helps, and by Lemma 9.102.29 no change of base along the reduction of Theorem 9.99.7 makes $\tau$ drop. A subfield $K_1$ of $N'$ with $\operatorname{trdeg}_kK_1 = m + 2$ makes Lemma 9.102.2 empty, because then $A_{N'}(K_1) = N'$, and the descent says nothing new. The second half survives. If a step $L$ over an NG base with $\tau = 2$ has the form $L = N'L'$ with $L'$ finite over $h(K_0(s_i))$ and $\operatorname{dist}(s_i, K_0) < \infty$, then $L$ is HR by Corollary 9.24.27. By Lemma 9.102.1 and Theorem 9.102.21, part 1, this form means that $L = N'(b)$ for some $b$ algebraic over $K_0(s_i)$. Whether each minimal step has such an element $b$ is Question 9.102.36. It is not a question about approximation.

Status: a remark of this project from the sepng2 research notes, checked by the referee report on them. It supersedes the last part of Remark 9.102.19.

This statement is not in Lean.

### Part H. Questions

The results above leave six questions. The first asks whether Corollary 9.102.10 has content.

**Question 9.102.31 (existence of a step at $F_{ex}$).** Is $N_2 = F_{ex}^h$ separable-algebraically maximal? Equivalently, is there no proper finite separable immediate extension of $N_2$ in $\tilde\Omega$?

Status: open. A question of this project from the sepng1 research notes, checked by the referee report on them. If the answer is yes, then Corollary 9.102.10 is vacuous, and (SEP-NG) at $F_{ex}$ holds with no content. By Proposition 9.102.11, a step exists if and only if some finite separable extension $L'$ of $N(U)$ gives a proper immediate extension $N_2L'$ of $N_2$. So the search can run over $h(K_0(t_2))$, and by Proposition 9.102.12 over the Artin-Schreier extensions of the rational fields $k(x, r_n)$, as in Example 9.102.13.

This statement is not in Lean.

**Question 9.102.32 (the density outside the Krasner class).** Let $F' = k(x, s_1, s_2)$ be an NG base with $\tau(F') = 1$ outside the Krasner class, and put $N' = h(F')$. Is there, with no outside input, a coordinate $s_i$ such that $A_{N'}(s_i)$ is dense in $\hat F'$? By Theorem 9.102.25, in an order where $\partial_1$ is not continuous, the density of $A_{N'}(s_2)$ is equivalent to (LOC*) for these data. So the question asks for Proposition 9.55.7, part 2, equivalently for (LOC*), at these bases. Both are false in general (Section 9.104), but the counterexample $F_\pi$ lies in the Krasner class when $p \ge 3$.

Status: open. A question of this project from the sepng1 research notes, checked by the referee report on them, restated as the referee report on the sepng2 research notes asks (its repair R1). By Corollary 9.102.22, condition (ii) of Theorem 9.102.3 is this density, so the question is not about a weaker condition. The density is known with no outside input at $\delta = 1$ (Corollary 9.103.14) and on the Krasner class, which contains (O1-K) and $F_{ex}$ (Proposition 9.102.24). So the open class consists of the NG bases with $\tau = 1$ and $\delta = 2$ outside the Krasner class (Corollary 9.103.20, part 3). For $p = 2$ the field $F_\pi$ of Section 9.104 may lie in this class, since the density of $S_L$ in the order $(t_1, t_2)$ is not known there (Question 9.80.18). Status note: $S_L$ is dense in $\hat F_\pi$ for $p = 2$ and every admissible choice (Corollary 9.107.55, part 1). For each choice with (Q) of Definition 9.104.5, which includes each choice with $q_n = 2$, $A(U)$ is dense in the order $(t_1, t_2)$ and (SEP-NG) holds at $F_\pi$ (Corollary 9.107.55, part 5, with Corollary 9.105.27, parts 1 and 3). A positive answer gives (SEP-NG)$_{\tau=1}$ relative to Theorem 4.1.2 only (Theorem 9.102.25), and with it (HR-R)$_{\tau=1}$ relative to Theorem 9.99.7. Status note (Section 9.112): (SEP-NG)$_{\tau=1}$ no longer needs this density (Theorem 9.112.9). The question stays open as a question on density.

This statement is not in Lean.

**Question 9.102.33 (inseparable steps at $F_{ex}$).** At $F_{ex}$, let $L$ be a finite immediate extension of $N_2$ with $\hat L$ inseparable over $\hat F$, for example $L = N_2(a^{1/p})$ with $a \notin \hat F^p$. Is $L$ HR with no outside input? In particular, are there data $(x, s_1, s_2)$ of Target T5 with $N' = h(k(x, s_1, s_2)) \subseteq L$ and $L/N'$ finite, separable and immediate, as in Proposition 9.24.31, such that (i) and (ii) of Theorem 9.102.3 hold for one coordinate?

Status: the first part is answered, and the second part is open. A question of this project from the sepng1 research notes, checked by the referee report on them. The answer to the first part is yes, with no use of [KT18]. The field $F_{ex}$ has $\tau = 1$ and $F_{ex} \not\subseteq \operatorname{cl}(t_1)$ (Theorem 9.71.8, parts 3 and 6), so $\delta(F_{ex}) = 1$ by Remark 9.103.12. Then Theorem 9.103.15 shows that each finite immediate extension of $N_2$ is HR (Corollary 9.102.18). Remark 9.102.16 says where the proof of Theorem 9.102.15 stops.

This statement is not in Lean.

**Question 9.102.34 (a presentation in the Krasner class).** Let $F'$ be an NG base with $\tau(F') = 1$ outside the Krasner class. Are there data $F'' = k(x, s''_1, s''_2)$ of Target T5 with $h(F'') = h(F')$ such that $F''$ lies in the Krasner class?

Status: open. A question of this project from the sepng2 research notes, checked by the referee report on them. By Corollary 9.102.6 with $L = h(F')$, which is relative to Section 9.10, each such $F''$ is again an NG base with $\tau = 1$. So a positive answer gives (SEP-NG) at $F'$ by Proposition 9.102.24, with no outside input. Status note (Section 9.112): (SEP-NG)$_{\tau=1}$ no longer needs such a presentation (Theorem 9.112.9). The question stays open as a question on presentations.

This statement is not in Lean.

**Question 9.102.35 (descent at $\tau = 2$).** Let $F'$ be an NG base with $\tau(F') = 2$, or a datum of T5-R in cell 2 with $\lambda_1 < \infty$, and put $N' = h(F')$. Let $L$ be a minimal finite separable immediate extension of $N'$. Are there data $(x, s''_1, s''_2)$ of Target T5 with $h(k(x, s''_1, s''_2)) = N'$, an index $i$, and an element $b$ algebraic over $K_0(s''_i)$ with $L = N'(b)$?

Status: open. A question of this project from the sepng2 research notes, checked by the referee report on them. If also $\operatorname{dist}(s''_i, K_0) < \infty$, a positive answer makes $L$ HR by Corollary 9.24.27 (Remark 9.102.31). By Corollary 9.102.30 such a $b$ cannot come from the density of an algebraic part.

This statement is not in Lean.

**Question 9.102.36 (the converse of the descent lemma).** Let $F' = k(x, s_1, s_2)$ be data of Target T5, put $N' = h(F')$, and let $i \in \{1, 2\}$. Assume that each finite separable extension $L$ of $N'$ has the form $L = N'L'$ with $L'$ finite over $h(K_0(s_i))$. Is $A_{N'}(s_i)$ then dense in $N'$?

Status: open. A question of this project from the sepng2 research notes, checked by the referee report on them. A positive answer, with Theorem 9.102.28, would show that at $\tau = 2$ some finite separable extension of $N'$ does not descend to $h(K_0(s_i))$, for each coordinate. Status note (Section 9.112): the answer is no. At the swapped data of $F_\pi$ with $q_n = p$, each finite separable extension of $N'$ descends to $h(K_0(t_1))$, but $A_{N'}(t_1)$ is not dense in $N'$ (Corollary 9.112.12).

This statement is not in Lean.

### What stays open

1. Whether $F_{ex}^h$ has a proper finite separable immediate extension (Question 9.102.32). Without one, Corollary 9.102.10 and Proposition 9.102.11 have no content.
2. (SEP-NG)$_{\tau=1}$ at the NG bases with $\delta = 2$ outside the Krasner class: the density of $A_{N'}(s_i)$ for one coordinate at these bases (Question 9.102.33). At $\delta = 1$ it holds (Corollary 9.103.14). (LOC*) and Proposition 9.55.7, part 2, are false in general (Section 9.104), so they no longer give a route. (SEP-NG)$_{\tau=1}$ itself is not refuted: for $p \ge 3$ the field $F_\pi$ lies in the Krasner class (Proposition 9.80.15, parts 2 and 3, and Corollary 9.80.16, part 4), so Proposition 9.102.24 gives (SEP-NG) at it. For $p = 2$ it is open whether (SEP-NG) holds at $F_\pi$. So Question 9.99.18 stays open at $\delta = 2$. Status note: for $p = 2$, Section 9.107 settles $F_\pi$. For every admissible choice, $t_1$ is Krasner approximable over $L$ and $F_\pi$ is not in R_bi (Theorem 9.107.54 and Corollary 9.107.56). For each choice with (Q) of Definition 9.104.5, which includes each choice with $q_n = 2$, (SEP-NG) holds at $F_\pi$ (Corollary 9.107.55, part 5, with Corollary 9.105.27, part 3). Question 9.99.18 stays open only on the residual class of Corollary 9.103.20, part 3. Status note (Section 9.112): closed. (SEP-NG)$_{\tau=1}$ holds at every NG base with $\tau = 1$ (Theorem 9.112.9). The density of Question 9.102.33 stays open as a question in its own right.
3. Whether a change of presentation moves an NG base with $\tau = 1$ into the Krasner class (Question 9.102.35).
4. The second part of Question 9.102.34: a presentation that makes an inseparable step over $F_{ex}^h$ separable with (i) and (ii) of Theorem 9.102.3. The first part has the answer yes (Corollary 9.102.18).
5. (SEP-NG)$_{\tau=2}$ and (SEP): the descent through density gives nothing there (Corollary 9.102.30). A descent by other means is Question 9.102.36, and the converse of the descent lemma is Question 9.102.37. Status note (Section 9.112): Question 9.102.37 has the answer no (Corollary 9.112.12). Perfect density also fails at $\tau = 2$ (Proposition 9.112.14).
6. An outside reading of Theorem 4.1.2 and of Section 9.10, on which most results here rest.
7. The Lean form of this section.

### Exercises

1. Let $L$ be a subfield of $\tilde\Omega$ with $K_0 \subseteq L$, and let $u \in L$. Show that $A_L(u)$ is a subfield of $L$. Show also that $A_L(u) \subseteq A_L(V)$ if $u$ is algebraic over $K_0(V)$. *Hint:* sums, products and inverses of elements algebraic over a field are algebraic over it, and algebraic over algebraic is algebraic.
2. Let $H$ be a henselian valued field, and let $\alpha, \alpha'$ be conjugate over $H$. Show that $\nu(\alpha) = \nu(\alpha')$. *Hint:* an $H$-automorphism $\sigma$ of the normal hull with $\sigma(\alpha) = \alpha'$ maps the valuation to a valuation that extends $\nu$ on $H$. There is only one such valuation.
3. In Lemma 9.102.2 let $p \ne 2$, $n = 2$ and $f = X^2 - a$ with $a \in N'$, $\nu(a) = 0$ and $a$ not a square in $N'$. Compute $\delta$ and $c$. Let $a^* \in L$ with $\nu(a^* - a) > 0$ and $f^* = X^2 - a^*$. Show directly that the map $\varphi$ sends $\pm\sqrt a$ to $\pm\sqrt{a^*}$ with the same sign, for a suitable choice of the square roots. *Hint:* $\delta = \nu(2\sqrt a) = 0$ and $c = 0$. Use $\sqrt{a^*} - \sqrt a = (a^* - a)/(\sqrt{a^*} + \sqrt a)$, and choose the sign of $\sqrt{a^*}$ so that $\nu(\sqrt{a^*} + \sqrt a) = 0$.
4. In Example 9.102.13 let $\gamma \in q_1\Gamma$. Show that $t^{-\gamma}t_2^{q_1} - t^{-\gamma/q_1}t_2 \in \wp(U)$, and deduce that $N_2(\theta) = N_2(\theta_2)$ with $\wp(\theta_2) = (t^{-\gamma/q_1} - zt^{-\gamma})t_2 + t^{\varepsilon_0 - \gamma}$. *Hint:* for $w \in U$ we have $w^p - w \in \wp(U)$, so $w^{q} - w \in \wp(U)$ for each power $q$ of $p$. Take $w = t^{-\gamma/q_1}t_2$, and use $c_1 = t^{\varepsilon_0}$.
5. Let $H$ be a henselian field with value group $\Gamma$, and let $g \in H$ with $\nu(g) < 0$ and $\nu(g) \notin p\Gamma$. Let $\theta$ be a root of $X^p - X - g$. Show that $\nu(\theta) = \nu(g)/p$, so $H(\theta)/H$ is not immediate. *Hint:* if $\nu(\theta) \ge 0$, then $\nu(\theta^p - \theta) \ge 0$. So $\nu(\theta) < 0$, and then $\nu(\theta^p) < \nu(\theta)$.
6. Let $F_1$ be a finite extension of $U$ in $\tilde\Omega$. Show that $h(F_1) = N(U)F_1$, and that it is finite over $N(U)$. *Hint:* $N(U)F_1$ is finite over the henselian field $N(U)$, so it is henselian and contains $h(F_1)$ by (H). Conversely $h(F_1)$ is henselian and contains $U$, so it contains $N(U)$.
7. Let $M/B$ be a finite extension that is both separable and purely inseparable. Show that $M = B$. *Hint:* the minimal polynomial of $a \in M$ over $B$ is separable and has the form $X^{q} - b$ with $q$ a power of $p$, so $q = 1$.
8. In Corollary 9.102.6, show that $\hat F'' = \hat L$. *Hint:* $\hat F''$ is complete, so henselian, and it contains $F''$. So it contains $h(F'') = L$. And $F''$ is dense in $\hat F''$.
9. In Proposition 9.102.12, assume $[L : N_2] = p$. Show that $F_1$ is an Artin-Schreier extension of degree $p$ of $k(x, r_n)$. *Hint:* $r_n \in N_2$ by Step 8 of the proof of Theorem 9.71.8, so $K_0(r_n) \subseteq N_2$. If $\theta_n \in K_0(r_n)$, then $L = N_2(\theta_n) = N_2$.
10. Let $B$ be a field of characteristic $p$, and let $b \in B$. Show that $X^p - X - b$ is irreducible over $B$ if it has no root in $B$. *Hint:* if $\theta$ is a root, the roots are $\theta + c$ with $c \in \mathbb{F}_p$. A monic factor of degree $d$ has a coefficient $-(d\theta + c')$ with $c' \in \mathbb{F}_p$ in front of $X^{d-1}$.

11. Prove (R) of Part F. *Hint:* the discriminant is a polynomial in the coefficients, so $\operatorname{disc}(Q) \ne 0$ when the $q_j$ are close to the $p_j$. Put $c = \min(0, \nu(y))$. Then $\nu(Q(y)) = \nu(Q(y) - P(y)) > M_0 + dc$, and $Q(y) = \prod_l(y - \beta_l)$ over the roots $\beta_l$ of $Q$ in $\mathbb{M}$. Take $M_0 > d\delta - dc$.
12. Let $F' = k(x, s_1, s_2)$ be data of T5-R with $\tau(F') = 2$, and put $N' = h(F')$. Show directly that $A_{N'}(s_1)$ is not dense in $\hat F'$. *Hint:* by Theorem 9.93.7, $\partial_2$ is continuous, and by Lemma 9.11.2, part 2, it has a continuous extension $D$ to $\hat F'$. For $a \in A_{N'}(s_1)$, the minimal polynomial $P$ of $a$ over $K_0(s_1)$ is separable, as in the proof of Lemma 9.102.1, and $0 = D(P(a)) = P'(a)D(a)$. So $D$ vanishes on the closure of $A_{N'}(s_1)$, but $D(s_2) = 1$.
13. Let $P$ be a field that contains a perfect field $k$, with $\operatorname{trdeg}_kP = r < \infty$. Show that $[P : P^p] \le p^r$. Give an example with $[P : P^p] < p^r$. *Hint:* follow part 1 of the proof of Theorem 9.102.28. For the example, take $P$ perfect, for example the perfect hull of $k(z)$.
14. In Theorem 9.102.21, let $K_1 = N'$. Show that the theorem then says only that $A_L(N') = L$ and that $N'$ is dense in itself. Then let $K_1 = k$ and let $N'$ be the henselization of $K_0$. Show that $A_{N'}(k) = k$, and that $N'$ is not in the closure of $A_L(k)$. *Hint:* $k$ is algebraically closed, and its closure is $k$, since the valuation is trivial on $k$.

### What this section does not prove

1. It does not prove that $F_{ex}^h$ has a proper finite separable immediate extension. So Corollary 9.102.10 may be vacuous.
2. It does not prove (SEP-NG)$_{\tau=1}$ at $\delta = 2$ outside the Krasner class. Theorem 9.102.17 and Corollary 9.102.18 hold only at $\delta = 1$ and on the classes named there. The hypothesis (LOC*) of Corollary 9.102.27 is false (Section 9.104). Status note (Section 9.112): Theorem 9.112.9 proves it.
3. It does not prove that $\theta \notin N_2$, or that $N_2(\theta)/N_2$ is immediate, in Example 9.102.13.
4. Its own method does not treat the finite immediate steps over $F_{ex}^h$ with $\hat L$ inseparable over $\hat F$. Section 9.103 shows that they are HR (Theorem 9.103.15, with Remark 9.103.12).
5. It does not prove or refute (SEP), (SEP-NG)$_{\tau=2}$ or Question 9.99.19. It shows only that the descent through density does not reach them (Corollary 9.102.30).
6. It does not claim property M for the fields $G$ of Proposition 9.99.17, and it does not use property M.
7. It does not formalize any statement in Lean.

### The next step

The most concrete next step is Question 9.102.32. Proposition 9.102.11 reduces it to the finite separable extensions $L'$ of $h(K_0(t_2))$, and Proposition 9.102.12 says that the Artin-Schreier steps can be sought over the rational fields $k(x, r_n)$. So one should decide, for an explicit $G \in K_0(X)$ as in Example 9.102.13, whether $\wp(\theta) = G(r_n)$ gives a proper immediate step over $N_2$. Proposition 9.102.12 then gives its HR form. The second step is Question 9.102.33 on the NG bases outside the Krasner class, where the density of the algebraic part over one coordinate is the only missing input. By Theorem 9.102.25 it is (LOC*) at these bases. (LOC*) is false in general (Section 9.104), so a proof at these bases must use properties that the swapped data of $F_\pi$ do not have. Such a proof can use structure that (LOC) does not have: $L'$ is the closure of a field that is separable algebraic over $K_0(s_2)$, it is separably closed in $\hat F'$, the $p$-degree of $\hat F'$ is at most $p^{m+1}$, and $s_1$ lies in the closure of $L_{s_2}(s_1^{p^e})$ for every $e$ (Step 1 of the proof of Theorem 9.102.25). Question 9.102.35 gives a second way, through a change of presentation. At $\tau = 2$ a different idea is needed (Question 9.102.36). In Lean, the first targets are Lemma 9.102.2 and Theorem 9.102.21, which need only Krasner's lemma and the continuity of roots.

### Status

- Lemmas 9.102.1, 9.102.2 and 9.102.9, Theorem 9.102.3, Remark 9.102.4, Proposition 9.102.5, Corollary 9.102.6, Remark 9.102.7, Corollary 9.102.10, Propositions 9.102.11 and 9.102.12, Remark 9.102.14, Theorem 9.102.15, Theorem 9.102.17, Corollary 9.102.18, Remark 9.102.19 and Questions 9.102.32 to 9.102.34 are a result of this project from the sepng1 research notes, checked by the referee report on them. The report found no false statement and one invalid step, in the proof of Lemma 9.102.2.
- Lemma 9.102.20, Theorem 9.102.21, Corollary 9.102.22, Remark 9.102.23, Proposition 9.102.24, Theorem 9.102.25, Corollary 9.102.27, Theorem 9.102.28, Lemma 9.102.29, Corollary 9.102.30, Remark 9.102.31 and Questions 9.102.35 to 9.102.37 are a result of this project from the sepng2 research notes, checked by the referee report on them. That report found no false statement and one gap, in the summary form of Theorem 9.102.28, which its repair R5 closes. Corollary 9.102.26 and part 1 of Theorem 9.102.28 come from that report. Question 9.102.33 is the question of the sepng1 notes in the form that the sepng2 report asks for.
- The repairs, which we apply. R1: the proof of Lemma 9.102.2, by the matching of the roots of $f$ and $f^*$ and Krasner's lemma over $L$ and over $N'$. R2: Remark 9.102.19 and the text after Proposition 9.102.11 speak of the density of the algebraic part, not of hypothesis (ii). R3: Remark 9.102.16 replaces the paragraph of the notes on the case $\hat L$ inseparable over $\hat F$. R4: Proposition 9.102.12, part 2, allows $F_1 = k(x, r_n)$. R5: the citation of Lemma 9.99.3, part 2, in Remark 9.102.7. R6: the status lines.
- The repairs of the referee report on the sepng2 research notes, which we apply. R1: Corollary 9.102.26, the equivalence of (LOC*) and Proposition 9.55.7, part 2, and the restated Question 9.102.33. R2: Corollary 9.102.27 needs no more outside input than Theorem 9.102.17, and we do not claim that it needs less; the dichotomy of Theorem 9.102.25 needs no outside input. R3: the status lines of Proposition 9.102.24 and Corollary 9.102.27. R4 concerns a remark of the notes on other presentations, which we state as Question 9.102.35; Corollary 9.102.6, which it uses, is relative to Section 9.10. R5: part 1 of Theorem 9.102.28. R6: Fact A of Section 9.16 in Lemma 9.102.20, and Remark 9.102.23 as a consequence of Corollary 9.101.7, part 1. R7 concerns a corollary of the notes that we leave out.
- Changes after Section 9.104, which refutes (LOC*) and (LOC), Proposition 9.55.7, part 2, at $\delta = 2$, and the forward direction of [KT18, Lemma 2.4](b) in characteristic $p$. Theorem 9.102.17 and Corollary 9.102.18 are restricted to the classes where the density is known, and are open at $\delta = 2$ outside the Krasner class. (LOC*) has a Correction. Corollary 9.102.27 is vacuous. Corollary 9.102.26 stays true, with both sides false. The first part of Question 9.102.34 has the answer yes. Theorem 9.102.25, case 2, occurs.
- Written for this section, not yet refereed separately: Example 9.102.13, Remark 9.102.16 in its present wording, Remark 9.102.8, which the report proposes, the last sentence of Proposition 9.102.12, part 2, the text on (LOC*) before Theorem 9.102.25, and the exercises.
- Left out: the observation that the separable towers of Theorems 9.71.8 and 9.71.9 lie in $F_{ex}^h$, which Section 9.99 already states and which we recall in the text before Lemma 9.102.9; a remark on property D of the new base, which Theorem S makes unnecessary; the comparison with property M; the heuristic remarks of both sets of notes; and the corollary of the sepng2 notes on the class where FIN holds and $F' \not\subseteq \operatorname{cl}(s_1)$, which Remark 9.102.23 covers in part.
- Relativity: Theorem 9.102.3, Remark 9.102.8, Corollary 9.102.10, Propositions 9.102.11 and 9.102.12, Example 9.102.13, Remark 9.102.14 and Theorem 9.102.15 are relative to Theorem 4.1.2, so to [Kuh10]. Proposition 9.102.5, Corollary 9.102.6 and Remark 9.102.7 are relative to Section 9.10, which has had no outside reading. Theorem 9.102.17 is relative to Theorem 4.1.2, to Section 9.10 and to Theorem 9.11.3, and it no longer uses [KT18]. Corollary 9.102.18 has the status of Theorem 9.103.15. Proposition 9.102.24 is relative to Theorem 4.1.2 and Section 9.10. Theorem 9.102.25 is relative to Theorem 4.1.2 in its last claim only. Corollary 9.102.27 is conditional on (LOC*), which is false (Section 9.104), so it is vacuous. Theorem 9.102.28 and Corollary 9.102.30 rest on Theorem 9.12.2, part 2, Lemma 9.62.1, part 1, and, for cell 2, (T2) of Section 9.99. Lemmas 9.102.1, 9.102.2, 9.102.9, 9.102.20 and 9.102.29, Theorem 9.102.21, Corollaries 9.102.22 and 9.102.26, and the dichotomy of Theorem 9.102.25 need no outside input.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. A finite separable step over a henselian field descends to a subfield as soon as the algebraic part of the step over that subfield comes close to every element of the base: replace the minimal polynomial of a generator by a nearby one, match the roots, and apply Krasner's lemma twice. At the NG bases with $\tau = 1$, the density of the algebraic part over one coordinate gives this closeness, and Theorem 4.1.2 then gives the henselian rational form at the first level of that coordinate. The étale exchange of Section 9.10 shows that the new data are again of the same kind. The closeness is exactly the density of the algebraic part of the base, because the closure of an algebraic part is separably closed in the completion. This density holds with no outside input on the Krasner class and at $\delta = 1$ (Section 9.103). Elsewhere it is a case of (LOC), and Section 9.104 shows that this case is false in general. At $\tau = 2$ it fails for every subfield of transcendence degree at most $m + 1$, by a count of $p$-degrees.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: the uniqueness of the extension of a henselian valuation to an algebraic extension, so conjugates over a henselian field have the same value, in Lemma 9.102.2.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Named: Lemma 2.4. Earlier forms of Theorem 9.102.17 and Corollary 9.102.18 used it, through Proposition 9.55.7, part 2, and Theorem 9.15.17, part 5. The present forms do not use it. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.1.2, in Theorem 9.102.3 and the results that depend on it.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a complete field of rank one is henselian, and a finite extension of it is complete, in (H).

Cross-references: Section 3.55 (Lemmas 3.55.4 and 3.55.5), Section 9.7 (Question 9.7.4), Section 4.1 (Theorem 4.1.2), Section 4.2 (Theorem 4.2.9), Section 4.5 (Lemma 4.5.1), Section 9.1 (Definition 9.1.1), Section 9.2 (Theorem 9.2.4), Section 9.5 (Lemma 9.5.27), Section 9.6 (Proposition 9.6.10), Section 9.8 (Definition 9.8.1, Lemma 9.8.2, Proposition 9.8.6), Section 9.10 (Lemma 9.10.1, Theorem 9.10.3, Corollary 9.10.10, Definition 9.10.15), Section 9.11 (Lemma 9.11.2, Theorem 9.11.3, Corollary 9.11.6, Proposition 9.11.14, the class (O1-K)), Section 9.12 (Theorem 9.12.2), Section 9.13 (Lemma 9.13.6), Section 9.16 (Fact A, Theorem 9.16.2), Section 9.15 (Theorem 9.15.17), Section 9.24 (Definition 9.24.17, Proposition 9.24.26, Corollary 9.24.27, Propositions 9.24.31 and 9.24.34, Remark 9.24.35), Section 9.55 (Proposition 9.55.7, (LOC), Remark 9.55.8), Section 9.62 (Lemma 9.62.1, Proposition 9.62.4), Section 9.71 (Setting 9.71.6, Theorems 9.71.8, 9.71.9 and 9.71.10), Section 9.76, Section 9.93 (Theorem 9.93.7), Section 9.101 (Corollary 9.101.7), Section 9.99 ((T2), Definition 9.99.1, Lemma 9.99.3, Example 9.99.5, Theorem 9.99.7, Remark 9.99.10, Propositions 9.99.16 and 9.99.17, Questions 9.99.18 and 9.99.19), Section 9.80 (Setting 9.80.11, Proposition 9.80.15, Corollary 9.80.16, Question 9.80.18), Section 9.103 (Corollaries 9.103.11, 9.103.14 and 9.103.20, Remark 9.103.12, Theorem 9.103.15), Section 9.104.
