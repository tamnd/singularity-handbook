---
title: The directions of a field and fields with equal distances
nodes: []
sources: [Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The directions of a field and fields with equal distances

This section sorts the elements outside the $p$-th powers into directions, and it gives a criterion for (UP) by a coordinate system with orthogonal differentials. Two elements $s, s' \notin \mathbb{F}^p$ have the same direction, $s' \parallel s$, if $s' - c^ps$ has a distance to $\mathbb{F}^p$ larger than $d(s')$ for some $c \ne 0$ (Definition 6.22.1). The set $\mathcal{S}$ is a union of directions (Lemma 6.22.2). If $\Gamma = p\Gamma$ and the residue field is perfect, a finite family $g_1, \dots, g_r$ with orthogonal differentials, a distance basis, describes all directions: each direction contains an element $g_\lambda = \sum_{i \in C}\lambda_ig_i$ with constant coefficients $\lambda_i$ on one class $C$ of indices (Theorem 6.22.5), and the directions are a finite disjoint union of projective spaces (Corollary 6.22.8). Then the section proves a criterion. If a rational coordinate system has orthogonal differentials, and two of its distances are equal when their difference lies in $\Gamma$, then $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ (Theorem 6.22.11). For each $m \ge 2$ the section constructs fields of rational rank $m$ in the open class with $\Gamma = p\Gamma$ and with the coordinate system $(T, x_1^{-1}, \dots, x_m^{-1})$, whose distances are all $0$ and whose differentials are orthogonal. So (UP) holds for these fields (Theorem 6.22.18). The same criterion gives a new proof of (UP) for the base field of Section 6.19 (Corollary 6.22.21).

The section does not prove (UP) for a general field of rational rank $m \ge 3$. The fields of Theorem 6.22.18 are special fields: their value group is $\bigoplus_i\mathbb{Z}[1/p]w_i$, and they have a coordinate system with orthogonal differentials and equal distances. The case of an orthogonal coordinate system with two distances that differ by a nonzero element of $\Gamma$ lies outside the criterion, and it is open (Problem 6.22.24).

### The setting and the notation

In this section $\mathbb{F}$ is a complete field of characteristic $p > 0$ with a valuation $\nu$ of rank one, the value group $\Gamma$ and $[\mathbb{F} : \mathbb{F}^p] = p^N$ with $1 \le N < \infty$, as in Section 6.19, unless we say otherwise. We write $d(s) = \operatorname{dist}(s, \mathbb{F}^p)$, $\Omega_{\mathbb{F}}$ for the space of the differentials of (K2) of Section 6.19, and $|\omega|$ for the norm of Definition 6.19.2. The symbol $d(s)$, with brackets, is always the distance, and the differential of $s$ is $ds$, without brackets. For an additive map $D$ we put $|D| = \inf_{h \ne 0}(\nu(D(h)) - \nu(h))$. For a $p$-basis $\zeta = (\zeta_0, \dots, \zeta_n)$, so $N = n + 1$, we write $D_0, \dots, D_n$ for the derivations of (K1) of Section 6.19: $D_i(\zeta_j) = 1$ for $j = i$ and $D_i(\zeta_j) = 0$ for $j \ne i$. We call them the dual derivations of $\zeta$. Each derivation $D$ is $\sum_iD(\zeta_i)D_i$, so a derivation is given by its values on $\zeta$.

We use these facts of the chapter: (F4) of Section 6.1 (a dense subfield has the same value group and the same residue field); (D1) of Section 6.15; (K1) to (K4) and (E4) of Section 6.19; Proposition 6.19.3; Lemma 6.16.17, parts 1 to 3. In particular $|ds| = d(s)$ for each $s \in \mathbb{F}$ (Proposition 6.19.3, part 3), and $d(-h) = d(h)$, because $-b^p = (-b)^p$. If $|\omega| < |\omega'|$, then $|\omega + \omega'| = |\omega|$: by Proposition 6.19.3, part 1, $|\omega| \ge \min(|\omega + \omega'|, |-\omega'|)$, and $|-\omega'| = |\omega'| > |\omega|$, so $|\omega + \omega'| \le |\omega|$, and the other inequality is part 1 again.

Wherever the set $\mathcal{S}$ of Section 6.11 is used, $k$ is algebraically closed, as in Section 6.10, in the Setting of the chapter and from Corollary 6.15.5 on, and $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime (Definition 6.11.7), so $N = m + 1$. Then $k \subseteq \mathbb{F}$, $\nu$ is trivial on $k$, and the residue field is $k$. So each $f \in \mathbb{F}$ with $\nu(f) = 0$ has exactly one $\lambda \in k^\times$ with $\nu(f - \lambda) > 0$. For a rational coordinate system $(T, X_1, \dots, X_m)$ we put $\zeta_0 = T$ and $\zeta_i = X_i$.

The word direction in this section has no relation to the admissible directions of Definition 6.18.20.

### Directions

**Definition 6.22.1 (the same direction).** Let $s, s' \in \mathbb{F} \setminus \mathbb{F}^p$. We write $s' \parallel s$, and we say that $s'$ has the direction of $s$, if there is $c \in \mathbb{F}^\times$ with
$$d(s' - c^ps) > d(s').$$
By Proposition 6.19.3, part 3, this is the condition $|ds' - c^p\,ds| > |ds'|$. The relation $\approx$ of Section 6.15 is the case $c = 1$ with the roles of $s$ and $s'$ exchanged. A direction is a class of the relation $\parallel$ (Lemma 6.22.2, part 2).

This statement is not in Lean.

**Lemma 6.22.2 (directions).** Let $s, s' \in \mathbb{F} \setminus \mathbb{F}^p$.

1. If $d(s' - c^ps) > d(s')$ with $c \in \mathbb{F}^\times$, then $d(s') = d(c^ps) = p\nu(c) + d(s)$.
2. The relation $\parallel$ is an equivalence relation on $\mathbb{F} \setminus \mathbb{F}^p$.
3. Let $k$ be algebraically closed, let $\mathbb{F}$ be a rational complete field of the analytic regime, and let $s' \parallel s$. Then $s' \in \mathcal{S}$ if and only if $s \in \mathcal{S}$. So $\mathcal{S}$ is a union of directions.

Status: elementary. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Put $r = s' - c^ps$, so $s' = c^ps + r$ and $d(r) > d(s')$. The number $d(s')$ is real by (D1). If $d(c^ps) \ne d(r)$, Lemma 6.16.17, part 1, gives $d(s') = \min(d(c^ps), d(r))$, and this minimum is not $d(r)$, because $d(r) > d(s')$. So $d(s') = d(c^ps)$. If $d(c^ps) = d(r)$, part 1 of the same lemma gives $d(s') \ge d(r) > d(s')$, which is false. So $d(s') = d(c^ps)$, and $d(c^ps) = p\nu(c) + d(s)$ by Lemma 6.16.17, part 2.

(2) Reflexive: take $c = 1$; then $d(0) = \infty > d(s)$ by (D1). Symmetric: let $d(s' - c^ps) > d(s')$, and put $r = s' - c^ps$. Then $s - c^{-p}s' = -c^{-p}r$, and $d(-c^{-p}r) = d(r) - p\nu(c) > d(s') - p\nu(c) = d(s)$ by part 1 and Lemma 6.16.17, part 2. So $s \parallel s'$ with $c^{-1}$. Transitive: let $d(s' - c^ps) > d(s')$ and $d(s'' - c'^ps') > d(s'')$. By part 1, $d(s'') = p\nu(c') + d(s')$. Now
$$s'' - (c'c)^ps = (s'' - c'^ps') + c'^p(s' - c^ps).$$
The first term has a distance larger than $d(s'')$. The second has the distance $p\nu(c') + d(s' - c^ps) > p\nu(c') + d(s') = d(s'')$. By Lemma 6.16.17, part 1, $d(s'' - (c'c)^ps) > d(s'')$, so $s'' \parallel s$.

(3) Let $d(s' - c^ps) > d(s')$, and put $r = s' - c^ps$. The element $c^ps$ is not in $\mathbb{F}^p$, and $d(c^ps) = d(s')$ by part 1. So $\operatorname{dist}(r, \mathbb{F}^p) > d(c^ps)$, and Corollary 6.15.5 gives $s' = c^ps + r \in \mathcal{S}$ if and only if $c^ps \in \mathcal{S}$. By Proposition 6.11.11, part 3, $c^ps \in \mathcal{S}$ if and only if $s \in \mathcal{S}$. $\square$

### The distance basis

In this subsection we assume (A): $\Gamma = p\Gamma$, the residue field $\kappa$ of $\mathbb{F}$ is perfect, and $\mathbb{F}$ contains a subfield that the residue map sends isomorphically onto $\kappa$. We call this subfield $\kappa$ again. So $\nu(\lambda) = 0$ for $\lambda \in \kappa^\times$, and $\kappa = \kappa^p \subseteq \mathbb{F}^p$. A rational complete field with $\Gamma = p\Gamma$ satisfies (A) with $\kappa = k$, because $k$ is perfect.

**Lemma 6.22.3 (units).** Assume (A). Each $f \in \mathbb{F}^\times$ is $f = c^p(1 + u)$ with $c \in \mathbb{F}^\times$ and $\nu(u) > 0$.

Status: elementary. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* Since $\Gamma = p\Gamma$, there is $c_0$ with $p\nu(c_0) = \nu(f)$. Then $\nu(f/c_0^p) = 0$, and the residue of $f/c_0^p$ is $\mu^p$ for some $\mu \in \kappa^\times$, because $\kappa$ is perfect. Put $c = \mu c_0$. Then $f/c^p$ has the value $0$ and the residue $1$, so $f/c^p = 1 + u$ with $\nu(u) > 0$. $\square$

**Definition 6.22.4 (orthogonal families and distance bases).** A family $v_1, \dots, v_r$ of nonzero elements of $\Omega_{\mathbb{F}}$ is *orthogonal* if
$$\Bigl|\sum_if_iv_i\Bigr| = \min_i\bigl(\nu(f_i) + |v_i|\bigr) \quad \text{for all } f_1, \dots, f_r \in \mathbb{F}.$$
An orthogonal family is linearly independent, because the right side is a real number when some $f_i \ne 0$ (Proposition 6.19.3, part 2). So $r \le N$. A part of an orthogonal family is orthogonal (put $f_i = 0$ for the other indices). Assume (A). A *distance basis* of $\mathbb{F}$ is a family $g_1, \dots, g_r \in \mathbb{F} \setminus \mathbb{F}^p$ with these properties.

1. $dg_1, \dots, dg_r$ is orthogonal. So $|\sum_if_i\,dg_i| = \min_i(\nu(f_i) + d(g_i))$.
2. No family of $r + 1$ elements of $\mathbb{F} \setminus \mathbb{F}^p$ has orthogonal differentials. Then no larger family has orthogonal differentials, so $r$ is the largest size of such a family.
3. If $d(g_i) - d(g_j) \in \Gamma$, then $d(g_i) = d(g_j)$.

The indices $i$ and $j$ are in the same *class* if $d(g_i) - d(g_j) \in \Gamma$. For a class $C$ we write $d_C$ for the common distance $d(g_i)$, $i \in C$. For $\lambda = (\lambda_i)_{i \in C} \in \kappa^C$ we put $g_\lambda = \sum_{i \in C}\lambda_ig_i$. A family of $N$ elements with orthogonal differentials satisfies property 2.

This statement is not in Lean.

**Theorem 6.22.5 (the distance basis).** Assume (A).

1. $\mathbb{F}$ has a distance basis. Its length $r$ is the largest size of a family of elements of $\mathbb{F} \setminus \mathbb{F}^p$ with orthogonal differentials, and $1 \le r \le N$.
2. Let $g_1, \dots, g_r$ be a distance basis, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$. There are a class $C$, a family $\lambda \in \kappa^C$ with $\lambda \ne 0$, and $c \in \mathbb{F}^\times$ with $d(s - c^pg_\lambda) > d(s)$. Then $g_\lambda \notin \mathbb{F}^p$, $d(g_\lambda) = d_C$, $d(s) = p\nu(c) + d_C$ and $s \parallel g_\lambda$.
3. In part 2 the class $C$ is unique, and $\lambda$ is unique up to a factor in $\kappa^\times$: if also $s \parallel g_{\lambda'}$ for a class $C'$ and $\lambda' \in \kappa^{C'} \setminus \{0\}$, then $C' = C$ and $\lambda' = \rho\lambda$ with $\rho \in \kappa^\times$.
4. Let $g'_1, \dots, g'_r \in \mathbb{F}$ with $\nu(g'_i - g_i) > d(g_i)$ for each $i$. Then $g'_1, \dots, g'_r$ is a distance basis with $d(g'_i) = d(g_i)$, so with the same classes, and $g'_\lambda \parallel g_\lambda$ for each class $C$ and each $\lambda \in \kappa^C \setminus \{0\}$. In particular, each dense subfield of $\mathbb{F}$ contains a distance basis.

Status: a result of this project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It depends on Proposition 6.19.3, and so on Proposition 6.15.10, whose construction of $D$ and case $r = 0$ had no check by a second person.

This statement is not in Lean.

*Proof.* (1) Since $N \ge 1$, there is $s \notin \mathbb{F}^p$, and $ds \ne 0$ by (K3). The family $ds$ of one element is orthogonal by Proposition 6.19.3, part 1. Orthogonal families have at most $N$ elements. So there is a family $g_1, \dots, g_r \in \mathbb{F} \setminus \mathbb{F}^p$ with orthogonal differentials and with the largest possible $r$, and $1 \le r \le N$. It has property 2. We change it so that it has property 3. The relation $d(g_i) - d(g_j) \in \Gamma$ is an equivalence relation on the indices. In each of its classes choose an index $i_0$, and for each $i$ of the class choose $b_i \in \mathbb{F}^\times$ with $p\nu(b_i) = d(g_{i_0}) - d(g_i)$; this is possible because $\Gamma = p\Gamma$. Replace $g_i$ by $b_i^pg_i$. Then $b_i^pg_i \notin \mathbb{F}^p$, $d(b_i^pg_i) = d(g_{i_0})$ by Lemma 6.16.17, part 2, and the differential of $b_i^pg_i$ is $b_i^p\,dg_i$. The new family is orthogonal: $|\sum_if_ib_i^p\,dg_i| = \min_i(\nu(f_ib_i^p) + |dg_i|) = \min_i(\nu(f_i) + |b_i^p\,dg_i|)$. The new distances differ from the old ones by elements of $\Gamma$, so the relation does not change, and in each class the new distances are equal. This is property 3. The length of each distance basis is the largest size by property 2.

(2) Step 1. The family $dg_1, \dots, dg_r, ds$ has $r + 1$ elements, so it is not orthogonal. Proposition 6.19.3, part 1, gives the inequality $\ge$ in the definition for each family. So there are $f_1, \dots, f_r, f \in \mathbb{F}$ with
$$\Bigl|\sum_if_i\,dg_i + f\,ds\Bigr| > \min\bigl(\min_i(\nu(f_i) + d(g_i)), \nu(f) + d(s)\bigr).$$
If $f = 0$, both sides are equal by property 1, which is false. So $f \ne 0$. Multiply by $f^{-1}$ and put $h_i = -f_i/f$ and $\omega = \sum_ih_i\,dg_i$. Both sides change by $-\nu(f)$, so $|ds - \omega| > \min(d(s), |\omega|)$, with $|\omega| = \min_i(\nu(h_i) + d(g_i))$ by property 1. If $|\omega| \ne d(s)$, the rule for $|\omega| < |\omega'|$ in the setting gives $|ds - \omega| = \min(d(s), |\omega|)$, which is false. So $|\omega| = d(s)$, and $d(s)$ is real by (D1), so
$$|ds - \omega| > d(s), \qquad \min_i\bigl(\nu(h_i) + d(g_i)\bigr) = d(s).$$

Step 2. Put $I = \{i : \nu(h_i) + d(g_i) = d(s)\}$. It is not empty. For $i \in I$ we have $h_i \ne 0$, and Lemma 6.22.3 gives $h_i = c_i^p(1 + u_i)$ with $\nu(u_i) > 0$. Then $ds - \sum_{i \in I}c_i^p\,dg_i$ is the sum of $ds - \omega$, of the forms $h_i\,dg_i$ with $i \notin I$, and of the forms $c_i^pu_i\,dg_i$ with $i \in I$. The first has a norm larger than $d(s)$. The sum of the forms $h_i\,dg_i$ with $i \notin I$ has the norm $\min_{i \notin I}(\nu(h_i) + d(g_i)) > d(s)$ by property 1. The form $c_i^pu_i\,dg_i$ has the norm $\nu(h_i) + \nu(u_i) + d(g_i) > d(s)$. So
$$\Bigl|ds - \sum_{i \in I}c_i^p\,dg_i\Bigr| > d(s), \qquad p\nu(c_i) + d(g_i) = d(s) \quad (i \in I).$$

Step 3. For $i, j \in I$ we have $d(g_i) - d(g_j) = p\nu(c_j) - p\nu(c_i) \in \Gamma$. So $I$ lies in one class $C$, the distances $d(g_i)$, $i \in I$, are equal to $d_C$ by property 3, and the values $\nu(c_i)$, $i \in I$, are equal. Fix $i_1 \in I$, and put $c = c_{i_1}$. For $i \in I$ the element $c_i/c$ has the value $0$. Let $\mu_i \in \kappa^\times$ be the element with $\nu(c_i/c - \mu_i) > 0$, and put $\lambda_i = \mu_i^p$ for $i \in I$ and $\lambda_i = 0$ for $i \in C \setminus I$. Then $c_i^p = c^p(\lambda_i + v_i)$ with $v_i = (c_i/c - \mu_i)^p$ and $\nu(v_i) > 0$. The form $c^p\sum_{i \in I}v_i\,dg_i$ has the norm at least $\min_{i \in I}(p\nu(c) + \nu(v_i) + d_C) > p\nu(c) + d_C = d(s)$. Since $\lambda_i \in \kappa \subseteq \mathbb{F}^p$, the differential of $\lambda_ig_i$ is $\lambda_i\,dg_i$, and $dg_\lambda = \sum_{i \in C}\lambda_i\,dg_i$. So $|ds - c^p\,dg_\lambda| > d(s)$, that is, $d(s - c^pg_\lambda) > d(s)$ by Proposition 6.19.3, part 3. The form $dg_\lambda$ is not $0$, because the $dg_i$ are linearly independent and $\lambda \ne 0$. So $g_\lambda \notin \mathbb{F}^p$ by (K3), and $d(g_\lambda) = |dg_\lambda| = \min_{i \in C, \lambda_i \ne 0}(\nu(\lambda_i) + d_C) = d_C$. The relation $s \parallel g_\lambda$ is the inequality above, and $d(s) = p\nu(c) + d_C$ holds by Step 2.

(3) Let $s \parallel g_\lambda$ and $s \parallel g_{\lambda'}$. By Lemma 6.22.2, part 2, $g_{\lambda'} \parallel g_\lambda$. So there is $b \in \mathbb{F}^\times$ with $d(g_{\lambda'} - b^pg_\lambda) > d(g_{\lambda'}) = d_{C'}$, and $d_{C'} = p\nu(b) + d_C$ by Lemma 6.22.2, part 1. So $d_{C'} - d_C \in \Gamma$, and $C' = C$ by the definition of the classes. Then $\nu(b) = 0$. The differential of $g_{\lambda'} - b^pg_\lambda$ is $\sum_{i \in C}(\lambda'_i - b^p\lambda_i)\,dg_i$, and it has the norm $\min_{i \in C}(\nu(\lambda'_i - b^p\lambda_i) + d_C)$ by property 1, and this norm is larger than $d_C$. So $\nu(\lambda'_i - b^p\lambda_i) > 0$ for each $i \in C$. Let $\rho \in \kappa^\times$ be the element with $\nu(b^p - \rho) > 0$. Then $\lambda'_i - \rho\lambda_i \in \kappa$ has a positive value, so it is $0$. So $\lambda' = \rho\lambda$.

(4) By Lemma 6.16.17, part 3, $d(g'_i) = d(g_i)$, so $g'_i \notin \mathbb{F}^p$. Put $\eta_i = dg'_i - dg_i$. This form is the differential of $g'_i - g_i$, so Proposition 6.19.3, part 3, gives $|\eta_i| = d(g'_i - g_i) \ge \nu(g'_i - g_i) > d(g_i)$. Let $f_1, \dots, f_r \in \mathbb{F}$, not all $0$, and put $\mu = \min_i(\nu(f_i) + d(g_i))$. Then $|\sum_if_i\,dg_i| = \mu$, and $|\sum_if_i\eta_i| \ge \min_{f_i \ne 0}(\nu(f_i) + |\eta_i|) > \mu$. So $|\sum_if_i\,dg'_i| = \mu = \min_i(\nu(f_i) + d(g'_i))$, and the family $dg'_i$ is orthogonal. It has $r$ elements, so it has property 2, and it has property 3 because the distances did not change. For a class $C$ and $\lambda \ne 0$ we have $d(g'_\lambda) = d_C$ by the same computation as in Step 3, and $d(g'_\lambda - g_\lambda) \ge \nu(\sum_{i \in C}\lambda_i(g'_i - g_i)) > d_C$. So $g'_\lambda \parallel g_\lambda$ with $c = 1$. If $E$ is a dense subfield, choose $g'_i \in E$ with $\nu(g'_i - g_i) > d(g_i)$. $\square$

**Proposition 6.22.6 (the graded pieces).** Assume (A). For a real number $\gamma$ let $\Omega_{\ge\gamma}$ and $\Omega_{>\gamma}$ be the sets of the forms $\omega$ with $|\omega| \ge \gamma$ and with $|\omega| > \gamma$, let $V_\gamma = \Omega_{\ge\gamma}/\Omega_{>\gamma}$, and let $E_\gamma \subseteq V_\gamma$ be the set of the classes $[ds]$ of the forms $ds$ with $d(s) \ge \gamma$. These sets are $\kappa$-vector spaces.

1. Let $\gamma$ be a real number. For $s \notin \mathbb{F}^p$ with $d(s) \in \gamma + \Gamma$ choose $b \in \mathbb{F}^\times$ with $p\nu(b) = \gamma - d(s)$. The map that sends the direction of $s$ to the line $\kappa[b^p\,ds]$ is well defined, and it is a bijection from the set of the directions whose distances lie in $\gamma + \Gamma$ to the set $\mathbb{P}(E_\gamma)$ of the lines of $E_\gamma$.
2. Let $g_1, \dots, g_r$ be a distance basis. Then $E_\gamma \ne 0$ if and only if $\gamma \in d_C + \Gamma$ for a class $C$. In this case, for $c_C \in \mathbb{F}^\times$ with $p\nu(c_C) = \gamma - d_C$, the classes $[c_C^p\,dg_i]$ with $i \in C$ are a basis of the $\kappa$-space $E_\gamma$.

So the number of the classes and the sizes $|C| = \dim_\kappa E_{d_C}$ of the classes do not depend on the choice of the distance basis.

Status: a result of this project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It replaces a remark of an earlier form of the section, whose proof had a gap that a first check found. No outside expert has read it.

This statement is not in Lean.

*Proof.* For $\lambda \in \kappa^\times$ we have $|\lambda\omega| = |\omega|$, so $\Omega_{\ge\gamma}$ and $\Omega_{>\gamma}$ are $\kappa$-spaces by Proposition 6.19.3, part 1, and so is $V_\gamma$. The form $ds$ lies in $\Omega_{\ge\gamma}$ if and only if $d(s) \ge \gamma$. For $\lambda = \mu^p \in \kappa$ the form $\lambda\,ds$ is the differential of $\mu^ps$, and the distance $d(\mu^ps)$ is $d(s)$ if $\mu \ne 0$. The form $ds + ds'$ is the differential of $s + s'$, and $d(s + s') \ge \min(d(s), d(s'))$. So $E_\gamma$ is a $\kappa$-subspace.

(1) The element $b$ exists because $\Gamma = p\Gamma$. The form $b^p\,ds$ is the differential of $b^ps$, and it has the norm $p\nu(b) + d(s) = \gamma$, so its class is a nonzero element of $E_\gamma$. Well defined: let $b'$ be another choice. Then $\nu(b'/b) = 0$, and $(b'/b)^p = \rho + v$ with $\rho \in \kappa^\times$ and $\nu(v) > 0$, as in Step 3 above. So $[b'^p\,ds] = \rho[b^p\,ds]$. Let $s' \parallel s$, with $d(s' - c^ps) > d(s')$, and let $p\nu(b') = \gamma - d(s')$. Then $|b'^p\,ds' - (b'c)^p\,ds| > p\nu(b') + d(s') = \gamma$, so $[b'^p\,ds'] = [(b'c)^p\,ds]$. By Lemma 6.22.2, part 1, $p\nu(b'c) = \gamma - d(s') + d(s') - d(s) = \gamma - d(s)$, so $b'c$ is a choice of $b$ for $s$. So the line depends only on the direction. Injective: let $s, s'$ give the same line, with the choices $b$ and $b'$. Then $[b'^p\,ds'] = \rho[b^p\,ds]$ with $\rho \in \kappa^\times$, and $\rho = \sigma^p$ with $\sigma \in \kappa^\times$. So $|b'^p\,ds' - (\sigma b)^p\,ds| > \gamma$. Divide by $b'^p$: $d(s' - (\sigma b/b')^ps) > \gamma - p\nu(b') = d(s')$, so $s' \parallel s$. Onto: a nonzero element of $E_\gamma$ is $[ds]$ with $d(s) \ge \gamma$ and $|ds| \le \gamma$, so $d(s) = \gamma$ and $s \notin \mathbb{F}^p$. Then $b = 1$ is a choice, and the direction of $s$ goes to the line of $[ds]$.

(2) If $E_\gamma \ne 0$, part 1 gives $s$ with $d(s) = \gamma$, and Theorem 6.22.5, part 2, gives $\gamma \in d_C + p\Gamma = d_C + \Gamma$ for a class $C$. Conversely let $\gamma = d_C + p\nu(c_C)$. The forms $c_C^p\,dg_i$, $i \in C$, are the differentials of the elements $c_C^pg_i$, and they have the norm $\gamma$, so their classes lie in $E_\gamma$. They are independent: if $\lambda_i \in \kappa$, not all $0$, then $|\sum_{i \in C}\lambda_ic_C^p\,dg_i| = p\nu(c_C) + d_C = \gamma$ by property 1, so the class of the sum is not $0$. They span: let $[ds] \ne 0$ in $E_\gamma$, so $d(s) = \gamma$ as in part 1. Theorem 6.22.5, part 2, gives a class $C'$, $\lambda \in \kappa^{C'}$ and $c$ with $|ds - c^p\,dg_\lambda| > \gamma$ and $\gamma = p\nu(c) + d_{C'}$. Then $d_{C'} - d_C \in \Gamma$, so $C' = C$ and $\nu(c) = \nu(c_C)$. Write $(c/c_C)^p = \rho + v$ with $\rho \in \kappa^\times$ and $\nu(v) > 0$. Then $[ds] = [c^p\,dg_\lambda] = \sum_{i \in C}\rho\lambda_i[c_C^p\,dg_i]$. The last sentence follows, because $E_\gamma$ is defined without a distance basis, and $E_\gamma$ and $E_{\gamma'}$ are isomorphic by the multiplication by $b^p$ when $\gamma' = \gamma + p\nu(b)$. $\square$

**Corollary 6.22.7 ((UP) by finitely many families).** Let $k$ be algebraically closed, let $\mathbb{F}$ be a rational complete field of the analytic regime with $\Gamma = p\Gamma$, and let $g_1, \dots, g_r$ be a distance basis. Then $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ if and only if $g_\lambda \in \mathcal{S}$ for each class $C$ and each $\lambda \in k^C \setminus \{0\}$. By Theorem 6.22.5, part 4, the $g_i$ can be taken in $k(T, X)$ for a rational coordinate system $(T, X)$.

Status: a consequence of Theorem 6.22.5 and Lemma 6.22.2, with their status. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* The field satisfies (A) with $\kappa = k$. Each $g_\lambda$ with $\lambda \ne 0$ lies in $\mathbb{F} \setminus \mathbb{F}^p$ by Theorem 6.22.5, part 2. Conversely, each $s \in \mathbb{F} \setminus \mathbb{F}^p$ has the direction of some $g_\lambda$ by Theorem 6.22.5, part 2, and $s \in \mathcal{S}$ if $g_\lambda \in \mathcal{S}$ by Lemma 6.22.2, part 3. $\square$

**Corollary 6.22.8 (the set of the directions).** Assume (A), and let $g_1, \dots, g_r$ be a distance basis. The map that sends $(C, \kappa^\times\lambda)$ to the direction of $g_\lambda$ is a bijection from the disjoint union of the projective spaces $\mathbb{P}(\kappa^C)$ over the classes $C$ to the set of the directions of $\mathbb{F}$. The sum of the numbers $|C|$ over the classes is $r \le N$.

Status: a consequence of Theorem 6.22.5 and Lemma 6.22.2. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs.

This statement is not in Lean.

*Proof.* Well defined: let $\lambda' = \rho\lambda$ with $\rho \in \kappa^\times$, and write $\rho = \sigma^p$ with $\sigma \in \kappa^\times$. Then $g_{\lambda'} = \sigma^pg_\lambda$, so $d(g_{\lambda'} - \sigma^pg_\lambda) = \infty$ and $g_{\lambda'} \parallel g_\lambda$. Onto: Theorem 6.22.5, part 2. Injective: let $g_\lambda \parallel g_{\lambda'}$. The element $s = g_\lambda$ has the direction of $g_\lambda$ and of $g_{\lambda'}$, so Theorem 6.22.5, part 3, gives the same class and $\lambda' \in \kappa^\times\lambda$. The classes are a partition of $\{1, \dots, r\}$. $\square$

**Remark 6.22.9 (the number of the classes).** Assume (A).

1. The distances $d(s)$, $s \notin \mathbb{F}^p$, lie in the cosets $d_C + \Gamma$ (Theorem 6.22.5, part 2). So they lie in at most as many cosets of $\Gamma$ as there are classes, and this number is at most $r \le N$. Under (A) this is a sharper form of Theorem 6.19.5, part 1.
2. $r = N$ if and only if $\mathbb{F}$ has a $p$-basis with orthogonal differentials. Indeed, if $r = N$, the differentials of a distance basis are linearly independent, so by (K4) the distance basis is a $p$-independent family of $N$ elements, that is, a $p$-basis. Conversely, a $p$-basis with orthogonal differentials is a family of $N$ elements with orthogonal differentials, so $r \ge N$.
3. So if $r < N$, no $p$-basis of $\mathbb{F}$ has orthogonal differentials, and the directions are the disjoint union of the spaces $\mathbb{P}(\kappa^C)$ with $\sum_C|C| = r < N$. We do not know whether this case occurs (Problem 6.22.22).
4. Without $\Gamma = p\Gamma$ Lemma 6.22.3 fails, and the coefficients in Step 2 of the proof of Theorem 6.22.5 are not $p$-th powers up to a unit. We do not treat this case (Problem 6.22.25).

Status: a remark. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is a consequence of Theorem 6.22.5, Lemma 6.22.3, (K4) and Theorem 6.19.5, with their status.

This statement is not in Lean.

### The criterion

Let $\zeta = (\zeta_0, \dots, \zeta_n)$ be a $p$-basis of $\mathbb{F}$ with the dual derivations $D_0, \dots, D_n$, and put $\delta_i = d(\zeta_i)$. These numbers are real by (D1). We say that $\zeta$ *has orthogonal differentials* if the family $d\zeta_0, \dots, d\zeta_n$ is orthogonal. For the base field of Section 6.19 and the $p$-basis $(t, x)$ this is Proposition 6.19.22, part 2.

**Lemma 6.22.10 (the test).** These conditions are equivalent.

- (a) $\zeta$ has orthogonal differentials: $|\sum_if_i\,d\zeta_i| = \min_i(\nu(f_i) + \delta_i)$ for all $f_0, \dots, f_n \in \mathbb{F}$.
- (b) $d(g) = \min_i(\nu(D_ig) + \delta_i)$ for each $g \in \mathbb{F}$.
- (c) $\nu(D_ih) \ge \nu(h) - \delta_i$ for each $i$ and each $h \in \mathbb{F}^\times$, that is, $|D_i| \ge -\delta_i$.

Status: a result of this project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The condition (a) and the implications that contain it repair a gap that a first check of an earlier form found, where the word orthogonal was used for (b) only. No outside expert has read it.

This statement is not in Lean.

*Proof.* (a) implies (b). By (K2), $dg = \sum_iD_i(g)\,d\zeta_i$, and $d(g) = |dg|$ by Proposition 6.19.3, part 3. Apply (a) with $f_i = D_i(g)$.

(b) implies (c). Let $h \ne 0$. By (b), $\nu(D_ih) + \delta_i \ge d(h) \ge \nu(h - 0^p) = \nu(h)$. If $h \in \mathbb{F}^p$, then $D_ih = 0$, and the inequality holds too.

(c) implies (b). Let $g \in \mathbb{F}$ and $f \in \mathbb{F}$ with $h = g - f^p \ne 0$. Then $D_ih = D_ig$, and (c) gives $\nu(h) \le \nu(D_ig) + \delta_i$ for each $i$. So $d(g) \le \min_i(\nu(D_ig) + \delta_i)$. For $g \in \mathbb{F}^p$ both sides are $\infty$. For the other inequality let $g \notin \mathbb{F}^p$. By Proposition 6.19.3, parts 1 and 3, $d(g) = |\sum_iD_i(g)\,d\zeta_i| \ge \min_i(\nu(D_ig) + |d\zeta_i|) = \min_i(\nu(D_ig) + \delta_i)$.

(c) implies (a). Let $\omega = \sum_if_i\,d\zeta_i$. By Proposition 6.19.3, parts 1 and 3, $|\omega| \ge \min_i(\nu(f_i) + \delta_i)$. Let $j$ be an index with $f_j \ne 0$. Then $D_j(\omega) = f_j$ by (K2), $D_j \ne 0$, and Definition 6.19.2 gives $|\omega| \le \nu(D_j(\omega)) - |D_j| \le \nu(f_j) + \delta_j$ by (c). So $|\omega| \le \min_i(\nu(f_i) + \delta_i)$. For $\omega = 0$ both sides are $\infty$. $\square$

**Theorem 6.22.11 (equal distances in each coset).** Let $k$ be algebraically closed, and let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime with $\Gamma = p\Gamma$. Let $\zeta = (T, X_1, \dots, X_m)$ be a rational coordinate system with the dual derivations $D_0, \dots, D_m$ and the distances $\delta_i = d(\zeta_i)$. Assume that $\zeta$ satisfies the conditions of Lemma 6.22.10, and that $\delta_i = \delta_j$ whenever $\delta_i - \delta_j \in \Gamma$.

1. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and let $I$ be the set of the indices $i$ with $\nu(D_is) + \delta_i = d(s)$. Then the numbers $\delta_i$, $i \in I$, are equal to one number $\delta$. Take $c \in \mathbb{F}^\times$ with $p\nu(c) = d(s) - \delta$, and for $i \in I$ let $\lambda_i \in k^\times$ be the element with $\nu(D_is - c^p\lambda_i) > p\nu(c)$. Put $g = \sum_{i \in I}\lambda_i\zeta_i$. Then $g \notin \mathbb{F}^p$, $d(g) = \delta$, $d(s - c^pg) > d(s)$, and $s \parallel g$.
2. The element $g$ lies in $\mathcal{S}$. So $s \in \mathcal{S}$, and $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$.

Status: a result of this project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. No outside expert has read it, and it is not in a journal. It depends on Lemma 6.22.10, and so on Proposition 6.19.3; on Corollary 6.15.5, and so on Theorem 6.15.3; on Proposition 6.11.11, parts 3 and 4; on Remark 6.12.5, part 2; and on Lemma 6.11.9, part 1.

This statement is not in Lean.

*Proof.* By Lemma 6.11.9, part 1, $\zeta$ is a $p$-basis, so the dual derivations exist, and $N = m + 1$.

(1) By (b), $d(s) = \min_i(\nu(D_is) + \delta_i)$, and $d(s)$ is real by (D1). So $I$ is not empty. For $i, j \in I$ we have $\delta_i - \delta_j = \nu(D_js) - \nu(D_is) \in \Gamma$, so $\delta_i = \delta_j$ by the assumption. Call this number $\delta$. Then $\nu(D_is) = d(s) - \delta \in \Gamma$ for $i \in I$, and $c$ exists because $\Gamma = p\Gamma$. The element $D_is/c^p$ has the value $0$, so $\lambda_i$ exists, and $\lambda_i \ne 0$. Since $\lambda_i \in k = k^p \subseteq \mathbb{F}^p$, each $D_j$ is $0$ on $c^p$ and on $\lambda_i$, so $D_j(c^pg) = c^p\lambda_j$ for $j \in I$ and $D_j(c^pg) = 0$ for $j \notin I$. Put $h = s - c^pg$. For $j \in I$ we get $\nu(D_jh) = \nu(D_js - c^p\lambda_j) > p\nu(c) = d(s) - \delta_j$. For $j \notin I$ we get $\nu(D_jh) = \nu(D_js) > d(s) - \delta_j$. By (b), $d(h) > d(s)$. By (b) again, $d(g) = \min_{i \in I}(\nu(\lambda_i) + \delta_i) = \delta$, a real number, so $g \notin \mathbb{F}^p$. So $s \parallel g$.

(2) First case: $0 \in I$. Then $g = \lambda_0T + \sum_{i \in I, i \ge 1}\lambda_iX_i$ with $\lambda_0 \ne 0$, so $k(g, X) = k(T, X)$. By Remark 6.12.5, part 2, $(g, X)$ is a rational coordinate system, and $g \in \mathcal{S}$ by Proposition 6.11.11, part 4. Second case: $0 \notin I$. Then $g = \sum_{i \in I}\lambda_iX_i$. The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$, so they are pairwise different. Let $j_1 \in I$ be the index with the least value $\nu(X_{j_1})$ among the indices of $I$. Then $\nu(g) = \nu(X_{j_1})$, because $\nu(\lambda_i) = 0$. Let $X'$ be the family $X$ with $X_{j_1}$ replaced by $g$. Then $k(T, X') = k(T, X)$, because $\lambda_{j_1} \ne 0$, and $\nu(X'_i) = \nu(X_i)$ for each $i$. By Remark 6.12.5, part 2, $(T, X')$ is a rational coordinate system, and $g \in \mathcal{S}$ by Proposition 6.11.11, part 4. In both cases Lemma 6.22.2, part 3, and part 1 give $s \in \mathcal{S}$. $\square$

**Remark 6.22.12 (special cases and the inversion of a coordinate).** Let $\mathbb{F}$ and $\zeta$ be as in Theorem 6.22.11, but without the conditions of Lemma 6.22.10 and without the assumption on the $\delta_i$, unless we say otherwise.

1. Let the numbers $\delta_0, \dots, \delta_m$ lie in pairwise different cosets of $\Gamma$. By Lemma 6.19.4, applied to $\Omega_{\mathbb{F}}$ with the norm of Proposition 6.19.3, the differentials $d\zeta_i$ are orthogonal, and the assumption on the $\delta_i$ holds because no difference $\delta_i - \delta_j$ with $i \ne j$ lies in $\Gamma$. So Theorem 6.22.11 applies. Here $I$ has one element $i$, and $s \parallel \zeta_i$. So the case of pairwise different cosets is a special case of Theorem 6.22.11.
2. Let $\zeta$ satisfy the conditions of Lemma 6.22.10 and the assumption of Theorem 6.22.11. Then $\zeta$ is a distance basis: its differentials are orthogonal, it has $N = m + 1$ elements, and property 3 is the assumption. Its classes are the sets of the indices with the same $\delta_i$, and part 1 of Theorem 6.22.11 is Theorem 6.22.5, part 2, for this basis, with explicit $c$ and $\lambda$. If all $\delta_i$ are equal, there is one class, and by Corollary 6.22.8 the directions of $\mathbb{F}$ are the points of $\mathbb{P}^m(k)$.
3. Let $0 \le i \le m$, and let $\zeta'$ be the family $\zeta$ with $\zeta_i$ replaced by $\zeta_i^{-1}$. Then $k(\zeta') = k(\zeta)$, and the values of the $X$-part of $\zeta'$ are the values $\nu(X_j)$ up to the sign of one of them, so they are linearly independent over $\mathbb{Q}$. By Remark 6.12.5, part 2, $\zeta'$ is a rational coordinate system. Its dual derivations are the $D_j$ with $j \ne i$ and $-\zeta_i^2D_i$. Indeed, $D_j(\zeta_i^{-1}) = -\zeta_i^{-2}D_j(\zeta_i) = 0$ for $j \ne i$, $-\zeta_i^2D_i(\zeta_i^{-1}) = 1$, and $-\zeta_i^2D_i(\zeta_l) = 0$ for $l \ne i$. The distance $d(\zeta_i^{-1})$ and the bound of $-\zeta_i^2D_i$ can differ from $\delta_i$ and from the bound of $D_i$. For the base field of Section 6.19 the system $(t, x)$ has orthogonal differentials with the distances $0$ and $2$, which differ by a nonzero element of $\Gamma_0$, so Theorem 6.22.11 does not apply to it. The system $(t, x^{-1})$ has the distances $0$ and $0$, and the theorem applies (Corollary 6.22.21).

Status: a remark. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. Part 3 is elementary.

This statement is not in Lean.

### A field of rational rank m with equal distances

In this subsection $k$ is algebraically closed of characteristic $p$, and $m \ge 2$. Choose real numbers
$$1 = w_1 < w_2 < \dots < w_m < p$$
that are linearly independent over $\mathbb{Q}$. For example, let $\theta = 2^{1/m} - 1$. The polynomial $X^m - 2$ is irreducible over $\mathbb{Q}$, so $1, \theta, \dots, \theta^{m-1}$ are linearly independent over $\mathbb{Q}$, and $0 < \theta < 1$. Then $w_1 = 1$ and $w_i = 1 + \theta^{m+1-i}$ for $2 \le i \le m$ are such numbers, with $w_m = 1 + \theta < 2 \le p$.

Let $G = \sum_i\mathbb{Q}w_i \subseteq \mathbb{R}$ and $H = k((y^G))$ with $\nu(w) = \min\operatorname{supp}(w)$, as in Lemma 6.10.1. The field $H$ is complete, and it is perfect by Lemma 6.10.1, part 3, because $k$ is perfect and $G = pG$. Put $x_i = y^{w_i}$, and let $M = \Sigma_\emptyset$ be the field of Lemma 6.10.1, part 4, for $\gamma_i = w_i$. It is closed in $H$, it is the closure of $k(x_1, \dots, x_m)$, and its value group is $\Gamma_M = \bigoplus_i\mathbb{Z}w_i$ (Lemma 6.2.6, part 2). The letter $y$ is the variable of $H$, and not a spectator coordinate of Section 6.16.

The exponents. Each integer $r \ge 1$ is $r = ml + 1 - i$ with unique integers $l \ge 1$ and $1 \le i \le m$. Put
$$e_r = e_{ml+1-i} = -w_i/p^l.$$
In the block $l$ the indices $r = ml, ml - 1, \dots, ml - m + 1$ belong to $i = 1, 2, \dots, m$, so $e_r$ increases with $r$ in each block, because the $w_i$ increase. The last element of the block $l$ is $e_{ml} = -1/p^l$, and the first element of the block $l + 1$ is $e_{ml+1} = -w_m/p^{l+1} > -1/p^l$, because $w_m < p$. So $e_1 < e_2 < \dots < 0$, $e_r \to 0$, and $e_{r+m} = e_r/p$. For $a \ge 0$ and $r = ml + 1 - i$ we have $p^ae_r = -p^{a-l}w_i$ if $a \ge l$, and $p^ae_r = e_{r-ma}$ if $a < l$.

The element $T$. Let $(a_r)_{r \ge 1}$ be a sequence in $k$, and put
$$T = \sum_{r \ge 1}a_ry^{e_r} \in H, \qquad F = \text{the closure of } k(x_1, \dots, x_m, T) \text{ in } H.$$
The support of $T$ lies in an increasing sequence, so it is well ordered, and $T \in H$. The field $F$ is closed in $H$ and contains $k(x)$, so it contains $M$, and $M(T)$ is dense in $F$. For $a \ge 0$ and $r \ge 1$ put
$$P_a = \sum_{l=1}^a\sum_{i=1}^ma_{ml+1-i}^{p^a}x_i^{-p^{a-l}} \in k[x_1^{-1}, \dots, x_m^{-1}], \qquad b_{r,a} = a_{r+ma}^{p^a}, \qquad W_a = \sum_{r \ge 1}b_{r,a}y^{e_r}.$$
So $P_0 = 0$ and $W_0 = T$. For $n \ge 0$ let $B_n$ be the $n \times n$ matrix $(b_{r,a})$ with the rows $r = 1, \dots, n$ and the columns $a = 0, \dots, n - 1$, so $\det B_0 = 1$ and $\det B_1 = a_1$. The condition on the sequence is
$$(\mathrm{G}_T) \qquad \det B_n \ne 0 \quad \text{for each } n \ge 1.$$
For $m = 1$ the element $T$ has the form $\omega(a)$ of Section 6.10, and the matrix $B_n$ is the matrix $A_n(a)$ of Definition 6.10.9, so for $m = 1$ the condition $(\mathrm{G}_T)$ would be the hypothesis (G). This subsection uses only $m \ge 2$.

**Lemma 6.22.13 (the powers of T and the condition).**

1. $T^{p^a} = P_a + W_a$ for each $a \ge 0$.
2. For $n \ge 1$ the index $(m + 1)n - m$ is the largest index $r + ma$ of an entry $b_{r,a}$ of $B_n$, and it occurs only at the entry $b_{n,n-1}$. So $\det B_n = a_{(m+1)n-m}^{p^{n-1}}\det B_{n-1} + Q_n$, where $Q_n$ is a polynomial in the $a_r$ with $r < (m + 1)n - m$.
3. There is a sequence $(a_r)$ in $k$ with $(\mathrm{G}_T)$. The terms $a_r$ with $r$ not of the form $(m + 1)n - m$ can be chosen freely, and the term $a_{(m+1)n-m}$ must avoid at most one value.

Status: elementary. The form for each $m \ge 2$ had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* (1) By Lemma 6.10.1, part 3, $T^{p^a} = \sum_ra_r^{p^a}y^{p^ae_r}$. For $r = ml + 1 - i$ with $l \le a$ we have $y^{p^ae_r} = x_i^{-p^{a-l}}$, and these terms give $P_a$. For $l > a$ we have $r > ma$, and $p^ae_r = e_{r-ma}$. With $r' = r - ma$ these terms give $\sum_{r' \ge 1}a_{r'+ma}^{p^a}y^{e_{r'}} = W_a$.

(2) The entries of $B_n$ have $r \le n$ and $a \le n - 1$, so $r + ma \le n + m(n - 1) = (m + 1)n - m$, with equality only for $r = n$ and $a = n - 1$. Expand the determinant along the last row. The entry $b_{n,n-1} = a_{(m+1)n-m}^{p^{n-1}}$ sits in the last column, and its minor is $\det B_{n-1}$. All other entries of $B_n$ contain only $a_r$ with $r < (m + 1)n - m$.

(3) Choose the $a_r$ in the order of the index $r$. At the index $(m + 1)n - m$ all other entries of $B_n$ are chosen, and $\det B_{n-1} \ne 0$ by induction, where $\det B_0 = 1$. The equation $a^{p^{n-1}}\det B_{n-1} + Q_n = 0$ has at most one solution $a \in k$, because the Frobenius map of $k$ is injective. Since $k$ is infinite, we can choose $a_{(m+1)n-m}$ outside this solution. Then $\det B_n \ne 0$. $\square$

From now on we assume $(\mathrm{G}_T)$.

**Lemma 6.22.14 (the key polynomials).** Let $j \ge 1$.

1. There is exactly one $\lambda^{(j)} = (\lambda_0, \dots, \lambda_{j-1}) \in k^j$ with $\lambda_{j-1} = 1$ and $\sum_{a=0}^{j-1}\lambda_ab_{r,a} = 0$ for $1 \le r \le j - 1$.
2. Put $\psi_j = \sum_{a=0}^{j-1}\lambda_a(X^{p^a} - P_a) \in M[X]$. Then $\psi_j$ is monic of degree $p^{j-1}$, and $\psi_1 = X$.
3. $\psi_j(T) = \sum_{r \ge j}u_{r}^{(j)}y^{e_r}$ with $u_r^{(j)} = \sum_a\lambda_ab_{r,a}$ and $u_j^{(j)} = \det B_j/\det B_{j-1} \ne 0$. So $\nu(\psi_j(T)) = e_j$.

Status: elementary. The form for each $m \ge 2$ had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* (1) For $j = 1$ there is no equation, and $\lambda^{(1)} = (1)$. For $j \ge 2$ the equations say $B_{j-1}(\lambda_0, \dots, \lambda_{j-2})^{\mathsf{T}} = -(b_{1,j-1}, \dots, b_{j-1,j-1})^{\mathsf{T}}$, and $\det B_{j-1} \ne 0$.

(2) The coefficients $\lambda_a$ lie in $k$, and $P_a \in M$. The term with $a = j - 1$ has the degree $p^{j-1}$, and the coefficient of $X^{p^{j-1}}$ is $\lambda_{j-1} = 1$; the other terms have smaller degrees. Also $\psi_1 = X - P_0 = X$.

(3) By Lemma 6.22.13, part 1, $\psi_j(T) = \sum_a\lambda_aW_a = \sum_{r \ge 1}u_r^{(j)}y^{e_r}$, and $u_r^{(j)} = 0$ for $r < j$ by part 1. Put $u = u_j^{(j)}$. Then $B_j(\lambda_0, \dots, \lambda_{j-1})^{\mathsf{T}} = (0, \dots, 0, u)^{\mathsf{T}}$. By Cramer's rule, $\lambda_{j-1}$ is the determinant of $B_j$ with the last column replaced by $(0, \dots, 0, u)^{\mathsf{T}}$, divided by $\det B_j$. Expand along the last column: $1 = \lambda_{j-1} = u\det B_{j-1}/\det B_j$. So $u = \det B_j/\det B_{j-1} \ne 0$, and $\nu(\psi_j(T)) = e_j$. $\square$

**Lemma 6.22.15 (the digits and the minimum formula).** Let $n \ge 1$.

1. Let $\alpha, \beta \in \{0, \dots, p - 1\}^n$ with $\sum_{j=1}^n(\alpha_j - \beta_j)e_j \in \Gamma_M$. Then $\alpha = \beta$.
2. For $\alpha \in \{0, \dots, p - 1\}^n$ put $\psi^\alpha = \prod_{j=1}^n\psi_j^{\alpha_j}$. These $p^n$ polynomials are a basis of the $M$-space of the polynomials in $M[X]$ of degree less than $p^n$. For $b_\alpha \in M$
$$\nu\Bigl(\sum_\alpha b_\alpha\psi^\alpha(T)\Bigr) = \min_\alpha\Bigl(\nu(b_\alpha) + \sum_j\alpha_je_j\Bigr).$$

Status: elementary. The form for each $m \ge 2$ had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* (1) For $j = ml + 1 - i \le n$ put $c_{i,l} = \alpha_j - \beta_j$, and put $c_{i,l} = 0$ for $j > n$. Then $\sum_j(\alpha_j - \beta_j)e_j = -\sum_iq_iw_i$ with $q_i = \sum_{l \ge 1}c_{i,l}p^{-l} \in \mathbb{Q}$. The $w_i$ are linearly independent over $\mathbb{Q}$, so this element lies in $\bigoplus_i\mathbb{Z}w_i$ only if each $q_i$ is an integer. Assume that some $c_{i,l} \ne 0$, and let $L \ge 1$ be the largest $l$ with $c_{i,l} \ne 0$ for this $i$. Then $p^Lq_i = \sum_{l \le L}c_{i,l}p^{L-l} \equiv c_{i,L} \pmod p$, and $p^Lq_i \in p\mathbb{Z}$. So $p$ divides $c_{i,L}$. But $0 < |c_{i,L}| \le p - 1$. So all $c_{i,l}$ are $0$, and $\alpha = \beta$.

(2) The degree of $\psi^\alpha$ is $\sum_j\alpha_jp^{j-1}$, and these numbers are the integers $0, \dots, p^n - 1$, each one time, by the expansion in base $p$. Monic polynomials of the degrees $0, \dots, p^n - 1$ are a basis. By Lemma 6.22.14, part 3, $\nu(b_\alpha\psi^\alpha(T)) = \nu(b_\alpha) + \sum_j\alpha_je_j$. For $b_\alpha \ne 0$ this value lies in $\Gamma_M + \sum_j\alpha_je_j$. If two such values for $\alpha \ne \beta$ were equal, then $\sum_j(\alpha_j - \beta_j)e_j \in \Gamma_M$, against part 1. So the values of the nonzero terms are pairwise different, and the value of the sum is their minimum. $\square$

**Proposition 6.22.16 (the basic facts).**

1. The element $T$ is transcendental over $M$, and $x_1, \dots, x_m, T$ are algebraically independent over $k$.
2. $\Gamma_F = \bigoplus_i\mathbb{Z}[1/p]w_i$, so $\Gamma_F = p\Gamma_F$, and the residue field of $F$ is $k$.
3. There are derivations $\partial_T, \partial_1, \dots, \partial_m$ of $F$ with $\partial_TT = 1$, $\partial_Tx_i = 0$, $\partial_iT = 0$ and $\partial_ix_j = 1$ for $j = i$ and $0$ otherwise, and with
$$\nu(\partial_Th) \ge \nu(h), \qquad \nu(\partial_ih) \ge \nu(h) - 2w_i \qquad (h \in F^\times).$$
Also $\partial_T = 0$ on $M$, $\partial_T\psi_j(T) = \lambda_0^{(j)}$ and $\partial_i\psi_j(T) = \mu_{j,i}x_i^{-2}$ with $\mu_{j,i} = \sum_{a=1}^{j-1}\lambda_a^{(j)}a_{ma+1-i}^{p^a}$.
4. $(T, x_1, \dots, x_m)$ is a $p$-basis of $F$, and $[F : F^p] = p^{m+1}$.
5. $F$ is a rational complete field of rational rank $m$ of the analytic regime with the rational coordinate system $(T, x)$, and $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = 0$. So $F$ is in the open class.
6. $F$ is not isomorphic, as a valued field, to a field $\mathbb{F}_0\langle y\rangle$ of Definition 6.16.2.

Status: a result of this project. The form for each $m \ge 2$ had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it. It depends on Lemmas 6.10.1, 6.10.4, 6.10.5 and 6.10.6, with their status; Lemma 6.10.4 had no check by a second person.

This statement is not in Lean.

*Proof.* (1) The monomials in $x_1, \dots, x_m$ have the values $\sum_i\beta_iw_i$, which are pairwise different. So a nonzero polynomial in $k[x]$ has a finite value, and the $x_i$ are algebraically independent over $k$. Let $f \in M[X]$ be nonzero, of degree less than $p^n$. By Lemma 6.22.15, part 2, $f = \sum_\alpha b_\alpha\psi^\alpha$ with some $b_\alpha \ne 0$, and $\nu(f(T))$ is finite, so $f(T) \ne 0$. So $T$ is transcendental over $M$, and so over $k(x)$.

(2) By (F4), $F$ and its dense subfield $M(T)$ have the same value group and the same residue field. For a nonzero $f \in M[X]$ the value $\nu(f(T))$ lies in $\Gamma_M + \sum_j\mathbb{Z}e_j \subseteq \bigoplus_i\mathbb{Z}[1/p]w_i$ by Lemma 6.22.15, part 2. Conversely, $w_i \in \Gamma_M$, and $-w_i/p^l = e_{ml+1-i} = \nu(\psi_{ml+1-i}(T))$ by Lemma 6.22.14, part 3. So $\Gamma_{M(T)} = \bigoplus_i\mathbb{Z}[1/p]w_i$. The residue field lies between $k$ and the residue field $k$ of $H$.

(3) Let $\partial_i$ on $M$ be the derivation of Lemma 6.10.4, part 4, with $\gamma_i = w_i$. It maps $M$ to $M$, $\partial_ix_j = 1$ for $j = i$ and $0$ otherwise, $\nu(\partial_iw) \ge \nu(w) - w_i$, and on $k(x)$ it is $\partial/\partial x_i$. By part 1 and Lemma 6.10.4, part 2, with $K = M$, $N = H$ and $u = T$, the zero derivation of $M$ has an extension $\partial_T$ to $M(T)$ with $\partial_TT = 1$, and $\partial_i$ has an extension to $M(T)$ with $\partial_iT = 0$. For $f \in M[X]$ the lemma gives $\partial_T(f(T)) = f'(T)$ and $\partial_i(f(T)) = f^{\partial_i}(T)$, where $f^{\partial_i}$ is $f$ with $\partial_i$ applied to the coefficients. With the quotient rule, both maps send $M(T)$ to $M(T)$.

The values at $\psi_j(T)$. The derivative of $X^{p^a}$ is $0$ for $a \ge 1$, and $P_a \in M$, so $\psi_j' = \lambda_0^{(j)}$ and $\partial_T\psi_j(T) = \lambda_0^{(j)}$. Next, $\psi_j^{\partial_i} = -\sum_{a \ge 1}\lambda_a\partial_i(P_a)$, because $\partial_i(\lambda_a) = 0$ and $P_0 = 0$. In $P_a$ the term $a_{ml+1-i'}^{p^a}x_{i'}^{-p^{a-l}}$ has the derivative $0$ along $x_i$ unless $i' = i$ and $l = a$, and $\partial_i(x_i^{-1}) = -x_i^{-2}$. So $\partial_iP_a = -a_{ma+1-i}^{p^a}x_i^{-2}$, and $\partial_i\psi_j(T) = \mu_{j,i}x_i^{-2}$.

The bounds on $M[T]$. Let $h = f(T) \ne 0$ with $f \in M[X]$ of degree less than $p^n$, and write $h = \sum_\alpha b_\alpha\psi^\alpha(T)$. By Lemma 6.22.15, part 2, $\nu(h) = \min_\alpha(\nu(b_\alpha) + \sum_j\alpha_je_j)$. Let $\varepsilon_j$ be the $j$-th unit vector. By the product rule
$$\partial_Th = \sum_\alpha b_\alpha\sum_{j : \alpha_j \ge 1}\alpha_j\lambda_0^{(j)}\psi^{\alpha - \varepsilon_j}(T),$$
$$\partial_ih = \sum_\alpha\partial_i(b_\alpha)\psi^\alpha(T) + \sum_\alpha b_\alpha\sum_{j : \alpha_j \ge 1}\alpha_j\mu_{j,i}x_i^{-2}\psi^{\alpha - \varepsilon_j}(T).$$
The coefficients $\alpha_j$, $\lambda_0^{(j)}$ and $\mu_{j,i}$ have the value $0$ or $\infty$, and $-e_j > 0$. So each term of $\partial_Th$ has a value at least $\nu(b_\alpha) + \sum_l\alpha_le_l - e_j \ge \nu(h)$. The terms of the first sum of $\partial_ih$ have values at least $\nu(b_\alpha) - w_i + \sum_l\alpha_le_l \ge \nu(h) - 2w_i$, and the terms of the second sum have values at least $\nu(b_\alpha) - 2w_i + \sum_l\alpha_le_l - e_j \ge \nu(h) - 2w_i$. So $\nu(\partial_Th) \ge \nu(h)$ and $\nu(\partial_ih) \ge \nu(h) - 2w_i$ on $M[T]$.

The bounds on $M(T)$. Let $D$ be one of these maps with the bound $\nu(Dh) \ge \nu(h) - C$ on $M[T]$. For $h = f/g$ with $f, g \in M[T]$ and $f, g \ne 0$ we have $Dh = (gDf - fDg)/g^2$ by Lemma 6.10.4, part 1, and $\nu(Dh) \ge \nu(f) + \nu(g) - C - 2\nu(g) = \nu(h) - C$. Now Lemma 6.10.6, part 1, with $N = F$ and $E = M(T)$, gives the derivations $\partial_T$ and $\partial_i$ of $F$ with the same bounds.

(4) The field $E = k(x, T)$ satisfies $E = E^p(x, T)$, because $k = k^p$. By Lemma 6.10.5, $F = F^p(x, T)$. By Lemma 6.10.6, parts 2 and 3, $\partial_T$ is $0$ on the $x_j$ and $\partial_TT = 1$, so $T \notin F^p(x)$; and $\partial_i$ is $0$ on $T$ and on the $x_j$ with $j \ne i$, and $\partial_ix_i = 1$, so $x_i \notin F^p(T, x_j : j \ne i)$. So $(T, x)$ is a minimal family of generators of $F$ over $F^p$. It is $p$-independent: if $f_0\,dT + \sum_if_i\,dx_i = 0$ in $\Omega_F$, then the values at $\partial_T$ and at $\partial_i$ give $f_0 = 0$ and $f_i = 0$, so the differentials are linearly independent, and (K4) applies. So $(T, x)$ is a $p$-basis, and $[F : F^p] = p^{m+1}$.

(5) The field $F$ contains $k$, it is closed in the complete field $H$, so it is complete, and $\nu$ has rank one and is trivial on $k$. By part 2 its residue field is $k$ and its value group has the rational rank $m$. By part 1, $T, x$ are algebraically independent, the values $\nu(x_i) = w_i$ are linearly independent over $\mathbb{Q}$, and $k(T, x)$ is dense in $F$ by the definition of $F$. By part 4, $F$ is of the analytic regime. Since $\Gamma_F = p\Gamma_F$, $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = 0 < m$.

(6) In Definition 6.16.2 the set $J$ is not empty. By Proposition 6.16.4, part 5, the value group of a field $\mathbb{F}_0\langle y\rangle$ has $\dim_{\mathbb{F}_p}\Gamma/p\Gamma \ge |J| \ge 1$. An isomorphism of valued fields gives an isomorphism of the value groups, and $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = 0$. $\square$

**Proposition 6.22.17 (the distances).** We write $d = d_F$.

1. Let $(b_r)_{r \ge 1}$ be a sequence in $k$, put $S_b = \sum_{r \ge 1}b_ry^{e_r} \in H$, and let $n \ge 1$. There are $\lambda_0, \dots, \lambda_{n-1} \in k$ with $\nu(\sum_a\lambda_a(T^{p^a} - P_a) - S_b) \ge e_{n+1}$. So $\operatorname{dist}(S_b, F) \ge 0$.
2. $d(T) = 0$ and $d(x_i^{-1}) = 0$ for each $i$.
3. $d(x_i) = 2w_i$ for each $i$.
4. No distance $d(s)$ with $s \in F \setminus F^p$ is attained.

Status: a result of this project. The form for each $m \ge 2$ had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it.

This statement is not in Lean.

*Proof.* (1) Since $\det B_n \ne 0$, there are $\lambda_0, \dots, \lambda_{n-1} \in k$ with $\sum_a\lambda_ab_{r,a} = b_r$ for $1 \le r \le n$. By Lemma 6.22.13, part 1, $\sum_a\lambda_a(T^{p^a} - P_a) = \sum_a\lambda_aW_a = \sum_{r \ge 1}(\sum_a\lambda_ab_{r,a})y^{e_r}$. So the difference with $S_b$ has the support in $\{e_r : r \ge n + 1\}$, and its value is at least $e_{n+1}$. The element $\sum_a\lambda_a(T^{p^a} - P_a)$ lies in $k[x^{-1}, T] \subseteq F$, and $e_{n+1} \to 0$.

(2) Since $H$ is perfect, each $s \in F$ has a $p$-th root $s^{1/p} \in H$, and $\nu(s - f^p) = p\nu(s^{1/p} - f)$ for $f \in F$. So $d(s) = p\operatorname{dist}(s^{1/p}, F)$. By Lemma 6.10.1, part 3, $T^{1/p} = \sum_ra_r^{1/p}y^{e_r/p} = \sum_ra_r^{1/p}y^{e_{r+m}}$, which is $S_b$ with $b_r = 0$ for $r \le m$ and $b_r = a_{r-m}^{1/p}$ for $r > m$. Also $x_i^{-1/p} = y^{-w_i/p} = y^{e_{m+1-i}}$ is an $S_b$. By part 1, $d(T) \ge 0$ and $d(x_i^{-1}) \ge 0$. For the upper bounds let $f \in F$. The elements $T$ and $x_i^{\pm 1}$ are not in $F^p$, by Lemma 6.10.6, part 2, since $\partial_TT \ne 0$ and $\partial_ix_i^{\pm 1} \ne 0$. Put $h = T - f^p \ne 0$. Then $\partial_Th = 1$ by Lemma 6.10.6, part 2, and $0 = \nu(\partial_Th) \ge \nu(h)$. So $d(T) \le 0$. Put $h = x_i^{-1} - f^p$. Then $\partial_ih = -x_i^{-2}$, and $-2w_i \ge \nu(h) - 2w_i$, so $\nu(h) \le 0$ and $d(x_i^{-1}) \le 0$.

(3) For $h = x_i - f^p$ we get $\partial_ih = 1$ and $0 \ge \nu(h) - 2w_i$, so $d(x_i) \le 2w_i$. Let $0 < \varepsilon < w_i$. By part 2 there is $f \in F$ with $\eta = \nu(x_i^{-1} - f^p) > -\varepsilon > -w_i = \nu(x_i^{-1})$. So $\nu(f^p) = -w_i$, and $f \ne 0$. Then
$$x_i - f^{-p} = \frac{f^p - x_i^{-1}}{x_i^{-1}f^p}$$
has the value $\eta + 2w_i > 2w_i - \varepsilon$. So $d(x_i) \ge 2w_i$.

(4) The residue field $k$ is perfect and $\Gamma_F = p\Gamma_F$, so (E4) applies. $\square$

**Theorem 6.22.18 ((UP) for these fields).** Let $k$ be algebraically closed, let $m \ge 2$, and let $F$ be the field above, with $(\mathrm{G}_T)$. Put $\zeta = (T, x_1^{-1}, \dots, x_m^{-1})$.

1. $\zeta$ is a rational coordinate system and a $p$-basis of $F$. Its dual derivations are $D_0 = \partial_T$ and $D_i = -x_i^2\partial_i$ for $1 \le i \le m$. They satisfy $\nu(D_jh) \ge \nu(h)$ for each $j$ and each $h \in F^\times$, and $d(\zeta_j) = 0$ for each $j$. So $\zeta$ satisfies the conditions of Lemma 6.22.10 with $\delta_j = 0$.
2. For each $g \in F$
$$d(g) = \min\Bigl(\nu(\partial_Tg), \min_i\bigl(\nu(\partial_ig) + 2w_i\bigr)\Bigr).$$
3. $\mathcal{S} = F \setminus F^p$. More exactly, let $s \in F \setminus F^p$, take $c$ with $p\nu(c) = d(s)$, and let $\lambda_0, \dots, \lambda_m \in k$ be the elements with $\nu(\partial_Ts - c^p\lambda_0) > d(s)$ and $\nu(-x_i^2\partial_is - c^p\lambda_i) > d(s)$. Then $(\lambda_0, \dots, \lambda_m) \ne 0$, $d(s - c^p(\lambda_0T + \sum_i\lambda_ix_i^{-1})) > d(s)$, and $s \parallel \lambda_0T + \sum_i\lambda_ix_i^{-1}$.
4. $\zeta$ is a distance basis with one class, and the directions of $F$ are the points of $\mathbb{P}^m(k)$.

Status: a result of this project. For each $m \ge 2$ it had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Theorem 6.22.11 and Lemma 6.22.10, so on Proposition 6.19.3, Corollary 6.15.5, Proposition 6.11.11, parts 3 and 4, Remark 6.12.5, part 2, and Lemma 6.11.9, part 1, with their status.

This statement is not in Lean.

*Proof.* (1) We have $k(T, x^{-1}) = k(T, x)$, and the values $\nu(x_i^{-1}) = -w_i$ are linearly independent over $\mathbb{Q}$. By Proposition 6.22.16, part 5, and Remark 6.12.5, part 2, $\zeta$ is a rational coordinate system, and it is a $p$-basis by Lemma 6.11.9, part 1. The values of $\partial_T$ and of $-x_i^2\partial_i$ on $\zeta$ are $1$ at the member with the same index and $0$ at the others, as in Remark 6.22.12, part 3; so these are the dual derivations. By Proposition 6.22.16, part 3, $\nu(\partial_Th) \ge \nu(h)$ and $\nu(-x_i^2\partial_ih) = 2w_i + \nu(\partial_ih) \ge \nu(h)$. The distances are $0$ by Proposition 6.22.17, part 2. So (c) of Lemma 6.22.10 holds with $\delta_j = 0$, and so do (a) and (b).

(2) This is (b), because $\nu(-x_i^2\partial_ig) = \nu(\partial_ig) + 2w_i$.

(3) By Proposition 6.22.16, parts 2 and 5, $F$ is a rational complete field of the analytic regime with $\Gamma_F = p\Gamma_F$. All $\delta_j$ are $0$, so the assumption of Theorem 6.22.11 on the $\delta_j$ holds. The theorem gives $\mathcal{S} = F \setminus F^p$. In its notation $\delta = 0$ and $p\nu(c) = d(s)$, and the $\lambda_j$ with $j \in I$ are the $\lambda_j$ of the claim. For $j \notin I$ we have $\nu(D_js) > d(s) = p\nu(c)$, so the element $\lambda_j$ of the claim is $0$. So $\lambda_0T + \sum_i\lambda_ix_i^{-1}$ is the element $g$ of Theorem 6.22.11, part 1.

(4) Remark 6.22.12, part 2, and Corollary 6.22.8. $\square$

**Corollary 6.22.19 (the elements $T\psi_j(T)$).** Let $k$, $m$ and $F$ be as in Theorem 6.22.18. Let $j \ge 2$, and put
$$g_j = \lambda_0^{(j)}T - \sum_{i=1}^m\mu_{j,i}x_i^{-1}.$$
Assume that $(\lambda_0^{(j)}, \mu_{j,1}, \dots, \mu_{j,m}) \ne 0$. This holds for $j = 2$, because $\mu_{2,m} = a_1^p \ne 0$.

1. $\psi_j(T) - g_j \in F^p$, and $\psi_j(T) \notin F^p$.
2. $T\psi_j(T) \notin F^p$, $T\psi_j(T) \parallel g_j$, and $T\psi_j(T) \in \mathcal{S}$.
3. $d(\psi_j(T)) = 0$ and $d(T\psi_j(T)) = e_1$.

The proof of parts 1 and 2 below does not use Proposition 6.19.3.

Status: a result of this project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it.

This statement is not in Lean.

*Proof.* For $j = 2$ we have $\lambda^{(2)} = (\lambda_0, 1)$, so $\mu_{2,i} = a_{m+1-i}^p$, and $\mu_{2,m} = a_1^p \ne 0$ because $\det B_1 = a_1 \ne 0$.

(1) We have $\psi_j(T) = \lambda_0T + \sum_{a=1}^{j-1}\lambda_aT^{p^a} - \sum_{a=1}^{j-1}\lambda_aP_a$ with $\lambda_a = \lambda_a^{(j)} \in k = k^p$. The terms $\lambda_aT^{p^a}$ with $a \ge 1$ lie in $F^p$. In $P_a$ the terms with $l < a$ are $a_{ml+1-i}^{p^a}x_i^{-p^{a-l}}$, and they lie in $F^p$. The terms with $l = a$ are $a_{ma+1-i}^{p^a}x_i^{-1}$, and $\sum_{a=1}^{j-1}\lambda_aa_{ma+1-i}^{p^a} = \mu_{j,i}$. So $\psi_j(T) - g_j \in F^p$. The form $dg_j = \lambda_0\,d\zeta_0 - \sum_i\mu_{j,i}\,d\zeta_i$, with $\zeta_0 = T$ and $\zeta_i = x_i^{-1}$, is not $0$, because $\zeta$ is a $p$-basis, so its differentials are a basis by (K2). So $g_j \notin F^p$ by (K3), and $\psi_j(T) \notin F^p$.

(2) First, $d(\psi_j(T)) \le 0$. Let $f \in F$ and $h = \psi_j(T) - f^p$. If $\lambda_0 \ne 0$, then $\partial_Th = \lambda_0$ by Proposition 6.22.16, part 3, and $0 = \nu(\partial_Th) \ge \nu(h)$. If $\mu_{j,i} \ne 0$, then $\partial_ih = \mu_{j,i}x_i^{-2}$, and $-2w_i \ge \nu(h) - 2w_i$. In both cases $\nu(h) \le 0$. Next, $d(T) = 0$ by Proposition 6.22.17, part 2, and $e_1 - e_j < 0$, because $e_1 < e_j$. So there is $c \in F$ with $\nu(T - c^p) > e_1 - e_j$. Since $e_j < 0$, $e_1 - e_j > e_1 = \nu(T)$, so $\nu(c^p) = e_1$ and $c \ne 0$. Put $s_0 = c^p\psi_j(T)$ and $r = (T - c^p)\psi_j(T)$, so $T\psi_j(T) = s_0 + r$. Then $\nu(r) > e_1 - e_j + e_j = e_1$ by Lemma 6.22.14, part 3. Also $s_0 \notin F^p$ by part 1, and $d(s_0) = e_1 + d(\psi_j(T)) \le e_1$ by Lemma 6.16.17, part 2. So $d(r) \ge \nu(r) > d(s_0)$, and Corollary 6.15.5 gives $T\psi_j(T) \notin F^p$, $d(T\psi_j(T)) = d(s_0)$, and $T\psi_j(T) \in \mathcal{S}$ if and only if $s_0 \in \mathcal{S}$. Write $\psi_j(T) = g_j + b^p$ by part 1. Then $s_0 = c^pg_j + (cb)^p$, and $s_0 \in \mathcal{S}$ if and only if $g_j \in \mathcal{S}$ by Proposition 6.11.11, part 3. The element $g_j$ lies in $\mathcal{S}$ by the argument of the proof of Theorem 6.22.11, part 2, for the coordinate system $\zeta$, with the coefficients $\lambda_0$ and $-\mu_{j,i}$; it uses only Remark 6.12.5, part 2, and Proposition 6.11.11, part 4. So $T\psi_j(T) \in \mathcal{S}$. Finally, $T\psi_j(T) - c^pg_j = r + (cb)^p$, so $d(T\psi_j(T) - c^pg_j) = d(r) \ge \nu(r) > e_1 \ge d(T\psi_j(T))$, where $d(r + (cb)^p) = d(r)$ is the second claim of Lemma 6.16.17, part 2. So $T\psi_j(T) \parallel g_j$.

(3) Since $\psi_j(T) = g_j + b^p$, the second claim of Lemma 6.16.17, part 2, gives $d(\psi_j(T)) = d(g_j)$. By Theorem 6.22.18, part 2, $d(g_j) = \min(\nu(\lambda_0), \min_i(\nu(\mu_{j,i}x_i^{-2}) + 2w_i)) = 0$, because one of these coefficients in $k$ is not $0$. So $d(T\psi_j(T)) = d(s_0) = e_1 + 0 = e_1$. $\square$

### The rank m and the known cases

**Remark 6.22.20 (comparison with Section 6.12 and the known cases).** Let $F$ be a field of Theorem 6.22.18.

1. $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = 0 < m$. So Proposition 6.12.1, part 2, which needs $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = m$, does not apply to $F$, and $F$ is in the open class. This agrees with Corollary 6.12.2. The group $\Gamma_F = \bigoplus_i\mathbb{Z}[1/p]w_i$ is not finitely generated (part 2). For the rational coordinate system $(T, x)$ the group $\Gamma_x = \bigoplus_i\mathbb{Z}w_i$ gives $\Gamma_F/\Gamma_x \cong (\mathbb{Z}[1/p]/\mathbb{Z})^m$, a $p$-primary torsion group that is infinite (part 3).
2. By Corollary 6.12.2, part 1, (UP) for a given $m$ is the statement $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ for each field of the open class with this $m$. Theorem 6.22.18 proves this equality only for the fields $F$ of this section.
3. Problem 6.12.17 has a positive answer for the fields $F$ with $m \ge 3$, for each rational coordinate system $(T', X')$. Indeed, $(T', X')$ is a $p$-basis by Lemma 6.11.9, part 1, so the monomials $T'^{a_0}X'^{a}$ with all exponents less than $p$ are a basis of $F$ over $F^p$. An element $s \in k[T', X'] \setminus k[T'^p, X'^p]$ has a nonzero coefficient in $k[T'^p, X'^p] \subseteq F^p$ at a monomial other than $1$, so $s \notin F^p$, and $s \in \mathcal{S}$ by Theorem 6.22.18.
4. (UP) was known for $m = 1$ and $m = 2$ (Remark 6.11.14, part 2, through Theorem 3.48.7, which rests on the results of Cossart and Piltant and of Cossart, Jannsen and Saito). For $m = 1$ Corollary 6.13.10 gives another proof under the readings (G1) to (G4). So for $m = 2$ Theorem 6.22.18 is a new proof of a known case for the fields $F$. For $m \ge 3$ it is new for the fields $F$ only. It does not prove (UP) for any $m \ge 3$, because the fields $F$ are special: $\Gamma_F = p\Gamma_F$, and $F$ has a rational coordinate system with orthogonal differentials and equal distances.
5. The fields $\mathbb{F}_0\langle y\rangle$ with spectator coordinates of Section 6.16 have $\dim_{\mathbb{F}_p}\Gamma/p\Gamma \ge 1$ (Proposition 6.16.4, part 5). So $F$ is not such a field (Proposition 6.22.16, part 6), and the distance basis of this section does not apply to those fields, because their value group is not $p$-divisible.

Status: a remark. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is a consequence of the statements that it names, with their status.

This statement is not in Lean.

### The field of Theorem 6.10.15

Let $k$ be algebraically closed, and let $\mathbb{F}_0$ be the base field of Section 6.19, the closure in $H = k((x^{\mathbb{Q}}))$ of the field $k(x, t)$ of Theorem 6.10.15. By Section 6.19 it is a rational complete field of rational rank one of the analytic regime with the rational coordinate system $(t, x)$, $\Gamma_0 = \mathbb{Z}[1/p] = p\Gamma_0$, the residue field $k$ and $\nu(x) = 1$. The derivations $\bar D_t$ and $\bar D_x$ are those of Lemma 6.19.16, and they are the dual derivations of $(t, x)$ by Lemma 6.19.17.

**Corollary 6.22.21 ((UP) for the base field of Section 6.19).**

1. $(t, x^{-1})$ is a rational coordinate system of $\mathbb{F}_0$ with the dual derivations $\bar D_t$ and $-x^2\bar D_x$, and $d_0(t) = d_0(x^{-1}) = 0$.
2. $(t, x^{-1})$ satisfies the conditions of Lemma 6.22.10 with $\delta = (0, 0)$.
3. $\mathcal{S} = \mathbb{F}_0 \setminus \mathbb{F}_0^p$. Each $s \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has the direction of an element $\lambda_0t + \lambda_1x^{-1}$ with $(\lambda_0, \lambda_1) \in k^2 \setminus \{0\}$, and the directions of $\mathbb{F}_0$ are the points of $\mathbb{P}^1(k)$.

Status: a consequence of Theorem 6.19.19, Theorem 6.22.11, Lemma 6.22.10 and Remark 6.22.12, parts 2 and 3, with their status. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it. It is a new proof of a known case: (UP) for $m = 1$ is known (Remark 6.11.14, part 2, and Corollary 6.13.10).

This statement is not in Lean.

*Proof.* (1) By Remark 6.22.12, part 3, with $i = 1$, $(t, x^{-1})$ is a rational coordinate system with the dual derivations $\bar D_t$ and $-x^2\bar D_x$. Section 6.19 gives $d_0(t) = 0$. The element $x^{-1}$ is not in $\mathbb{F}_0^p$, because $\bar D_x(x^{-1}) = -x^{-2} \ne 0$ and $\bar D_x$ is $0$ on $\mathbb{F}_0^p$. Theorem 6.19.19 gives $d_0(x^{-1}) = \min(\nu(\bar D_tx^{-1}), \nu(\bar D_xx^{-1}) + 2) = \min(\infty, -2 + 2) = 0$.

(2) For $g \notin \mathbb{F}_0^p$, Theorem 6.19.19 gives $d_0(g) = \min(\nu(\bar D_tg), \nu(\bar D_xg) + 2) = \min(\nu(\bar D_tg) + 0, \nu(-x^2\bar D_xg) + 0)$, because $\nu(x^2) = 2$. For $g \in \mathbb{F}_0^p$ both sides are $\infty$. This is (b) of Lemma 6.22.10. Condition (c) also follows directly from Lemma 6.19.16, part 1: $\nu(\bar D_th) \ge \nu(h)$ and $\nu(-x^2\bar D_xh) \ge 2 + \nu(h) - 2 = \nu(h)$.

(3) Theorem 6.22.11 applies with $m = 1$, because $\Gamma_0 = p\Gamma_0$ and both distances are $0$. It gives $\mathcal{S} = \mathbb{F}_0 \setminus \mathbb{F}_0^p$ and the element $\lambda_0t + \lambda_1x^{-1}$. The last claim is Remark 6.22.12, part 2. $\square$

### Problems

**Problem 6.22.22 (the length of a distance basis).** Let $k$ be algebraically closed, and let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime with $\Gamma = p\Gamma$. Is the length $r$ of a distance basis equal to $m + 1$? By Remark 6.22.9, part 2, this asks whether $\mathbb{F}$ has a $p$-basis with orthogonal differentials. The same question can be asked for each field with (A), with $N$ in place of $m + 1$.

Status: open.

This statement is not in Lean.

**Problem 6.22.23 (orthogonal coordinate systems).** Let $k$ be algebraically closed, let $m \ge 3$, and let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime with $\Gamma = p\Gamma$. Does $\mathbb{F}$ have a rational coordinate system with orthogonal differentials? Does it have one that satisfies the assumptions of Theorem 6.22.11? A positive answer to the second question for each such field would give $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ for each such field, so (UP) for the fields of the open class with $\Gamma = p\Gamma$. It would not give (UP) for the fields of the open class with $\Gamma \ne p\Gamma$.

Status: open.

This statement is not in Lean.

**Problem 6.22.24 (two distances in one coset).** Let $k$ be algebraically closed, and let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime with $\Gamma = p\Gamma$. Let $\zeta$ be a rational coordinate system with orthogonal differentials, and let $i \ne j$ be indices with $\delta_i - \delta_j \in \Gamma$ and $\delta_i \ne \delta_j$. Take $c$ with $p\nu(c) = \delta_i - \delta_j$. Decide whether $\zeta_i + \lambda c^p\zeta_j \in \mathcal{S}$ for each $\lambda \in k^\times$. This element has the distance $\delta_i$, and its direction is one of the directions of the class of $i$; the case is not covered by Theorem 6.22.11. If $i = 0$ and $c$ can be taken in $k(X)$, then $T' = T + \lambda c^pX_j$ satisfies $k(T', X) = k(T, X)$, so $(T', X)$ is a rational coordinate system by Remark 6.12.5, part 2, and $T' \in \mathcal{S}$ by Proposition 6.11.11, part 4. Remark 6.22.12, part 3, shows that an inversion of a coordinate can remove the case, as for the base field of Section 6.19. For $m = 1$ and $m = 2$ the answer is yes by Remark 6.11.14, part 2. A direct proof for $m = 1$, by a change of the coordinate system as in Theorem 6.22.11, would be a first step.

Status: answered with yes by Theorem 7.14.1, part 2, which proves (UP$_m$) for each $m \ge 1$, so $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$. The element $\zeta_i + \lambda c^p\zeta_j$ has the finite distance $\delta_i$ to $\mathbb{F}^p$, so it is not in $\mathbb{F}^p$, and it lies in $\mathcal{S}$. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it. The problem was open when this section was written, and we keep its statement and the text after it as they were. Lean proves (UP$_m$) for each $m$ with no named hypothesis (`Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, tamnd/singularity-lean#1035).

This statement is not in Lean.

**Problem 6.22.25 (value groups that are not p-divisible).** Extend Theorem 6.22.5 and Theorem 6.22.11 to fields with $\Gamma \ne p\Gamma$. Then Lemma 6.22.3 fails, and some distances are attained: if $\nu(s) \notin p\Gamma$, then $s \notin \mathbb{F}^p$, and $d(s)$ is attained at $0$ by (E2) of Section 6.16. The fields $\mathbb{F}_0\langle y\rangle$ of Section 6.16 are of this kind (Proposition 6.16.4, part 5).

Status: open.

This statement is not in Lean.

### What this section does not prove

- It does not prove (UP) for a general field of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 and Problem 6.1.2 by another route.
- The fields of Theorem 6.22.18 are special fields. Their value group is $p$-divisible, and they have a rational coordinate system with orthogonal differentials and equal distances. They are a thin part of the open class, and Theorem 6.22.18 says nothing on the other fields of the open class.
- The case of an orthogonal rational coordinate system with two distances that differ by a nonzero element of $\Gamma$ is open (Problem 6.22.24). The section decides only the case of Theorem 6.22.11, which contains the case of pairwise different cosets (Remark 6.22.12, part 1).
- It does not decide whether a distance basis has $N$ elements, or whether a field with $\Gamma = p\Gamma$ has an orthogonal rational coordinate system (Problems 6.22.22 and 6.22.23). It does not treat fields with $\Gamma \ne p\Gamma$ (Problem 6.22.25).
- It does not prove local uniformization or resolution of singularities in any new case. Resolution of singularities in characteristic $p$ in dimension $4$ and higher is not solved.
- For $m \ge 2$ it does not relate the condition $(\mathrm{G}_T)$ to the condition (G) of Definition 6.10.9, which is a condition on sequences for $m = 1$.
- The distance basis, the criterion and Theorem 6.22.18 depend on Proposition 6.19.3, and so on Proposition 6.15.10, whose construction of $D$ and case $r = 0$ had no check by a second person.

### Status

- The numbered statements 6.22.1 to 6.22.21 are definitions and results of this project. In the form of this text each of them had one line by line check inside the project by a reader of the project who did not write it, and no false step and no gap in a proof was found. The repairs of this check were to the status paragraphs, to two citations and to wording, and they are applied. No outside expert has read the statements, and they are not in a journal.
- An earlier form of the section had a first check of the same kind. It covered Lemma 6.22.2, parts 2 and 3, Lemma 6.22.3, Theorem 6.22.5, Corollaries 6.22.7 and 6.22.8, the equivalence of (b) and (c) in Lemma 6.22.10, Theorem 6.22.11, Remark 6.22.12, parts 1 and 2, Corollary 6.22.21, and, for $m = 2$ and $m = 3$ and with stronger conditions on the coefficients $a_r$, the statements of the construction.
- The repairs of the first check: Lemma 6.22.10 now states the orthogonality (a) and proves that it follows from (c), where the earlier form used the word orthogonal for (b) only; the description of the directions by the graded pieces is now Proposition 6.22.6, with a proof of the bijection; the direct proof in Corollary 6.22.19 needs only $d(\psi_j(T)) \le 0$, so it does not use Proposition 6.19.3; the values $d(x_i^{-1}) = 0$ now come from the approximation in Proposition 6.22.17 and the derivations; in Theorem 6.22.11 the element $g$ is not in $\mathbb{F}^p$ because $d(g)$ is real; in Corollary 6.22.8 the map is well defined because each $\rho \in \kappa^\times$ is $\sigma^p$; a claim on fewer directions in a remark was removed.
- These parts had only the check of the present form, and not the first check: Proposition 6.22.6, the proof of Lemma 6.22.2, part 1, the condition (a) and the implications that contain it in Lemma 6.22.10, Remark 6.22.9, Remark 6.22.12, part 3, the form for each $m \ge 2$ and the proofs of Lemmas 6.22.13 to 6.22.15 and Propositions 6.22.16 and 6.22.17, Theorem 6.22.18 for $m \ge 4$, Corollary 6.22.19 in its general form, and Remark 6.22.20.
- The checks took these statements of other sections as given, with their status, and did not read their proofs again: Proposition 6.19.3, Lemma 6.19.4, Theorem 6.19.19, Lemma 6.19.16, Corollary 6.15.5, Proposition 6.11.11, Remark 6.12.5, Lemma 6.11.9, Lemma 6.16.17, Proposition 6.16.4, Lemmas 6.10.1, 6.10.4, 6.10.5 and 6.10.6.
- Some formulas of the construction for small $m$, $p$ and $n$, the order of the exponents $e_r$, the digits of Lemma 6.22.15, the determinants $\det B_n$ and the coefficients of the key polynomials, were computed inside the project with exact arithmetic over finite fields. These computations are not a proof, and the text does not use them.
- No statement of this section is in Lean, and the map has no nodes for them.

### Notes and references

The idea of the section is that the norm of Section 6.19 makes the distance to the $p$-th powers a question of linear algebra over the residue field. When $\Gamma = p\Gamma$, each form is, up to a form of larger norm, a $p$-th power times a form with constant coefficients in an orthogonal family, and this gives the distance basis. A rational coordinate system that is also a distance basis with equal distances in each class decides (UP) by a change of one coordinate, through Remark 6.12.5, part 2. The fields of Theorem 6.22.18 extend the series $\omega(c)$ of Section 6.10 to $m$ variables: the tails of $T$ are approximated by the elements $\sum_a\lambda_a(T^{p^a} - P_a)$, and this gives the lower bounds of the distances, while the derivations of Section 6.10 give the upper bounds. The inversion $x_i \mapsto x_i^{-1}$ makes all distances equal. Orthogonal bases of normed spaces over valued fields are standard, and we do not claim the linear algebra of Definition 6.22.4 as new. The project did not find the distance basis, the criterion or the fields of Theorem 6.22.18 in the literature, but it did not make a full search.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and the fact that a dense subfield has the same value group and residue field, through (F4), and the facts of Section 6.19.
