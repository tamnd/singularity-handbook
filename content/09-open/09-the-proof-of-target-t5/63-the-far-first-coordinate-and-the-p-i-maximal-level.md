---
title: "The far first coordinate and the p.i.-maximal level"
nodes: []
sources: [ER2, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The far first coordinate and the p.i.-maximal level

Section 9.48 studies the purely inseparable steps of $N_2 = F^h$ and the termination (TERM) of the algebraic type. It leaves two points open. The first point concerns the class 1(b) of Proposition 9.24.34. Proposition 9.48.2, part 4, excludes proper purely inseparable extensions of $N_2$ from this class when $N_1$ is p.i.-maximal, but only under the extra hypothesis $N_1^{sep} \cap N_2 = N_1$. The text after its proof asked for an example in which this hypothesis fails and the conclusion fails too. The second point concerns the first coordinate. (TERM) asks for a henselian good pair, that is a first coordinate $s_1$ and a second coordinate that is good over $h(k(x, s_1))$. The pair $(t_1, t_2)$ does not qualify on cells 3 and 4, so the first coordinate must be new. Section 9.60 shows that no field of (O2) has a henselian good pair at all (Corollary 9.60.7). So the question is which constructions of a new first coordinate work off (O2), and why each of them fails on (O2).

Part A answers the first point for every prime $p$. Let $Y$ be a series of Section 9.33 whose exponents all lie in one nonzero class modulo $p\Gamma_0$, and put $S = \varphi(Y)$. The series $S$ has two recurring classes, $0$ and the class of $Y$, and its class series $W_0$ is $Y$ itself. The distance of $Y$ to $h(K_\Delta(S))$ is $0$ at every admissible $\Delta$, so case (b) of Theorem 9.41.13 holds for the base $S$ (Lemma 9.63.1). These are the first bases where that case is checked. The datum of Hahn type with $t_1 = S$ and $t_2 = Y + z$ then has a p.i.-maximal first level $N_1$, and $N_2$ has a proper immediate purely inseparable extension $N_2(W)$ of class 1(b) (Theorem 9.63.2). The separable part of this extension over $N_1$ is the Artin-Schreier step $N_1(Y)$, which lies inside $N_2$. So the extra hypothesis of Proposition 9.48.2, part 4, cannot be dropped. The step $N_2(W)$ is henselian rational with $x$ kept, so no proved result changes (Remark 9.63.3).

Part B treats the first coordinate. Kaplansky's construction of a limit of a pseudo Cauchy sequence of algebraic type suggests a chain. Start with $N_1$ and $t_2$. If $t_2$ is not good over the current field, subtract an element $\beta$ of $N_2$ that is algebraic over the field and at least as close to $t_2$ as the field, and adjoin $\beta$. If FIN at $E$ holds, the chain stops, and Proposition 9.24.26 turns its last field into a first level. So FIN at $E$ and a condition (CN) on the existence of such elements give a henselian good pair with its first coordinate in $A(E)$ (Proposition 9.63.6). On (O2) this is impossible. So on (O2) every maximal chain meets an element of algebraic type with no such element in $N_2$ (Corollary 9.63.7). Henselian good pairs are closed upward along first levels (Proposition 9.63.9). An algebraically maximal first level gives nothing on (O2): its first coordinate lies in no pair of generators (Corollary 9.63.10).

The section does not prove (TERM), and it does not decide whether (O2) is empty. Part A uses no outside input beyond the results cited by number. Part B is relative to Theorem 4.1.2 where it uses Proposition 9.24.26, It needs no input from Lemma 2.6.11 where it uses separable-algebraically maximal fields: on (O2) these first levels are algebraically maximal (Corollary 9.59.5).

### Setting

Part A works in the Setting of Section 9.33, which Section 9.41 also uses. So $p$ is a prime, $k$ is an algebraically closed field of characteristic $p$, $\Gamma_0 \subseteq \mathbb{R}$ is free of rank $r \ge 2$ with a basis $g_1, \dots, g_r$ of positive elements, $K_0 = k(u^{g_1}, \dots, u^{g_r})$, $H = k((u^{\Gamma_0}))$ and $\mathbb{M} = k((u^{\mathbb{Q}\Gamma_0}))$. Henselizations and algebraic closures are taken in $\mathbb{M}$. We write $\varphi(X) = X^p - X$. The admissible groups $\Delta$, the fields $K_\Delta$ and $H_\Delta$, the classes $[g] \in \Gamma_0/p\Gamma_0$, the box representatives $g_\rho$ with $g_0 = 0$, the recurring classes, the normalization and the class series $Y_\rho$ and $W_\rho$ are as there. Each field between $K_\Delta$ and $H_\Delta$ has the value group $\Delta$ and the residue field $k$. The field $H$ is henselian, so it contains the henselization of each of its subfields.

Other series. We apply the results of Section 9.33 and Section 9.41 to series other than $Y$. For a normalized series $S = \sum_jc'_ju^{-\delta'_j}$ of the Setting we write $R(S)$ for its set of recurring classes, $Y_\rho(S)$ and $W_\rho(S)$ for its class series, and $L_\Delta(S) = h(K_\Delta(S))$. As in Section 9.41, $D_\Delta(f) = \operatorname{dist}(f, L_\Delta(S))$ for $f \in \mathbb{M}$, and we say that $D_\Delta(f)$ is attained if $\nu(f - d) = D_\Delta(f)$ for some $d \in L_\Delta(S)$.

One-class series. A *one-class series* is a normalized series $Y = \sum_nc_nu^{-\delta_n}$ of the Setting with exactly one recurring class $\rho_0$. By the normalization, every $\delta_n$ lies in $\rho_0$. We always assume $\rho_0 \ne 0$, and we put $g = g_{\rho_0}$ and
$$W = W_{\rho_0}(Y) = \sum_nc_n^{1/p}u^{(g - \delta_n)/p} \in H, \qquad W^p = u^gY.$$
Section 9.33 calls this element $Z$ (Proposition 9.33.30). Section 9.41 uses $Z$ for $Y^{1/p}$, so we call it $W$. One-class series exist for every $p$ and every class $\rho_0 \ne 0$. A subgroup of $\mathbb{R}$ is either cyclic or dense, and $p\Gamma_0$ is free of rank $r \ge 2$, so $p\Gamma_0$ is dense in $\mathbb{R}$, and so is the coset $g + p\Gamma_0$. So we can choose $\delta_n \in (g + p\Gamma_0) \cap (2^{-n-1}, 2^{-n})$ for each $n \ge 1$, and any $c_n \in k^\times$. Then $(\delta_n)$ decreases strictly to $0$, and every $\delta_n$ lies in $\rho_0$. Example 9.33.31, parts (1) and (2), gives one-class series with $\rho_0 = [1]$ for $p = 2$ and $p = 3$.

Data of Hahn type. Definition 9.33.45 is stated in Part G of Section 9.33 for $p = 2$. The Setting of Section 9.37 reads it for every prime $p$, in its paragraph on the material of Section 9.33, and Corollary 9.37.6 uses it in this form. So a *datum of Hahn type* is a pair $(Y, z)$ with $Y$ a series of the Setting, $z \in H$, $\nu(z) > 0$ and $z$ transcendental over $B = K_0(Y)$. We put $t_1 = \varphi(Y)$, $t_2 = Y + z$, $E = K_0(t_1)$, $U = K_0(t_2)$ and $F = K_0(t_1, t_2)$. With $x = (u^{g_1}, \dots, u^{g_r})$, $m = r$ and $\Gamma = \Gamma_0$, these are data of Target T5 in the Setting of Section 9.37, inside $\mathbb{M}$. We put $N_1 = h(E)$ and $N_2 = h(F)$.

Part B uses the Setting of Section 9.48. So $(F, \nu, x, t_1, t_2)$ are data of Target T5 with $x = (x_1, \dots, x_m)$, $K_0 = k(x)$, $E = K_0(t_1)$, $U = K_0(t_2)$, $\lambda_1 = \operatorname{dist}(t_1, K_0)$ and $\lambda_2 = \operatorname{dist}(t_2, E)$. The field $\tilde\Omega$ is an algebraic closure of $\hat F$, $h(A)$ is the henselization of a subfield $A$ in $\tilde\Omega$, $N_1 = h(E)$ and $N_2 = h(F)$. The *squeeze* says that each subfield of a finite immediate extension of $N_2$ that contains $K_0$ is immediate over each of its subfields that contain $K_0$. Pairs of generators, first levels, the three kinds of maximality, the class 1(b) of Proposition 9.24.34, henselian good pairs and the statement (TERM) are as in the Setting of Section 9.48 and Definition 9.24.17. An element $y \in \tilde\Omega$ that is transcendental over a field $L$ is *good* over $L$ if it is dense or of transcendental type over $L$, as in Section 9.4. We put $A(E) = E^{ac} \cap N_2$ and $A(U) = U^{ac} \cap N_2$, as in Section 9.19. FIN at $E$ means $[A(E) : N_1] < \infty$, and FIN at $U$ means $[A(U) : h(U)] < \infty$. The class (O2) is the class of the fields of (O) with $\tau(F) = 2$. By Remark 9.19.1 these are the fields of cell 4 with $\tau(F) = 2$ on which M fails. In particular a field of (O2) is a field of data of T5-R in cell 4.

We use these results of other sections by number.

- Lemma 2.6.11 ([ER2, Lemma 4.6]), Volume 3, Theorem 3.1.4 (Ostrowski) and Proposition 3.4.14, and Lemma 3.57.1.
- Lemmas 9.1.2, 9.2.2, 9.6.1 and 9.6.5, Theorem 9.11.10 and Remark 9.19.1.
- Lemmas 9.24.15 and 9.24.16, Definition 9.24.17, Propositions 9.24.18, 9.24.26, 9.24.28 and 9.24.34, and the fact (HA) of the Setting of Section 9.24.
- The Setting of Section 9.33, Lemma 9.33.6, Propositions 9.33.30 and 9.33.40 with the paragraph after its proof, Example 9.33.31 and Definition 9.33.45.
- The Setting of Section 9.37, Corollary 9.37.6 and Theorem 9.39.6.
- Lemma 9.41.1, Theorems 9.41.13 and 9.41.16, and Proposition 9.41.14.
- Propositions 9.48.1, 9.48.2, 9.48.8 and 9.48.9, Example 9.48.11 and Question 9.48.12.
- Theorem 9.51.5 and Corollary 9.60.7.

### Part A. A p.i.-maximal first level with a purely inseparable step of class 1(b)

The base $S = \varphi(Y)$ of a one-class series looks like a two-class base, but its class series for the class $0$ is the old series $Y$. The distance of $Y$ to the henselization of $K_0(S)$ is $0$, because $Y$ is an Artin-Schreier root of $S$ that cannot be approximated from $K_0(S)$ beyond the value $0$. This is exactly the hypothesis (b) of Theorem 9.41.13, so the first level $N_1 = h(K_0(S))$ has no proper immediate purely inseparable extension. On the other side, $Y$ itself lies in $N_2$, and the purely inseparable element $W$ of Proposition 9.33.30 sits over $h(K_0(Y))$. The lemma checks the hypothesis, and the theorem builds the example.

**Lemma 9.63.1 (the bases $\varphi(Y)$ satisfy case (b) of Theorem 9.41.13).** Let $Y = \sum_nc_nu^{-\delta_n}$ be a one-class series with the class $\rho_0 \ne 0$, and put $S = \varphi(Y)$.

1. $S$ is a normalized series of the Setting, with $R(S) = \{0, \rho_0\}$, $Y_0(S) = Y^p$ and $W_0(S) = Y$. Both $Y$ and $S$ are transcendental over $K_0$.
2. Let $\Delta$ be admissible. Then $D_\Delta(W_0(S)) = \operatorname{dist}(Y, L_\Delta(S)) = 0$, and it is not attained. In particular $Y \notin L_\Delta(S)$.
3. So hypothesis (b) of Theorem 9.41.13 holds for the base $S$ at every admissible $\Delta$, and parts 1 and 2 of that theorem hold for $S$ at every admissible $\Delta$. Part 3 of that theorem holds for $S$, vacuously: $Y_0(S) = Y^p$ does not lie in $L_{\Gamma_0}(S)$.

Status: a result of this project from the hr4 research notes, checked by the referee report on them, after two repairs, which we apply: the proof checks that the $\delta_n$ stay in one nonzero class modulo $p\Delta$, so that Corollary 9.37.6 applies over $K_\Delta$, and part 3 says that it holds only vacuously. The proof uses Corollary 9.37.6, part 1, whose proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) In characteristic $p$,
$$S = Y^p - Y = \sum_nc_n^pu^{-p\delta_n} - \sum_nc_nu^{-\delta_n}.$$
The exponents $p\delta_n$ lie in $p\Gamma_0$ and are pairwise different. No $\delta_m$ lies in $p\Gamma_0$, since $\rho_0 \ne 0$. So all the exponents $p\delta_n$ and $\delta_m$ are pairwise different, and no terms cancel. They are positive, and only finitely many of them exceed any $\varepsilon > 0$. So we can list them as one sequence $(\delta'_j)$ that decreases strictly to $0$, and $S = \sum_jc'_ju^{-\delta'_j}$ with $c'_j \in \{c_n^p, -c_n\} \subseteq k^\times$. So $S$ is a series of the Setting. The exponents $p\delta_n$ lie in the class $0$, and the exponents $\delta_n$ lie in $\rho_0$. Both classes recur, and every exponent lies in one of them. So $S$ is normalized and $R(S) = \{0, \rho_0\}$. The class series of the class $0$ are $Y_0(S) = \sum_nc_n^pu^{-p\delta_n} = Y^p$ and, since $g_0 = 0$,
$$W_0(S) = \sum_n(c_n^p)^{1/p}u^{(0 - p\delta_n)/p} = \sum_nc_nu^{-\delta_n} = Y.$$
By Lemma 9.33.6, part 1, applied to $Y$ and to $S$, both are transcendental over $K_0$.

(2) The group $\Delta$ is free of rank $r$, and it has a basis of positive elements, by the argument in the proof of Theorem 9.41.16: adding a large multiple of a positive basis element to each of the others gives such a basis. The $\delta_n$ lie in $\Gamma_0 \subseteq \Delta$. So $\Delta$, $K_\Delta$, $H_\Delta$ and the same $Y$ satisfy the Setting of Section 9.33 with $\Delta$ in place of $\Gamma_0$. In that Setting the classes are taken in $\Delta/p\Delta$. By Lemma 9.41.1, part 1, $p\Delta \cap \Gamma_0 = p\Gamma_0$. So $g \notin p\Delta$, while $\delta_n - g \in p\Gamma_0 \subseteq p\Delta$. Hence all $\delta_n$ lie in one nonzero class of $\Delta/p\Delta$, and $Y$ is a normalized one-class series of the Setting over $\Delta$. By the paragraph after the proof of Proposition 9.33.40, applied over $\Delta$, there is $z_\Delta \in H_\Delta$ with $\nu(z_\Delta) > 0$ that is transcendental over $K_\Delta(Y)$. So $(Y, z_\Delta)$ is a datum of Hahn type over $\Delta$, and its first generator is $S$. Corollary 9.37.6, part 1, for this datum gives $\nu(Y - c) < 0$ for every $c \in K_\Delta(S)$.

Lower bound. The partial sums $Y_{\le M}$ lie in $K_0 \subseteq L_\Delta(S)$, and $\nu(Y - Y_{\le M}) = -\delta_{M+1}$ increases to $0$. So $D_\Delta(Y) \ge 0$.

Upper bound. Let $d \in L_\Delta(S)$, and assume $\nu(Y - d) \ge 0$. By Lemma 3.57.1, part 1, the henselization $L_\Delta(S)$ of $K_\Delta(S)$ lies in the closure of $K_\Delta(S)$. So there is $c \in K_\Delta(S)$ with $\nu(d - c) > 0$. Then $\nu(Y - c) \ge \min(\nu(Y - d), \nu(d - c)) \ge 0$, against Corollary 9.37.6, part 1. So $\nu(Y - d) < 0$ for every $d \in L_\Delta(S)$. Hence $D_\Delta(Y) = 0$, and it is not attained. Lemma 9.41.1, part 4, gives the non-attainment too, since $Y \in H_\Delta$ and $D_\Delta(Y)$ is finite. In particular $Y \notin L_\Delta(S)$.

(3) By parts 1 and 2, $0 \in R(S)$, $R(S) = \{0, \rho_0\}$ and $D_\Delta(W_0(S)) = 0$. This is hypothesis (b) of Theorem 9.41.13 for the base $S$, with $\rho_1 = \rho_0$. So parts 1 and 2 of that theorem hold at $\Delta$. At $\Delta = \Gamma_0$ part 3 holds too. Its hypothesis is $Y_0(S) \in L_{\Gamma_0}(S)$, and it fails: if $Y^p \in L_{\Gamma_0}(S)$, then $Y = Y^p - S \in L_{\Gamma_0}(S)$, against part 2. $\square$

Corollary 9.48.3 gives p.i.-maximal first levels by another route, under the conditions (H0) and (H2) on the canonical series of $t_1$. The series $S$ fails (H0), since $0 \in R(S)$, so that route does not apply here.

**Theorem 9.63.2 (a p.i.-maximal first level with a proper purely inseparable step of class 1(b)).** Let $p$ be any prime, let $Y$ be a one-class series with the class $\rho_0 \ne 0$, put $g = g_{\rho_0}$ and $W = W_{\rho_0}(Y)$, and let $z \in u^{g_1}k[[u^{g_1}]]$ be transcendental over $B = K_0(Y)$. Such $z$ exist. Then $(Y, z)$ is a datum of Hahn type, with $t_1 = S = \varphi(Y)$ and $t_2 = Y + z$, and:

1. $(x, t_1, t_2)$ are data of T5-R, with $\lambda_1 = \lambda_2 = 0$.
2. $N_1$ is p.i.-maximal.
3. $Y \in N_2 \setminus N_1$, and $L = N_1(Y) = h(B)$ is an immediate Artin-Schreier extension of $N_1$ of degree $p$ inside $N_2$. So $N_1^{sep} \cap N_2 \ne N_1$, and $N_1$ is not algebraically maximal: $S \in \varphi(H) \cap N_1$, but $S \notin \varphi(N_1)$.
4. $W \in H$, $W^p = u^gY \in L$ and $W \notin N_2$. So $N_2(W)/N_2$ is a proper immediate purely inseparable extension of degree $p$.
5. $N_2(W) = N_2L'$ with $L' = L(W) = N_1(Y, W)$, and $[L' : N_1] = p^2$. So $N_2(W)$ lies in the class 1(b) of Proposition 9.24.34.

Status: a result of this project from the hr4 research notes, checked by the referee report on them, after wording repairs, which we apply: the datum of Hahn type is read for every $p$ as in the Setting of Section 9.37, the box representative $g$ is fixed from the start, the element of Proposition 9.33.30 is called $W$, Step 2 cites Lemma 3.57.1, part 1, and part 3 records that $N_1$ is not algebraically maximal. It uses no outside input beyond the results cited by number, and it is not relative to Theorem 4.1.2. It uses Corollary 9.37.6, whose proof has not had an outside reading.

This statement is not in Lean.

*Proof.* The element $z$ exists by the paragraph after the proof of Proposition 9.33.40, with $N = 1$: the field $B$ has finite transcendence degree over $k$. Then $\nu(z) \ge g_1 > 0$, so $(Y, z)$ is a datum of Hahn type. Corollary 9.37.6 gives:

- (C1) $\nu(Y - c) < 0$ for every $c \in E = K_0(S)$;
- (C2) $\lambda_1 = \lambda_2 = 0$;
- (C3) $(x, t_1, t_2)$ are data of T5-R;
- (C4) $Y \in N_2$ and $N_2 = h(B(z))$.

(1) This is (C2) and (C3).

(2) We have $N_1 = h(K_0(S)) = L_{\Gamma_0}(S)$. The group $\Gamma_0$ is admissible. By Lemma 9.63.1, part 3, Theorem 9.41.13, part 1, holds for the base $S$ at $\Delta = \Gamma_0$. So $N_1$ has no proper immediate purely inseparable algebraic extension.

(3) By Lemma 9.63.1, part 2, at $\Delta = \Gamma_0$, $Y \notin N_1$. The roots of $X^p - X - S$ are $Y + i$ with $i \in \mathbb{F}_p$, and none of them lies in $N_1$. An Artin-Schreier polynomial with no root in a field is irreducible over it. So $[N_1(Y) : N_1] = p$, and $N_1(Y)/N_1$ is separable. The field $N_1(Y)$ is algebraic over the henselian field $N_1$, so it is henselian, and it contains $K_0(Y) = B$. So $h(B) \subseteq N_1(Y)$. Conversely, $h(B)$ contains $S = \varphi(Y)$, so it contains $h(K_0(S)) = N_1$, and it contains $Y$. So $L = N_1(Y) = h(B)$. By (C4), $Y \in N_2$, so $L \subseteq N_2$. The field $L$ lies in $H$, so $L/N_1$ is immediate. Hence $Y \in N_1^{sep} \cap N_2$ and $Y \notin N_1$. So $N_1$ has the proper immediate algebraic extension $L$, and it is not algebraically maximal. Finally $S = \varphi(Y)$ with $Y \in H$. If $S = \varphi(y)$ with $y \in N_1$, then $\varphi(Y - y) = 0$, so $Y - y \in \mathbb{F}_p$ and $Y \in N_1$, which is false.

(4) Proposition 9.33.30, for the one-class series $Y$, gives $W \in H$, $W^p = u^gY$ and $W \notin L_\Delta$ for every admissible $\Delta$. In particular $W \notin L_{\Gamma_0} = h(B) = L$. Now $z$ is transcendental over $B$, and $N_2 = h(B(z))$ by (C4). Also $W^p = u^gY \in B \subseteq h(B)$. If $W \in N_2$, then Proposition 9.48.1, part 2, with $e = 1$, gives $W \in h(B)$, which is false. So $W \notin N_2$. The field $H$ is henselian and contains $B(z)$, so $N_2 = h(B(z)) \subseteq H$, and $N_2(W) \subseteq H$. Both $N_2$ and $H$ have the value group $\Gamma_0$ and the residue field $k$. So $N_2(W)/N_2$ is immediate. The minimal polynomial of $W$ over $N_2$ divides $X^p - W^p = (X - W)^p$, so it is $(X - W)^j$ with $1 \le j \le p$. Its coefficient of $X^{j-1}$ is $-jW$. It lies in $N_2$, and $W \notin N_2$, so $j = p$. So $[N_2(W) : N_2] = p$, and $N_2(W)/N_2$ is purely inseparable.

(5) We have $[L : N_1] = p$ by part 3. Also $W \notin L$ and $W^p \in L$, so $[L(W) : L] = p$ by the argument of part 4 over $L$. So $[L' : N_1] = p^2$, and $L'$ is finite over $N_1$. Since $N_1 \subseteq N_2$ and $Y \in N_2$, we get $N_2L' = N_2(Y, W) = N_2(W)$. The extension $N_2L'/N_2$ is immediate by part 4, and $\lambda_1 = 0 < \infty$ by part 1. These are the conditions of the class 1(b) of Proposition 9.24.34. $\square$

The theorem is consistent with Proposition 9.41.14. Part 1 of that proposition predicts that the immediate Artin-Schreier extension $N_1(Y)/N_1$ has $\operatorname{dist}(Y, N_1) = 0$, and Lemma 9.63.1, part 2, proves this directly. Part 4 of that proposition says that an algebraically maximal $L_{\Gamma_0}(S)$ satisfies $\varphi(H) \cap L_{\Gamma_0}(S) = \varphi(L_{\Gamma_0}(S))$. Here this condition fails, through $S$, and indeed $N_1$ is not algebraically maximal. So for the bases $\varphi(Y)$ the inseparable half holds at every $\Delta$, and the Artin-Schreier half fails at $\Gamma_0$.

The theorem says nothing about the cells. By the proof of Corollary 9.37.6, $F$ is the flat field of a generalized Hahn datum with $\lambda = 0$. If $z$ is not in regime (A) for $B$, then $F$ lies in cell 3 by Theorem 9.39.6. The point of the example is the class 1(b), not cell 4.

**Remark 9.63.3 (where part 4 of Proposition 9.48.2 needs its hypothesis).** Keep the data of Theorem 9.63.2.

1. The separable closure of $N_1$ in $L'$ is $L'_s = L = N_1(Y)$, because $L/N_1$ is separable and $L'/L$ is purely inseparable. It is a proper immediate Artin-Schreier extension of $N_1$ inside $N_2$. The proof of Proposition 9.48.2, part 4, uses $L'_s \subseteq N_1^{sep} \cap N_2 = N_1$. This is the step that fails here. Then $L'/L'_s = L(W)/L$ is the immediate purely inseparable extension of Proposition 9.33.30.
2. Proposition 9.48.2, part 3, holds: $N_2(W)$ is not of the form $N_2(c^{1/q})$ with $c \in N_1 \setminus N_1^p$, since such extensions are not immediate. For example, take $c = u^gS \in N_1$. Then
$$\big(u^{g/p}Y - W\big)^p = u^gY^p - u^gY = c,$$
so $c^{1/p} = u^{g/p}Y - W$. Here $\nu(u^{g/p}Y) = g/p - \delta_1$, and $\nu(W) = (g - \delta_1)/p$ is larger, since $\delta_1 > 0$. So $\nu(c^{1/p}) = g/p - \delta_1$. By Lemma 9.41.1, part 1, $g/p \notin \Gamma_0$, since $\rho_0 \ne 0$. So the value lies outside $\Gamma_0$, $c \notin N_1^p$, and $N_1(c^{1/p})/N_1$ is ramified. This agrees with Theorem 9.41.13 for the base $S$, with $d = 0$.
3. Proposition 9.48.2, part 2, holds. Put $b = u^gY$. Since $u^g \in K_0$, $K_0(b, z) = K_0(Y, z) = B(z)$, so $N_2 = h(k(x, b, z))$ and $N_2(W) = N_2(b^{1/p})$. So the step has the form (b) of Proposition 9.24.28 with $s_2 = z$. Its first level is $N_b = h(K_0(b)) = h(B) = L$. As that part says, $b \notin L^p$, since $W \notin L$, and $L$ is not p.i.-maximal, since $L(W)/L$ is a proper immediate purely inseparable extension.
4. The step is henselian rational with $x$ kept: $N_2(W) = h(k(x, z, W))$. Indeed, $h(k(x, z, W))$ contains $W^p = u^gY$, so it contains $Y$ and $B(z)$, so it contains $h(B(z)) = N_2$ and $W$. It lies in $N_2(W)$, since $N_2(W)$ is henselian. Proposition 9.24.28, (b) implies (a), gives the same conclusion. This uses no outside input, while Proposition 9.24.34, part 1(b), in general is relative to Theorem 4.1.2.
5. So the extra hypothesis $N_1^{sep} \cap N_2 = N_1$ of Proposition 9.48.2, part 4, cannot be dropped. Part 4 states this hypothesis, and the repair of Section 9.48 removed the claim without it. So no stated result is wrong, and the proof tree of Target T5 does not change. (PURE) is not needed for (HR-R) anyway: (TERM) and (SEP) give (HR-R) for all data of T5-R (Theorem 9.51.5, part 3).

Status: a result of this project from the hr4 research notes, checked by the referee report on them, with the citation of Theorem 9.51.5 that the report asks for.

This statement is not in Lean.

**Example 9.63.4 (two explicit instances).** Let $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $g_1 = 1$, $g_2 = \sqrt2$ and $\lambda = \sqrt2 - 1$, and write $u_1 = u^1$.

1. Let $p = 2$ and $\delta_n = \lambda^{2n} = (3 - 2\sqrt2)^n$, $c_n = 1$. All $\delta_n$ lie in the class $[1]$ modulo $2\Gamma_0$ (Exercise 7 of Section 9.31), so $Y = \sum_nu^{-\lambda^{2n}}$ is a one-class series with $\rho_0 = [1] \ne 0$ and $g = 1$ (Example 9.33.31, part (1)). Then $S = Y^2 + Y = \sum_n(u^{-2\lambda^{2n}} + u^{-\lambda^{2n}})$, $W = \sum_nu^{(1 - \lambda^{2n})/2}$ with $W^2 = u_1Y$, and $\nu(W) = \sqrt2 - 1$. For any $z \in u_1k[[u_1]]$ transcendental over $K_0(Y)$, the data $x = (u_1, u^{\sqrt2})$, $t_1 = S$, $t_2 = Y + z$ satisfy Theorem 9.63.2. The element $c = u_1S$ has $c^{1/2} = u^{1/2}Y + W$ of value $\frac12 - (3 - 2\sqrt2) = -\frac52 + 2\sqrt2$, which is not in $\Gamma_0$.
2. Let $p = 3$ and $\delta_n = \lambda^{8n} = (577 - 408\sqrt2)^n$, $c_n = 1$. Then $\lambda^8 \equiv 1$ modulo $3\Gamma_0$, so all $\delta_n$ lie in $[1]$, and $g = 1$ (Example 9.33.31, part (2)). Then $S = Y^3 - Y$, $W = \sum_nu^{(1 - \lambda^{8n})/3}$ with $W^3 = u_1Y$, and $N_2(W)/N_2$ is a proper immediate purely inseparable extension of degree $3$ of class 1(b), while $N_1$ is p.i.-maximal.

Status: a result of this project from the hr4 research notes, checked by the referee report on them, which confirms that Example 9.33.31, parts (1) and (2), are one-class series as needed.

This statement is not in Lean.

### Part B. The center chain, and first levels on (O2)

Kaplansky's theorem says that a pseudo Cauchy sequence of algebraic type with no limit in a field $K$ gives a proper immediate algebraic extension of $K$ (the fact (K4) of the Setting of Section 9.37). In the proof, one adjoins a root of a polynomial that the sequence makes small. Such a root is algebraic over $K$ and at least as close to the limit as $K$ is. If the root lies in $N_2$, we can subtract it from $t_2$ and continue over a larger field. This part makes the construction precise and shows where it stops.

**Definition 9.63.5 (centers and the center chain).** Let the data be data of Target T5.

1. Let $L'$ be a field with $K_0 \subseteq L' \subseteq N_2$, and let $w \in N_2$ be transcendental over $L'$. A *center* of $w$ over $L'$ is an element $\beta \in N_2$, algebraic over $L'$, with $\nu(w - \beta) \ge \operatorname{dist}(w, L')$.
2. (CN$_E$) is the condition: for every field $L'$ with $N_1 \subseteq L' \subseteq A(E)$ and $[L' : N_1] < \infty$, and for every $w \in N_2$ that is transcendental over $L'$ and not good over $L'$, $w$ has a center over $L'$. (CN$_U$) is the same condition with $h(U)$ and $A(U)$ in place of $N_1$ and $A(E)$.
3. A *center chain on side $E$* is a sequence $(L_j, w_j)$, $0 \le j \le J$ with $J$ finite, or $0 \le j < \infty$, such that $L_0 = N_1$, $w_0 = t_2$, and for each $j$ that has a successor, $w_j$ is not good over $L_j$, $\beta_{j+1}$ is a center of $w_j$ over $L_j$, $L_{j+1} = L_j(\beta_{j+1})$ and $w_{j+1} = w_j - \beta_{j+1}$. It is *maximal* if it is infinite, or if it is finite and cannot be prolonged. A center chain on side $U$ is the same with $h(U)$, $t_1$ and $A(U)$ in place of $N_1$, $t_2$ and $A(E)$.

Status: a definition of this project from the hr4 research notes, checked by the referee report on them. The report asks to say "every run of the chain", since the centers are choices; part 3 makes the runs explicit.

This statement is not in Lean.

**Proposition 9.63.6 (FIN and centers give a henselian good pair).** Let the data be data of T5-R with $\tau(F) = 2$, and let $t_2$ have the algebraic type over $E$.

1. Let $(L_j, w_j)$ be a center chain on side $E$. Then $\lambda_1 < \infty$, each $L_j$ is a field with $N_1 \subseteq L_j \subseteq A(E)$ and $[L_j : N_1] < \infty$, each $w_j$ lies in $N_2$ and is transcendental over $L_j$, and $L_j \ne L_{j+1}$ whenever $L_{j+1}$ exists. Under FIN at $E$, every center chain on side $E$ is finite.
2. Assume FIN at $E$ and (CN$_E$). Then every maximal center chain on side $E$ ends at some $J$ with $w_J$ good over $L_J$. There is $V \in L_J \subseteq A(E)$ with $L_J = h(k(x, V))$, and $(V, w_J)$ is a henselian good pair for $N_2$. So (TERM) holds for $F$.
3. Under the hypotheses of part 2, M($F$) holds, and $F$ does not lie in (O).
4. Parts 1 to 3 hold on side $U$, with FIN at $U$ and (CN$_U$), with $V \in A(U)$, and with no hypothesis on the type of $t_1$ over $U$.

Status: a result of this project from the hr4 research notes, checked by the referee report on them. It is relative to Theorem 4.1.2 through Proposition 9.24.26, whose proof has not had an outside reading. Part 3 uses Corollary 9.60.7, part 1.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.24.16, applied to the data $(x, t_1, t_2)$ of $F$ itself, $\lambda_1 = \operatorname{dist}(t_1, K_0) < \infty$. We argue by induction on $j$. For $j = 0$ the claims hold, since $t_2$ is transcendental over $E$ and hence over its algebraic extension $N_1$. Let the claims hold for $j$, and let $(L_{j+1}, w_{j+1})$ exist. The center $\beta_{j+1}$ lies in $N_2$ and is algebraic over $L_j \subseteq E^{ac}$. So $\beta_{j+1} \in A(E)$, and $L_{j+1} = L_j(\beta_{j+1}) \subseteq A(E)$ is finite over $N_1$. Also $w_{j+1} = w_j - \beta_{j+1} \in N_2$. If $w_{j+1}$ were algebraic over $L_{j+1}$, then $t_2 = w_{j+1} + \beta_1 + \dots + \beta_{j+1}$ would be algebraic over $L_{j+1} \subseteq E^{ac}$, so algebraic over $E$. This is false, since $t_1$ and $t_2$ are algebraically independent over $K_0$. It remains to show $\beta_{j+1} \notin L_j$. The field $L_j(w_j)$ lies in $N_2$ and contains $K_0$, so by the squeeze $L_j(w_j)/L_j$ is immediate. Also $w_j \notin L_j$. By Lemma 9.2.2, part 1, the set $\nu(w_j - L_j)$ has no largest element. Its supremum is $D_j = \operatorname{dist}(w_j, L_j)$. This number is finite, since $w_j$ is not good over $L_j$ and so not dense. An element $\beta \in L_j$ with $\nu(w_j - \beta) \ge D_j$ would give the largest element $D_j$. So $\beta_{j+1} \notin L_j$, and $L_{j+1} \ne L_j$. Under FIN at $E$ the fields $L_0 \subsetneq L_1 \subsetneq \cdots$ lie between $N_1$ and $A(E)$, and each step at least doubles the degree over $N_1$. So the chain has at most $\log_2[A(E) : N_1]$ steps.

(2) Let $(L_j, w_j)_{j \le J}$ be a maximal center chain. By part 1 it is finite. If $w_J$ were not good over $L_J$, then (CN$_E$), applied to $L' = L_J$ and $w = w_J$, would give a center $\beta_{J+1}$, and the chain could be prolonged. So $w_J$ is good over $L_J$. The field $L_J$ is finite over $N_1$, and it is immediate over $N_1$ by the squeeze. Also $\lambda_1 < \infty$, and $K_0(t_1)/K_0$ is immediate. Condition (C1) of Proposition 9.24.26 holds by Lemma 9.1.2, part 1. So Proposition 9.24.26, part 2, with $s_0 = t_1$, $N' = N_1$ and $L' = L_J$, gives $V \in L_J$, transcendental over $K_0$, with $L_J = h(k(x, V))$. The field $h(k(x, V, w_J))$ is henselian and contains $L_J$, so it contains $t_1$ and $\beta_1, \dots, \beta_J$, and it contains $w_J$. So it contains $t_2 = w_J + \beta_1 + \dots + \beta_J$, hence $F$, hence $N_2$. It lies in $N_2$, since $V, w_J \in N_2$. So $N_2 = h(k(x, V, w_J))$. The element $w_J$ is transcendental over $L_J$, hence over $k(x, V)$, and it is good over $h(k(x, V)) = L_J$. So $(V, w_J)$ is a henselian good pair (Definition 9.24.17, part 1). A maximal center chain exists: start with $(N_1, t_2)$ and prolong while possible. So (TERM) holds for $F$.

(3) The data are data of T5-R with $\tau(F) = 2$, and $N_2$ has a henselian good pair by part 2. Corollary 9.60.7, part 1, gives M($F$) and $F \notin$ (O).

(4) Swap the roles. By Lemma 9.24.16, applied to the data $(x, t_2, t_1)$ of $F$, $\operatorname{dist}(t_2, K_0) < \infty$, and $K_0(t_2)/K_0$ is immediate. The proof of parts 1 to 3 then works with $U$, $h(U)$, $A(U)$ and $t_1$ in place of $E$, $N_1$, $A(E)$ and $t_2$, and with Proposition 9.24.26 for $s_0 = t_2$. If $t_1$ is good over $h(U)$, the chain stops at $J = 0$, and $(t_2, t_1)$ is a henselian good pair. On cell 4 the type of $t_1$ over $U$ is algebraic (Theorem 9.11.10, parts 2 and 3), but the proof does not need this. $\square$

**Corollary 9.63.7 (the center chain fails on (O2)).** Let $F$ lie in (O2).

1. FIN at $E$ and (CN$_E$) do not both hold. FIN at $U$ and (CN$_U$) do not both hold.
2. Assume FIN at $E$. Then every maximal center chain on side $E$ is finite and ends at some $J$ such that $w_J$ has the algebraic type over $L_J$ and has no center over $L_J$. The same holds on side $U$ under FIN at $U$.

Status: a result of this project from the hr4 research notes, checked by the referee report on them, after a repair, which we apply: the proof goes through Corollary 9.60.7, and part 2 speaks of every run of the chain. It is relative to Theorem 4.1.2 through Proposition 9.63.6.

This statement is not in Lean.

*Proof.* A field of (O2) is a field of data of T5-R in cell 4 with $\tau(F) = 2$, so $t_2$ has the algebraic type over $E$. So Proposition 9.63.6 applies.

(1) If FIN at $E$ and (CN$_E$) both hold, then Proposition 9.63.6, part 2, gives a henselian good pair for $N_2$. By Corollary 9.60.7, part 3, no field of (O2) has one. The same argument works on side $U$ with Proposition 9.63.6, part 4.

(2) By Proposition 9.63.6, part 1, a maximal chain is finite, and it ends at some $J$. If $w_J$ were good over $L_J$, the proof of Proposition 9.63.6, part 2, would give a henselian good pair, which is excluded as in part 1. So $w_J$ is not good over $L_J$. By maximality, $w_J$ has no center over $L_J$. Since $L_J(w_J)/L_J$ is immediate and $w_J \notin L_J$, the set $\nu(w_J - L_J)$ has no largest element (Lemma 9.2.2, part 1). The element $w_J$ is not dense over $L_J$, and its type is not transcendental, so its type is algebraic. $\square$

**Remark 9.63.8 (a center outside $N_2$).** This remark is a heuristic. It proves nothing. By Corollary 9.63.7, on (O2) the obstruction to the center chain is an element of algebraic type whose centers, if any exist in $\tilde\Omega$, lie outside $N_2$. Theorem 9.63.2 shows the same shape in the purely inseparable direction, on data of Hahn type. Over $L = h(B)$ the element $W$ lies in $H$, it is immediate and algebraic over $L$, and it lies outside $N_2$ (Theorem 9.63.2, part 4). This suggests that on cell 4 the obstruction to (CN$_E$) is a center that lies in a proper immediate extension of $N_2$ and not in $N_2$ itself.

Status: a heuristic from the hr4 research notes. The referee report on them accepts it as a heuristic, and finds Theorem 9.63.2 a fair illustration.

This statement is not in Lean.

The next proposition holds for all data of T5-R. It says that a henselian good pair stays one when the first coordinate is replaced by an element that generates a larger first level.

**Proposition 9.63.9 (henselian good pairs are closed upward).** Let the data be data of T5-R. Let $(s_1, s_2)$ be a henselian good pair for $N_2$, and let $b \in N_2$ with $s_1 \in h(k(x, b))$. Then $(b, s_2)$ is a henselian good pair for $N_2$, and $h(k(x, s_1)) \subseteq h(k(x, b))$.

Status: a result of this project from the hr4 research notes, checked by the referee report on them. It holds in general, not only on (O2). It uses no outside input.

This statement is not in Lean.

*Proof.* Since $N_2 = h(k(x, s_1, s_2))$, the elements $x, s_1, s_2$ are algebraically independent over $k$ (Lemma 9.6.5, part 1). So $s_1$ is transcendental over $K_0$. The element $s_1$ lies in $h(K_0(b))$, so it is algebraic over $K_0(b)$. If $b$ were algebraic over $K_0$, then $s_1$ would be too. So $b$ is transcendental over $K_0$. By the exchange property of transcendence bases, $b$ is algebraic over $K_0(s_1)$. So $K_0(b)^{ac} = K_0(s_1)^{ac}$. The element $s_2$ is transcendental over $K_0(s_1)$, so it is transcendental over $K_0(s_1)^{ac}$, which contains $k(x, b)$.

The field $h(k(x, b, s_2))$ is henselian and contains $k(x, b)$, so it contains $h(k(x, b))$, hence $s_1$. So it contains $k(x, s_1, s_2)$ and its henselization $N_2$. It lies in $N_2$, since $b, s_2 \in N_2$. So $N_2 = h(k(x, b, s_2))$.

Put $N' = h(k(x, s_1))$ and $N_b = h(k(x, b))$. The field $N_b$ is henselian and contains $s_1$, so $N' \subseteq N_b$, and $N_b$ is algebraic over $N'$. The element $s_2$ is good over $N'$. If $s_2$ is dense over $N'$, it is dense over the larger field $N_b$. Otherwise $\operatorname{dist}(s_2, N') < \infty$ and the type of $s_2$ over $N'$ is transcendental. Lemma 9.6.1, part 3, in the algebraically closed field $\tilde\Omega$ of rank one, shows that the type of $s_2$ over $N_b$ is transcendental. In both cases $s_2$ is good over $N_b = h(k(x, b))$. So $(b, s_2)$ is a henselian good pair. $\square$

When $\tau(F) = 2$, Corollary 9.60.7, part 1, goes the other way: it moves the first coordinate of a henselian good pair into $F$. On (O2) both statements are vacuous, since there is no henselian good pair.

The last result concerns part (i) of Question 9.48.12. It strengthens Example 9.48.11, part 3: on (O2) an algebraically maximal first level cannot even be the first level of a pair of generators.

**Corollary 9.63.10 (maximal first levels on (O2)).** Let $F$ lie in (O2). Let $s_1 \in N_2$ be transcendental over $K_0$, and let $N' = h(k(x, s_1))$ be algebraically maximal or separable-algebraically maximal (Corollary 9.59.5: on (O2) the two are the same).

1. No $s \in N_2$ satisfies $N_2 = h(k(x, s_1, s))$. So $s_1$ is a coordinate of no pair of generators of $N_2$.
2. One of $t_1, t_2$, call it $t$, is transcendental over $N'$. Put $N'' = h(k(x, s_1, t))$. Then $N_2/N''$ is finite, immediate and proper, of degree $p^d$ with $d \ge 1$.
3. So on (O2) no pair of generators of $N_2$ satisfies part (i) of Question 9.48.12, and none satisfies the hypotheses of Proposition 9.48.8, of Proposition 9.48.9, or of Corollary 9.48.10.

Status: a result of this project from the hr4 research notes, checked by the referee report on them, after a repair, which we apply: part 1 holds for every $s \in N_2$, through Corollary 9.60.7, and the proof of part 2 follows the proof of Proposition 9.48.9, part 1, which uses only $s_1$. A third claim of the notes, about part (ii) of Question 9.48.12, is left out, since part 3 makes it vacuous. When $N'$ is only separable-algebraically maximal, it is relative to Lemma 9.24.16 and Corollary 9.24.8, through Theorem 9.59.4, part 2, and Corollary 9.59.5, in place of Lemma 2.6.11.

This statement is not in Lean.

*Proof.* (1) Let $s \in N_2$ with $N_2 = h(k(x, s_1, s))$. Then $(s_1, s)$ is a pair of generators of $N_2$ with the first level $N'$. By Lemma 9.6.5, part 1, $s$ is transcendental over $k(x, s_1)$, so it is transcendental over the algebraic extension $N'$. Since $\tau(F) = 2$, we have $\operatorname{dist}(s_1, K_0) < \infty$ (Theorem 9.59.4, part 2), so $N'$ is algebraically maximal (Corollary 9.59.5, part 2). Proposition 9.48.8, part (a), makes $(s_1, s)$ a henselian good pair for $N_2$. By Corollary 9.60.7, part 3, no field of (O2) has one. Since $h(k(x, s, s_1)) = h(k(x, s_1, s))$, the element $s_1$ is not the second coordinate of a pair of generators either.

(2) The field $N_2$ has the transcendence degree $m + 2$ over $k$ (Lemma 9.1.2, part 3), and $N'$ is algebraic over $k(x, s_1)$, of transcendence degree $m + 1$. If $t_1$ and $t_2$ were both algebraic over $N'$, then $F$, and so $N_2$, would be algebraic over $N'$. So some $t \in \{t_1, t_2\}$ is transcendental over $N'$, and $x, s_1, t$ are algebraically independent. The field $F(s_1) = k(x, s_1, t_1, t_2)$ has the transcendence degree $m + 2$ and contains $k(x, s_1, t)$, so it is finite over $k(x, s_1, t)$. The element $s_1 \in N_2$ is algebraic over $F$, so the fact (HA) gives $h(F(s_1)) = N_2(s_1) = N_2$. By Volume 3, Proposition 3.4.14, part 1, the henselization of $F(s_1)$ is $N''F(s_1)$. So $N_2 = N''F(s_1)$ is finite over $N''$. It is immediate by the squeeze. Part 1 with $s = t$ gives $N'' \ne N_2$. The field $N''$ is henselian, and $N_2/N''$ has the ramification index $1$ and the residue degree $1$. So Theorem 3.1.4 gives $[N_2 : N''] = p^d$, and $d \ge 1$.

(3) A pair of generators with an algebraically maximal first level, or a separable-algebraically maximal one (Corollary 9.59.5), would contradict part 1. Proposition 9.48.8, Proposition 9.48.9 and Question 9.48.12, part (i), ask for such a first level, and Corollary 9.48.10 gives one. $\square$

### What stays open

1. (TERM) on cell 4, and whether (O2) is empty. When $\tau = 2$, these two questions are tied by Corollary 9.60.7, part 3. At a center in $F^h$, Corollary 9.63.10 gives that a field of (O2) has first levels that are not algebraically maximal (Corollary 9.67.6).
2. Whether FIN at $E$ and (CN$_E$) hold for some datum of cell 4 off (O2). No datum of cell 4 is known.
3. Case (b) of Theorem 9.41.13 with $D(W_0) > 0$. Lemma 9.63.1 checks the case $D(W_0) = 0$ only for the bases $\varphi(Y)$.
4. The Artin-Schreier half for other bases with $0 \in R$ and $|R| = 2$. For the bases $\varphi(Y)$ it fails at $\Gamma_0$ (Theorem 9.63.2, part 3).
5. Whether a datum with a p.i.-maximal and separable-algebraically maximal first level $N_1$ has a proper immediate purely inseparable extension of $N_2$ that is neither dense nor descended. Proposition 9.48.2, part 4, excludes such extensions from the class 1(b) only.
6. A construction of a henselian good pair on cell 4 off (O2) whose first coordinate is not algebraic over $E$ or over $U$.

### Exercises

1. Show that a subgroup of $\mathbb{R}$ that is not cyclic is dense, and deduce that every coset of $p\Gamma_0$ meets every open interval. *Hint:* let $a$ be the infimum of the positive elements; if $a > 0$, then $a$ lies in the group and generates it.
2. In Example 9.63.4, part 1, write the first four terms of $S$ in order of decreasing absolute value of the exponent, and check that the exponents in the class $0$ are the $-2\lambda^{2n}$. *Hint:* $2\lambda^2 = 6 - 4\sqrt2 > \lambda^2 > 2\lambda^4 = 34 - 24\sqrt2 > \lambda^4$.
3. In Theorem 9.63.2, show directly that $S \notin \varphi(N_1)$ implies that $N_1(Y)/N_1$ has degree $p$. *Hint:* the roots of $X^p - X - S$ are $Y + i$, $i \in \mathbb{F}_p$, and a factor of degree $j$ with $1 \le j < p$ has a coefficient $-jY - c$ with $c \in \mathbb{F}_p$.
4. In Remark 9.63.3, part 2, check that $\nu(W) > \nu(u^{g/p}Y)$, and that $c = u^gS$ is not a $p$-th power in $N_1$. *Hint:* $(g - \delta_1)/p - (g/p - \delta_1) = \delta_1(1 - 1/p)$.
5. In Remark 9.63.3, part 4, show that $x, z, W$ are algebraically independent over $k$. *Hint:* $Y = u^{-g}W^p$, so $K_0(z, W)$ is algebraic over $K_0(Y, z)$.
6. Let $N_1 \subsetneq L_1 \subsetneq L_2 \subsetneq \cdots$ be fields inside $A(E)$ with $[A(E) : N_1] = n < \infty$. Show that the chain has at most $\log_2 n$ steps. *Hint:* the degrees over $N_1$ divide $n$ and increase strictly by an integer factor.
7. In the proof of Proposition 9.63.9, show that if $s_2$ lies in the closure of $N'$, then it lies in the closure of $N_b$. *Hint:* $N' \subseteq N_b$.
8. In Corollary 9.63.10, part 2, explain why $N''$ is henselian and why the ramification index and the residue degree of $N_2/N''$ are $1$. *Hint:* $N''$ is a henselization; both fields contain $K_0$ and lie in $N_2$.

### What this section does not prove

1. It does not prove (TERM), (PURE), Target T5-HR or Target T5-R, and it does not decide whether (O2) is empty.
2. It does not prove FIN at $E$, FIN at $U$, (CN$_E$) or (CN$_U$) for any datum of cell 4.
3. It does not decide the cell of the data of Theorem 9.63.2 when $z$ is in regime (A) for $B$.
4. It does not treat case (b) of Theorem 9.41.13 with $D(W_0) > 0$.
5. It does not construct a henselian good pair whose first coordinate is far from $F$, and it does not show that such a pair is impossible off (O2).
6. It does not prove the separable case of Corollary 9.63.10 without Lemma 2.6.11 in general. On (O2) the lemma is not needed: $\tau = 2$ gives a finite distance (Theorem 9.59.4, part 2), so a separable-algebraically maximal $N'$ is algebraically maximal (Corollary 9.59.5 and Remark 9.59.7).

### The next step

Part A closes a question on the class 1(b), and it gives the first bases for case (b) of Theorem 9.41.13. Part B shows that the natural constructions of a first coordinate are blocked on (O2) for the same reason that (O2) has no henselian good pair. Two steps are in order. First, decide (CN$_E$) over the generalized Hahn data of Section 9.37, where $N_2$ embeds into $H$ and centers can be computed as series. Remark 9.63.8 predicts that the centers leave $N_2$ there. Second, find a base with two recurring classes $0$ and $\rho_1$ and $D(W_0) > 0$, and decide case (b) of Theorem 9.41.13 for it.

### Status

- Lemma 9.63.1, Theorem 9.63.2, Remark 9.63.3, Example 9.63.4, Propositions 9.63.6 and 9.63.9, and Corollaries 9.63.7 and 9.63.10 are results of this project from the hr4 research notes. The referee report on those notes checked them and found no wrong mathematical statement. Definition 9.63.5 is from the same notes. Remark 9.63.8 is a heuristic.
- The section applies every repair of the report: the reading of the datum of Hahn type for every $p$, the box representative from the start, the name $W$, the citation of Lemma 3.57.1, part 1, and the failure of algebraic maximality in Theorem 9.63.2; the classes over $\Delta$ and the vacuous part 3 in Lemma 9.63.1; the citation of Theorem 9.51.5 in Remark 9.63.3; the proof of Corollary 9.63.7 through Corollary 9.60.7 and the words "every maximal center chain"; and the proof of Corollary 9.63.10, part 2, through the proof of Proposition 9.48.9, part 1, with the sharpening of part 1 to every $s \in N_2$.
- Part A uses no outside input beyond the results cited by number. Proposition 9.63.6 and Corollary 9.63.7 are relative to Theorem 4.1.2 through Proposition 9.24.26. Corollary 9.63.10 needs no Lemma 2.6.11 ([ER2, Lemma 4.6]) in the separable case. It uses Corollary 9.59.5 instead, which is relative to Lemma 9.24.16 and Corollary 9.24.8.
- Left out, as the report asks: the statements of the notes on a generation graph of $N_2$ and its connected components, a theorem that excludes henselian good pairs on (O2) from the component of $F$, the corollaries and the question on connectivity that follow from it, a reformulation of (TERM) for $\tau = 2$ that restates Definition 9.24.17 and Proposition 9.24.23, and the heuristics and summary answers of the notes. Their statements about (O2) are vacuous or superseded by Corollary 9.60.7. Two lemmas of the notes on the transfer of M along pairs of generators are Theorem 9.8.9 and Corollary 9.60.6 in other words, and they are not repeated.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first is that the Artin-Schreier root of a one-class series is the class series of the class $0$ of its image: $W_0(\varphi(Y)) = Y$. This turns the distance hypothesis of Theorem 9.41.13 into the bound $\nu(Y - c) < 0$ of Corollary 9.37.6, and it puts an Artin-Schreier defect of the first level inside $N_2$, next to the purely inseparable defect of Proposition 9.33.30. The second is Kaplansky's construction of immediate algebraic extensions from pseudo Cauchy sequences of algebraic type [Kap42], run inside $N_2$ and stopped by FIN.

- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: Lemma 4.6, through Lemma 2.6.11 and Proposition 9.48.8, part (b), only for comparison. Corollary 9.63.10 uses Corollary 9.59.5 in its place.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the fact (K4) of the Setting of Section 9.37, as motivation for Part B, and through Proposition 9.48.8, part (a), in Corollary 9.63.10.
