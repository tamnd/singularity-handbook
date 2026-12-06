---
title: "The kinds (K2) to (K4) of the class (O)_G"
nodes: []
sources: [EP, Kap42, Te]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The kinds (K2) to (K4) of the class (O)_G

Section 9.66 sorts the pairs of the class $(\mathrm O)_G$ into four kinds. Kind (K1) is the class (O) of the data of T5-R with $\tau = 1$, and there M follows from (N1) and (N2) (Theorem 9.66.6). Section 9.66 leaves the kinds (K2), (K3) and (K4) open. This section studies them.

The main tool is simple. Let $t' = (t'_1, t'_2)$ be a henselian presentation of $F^h$ for a pair $(F, x)$ of $(\mathrm O)_G$. Then the field $K' = K_0(t'_1, t'_2)$ is a field of the data of T5-R with $\tau = 1$, and (C) fails for it (Lemma 9.74.3). So the statements (TERM), (SEP) and (HR-R) of Definition 9.24.17 apply to $K'$, and so does the theory of the class (O). A henselian good pair of $F^h$ always gives a henselian presentation with M that is not bi-closed (Proposition 9.74.4). From these two facts we get the following.

- Kind (K2) has a normal form: a gap of Type I at an element $s \in F$, with the second coordinate outside $F$ (Proposition 9.74.5). M on it is a case of Question 3.59.15 (Question 9.74.6). Section 9.77 shows that M fails on it (Corollary 9.77.3), so Question 9.74.6 has a negative answer at each instance. Instances exist exactly when kind (K2) is not empty, and whether it is empty is open (Question 9.77.12).
- On kind (K3), $F^h$ has no henselian good pair at all, and (TERM) on all data of T5-R with $\tau = 1$ makes kind (K3) empty (Theorem 9.74.8). One step of the proof uses the generalized Lüroth theorem of Igusa (Theorem 9.74.2).
- Kind (K4) needs a failure of (HR-R) on $\tau = 1$, or a field of (O) with $\tau = 1$ on which M fails, that is, a failure of (N1) or (N2) (Theorem 9.74.10).

Corollary 9.74.11 collects the results. M on $(\mathrm O)_G$ follows from (N1), (N2), (TERM) and (SEP) on $\tau = 1$, and the statement that kind (K2) is empty (Question 9.77.12). It also follows from Question 3.59.15 on $\tau = 1$, (TERM) on the fields of (O) with $\tau = 1$, and (HR-R) on $\tau = 1$. Proposition 9.74.12 shows that no known datum gives a pair of kind (K2), (K3) or (K4). Section 9.79 shows that (TERM)$_{\tau=1}$ is false (Corollary 9.79.5). So the first of these routes gives nothing, and the second uses (TERM) only on (O).

The section has six parts. Part A shows that each henselian presentation of a field of $(\mathrm O)_G$ is a field of the data of T5-R without (C). Part B treats kind (K2), Part C kind (K3) and Part D kind (K4). Part E states what M on $(\mathrm O)_G$ needs. Part F tests the known examples.

The tools are Section 9.24 (the statements (TERM), (SEP) and (HR-R)), Section 9.46 (the class (O), (N1) and (N2)), Section 9.51 (Theorem 9.51.5), Section 9.60 (Setting G and Proposition 9.60.13), Section 9.66 (the kinds and the henselian good pairs at $\tau = 1$) and Section 11.31 (T5 fields).

### Setting

We use Setting G of Section 9.60, with its facts (R1) to (R6) and Lemma 9.60.1, and the facts (H) and (A) of the Setting of Section 9.66. So $(F, \nu)$ is a valued function field over $k$ of rank one with residue field $k$ and $\operatorname{trdeg}_kF = m + 2$, the values of $x = (x_1, \dots, x_m)$ form a basis of $\Gamma_F$, $K_0 = k(x)$, and $\mathbb{M}$ is a big field. Closures and henselizations of subfields of $F^h$ are taken in $\hat F$, and $h(B)$ is the henselization of $B$ inside $F^h$. The fields $\operatorname{cl}(S)$ and $L_u$ are those of Definition 9.8.1, and $\tau_x(F)$ is the invariant of Section 9.60.

We use the words of the Setting of Section 9.66: dense and good elements, condition (C), data of Theorem 9.4.6, gaps of Type I, the class $(\mathrm O)_G$, and (TERM) at a field. We recall the words for presentations. A *henselian presentation* of $F^h$, or a *presentation* for short, is a pair $t' = (t'_1, t'_2)$ of elements of $F^h$ with $F^h = h(K_0(t'_1, t'_2))$. It *has M* if M($K_0(t'_1, t'_2)$) holds. It is a *henselian good pair* if $t'_2$ is good over $K_0(t'_1)$. It is *bi-closed* if $t'_1 \in \operatorname{cl}(t'_2)$ and $t'_2 \in \operatorname{cl}(t'_1)$. The kinds (K1) to (K4) and configurations (R) and (R\*) are those of Section 9.66: configuration (R\*) is defined before Proposition 9.66.7, and configuration (R) after Theorem 9.66.8. For the data of T5-R, bi-closed data, (O1-bi), (N1) and (N2) are as in Section 9.46.

**Definition 9.74.1 (the global statements and the parts of kind (K4)).**

1. (TERM)$_{\tau=1}$ is the statement: (TERM) holds for all data of T5-R with $\tau = 1$. The statements (SEP)$_{\tau=1}$ and (HR-R)$_{\tau=1}$ are defined in the same way from (SEP) and (HR-R) of Definition 9.24.17.
2. (TERM)$_{(\mathrm O),\tau=1}$ is the statement: (TERM) holds at each field of (O) with $\tau = 1$.
3. Q3.59.15$_{\tau=1}$ is the statement: Question 3.59.15 has a positive answer for each pair $(F, x)$ of Setting G with $\tau_x(F) = 1$ and each field $F'$ with $F \subseteq F' \subseteq F^h$ and $F'/F$ finite.
4. GAP$_m$ is the statement: M($F$) holds for each pair $(F, x) \in (\mathrm O)_G$ with this $m$. By Proposition 9.66.2, part 2, it is the statement that M holds on all pairs of Setting G with $\tau_x(F) = 1$.
5. A pair of kind (K4) is of kind (K4a) if $F^h$ has no henselian presentation. It is of kind (K4b) if $F^h$ has a henselian presentation, but none with M.

Status: definitions of this project from the gapk research notes, checked by the referee report on them, with its repairs R10 and R13. By Corollary 9.94.9, part 2, (TERM)$_{(\mathrm O),\tau=1}$ holds if and only if (O) has no field with $\tau = 1$.

This statement is not in Lean.

The scope of Q3.59.15$_{\tau=1}$ is wider than the hypothesis of Corollary 9.66.15, which asks Question 3.59.15 only for the fields of the data of T5-R. We need the wider form, because a pair of kind (K2) to (K4) is not a field of such data with its own $x$, as we show next.

The defect of the kinds (K2) to (K4). Let $(F, x) \in (\mathrm O)_G$ be a pair that is not of kind (K1). By Theorem 11.31.12, part 1, $F$ has a T5 field $K = k(x, t_1, t_2)$ with $F/K$ separable. Then $F \not\subseteq h(K)$, since otherwise $a = t_1$ and $b = t_2$ give kind (K1). So Proposition 11.31.10, parts 1 and 2, give $[F^h : h(K)] = p^a$ with $a \ge 1$, and part 3 gives $[F : K] \ge p$. In particular a pair of kind (K2), (K3) or (K4) is never of the form $(K, x)$ with $K$ a field of the data of Target T5 and $x$ the first part of the data. Conversely, M($F$) gives kind (K1) for each pair in Setting G (Theorem 9.77.2), so M fails on each pair of kind (K2), (K3) or (K4) (Corollary 9.77.3).

A pair of kind (K1) can have no presentation with M. Let $a, b \in F$ with $F \subseteq h(K)$ for $K = K_0(a, b)$. If M($K$) holds, then $(a, b)$ is a presentation with M. So a pair of kind (K1) with no presentation with M has M($K$) false for each such field $K$. Conversely, let M($K$) fail for one such $K$, and let $F^h$ have a presentation $t'$ with M. The field $K(t'_1, t'_2)$ lies in $h(K_0(t'_1, t'_2)) = F^h = h(K)$, and it is finite over $K_0(t'_1, t'_2)$, so Lemma 3.45.8 gives M($K(t'_1, t'_2)$). Then Question 3.59.15 has a negative answer for $K \subseteq K(t'_1, t'_2)$. So under a positive answer to Question 3.59.15, a pair of kind (K1) has no presentation with M exactly when M($K$) fails.

We use one outside theorem.

**Theorem 9.74.2 (the generalized Lüroth theorem).** Let $K$ be any field, and let $y_1, \dots, y_n$ be algebraically independent over $K$. Let $\mathcal{K}$ be a field with $K \subseteq \mathcal{K} \subseteq K(y_1, \dots, y_n)$ and $\operatorname{trdeg}_K\mathcal{K} = 1$. Then $\mathcal{K} = K(v)$ for some $v \in \mathcal{K}$.

Status: known. It is due to Gordan in characteristic $0$ and to Igusa [Ig51] for any field. Samuel [Sa53] gives a field-theoretic proof, and Ollivier and Sadik give a short proof [OS22, Theorem 2]. We do not prove it here. It is used once, in part 3 (b) of Theorem 9.74.8.

This statement is not in Lean.

For $n = 1$ this is the classical theorem of Lüroth. The point of the general form is that no hypothesis is put on the base field $K$. We apply it with the base field $K_0 = k(x)$, which is a rational function field and not algebraically closed.

### Part A. Henselian presentations and henselian good pairs

The first lemma shows that a presentation of $F^h$ carries the data of T5-R. It is the reason why the statements of Section 9.24 reach the pairs of $(\mathrm O)_G$.

**Lemma 9.74.3 (a presentation gives data of T5-R without (C)).** Let $(F, x) \in (\mathrm O)_G$, let $t'$ be a henselian presentation of $F^h$, and put $K' = K_0(t'_1, t'_2)$. We do not assume M($K'$).

1. The elements $x, t'_1, t'_2$ are algebraically independent over $k$, and $(x, t'_1, t'_2)$ are data of T5-R for $K'$, with $\lambda_1(K') < \infty$ and $\lambda_2(K') < \infty$. Also $h(K') = F^h$, $\hat K' = \hat F$ and $\tau(K') = \tau_x(F) = 1$. The pair $(K', x)$ is in Setting G with the same big field.
2. (C) fails for $K'$ at each $V \in \hat K'$.
3. $K'$ lies in cell 2, 3 or 4. If it lies in cell 2 or in cell 3, then $F^h$ has a henselian good pair. So if $F^h$ has no henselian good pair, then $K'$ lies in cell 4.
4. If $K'$ lies in cell 4 and (TERM) holds at $K'$, then $F^h$ has a henselian good pair.

Status: a result of this project from the gapk research notes, checked by the referee report on them, with its repair R1: part 3 includes cell 2.

This statement is not in Lean.

*Proof.* (1) The field $F^h = h(K')$ is algebraic over $K'$, and it has transcendence degree $m + 2$ over $k$. So $x, t'_1, t'_2$ are algebraically independent over $k$. The fields $K_0(t'_1)$ and $K'$ lie in $F^h$, which is immediate over $K_0$ (Setting G). So $K_0(t'_1)$ is immediate over $K_0$, and $K'$ is immediate over $K_0(t'_1)$. The values of $x$ form a basis of $\Gamma_{K'} = \Gamma_F$. So $(x, t'_1, t'_2)$ are data of Target T5 for $K'$ (Definition 9.1.1). This is the step of Lemma 9.6.5, part 1. The field $K'$ is dense in $h(K') = F^h$, and so is $F$ (R2). So $K'$, $F$ and $F^h$ have the same closure $\hat F$ in $\mathbb{M}$, and $\hat K' = \hat F$. The field $K'$ is a valued function field over $k$ of rank one with residue field $k$ and transcendence degree $m + 2$, so $(K', x)$ is in Setting G with the same big field $\mathbb{M}$. By Lemma 9.60.1, applied to $K' \subseteq F^h$ and to $F \subseteq F^h$, we get $\tau_x(K') = \tau_x(F^h) = \tau_x(F) = 1$. For the data of T5-R, $\tau_x(K')$ is the invariant $\tau(K')$ (Section 9.60). The claims on $\lambda_1$ and $\lambda_2$ follow from part 2. Indeed, if $\lambda_1 = \operatorname{dist}(t'_1, K_0) = \infty$, then $t'_1 \in \hat K_0 \subseteq L_{t'_2}$, so $K' \subseteq L_{t'_2}$, and (C) holds for $K'$ at $t'_2$. If $\lambda_2 = \operatorname{dist}(t'_2, K_0(t'_1)) = \infty$, then $t'_2 \in L_{t'_1}$, so $K' \subseteq L_{t'_1}$, and (C) holds for $K'$ at $t'_1$. Both are excluded by part 2. So $\lambda_2 < \infty$, and the data are data of T5-R (Definition 9.1.4).

(2) Let $V \in \hat K' = \hat F$ with $K' \subseteq L_V$. The field $L_V$ is complete and lies in $\hat F$. So (H) gives $F^h = h(K') \subseteq L_V$, and $F \subseteq L_V$. This is (C) for $F$ at $V$, which is excluded on $(\mathrm O)_G$.

(3) By part 1, $\lambda_1 < \infty$, so $K'$ is not in cell 1 (the table of cells in Section 9.1). Put $E' = K_0(t'_1)$. The field $E'(t'_2) = K'$ is immediate over $E'$ and $t'_2 \notin E'$, so the set $\nu(t'_2 - E')$ has no largest element (Lemma 9.2.2, part 1). Since $\lambda_2 < \infty$, the approximation type of $t'_2$ over $E'$ is transcendental or algebraic (Definition 3.58.2).

- Let the type be transcendental. Then $K'$ lies in cell 2. The element $t'_2$ is of transcendental type over $E'$ with finite distance, so it is good over $E'$. So $t'$ is a henselian good pair of $F^h$.
- Let the type be algebraic. Proposition 9.20.5, part 4, puts $K'$ in exactly one of the cells 3 and 4. In cell 3 there is a good pair $(u, v)$ in $K'$ with $K' = k(x, u, v) = K_0(u, v)$. Then $h(K_0(u, v)) = F^h$, and $v$ is good over $K_0(u)$. So $(u, v)$ is a henselian good pair of $F^h$.

Cell 2 does occur in this lemma. On $(\mathrm O)_G$, the second coordinate of each henselian good pair has the transcendental type over $K_0$ of the first coordinate (Corollary 9.66.9, part 2, with Corollary 9.66.11, part 2). So the field of each henselian good pair lies in cell 2.

(4) In cell 4, $\lambda_1 < \infty$ and the type of $t'_2$ over $E'$ is algebraic. By Proposition 9.24.18, part 1, the type over $N'_1 = h(E')$ is algebraic as well. So the hypothesis of (TERM) holds at $K'$. Then (TERM) gives a henselian good pair for $N'_2 = h(K')$, in the sense of Definition 9.24.17, part 1. Here we take $N'_2$ inside $\hat K' = \hat F$, so $N'_2 = F^h$. By Lemma 9.24.15, this is a henselian good pair of $F^h$ in the sense of the Setting. $\square$

**Proposition 9.74.4 (a henselian good pair gives a presentation with M that is not bi-closed).** Let $(F, x) \in (\mathrm O)_G$, and let $(u, v)$ be a henselian good pair of $F^h$.

1. $\operatorname{dist}(v, K_0(u)^{ac}) < \infty$, $v \notin \operatorname{cl}(u)$, $u \in \operatorname{cl}(v)$, and M($K_0(u, v)$) holds. So $(u, v)$ is a henselian presentation with M that is not bi-closed.
2. $u \notin F$. For each $s \in F$ with $\nu(s - v) > \operatorname{dist}(v, K_0(u)^{ac})$, the pair $(s, u)$ is in configuration (R), and so in configuration (R\*).
3. The pair $(F, x)$ has kind (K1) or kind (K2).

Status: a result of this project from the gapk research notes, checked by the referee report on them, with its repair R2. Parts 1 and 2 are Corollary 9.66.9, part 2, and Corollary 9.66.11, part 2. What is new is the reading as a presentation with M that is not bi-closed, and part 3. Section 9.94 shows that no pair of $(\mathrm O)_G$ has a henselian good pair, so the hypothesis is never met (Corollary 9.94.11, part 4).

This statement is not in Lean.

*Proof.* (1) Put $B = K_0(u)$. By Lemma 9.74.3, part 1, $u$ is transcendental over $K_0$. The element $v$ is good over $B$. If $v$ were dense over $B$, then $v \in L_u$, so $K_0(u, v) \subseteq L_u$, and (C) would hold for $K_0(u, v)$ at $u$. Lemma 9.74.3, part 2, excludes this. So $v$ is of transcendental type over $B$ with finite distance. Then (A) gives $\operatorname{dist}(v, B^{ac}) < \infty$ and M($B(v)$). By (R5), $v \notin \operatorname{cl}(u)$. Corollary 9.66.11, part 2, gives $u \in \operatorname{cl}(v)$.

(2) Let $u \in F$. Then $k \subseteq B \subseteq F$, $v \in F^h$, $F \subseteq F^h = h(B(v))$, M($B(v)$) holds and $\operatorname{dist}(v, B^{ac}) < \infty$. So $(B, v)$ is a datum of Theorem 9.4.6 for $F$, which is excluded on $(\mathrm O)_G$. So $u \notin F$. The claim on $(s, u)$ is Corollary 9.66.11, part 2. In case (R), Theorem 9.66.8, part 3, shows that the pair is in configuration (R\*).

(3) By part 1, $F^h$ has a henselian presentation with M that is not bi-closed. If the pair is not of kind (K1), it is of kind (K2) by definition. $\square$

So on $(\mathrm O)_G$ a henselian good pair is never bi-closed, and it never has its first coordinate in $F$. It always lies in cell 2.

### Part B. Kind (K2)

On kind (K2) a presentation with M exists, and it is not bi-closed. Proposition 9.60.13 moves one coordinate into $F$. The result is a gap of Type I at an element of $F$.

**Proposition 9.74.5 (the normal form of kind (K2)).** Let $(F, x) \in (\mathrm O)_G$ have kind (K2). Then there are $s \in F$ and $\eta \in F^h \setminus F$ with the following properties.

1. $F^h = h(K_0(s, \eta))$, and M($K_0(s, \eta)$) holds.
2. $s \notin \operatorname{cl}(\eta)$, $\eta \in \operatorname{cl}(s)$, $F \subseteq \operatorname{cl}(s)$ and $s \notin \operatorname{cl}(\emptyset)$.
3. $\operatorname{dist}(\eta, K_0(s)) < \infty = \operatorname{dist}(\eta, K_0(s)^{ac})$, $\eta$ has the algebraic type over $K_0(s)$, and $\eta$ is transcendental over $L_s$. So $(K_0(s), \eta)$ is a gap of Type I at $s$. The pair $(s, \eta)$ is in configuration (R\*).
4. The field $K'' = K_0(s, \eta)$, with the data $(x, s, \eta)$, is a field of the data of T5-R with $\tau = 1$. Its data are not bi-closed, M($K''$) holds, and $K''$ does not lie in (O). It lies in cell 3, or in cell 4 with a datum of Theorem 9.4.6.
5. M($F(\eta)$) holds, and M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F(\eta)$.

Status: a result of this project from the gapk research notes, checked by the referee report on them, with its repair R8. Parts 1 to 3 and 5 are Proposition 9.66.7, part 4, with Proposition 9.66.5 and Proposition 9.60.13, part 1 (ii). Part 4 is new.

This statement is not in Lean.

*Proof.* Let $t'$ be a henselian presentation with M that is not bi-closed. By Proposition 9.60.13, $t'_1 \in \operatorname{cl}(t'_2)$ or $t'_2 \in \operatorname{cl}(t'_1)$, and not both. After the exchange of part 2 of that proposition we may assume $t'_1 \notin \operatorname{cl}(t'_2)$. Part 1 of Proposition 9.60.13 gives $s \in F$ with $h(K_0(s, t'_2)) = F^h$, M($K_0(s, t'_2)$), $s \notin \operatorname{cl}(t'_2)$ and $t'_2 \in \operatorname{cl}(s)$. In case (i) of that part, (C) holds at an element of $F$, separable or not, which is excluded. So case (ii) holds. Put $\eta = t'_2$. This gives part 1 and the first two claims of part 2.

Proposition 9.66.5 applies to $s$ and $\eta$. It gives $F \subseteq \operatorname{cl}(s)$, $s \notin \operatorname{cl}(\emptyset)$, part 3 up to the last claim, and part 5. If $\eta \in F$, then $s, \eta \in F$ and $F \subseteq h(K_0(s, \eta))$, so the pair has kind (K1). This is excluded, so $\eta \notin F$. By (R5), $s \notin \operatorname{cl}(\eta)$ gives $\operatorname{dist}(s, K_0(\eta)^{ac}) < \infty$. So $(s, \eta)$ is in configuration (R\*), as in Proposition 9.66.7, part 4.

(4) The pair $(s, \eta)$ is a henselian presentation of $F^h$. Lemma 9.74.3, parts 1 and 2, show that $(x, s, \eta)$ are data of T5-R for $K''$, with $\tau(K'') = 1$ and $\lambda_1(K'') < \infty$, and that (C) fails for $K''$. The data are not bi-closed, because $s \notin \operatorname{cl}(\eta)$. M($K''$) holds by part 1. If $K''$ lay in (O), Corollary 9.46.3 with $K'' = k(x, s, \eta)$ would give $K'' \subseteq \operatorname{cl}(s) \cap \operatorname{cl}(\eta)$, so $s \in \operatorname{cl}(\eta)$. This is false, so $K''$ does not lie in (O). By part 3, $\eta$ has the algebraic type over $K_0(s)$, which is the field $E$ of these data. Proposition 9.20.5, part 4, puts $K''$ in cell 3 or in cell 4. If it lies in cell 4, then (C) fails and $K''$ is not in (O), so $K''$ has a datum of Theorem 9.4.6 (Definition 9.10.15). $\square$

So kind (K2) is exactly a gap of Type I at an element $s \in F$ whose second coordinate lies outside $F$. M on it asks one descent.

**Question 9.74.6 (the descent on kind (K2)).** Let $(F, x) \in (\mathrm O)_G$ have kind (K2), and let $s \in F$ and $\eta \in F^h \setminus F$ be as in Proposition 9.74.5. Does M($F$) hold? Equivalently, by Proposition 9.74.5, part 5: does Question 3.59.15 have a positive answer for $F \subseteq F(\eta)$?

Status: answered in the negative at each instance by Corollary 9.77.3, part 1. Instances exist if and only if kind (K2) is non-empty, which is Question 9.77.12 (open). A question of this project from the gapk research notes, checked by the referee report on them.

This statement is not in Lean.

The answer does not depend on the choice of $s$ and $\eta$, because each choice gives the same question M($F$).

**Remark 9.74.7 (what does not reduce kind (K2)).** Let $(F, x) \in (\mathrm O)_G$ have kind (K2).

1. (TERM) adds no new reduction on kind (K2). Let $(u, v)$ be a henselian good pair of $F^h$. By Proposition 9.74.4, it is a presentation with M that is not bi-closed, with $u \notin F$. Since $v \notin \operatorname{cl}(u)$, Proposition 9.60.13, part 2, replaces $v$ by an element $s' \in F$ near $v$, and $u$ plays the role of $\eta$ (Corollary 9.66.9, part (2b)). So a henselian good pair gives one more normal form as in Proposition 9.74.5, with the kept coordinate $u$, and nothing else.
2. Kinds (K1) and (K2) are disjoint by definition. Within the normal form, an element $w \in F$ with $F \subseteq h(K_0(s, w))$ would make the pair of kind (K1). The statements (EX-O), (N1), (N2) and (TERM) on (O) are statements about the fields of (O). Neither $F$ nor $K''$ is such a field: $F$ is not of the form of a field of the data of Target T5 with its first part $x$ (the paragraph on the defect after Definition 9.74.1), and $K''$ is not in (O) (Proposition 9.74.5, part 4). No statement gives M on kind (K2): M fails there (Corollary 9.77.3).
3. Question 9.74.6 is a special case of Q3.59.15$_{\tau=1}$, because $F(\eta)$ is finite over $F$ and lies in $F^h$, and its answer is no at each instance (Corollary 9.77.3, part 1).
4. Assume T5-M($m$) of Definition 11.31.9. By Theorem 11.31.12, part 2, M($F$) holds if and only if $F \subseteq h(K)$ for a T5 field $K$ of $F$. So M($F$) holds if and only if $F \subseteq h(k(x', a, b))$ for some $x' \in F^m$ whose values are a basis of $\Gamma_F$ and some $a, b \in F$. Theorem 9.77.2 removes both T5-M($m$) and the change of $x$: M($F$) gives $a, b \in F$ with $F \subseteq h(K_0(a, b))$ for the given $x$, so M($F$) implies kind (K1).
5. The converse half of Corollary 9.66.15 is related. Let $K$ be a field of (O1) whose data are not bi-closed, and let $K^h$ have a henselian presentation $t'$ with M. Then M($K$) fails (Corollary 9.46.4, part 2), while M($K(t'_1, t'_2)$) holds (Lemma 3.45.8). So Question 3.59.15 has a negative answer for $K \subseteq K(t'_1, t'_2)$. Question 9.74.6 has no instance on a field of (O) with $\tau = 1$, because such a field has kind (K1) (Proposition 9.66.7, part 1). So it does not bear on (N1) or (N2) directly.

Status: a remark of this project from the gapk research notes, checked by the referee report on them, with its repairs R3, R4 and R5. Item 5 is the converse half of Corollary 9.66.15, and it is not a new result.

This statement is not in Lean.

### Part C. Kind (K3)

On kind (K3) every presentation with M is bi-closed. We show that $F^h$ then has no henselian good pair at all. So the field of the presentation is a field of cell 4 on which (TERM) fails.

**Theorem 9.74.8 (kind (K3) is excluded by (TERM) on $\tau = 1$).** Let $(F, x) \in (\mathrm O)_G$ have kind (K3), let $t'$ be a henselian presentation with M, and put $K' = K_0(t'_1, t'_2)$.

1. $F^h$ has no henselian good pair. The field $K'$ lies in cell 4, and (TERM) fails at $K'$.
2. The presentation $t'$ is bi-closed, and $K' \subseteq \operatorname{cl}(t'_1) \cap \operatorname{cl}(t'_2)$. So the data $(x, t'_1, t'_2)$ of $K'$ are bi-closed.
3. Exactly one of the following holds.
   - (a) $K'$ lies in (O1-bi), and M($K'$) holds.
   - (b) $K'$ does not lie in (O), and $K'$ has a datum of Theorem 9.4.6. Each such datum $(B, \eta)$ is transverse: $B \not\subseteq F$, and the elements $x_1, \dots, x_m$ are not all algebraic over $B$.
4. Consequently:
   - (TERM)$_{\tau=1}$ implies that kind (K3) is empty;
   - (TERM)$_{(\mathrm O),\tau=1}$ excludes case (a);
   - no step uses (EX-O).
5. M($FK'$) holds, and M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq FK' = F(t'_1, t'_2)$. On kind (K3), M($F$) fails (Corollary 9.77.3), so both sides are false.

Status: a result of this project from the gapk research notes, checked by the referee report on them, with its repairs R6 and R7, relative to the generalized Lüroth theorem [Ig51] in part 3 (b). Part 5 is Proposition 9.60.13, part 3. The first item of part 4 has a false hypothesis: (TERM)$_{\tau=1}$ fails (Corollary 9.79.5). The second item is not affected.

This statement is not in Lean.

*Proof.* (1) If $F^h$ had a henselian good pair, Proposition 9.74.4, part 3, would give kind (K1) or (K2). This is excluded. So Lemma 9.74.3, part 3, puts $K'$ in cell 4. If (TERM) held at $K'$, then Lemma 9.74.3, part 4, would give a henselian good pair of $F^h$.

(2) A presentation with M that is not bi-closed would give kind (K2), since the pair is not of kind (K1). So $t'$ is bi-closed. The field $\operatorname{cl}(t'_1)$ contains $K_0$, $t'_1$ and $t'_2$, and it is a field (R4), so it contains $K'$. In the same way $K' \subseteq \operatorname{cl}(t'_2)$. This is the definition of bi-closed data in Section 9.46.

(3) By part 1 and Lemma 9.74.3, part 2, $K'$ lies in cell 4 and (C) fails for it. Let $K'$ have no datum of Theorem 9.4.6. Then $K'$ lies in (O) (Definition 9.10.15). Its data are bi-closed by part 2, so $K'$ lies in (O1-bi). M($K'$) holds, because $t'$ has M. This is case (a).

Now let $(B, \eta)$ be a datum of Theorem 9.4.6 for $K'$. So $k \subseteq B \subseteq K'$, $\eta \in h(K') = F^h$, $K' \subseteq h(B(\eta))$, M($B(\eta)$) holds and $\operatorname{dist}(\eta, B^{ac}) < \infty$. Then $K'$ is not in (O), and we are in case (b). We show that the datum is transverse.

- $h(B(\eta)) = F^h$. Indeed, $h(B(\eta))$ is a henselian subfield of $F^h$ that contains $K'$. By (R6) it contains $h(K') = F^h$.
- $B \not\subseteq F$. Otherwise $k \subseteq B \subseteq F$, $\eta \in F^h$ and $F \subseteq F^h = h(B(\eta))$, so $(B, \eta)$ is a datum of Theorem 9.4.6 for $F$. This is excluded on $(\mathrm O)_G$.
- Assume that each $x_i$ is algebraic over $B$. Put $B_1 = K_0B = B(x)$. Then $B_1 \subseteq K'$. We derive a contradiction in five steps.
  1. M($B_1(\eta)$) holds. The field $B$ is a subfield of the finitely generated field $K'$, so it is finitely generated over $k$, and $B(\eta)$ is a valued function field over $k$. The field $B_1(\eta) = B(\eta)(x)$ is finite over $B(\eta)$, and it lies in $F^h = h(B(\eta))$. So Lemma 3.45.8 gives M($B_1(\eta)$).
  2. The field $B_1$ is algebraic over $B$, so $B_1^{ac} = B^{ac}$, and $\operatorname{dist}(\eta, B_1^{ac}) < \infty$. In particular $\eta \notin B_1^{ac}$, and $\eta$ is transcendental over $B_1$.
  3. The field $F^h$ is algebraic over $B(\eta) \subseteq B_1(\eta)$, so $\operatorname{trdeg}_kB_1(\eta) = m + 2$. By step 2, $\operatorname{trdeg}_kB_1 = m + 1$. Since $K_0 \subseteq B_1$ and $\operatorname{trdeg}_kK_0 = m$, we get $\operatorname{trdeg}_{K_0}B_1 = 1$.
  4. We apply Theorem 9.74.2 with the base field $K_0 = k(x)$ and the variables $t'_1, t'_2$. They are algebraically independent over $K_0$ (Lemma 9.74.3, part 1), and $K' = K_0(t'_1, t'_2)$. The field $B_1$ lies between $K_0$ and $K'$, and $\operatorname{trdeg}_{K_0}B_1 = 1$. So $B_1 = K_0(b)$ for some $b \in B_1 \subseteq K' \subseteq F^h$.
  5. We have $B(\eta) \subseteq B_1(\eta) = K_0(b, \eta) \subseteq F^h$. The field $h(K_0(b, \eta))$ is a henselian subfield of $F^h$ that contains $B(\eta)$, so it contains $h(B(\eta)) = F^h$ by (R6). So $(b, \eta)$ is a henselian presentation of $F^h$. It has M by step 1. Also $\operatorname{dist}(\eta, K_0(b)^{ac}) = \operatorname{dist}(\eta, B_1^{ac}) < \infty$, so $\eta \notin \operatorname{cl}(b)$ by (R5). So $(b, \eta)$ is a presentation with M that is not bi-closed, and the pair $(F, x)$ has kind (K1) or (K2). This is a contradiction.

  So the elements $x_1, \dots, x_m$ are not all algebraic over $B$.

The cases (a) and (b) exclude each other, because a field with a datum of Theorem 9.4.6 is not in (O) (Definition 9.10.15).

(4) Let (TERM)$_{\tau=1}$ hold, and let a pair of kind (K3) exist. Its field $K'$ is a field of the data of T5-R with $\tau = 1$ (Lemma 9.74.3, part 1), so (TERM) holds at $K'$. This contradicts part 1. In case (a), $K'$ is a field of (O) with $\tau = 1$, so (TERM)$_{(\mathrm O),\tau=1}$ already gives (TERM) at $K'$ and the same contradiction. The proof uses no exchange property.

(5) The field $F$ is finitely generated and algebraic over $K'$, so $FK'$ is finite over $K'$. It lies in $F^h = h(K')$. So Lemma 3.45.8 gives M($FK'$). The field $FK' = F(t'_1, t'_2)$ is finite over $F$ and lies in $F^h$. The last claim is the definition of a positive answer to Question 3.59.15. $\square$

Theorem 9.74.8, part 1, is stronger than the second item of Proposition 9.66.7, part 4. That item says that on kind (K3) no bi-closed presentation is a henselian good pair. Part 1 says that there is no henselian good pair at all, bi-closed or not.

The step through Theorem 9.74.2 cannot be avoided on this route. Without it, take any $b \in B_1$ transcendental over $K_0$. Then $B_1$ is finite over $K_0(b)$, and $B_1(\eta)$ is finite over $K_0(b, \eta)$. To bring M down from $B_1(\eta)$ to $K_0(b, \eta)$ is a descent of M along a finite extension, the kind of step that Question 3.59.15 asks about.

**Remark 9.74.9 (case (b) of Theorem 9.74.8).** (TERM)$_{(\mathrm O),\tau=1}$ alone does not exclude case (b). In case (b), $K'$ is a field of the data of T5-R in cell 4 that does not lie in (O), and (TERM) at $K'$ is a case of (TERM)$_{\tau=1}$ that (TERM)$_{(\mathrm O),\tau=1}$ does not cover. We do not know whether case (b) occurs. If it occurs, its datum $(B, \eta)$ has a base $B$ that is not contained in $F$ and over which $x$ is not algebraic. No datum of Theorem 9.4.6 of this shape appears in the handbook.

Status: a remark of this project from the gapk research notes, checked by the referee report on them. Whether case (b) occurs is open.

This statement is not in Lean.

### Part D. Kind (K4)

On kind (K4) no presentation has M. We use the T5 field $K$ of Theorem 11.31.12 inside $F$. If $F^h$ has no presentation at all, then (HR-R) fails at $K$. If it has one, its field lies in (O) and M fails on it.

**Theorem 9.74.10 (kind (K4) needs a failure of (HR-R) or of M on (O)).** Let $(F, x) \in (\mathrm O)_G$ have kind (K4), and let $K = k(x, t_1, t_2) \subseteq F$ be a T5 field of $F$ with $F/K$ separable (Theorem 11.31.12, part 1).

1. $(x, t_1, t_2)$ are data of T5-R for $K$, with $\tau(K) = 1$, and (C) fails for $K$. Also $F \not\subseteq h(K)$, $[F^h : h(K)] = p^a$ with $a \ge 1$, and $[F : K] \ge p$.
2. Kind (K4a). If $F^h$ has no henselian presentation, then (HR-R) fails at $K$. So (TERM)$_{\tau=1}$ or (SEP)$_{\tau=1}$ fails.
3. Kind (K4b). Let $F^h$ have a henselian presentation $t'$, and put $K' = K_0(t'_1, t'_2)$. Then $K'$ lies in (O), $\tau(K') = 1$, and M($K'$) fails. If the data of $K'$ are bi-closed, then (N2) fails. Otherwise (N1) fails. In both cases M fails on (O), T5-R fails (Theorem 9.46.5, parts 1 and 2), and GAP$_m$ fails.
4. (TERM)$_{(\mathrm O),\tau=1}$ implies that kind (K4b) is empty.
5. Hence:
   - kind (K4) is empty if (HR-R)$_{\tau=1}$ holds, and (N1) and (N2) hold or (TERM)$_{(\mathrm O),\tau=1}$ holds;
   - kinds (K3) and (K4) are empty if (TERM)$_{\tau=1}$ and (SEP)$_{\tau=1}$ hold;
   - if (TERM)$_{\tau=1}$ and (SEP)$_{\tau=1}$ hold, then each pair of $(\mathrm O)_G$ has kind (K1) or (K2). Also $F^h$ has a henselian good pair $(u, v)$, $u \notin F$, and the pair $(s, u)$ of Corollary 9.66.11, part 2, is in configuration (R).

Status: a result of this project from the gapk research notes, checked by the referee report on them, with its repair R2 in part 5. Part 2 does not say that (TERM) or (SEP) fails at $K$ itself, because the proof of Theorem 9.51.5 applies them to new data. (TERM)$_{\tau=1}$ is false (Corollary 9.79.5). So the disjunction in part 2 is true for a trivial reason, and the second and third items of part 5 have a false hypothesis. Part 4 is not affected.

This statement is not in Lean.

*Proof.* (1) By Theorem 11.31.12, part 1, and Definition 11.31.9, part 2, $(x, t_1, t_2)$ are data of Target T5 for $K$, $F/K$ is finite and separable, and $\Gamma_K = \Gamma_F$. By Lemma 9.60.1, part 2, $\tau(K) = \tau_x(F) = 1$. Let (C) hold for $K$ at some $V \in \hat K \subseteq \hat F$, so $K \subseteq L_V$. If $V \in \operatorname{cl}(\emptyset)$, then $L_V \subseteq \operatorname{cl}(V) = \operatorname{cl}(\emptyset)$ (Lemma 9.8.2, part 4, and (R4)), so $K \subseteq \operatorname{cl}(\emptyset)$, and $\tau(K) = 0$. This is false, so $V \in \hat F \setminus \operatorname{cl}(\emptyset)$. The field $F$ is algebraic over $K \subseteq L_V$, so Theorem 9.66.1, part 2, gives (C) at an element of $F$. This is excluded on $(\mathrm O)_G$. So (C) fails for $K$. If $\lambda_2(K) = \infty$, then $t_2 \in L_{t_1}$ and $K \subseteq L_{t_1}$, which is (C) at $t_1$. So $\lambda_2(K) < \infty$, and the data are data of T5-R. The rest is the paragraph on the defect after Definition 9.74.1.

(2) Let (HR-R) hold at $K$. Put $N_2 = h(K) \subseteq F^h$. By (R6), $N_2$ is also the henselization of $K$ inside $\hat K$, because $\hat K$ and $F^h$ are henselian subfields of $\hat F$. Let $\tilde\Omega$ be the algebraic closure of $\hat K$ in $\mathbb{M}$. It is an algebraic closure of $\hat K$ as in Definition 9.1.5 for the data of $K$, with the unique extension of $\nu$. The field $F^h$ is algebraic over $K$, so it lies in $\tilde\Omega$. It is the henselization of the finite extension $F$ of $K$, so $F^h = F \cdot N_2$ is finite over $N_2$ (Proposition 11.31.10, part 1). It is immediate over $N_2$, because both are immediate over $K_0$. So (HR-R) at $K$, applied to $L = F^h$, gives $t'_1, t'_2 \in F^h$ with $F^h = h(k(x, t'_1, t'_2))$. This is a henselian presentation of $F^h$, which contradicts kind (K4a). This is the construction of the proof of Proposition 11.31.11, with the identity as the embedding. So (HR-R) fails at $K$. By part 1, $K$ is a field of the data of T5-R with $\tau(K) = 1$. Theorem 9.51.5, part 2, shows that (TERM) and (SEP) do not both hold for all data of T5-R with $\tau = 1$.

(3) M($K'$) fails, because the pair has kind (K4) and $t'$ is a presentation. By Lemma 9.74.3, parts 1 and 2, $K'$ is a field of the data of T5-R with $\tau(K') = 1$, and (C) fails for it. The field $F^h$ has no henselian good pair, since otherwise Proposition 9.74.4, part 1, would give a presentation with M. So $K'$ lies in cell 4 by Lemma 9.74.3, part 3. Corollary 9.46.4, part 1, puts $K'$ in (O). If its data are bi-closed, then $K'$ lies in (O1-bi) and M($K'$) fails, so (N2) fails. If its data are not bi-closed, then $K'$ is a field of (O) with $\tau = 1$ whose data are not bi-closed, so (N1) fails. In both cases Theorem 9.46.5, part 2, shows that M fails on (O), and part 1 of that theorem shows that T5-R fails. By Proposition 9.66.7, part 1, $(K', x) \in (\mathrm O)_G$, and M($K'$) fails. So GAP$_m$ fails.

(4) In part 3, $K'$ is a field of (O) with $\tau = 1$ in cell 4. (TERM) at $K'$ would give a henselian good pair of $F^h$ (Lemma 9.74.3, part 4), and then Proposition 9.74.4, part 1, would give a presentation with M. This contradicts kind (K4).

(5) First item. (HR-R)$_{\tau=1}$ gives (HR-R) at $K$, which is a field of the data of T5-R with $\tau = 1$ by part 1. So kind (K4a) is empty by part 2. Kind (K4b) is empty under (N1) and (N2) by part 3, and under (TERM)$_{(\mathrm O),\tau=1}$ by part 4.

Second item. Theorem 9.51.5, part 2, turns (TERM)$_{\tau=1}$ and (SEP)$_{\tau=1}$ into (HR-R)$_{\tau=1}$. Also (TERM)$_{\tau=1}$ contains (TERM)$_{(\mathrm O),\tau=1}$. So kind (K4) is empty by the first item, and kind (K3) is empty by Theorem 9.74.8, part 4.

Third item. The first claim follows from the second item. For the second claim, let $(F, x) \in (\mathrm O)_G$, and let $K$ be a T5 field of $F$ as above. The proof of part 1 shows that $K$ is a field of the data of T5-R with $\tau = 1$, for each pair of $(\mathrm O)_G$. If $F \subseteq h(K)$, then $(t_1, t_2)$ is a henselian presentation. Otherwise the proof of part 2, with (HR-R) at $K$, gives a henselian presentation $t'$. Its field lies in cell 2, 3 or 4 (Lemma 9.74.3, part 3). In cells 2 and 3, and in cell 4 under (TERM), $F^h$ has a henselian good pair $(u, v)$ (Lemma 9.74.3, parts 3 and 4). Then Proposition 9.74.4, part 2, gives $u \notin F$ and the pair $(s, u)$ in configuration (R). $\square$

So kind (K4b) is not a new open case. It is a failure of (N1) or (N2), so a failure of T5-R. Kind (K4a) is a failure of (HR-R) at a T5 field inside $F$.

### Part E. What M on $(\mathrm O)_G$ needs

We collect the results. The statements (N1), (N2), (TERM)$_{\tau=1}$ and (SEP)$_{\tau=1}$ are open statements of the proof of Target T5. Question 9.74.6 has a negative answer at each instance (Corollary 9.77.3). Instances exist exactly when kind (K2) is not empty, which is Question 9.77.12, and this is open.

**Corollary 9.74.11 (GAP$_m$ and the open statements on $\tau = 1$).**

1. If (N1), (N2), (TERM)$_{\tau=1}$ and (SEP)$_{\tau=1}$ hold, and Question 9.74.6 has a positive answer for each pair of kind (K2), then GAP$_m$ holds.
2. If GAP$_m$ holds, then (N1) and (N2) hold.
3. If Q3.59.15$_{\tau=1}$, (TERM)$_{(\mathrm O),\tau=1}$ and (HR-R)$_{\tau=1}$ hold, then GAP$_m$ holds. By Theorem 9.51.5, part 2, the hypotheses hold if Q3.59.15$_{\tau=1}$, (TERM)$_{\tau=1}$ and (SEP)$_{\tau=1}$ hold.
4. On each kind:
   - kind (K1): (N1) and (N2) give M (Theorem 9.66.6, part 3);
   - kind (K2): M($F$) fails (Corollary 9.77.3);
   - kind (K3): it is empty under (TERM)$_{\tau=1}$ (Theorem 9.74.8, part 4);
   - kind (K4a): it is empty under (HR-R)$_{\tau=1}$, so under (TERM)$_{\tau=1}$ and (SEP)$_{\tau=1}$ (Theorem 9.74.10, part 2);
   - kind (K4b): it is empty under (N1) and (N2), and under (TERM)$_{(\mathrm O),\tau=1}$ (Theorem 9.74.10, parts 3 and 4).

Status: a result of this project from the gapk research notes, checked by the referee report on them, with its repairs R9 and R10. Part 3 is the sharper form of repair R10. Part 2 is Proposition 9.66.7, part 3. By Corollary 9.77.3, part 3, the last hypothesis of part 1 is equivalent to the statement that kind (K2) is empty. (TERM)$_{\tau=1}$ is false (Corollary 9.79.5). So part 1, the second sentence of part 3, and the items of part 4 on (TERM)$_{\tau=1}$ give nothing. The first sentence of part 3 and the item on (TERM)$_{(\mathrm O),\tau=1}$ stay open.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.74.10, part 5, each pair of $(\mathrm O)_G$ has kind (K1) or (K2). On kind (K1), Theorem 9.66.6, part 3, gives M. On kind (K2), Proposition 9.74.5, part 5, and the hypothesis give M.

(2) This is Proposition 9.66.7, part 3.

(3) Let $(F, x) \in (\mathrm O)_G$. We first show that $F^h$ has a henselian presentation $t'$ with M. We go through the kinds.

- Kind (K1). Let $a, b \in F$ with $F \subseteq h(K)$ for $K = K_0(a, b)$. Then $K \subseteq F \subseteq h(K) \subseteq F^h$, so $h(K) = F^h$ by (R6). By Theorem 9.66.6, part 1, $K$ is a field of (O) with $\tau(K) = 1$. So (TERM)$_{(\mathrm O),\tau=1}$ gives (TERM) at $K$, and $h(K) = F^h$ has a henselian good pair (the Setting of Section 9.66, (TERM) at a field). Proposition 9.74.4, part 1, shows that it is a presentation with M.
- Kinds (K2) and (K3). A presentation with M exists by definition.
- Kind (K4a). It is empty by Theorem 9.74.10, part 2, because (HR-R) holds at the T5 field of $F$.
- Kind (K4b). It is empty by Theorem 9.74.10, part 4.

The field $F(t'_1, t'_2)$ lies in $F^h = h(K_0(t'_1, t'_2))$, and it is finite over $K_0(t'_1, t'_2)$. So Lemma 3.45.8 gives M($F(t'_1, t'_2)$). The field $F(t'_1, t'_2)$ is finite over $F$, and $\tau_x(F) = 1$. So Q3.59.15$_{\tau=1}$ gives M($F$). The last claim is Theorem 9.51.5, part 2.

(4) The items cite the proofs. $\square$

The exchange property enters only through (N1). By Corollary 9.66.14, (EX-O) implies (N1), and (EX-O) with (TERM)$_{(\mathrm O),\tau=1}$ implies that (O) has no field with $\tau = 1$, so that (N1) and (N2) hold with no instance. Under (TERM)$_{(\mathrm O),\tau=1}$, (EX-O) is equivalent to the statement that (O) has no field with $\tau = 1$ (the remark after Corollary 9.66.14). So (EX-O) is a reformulation there, not a separate reduction. Then GAP$_m$ follows from (EX-O), (TERM)$_{\tau=1}$, (SEP)$_{\tau=1}$ and the statement that kind (K2) is empty.

(TERM)$_{\tau=1}$ now carries more weight. Section 9.79 shows that it is false, at the field $F_{ex}$ of Section 9.71 (Corollary 9.79.5). The rest of this paragraph explains the role it would have had. Besides the class (O), it carries kind (K3), and with (SEP)$_{\tau=1}$ it carries kind (K4a). Section 9.59 gives a route to (TERM) through an element $s_1 \in N_2$ with the conditions of Theorem 9.59.22 (see Question 9.59.28) and the hypothesis (DEG-p). On a field $F$ of (O) with $\tau = 1$, a success of this route at $F$ gives a henselian good pair of $F^h$. By Proposition 9.66.13, after the swap of Theorem 9.11.10, part 5, such a pair breaks the exchange property inside $F^h$, so (EX-O) fails at $F$. So the route can reach a field of (O) with $\tau = 1$ only where the exchange property fails at that field. Outside (O) this gives no obstruction. There (TERM)$_{\tau=1}$ is also needed: in case (b) of Theorem 9.74.8, and at the T5 field of Theorem 9.74.10, part 2, through Theorem 9.51.5.

### Part F. Tests on known examples

The known data of Target T5 are fields of data with their own $x$. By the paragraph on the defect after Definition 9.74.1, such a field never gives a pair of kind (K2) to (K4): if it lies in $(\mathrm O)_G$, it has kind (K1) with $K = F$ (Proposition 9.66.7, part 1). So a candidate must be a finite extension $F'$ of a known field $F$, with the same $x$ and $F' \not\subseteq F^h$. We test such extensions.

**Proposition 9.74.12 (no known datum lies in kinds (K2) to (K4)).** Let $(x, t_1, t_2)$ be data of Target T5 with the field $F$ from one of the lists below. Let $F'$ be a finite extension of $F$ with $\Gamma_{F'} = \Gamma_F$ and the residue field $k$, and let $\mathbb{M}$ be a big field for $F'$.

1. Let $\tau(F) = 2$. This holds for the fields with $\tau = 2$ of Corollary 9.61.12 (Theorem 9.34.8, Example 9.37.15 and Theorem 9.53.18), for Theorem 9.61.13, part 3 (ii), and part 4, and for the members of the family $\mathcal{C}$ with $\tau = 2$. Then $\tau_x(F') = 2$, and $(F', x)$ does not lie in $(\mathrm O)_G$.
2. Let $F = F^\sharp = K_0(Y, z)$ be the sharp field of a generalized Hahn datum with a Hahn tail as in Theorem 9.61.3. This holds for the members listed in Corollary 9.61.4, for Theorem 9.61.13, part 2, and for the members of the family $\mathcal{C}$ with $x' \in \hat K_0$. Then (C) holds for $F'$, and $(F', x)$ does not lie in $(\mathrm O)_G$.
3. The bases E4, E6 and E7 of Example 9.33.38 carry no member datum in the handbook. There is nothing to test.
4. The following fields have unknown status: the field of Theorem 9.71.8, the bi-closed Krasner limit field of Theorem 9.58.7, the fields of Theorem 9.61.13, part 3 (i), and the members of the family $\mathcal{C}$ with $\tau = 1$ and $x' \notin \hat K_0$ (Corollary 9.64.14). If such a field $F$ lies in (O) with $\tau(F) = 1$, then $(F, x)$ has kind (K1). For the field $F$ of Theorem 9.71.8, (C) fails, and it fails for each extension $F'$ as well. If $F' \subseteq F^h$, then $(F', x)$ has kind (K1), with $a = t_1$ and $b = t_2$ (Proposition 9.88.17). For $F' \not\subseteq F^h$ the kind of $(F', x)$ is not known for any of these fields.

So no known datum gives a pair of kind (K2), (K3) or (K4). We do not know whether these kinds are empty.

Status: a result of this project from the gapk research notes, checked by the referee report on them, with its repair R11 in part 1.

This statement is not in Lean.

*Proof.* (1) The extension $F'/F$ is algebraic, and $F$ and $F'$ are in Setting G with the same $x$ and the same big field. So Lemma 9.60.1 gives $\tau_x(F') = \tau_x(F) = 2$. A pair of $(\mathrm O)_G$ has $\tau = 1$.

(2) By Theorem 9.61.3, part 1, $Y$ is dense over $K_0(z)$, so $Y \in L_z$ and $F = K_0(Y, z) \subseteq L_z$. For the members of Corollary 9.61.4 this is the proof of that corollary. For Theorem 9.61.13, part 2, we have $z = b + x'$ with $b = \mu A$ and $Y = \varphi(A) \in K_0(A) = K_0(b)$, so Theorem 9.61.3 applies. For the family $\mathcal{C}$ with $x' \in \hat K_0$, Proposition 9.64.13, part 2, gives $Y \in h(K_0(b))$, and Theorem 9.61.3 applies again. In each case $\tau(F) = 1$ (Theorem 9.61.3, part 2). So $z \notin \operatorname{cl}(\emptyset)$, since otherwise $F \subseteq L_z \subseteq \operatorname{cl}(\emptyset)$ and $\tau(F) = 0$. The field $F'$ is algebraic over $F \subseteq L_z$, and $z \in \hat F \subseteq \hat F'$. Theorem 9.66.1, part 2, applied to $F'$, gives (C) at an element of $F'$.

(3) There is nothing to prove.

(4) The claim on kind (K1) is Proposition 9.66.7, part 1. For the field $F$ of Theorem 9.71.8, (C) fails (the remark after Corollary 9.66.14). If $F' \subseteq L_V$ for some $V \in \hat F'$, then $F \subseteq L_V$ with $V \in \hat F' = \hat F$, because $F'$ is algebraic over $F$ and both are dense in $F'^h$. This is (C) for $F$, a contradiction. $\square$

So the constructions of Sections 9.61 and 9.64 cannot produce a member of kinds (K2) to (K4) directly. They produce fields of data of Target T5, and in $(\mathrm O)_G$ such a field has kind (K1). A member would be a defect extension of one of the fields of part 4. M fails on any such member (Corollary 9.77.3), so a member of kinds (K2) to (K4) would be a counterexample to M on $\mathcal{P}_m$. The tools of this section add the following on such a member $F'$:

- on kind (K2), Question 9.74.6 has a negative answer;
- on kind (K3), (TERM) fails at the field $K'$ of Theorem 9.74.8, and Question 3.59.15 has a negative answer for $F' \subseteq F'K'$;
- on kind (K4b), (N1) or (N2) already fails (Theorem 9.74.10, part 3);
- on kind (K4a), (HR-R) fails at the T5 field of $F'$ (Theorem 9.74.10, part 2).

**Remark 9.74.13 (a search direction for kind (K2)).** This remark is a heuristic. It proves nothing. To find a pair of kind (K2), take a field $F$ of unknown status in (O) whose data are not bi-closed, for example the field of Theorem 9.71.8, which lies in cell 4 (Corollary 9.79.3), if it has no datum of Theorem 9.4.6. Then look for a defect extension $F' \subseteq F^{\mathrm{sep}}$ with $F' \not\subseteq F^h$ such that $F'$ has no datum of Theorem 9.4.6. The first step would be a henselian good pair of $F^h$, from (TERM). For the field of Theorem 9.71.8 no such pair exists (Theorem 9.79.2). The absence of a datum is automatic for a non-(K1) extension (Proposition 9.77.5); the obstacle is to make $F'$ non-(K1). So this is only a direction.

Status: a heuristic of this project from the gapk research notes, labelled as a heuristic by the referee report on them.

This statement is not in Lean.

### What stays open

- Whether kind (K2) is empty (Question 9.77.12). Question 9.74.6, the descent on kind (K2), has a negative answer at each instance (Corollary 9.77.3), and instances exist exactly when kind (K2) is not empty.
- Case (b) of Theorem 9.74.8: whether a pair of kind (K3) can have a presentation whose field lies outside (O) (Remark 9.74.9).
- Whether any of the kinds (K2), (K3) and (K4) is non-empty (Proposition 9.74.12).
- (SEP)$_{\tau=1}$ and (TERM)$_{(\mathrm O),\tau=1}$. (SEP) is the separable statement on cell 2 of Definition 9.24.17, part 5. (TERM)$_{\tau=1}$ is false (Corollary 9.79.5). Corollary 9.76.6, parts 3 and 4, reduces (SEP)$_{\tau=1}$ and (TERM)$_{(\mathrm O),\tau=1}$ to Question 9.59.26 and to (S1) of Section 9.76 on the corresponding data.
- (N1) and (N2), which carry kinds (K1) and (K4b). Status note: Section 9.105 proves (N1) (Corollary 9.105.51, part 4).

### Exercises

1. Let $(F, x) \in (\mathrm O)_G$, and let $(u, v)$ be a henselian good pair of $F^h$. Show that $K_0(u, v)$ lies in cell 2. *Hint:* $\operatorname{dist}(v, K_0(u)) \le \operatorname{dist}(v, K_0(u)^{ac}) < \infty$ by Proposition 9.74.4, part 1. A good element with a finite distance has the transcendental type.
2. Let $(F, x) \in (\mathrm O)_G$, and let $t'$ be a bi-closed henselian presentation of $F^h$. Show that $t'$ is not a henselian good pair. *Hint:* Proposition 9.74.4, part 1, or Lemma 9.66.3 with (H).
3. Let $K \subseteq \mathcal{K} \subseteq K(y_1, y_2)$ with $y_1, y_2$ algebraically independent over $K$ and $\operatorname{trdeg}_K\mathcal{K} = 1$. For $\mathcal{K} = K(y_1^2 + y_2^3, (y_1^2 + y_2^3)^5)$, find $v$ with $\mathcal{K} = K(v)$. *Hint:* the second generator is a power of the first.
4. In the proof of Theorem 9.74.8, part 3 (b), show that $B_1^{ac} = B^{ac}$ and that $\operatorname{dist}(\eta, B_1^{ac}) = \operatorname{dist}(\eta, B^{ac})$. *Hint:* each $x_i$ is algebraic over $B$, so $B_1$ is algebraic over $B$.
5. Let $(F, x) \in (\mathrm O)_G$ be a pair that is not of kind (K1), and let $K$ be a T5 field of $F$. Show that $[F : K] \ge p$. *Hint:* Proposition 11.31.10, parts 2 and 3.
6. Let $F \subseteq F'$ be a finite extension of fields in Setting G with the same $x$ and the same big field. Show that if (C) fails for $F$, it fails for $F'$, and that if (C) holds for $F$ at $V \notin \operatorname{cl}(\emptyset)$, it holds for $F'$ at an element of $F'$. *Hint:* for the first claim, $F \subseteq F'$; for the second, Theorem 9.66.1, part 2.

### What this section does not prove

- It does not prove M on any pair of kind (K2), (K3) or (K4). Section 9.77 shows that M fails on each such pair (Corollary 9.77.3).
- It does not prove (TERM), (SEP), (HR-R), (N1), (N2) or (EX-O), on $\tau = 1$ or elsewhere.
- It does not answer Question 9.74.6 or Question 3.59.15 by itself. Section 9.77 answers Question 9.74.6 in the negative at each instance (Corollary 9.77.3).
- It does not decide whether any of the kinds (K2), (K3) and (K4) is non-empty, or whether case (b) of Theorem 9.74.8 occurs.
- It does not prove the generalized Lüroth theorem. It cites it (Theorem 9.74.2).

### The next step

The first candidate for a pair of kind (K2) is a defect extension of a field of unknown status in (O) whose data are not bi-closed, as in Remark 9.74.13. The field of Theorem 9.71.8 is the natural test, because (C) fails for it and for all its finite extensions. Section 9.77 answers Question 9.74.6 in the negative at each instance, and it turns the search into Question 9.77.12, the emptiness of kind (K2), through the M-gap fields of Corollary 9.77.6.

### Status

- Definition 9.74.1, Lemma 9.74.3, Propositions 9.74.4, 9.74.5 and 9.74.12, Theorems 9.74.8 and 9.74.10, Corollary 9.74.11 and Remarks 9.74.7 and 9.74.9 are results of this project from the gapk research notes. The referee report on those notes checked them and found no wrong result, and we apply its repairs R1 to R13. Repair R12 concerns an earlier note and is reflected in Theorem 9.74.10, part 5.
- Theorem 9.74.8, part 3 (b), is relative to the generalized Lüroth theorem (Theorem 9.74.2), which is known [Ig51], [Sa53], [OS22].
- Question 9.74.6 has a negative answer at each instance (Corollary 9.77.3). Instances exist if and only if kind (K2) is non-empty, which is Question 9.77.12 (open). Remark 9.74.13 is a heuristic.
- The second paragraph after Definition 9.74.1 states the converse on kind (K1) only under a positive answer to Question 3.59.15. Without it, only one direction is proved.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on one observation. A henselian presentation of a field of $(\mathrm O)_G$ is itself a field of the data of T5-R with $\tau = 1$ and without (C) (Lemma 9.74.3). So the statements of Section 9.24 on the data of T5-R reach all pairs of $(\mathrm O)_G$, and not only the fields of (O). The one outside input is the generalized Lüroth theorem: a subfield of transcendence degree one of a purely transcendental extension is simple. For one variable this is Lüroth's theorem. For several variables it is due to Gordan in characteristic $0$ and to Igusa over any field.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations, their minimality and their density in rank one, through (R2) and (R6), in Lemma 9.74.3 and Theorems 9.74.8 and 9.74.10.
- [Ig51] J. Igusa, On a theorem of Lueroth, Mem. Coll. Sci. Univ. Kyoto Ser. A Math. 26 (1951), 251-253. Used: the generalized Lüroth theorem over any field (Theorem 9.74.2), in Theorem 9.74.8, part 3 (b).
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: approximation types, through Definition 3.58.2 and (A), in Lemma 9.74.3 and Proposition 9.74.4.
- [OS22] F. Ollivier and B. Sadik, A simple and constructive proof to a generalization of Lüroth's theorem, Turkish J. Math. (2022), arXiv 2201.11733. Used: Theorem 2, a short proof of Theorem 9.74.2.
- [Sa53] P. Samuel, Some remarks on Lüroth's theorem, Mem. Coll. Sci. Univ. Kyoto Ser. A Math. 27 (1953), 223-224. Used: a field-theoretic proof of Theorem 9.74.2.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: the language of topgebraic closures, through Lemma 9.8.2 and Theorem 9.8.4, in Proposition 9.74.5.
