---
title: The measure induction
nodes: [SG0V10170H, SG0V10170J, SG0V10170Y, SG0V10170Z]
sources: [Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The measure induction

The route in this section follows the anonymous Lean proof posted by Bhatt and Kollár [Anon26].

Chapters 15 and 16 provide three steps for a state $(l, U)$ and a polynomial $\psi$. Each step either produces resolving charts directly from charts for states of smaller measure, or reduces to such states. In this section we check the bookkeeping in all three cases, including the flag $[\,|U| = 1\,]$ in the measure, and run the induction on the measure. The induction itself is short. Its content is in the results it calls: the tame step (Theorem 15.5.3), which is proved, and the two wild steps, which are Statements O and X; Both are proved in Lean over perfect fields (Sections 16.5 and 16.6). The last subsection shows that both Statements follow from local monomialization in one more dimension, and explains why this does not close the induction.

Throughout, $k$ is a perfect field of characteristic $p$ and $\Omega$ is the field of Chapter 14. For a state $(l, U)$ and a nonzero $\psi \in l[Y]$ we write
$$\pi = \mathrm{pot}(l, U, \psi), \qquad n = 2\pi + [\,|U| = 1\,], \qquad \mu = \mu(l, U, \psi) = (n, \mathrm{rds}(l, \psi)),$$
so that $n$ is the first measure entry of Definition 15.1.2. The transcendence degree of a state $(l, U)$ is $\operatorname{trdeg}_kl$.

### The three steps

Let $(l, U)$ be a state of distance $\delta > 0$ and let $(a, j)$ be a Krasner pair for it (Definition 15.4.2), with $q = p^j$. By Definition 15.4.3 the pair is in exactly one of three cases: case T if $j = 0$; case W-out if $j \ge 1$ and some $c \in l(a)$ has $|U - c| \notin |l(a)^\times|$; case W-in if $j \ge 1$ and $|U - c| \in |l(a)^\times|$ for every $c \in l(a)$. Each case has its step.

In case T, Theorem 15.5.3 gives $\mathrm{RC}(l, U, \psi)$ from $\mathrm{LM}_d(\Omega)$ and from $\mathrm{RC}$ for all states of transcendence degree $d = \operatorname{trdeg}_kl$ and smaller measure.

In case W-out the step is Statement 16.5.6 (Statement O). We recall it. Let $(l, U)$ be a state of transcendence degree $d$, $\psi \in l[Y]$ nonzero, $j \ge 1$, $q = p^j$, and let $(a, j)$ be a minimal power approximation of $U$ over $l$ at radius $\delta$. Assume that $l$ has LM, that some $c_0 \in l$ has $|U - c_0| \notin |l^\times|$, and that $\mathrm{RC}(l', U', \psi')$ holds for every state $(l', U')$ of transcendence degree $d$ and every nonzero $\psi' \in l'[Y]$ with $p\,\mathrm{pot}(l', U', \psi') \le \mathrm{pot}(l, U, \psi)$. Statement O asserts that then, for every affine model $A$ of $l$ and every finite $\Psi \subseteq l^\times$, there are a resolving chart $C$ for $(l, U, \psi; A, \Psi)$ and a monomial $\beta$ of $C$ with $|\beta| < \delta^q$ and $(U^q - a)/\beta \in R_C$. We say that Statement O holds in transcendence degree $d$ if this assertion holds for all states of transcendence degree $d$.

In case W-in the step is Statement 16.6.4 (Statement X). Let $(l, U)$ be a state of transcendence degree $d$, $\psi \in l[Y]$ nonzero, in case W-in with a Krasner pair $(a, j)$, and assume $\mathrm{LM}_d(\Omega)$. Statement X asserts that for every $h \in l[Y]$ small integral at $U$, every affine model $A$ of $l$ and every finite $\Psi \subseteq l^\times$ there are a state $(l', U')$ of transcendence degree $d$ with $|U'| < 1$ and a nonzero $\psi' \in l'[Y]$ such that

(i) $p\,\mathrm{pot}(l', U', \psi') \le \mathrm{pot}(l, U, \psi)$, and

(ii) if $\mathrm{RC}(l', U', \psi')$ holds, then there is a resolving chart for $(l, U, \psi; A, \Psi)$ that is small for $h$.

Statement 16.6.4 phrases (ii) as a transfer of charts: a resolving chart for $(l', U', \psi')$, small for a suitable small integral polynomial, gives a resolving chart for $(l, U, \psi; A, \Psi)$ that is small for $h$. The new state may depend on $h$, $A$ and $\Psi$. If $\mathrm{RC}$ holds for the new state at each choice of these data, then (ii) gives a resolving chart for every choice, and $\mathrm{RC}(l, U, \psi)$ holds by Definition 15.2.2(c); this is all that the induction uses. We say that Statement X holds in transcendence degree $d$ if the assertion holds for all states of transcendence degree $d$.

Sections 16.5 and 16.6 list the claims behind Statements O and X. Both are proved in Lean over perfect fields through proved forms of their claims. The results of this section and of Theorem 17.4.1 are stated under these two Statements, and the hypotheses of each result say so; from Theorem 17.5.1 on, Statement O is no longer a hypothesis, since it is proved in Lean.

### Bookkeeping

The wild steps lower the potential by a factor $p$, but they may change the flag. In case W-out the new state can be a unit start, with $|U''| = 1$, although $|U| < 1$. The factor $2$ in the first measure entry is there to absorb this.

**Lemma 17.3.1 (bookkeeping).** Let $(l, U)$ be a state and $\psi \in l[Y]$ nonzero, with $\pi = \mathrm{pot}(l, U, \psi)$ and first measure entry $n = 2\pi + [\,|U| = 1\,] > 0$. Let $(l'', U'')$ be a state and $\psi'' \in l''[Y]$ nonzero, with $d'' = \mathrm{pot}(l'', U'', \psi'')$ and $n'' = 2d'' + [\,|U''| = 1\,]$.

(a) If $|U| < 1$, $\pi \ge 1$ and $p\,d'' \le \pi$, then $n'' < n$.

(b) If $|U''| < 1$ and $p\,d'' \le \pi$, then $n'' < n$.

(c) If $(a, 0)$ is a Krasner pair for $(l, U)$, then $(l(a), U - a)$ is a state and $\mu(l(a), U - a, \psi(Y + a)) < \mu(l, U, \psi)$.

Node: SG0V10170H · Lean: `Singularity.Monomialization.IsKrasnerPair.measure_comp_X_add_C_lt`

Lean: the other parts are `Singularity.Monomialization.fst_measure_lt_of_absVal_lt` and `Singularity.Monomialization.fst_measure_lt_of_absVal_lt'`.

*Proof.* (a) Here $n = 2\pi$. If $d'' = 0$, then $n'' \le 1 < 2 \le 2\pi = n$. If $d'' \ge 1$, then $2d'' \le p\,d'' \le \pi$, so $\pi \ge 2$ and
$$n'' \le 2d'' + 1 \le \pi + 1 < 2\pi = n,$$
the last inequality because $\pi \ge 2$.

(b) Here $n'' = 2d''$. If $\pi \ge 1$, then $n'' = 2d'' \le p\,d'' \le \pi < 2\pi \le n$. If $\pi = 0$, then $p\,d'' \le 0$ gives $d'' = 0$ and $n'' = 0$, while $n > 0$ forces $|U| = 1$ and $n = 1$. In both cases $n'' < n$.

(c) Let $\delta$ be the distance of $(l, U)$. By Definition 15.4.2 with $q = 1$, $|U - a| < \delta \le 1$, so $(l(a), U - a)$ is a state by Proposition 15.1.5(c). Its first measure entry is
$$n_1 = 2\,\mathrm{pot}(l(a), U - a, \psi(Y + a)) = 2\,\mathrm{pot}(l(a), U, \psi) \le 2\pi \le n,$$
by Proposition 15.1.5(e) and (d), since $|U - a| < 1$. If $n_1 < n$ we are done. If $n_1 = n$, then $n$ is even, so $|U| < 1$ and $n = 2\pi$; hence $\mathrm{pot}(l(a), U, \psi) = \pi$, and $\pi \ge 1$ because $n > 0$. Now $a$ is algebraic over $l$ with $|U - a| < \delta$, and by the last condition of Definition 15.4.2, $a \in l^h(\tau')$ for every $\tau'$ algebraic over $l$ with $|U - \tau'| < \delta$. Lemma 15.4.4(b) applies, since $\mathrm{pot}(l(a), U, \psi) > 0$, and gives $\mathrm{rds}(l(a), \psi(Y + a)) < \mathrm{rds}(l, \psi)$. So the first entries agree and the second entry drops. In both cases the measure drops in the lexicographic order. $\square$

Part (c) is the bookkeeping inside the proof of Theorem 15.5.3; we record it here so that all three cases sit in one place. The parity of the first entry is what makes (c) work: equality of first entries can only happen for states with $|U| < 1$, and for those the potential did not drop, so Lemma 15.4.4(b) applies. In (a) the new state may be a unit start, and this is why the potential is doubled. With $\pi + [\,|U| = 1\,]$ as first entry, a step in case W-out from $|U| < 1$ and $\pi = p = 2$ to a unit start with $d'' = 1$ satisfies $p\,d'' \le \pi$, but both first entries are $2$, and the measure would not drop. The factor $2$ rules this out without deciding whether such a step can occur, and Exercise 17.8.10 checks (a) for $p = 2$ and $\pi = 1$.

### The induction

**Theorem 17.3.2 (the measure induction).** Fix $d \ge 1$. Assume $\mathrm{LM}_d(\Omega)$, and assume Statements O and X in transcendence degree $d$. Then $\mathrm{RC}(l, U, \psi)$ holds for every state $(l, U)$ of transcendence degree $d$ and every nonzero $\psi \in l[Y]$.

Node: SG0V10170J · Lean: `Singularity.Monomialization.resolvingChartsExist_of_statements`

Lean: in one big field $\Omega$, with Statement O as a hypothesis, `Singularity.Monomialization.StatementOIn`. Lean proves that hypothesis for $k$ of characteristic $p$ and $\Omega$ algebraically closed, as `Singularity.Monomialization.statementOIn_of_isAlgClosed`, but the formal statement of the theorem still takes it, so Statement O stays among the hypotheses of the theorem. The formal statement also takes Statement X as a hypothesis, `Singularity.Monomialization.StatementXIn`. For $k$ perfect of characteristic $p$ Lean proves Statement X as `Singularity.Monomialization.statementX_of_perfect`, which gives it in every big field, but the formal statement still takes it, so Statement X stays among the hypotheses of the theorem.

*Proof.* Suppose the theorem fails. By Lemma 15.1.4 there is a counterexample $(l, U, \psi)$ whose measure $\mu = (n, m)$ is least among all counterexamples. Then $\mathrm{RC}(l', U', \psi')$ holds for every state $(l', U')$ of transcendence degree $d$ and every nonzero $\psi' \in l'[Y]$ with $\mu(l', U', \psi') < \mu$. We derive a contradiction by proving $\mathrm{RC}(l, U, \psi)$. Let $\delta$ be the distance of $(l, U)$ and $\pi = \mathrm{pot}(l, U, \psi)$. Every field $l(a)$ with $a$ algebraic over $l$ has transcendence degree $d$ (Proposition 15.1.5(a)), hence has LM by $\mathrm{LM}_d(\Omega)$; in particular $l$ has LM.

*Step 1: first entry $0$.* If $n = 0$, then $|U| < 1$ and $\pi = 0$. Theorem 15.2.3 gives, for every affine model $A$ of $l$ and every finite $\Psi \subseteq l^\times$, a resolving chart for $(l, U, \psi; A, \Psi)$. Since $|U| < 1$, Lemma 15.5.1 applies without any condition on $U^q - a$ (take $(a, j) = (0, 0)$ and $\rho = 1$), and gives for every small integral $h$ a resolving chart that is small for $h$. So $\mathrm{RC}(l, U, \psi)$ holds. This includes the states with $\delta = 0$, such as the arc valuations, whose disc is the point $\{U\}$.

*Step 2: a Krasner pair.* Let $n > 0$. Then $\delta > 0$. Indeed, if $\delta = 0$, then $B_l(U) = \{U\}$ by Lemma 15.1.3(d), and $\psi(U) \ne 0$ since $U$ is transcendental over $l$, so $\pi = 0$; then $n > 0$ forces $|U| = 1$, and Lemma 15.1.3(a) gives $\delta = 1$, a contradiction. Next we find $\tau$ algebraic over $l$ with $|U - \tau| \le \delta$. If $\pi \ge 1$, let $\tau$ be a zero of $\psi$ in $B_l(U)$; since $B_l(U) \subseteq D(U, \delta)$ by Lemma 15.1.3(d), $|U - \tau| \le \delta$. If $\pi = 0$, then $|U| = 1 = \delta$ by Lemma 15.1.3(a), and $\tau = 0$ will do. Lemma 15.4.4(a) gives $\tau'$ algebraic over $l$ with $|U - \tau'| < \delta$, and Theorem 15.4.5 gives a Krasner pair $(a, j)$ for $(l, U)$. Put $q = p^j$. We treat the three cases of Definition 15.4.3.

*Step 3: case T.* If $j = 0$, the hypotheses of Theorem 15.5.3 hold: $(l, U)$ is a state of transcendence degree $d$ with first measure entry $n > 0$, $(a, 0)$ is a Krasner pair, $\mathrm{LM}_d(\Omega)$ holds, and $\mathrm{RC}$ holds for all states of transcendence degree $d$ of smaller measure. The theorem gives $\mathrm{RC}(l, U, \psi)$. The measure drop that its proof uses is Lemma 17.3.1(c).

*Step 4: case W-out.* Let $j \ge 1$, and let $c_0 \in l(a)$ have $|U - c_0| \notin |l(a)^\times|$. By Proposition 15.4.6(c), $|U| < 1$, so $n = 2\pi$ and $\pi \ge 1$.

First, $\mathrm{dist}(U, l(a)) = \delta$. Since $l \subseteq l(a)$, the distance is at most $\delta$. The minimality in Definition 15.4.2, applied with $i = 0 < j$, says that no $c \in l(a)$ has $|U - c| < \delta$. So the distance is $\delta$.

Next, $(l(a), U)$ is a state by Proposition 15.1.5(b), since $|U| < 1$. It has transcendence degree $d$ and distance $\delta$, and $l(a)$ has LM. By Definition 15.4.2, $(a, j)$ is a minimal power approximation of $U$ over $l(a)$ at radius $\delta$, and $c_0 \in l(a)$ has $|U - c_0| \notin |l(a)^\times|$. It remains to check the hypothesis on charts in Statement O for the state $(l(a), U)$. Let $(l'', U'')$ be a state of transcendence degree $d$ and $\psi''$ nonzero with $p\,\mathrm{pot}(l'', U'', \psi'') \le \mathrm{pot}(l(a), U, \psi)$. By Proposition 15.1.5(d), $\mathrm{pot}(l(a), U, \psi) \le \pi$. Lemma 17.3.1(a) applies and shows that the first measure entry of $(l'', U'', \psi'')$ is less than $n$. So $\mu(l'', U'', \psi'') < \mu$, and $\mathrm{RC}(l'', U'', \psi'')$ holds by the choice of $\mu$.

Statement O in transcendence degree $d$, applied to $(l(a), U)$, $\psi$ and $(a, j)$, now gives for every affine model $A'$ of $l(a)$ and every finite $\Psi' \subseteq l(a)^\times$ a resolving chart $C$ for $(l(a), U, \psi; A', \Psi')$ and a monomial $\beta$ of $C$ with $|\beta| < \delta^q$ and $(U^q - a)/\beta \in R_C$. Since $|U| < 1$, $\delta \le 1$ and $(a, j)$ is a minimal power approximation of $U$ over $l(a)$ at radius $\delta$, Lemma 15.5.1 with $\rho = \delta$ upgrades this: for every $h \in l(a)[Y]$ small integral at $U$ and all $A'$, $\Psi'$ there is such a chart that is small for $h$.

Finally we descend to $l$ by Lemma 15.5.2 with $\rho = \delta^q$. Its hypotheses hold: $(l, U)$ is a state and $l$ has LM; by Definition 15.4.2, $a$ is separable over $l$, its minimal polynomial $f$ over $l$ is also its minimal polynomial over $l^h$, and $a$ is an isolated simple root of $f$ at radius $\delta^q$; $\rho = \delta^q \le 1$; $|U^q - a| < \delta^q$; and the charts of the previous paragraph have $U^q - a = \beta r$ with $\beta$ a monomial, $|\beta| < \delta^q$ and $r \in R_C$. Lemma 15.5.2 gives $\mathrm{RC}(l, U, \psi)$.

*Step 5: case W-in.* Let $j \ge 1$ with $|U - c| \in |l(a)^\times|$ for every $c \in l(a)$. Let $h \in l[Y]$ be small integral at $U$, $A$ an affine model of $l$ and $\Psi \subseteq l^\times$ finite. Statement X in transcendence degree $d$, applied to $(l, U)$, $\psi$, $(a, j)$ and these data, with $\mathrm{LM}_d(\Omega)$, gives a state $(l', U')$ of transcendence degree $d$ with $|U'| < 1$, a nonzero $\psi' \in l'[Y]$ with $p\,\mathrm{pot}(l', U', \psi') \le \pi$, and $h'$, $A'$ and $\Psi'$ as in part (ii) of Statement 16.6.4. By Lemma 17.3.1(b), the first measure entry of $(l', U', \psi')$ is less than $n$, so $\mu(l', U', \psi') < \mu$ and $\mathrm{RC}(l', U', \psi')$ holds. So there is a resolving chart for $(l', U', \psi'; A', \Psi')$ that is small for $h'$, and part (ii) of Statement 16.6.4 gives a resolving chart for $(l, U, \psi; A, \Psi)$ that is small for $h$. As $h$, $A$ and $\Psi$ were arbitrary, $\mathrm{RC}(l, U, \psi)$ holds by Definition 15.2.2(c).

In all cases $\mathrm{RC}(l, U, \psi)$ holds, which contradicts the choice of $(l, U, \psi)$. $\square$

The perfectness of $k$ is not used in the induction itself. It enters through the results that the induction calls: the charts of Chapter 13, the tame step of Chapter 15, and the formulation of Statements O and X. The induction needs no bound on the second entry of the measure: a step may raise the root degree sum as long as it lowers the first entry (Exercise 17.8.11).

**Remark 17.3.3 (where the closed disc enters).** The disc $B_l(U)$ is open when $\delta$ is attained and closed otherwise (Lemma 15.1.3(d)), and closed discs are where the independent defect lives (Remark 15.1.7). The induction makes no hidden use of the assumption that $\delta$ is attained. In case W-out, $\delta$ is attained by Lemma 16.5.1, so only open discs occur there. In case W-in, the count of Corollary 16.3.3 is proved only when $\delta$ is attained; the closed case is one of the claims listed after Statement 16.6.4 (the closed disc count of Remark 16.3.4), so it is part of what Statement X asserts. The route described after Statement 16.6.4 no longer needs that claim: the count drop at a smaller radius in Section 16.6 compares the new state with the zeros of $\psi$ in the closed disc of radius $|U^q - a|^{1/q} < \delta$, which lies inside $B_{l(a)}(U)$, and the packet count of Section 16.3 computes that number whether or not $\delta$ is attained. Statement X itself is proved in Lean over perfect fields, along this route (Section 16.6). In case T nothing changes: Lemma 15.4.4, Theorem 15.4.5 and Theorem 15.5.3 make no assumption that $\delta$ is attained, and they apply to closed discs as they stand.

### Three measure paths

We follow the measure through one step for three states of Chapters 15 and 16. Figure 17.3.1 records the result.

*The square root example.* In Example 15.1.6, $l = k(x)$, $U = x^{1/2}(1 + f)$ and $\psi = Y^2 - x$, with $\delta = |x|^{1/2}$ attained at $0$, $\mathrm{pot} = 1$ and $\mu = (2, 4)$. The pair $(x^{1/2}, 0)$ is a Krasner pair (Section 15.4), so the case is T. The new state is $(l(a), U - a)$ with $a = x^{1/2}$, $l(a) = k(x^{1/2})$ and $U - a = x^{1/2}f$, and the new polynomial is $\psi(Y + a) = Y^2 + 2x^{1/2}Y$, with zeros $0$ and $-2x^{1/2}$. The truncations $x^{1/2}\sum_{i \le N}f_ix^i$ of $x^{1/2}f$ lie in $k(x^{1/2})$ and approach $U - a$, so the new distance is $0$, the new disc is the point $\{U - a\}$ and the new potential is $0$. Since $|U - a| < 1$, the new first entry is $0$. Both zeros lie in $l(a)$, so the new root degree sum is $1 + 1 = 2$. The measure goes from $(2, 4)$ to $(0, 2)$, and Theorem 15.2.3 finishes.

*The ramified Artin-Schreier example.* In Example 16.5.5, $l = k(x)$, $U = x\tau + xf$ with $\tau^p - \tau = x^{-1}$, and $\psi = Y^p - x^{p-1}Y - x^{p-1}$. All $p$ zeros $x(\tau + i)$, $i \in \mathbb F_p$, lie in the open disc, each generates an extension of degree $p$ of $l^h$, and $|U| < 1$; so $\mu = (2p, p^2)$. The pair $(x^{p-1}, 1)$ is a minimal power approximation and $|U - 0| = |x|^{1 - 1/p} \notin |l^\times|$, so the case is W-out. The step of Example 16.5.5 passes to the field $l' = k(x')$ with $x' = x/U$ and to the variable $\zeta - Z_0$, where $\zeta = U^p/x^{p-1}$ and $Z_0 = (1 - x'^{p-1})^{-1} \in l'$, with the polynomial $\psi'(Z + Z_0)$, where $\psi'(Z) = Z(1 - x'^{p-1}) - 1$ is the reduced polynomial of that example; it has degree $1$ and its zero $0$ lies in $l'$. Since $|\zeta - Z_0| = |x|^{1+m} < 1$, where $m$ is the order of $f$, the new state is not a unit start. Its potential is $0$, because a zero lying in the base is never in the disc. The root degree sum of a polynomial of degree $1$ is $1$. The measure goes from $(2p, p^2)$ to $(0, 1)$, in agreement with Lemma 17.3.1(a): $p \cdot 0 \le p$.

*The dependent defect example.* In Example 16.6.5, $l = E_0 = k(u, w)$, $U = ut$ and $\psi = Y^p - u^pY - u^{p-1}$. All $p$ zeros lie in the disc, $|U| < 1$, and the potential is $p$; since $E_0^h(s)/E_0^h$ has degree $p$ (Example 16.1.5), the root degree sum is $p^2$. The case is W-in. The step of Example 16.6.5 passes to the field $l' = k(w, U)$ and the variable $u$, with $|u| < 1$ and new potential at most $1$. The first entry goes from $2p$ to at most $2$, in agreement with Lemma 17.3.1(b): $p \cdot 1 \le p$. Whether the new potential is $0$ or $1$ is not decided there; the induction does not need to know.

**Figure 17.3.1 (three measure paths).** Draw $\mathbb N^2$ with the first entry horizontal. Each arrow starts at the measure of a state and ends at the measure of the state that one step produces, and is labelled with the case. All three arrows point to the left, which is what Lemma 17.3.1 guarantees; the second entry is free to move.

| state | $\mu$ before | case | new state | $\mu$ after |
|---|---|---|---|---|
| Example 15.1.6 | $(2, 4)$ | T | $(k(x^{1/2}), x^{1/2}f)$ | $(0, 2)$ |
| Example 16.5.5 | $(2p, p^2)$ | W-out | $(k(x'), \zeta - Z_0)$ | $(0, 1)$ |
| Example 16.6.5 | $(2p, p^2)$ | W-in | $(k(w, U), u)$ | $(\le 2, \cdot)$ |

In the first two rows the next step is Theorem 15.2.3. In the third, if the new potential is $1$, a further step is needed, of case T or of a wild case, and Lemma 17.3.1 again lowers the measure. Exercise 17.8.22 asks for two steps of the induction in which the first entry stays and the root degree sum drops, and in which the first entry drops while the root degree sum grows.

### Statements O and X from local monomialization one dimension up

Statements O and X ask for charts of the field $l(U)$, which has transcendence degree $d + 1$. If this field has LM, then Definition 13.1.7 gives a resolving chart directly, and both Statements follow with no work on the disc of $U$. This gives a conditional reduction of Statements O and X to $\mathrm{LM}_{d+1}(\Omega)$. Remark 17.3.6 explains why the reduction does not remove the Statements from the induction on transcendence degree.

**Proposition 17.3.4 (resolving charts from LM of $l(U)$).** Let $l$ be a function field in $\Omega$ and let $U \in \Omega$ be transcendental over $l$ with $|U| \le 1$. Assume that $l(U)$ has LM. Then $\mathrm{RC}(l, U, \psi)$ holds for every nonzero $\psi \in l[Y]$, in the following stronger form. Let $\psi \in l[Y]$ be nonzero, $h \in l[Y]$ small integral at $U$, $A$ an affine model of $l$, $\Psi \subseteq l^\times$ finite, $a \in l$, $j \ge 0$ and $q = p^j$. Then there is a resolving chart for $(l, U, \psi; A, \Psi)$ that is small for $h$ and in which $U^q - a$ is an adapted monomial.

Node: SG0V10170Y · Lean: `Singularity.Monomialization.exists_isResolvingChart_of_hasLM`

Lean: the first claim is `Singularity.Monomialization.resolvingChartsExist_of_hasLM`.

*Proof.* The ring $A[U]$ is a finitely generated $k$-subalgebra of $l(U)$ with fraction field $l(U)$. Its elements have absolute value at most $1$, because the elements of $A$ and $U$ have this property and the absolute value is ultrametric. So $A[U]$ is an affine model of $l(U)$ (Definition 13.1.3). Let $\Psi_1$ be the union of $\Psi$ with the elements $\psi(U)$, $U$ and $U^q - a$, and with $h(U)$ if $h(U) \ne 0$. Since $U$ is transcendental over $l$ and $\psi$, $Y$ and $Y^q - a$ are nonzero polynomials over $l$, these elements are nonzero. So $\Psi_1$ is a finite subset of $l(U)^\times$. Since $l(U)$ has LM, there is a monomial chart $C$ of $l(U)$ with monomial denominators over $A[U]$ in which every element of $\Psi_1$ is an adapted monomial.

We check the conditions of Definition 15.2.1. Condition (i) holds by the choice of $C$. Condition (ii) holds because $\Psi \subseteq \Psi_1$, and (iii) holds because $\psi(U) \in \Psi_1$. For (iv), let $|U| < 1$ and put $\beta = U$. Then $\beta$ is a monomial of $C$, $|\beta| = |U|$ and $U/\beta = 1 \in R_C$. So $C$ is a resolving chart for $(l, U, \psi; A, \Psi)$, and $U^q - a$ is an adapted monomial of $C$. The chart is small for $h$. If $h(U) = 0$, then $h(U)$ is a multiple of the full monomial. If $h(U) \ne 0$, then $h(U)$ is an adapted monomial of $C$ with $|h(U)| < 1$, because $h$ is small integral at $U$, and Lemma 13.1.8(e) shows that $h(U)$ is a multiple of the full monomial. Since $h$, $A$ and $\Psi$ are arbitrary, $\mathrm{RC}(l, U, \psi)$ holds by Definition 15.2.2(c). $\square$

The Proposition does not use that $(l, U)$ is a state, and it uses nothing about the disc of $U$ or the zeros of $\psi$. All the work is in the hypothesis that $l(U)$ has LM.

**Corollary 17.3.5 (Statements O and X from $\mathrm{LM}_{d+1}$).** Fix $d \ge 1$ and assume $\mathrm{LM}_{d+1}(\Omega)$. Then Statements O and X hold in transcendence degree $d$. More precisely, let $(l, U)$ be a state of transcendence degree $d$ with distance $\delta$, and let $\psi \in l[Y]$ be nonzero.

(a) If $(a, j)$ is a minimal power approximation of $U$ over $l$ at radius $\delta$ with $j \ge 1$, then the conclusion of Statement 16.5.6 holds. The other hypotheses of Statement 16.5.6 are not used.

(b) If $(a, j)$ is a Krasner pair for $(l, U)$ with $j \ge 1$, then the conclusion of Statement 16.6.4 holds, with $l' = l$, $U' = cU$ for some $c \in l$ with $0 < |c| < 1$, and $\psi' = 1$. The hypothesis $\mathrm{LM}_d(\Omega)$ and the case condition W-in are not used.

Node: SG0V10170Z · Lean: `Singularity.Monomialization.statementOIn_of_lmInDim_succ`

Lean: Statement X is `Singularity.Monomialization.statementXIn_of_lmInDim_succ`.

*Proof.* By Definition 14.3.1, $U$ is transcendental over $l$ and $|U| \le 1$. So $l(U)$ is a function field in $\Omega$ of transcendence degree $d + 1$, and it has LM by $\mathrm{LM}_{d+1}(\Omega)$. Proposition 17.3.4 applies to $l$ and $U$. Put $q = p^j$.

(a) Let $A$ be an affine model of $l$ and $\Psi \subseteq l^\times$ finite. By Definition 15.3.3, $a \in l$ is a level $j$ approximant of $U$ at radius $\delta$, so $|U^q - a| < \delta^q$ (Definition 15.3.2). Proposition 17.3.4 with $h = 0$ gives a resolving chart $C$ for $(l, U, \psi; A, \Psi)$ in which $\beta = U^q - a$ is a monomial. Then $|\beta| < \delta^q$ and $(U^q - a)/\beta = 1 \in R_C$. This is the conclusion of Statement 16.5.6.

(b) The absolute value is not trivial on the function field $l$ (Definition 13.1.1). So $l$ has a nonzero element $c$ with $|c| \ne 1$, and after we replace $c$ by $1/c$ if necessary, $0 < |c| < 1$.

Put $l' = l$, $U' = cU$ and $\psi' = 1$. The pair $(l, cU)$ is a state of transcendence degree $d$ with $|cU| < 1$: the element $cU$ is transcendental over $l$, and $l(cU) = l(U)$, so the rational rank and the residue transcendence degree do not change. The polynomial $1$ has no zeros, so $\mathrm{pot}(l, cU, 1) = 0$, and (i) of Statement 16.6.4 holds. This state does not depend on the data $h$, $A$ and $\Psi$ of Statement 16.6.4. For (ii), let $h \in l[Y]$ be small integral at $U$, $A$ an affine model of $l$ and $\Psi \subseteq l^\times$ finite. Take $h' = 0$, which is small integral at $U'$, $A' = A$ and $\Psi' = \Psi$. By Proposition 17.3.4 there is a resolving chart for $(l, U, \psi; A, \Psi)$ that is small for $h$. So the conclusion of the implication in (ii) holds, and the implication holds. $\square$

The proof uses none of the structure of Chapters 15 and 16. In (b) the new state carries the polynomial $1$, and it does not depend on $\psi$. So Corollary 17.3.5 says nothing about the methods of Sections 16.5 and 16.6. It says only that Statements O and X in transcendence degree $d$ are not harder than $\mathrm{LM}_{d+1}(\Omega)$.

**Remark 17.3.6 (where the reduction is circular).** In the proof of Statement M the implications go the other way. Theorem 17.4.1 gets $\mathrm{OV}_d$ from Statements O and X in transcendence degree $d$, through Theorem 17.3.2. Then Theorem 14.4.1 gets $\mathrm{LM}_{d+1}(\Omega)$ from $\mathrm{OV}_d$, and Corollary 17.4.2 and Theorem 17.5.1 put these steps together. Corollary 17.3.5 gets Statements O and X in transcendence degree $d$ from $\mathrm{LM}_{d+1}(\Omega)$. Inside the induction on transcendence degree it is therefore circular, and it cannot replace Statements O and X there. It is useful only when $\mathrm{LM}_{d+1}(\Omega)$ is known from an argument that does not use Statements O and X in transcendence degree $d$. In that case it removes the hypothesis on Statements O and X in transcendence degree $d$ from Theorem 17.3.2 and Theorem 17.4.1. For $d = 1$ there is such an argument: [Proposition 22.3.4 proves $\mathrm{LM}_2(\Omega)$ from the resolution of surfaces (A.7.1 and A.7.2(a)), and Corollary 22.3.5 gives Statements O and X in transcendence degree $1$]{.unproved latex-cmd="hbwarn"}. For $d \ge 2$ the book has no such argument; Statement X in transcendence degree $d$ is proved in Lean over perfect fields by the method of Section 16.6 instead. Statement O is proved in Lean in every transcendence degree by the method of Section 16.5, which does not use $\mathrm{LM}_{d+1}(\Omega)$.
