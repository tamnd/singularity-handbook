---
title: Balanced pairs and all base steps
nodes: []
sources: [Kuh-book, KK05, CP19, CJS20, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Balanced pairs and all base steps

Problem 11.41.14 asks two questions. The first question is whether each field that we get from $\mathbb{F}_c$ by a finite number of base steps $N \mapsto N(s^{1/p})$ is split. The second question is the smallest open case: a step with a tie over a field that is well split by $(\theta, t)$ with $(2/p^2, 0)$, for example $\mathbb{F}_c(x^{1/p^2})$. Section 11.41 proved the first question for at most two steps and for some chains. Its normal form needs a corrector for each step with a tie, and for the type $(2/p^2, 0)$ by $(\theta, t)$ it knew no corrector.

This section answers the first question positively, given the claims of Sections 6.10 and 6.19. The idea is simple. The definition of a split field does not depend on the order of the $p$-basis. So in a step with a tie, the normal form of Theorem 11.41.6 can keep either element of the $p$-basis, if it has a corrector for that order (Lemma 11.43.1). For the type $(2/p^2, 0)$ by $(\theta, t)$, Section 11.41 tried to keep $t$, and the corrector $t^{-1}$ has the wrong value. If we keep $\theta$, the corrector is $\theta^{-1}$, and it works when $\nu(\theta) = 1/p^2$. In general we write the numbers as $(0, r)$ and keep the element $z_b$ with the number $r$. Its inverse is a corrector when $\nu(z_b) = r/2$. We call such a pair *balanced* (Definition 11.43.2).

The field $\mathbb{F}_c$ is balanced by $(t, x)$ with $(0, 2)$, because $\nu(x) = 1$. Each base step over a balanced field gives a balanced field (Theorem 11.43.3). In a step of the second kind the new element is $(z_b + b'')^{1/p}$ with $\nu(b'') > r$, so its value is $r/(2p)$, and the new number is $r/p$. So each field after a finite number of base steps is well split with the numbers $(0, 2/p^j)$, and its distances are $\mathbb{Z}[1/p]$ (Corollary 11.43.4). This holds for each finite purely inseparable extension of $\mathbb{F}_c$ in $H$. It answers the second question for $\mathbb{F}_c(x^{1/p^2})$ and for each field that base steps reach (Corollary 11.43.5). With Proposition 11.27.7 it gives Target T7 and Target T7$^{\mathrm{M}}$ at each field that is reached from the field of Corollary 6.10.17 by the steps of Proposition 11.27.7, with no bound on the number of steps (Corollary 11.43.6), given the claims that Theorem 11.27.3 uses.

What stays open is smaller. We do not know if each well split field has a balanced pair. Proposition 11.43.7 gives a sufficient condition, and Problem 11.43.11 states the rest. We know no well split field that is not a finite purely inseparable extension of $\mathbb{F}_c$.

We are honest about the value of these results. They are conditional on the claims of Sections 6.10 and 6.19, and Corollary 11.43.6 is also conditional on the claims that Theorem 11.27.3 uses. For $m = 2$ the conclusion of Corollary 11.43.6 is known from Theorem 3.48.7, a result of this project that rests on [CP19] and [CJS20] (Remark 7.1.4, part 1). For each $m$, Theorem 7.14.1, part 1, a result of this project that no outside expert has read, gives HR, M and local uniformization for these fields by another route. So this section is about the reach of the method of Sections 11.27, 11.36 and 11.41.

### The setting

We use the setting and the notation of Section 11.41. So $H = k((x^{\mathbb{Q}}))$ with the valuation $\nu$ and $\nu(x) = 1$, $k$ is algebraically closed of characteristic $p$, $c$ is a sequence in $k$ with (G), $t = \omega(c)$, and $\mathbb{F}_c$ is the closure of $k(x, t)$ in $H$. For a field $N$ we write $d_N(g) = \operatorname{dist}(g, N^p)$ and $D(N)$ for the set of the distances of $N$. We use the distance $\pi$ to all $p$-th powers and the excess $\varepsilon = \pi - \nu$ of Lemma 11.41.5, and split fields, well split fields and correctors as in Definition 11.41.3. A *base step* is a map $N \mapsto N(s^{1/p})$ with $s \in N \setminus N^p$, where $s^{1/p}$ is the root in $H$. The field $H$ is perfect, so this root exists.

### Balanced pairs

**Lemma 11.43.1 (the order of the $p$-basis).** Let $N$ be a complete field of rank one and characteristic $p$ with $[N : N^p] = p^2$.

1. $N$ is split by $(z_1, z_2)$ with $(r_1, r_2)$ if and only if $N$ is split by $(z_2, z_1)$ with $(r_2, r_1)$. The same holds for well split.
2. Let $N$ be well split by $(z_1, z_2)$ with $(r_1, r_2)$. If $r_1 - r_2 = -2\nu(z_2)$, then $z_2^{-1}$ is a corrector of $N$ for the order $(z_1, z_2)$.
3. Theorem 11.41.6 holds with the two pairs $(z_1, r_1)$ and $(z_2, r_2)$ exchanged. In particular, let $N$ be well split by $(z_1, z_2)$ with $(r_1, r_2)$, with $r_1, r_2 \in \mathbb{Z}[1/p]$, let $s \in N \setminus N^p$ have a tie, $\nu(\partial_1s) + r_1 = \nu(\partial_2s) + r_2$, and let $q$ be a corrector for the order $(z_2, z_1)$, that is, $\partial_2q = 0$, $\nu(\partial_1q) = r_2 - r_1$ and $\pi(q) \ge r_2$. Then there are $g \in N^\times$, $h \in N$ and $\kappa \in k^\times$ with $s' = g^ps - h^p = z_2 + \kappa q + b''$ and $\nu(b'') > r_2$, and $N(s^{1/p})$ is well split by $(s'^{1/p}, z_1)$ with $(r_2/p, r_1)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is elementary, given Definition 11.41.3, Lemma 11.41.5 and Theorem 11.41.6 with their status.

*Proof.* (1) The derivations dual to $(z_2, z_1)$ are $\partial_2$ and $\partial_1$ in this order. The formula $d_N(g) = \min(\nu(\partial_1g) + r_1, \nu(\partial_2g) + r_2)$ does not change when we exchange the two terms of the minimum. The other conditions of well split are the same for the two orders.

(2) We have $\partial_1z_2 = 0$, so $\partial_1(z_2^{-1}) = -z_2^{-2}\partial_1z_2 = 0$. Also $\partial_2(z_2^{-1}) = -z_2^{-2}$, with the value $-2\nu(z_2) = r_1 - r_2$. By Lemma 11.41.5, part 2, $\varepsilon(z_2^{-1}) = \varepsilon(z_2)$, so
$$\pi(z_2^{-1}) = -\nu(z_2) + \varepsilon(z_2) = \pi(z_2) - 2\nu(z_2) \ge r_2 - 2\nu(z_2) = r_1.$$

(3) By part 1, $N$ is well split by $(z_2, z_1)$ with $(r_2, r_1)$. Theorem 11.41.6, part 3, for this order and the corrector $q$ gives the claim. The other parts of Theorem 11.41.6 for the order $(z_2, z_1)$ are its parts 2 and 1 for the order $(z_1, z_2)$. $\square$

Part 2 is the remark after Theorem 11.41.6. The point of part 3 is the choice. In a step with a tie, both elements of the $p$-basis have a dominant term in $ds$, and the normal form can keep the one for which we know a corrector.

**Definition 11.43.2 (balanced pairs).** Let $N$ be well split by $(z_0, z_b)$ with $(0, r)$, where $r \in \mathbb{Z}[1/p]$ and $r \ge 0$. We say that $N$ is *balanced* by $(z_0, z_b)$ with $(0, r)$ if $\nu(z_b) = r/2$.

This statement is not in Lean.

Status: a definition of this section.

If $N$ is balanced by $(z_0, z_b)$ with $(0, r)$, then $0 - r = -2\nu(z_b)$, so $z_b^{-1}$ is a corrector of $N$ for the order $(z_0, z_b)$ by Lemma 11.43.1, part 2. Explicitly, $\partial_0(z_b^{-1}) = 0$, $\nu(\partial_b(z_b^{-1})) = -r$ and $\pi(z_b^{-1}) \ge 0$, where $\partial_0$ and $\partial_b$ are the derivations dual to $(z_0, z_b)$.

By Corollary 11.41.7, part 1, $\mathbb{F}_c$ is well split by $(t, x)$ with $(0, 2)$, and $\nu(x) = 1 = 2/2$. So $\mathbb{F}_c$ is balanced by $(t, x)$ with $(0, 2)$. A field that is well split by $(\theta, t)$ with $(2/p^2, 0)$, as in Problem 11.41.14, part 2, is well split by $(t, \theta)$ with $(0, 2/p^2)$ by Lemma 11.43.1, part 1. It is balanced by this pair if and only if $\nu(\theta) = 1/p^2$. For the same field the corrector $t^{-1}$ of the order $(\theta, t)$ would need $2/p^2 - 0 = -2\nu(t) = 2/p$, which is false.

### The step over a balanced field

**Theorem 11.43.3 (a step over a balanced field).** Let $N$ be balanced by $(z_0, z_b)$ with $(0, r)$, with the dual derivations $\partial_0$ and $\partial_b$. Let $s \in N \setminus N^p$, $\theta = s^{1/p}$, $N' = N(\theta)$, $A = \partial_0s$ and $B = \partial_bs$.

1. (First kind or a tie.) If $\nu(A) \le \nu(B) + r$, there are $g \in N^\times$, $h \in N$ and $\kappa \in k$ such that $s' = g^ps - h^p = z_0 + \kappa z_b^{-1} + b''$ with $b'' \in N$ and $\nu(b'') > 0$. Here $\kappa = 0$ if $\nu(A) < \nu(B) + r$, and $\kappa \ne 0$ if $\nu(A) = \nu(B) + r$. Then $N'$ is balanced by $(\theta', z_b)$ with $(0, r)$, where $\theta' = s'^{1/p} = g\theta - h$.
2. (Second kind.) If $\nu(B) + r < \nu(A)$, there are $g \in N^\times$ and $h \in N$ such that $s' = g^ps - h^p = z_b + b''$ with $\nu(b'') > r$. Then $\nu(\theta') = r/(2p)$, and $N'$ is balanced by $(z_0, \theta')$ with $(0, r/p)$.
3. $D(N) = \mathbb{Z}[1/p]$ and $D(N') = \mathbb{Z}[1/p]$. The inverse of the second element of the new balanced pair is a corrector of $N'$: $z_b^{-1}$ in part 1 and $\theta'^{-1}$ in part 2.

In each case $N'^p = N^p(s) = N^p(s')$ and $N' = N(\theta')$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.41.6 and Lemma 11.43.1 with their status, and through them Proposition 11.41.4, Lemma 11.41.5 and the claims of Sections 6.10 and 6.19 that Theorem 11.41.6 uses.

*Proof.* We use Theorem 11.41.6 with $(z_1, z_2) = (z_0, z_b)$ and $(r_1, r_2) = (0, r)$. Both numbers are in $\mathbb{Z}[1/p]$.

(1) If $\nu(A) + 0 < \nu(B) + r$, Theorem 11.41.6, part 1, gives $s' = z_0 + b''$ with $\nu(b'') > 0$, and $N'$ is well split by $(\theta', z_b)$ with $(0/p, r) = (0, r)$. Put $\kappa = 0$. If $\nu(A) + 0 = \nu(B) + r$, the step has a tie, and $z_b^{-1}$ is a corrector by Definition 11.43.2. Theorem 11.41.6, part 3, with $q = z_b^{-1}$ gives $s' = z_0 + \kappa z_b^{-1} + b''$ with $\kappa \in k^\times$ and $\nu(b'') > 0$, and $N'$ is well split by $(\theta', z_b)$ with $(0, r)$. In both cases the second element $z_b$ and the number $r$ do not change, so $\nu(z_b) = r/2$, and $N'$ is balanced.

(2) Theorem 11.41.6, part 2, gives $s' = z_b + b''$ with $\nu(b'') > r$, and $N'$ is well split by $(\theta', z_0)$ with $(r/p, 0)$. By Lemma 11.43.1, part 1, $N'$ is well split by $(z_0, \theta')$ with $(0, r/p)$, and $r/p \in \mathbb{Z}[1/p]$ with $r/p \ge 0$. Since $r \ge 0$, we have $\nu(z_b) = r/2 \le r < \nu(b'')$. So $\nu(s') = r/2$, and $\nu(\theta') = \nu(s')/p = (r/p)/2$. So $N'$ is balanced.

(3) Let $M$ be $N$ or $N'$, balanced by $(y_0, y_b)$ with $(0, r_M)$ and the dual derivations $\delta_0$ and $\delta_b$. Then $\Gamma_M = \mathbb{Z}[1/p]$ and $r_M \in \mathbb{Z}[1/p]$. For $g \in M \setminus M^p$ the formula of Definition 11.41.3 gives $d_M(g) = \min(\nu(\delta_0g), \nu(\delta_bg) + r_M) \in \mathbb{Z}[1/p]$, because the derivations take values in $M$, and $\delta_0g$ and $\delta_bg$ are not both $0$ by (K3). For $e \in M^\times$ the element $e^py_b$ has $\delta_0(e^py_b) = 0$ and $\delta_b(e^py_b) = e^p$, so $d_M(e^py_b) = p\nu(e) + r_M$. Since $p\Gamma_M = \mathbb{Z}[1/p]$, these numbers fill $\mathbb{Z}[1/p]$. The claim on the correctors is Definition 11.43.2 for $N'$. The last claim is in Theorem 11.41.6. $\square$

The theorem keeps the element with the number $r$ in a tie. Section 11.41 used the order $(\theta, t)$ for the type $(2/p^2, 0)$ and so tried to keep $t$, with the number $0$. In part 2 the new pair is balanced because the old one is: $\nu(z_b) = r/2$ is smaller than $\nu(b'')$, so $\theta'$ has the value $r/(2p)$. If the old pair were not balanced, $\nu(z_b)$ could be any number at most $r$, and the new pair would again not be balanced.

### All base steps

**Corollary 11.43.4 (all base steps from $\mathbb{F}_c$).** Let $c$ satisfy (G). Let $n \ge 0$, let $N_0 = \mathbb{F}_c$, and let $N_{i+1} = N_i(s_i^{1/p})$ with $s_i \in N_i \setminus N_i^p$ for $0 \le i < n$.

1. Each $N_i$ is balanced by a pair $(z_0^{(i)}, z_b^{(i)})$ with $(0, 2/p^{j_i})$, where $j_i$ is the number of the steps among the first $i$ steps that are of the second kind in Theorem 11.43.3. So each $N_i$ is well split, and $\nu(z_b^{(i)}) = 1/p^{j_i}$.
2. $D(N_i) = \mathbb{Z}[1/p]$ for each $i$.
3. For each $i$ and each $s \in N_i \setminus N_i^p$, the field $N_i(s^{1/p})$ is well split, also if the step has a tie. So Problem 11.41.14, part 1, has a positive answer, given the claims of Sections 6.10 and 6.19.
4. Each field $E$ with $\mathbb{F}_c \subseteq E \subseteq H$ that is a finite purely inseparable extension of $\mathbb{F}_c$ is such a field $N_n$. So $E$ is balanced, and $D(E) = \mathbb{Z}[1/p]$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Corollary 11.41.7, part 1, and Theorem 11.43.3 with their status, and through them the claims of Sections 6.10 and 6.19. It needs (G) for $c$ only.

*Proof.* (1) For $i = 0$ this is the remark after Definition 11.43.2, with $j_0 = 0$. If $N_i$ is balanced by a pair with $(0, 2/p^{j_i})$, Theorem 11.43.3 for the step by $s_i$ gives a balanced pair of $N_{i+1}$ with $(0, 2/p^{j_i})$ in its part 1 and with $(0, 2/p^{j_i + 1})$ in its part 2. The value of $z_b^{(i)}$ is half the number.

(2) and (3). Theorem 11.43.3, parts 1 to 3, for $N_i$ and $s$.

(4) We make a chain $\mathbb{F}_c = E_0 \subsetneq E_1 \subsetneq \cdots$ of fields in $E$, where each $E_{i+1}$ comes from $E_i$ by a base step. Put $E_0 = \mathbb{F}_c$. Let $E_i \subsetneq E$ be constructed, and choose $\beta \in E \setminus E_i$. Since $E/\mathbb{F}_c$ is purely inseparable, some power $\beta^{p^e}$ lies in $\mathbb{F}_c \subseteq E_i$. Let $e \ge 1$ be the least number with $\beta^{p^e} \in E_i$, and put $\alpha = \beta^{p^{e-1}}$. Then $\alpha \in E \setminus E_i$ and $s = \alpha^p \in E_i$. If $s = \gamma^p$ with $\gamma \in E_i$, then $\alpha = \gamma$, because the Frobenius map of $H$ is injective. So $s \in E_i \setminus E_i^p$, and $E_{i+1} = E_i(\alpha) = E_i(s^{1/p})$ is a base step, with the root $\alpha$ in $E \subseteq H$. The minimal polynomial of $\alpha$ over $E_i$ divides $X^p - s = (X - \alpha)^p$, so it is $(X - \alpha)^d$ with $1 \le d \le p$. If $d < p$, its coefficient of $X^{d-1}$ is $-d\alpha$ with $d \ne 0$ in $k$, so $\alpha \in E_i$, which is false. So $d = p$ and $[E_{i+1} : E_i] = p$. The degrees $[E_i : \mathbb{F}_c] = p^i$ divide $[E : \mathbb{F}_c]$, so the chain stops at $E$ after a finite number $n$ of steps, and $E = E_n$ is a field $N_n$ with $s_i$ as above. The other claims are parts 1 and 2. $\square$

The argument is the usual one for finite purely inseparable extensions. It does not need a simple extension of $\mathbb{F}_c$, and $E$ need not be simple over $\mathbb{F}_c$, for example $E = \mathbb{F}_c(t^{1/p}, x^{1/p})$, which has the degree $p^2$ and no element of degree $p^2$ over $\mathbb{F}_c$, because each element of $E$ has its $p$-th power in $\mathbb{F}_c$. The point is that the element $s_i$ of each base step lies in the previous field $E_i$, and not in $\mathbb{F}_c$. This is the definition of a base step in the setting and in Problem 11.41.14, part 1.

For example, $\mathbb{F}_c(x^{1/p^n})$ is balanced by $(t, x^{1/p^n})$ with $(0, 2/p^n)$, and $\mathbb{F}_c(t^{1/p^n})$ is balanced by $(t^{1/p^n}, x)$ with $(0, 2)$ (Exercise 1). The balanced pair of $N_i$ depends on the chain of steps, and the field $N_i$ can have other split pairs that are not balanced. The corollary also covers the chains of Corollary 11.41.8, parts 1 and 2, and the fields of Corollary 11.41.7, part 4.

**Corollary 11.43.5 (the smallest case of Problem 11.41.14).** Let $c$ satisfy (G).

1. Let $N$ be well split by $(\theta, t)$ with $(2/p^2, 0)$, and assume $\nu(\theta) = 1/p^2$. Then $N$ is balanced by $(t, \theta)$ with $(0, 2/p^2)$, and $\theta^{-1}$ is a corrector for the order $(t, \theta)$. Let $s \in N \setminus N^p$ have a tie, $\nu(\partial_\theta s) + 2/p^2 = \nu(\partial_ts)$. Then there are $g$, $h$ and $\kappa \in k^\times$ with $s' = g^ps - h^p = t + \kappa\theta^{-1} + b''$ and $\nu(b'') > 0$, and $N(s^{1/p})$ is balanced by $(s'^{1/p}, \theta)$ with $(0, 2/p^2)$.
2. The assumption of part 1 holds for $N = \mathbb{F}_c(x^{1/p^2})$ with $\theta = x^{1/p^2}$.
3. Let $N$ be a field of Corollary 11.43.4. Then $N(s^{1/p})$ is well split for each $s \in N \setminus N^p$, also if $s$ has a tie for some split pair of $N$.

So Problem 11.41.14, part 2, has a positive answer for $\mathbb{F}_c(x^{1/p^2})$ and for each field that base steps reach from $\mathbb{F}_c$, given the claims of Sections 6.10 and 6.19.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.43.1, Theorem 11.43.3, Corollary 11.43.4 and Corollary 11.41.8, part 2, with their status.

*Proof.* (1) By Lemma 11.43.1, part 1, $N$ is well split by $(t, \theta)$ with $(0, 2/p^2)$, and $\nu(\theta) = 1/p^2$ is half the number $2/p^2$. Definition 11.43.2 gives the corrector. With $z_0 = t$ and $z_b = \theta$ we have $A = \partial_ts$ and $B = \partial_\theta s$, and the tie is $\nu(A) = \nu(B) + 2/p^2$. Theorem 11.43.3, part 1, gives the rest.

(2) By Corollary 11.41.8, part 2, with $n = 2$, $\mathbb{F}_c(x^{1/p^2})$ is well split by $(x^{1/p^2}, t)$ with $(2/p^2, 0)$, and $\nu(x^{1/p^2}) = 1/p^2$.

(3) The field $N(s^{1/p})$ does not depend on a pair. Corollary 11.43.4, part 3, gives a split for it. $\square$

### Target T7

**Corollary 11.43.6 (Target T7 at each field reached from the field of Corollary 6.10.17).** Let $m \ge 2$, and let $F = k(x_1, \dots, x_m, t)$ and $\mathbb{F}_1$ be as in Corollary 11.36.7. Call a field *reached* from $F$ as in Corollary 11.41.11: it is obtained from $F$ by a finite sequence of steps $L \mapsto L(a^{1/p})$, each of the kind of Proposition 11.27.7, part 1, 2 or 3, for the data of the field at that moment.

1. Each field reached from $F$ is in $\mathcal{W}$, with a base that is isomorphic to a field $N_n$ of Corollary 11.43.4. There is no bound on the number of steps.
2. At each field reached from $F$, Target T7 and Target T7$^{\mathrm{M}}$ hold for each step: for each $b$ in the field and not in its $p$-th powers, HR, M and a good ring hold for the field with $b^{1/p}$, and the valuation has local uniformization on it.

This statement is not in Lean. Target T7 is the Prop `Singularity.LocalUniformizationPthRootStep`, its form for M is `Singularity.PropertyMPthRootStep`, and case D of Target T7 is `Singularity.LocalUniformizationPthRootStepDefect p n`. Lean proves the form for M (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`), and the other two are stated and open.

Status: result of this project, not in a journal. No outside referee has read this proof. It is conditional on the claims that Theorem 11.27.3 uses: (UP$_1$), Theorem 6.11.8, part 1, Theorem 6.16.10, Proposition 3.50.7 and, for the wild pairs, Theorem 3.47.2 in case (a). It also uses Lemma 11.27.2, Proposition 11.27.7, Corollary 11.36.7 and Corollary 11.43.4 with their dependences: Corollary 6.10.17, Remark 6.16.5 and Corollary 6.19.21 for Lemma 11.27.2, the proof of Proposition 6.16.6, part 1, and (UP$_1$) for Proposition 11.27.7, part 3, and the claims of Sections 6.10 and 6.19 for Corollary 11.43.4. For $m = 2$ the conclusion is known from Theorem 3.48.7, a result of this project that rests on [CP19] and [CJS20] (Remark 7.1.4, part 1). For each $m$, Theorem 7.14.1, part 1, a result of this project that no outside expert has read, gives the conclusion by another route, and this corollary does not use it. So the corollary is about the reach of the method of Section 11.27.

*Proof.* (1) We use induction on the number of steps. By Lemma 11.27.2, $F$ is in $\mathcal{W}$ with the base $\mathbb{F}_1$, which is isomorphic as a valued field to $\mathbb{F}_c = N_0$ by $x_1 \mapsto x$, as in Corollary 11.36.7. Let $L$ be reached from $F$ and in $\mathcal{W}$ with a base $\mathbb{F}_0$ that is isomorphic as a valued field to a field $N$ of Corollary 11.43.4. Then $\Gamma_0 = \Gamma_N = \mathbb{Z}[1/p]$. A step of Proposition 11.27.7, part 1 or 2, gives a field in $\mathcal{W}$ with the same base. A step of part 3 gives the field $L_0 = \mathbb{F}_0(s_0^{1/p})$ with $s_0 \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$. Let $s \in N \setminus N^p$ be the image of $s_0$. The isomorphism of $\mathbb{F}_0$ with $N$ extends to an isomorphism of $L_0$ with $N(s^{1/p})$, because the $p$-th root of an element is unique, and it keeps the values, because the valuation of a complete field of rank one extends in a unique way to a finite extension. The field $N(s^{1/p})$ is again a field of Corollary 11.43.4, with one more step. So $D(L_0) = D(N(s^{1/p})) = \mathbb{Z}[1/p] \subseteq \mathbb{Q} = \Gamma_0 \otimes \mathbb{Q}$ by Corollary 11.43.4, part 2. Proposition 11.27.7, part 3, gives that the new field is in $\mathcal{W}$ with the base $L_0$.

(2) Theorem 11.27.3, part 4, for each field in $\mathcal{W}$. $\square$

So the class $\mathcal{W}$ is closed under all the steps of Proposition 11.27.7, given the claims, and the restriction to three base steps in Corollary 11.41.11 is gone. The steps that are not of the kinds of Proposition 11.27.7, for example the step of Example 11.27.6, stay outside.

### When no balanced pair is known

**Proposition 11.43.7 (a balancing factor).** Let $N$ be well split by $(z_0, z_b)$ with $(0, r)$, with $r \in \mathbb{Z}[1/p]$.

1. $\nu(z_b) \le r$.
2. Let $y \in N^p$, $y \ne 0$, with $\nu(y) = r - 2\nu(z_b)$ and $\varepsilon(y) \ge r - \nu(z_b)$. Then $N$ is balanced by $(z_0, yz_b)$ with $(0, 2r - 2\nu(z_b))$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is elementary, given Definition 11.41.3 and Lemma 11.41.5 with their status.

*Proof.* (1) In a well split field $\pi(z_b) = r$ (the remark after Lemma 11.41.5), and $\pi(z_b) \ge \nu(z_b)$ by Lemma 11.41.5, part 1.

(2) Since $y \in N^p$, we have $N = N^p(z_0, z_b) = N^p(z_0, yz_b)$, so $(z_0, yz_b)$ is a $p$-basis. The derivations dual to it are $\partial_0$ and $y^{-1}\partial_b$: they are $0$ on $N^p$, $\partial_0(yz_b) = 0$, and $y^{-1}\partial_b(yz_b) = 1$. Put $r' = r + \nu(y) = 2r - 2\nu(z_b)$. Then $\nu(y^{-1}\partial_bg) + r' = \nu(\partial_bg) + r$ for each $g$, so $N$ is split by $(z_0, yz_b)$ with $(0, r')$. By part 1, $r' \ge 0$, and $r' \in \mathbb{Z}[1/p]$ because $\nu(z_b) \in \Gamma_N = \mathbb{Z}[1/p]$. We have $\varepsilon(z_b) = r - \nu(z_b)$. Lemma 11.41.5, part 2, gives
$$\pi(yz_b) \ge \nu(y) + \nu(z_b) + \min(\varepsilon(y), \varepsilon(z_b)) \ge \nu(y) + \nu(z_b) + r - \nu(z_b) = r'.$$
So $N$ is well split by $(z_0, yz_b)$ with $(0, r')$. Finally $\nu(yz_b) = r - \nu(z_b) = r'/2$. $\square$

For a balanced pair, $y = 1$ satisfies part 2. The hard part is the bound on the excess $\varepsilon(y)$, as in Problem 11.41.14: the elements of $N^p$ with a given value can come from cancellations, and Lemma 11.41.5, part 2, does not bound the excess of a sum.

### Examples

**Example 11.43.8 (a tie over $\mathbb{F}_c(x^{1/p^2})$).** Let $\theta = x^{1/p^2}$ and $N = \mathbb{F}_c(\theta)$, balanced by $(t, \theta)$ with $(0, 2/p^2)$. The field $k(\theta, t)$ is dense in $N$, $\theta$ and $t$ are algebraically independent over $k$, and the dual derivations are $0$ on $k$. So on $k(\theta, t)$ they are the partial derivatives $\partial/\partial t$ and $\partial/\partial\theta$. Let $\lambda \in k^\times$ and
$$s = t + \lambda x^{-1/p^2} = t + \lambda\theta^{-1}.$$
Then $A = \partial_ts = 1$ and $B = \partial_\theta s = -\lambda\theta^{-2}$, with $\nu(A) + 0 = 0 = \nu(B) + 2/p^2$. So the step has a tie. In Theorem 11.43.3, part 1, we can take $g = 1$, and $B/\partial_\theta(\theta^{-1}) = \lambda$, so $\kappa = \lambda$, and $s - t - \lambda\theta^{-1} = 0$ gives $h = 0$ and $b'' = 0$. So $s' = s$ and
$$\theta' = s^{1/p} = t^{1/p} + \lambda^{1/p}x^{-1/p^3}.$$
The field $N(\theta')$ is balanced by $(\theta', x^{1/p^2})$ with $(0, 2/p^2)$. In particular $d_{N(\theta')}(\theta') = 0$ and $D(N(\theta')) = \mathbb{Z}[1/p]$. In the order $(\theta, t)$ of Section 11.41, this step needs a corrector $q$ with $\partial_\theta q = 0$ and $\nu(\partial_tq) = 2/p^2$, and no such element was known.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.43.3 and Corollary 11.43.5 with their status. The identity for $\theta'$ was checked by a computer on truncated Hahn series (see the Status of this section).

**Example 11.43.9 (the tie of Problem 11.41.14).** Let $N$ and $\theta$ be as in Example 11.43.8, and let $h_0 \in N^p$ with $\nu(h_0) = 2/p^2$. Let $s = \theta + th_0$. Then $\partial_ts = h_0$ and $\partial_\theta s = 1$, because $h_0 \in N^p$. So $\nu(\partial_ts) + 0 = 2/p^2 = \nu(\partial_\theta s) + 2/p^2$, and the step has a tie. Put $g = h_0^{-1/p} \in N$. Then $g^pA = 1$ and $g^ps = \theta/h_0 + t$. The ratio $g^pB/\partial_\theta(\theta^{-1}) = -\theta^2/h_0$ has the value $0$, so $\kappa$ is the residue of $-\theta^2/h_0$. Put
$$\sigma = g^ps - t - \kappa\theta^{-1} = \frac{\theta}{h_0} - \frac{\kappa}{\theta}.$$
Then $\partial_t\sigma = 0$ and $\partial_\theta\sigma = \theta^{-2}(\theta^2/h_0 + \kappa)$, with a value larger than $-2/p^2$. So $d_N(\sigma) > 0$, there is $h \in N$ with $\nu(\sigma - h^p) > 0$, and $s' = t + \kappa\theta^{-1} + b''$ with $\nu(b'') > 0$. By Corollary 11.43.5, $N(s^{1/p})$ is balanced by $(s'^{1/p}, \theta)$ with $(0, 2/p^2)$. The corrector $\theta^{-1}$ needs no bound on the excess of $h_0$. The candidate $q = th_0$ of Problem 11.41.14 needed such a bound.

For an explicit $h_0$ let $p = 2$ and assume $c_2 \ne 0$. Such sequences with (G) exist over each $k$, because the proof of Lemma 6.10.10, part 3, chooses the entries $c_{2n-2}$ freely. Then $t^2x = c_1^2 + c_2^2x^{1/2} + c_3^2x^{3/4} + \cdots$, so $h_0 = t^2x - c_1^2$ lies in $N^2 = \mathbb{F}_c^2(x^{1/2})$ and has the value $1/2 = 2/p^2$. Here $\theta^2/h_0 = x^{1/2}/h_0$ has the residue $1/c_2^2$, and $\kappa = -1/c_2^2 = 1/c_2^2$ in characteristic $2$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.43.3 and Corollary 11.43.5 with their status. For $p = 2$ a computer found a sequence $c$ with $D_n(c) \ne 0$ for $n \le 11$ and $c_1 = c_2 = c_4 = 1$, $c_3 = 0$, and checked $\nu(h_0) = 1/2$, the residue and $\nu(\theta^2/h_0 + \kappa) = 3/8 > 0$ on truncated Hahn series.

**Example 11.43.10 (the types of Example 11.41.13 are balanced).** Let $\tau = t^{1/p}$ and $L_0 = \mathbb{F}_c(\tau)$.

1. $L_0$ is balanced by $(\tau, x)$ with $(0, 2)$. A step of the second kind gives $L_0(x^{1/p})$, balanced by $(\tau, x^{1/p})$ with $(0, 2/p)$, with the corrector $x^{-1/p}$. Over this field the step by $s = \tau + x^{-1/p}$ has $\partial_\tau s = 1$ and $\partial s = -x^{-2/p}$ for the derivation dual to $x^{1/p}$, so it has a tie. The new field is balanced by $(t^{1/p^2} + x^{-1/p^2}, x^{1/p})$ with $(0, 2/p)$.
2. Let $L$ be a field of Case 1, well split by $(u_1, x)$ with $(0, 2)$. It is balanced. A step of the second kind gives $s' = x + b''$ with $\nu(b'') > 2$, and the new field is balanced by $(u_1, \theta)$ with $(0, 2/p)$, because $\nu(\theta) = 1/p$. This holds also for $c' = 0$, where Example 11.41.13 knew no corrector for the order $(\theta, u_1)$.
3. Let $L$ be a field of Case 2, well split by $(u_1, t)$ with $(2/p, 0)$, so $\nu(u_1) = 1/p$. Then $L$ is balanced by $(t, u_1)$ with $(0, 2/p)$. A step with $\partial_ts$ dominant or with a tie gives a field balanced by $(\theta', u_1)$ with $(0, 2/p)$. A step with $\partial_{u_1}s$ dominant gives $s' = u_1 + b''$ with $\nu(b'') > 2/p$, and a field balanced by $(t, \theta')$ with $(0, 2/p^2)$, with $\nu(\theta') = 1/p^2$. This is the type $(2/p^2, 0)$ by $(\theta, t)$ of Example 11.41.13.

In part 3 the step with a tie has two normal forms. The form of Section 11.41, with the corrector $t^{-1}$ of the order $(u_1, t)$, gives $s' = u_1 + \kappa t^{-1} + b''$ and the type $(2/p^2, 0)$ by $(s'^{1/p}, t)$. The terms $u_1$ and $\kappa t^{-1}$ both have the value $1/p$, so $s'$ can have a larger value, and this pair need not be balanced. The form of Theorem 11.43.3 gives a balanced pair of the same field.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.43.3, Corollary 11.41.7 and Corollary 11.41.8 with their status.

### The open question

**Problem 11.43.11 (well split fields with no known balanced pair).** Let $c$ satisfy (G), and let $N$ be well split by $(z_0, z_b)$ with $(0, r)$, where $r \in \mathbb{Z}[1/p]$ and $r \ge 0$.

1. Does $N$ have a balanced pair, for example through a balancing factor as in Proposition 11.43.7?
2. If not, is $N(s^{1/p})$ split for each $s \in N \setminus N^p$ with a tie?
3. Is each well split field a finite purely inseparable extension of $\mathbb{F}_c$? If not, give a well split field that is not one.

This statement is not in Lean.

Status: open in this handbook. Corollary 11.43.4 answers parts 1 and 2 for each finite purely inseparable extension of $\mathbb{F}_c$ in $H$, given the claims of Sections 6.10 and 6.19.

Part 2 is the abstract form of Problem 11.41.14, part 2: there the type is $(2/p^2, 0)$ by $(\theta, t)$, and only the value $\nu(\theta)$ is missing. A positive answer to part 3 makes parts 1 and 2 follow from Corollary 11.43.4. A field such as the completion of a finite separable extension of a balanced field, with the residue field $k$ and the value group $\mathbb{Z}[1/p]$, is a candidate for a negative answer to part 3. We did not study it. The steps of Proposition 11.27.7 do not need such fields, so this problem does not block Corollary 11.43.6.

### Exercises

1. Show that $\mathbb{F}_c(x^{1/p^n})$ is balanced by $(t, x^{1/p^n})$ with $(0, 2/p^n)$, and that $\mathbb{F}_c(t^{1/p^n})$ is balanced by $(t^{1/p^n}, x)$ with $(0, 2)$, for each $n \ge 0$. Say which part of Theorem 11.43.3 gives each step.
2. Show that $t^{-1}$ is not a corrector of $\mathbb{F}_c$ for the order $(x, t)$ with the numbers $(2, 0)$. Explain why Theorem 11.43.3 does not need it.
3. Let $N$ be balanced by $(z_0, z_b)$ with $(0, r)$. Show that $\nu(z_b) \le r$ holds for each well split pair, and say where the proof of Theorem 11.43.3, part 2, uses $r \ge 0$. Give the value of $\nu(\theta')$ in part 2 if $\nu(z_b)$ is any number $v \le r$ and $\nu(b'') > r$.
4. Let $\theta = x^{1/p^2}$, $N = \mathbb{F}_c(\theta)$, $\lambda \in k^\times$ and $s = \theta + \lambda t\theta^2$. Show that the step by $s$ is of the second kind in Theorem 11.43.3 if $p$ is odd, and give the new balanced pair and its numbers. Show that it has a tie if $p = 2$, and show that $N(s^{1/2})$ is balanced by $(t^{1/2} + \lambda^{-1/2}x^{-1/8}, \theta)$ with $(0, 1/2)$.
5. Let $p = 2$, assume $c_2 \ne 0$, and let $\theta = x^{1/4}$ and $h_0 = t^2x - c_1^2$. Show that $h_0 \in \mathbb{F}_c(\theta)^2$, that $\nu(h_0) = 1/2$, and that the residue of $\theta^2/h_0$ is $1/c_2^2$.
6. Let $N$ be balanced by $(z_0, z_b)$ with $(0, r)$ and let $e \in N^\times$. Show that $d_N(e^pz_b) = r + p\nu(e)$. Show that $(z_0, e^pz_b)$ is a balanced pair of $N$ with $(0, r + p\nu(e))$ if and only if $\nu(e) = 0$ and $\pi(e^pz_b) \ge r$.

### What this section does not prove

- It does not prove that each well split field has a balanced pair, or that a step with a tie over each well split field gives a split field. This is Problem 11.43.11. It proves both for the finite purely inseparable extensions of $\mathbb{F}_c$ in $H$.
- It does not give an explicit approximant for the element $h$ of the normal form. As in Theorem 11.41.6, $h$ comes from a supremum.
- It does not prove that $\mathcal{W}$ is closed under all steps. Steps that are not of the kinds of Proposition 11.27.7 stay outside, for example the step of Example 11.27.6.
- It does not prove (UP$_3$), T3($3$), Problem 11.9.5 or Problem 11.9.9 in general, and it gives nothing new for $m = 2$, where Theorem 3.48.7, through [CP19] and [CJS20], gives M and local uniformization.
- It is not a result without hypotheses. It depends on claims with written proofs that no outside referee has read: Lemma 6.10.11, Theorem 6.10.15, the results of Section 6.19 that Section 11.41 uses, Sections 11.36 and 11.41, and for Corollary 11.43.6 the claims of Theorem 11.27.3, among them (UP$_1$) and Theorem 3.47.2 in case (a).

### Status

- Lemma 11.43.1, Theorem 11.43.3, Corollaries 11.43.4, 11.43.5 and 11.43.6, Proposition 11.43.7 and Examples 11.43.8, 11.43.9 and 11.43.10 are results of this project, proved here from earlier claims of this handbook. Result of this project, not in a journal. No outside referee has read this proof.
- Corollary 11.43.4 answers Problem 11.41.14, part 1, positively, given the claims of Sections 6.10 and 6.19. Corollary 11.43.5 answers Problem 11.41.14, part 2, for $\mathbb{F}_c(x^{1/p^2})$ and for each field that base steps reach from $\mathbb{F}_c$. The abstract form of part 2 is Problem 11.43.11, which is open in this handbook.
- Corollary 11.43.6 gives Target T7 and Target T7$^{\mathrm{M}}$ at each field reached from the field of Corollary 6.10.17 by the steps of Proposition 11.27.7, given the claims that Theorem 11.27.3 uses. For $m = 2$ the conclusion is known via Theorem 3.48.7, a result of this project that rests on [CP19] and [CJS20]. For each $m$, Theorem 7.14.1, part 1, a result of this project that no outside expert has read, also gives HR, M and local uniformization for these fields by another route. We know no result in the literature that gives local uniformization for these pairs with $m \ge 3$: [CP19] and [CJS20] are in dimension at most $3$, the pairs are not Abhyankar pairs, so [KK05] does not apply, and [Tem13] gives local uniformization only after a finite purely inseparable extension. So the new content is about the method.
- The corrector conditions of balanced pairs for $p \le 7$ (80 assertions), random chains of up to $12$ base steps of the three kinds over balanced fields with exact values, the $\pi$ bounds of the proof and the numbers $2/p^j$, for $p \in \{2, 3, 5, 7\}$ (10773 assertions), the bound $\pi(x^{-1/p^j}) \ge 0$ through the $p^m$-th powers of the approximants of Lemma 6.10.11 for $j \le 3$, $m \le 2$ and $p \le 5$ (201 assertions), the derivatives, the tie and the root in Example 11.43.8 on truncated Hahn series (52 assertions), the value, the residue and the bound of Example 11.43.9 for $p = 2$ (24 assertions), the numbers and the derivations of Proposition 11.43.7 (2402 assertions), and the types of Example 11.43.10 and the numbers of the exercises (99 assertions) were checked by a computer with sympy, 13631 assertions in all. The script is `balanced-pairs-and-all-base-steps_check.py`, and it uses the exact arithmetic of the scripts of Sections 11.36 and 11.41. This check is part of this project. It is not an outside referee. A referee check inside the project recomputed Examples 11.43.8 to 11.43.10, the chains of Theorem 11.43.3 and the exercises with a second script, `balanced-pairs-referee_check.py`, that does not use the scripts of Sections 11.36 and 11.41. The same check added the degree argument to the proof of Corollary 11.43.4, part 4, and the valued isomorphism to the proof of Corollary 11.43.6. It found no false claim.
- Nothing in this section is in Lean. Lemma 6.19.6, which Theorem 11.41.6 uses through Theorem 11.41.1, has the Lean forms `Singularity.norm_smul_add_smul_eq_max` and `Singularity.exists_norm_smul_add_smul_eq_of_forall_exists_lt`. Target T7 is `Singularity.LocalUniformizationPthRootStep`, its case D is `Singularity.LocalUniformizationPthRootStepDefect p n`, and Target T7$^{\mathrm{M}}$ is `Singularity.PropertyMPthRootStep`. Lean proves Target T7$^{\mathrm{M}}$ (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`), and the other two are stated and open.

### Notes and references

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Mentioned: distances of elements to subfields, in the sense used by Sections 6.15 and 6.19.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Mentioned: the pairs of Corollary 11.43.6 are not Abhyankar pairs, so the theorem does not apply to them.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), arXiv 1412.0868. Used: through Theorem 3.48.7 for (UP$_1$), and for the pairs with $m = 2$ through Remark 7.1.4, part 1.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, arXiv 0905.2191, Lecture Notes in Math. 2270. Used: with [CP19], through Theorem 3.48.7.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Mentioned: it gives local uniformization after a finite purely inseparable extension, and not for the pairs of this section as they are.
- Balanced pairs and the choice of the element that a step with a tie keeps are the devices of this section. They are a small change to the normal form of Section 11.41, and we do not claim that the idea is new.
