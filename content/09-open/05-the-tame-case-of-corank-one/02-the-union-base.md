---
title: The union base
nodes: []
sources: [Kuh10, Kuh10b, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The union base

Chapter 4 works over a monomial base $k(z_1, \dots, z_m)$, whose value group is finitely generated. When the value group $G$ of $F$ is not finitely generated, the field $K_\infty$ of Section 3.55 takes this place. It is the henselization of a union of monomial bases. This section defines these unions, proves the facts on their value groups that the chapter uses (Lemma 5.2.2), and proves that their henselizations are algebraically maximal (Theorem 5.2.6). Example 5.2.7 shows that the hypothesis on the orders in $G_0/\Gamma_0$ is needed.

We use the Setting and notation of Section 5.1. In this section all fields lie in a henselian field $L$ that the context fixes, and the henselizations are taken inside $L$. In Section 5.3, $L$ is $H_{G_0}$ or $\Omega_H$, and in Sections 5.4 and 5.5, $L$ is $\Omega$.

### Union base pairs

**Definition 5.2.1 (union base pairs and union bases).** A *union base pair* is a pair $(G_0, \Gamma_0)$ of subgroups of $\mathbb{R}$ with these properties.

1. $\Gamma_0$ has a basis $\gamma_1, \dots, \gamma_m$ of positive real numbers that are linearly independent over $\mathbb{Q}$, and $\Gamma \subseteq \Gamma_0 \subseteq G_0$.
2. Each element of $G_0/\Gamma_0$ has a finite order, and this order is prime to $p$.

A *level* of the pair is a finitely generated group $G_1$ with $\Gamma_0 \subseteq G_1 \subseteq G_0$. The *union base* of the pair is the field $K_{G_0} = k(x^{G_0})$ generated over $k$ by the monomials $x^g$ with $g \in G_0$.

Here $G_0 \subseteq \mathbb{Q}\Gamma_0 = \mathbb{Q}\Gamma$ by part 2, so the monomials $x^g$ are defined. If $G_0$ is finitely generated, then $G_0$ is its own level, and Lemma 5.2.4, part 1, shows that $K_{G_0}$ is a monomial base in the sense of Definition 4.2.1.

**Lemma 5.2.2 (the group lemma).** Let $(G_0, \Gamma_0)$ be a union base pair, and let $E \ge 1$.

1. $G_0 = \Gamma_0 + p^EG_0$, and $\Gamma_0 \cap p^EG_0 = p^E\Gamma_0$.
2. The inclusion gives an isomorphism $\Gamma_0/p^E\Gamma_0 \to G_0/p^EG_0$. So $G_0/p^EG_0 \cong (\mathbb{Z}/p^E)^m$, and the classes of $\gamma_1, \dots, \gamma_m$ form a basis of $G_0/pG_0$ over $\mathbb{F}_p$.
3. $p^{-E}G_0 = p^{-E}\Gamma_0 + G_0$, and $p^{-E}\Gamma_0 \cap G_0 = \Gamma_0$. So $p^{-E}G_0/G_0 \cong p^{-E}\Gamma_0/\Gamma_0 \cong (\mathbb{Z}/p^E)^m$.
4. $\bigcap_{n \ge 0}p^nG_0 = 0$.
5. Each $\varepsilon \in G_0$ with $\varepsilon \ne 0$ is $\varepsilon = p^n\delta$ with a unique $n \ge 0$ and a unique $\delta \in G_0 \setminus pG_0$.
6. $G_0$ is the union of a chain $G_1 \subseteq G_2 \subseteq \cdots$ of levels. Each level $G_i$ is free of rank $m$ and has a basis of positive numbers, $(G_i, \Gamma_0)$ is a union base pair, and $G_i \cap pG_0 = pG_i$.
7. Let $n \ge 1$. Then $G_0/nG_0$ is finite of order at most $n^m$, and the multiplication by $n$ is an isomorphism $n^{-1}G_0/G_0 \to G_0/nG_0$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) Let $g \in G_0$. Take $d \ge 1$ prime to $p$ with $dg \in \Gamma_0$, and integers $a, b$ with $ad + bp^E = 1$. Then $g = a(dg) + p^E(bg)$ with $a(dg) \in \Gamma_0$ and $bg \in G_0$. Next let $\gamma = p^Eh \in \Gamma_0$ with $h \in G_0$. Take $d$ prime to $p$ with $dh \in \Gamma_0$. Write $\gamma = \sum_in_i\gamma_i$ and $dh = \sum_ih_i\gamma_i$ with integers $n_i, h_i$. Then $d\gamma = p^E(dh)$ gives $dn_i = p^Eh_i$ for each $i$, because the $\gamma_i$ form a basis. Since $d$ is prime to $p$, $p^E$ divides $n_i$. So $\gamma \in p^E\Gamma_0$. The other inclusion is clear.

(2) The map $\Gamma_0/p^E\Gamma_0 \to G_0/p^EG_0$ is onto by the first claim of part 1, and injective by the second claim. The group $\Gamma_0/p^E\Gamma_0$ is $(\mathbb{Z}/p^E)^m$ with the basis given by the $\gamma_i$.

(3) Let $g \in p^{-E}G_0$. By part 1, $p^Eg = \gamma + p^Eh$ with $\gamma \in \Gamma_0$ and $h \in G_0$. So $g = p^{-E}\gamma + h$. Let $h \in p^{-E}\Gamma_0 \cap G_0$. Then $p^Eh \in \Gamma_0 \cap p^EG_0 = p^E\Gamma_0$, so $p^Eh = p^E\gamma$ with $\gamma \in \Gamma_0$, and $h = \gamma$, because $\mathbb{R}$ has no torsion. The isomorphisms follow, and the last group is $(\mathbb{Z}/p^E)^m$ with the basis given by the $\gamma_i/p^E$.

(4) Let $\varepsilon$ lie in each $p^nG_0$. Take $d$ prime to $p$ with $d\varepsilon \in \Gamma_0$. For each $n$, $d\varepsilon \in p^nG_0$, so $d\varepsilon \in \Gamma_0 \cap p^nG_0 = p^n\Gamma_0$ by part 1. An element of $\Gamma_0 \cong \mathbb{Z}^m$ that lies in $p^n\Gamma_0$ for each $n$ is $0$. So $d\varepsilon = 0$ and $\varepsilon = 0$.

(5) The groups $p^nG_0$ decrease. By part 4 there is a largest $n$ with $\varepsilon \in p^nG_0$. Write $\varepsilon = p^n\delta$ with $\delta \in G_0$. If $\delta \in pG_0$, then $\varepsilon \in p^{n+1}G_0$, which is false. Let $p^n\delta = p^{n'}\delta'$ with $\delta, \delta' \in G_0 \setminus pG_0$ and $n < n'$. Then $\delta = p^{n' - n}\delta' \in pG_0$, because $\mathbb{R}$ has no torsion. This is false. So $n = n'$, and then $\delta = \delta'$.

(6) $G_0 \subseteq \mathbb{Q}\Gamma$ is countable. Let $g_1, g_2, \dots$ be its elements, and put $G_i = \Gamma_0 + \sum_{j \le i}\mathbb{Z}g_j$. These groups form a chain of levels with the union $G_0$. A level is finitely generated of rational rank $m$, so it is free of rank $m$ by Lemma 3.55.6, part 4. A basis $b_1, \dots, b_m$ with $b_1 > 0$ (after a change of sign) gives the basis $b_1, b_2 + Nb_1, \dots, b_m + Nb_1$, and for a large integer $N$ these numbers are positive. The elements of $G_i/\Gamma_0 \subseteq G_0/\Gamma_0$ have orders prime to $p$, so $(G_i, \Gamma_0)$ is a union base pair. Let $h \in G_0$ with $ph \in G_i$. Take $d$ prime to $p$ with $dh \in \Gamma_0 \subseteq G_i$. Then $h \in G_i$, because $ad + bp = 1$ for some integers $a, b$. So $G_i \cap pG_0 = pG_i$.

(7) Take the chain of part 6. For each $i$, $G_i/(G_i \cap nG_0)$ is a quotient of $G_i/nG_i \cong (\mathbb{Z}/n)^m$, so its order is at most $n^m$. For $i \le j$ the map $G_i/(G_i \cap nG_0) \to G_j/(G_j \cap nG_0)$ is injective, and $G_0/nG_0$ is the union of the images. So the orders increase with $i$, they are bounded by $n^m$, and from some $i$ on the maps are bijective. So $G_0/nG_0$ is finite of order at most $n^m$. The multiplication by $n$ is a bijection $n^{-1}G_0 \to G_0$ that maps $G_0$ onto $nG_0$. $\square$

**Lemma 5.2.3 (the pairs of the chapter).** Let $(G_0, \Gamma_0)$ be a union base pair.

1. Let $G_1$ be a group with $\Gamma_0 \subseteq G_1 \subseteq G_0$. Then $(G_1, \Gamma_0)$ is a union base pair.
2. Let $\lambda \in \mathbb{Q}\Gamma$, and assume that the order $d$ of $\lambda$ modulo $G_0$ is prime to $p$. Then $(G_0 + \mathbb{Z}\lambda, \Gamma_0)$ is a union base pair.
3. Let $n \ge 1$. Then $(n^{-1}G_0, n^{-1}\Gamma_0)$ is a union base pair. In particular $(p^{-E}G_0, p^{-E}\Gamma_0)$ is a union base pair for each $E \ge 1$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) The group $G_1/\Gamma_0$ is a subgroup of $G_0/\Gamma_0$. (2) Let $g + j\lambda$ with $g \in G_0$ and $j \in \mathbb{Z}$. Then $d(g + j\lambda) \in G_0$, and there is $d'$ prime to $p$ with $d'd(g + j\lambda) \in \Gamma_0$. The number $dd'$ is prime to $p$. (3) The numbers $\gamma_i/n$ are positive, linearly independent over $\mathbb{Q}$, and form a basis of $n^{-1}\Gamma_0$, which contains $\Gamma_0 \supseteq \Gamma$. The multiplication by $n$ is an isomorphism $n^{-1}G_0/n^{-1}\Gamma_0 \to G_0/\Gamma_0$. $\square$

The chapter uses these pairs: $(G, \Gamma)$; $(G + \mathbb{Z}\lambda, \Gamma)$ for the distance $\lambda$ of Section 5.3 (part 2); $(p^{-E}G, p^{-E}\Gamma)$ for the radical change (part 3); $(n_0^{-1}G, n_0^{-1}\Gamma)$ for the Kummer extension of Section 5.4 (part 3); and $(G_W, \Gamma)$ in Section 5.5 (part 1).

### The fields

**Lemma 5.2.4 (the fields of a union base pair).** Let $(G_0, \Gamma_0)$ be a union base pair, and let $(G_i)_{i \ge 1}$ be a chain of levels as in Lemma 5.2.2, part 6.

1. Let $G_1$ be a level with a basis $b_1, \dots, b_m$ of positive numbers. Then $K_{G_1} = k(x^{b_1}, \dots, x^{b_m})$, and it is a monomial base in the sense of Definition 4.2.1, with the group $G_1$. Also $K_{G_0} = \bigcup_iK_{G_i}$.
2. On $K_{G_0} \subseteq H_{G_0}$ the valuation is monomial: $\nu(\sum_gc_gx^g) = \min\{g : c_g \ne 0\}$ for a finite sum. The value group of $K_{G_0}$ is $G_0$, and its residue field is $k$.
3. The Hahn field $H_{G_0}$ is henselian. Let $L$ be a henselian field that contains $K_{G_0}$, and put $K_{G_i}^h = h_L(K_{G_i})$. Then $K_{G_0}^h = h_L(K_{G_0}) = \bigcup_iK_{G_i}^h$. In particular $K_{G_0}^h \subseteq H_{G_0}$ for $L = H_{G_0}$.
4. Let $G_0 \subseteq G_1' \subseteq \mathbb{Q}\Gamma$ with $(G_1' : G_0)$ finite. Then $H_{G_1'} = \bigoplus_cx^{\tilde c}H_{G_0}$, where $\tilde c$ runs over a system of representatives of $G_1'/G_0$. So $H_{G_1'}$ is a finite extension of $H_{G_0}$, and for $G_0 = G$ it embeds into $\Omega_H$ over $H_G$, with the unique extension of $\nu$.

Status: elementary, with cited input (Section 3.55 for part 3). We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) Each $g \in G_1$ is $\sum_in_ib_i$ with integers $n_i$, and $x^g = \prod_i(x^{b_i})^{n_i}$. The values $b_i$ are positive, linearly independent over $\mathbb{Q}$, and form a basis of $G_1$, and $\Gamma \subseteq G_1 \subseteq \mathbb{Q}\Gamma$. This is Definition 4.2.1 with $z_i = x^{b_i}$. Each finite set of monomials $x^g$ with $g \in G_0$ lies in some $K_{G_i}$, because the $G_i$ form a chain with the union $G_0$.

(2) Distinct monomials have distinct values in $H_{G_0}$, so the value of a finite sum is the least exponent. A quotient of two such sums has its value in $G_0$, and the value $0$ only if the two least terms have the same exponent. Then the residue is the quotient of the two coefficients, an element of $k$. The value group contains each $g = \nu(x^g)$.

(3) Section 3.55, the paragraph before Lemma 3.55.15, says that the proof of Lemma 3.54.1 uses only that the value group is a subgroup of $\mathbb{R}$. So $H_{G_0}$ is henselian. Put $U = \bigcup_iK_{G_i}^h$. The fields $K_{G_i}^h$ form a chain by Theorem 4.2.11, part 1, so $U$ is a field. It is henselian: a monic polynomial with integral coefficients in $U$ has its coefficients in some $K_{G_i}^h$, and Hensel's lemma (Theorem 4.2.8) in $K_{G_i}^h$ lifts each simple root of its reduction. The field $U$ contains $K_{G_0}$ by part 1. Each henselian subfield of $L$ that contains $K_{G_0}$ contains each $K_{G_i}^h$ (Theorem 4.2.11, part 1), and so it contains $U$. So $U$ is the henselization of $K_{G_0}$ inside $L$.

(4) An element $w \in H_{G_1'}$ splits as $w = \sum_cw_c$, where $w_c$ is the part of $w$ with the support in $\tilde c + G_0$. Its support is well ordered, so $x^{-\tilde c}w_c \in H_{G_0}$. The sum is direct, because the supports of the parts are disjoint. So $[H_{G_1'} : H_{G_0}] = (G_1' : G_0)$. A finite extension of $H_G$ embeds into the algebraic closure $\Omega_H$ over $H_G$. The valuation of $H_{G_1'}$ extends that of $H_G$, so it agrees with the unique extension (Theorem 4.2.11, part 4). $\square$

### Algebraic maximality

**Lemma 5.2.5 (the levels are defectless).** Let $K_1$ be a monomial base in the sense of Definition 4.2.1, and let $L$ be a henselian field that contains $K_1$. Then $K_1^h = h_L(K_1)$ is defectless: each finite extension $L'$ of $K_1^h$ has $[L' : K_1^h] = e(L' | K_1^h)f(L' | K_1^h)$.

Status: known ([Kuh10, Theorem 1.1] with Theorem 2.3 of The defect, as in the derivation of Theorem 4.2.5). We do not reproduce the proofs.

This statement is not in Lean.

*Proof.* This is the derivation that follows Theorem 4.2.5. The field $K_1 = k(z_1, \dots, z_m)$ is a valued function field over $k$ without transcendence defect: its transcendence degree $m$ is the rational rank of its value group, and its residue field is $k$. The trivially valued field $k$ is defectless. So [Kuh10, Theorem 1.1] gives that $K_1$ is a defectless field, and Theorem 2.3 of The defect gives that its henselization is defectless. By fact (a) of Section 3.45 and Lemma 3.52.1, part 3, $h_L(K_1)$ is isomorphic to this henselization as a valued field. $\square$

**Theorem 5.2.6 (algebraic maximality of a union base).** Let $(G_0, \Gamma_0)$ be a union base pair, and let $L$ be a henselian field that contains $K_{G_0}$. Then $K_{G_0}^h = h_L(K_{G_0})$ is algebraically maximal: it has no proper immediate algebraic extension.

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] (Lemma 5.2.5). For the pair $(\Gamma_F, \Gamma)$ of the tame case the statement is also Lemma 3.55.14, part 3, through [Kuh10b, Proposition 2.8]. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Let $L'$ be an immediate algebraic extension of $K_{G_0}^h$, inside an algebraic closure of $L$ with the unique extension of $\nu$, and let $\alpha \in L'$. We show that $\alpha \in K_{G_0}^h$. The field $K_{G_0}^h(\alpha)$ lies in $L'$, so it is a finite extension of $K_{G_0}^h$ with the value group $G_0$ and the residue field $k$. The coefficients of the minimal polynomial of $\alpha$ over $K_{G_0}^h$ lie in some $K_{G_i}^h$, by Lemma 5.2.4, part 3. Put $L_i = K_{G_i}^h(\alpha)$. It is a finite extension of $K_{G_i}^h$, so it is henselian (Theorem 4.2.11, part 4). Its residue field lies between $k$ and the residue field $k$ of $L'$, so it is $k$. Its value group $\Gamma_{L_i}$ lies in $G_0$ and contains $G_i$.

The degree. By Lemma 5.2.5 for the monomial base $K_{G_i}$ (Lemma 5.2.4, part 1), $[L_i : K_{G_i}^h] = (\Gamma_{L_i} : G_i)$, because the residue degree is $1$. Each element of $\Gamma_{L_i}/G_i$ has an order prime to $p$, because $\Gamma_{L_i} \subseteq G_0$ and $\Gamma_0 \subseteq G_i$.

The monomials. Let $\gamma \in \Gamma_{L_i}$. Take $d$ prime to $p$ with $d\gamma \in G_i$, and $a \in L_i$ with $\nu(a) = \gamma$. Then $x^\gamma \in K_{G_0} \subseteq L$, $(x^\gamma)^d = x^{d\gamma} \in K_{G_i} \subseteq L_i$, and $\nu(x^\gamma) = \nu(a)$. Lemma 3.55.10, part 3, with $N = L_i$, $y = x^\gamma$ and $z = a$ gives $x^\gamma \in L_i$. So $K_{G_i}^h(x^{\Gamma_{L_i}}) \subseteq L_i$.

The end. The field $K_{G_i}^h(x^{\Gamma_{L_i}})$ has a value group that contains $\Gamma_{L_i}$. By the fundamental inequality (Theorem 4.2.10), its degree over $K_{G_i}^h$ is at least $(\Gamma_{L_i} : G_i) = [L_i : K_{G_i}^h]$. So $L_i = K_{G_i}^h(x^{\Gamma_{L_i}})$. The monomials $x^\gamma$ with $\gamma \in \Gamma_{L_i} \subseteq G_0$ lie in $K_{G_0}$, and $K_{G_i}^h \subseteq K_{G_0}^h$. So $\alpha \in L_i \subseteq K_{G_0}^h$. $\square$

**Example 5.2.7 (the hypothesis on the orders is needed).** Let $m = 1$, $\nu(x_1) = 1$, $\Gamma_0 = \mathbb{Z}$ and $G_0 = \mathbb{Z}[1/p]$. This is not a union base pair, because $1/p$ has the order $p$ modulo $\mathbb{Z}$, and $\dim_{\mathbb{F}_p}G_0/pG_0 = 0$. Put
$$\tilde\theta = \sum_{i \ge 1}x_1^{-1/p^i} \in H_{G_0}.$$
The support $\{-1/p, -1/p^2, \dots\}$ increases to $0$, so it is well ordered. Then
$$\wp(\tilde\theta) = \sum_{i \ge 1}x_1^{-1/p^{i-1}} - \sum_{i \ge 1}x_1^{-1/p^i} = x_1^{-1}.$$
So $\tilde\theta$ is a root of $X^p - X - x_1^{-1}$ over $K_{G_0}$. Let $G_i = p^{-i}\mathbb{Z}$, and put $\theta_i = \tilde\theta - \sum_{j \le i}x_1^{-1/p^j}$. Then $\wp(\theta_i) = x_1^{-1/p^i}$, and Lemma 4.2.21, part 2, gives $\nu(\theta_i) = -1/p^{i+1} \notin G_i$. So $K_{G_i}^h(\tilde\theta) | K_{G_i}^h$ has the ramification index $p$, and $\tilde\theta \notin K_{G_i}^h$ for each $i$. So $\tilde\theta \notin K_{G_0}^h = \bigcup_iK_{G_i}^h$ (Lemma 5.2.4, part 3, whose proof does not use part 2 of Definition 5.2.1). The roots of the polynomial are $\tilde\theta + c$ with $c \in \mathbb{F}_p$, so it has no root in $K_{G_0}^h$, and it is irreducible. So $K_{G_0}^h(\tilde\theta)$ is an extension of degree $p$ inside $H_{G_0}$, and it is immediate, because $K_{G_0}^h$ and $H_{G_0}$ both have the value group $G_0$ and the residue field $k$. So $K_{G_0}^h$ is not algebraically maximal. In the proof of Theorem 5.2.6 the step "the monomials" fails at the level $G_i$: the index $(\Gamma_{L_i} : G_i) = p$ is not prime to $p$. Also $G_0 = pG_0$, so the reduction $R$ of Lemma 5.3.2 is $0$ on $H_{G_0}$.

This statement is not in Lean.

### What this section does not prove

- The section does not treat groups $G_0$ with $\dim_{\mathbb{F}_p}G_0/pG_0 < m$. Example 5.2.7 shows that Theorem 5.2.6 fails for some of them.
- It does not prove [Kuh10, Theorem 1.1] or Theorem 2.3 of The defect. It quotes them in Lemma 5.2.5.
- It does not prove that the Hahn field is maximal. It uses only that the Hahn field is henselian.

### Status

- Lemmas 5.2.2, 5.2.3 and 5.2.4 are elementary. Lemma 5.2.5 is known.
- Theorem 5.2.6 is a result of this project. The proof is new, and it is not yet in a journal. It had one line by line check by a reader of the project who did not write it, and no false step was found. No outside expert has read it.
- Example 5.2.7 is elementary. We give the computation in full.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The field $K_\infty$ and the tame case are from Section 3.55. There Lemma 3.55.14 proves the algebraic maximality of $K_\infty$ with Theorem 3.55.13. Theorem 5.2.6 gives it again, from the stability theorem at each level, for each union base pair. The chapter needs the other pairs of Lemma 5.2.3.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, in Lemma 5.2.5, with Theorems 2.3 and 5.1 of F.-V. Kuhlmann, The defect, in Commutative Algebra, Springer, 2011, 277-318, arXiv 1004.2135. Compared with the source, as stated in Section 4.1.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: Proposition 2.8 (Theorem 3.55.13), for the comparison with Lemma 3.55.14 only. Theorem 5.2.6 does not use it.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations, the defect and the fundamental inequality, through Sections 3.45 and 3.55.
