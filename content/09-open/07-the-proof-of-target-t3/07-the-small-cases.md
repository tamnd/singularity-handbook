---
title: The small cases m = 1 and m = 2
nodes: []
sources: [Gir83, CP19, CJS20, CP08, CP09, Tem13, KK05, Kuh10, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The small cases m = 1 and m = 2

Target T3 is open for $m \ge 3$. For $m = 1$ and $m = 2$ it is known, and this section explains why. The reason is not the same for the two values. For $m = 1$ there is a proof by hand. The derivations of the field that kill an element $c$ form a line, and the normal form theorem of Giraud for functions on surfaces controls this line after finitely many blowups. This gives the step by a $p$-th root (UP$_1$), and then T3($1$) by Theorem 7.1.3. For $m = 2$ we know no proof by hand. Here the input is Theorem 3.48.7, a result of this project that rests on the resolution of threefolds of Cossart and Piltant [CP19] and on the embedded resolution of surfaces of Cossart, Jannsen and Saito [CJS20]. It gives M for every valued function field of transcendence degree at most 3. This covers all fields of the Setting with $m \le 2$, and it gives (UP$_2$) and T3($2$) at once.

The section has four parts. First we say what the wild condition $s < m$ means when $m$ is small, with examples of value groups and of fields. Second we write again the proof of (UP$_1$) of Section 6.13, in our own words, with each step in full; we found some small gaps there, and we repair them (Remark 7.7.26). Third we deduce T3($1$) and T3($2$), and we list exactly which quoted results each route uses. Fourth we explain why the handbook has no elementary proof of (UP$_2$): we reduce (UP$_m$) to a statement on the hypersurfaces $W^p = c$ of dimension $m + 1$, and we say what a proof by the method of Section 6.13 would need. Five worked examples decide explicit elements step by step.

We assume Sections 7.1 to 7.5. Section 7.6 is written in parallel, and we use nothing from it. We never claim T3($m$) or (UP$_m$) for $m \ge 3$. Both are open there (Problem 6.11.13 and Problem 6.1.2).

### Setting and notation

We keep the notation of Section 7.1. The field $k$ is algebraically closed of characteristic $p > 0$. A field $(F, \nu)$ in the Setting (Definition 7.1.1) has the invariants $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$ and $d$, with $[\hat F : \hat F^p] = p^d$ and $s \le d \le m + 1$ (Lemma 7.2.3). Target T3($m$), the rational complete fields, the analytic regime, and (UP$_m$) are as in Definition 7.1.2. As in Section 7.4, $\mathcal{G}(\mathbb{F})$ is the set of the good elements of a rational complete field $\mathbb{F}$ of the analytic regime: the elements $c \in \mathbb{F} \setminus \mathbb{F}^p$ such that $\mathbb{F}(c^{1/p})$ is again a rational complete field of rational rank $m$. So (UP$_m$) says that $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ for each such $\mathbb{F}$. Section 6.11 writes $\mathcal{S}$ for $\mathcal{G}(\mathbb{F})$ and $s$ for the element $c$. Section 6.13 also writes $c$ for a different object, the factor in $E^p = cE$. We write $\kappa$ for that factor, because $c$ is the element.

We use these results on good elements, with their numbers in Chapter 6.

- Proposition 7.4.28 (Proposition 6.11.11), parts 1 to 4: automorphisms preserve $\mathcal{G}(\mathbb{F})$; elements close to $c$ are images of $c$ under automorphisms; $c$ is good if and only if each $c'$ with $\mathbb{F}^p(c') = \mathbb{F}^p(c)$ is good; the coordinates are good. We do not use part 5, which rests on Proposition 3.50.7.
- Lemma 6.12.6: a monomial $\zeta^v$ in a rational coordinate system $\zeta$, with $v \notin p\mathbb{Z}^{m+1}$, is good.
- Proposition 6.12.7: if $\zeta$ is a positive rational coordinate system, $u$ is a unit of $k[[\zeta]]$, $v \notin p\mathbb{Z}^{m+1}$ and $a \ne 0$, then $b^p + a^p\zeta^vu$ is good.
- Proposition 6.12.11: $k[\zeta] \cap \mathbb{F}^p = k[\zeta^p]$, and (UP$_m$) holds for $\mathbb{F}$ if each polynomial $c \in k[\zeta] \setminus k[\zeta^p]$ is good.
- Lemma 6.12.3 and Proposition 6.12.4: for a positive rational coordinate system $\zeta$ the power series ring $k[[\zeta]]$ embeds in $\mathbb{F}$, and a regular system of parameters of $k[[\zeta]]$ whose last $m$ values are linearly independent over $\mathbb{Q}$ is again a positive rational coordinate system, with the same power series ring.
- Lemma 6.12.15, part 1: for $c \notin \mathbb{F}^p$, the field $\mathbb{F}^p(c)$ is the set of the $h$ with $D(h) = 0$ for each derivation $D$ of $\mathbb{F}$ with $D(c) = 0$.
- (P5) of Section 6.13: if $c \notin \mathbb{F}^p$ and $c' \in \mathbb{F}^p(c) \setminus \mathbb{F}^p$, then $\mathbb{F}^p(c') = \mathbb{F}^p(c)$. The proof is short: the minimal polynomial of $c$ over $\mathbb{F}^p$ divides $(Z - c)^p$, so it is $(Z - c)^j$ for some $j \le p$; its coefficient $-jc$ lies in $\mathbb{F}^p$, so $j = p$; and then $[\mathbb{F}^p(c') : \mathbb{F}^p]$ divides $p$ and is not $1$.

A rational coordinate system $\zeta$ is *positive* if all its values are positive. Each rational coordinate system gives a positive one with the same field $k(\zeta)$: invert the elements of negative value, and subtract its residue from $T$ if $\nu(T) = 0$ (Section 6.12).

### The wild condition for m = 1 and m = 2

For $m = 1$ the value group $\Gamma$ has the rational rank 1. Then $s \le 1$, and the field is wild exactly when $s = 0$, that is, when $\Gamma = p\Gamma$. For $m = 2$ the field is wild when $s \le 1$. We describe these conditions on the group, and we give examples.

**Lemma 7.7.1 (the wild condition for $m = 1$).** Let $\Gamma \subseteq \mathbb{R}$ be a group of rational rank 1, and let $\gamma_0 \in \Gamma$ be nonzero. Put $\Gamma_0 = \gamma_0^{-1}\Gamma$, so that $1 \in \Gamma_0 \subseteq \mathbb{Q}$. Then $\dim_{\mathbb{F}_p}\Gamma/p\Gamma \le 1$, and $\Gamma = p\Gamma$ if and only if $\mathbb{Z}[1/p] \subseteq \Gamma_0$. In particular, if $\Gamma = p\Gamma$, then $\Gamma$ is not finitely generated.

Status: a claim with a written proof, no check by a second person.

This statement is not in Lean.

The idea. A rank one group is a subgroup of $\mathbb{Q}$ up to scaling. Division by $p$ inside such a group only needs the fractions $1/p^e$, because the part of a denominator that is prime to $p$ can be removed by Bezout.

*Proof.* Multiplication by $\gamma_0^{-1}$ is an isomorphism $\Gamma \to \Gamma_0$, so we may work with $\Gamma_0$. Each element of $\Gamma_0$ is a rational multiple of $1$, so $\Gamma_0 \subseteq \mathbb{Q}$.

The bound. Let $a, b \in \Gamma_0$ be nonzero. Write $a/b = v/u$ with coprime integers $u, v$. Then $ua = vb$. One of $u$ and $v$ is prime to $p$. If $p \nmid u$, then the class of $a$ is $u^{-1}v$ times the class of $b$ in $\Gamma_0/p\Gamma_0$. If $p \nmid v$, the classes are dependent in the same way. So any two classes are linearly dependent over $\mathbb{F}_p$, and the dimension is at most 1.

Let $\Gamma_0 = p\Gamma_0$. Then $1 = p\gamma_1$ with $\gamma_1 \in \Gamma_0$, so $1/p \in \Gamma_0$. By induction, $1/p^e = p \cdot (1/p^{e+1})$ gives $1/p^{e+1} \in \Gamma_0$ for each $e$. So $\mathbb{Z}[1/p] \subseteq \Gamma_0$.

Conversely, let $\mathbb{Z}[1/p] \subseteq \Gamma_0$, and let $\gamma \in \Gamma_0$. Write $\gamma = r/(p^en')$ with $r \in \mathbb{Z}$, $e \ge 0$, $n' \ge 1$ and $p \nmid n'$. Choose integers $\alpha, \beta$ with $\alpha n' + \beta p^{e+1} = 1$. Then
$$\frac{\gamma}{p} = \frac{r(\alpha n' + \beta p^{e+1})}{p^{e+1}n'} = \frac{r\alpha}{p^{e+1}} + \beta\frac{r}{n'}.$$
The first term lies in $\mathbb{Z}[1/p] \subseteq \Gamma_0$. The second term is $\beta p^e\gamma$, which lies in $\Gamma_0$. So $\gamma/p \in \Gamma_0$, and $\gamma \in p\Gamma_0$.

Last, a nonzero finitely generated subgroup of $\mathbb{R}$ is free of some rank $r \ge 1$, because it is torsion free. Then $\Gamma/p\Gamma \cong (\mathbb{Z}/p)^r \ne 0$. $\square$

**Example 7.7.2 (value groups and fields for $m = 1$).** In each case we scale so that $1 \in \Gamma$.

1. Wild groups: $\mathbb{Z}[1/p]$; $\mathbb{Z}[1/(p\ell)]$ for a prime $\ell \ne p$; the group $\mathbb{Z}_{(\ell)}$ of the fractions whose denominator is prime to $\ell$, for a prime $\ell \ne p$, which contains $1/p$; and $\mathbb{Q}$. Each contains $\mathbb{Z}[1/p]$, so $s = 0$ by Lemma 7.7.1.
2. Tame groups: $\mathbb{Z}$; $\mathbb{Z}[1/\ell]$ for $\ell \ne p$; and $\mathbb{Z}_{(p)}$. None of them contains $1/p$, so $s = 1$.
3. Wild fields with each possible $d$. For $m = 1$ and $s = 0$ Lemma 7.2.3 allows $d \in \{0, 1, 2\}$, and each value occurs with $\Gamma_F = \mathbb{Z}[1/p]$. Example 7.2.6 (Example 6.10.22) has $d = 0$: its completion is perfect. Theorem 6.10.20 gives a field with $d = 1$. Theorem 6.10.15, used again in Example 7.4.24, gives a field $F = k(x, t)$ with $d = 2$.

By Theorem 7.1.3, part 1 (Theorem 7.3.12), HR($F$) holds when $d \le 1 = m$, with no hypothesis on (UP$_1$). So for $m = 1$ the step (UP$_1$) only matters for the fields with $d = 2$, such as the field of Theorem 6.10.15.

Status: an example. Parts 1 and 2 follow from Lemma 7.7.1. Part 3 restates the cited results. No check by a second person.

This statement is not in Lean.

For $m = 2$ we give a simple sufficient condition for $s \le 1$. Say that $\gamma \in \Gamma$ has *infinite $p$-height* if $\gamma \in p^e\Gamma$ for each $e \ge 0$.

**Lemma 7.7.3 (a sufficient condition for $s \le 1$ when $m = 2$).** Let $\Gamma \subseteq \mathbb{R}$ be a group of rational rank 2 that has a nonzero element $\gamma$ of infinite $p$-height. Then $\dim_{\mathbb{F}_p}\Gamma/p\Gamma \le 1$. So each field of the Setting with $m = 2$ and such a value group is wild.

Status: a claim with a written proof, no check by a second person.

This statement is not in Lean.

The idea. The line through $\gamma$ is a $p$-divisible rank one piece of $\Gamma$, so it contributes nothing to $\Gamma/p\Gamma$, and the quotient has rank one.

*Proof.* Put $\Gamma_1 = \Gamma \cap \mathbb{Q}\gamma$. For each $e$ we have $\gamma = p^e\delta_e$ with $\delta_e \in \Gamma$, and $\delta_e = \gamma/p^e \in \mathbb{Q}\gamma$. So $\gamma^{-1}\Gamma_1$ contains $\mathbb{Z}[1/p]$, and Lemma 7.7.1 gives $\Gamma_1 = p\Gamma_1$. The quotient $\bar\Gamma = \Gamma/\Gamma_1$ is torsion free: if $n\delta \in \Gamma_1$ with $n \ge 1$ and $\delta \in \Gamma$, then $\delta \in \mathbb{Q}\gamma \cap \Gamma = \Gamma_1$. It has rational rank $2 - 1 = 1$. The functor $- \otimes \mathbb{Z}/p$ is right exact, so the sequence $\Gamma_1/p\Gamma_1 \to \Gamma/p\Gamma \to \bar\Gamma/p\bar\Gamma \to 0$ is exact. Its first term is $0$. So $\Gamma/p\Gamma \cong \bar\Gamma/p\bar\Gamma$. A torsion free group of rational rank 1 embeds in $\mathbb{Q}$, so the bound of Lemma 7.7.1 gives dimension at most 1. $\square$

We do not discuss the converse, and we do not need it.

**Example 7.7.4 (value groups and fields for $m = 2$).** Let $\gamma_2 \in \mathbb{R}$ be irrational.

1. $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}\gamma_2$ has $s = 1$, and $\Gamma = \mathbb{Z}[1/p]w_1 \oplus \mathbb{Z}[1/p]w_2$, with $w_1, w_2$ linearly independent over $\mathbb{Q}$, has $s = 0$. The group $\mathbb{Q} \oplus \mathbb{Z}\gamma_2$ has $s = 1$. These are wild. The groups $\mathbb{Z} \oplus \mathbb{Z}\gamma_2$ and $\mathbb{Z}[1/\ell] \oplus \mathbb{Z}[1/\ell]\gamma_2$ with $\ell \ne p$ have $s = 2$, so they are tame.
2. A field with $s = 1$ and $d = 3$: Corollary 6.10.17 with $m = 2$ gives $F = k(x_1, x_2, t)$ with $\nu(x_1) = 1$, $\nu(x_2) = \gamma_2$, $t = \sum_{i \ge 1}a_ix_1^{-1/p^i}$ for a sequence $a$ with hypothesis (G) of Definition 6.10.9, and $\Gamma_F = \mathbb{Z}[1/p] \oplus \mathbb{Z}\gamma_2$.
3. A field with $s = 0$ and $d = 3$: Proposition 6.22.16 with $m = 2$ gives a rational complete field $\mathbb{F}$ of rational rank 2 of the analytic regime, with a rational coordinate system $(T, x_1, x_2)$ and $\Gamma_{\mathbb{F}} = \mathbb{Z}[1/p]w_1 \oplus \mathbb{Z}[1/p]w_2$. By Lemma 7.4.10, part 1 (Lemma 6.11.9), the dense subfield $k(T, x_1, x_2)$ is in the Setting, with completion $\mathbb{F}$ and $d = 3$, and it has the value group of $\mathbb{F}$, so $s = 0$.

Status: an example. Part 1 follows from Lemma 7.7.3 and a direct count. Parts 2 and 3 restate the cited results. No check by a second person.

This statement is not in Lean.

So the open class of Section 6.12, the rational complete fields of the analytic regime with $s < m$, is not empty for $m = 1$ and for $m = 2$. For these fields the problem is real, and the rest of this section solves it.
