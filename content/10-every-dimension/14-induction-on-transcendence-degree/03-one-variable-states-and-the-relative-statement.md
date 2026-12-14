---
title: One variable states and the relative statement
nodes: [SG0V10140A, SG0V10140B, SG0V10140C, SG0V10140D]
sources: [EP, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## One variable states and the relative statement

With a terminal pair in hand the problem becomes relative. The base $l$ has one less transcendence degree than $K$, so the induction may assume that it has LM, and what remains is to monomialize the one variable extension $l(T)$, in which the new variable adds neither values nor residues up to finite index and algebraic extension. This section fixes the form in which Chapters 15 to 17 take the new variable, called a one variable state, and states the relative property that those chapters prove. It ends with the proof that the relative property for states is the same as the relative property for terminal pairs.

### States

Lemma 14.2.4 shows that the variable of a terminal pair can be taken with $\lvert U\rvert < 1$. During the one variable step of Chapter 15 a second form appears: after a residue has been adjoined to the base, the variable has absolute value $1$, and its residue is new over the base. The definition allows both forms and excludes the case in which a translation by an element of the base would make the variable smaller.

**Definition 14.3.1 (one variable state).** A *one variable state*, or *state*, is a pair $(l, U)$ in which $l$ is a function field in $\Omega$ and $U \in \Omega$ is transcendental over $l$, such that $\operatorname{rr}(l(U)) = \operatorname{rr}(l)$ and $s(l(U)) = s(l)$, and either

1. $\lvert U\rvert < 1$, or
2. $\lvert U\rvert = 1$ and $\lvert U - c\rvert \ge 1$ for every $c \in l$.

The *distance* of the state is $\delta = \operatorname{dist}(U, l) = \inf_{c \in l}\lvert U - c\rvert$.

Node: SG0V10140A · Lean: `Singularity.Monomialization.IsState`

Condition 2 says that the residue $\bar U$ is not the residue of an element of $l$, that is, $\bar U \notin \kappa_l$: for $c \in l$ with $\lvert c\rvert > 1$ the inequality $\lvert U - c\rvert = \lvert c\rvert > 1$ is automatic, and for $\lvert c\rvert \le 1$ it says $\bar c \ne \bar U$. Since $s(l(U)) = s(l)$, the residue $\bar U$ is algebraic over $\kappa_l$ (Exercise 14.6.9). The distance satisfies $0 \le \delta \le \lvert U\rvert$, because $0 \in l$, and $\delta = 1$ in case 2. Every element $U$ transcendental over $l$ with $\operatorname{rr}(l(U)) = \operatorname{rr}(l)$ and $s(l(U)) = s(l)$ can be brought to a state by one of the moves $U \mapsto 1/U$ (if $\lvert U\rvert > 1$) and $U \mapsto U - c$ with $c \in l$ (if $\lvert U\rvert = 1$ and $\lvert U - c\rvert < 1$); these moves do not change $l(U)$ (Exercise 14.6.10).

*Example.* For the arc valuation $y \mapsto f(x)$ of $k(x, y)$, with $f \in xk[[x]]$ transcendental over $k(x)$ and $f \ne 0$ of order $m \ge 1$, the pair $(k(x), y)$ is a state with $\lvert y\rvert = \lvert x\rvert^m < 1$ and $\delta = 0$: the truncations $f_N \in k[x]$ of $f$ satisfy $\lvert y - f_N\rvert \le \lvert x\rvert^{N+1}$.

*Example.* Let $f \in xk[[x]]$ be transcendental over $k(x)$ and $U = x^{1/2}(1 + f)$, the state of Example 15.1.6. Then $U$ is transcendental over $k(x)$, because $1 + f = U/x^{1/2}$ would otherwise be algebraic over $k(x)$; the field $k(x, U)$ lies in $k((x^{1/2}))$, so $\operatorname{rr} = 1$ and $s = 0$ as for $k(x)$; and $\lvert U\rvert = \lvert x\rvert^{1/2} < 1$. So $(k(x), U)$ is a state. Its distance is computed in Example 14.3.6.

*Non-example.* Let $K = k(x, y)$ be E4. The pair $(k(x), y)$ is not a state: $\operatorname{rr}(k(x, y)) = 2 \ne 1 = \operatorname{rr}(k(x))$.

*Non-example.* Let $\lambda \in \kappa$ be transcendental over $k$, let $l = k(x, \lambda)$ with $\lvert x\rvert < 1$, so that $\lvert\lambda\rvert = 1$ and $\bar\lambda = \lambda$ is transcendental over $k$, and let $U = \lambda + f$ with $f \in x\mathbb F_p[[x]]$ transcendental over $\kappa(x)$ (Remark 14.1.7). Then $U$ is transcendental over $l$, and $l(U) \subseteq k(\lambda)((x))$ has the same invariants as $l$ ($\operatorname{rr} = 1$, $s = 1$). But $\lvert U\rvert = 1$ and $\lvert U - \lambda\rvert = \lvert f\rvert < 1$ with $\lambda \in l$, so condition 2 fails and $(l, U)$ is not a state. The translate $(l, U - \lambda) = (l, f)$ is a state with $\lvert f\rvert < 1$.

### The one variable property

The relative property must be stated with some care. The proofs of Chapters 15 and 16 do not stay over the base $l$: they pass to finite extensions $l(a)$ and to exchanged fields inside $l(U)^h$, all of the transcendence degree of $l$ (Remark 14.1.6). So the hypothesis must be LM for all function fields in $\Omega$ of that transcendence degree.

**Definition 14.3.2 (the one variable property).** Let $d \ge 1$. The *one variable property* $\mathrm{OV}_d$ is the following assertion: if $\mathrm{LM}_d(\Omega)$ holds, then every function field $K$ in $\Omega$ that has a terminal pair $(l, T)$ with $\operatorname{trdeg}_kl = d$ has LM.

Node: SG0V10140B · Lean: `Singularity.Monomialization.OneVariableProperty`

*Example.* By Proposition 14.3.5 below, $\mathrm{OV}_d$ is equivalent to LM for all fields $l(U)$ with $(l, U)$ a state, $\operatorname{trdeg}_kl = d$ and $\lvert U\rvert < 1$, under the hypothesis $\mathrm{LM}_d(\Omega)$. For $d = 1$ the hypothesis $\mathrm{LM}_1(\Omega)$ holds unconditionally (Corollary 14.4.3), so $\mathrm{OV}_1$ asserts that the arc valuation of $k(x, y)$, and every other function field of transcendence degree $2$ with a terminal pair, has LM. [It holds, citing the resolution of surfaces: $\mathrm{OV}_1$ follows from Proposition 22.3.4, which gives LM for every function field of transcendence degree $2$ in $\Omega$ from the resolution of surfaces (A.7.1)]{.unproved latex-cmd="hbwarn"}.

*Non-example.* The assertion "if $l$ has LM, then $l(T)$ has LM for every terminal pair $(l, T)$ of $l(T)$" is not $\mathrm{OV}_d$. It is stronger, and it is not what Chapters 15 to 17 prove: their proof uses LM of fields other than $l$.

**Remark 14.3.3.** The property is stated with the hypothesis $\mathrm{LM}_d(\Omega)$ for all fields of transcendence degree $d$, not only for $l$, because the proof of the one variable step changes the base. In the example of Remark 14.1.6 it passes from $k(x)$ to $k(x^{1/2})$. In Chapter 16 the base is exchanged for a field inside $l(U)^h$ that is not determined in advance. In the induction of Section 14.4 the stronger hypothesis costs nothing, since the induction hypothesis is $\mathrm{LM}_d(\Omega)$ anyway.

### From terminal pairs to states

**Lemma 14.3.4 (states from terminal pairs).** Let $(l, T)$ be a terminal pair for a function field $K$ in $\Omega$. Then there is $U \in \Omega$ such that $(l, U)$ is a state with $\lvert U\rvert < 1$, $l(U) = l(T)$ and $l(U)^h = K^h$. Conversely, if $(l, U)$ is a state, then $(l, U)$ is a terminal pair for $l(U)$.

Node: SG0V10140C · Lean: `Singularity.Monomialization.IsTerminalPair.exists_isState`

Lean: the first claim is `Singularity.Monomialization.IsTerminalPair.exists_isState`, which gives $l(U) = l(T)$, so $l(U)^h = l(T)^h = K^h$ by the definition of a terminal pair; the converse is `Singularity.Monomialization.IsState.isTerminalPair`.

*Proof.* Lemma 14.2.4 gives $U = c^NT$ with $\lvert U\rvert < 1$, $l(U) = l(T)$ and $(l, U)$ a terminal pair for $K$. By Lemma 14.2.3, $U$ is transcendental over $l$ and $l(U)$ has the rational rank and residue transcendence degree of $l$. So $(l, U)$ is a state, by condition 1, and $l(U)^h = l(T)^h = K^h$. Conversely, let $(l, U)$ be a state. Since $U$ is transcendental over $l$, $\operatorname{trdeg}_kl(U) = \operatorname{trdeg}_kl + 1$, which is condition 1 of Definition 14.2.1 for $K = l(U)$; condition 2 holds because $l(U) = K$; and condition 3 holds by definition of a state. $\square$

**Proposition 14.3.5 (the relative statement).** Let $d \ge 1$ and assume $\mathrm{LM}_d(\Omega)$.

(a) Let $K$ be a function field in $\Omega$ with a terminal pair $(l, T)$, $\operatorname{trdeg}_kl = d$, and let $U$ be as in Lemma 14.3.4. Then $K$ has LM if and only if $l(T)$ has LM, if and only if $l(U)$ has LM.

(b) $\mathrm{OV}_d$ holds if and only if $l(U)$ has LM for every state $(l, U)$ with $\operatorname{trdeg}_kl = d$ and $\lvert U\rvert < 1$.

Node: SG0V10140D · Lean: `Singularity.Monomialization.hasLM_iff_hasLM_adjoinOne`

Lean: part (a) is `Singularity.Monomialization.hasLM_iff_hasLM_adjoinOne` and part (b) is `Singularity.Monomialization.oneVariableProperty_iff_states`, for $\Omega$ algebraically closed, from Theorem 13.3.7 (`Singularity.Monomialization.henselizationInvariance`).

*Proof.* (a) The fields $K$ and $l(T)$ are function fields in $\Omega$ with the same henselization, so by Theorem 13.3.7, applied in both directions, one has LM if and only if the other does. And $l(U) = l(T)$.

(b) Suppose $\mathrm{OV}_d$, and let $(l, U)$ be a state with $\operatorname{trdeg}_kl = d$ and $\lvert U\rvert < 1$. By Lemma 14.3.4, $(l, U)$ is a terminal pair for $K = l(U)$, so $K$ has LM by $\mathrm{OV}_d$ and the hypothesis $\mathrm{LM}_d(\Omega)$. Conversely, suppose that $l(U)$ has LM for all such states, and let $K$ have a terminal pair $(l, T)$ with $\operatorname{trdeg}_kl = d$. Lemma 14.3.4 gives a state $(l, U)$ with $\lvert U\rvert < 1$ and $l(U) = l(T)$, so $l(U)$ has LM, and $K$ has LM by (a). $\square$

So the problem left after this chapter is: for a state $(l, U)$ with $\lvert U\rvert < 1$ over a base $l$ of transcendence degree $d$, and assuming $\mathrm{LM}_d(\Omega)$, construct for every affine model and every finite set of elements of $l(U)$ a monomial chart of $l(U)$ as in Definition 13.1.7. Chapter 15 reduces this to the elements $\psi(U)$ with $\psi \in l[Y]$ and attacks them through the zeros of $\psi$ near $U$. The distance $\delta$ measures how well $l$ sees $U$: no element of $l$ lies in the open disc $D^-(U, \delta)$, and every disc $D(U, \rho)$ with $\rho > \delta$ contains elements of $l$.

**Example 14.3.6 (distances).** We compute $\delta$ for the states above.

(a) *The arc.* For $(k(x), y)$ with $y \mapsto f(x)$, the truncations show $\delta = 0$, although $y \notin k(x)$. Here $y$ lies in the closure of $k(x)$, and $k(x, y)/k(x)$ is immediate (Exercise 14.6.7). A distance $0$ is allowed in a state; what is excluded is that $U$ be algebraic over $l$.

(b) *A half-integer exponent.* For $(k(x), U)$ with $U = x^{1/2}(1 + f)$: every $c \in k(x)^\times$ has $\lvert c\rvert \in \lvert x\rvert^{\mathbb Z}$, while $\lvert U\rvert = \lvert x\rvert^{1/2}$. So $\lvert U - c\rvert = \max(\lvert U\rvert, \lvert c\rvert) \ge \lvert x\rvert^{1/2}$, with equality for $c = 0$. Thus $\delta = \lvert x\rvert^{1/2}$, and the infimum is attained.

(c) *A unit start.* Let $\lambda \in \kappa$ be transcendental over $k$, $l = k(x, \lambda)$ with $\lvert x\rvert < 1$, and $U = \lambda^{1/2}(1 + f)$, where $\lambda^{1/2} \in \kappa$ is a square root and $f \in x\mathbb F_p[[x]]$ is transcendental over $\kappa(x)$. If $U$ were algebraic over $l$, then $1 + f = U/\lambda^{1/2}$ would be algebraic over $\kappa(x)$; so $U$ is transcendental over $l$. The field $l(U)$ lies in $k(\lambda^{1/2})((x))$, whose value group is $\lvert x\rvert^{\mathbb Z}$ and whose residue field $k(\lambda^{1/2})$ is algebraic over $\kappa_l = k(\lambda)$; so $\operatorname{rr}(l(U)) = 1 = \operatorname{rr}(l)$ and $s(l(U)) = 1 = s(l)$. Finally $\lvert U\rvert = 1$ and $\bar U = \lambda^{1/2} \notin k(\lambda) = \kappa_l$, so $\lvert U - c\rvert \ge 1$ for all $c \in l$. Thus $(l, U)$ is a state of the second kind, with $\delta = 1$. For $p \ne 2$ the residue extension $\kappa_l(\bar U)/\kappa_l$ is separable of degree $2$; for $p = 2$ it is purely inseparable.

(d) *Non-examples.* For E4 the pair $(k(x), y)$ is not a state (the rational rank grows), and $(l, \lambda + f)$ in the second non-example above is not a state ($\lvert U - \lambda\rvert < 1$).

The relative problem is now stated in the form in which Chapters 15 to 17 treat it. The next section shows that it is the only problem left, apart from corank $0$ and the existence of terminal pairs.
