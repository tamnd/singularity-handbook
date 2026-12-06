---
title: "Separating denominators"
nodes: [SG0000001E, SG0000001H]
sources: [KN13, Mat, Eis95, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Separating denominators

Section 14.15 reduced statement 2 of Remark 14.14.16 to the isolation statement Iso($F'/F$) of Definition 14.15.8. This section attacks Iso($F'/F$). The main case is the test valuations, with $F_n = F(u^{\ell^{-n}}) \subseteq h(F)$ and $\ell \ne p$. We do not prove Iso($F_n/F$). We reduce it to a smaller statement on one function, and we show where the difficulty sits. The results are these.

1. Iso is a condition on denominators (Theorem 14.16.3). A regular local ring $T$ of an affine model $C \supseteq A'$ is the blow-up of an isolated ideal if and only if $C$ has a denominator $h \in A'$ whose divisor through the center does not run into another prime over the center. A divisor of $T$ that is exceptional over $A'$ is in each denominator, so it can block all of them.
2. Merging the components of a monomial denominator (Theorem 14.16.4). If a denominator is a unit times a monomial in a regular system of parameters, one of its parameters separates, and the values of its parameters generate a cyclic group, then Iso holds for the model. The proof adjoins Laurent monomials of value $0$, and the components of the denominator become one component.
3. A downstairs criterion (Proposition 14.16.6). A model regular at its center downstairs gives Iso for $A$, if the product of a denominator and one element of $A$ is a monomial there, with values in a cyclic group.
4. Iso from controlled monomialization (Theorem 14.16.8). If the value group has rational rank one, then Iso($F'/F$) follows from the statement DM($F'$) of Definition 14.16.7: one function becomes a monomial in a regular model whose denominator is also a monomial. Local uniformization on $F$ and DM($F$) also give Iso($F'/F$).
5. For the test valuation of Example 14.9.20, the value group has rational rank one. So Iso($F_n/F$) follows from DM($F_n$) (Corollary 14.16.10). The Kummer form gives an explicit separating element (Example 14.16.11). The test valuation of Example 14.9.22 has rational rank two, and the section does not treat it. Section 14.18 treats it: Theorem 14.18.6 extends Theorem 14.16.8 to each valuation of rank one.

DM($F_n$) is open, and Iso($F_n/F$) is open. The property M of Definition 3.45.3 does not give DM, because a later state of M can have any denominators. Remark 14.16.12 explains this regress. The section does not decide whether HD($F'/F$) implies Iso($F'/F$). It proves that local uniformization on $F$ and DM($F$) give Iso($F'/F$) when the value group has rational rank one (Theorem 14.16.8, part 2).

### The setting

We keep the setting of Section 14.15. So $(F, \nu)$ is a valued function field over $k$, $F'$ is a finite extension of $F$ with $F \subseteq F' \subseteq h(F)$, and $\nu'$ is the valuation of $F'$. We fix a finite $Z' \subseteq \mathcal{O}_{\nu'}$ with $F' = F(Z')$, an affine model $A$ of $\nu$ adapted to $Z'$ (Definition 14.15.1), its center $\mathfrak{p}$, the integral closure $A'$ of $A$ in $F'$, and the center $\mathfrak{p}'$ of $\nu'$ on $A'$. The other primes over $\mathfrak{p}$ are the primes $\mathfrak{q} \ne \mathfrak{p}'$ of $A'$ over $\mathfrak{p}$. There are finitely many of them, and none of them contains $\mathfrak{p}'$ [Mat, Theorem 9.3].

By fact (a) of Section 3.45, the extension $h(F)/F$ is immediate. So $\nu'$ and $\nu$ have the same value group $\Gamma$ and the same residue field.

For a subring $R \subseteq \mathcal{O}_{\nu'}$ the *local ring of $R$ at the center* is $R_{\mathfrak{n}}$ with $\mathfrak{n} = \mathfrak{m}_{\nu'} \cap R$. It is the ring of the fractions $a/b$ with $a, b \in R$ and $\nu'(b) = 0$. So if $R_1, R_2 \subseteq \mathcal{O}_{\nu'}$ and each of them lies in the local ring of the other at the center, then the two local rings are equal. We use this rule many times, and Lemma 14.13.5, part 2, is a case of it.

A *separating element* is a nonzero element $g \in \mathfrak{p}'$ that lies in no other prime over $\mathfrak{p}$. If there is another prime over $\mathfrak{p}$, then separating elements exist by prime avoidance, because $\mathfrak{p}'$ lies in no other prime over $\mathfrak{p}$, and an element outside another prime is not $0$. If there is no other prime, then each nonzero element of $\mathfrak{p}'$ is separating. Each separating element $g$ has $\nu'(g) > 0$, so it is not a unit of any local ring at the center.

### Denominators

**Definition 14.16.1 (denominators).** Let $C$ be an affine model of $\nu'$ with $A' \subseteq C$, and let $T$ be its local ring at the center.

1. A *denominator* of $C$ is a nonzero $h \in A'$ with $C \subseteq A'_h$.
2. A denominator $h$ of $C$ is *separating* if, for each minimal prime $\pi$ of $hT$ and each other prime $\mathfrak{q}$ over $\mathfrak{p}$, we have $\pi \cap A' \not\subseteq \mathfrak{q}$.

Status: a definition.

Lean: not in Lean.

Each such $C$ has a denominator. Write $C = A'[c_1, \dots, c_m]$ with $c_i = a_i/b_i$ and $a_i, b_i \in A'$. Then $b_1 \cdots b_m$ is a denominator. If $h$ is a denominator, then so is $hh_1$ for each nonzero $h_1 \in A'$. A denominator $h$ that lies in no other prime over $\mathfrak{p}$ is separating, because each minimal prime of $hT$ contains $h$. Corollary 14.15.7, part 1, is this case.

**Lemma 14.16.2 (changing the chart).** Let $C \supseteq A'$ be an affine model of $\nu'$ with local ring $T$ at the center and with a denominator $h$. Let $c_1, \dots, c_m \in T[1/h] \cap \mathcal{O}_{\nu'}$, and let $T_1$ be the local ring of $T[c_1, \dots, c_m]$ at the center. Then $T_1$ is the local ring at the center of an affine model $C_1 \supseteq C$ of $\nu'$, and $C_1$ has a denominator $h_1$ with $\sqrt{h_1 T_1} = \sqrt{h T_1}$.

Status: proved here.

Lean: not in Lean.

*Proof.* Let $\mathfrak{n}$ be the center of $\nu'$ on $C$, so $T = C_{\mathfrak{n}}$. Choose $N \ge 0$ with $c_i h^N \in T$ for each $i$, and write $c_i h^N = b_i/u_i$ with $b_i, u_i \in C$ and $u_i \notin \mathfrak{n}$. Then $\nu'(u_i) = 0$. Since $C \subseteq A'_h$, there are $M \ge 0$ and $a_i \in A'$ with $u_i = a_i/h^M$. Each $a_i$ is nonzero, because $u_i$ is nonzero. Put $C_1 = C[c_1, \dots, c_m, u_1^{-1}, \dots, u_m^{-1}]$. It lies in $\mathcal{O}_{\nu'}$, because $\nu'(u_i^{-1}) = 0$. It is an affine model of $\nu'$ with $C \subseteq C_1$.

The local rings agree. The elements $c_i$ lie in $T_1$, and the $u_i$ are units of $T \subseteq T_1$. So $C_1 \subseteq T_1$. The ring $T = C_{\mathfrak{n}}$ lies in the local ring of $C_1$ at the center, because the elements of $C \setminus \mathfrak{n}$ have the value $0$. So $T[c_1, \dots, c_m]$ lies in it too. By the rule of the setting, $T_1$ is the local ring of $C_1$ at the center.

The denominator. Put $h_1 = h a_1 \cdots a_m$. Then $u_i^{-1} = h^M/a_i$ and $c_i = b_i u_i^{-1} h^{-N}$ lie in $A'_{h_1}$, and $C \subseteq A'_h \subseteq A'_{h_1}$. So $C_1 \subseteq A'_{h_1}$, and $h_1$ is a denominator of $C_1$. In $T_1$ we have $a_i = u_i h^M$ with $u_i$ a unit. So $h_1 T_1 = h^{1 + mM} T_1$, and the two radicals are equal. $\square$

**Theorem 14.16.3 (isolation is a condition on denominators).** Let $C \supseteq A'$ be an affine model of $\nu'$ with local ring $T$ at the center.

1. If $C$ has a separating denominator, then there is a nonzero ideal $I' \subseteq A'$ with (Iso) of Theorem 14.15.6 and $\mathcal{O}(A', I', \nu') = T$.
2. Conversely, let $I' \subseteq A'$ be a nonzero ideal with (Iso), and let $f \in I'$ be $\nu'$-minimal. Then $f$ is a separating denominator of $C_0 = A'[I'/f]$, and $\mathcal{O}(A', I', \nu')$ is the local ring of $C_0$ at the center.
3. Let $\pi$ be a prime of height one of $T$, put $P = \pi \cap A'$, and assume that $T \not\subseteq A'_P$. Then each denominator of $C$ lies in $\pi$, and $\pi$ is a minimal prime of $hT$ for each denominator $h$. If also $P \subseteq \mathfrak{q}$ for some other prime $\mathfrak{q}$ over $\mathfrak{p}$, then no nonzero ideal $I' \subseteq A'$ with (Iso) has $\mathcal{O}(A', I', \nu') = T$.

Status: proved here, given Lemma 14.13.5 and [Mat, Theorem 9.3].

Lean: not in Lean.

For a regular local ring $T$ with residue field $k$ that contains a finitely generated $k$-algebra with fraction field $F$, the conclusion of part 1, that $T = \mathcal{O}(A', I', \nu')$ for a nonzero ideal $I'$ with (Iso), is equivalent to this: the maximal ideal of $T$ is generated by elements of $F$ (Theorem 9.87.5).

*Proof.* 1. Let $h$ be a separating denominator. Let $\pi_1, \dots, \pi_s$ be the minimal primes of $hT$, with $s \ge 0$, and put $P_j = \pi_j \cap A'$. No $P_j$ lies in an other prime $\mathfrak{q}$, and $\mathfrak{q}$ is prime. So the product $P_1 \cdots P_s$ lies in no other prime (for $s = 0$ the product is $A'$). By prime avoidance there is $g \in P_1 \cdots P_s$ that lies in no other prime. Then $g \in \pi_1 \cap \dots \cap \pi_s = \sqrt{hT}$. Write $C = A'[a_1/h^N, \dots, a_m/h^N]$ with $a_i \in A'$, and choose $K \ge 1$ with $g^K \in h^N T$. Put $I' = (h^N, a_1, \dots, a_m, g^K) \subseteq A'$. It is nonzero, and it has (Iso), because $g^K \in I'$ and $g^K$ lies in no other prime. The elements $a_i/h^N$ lie in $C \subseteq \mathcal{O}_{\nu'}$, and $g^K/h^N$ lies in $T \subseteq \mathcal{O}_{\nu'}$. So $h^N$ is $\nu'$-minimal in $I'$, and $A'[I'/h^N] = C[g^K/h^N]$. This ring lies between $C$ and $T$. By the rule of the setting, its local ring at the center is $T$. So $\mathcal{O}(A', I', \nu') = T$ (Lemma 14.13.5, part 3).

2. The element $f$ is nonzero, and $C_0 \subseteq A'_f$. So $f$ is a denominator of $C_0$. By definition $\mathcal{O}(A', I', \nu')$ is the local ring $T_0$ of $C_0$ at the center (Lemma 14.13.5, part 3). By (Iso) and prime avoidance there is $g \in I'$ that lies in no other prime. Then $g/f \in C_0 \subseteq T_0$, so $g \in f T_0$. Each minimal prime $\pi$ of $f T_0$ contains $g$, so $\pi \cap A'$ contains $g$ and lies in no other prime. So $f$ is separating.

3. The elements of $A' \setminus P$ lie outside $\pi$. So $A'_P \subseteq T_\pi$, and $P A'_P \subseteq \pi T_\pi$. Let $h$ be a denominator of $C$, and assume $h \notin \pi$. Then $h \notin P$, and $C \subseteq A'_h \subseteq A'_P$. Let $c/u \in T$ with $c, u \in C$ and $\nu'(u) = 0$. If $u \in P A'_P$, then $u \in \pi T_\pi \cap T = \pi \subseteq \mathfrak{m}_T$. This is false, because $u$ is a unit of $T$. So $u$ is a unit of $A'_P$, and $c/u \in A'_P$. So $T \subseteq A'_P$, against the hypothesis. So $h \in \pi$. The prime $\pi$ has height one, and $h \ne 0$, so $\pi$ is a minimal prime of $hT$.

Now assume $P \subseteq \mathfrak{q}$, and let $I'$ have (Iso) with $\mathcal{O}(A', I', \nu') = T$. By part 2, $T$ is the local ring of $C_0 = A'[I'/f]$, and $f$ is a separating denominator of $C_0$. The first claim of part 3, for $C_0$, says that $\pi$ is a minimal prime of $fT$. So $P = \pi \cap A' \not\subseteq \mathfrak{q}$. This is a contradiction. $\square$

So Iso for one model $A$ asks for a regular $T$ with a separating denominator. Part 3 shows the obstruction. A prime $\pi$ of height one with $T \not\subseteq A'_{\pi \cap A'}$ is an *exceptional* divisor of $T$ over $A'$. Its image $V(\pi \cap A')$ in $\operatorname{Spec} A'$ is fixed. If that image runs through $\mathfrak{p}'$ and through another prime $\mathfrak{q}$, then $T$ itself can never be the blow-up of an isolated ideal. We must then move to another regular ring. The next theorem does this when the denominator is a monomial.

### Merging the components

**Theorem 14.16.4 (merging the components of a monomial denominator).** Let $C \supseteq A'$ be an affine model of $\nu'$ whose local ring $T$ at the center is regular of dimension $d$, and let $h$ be a denominator of $C$. Assume that $T$ has a regular system of parameters $z_1, \dots, z_d$ and that there is $1 \le r \le d$ with these three properties.

1. $h = v z_1^{a_1} \cdots z_r^{a_r}$ with $v \in T^\times$ and $a_1, \dots, a_r \ge 1$.
2. The values $\nu'(z_1), \dots, \nu'(z_r)$ generate a cyclic subgroup of $\Gamma$.
3. For some $i \le r$, the prime $z_i T \cap A'$ lies in no other prime over $\mathfrak{p}$.

Then there is a nonzero ideal $I' \subseteq A'$ with (Iso) such that $\mathcal{O}(A', I', \nu')$ is regular. So the conclusion of Iso($F'/F$) holds for $Z'$ and $A$.

Status: proved here, given Lemma 14.16.2, Theorem 14.16.3, [Eis95, Chapter 13, Theorem A] and [Mat, Theorem 14.2].

Lean: not in Lean.

*Proof.* Step 1: the lattice. The ring $T$ is dominated by $\nu'$, so $\nu'(z_i) > 0$ for each $i$. Let $\varphi \colon \mathbb{Z}^r \to \Gamma$ be the map $\alpha \mapsto \sum_i \alpha_i \nu'(z_i)$. By property 2 its image is cyclic, and it is not $0$. Let $\delta > 0$ be its generator. Then $\nu'(z_i) = c_i \delta$ with integers $c_i \ge 1$. Choose $e \in \mathbb{Z}^r$ with $\varphi(e) = \delta$. Each $\alpha \in \mathbb{Z}^r$ is $(\alpha - n e) + n e$ with $n = \varphi(\alpha)/\delta$, and $\alpha - ne$ lies in the kernel $L$ of $\varphi$. So $\mathbb{Z}^r = L \oplus \mathbb{Z}e$, and $L$ is free of rank $r - 1$. Let $\lambda_1, \dots, \lambda_{r-1}$ be a basis of $L$. For $\alpha \in \mathbb{Z}^r$ write $z^\alpha = z_1^{\alpha_1} \cdots z_r^{\alpha_r}$. For $i \le r$ we have $z_i^{-1} = (h/z_i)/h$ with $h/z_i \in T$ by property 1. So $z^\alpha \in T[1/h]$, and $\nu'(z^\alpha) = \varphi(\alpha)$. Put $E = z^e$ and $W_j = z^{\lambda_j}$. Then $\nu'(E) = \delta > 0$ and $\nu'(W_j) = 0$, so $E$, $W_j$ and $W_j^{-1}$ lie in $T[1/h] \cap \mathcal{O}_{\nu'}$. The unit vector $\epsilon_i$, for $i \le r$, is $c_i e + \sum_j m_{ij} \lambda_j$ with integers $m_{ij}$, because $\epsilon_i - c_i e \in L$. So
$$z_i = E^{c_i} \prod_j W_j^{m_{ij}} \quad (i \le r).$$

Step 2: the new ring. Let $R = T[E, W_1^{\pm 1}, \dots, W_{r-1}^{\pm 1}]$, let $\mathfrak{n}_1$ be the center of $\nu'$ on $R$, and let $T_1 = R_{\mathfrak{n}_1}$. By Lemma 14.16.2, $T_1$ is the local ring at the center of an affine model $C_1 \supseteq C$ with a denominator $h_1$ such that $\sqrt{h_1 T_1} = \sqrt{h T_1}$. The $W_j$ are units of $T_1$. So by Step 1, $z_i \in E^{c_i} T_1^\times$ for $i \le r$, and $h T_1 = E^{\sum_i a_i c_i} T_1$ with $\sum_i a_i c_i \ge 1$.

Step 3: $T_1$ is regular. Let $\kappa$ and $\kappa_1$ be the residue fields of $T$ and $T_1$, and let $t = \operatorname{trdeg}_\kappa \kappa_1$. The ideal $\mathfrak{n}_1$ contains $\mathfrak{m}_T R$ and $E$. The ring $R/(\mathfrak{m}_T R + E R)$ is generated over $\kappa$ by the images of the $W_j^{\pm 1}$. So it is the quotient of the Laurent ring $\Lambda = \kappa[X_1^{\pm 1}, \dots, X_{r-1}^{\pm 1}]$ by a map $X_j \mapsto W_j$. Let $\mathfrak{P} \subseteq \Lambda$ be the inverse image of $\mathfrak{n}_1$. Then $\Lambda/\mathfrak{P} \cong R/\mathfrak{n}_1$, and its fraction field is $\kappa_1$. The ring $\Lambda$ is a regular affine domain of dimension $r - 1$ over $\kappa$. So $\dim \Lambda/\mathfrak{P} = t$, the prime $\mathfrak{P}$ has height $r - 1 - t$ [Eis95, Chapter 13, Theorem A], and $\mathfrak{P}\Lambda_{\mathfrak{P}}$ is generated by $r - 1 - t$ elements of $\mathfrak{P}$. Lift them to elements $\psi_1, \dots, \psi_{r-1-t}$ of $\mathfrak{n}_1$. Let $J \subseteq T_1$ be the ideal generated by $z_{r+1}, \dots, z_d$, $E$ and the $\psi$. It contains $z_1, \dots, z_r$ by Step 2, so it contains $\mathfrak{m}_T T_1$. The ring $T_1/(\mathfrak{m}_T T_1 + E T_1)$ is a localization of a quotient of $\Lambda$ at the image of $\mathfrak{P}$, and the images of the $\psi$ generate its maximal ideal. So $J = \mathfrak{m}_{T_1}$, and $\mathfrak{m}_{T_1}$ has $(d - r) + 1 + (r - 1 - t) = d - t$ generators. The rings $T$ and $T_1$ are local rings of affine domains over $k$ with fraction field $F'$. So $\dim T = \operatorname{trdeg}_k F' - \operatorname{trdeg}_k \kappa$ and $\dim T_1 = \operatorname{trdeg}_k F' - \operatorname{trdeg}_k \kappa_1$ [Eis95, Chapter 13, Theorem A]. So $\dim T_1 = d - t$. Hence $T_1$ is regular, and $E$ is part of a regular system of parameters of $T_1$. So $T_1/E T_1$ is regular, hence a domain [Mat, Theorem 14.2], and $E T_1$ is prime.

Step 4: the separating denominator. By Step 2, $\sqrt{h_1 T_1} = \sqrt{h T_1} = E T_1$. So $E T_1$ is the only minimal prime of $h_1 T_1$. Take $i$ as in property 3. The prime $z_i T \cap A'$ lies in no other prime, so prime avoidance gives $g \in z_i T \cap A'$ that lies in no other prime. By Step 2, $g \in z_i T \subseteq E T_1$. So $E T_1 \cap A'$ contains $g$, and it lies in no other prime. So $h_1$ is a separating denominator of $C_1$. Theorem 14.16.3, part 1, gives a nonzero $I'$ with (Iso) and $\mathcal{O}(A', I', \nu') = T_1$, which is regular. $\square$

The proof makes the idea of moving the bad divisors work. The bad exceptional divisors of $T$ are components of $V(h)$. In $T_1$ all components of $V(h)$ through the center become the single divisor $V(E)$, and the center of $\nu'$ leaves the other ones. The points $\mathfrak{q}$ of $\operatorname{Spec} A'$ stay fixed, and the center of $\nu'$ moves away from the bad divisors.

**Corollary 14.16.5 (a monomial denominator with a separating factor).** Let $C \supseteq A'$ be an affine model of $\nu'$ whose local ring $T$ at the center is regular, let $h$ be a denominator of $C$, and let $g$ be a separating element. Assume that $hg$ is a unit times a monomial in a regular system of parameters $z_1, \dots, z_d$ of $T$, and that the values of the $z_i$ that divide $hg$ generate a cyclic subgroup of $\Gamma$. This holds when $\Gamma$ has rational rank one. Then there is a nonzero ideal $I' \subseteq A'$ with (Iso) such that $\mathcal{O}(A', I', \nu')$ is regular.

Status: proved here, given Theorem 14.16.4 and [Mat, Theorem 20.3].

Lean: not in Lean.

*Proof.* The element $hg$ is a denominator of $C$, because $C \subseteq A'_h \subseteq A'_{hg}$. Renumber the $z_i$ so that $hg = v z_1^{b_1} \cdots z_r^{b_r}$ with $v \in T^\times$ and all $b_i \ge 1$. The ring $T$ is a unique factorization domain [Mat, Theorem 20.3], and each $z_i$ is a prime element of it. The element $g$ divides $hg$, so $g$ is a unit times $z_1^{c_1} \cdots z_r^{c_r}$ with $0 \le c_i \le b_i$. It is not a unit of $T$, so $r \ge 1$ and some $c_i \ge 1$. Then $g \in z_i T \cap A'$, and $g$ lies in no other prime. Theorem 14.16.4 applies to $hg$. If $\Gamma$ has rational rank one, then each finitely generated subgroup of $\Gamma$ is torsion free of rank at most one, so it is cyclic. $\square$

**Proposition 14.16.6 (a downstairs criterion).** Let $B \supseteq A$ be an affine model of $\nu$ that is regular at its center $\mathfrak{c}$, and let $f \in A$ be nonzero with $B \subseteq A_f$. Let $g$ be a separating element, and let $a \in A \cap g A'$ be nonzero. Assume that $fa$ is a unit times a monomial in a regular system of parameters $x_1, \dots, x_d$ of $B_{\mathfrak{c}}$, and that the values of the $x_i$ that divide $fa$ generate a cyclic subgroup of $\Gamma$. Then there is a nonzero ideal $I' \subseteq A'$ with (Iso) such that $\mathcal{O}(A', I', \nu')$ is regular.

Such an $a$ exists for each $g$. Let $g^m + \alpha_1 g^{m-1} + \dots + \alpha_m = 0$ be an equation of integral dependence over $A$ of the least degree $m$. Then $\alpha_m \ne 0$, because $F'$ is a field, and $\alpha_m = -g(g^{m-1} + \dots + \alpha_{m-1}) \in A \cap g A'$.

Status: proved here, given Lemma 14.15.2, Lemma 3.45.7, Corollary 14.16.5 and [Mat, Theorem 20.3].

Lean: not in Lean.

*Proof.* The ring $B_{\mathfrak{c}}$ is regular, so it is normal, and $B$ is adapted to $Z'$ by Lemma 14.15.2, part 1. Let $B'$ be the integral closure of $B$ in $F'$, and let $T$ be its local ring at the center of $\nu'$. By Lemma 14.15.2, part 2, and Lemma 3.45.7, part 5, the ring $T$ is regular, and $x_1, \dots, x_d$ is a regular system of parameters of $T$. Integral closure commutes with localization, so $A'_f$ is the integral closure of $A_f$ in $F'$. The ring $B'$ is integral over $B \subseteq A_f$, so $B' \subseteq A'_f$, and $f$ is a denominator of $B' \supseteq A'$. Then $h = fa$ is a denominator too. It is a unit times a monomial in the $x_i$. In $T$ we have $a = g g^*$ with $g^* \in A'$, so $g$ divides $h$, and $hg$ divides $h^2$. By unique factorization in $T$ [Mat, Theorem 20.3], $hg$ is a unit times a monomial in the same $x_i$ as $h$. Corollary 14.16.5 applies to $B'$, $h$ and $g$. $\square$

### Controlled monomialization

**Definition 14.16.7 (the statement DM).** Let $(K, \mu)$ be a valued function field over $k$. The statement DM($K$) is: for each affine model $C$ of $\mu$ whose local ring at the center is regular and each nonzero $f \in C$, there are an affine model $C_1 \supseteq C$ of $\mu$ whose local ring $T_1$ at the center is regular and a nonzero $d \in C$ with $C_1 \subseteq C_d$, such that $f$ and $d$ are units times monomials in one regular system of parameters of $T_1$.

Status: a definition. DM($K$) is open for the test valuations and for their fields $F_n$.

Lean: not in Lean.

DM asks for the monomialization of one function, with a monomial denominator. A sequence of blow-ups whose centers lie over $V(f)$ would give such a $d$. In characteristic $0$ one expects DM from the embedded resolution of the divisor of $f$. We have not checked this, and we do not use it.

**Theorem 14.16.8 (Iso from controlled monomialization).** Assume that $\Gamma$ has rational rank one.

1. If DM($F'$) holds, then Iso($F'/F$) holds.
2. If $\nu$ has local uniformization on $F$ and DM($F$) holds, then Iso($F'/F$) holds.

Status: proved here, given Lemma 14.15.2, Theorem 14.16.3, Corollary 14.16.5, Proposition 14.16.6 and [Mat, Theorem 20.3].

Lean: not in Lean.

*Proof.* Fix $Z'$ and an adapted $A$. If there is no other prime over $\mathfrak{p}$, then each denominator is separating, and Theorem 14.16.3, part 1, applies to a model regular at the center: to $B'$ below in part 1, and in part 2 to the integral closure in $F'$ of the model $B$ below, which is regular at the center by Lemma 14.15.2, part 2. So assume that there is another prime, and let $g$ be a separating element.

1. Let $B' \supseteq A'$ be a uniformizing model of $\nu'$, as in Definition 14.15.8, part 2, and let $h_0$ be a denominator of $B'$. Apply DM($F'$) to $B'$ and $f = h_0 g$. This gives $C_1 \supseteq B'$ with a regular local ring $T_1$ at the center and $d \in B'$ with $C_1 \subseteq B'_d$, and $f$ and $d$ are units times monomials in one regular system of parameters of $T_1$. Write $d = d'/h_0^M$ with $d' \in A'$. Then $C_1 \subseteq B'_d \subseteq A'_{h_0 d'}$. So $h = h_0 d'$ is a denominator of $C_1$. The ring $T_1$ is a unique factorization domain [Mat, Theorem 20.3]. In $T_1$ the element $h_0$ divides the monomial $f$, so it is a unit times a monomial, and $d' = d h_0^M$ is a unit times a monomial. So $hg = f d'$ is a unit times a monomial too. Corollary 14.16.5 applies to $C_1$, $h$ and $g$.

2. Local uniformization on $F$ gives an affine model $B \supseteq A$ of $\nu$ that is regular at its center $\mathfrak{c}$. Let $f_0 \in A$ be a denominator of $B$ over $A$, that is, $f_0 \ne 0$ and $B \subseteq A_{f_0}$. Let $a \in A \cap g A'$ be nonzero, as after Proposition 14.16.6. Apply DM($F$) to $B$ and $f_0 a$. This gives $B_1 \supseteq B$, regular at its center $\mathfrak{c}_1$, and $d \in B$ with $B_1 \subseteq B_d$, and $f_0 a$ and $d$ are units times monomials in one regular system of parameters of $(B_1)_{\mathfrak{c}_1}$. Write $d = d'/f_0^M$ with $d' \in A$. Then $B_1 \subseteq B_d \subseteq A_{f_0 d'}$. In the unique factorization domain $(B_1)_{\mathfrak{c}_1}$ the element $f_0$ divides the monomial $f_0 a$, so it is a unit times a monomial. So $d' = d f_0^M$ and $(f_0 d') a = (f_0 a) d'$ are units times monomials. Proposition 14.16.6 applies to $B_1 \supseteq A$, the element $f_0 d'$ and $a$. $\square$

Part 2 gives a partial answer to the question of Section 14.15 whether HD($F'/F$) implies Iso($F'/F$). Assume that $\Gamma$ has rational rank one, that DM($F$) holds and that $\nu'$ has local uniformization on $F'$. Then HD($F'/F$) gives local uniformization on $F$, and part 2 gives Iso($F'/F$). With Corollary 14.15.9, HD($F'/F$) and Iso($F'/F$) are then equivalent. Without DM($F$) the question stays open.

### The test valuations

**Lemma 14.16.9 (the Kummer generator).** Let $(F, \nu)$ be one of the pairs of Examples 14.9.20 and 14.9.22, and let $F_n = F(u^{\ell^{-n}}) \subseteq h(F)$ as in Remark 14.14.16, with $\ell \ne p$. Put $m = [F_n : F]$. Then $m$ divides $\ell^n$, and there are $\theta \in F_n$ and $\varepsilon \in F$ with $F_n = F(\theta)$, $\theta^m = \varepsilon$, $\nu(\varepsilon) = 0$, and $X^m - \varepsilon$ the minimal polynomial of $\theta$ over $F$. The residue $c$ of $\theta$ lies in $k^\times$.

Status: proved here, given fact (a) of Section 3.45.

Lean: not in Lean.

*Proof.* The extension $F_n/F$ is immediate by fact (a), so $\nu(u)/\ell^n = \nu(u^{\ell^{-n}})$ is the value of some $b \in F$. Put $\theta = u^{\ell^{-n}}/b$. Then $\nu(\theta) = 0$, $F_n = F(\theta)$, and $\theta^{\ell^n} = u/b^{\ell^n} \in F$. The field $k = \bar{\mathbb{F}}_p$ contains the $\ell^n$-th roots of unity. Each conjugate of $\theta$ over $F$ is $\zeta \theta$ with $\zeta^{\ell^n} = 1$, and these $\zeta$ form a group of order $m$. So $m$ divides $\ell^n$, the group is the group of the $m$-th roots of unity, and $\varepsilon = \theta^m$ is fixed by the Galois group of $F_n/F$. So $\varepsilon \in F$, and $X^m - \varepsilon$ has $\theta$ as a root and the degree $m$, so it is the minimal polynomial. The residue field of $\nu$ is $k$ in both examples, because $F$ lies in a Hahn field over $k$. So $c \in k$, and $c \ne 0$ because $\nu(\theta) = 0$. $\square$

**Corollary 14.16.10 (Iso for the first test valuation, given DM).** Let $(F, \nu)$ be the pair of Example 14.9.20, and let $F_n$ be as in Remark 14.14.16.

1. The group $\Gamma = \mathbb{Z}[1/(\ell_1\ell_2\ell_3)]$ has rational rank one. So DM($F_n$) implies Iso($F_n/F$).
2. If statement 1 of Remark 14.14.16 holds and DM($F_n$) holds for one large $n$, then $\nu$ has local uniformization on $F$.

Status: proved here, given Theorem 14.16.8, Corollary 14.15.9 and Lemma 3.45.6. Statement 1 and DM($F_n$) are open.

Lean: not in Lean.

*Proof.* 1. The group $\Gamma$ lies in $\mathbb{Q}$. Theorem 14.16.8, part 1, applies. 2. Statement 1 gives M($F_n$) for large $n$, so $\nu$ has local uniformization on $F_n$ by Lemma 3.45.6. Part 1 gives Iso($F_n/F$), and Corollary 14.15.9 gives local uniformization on $F$. $\square$

So for Example 14.9.20 the second input of Remark 14.14.16 can be replaced by DM($F_n$) for one large $n$. Statement 2 is still not proved for it, so its local uniformization still rests on statement 1 and on DM($F_n$). By Corollary 14.17.3, DM($F_n$) alone gives M($F_n$) and local uniformization on $F$, so the hypothesis statement 1 in part 2 is not needed, and DM($F_n$) is at least as strong as the conclusion. For Example 14.9.22 the group $\mathbb{Z}[1/(\ell_1\ell_2)] + \mathbb{Z}\sqrt 2$ has rational rank two. Property 2 of Theorem 14.16.4 then fails for some monomials. So Theorem 14.16.8 does not apply to it. The valuation has rank one, and Theorem 14.18.6 replaces the cyclic group by an archimedean group. So Corollary 14.18.7 gives Iso($F_n/F$) from DM($F_n$) for Example 14.9.22 too.

### Examples

**Example 14.16.11 (the Kummer form gives the separating element).** Keep Lemma 14.16.9, and assume $m > 1$. For $m = 1$ we have $F_n = F$, and there is nothing to prove. Let $A$ be a normal affine model adapted to $\{\theta\}$ with $\varepsilon, \varepsilon^{-1} \in A$. The proof of Lemma 14.15.2, part 1, with $Z = \{\varepsilon, \varepsilon^{-1}\}$, gives such an $A$, because it takes $A$ to be an integral closure. Normality of $A_{\mathfrak{p}}$ alone is not enough here. The ring $A[\theta] \cong A[X]/(X^m - \varepsilon)$ is free over $A$, and it is étale over $A$, because $m$ and $\theta$ are units in it. An étale algebra over a normal ring is normal [Mat, Theorem 23.9, Corollary], so $A' = A[\theta]$. The valuation is zero dimensional, so the residue field of $\mathfrak{p}$ is $k$. The fiber of $A'$ over $\mathfrak{p}$ is $k[X]/(X^m - c^m)$, and $X^m - c^m$ has the $m$ distinct roots $\zeta c$. So the primes over $\mathfrak{p}$ are $\mathfrak{q}_\zeta = \mathfrak{p} A' + (\theta - \zeta c)A'$ for $\zeta^m = 1$, with $\mathfrak{p}' = \mathfrak{q}_1$. The automorphism $\theta \mapsto \zeta^{-1}\theta$ maps $\mathfrak{p}'$ to $\mathfrak{q}_\zeta$, so the decomposition group is trivial.

The element $g = \theta - c$ is separating, because $\theta - c \equiv (\zeta - 1)c \not\equiv 0$ modulo $\mathfrak{q}_\zeta$ for $\zeta \ne 1$. It divides $\theta^m - c^m$, so $a = \varepsilon - c^m$ lies in $A \cap g A'$. The element $a$ is not $0$: otherwise $c \in F$ is a root of $X^m - \varepsilon$, and this polynomial is irreducible of degree $m > 1$. Proposition 14.16.6 gives this criterion. Let $B \supseteq A$ be an affine model of $\nu$ regular at its center, and let $f \in A$ be nonzero with $B \subseteq A_f$. Assume that $f(\varepsilon - c^m)$ is a unit times a monomial in a regular system of parameters of $B$ at its center, and that the values of the parameters that divide it generate a cyclic subgroup of $\Gamma$. Then the conclusion of Iso($F_n/F$) holds for $\{\theta\}$ and $A$. For the pair of Example 14.9.20 the subgroup is cyclic, because $\Gamma$ has rational rank one (Corollary 14.16.5). For the pair of Example 14.9.22 we have $\Gamma \subseteq \mathbb{R}$, so $\nu$ has rank one, and Theorem 14.18.6, part 1, gives the criterion without the hypothesis on the subgroup. The Kummer form is tame, and $A'$ is étale over $A$ at each prime over $\mathfrak{p}$. Étaleness is a local property at each point. The obstruction of Theorem 14.16.3, part 3, is a subvariety through $\mathfrak{p}'$ and $\mathfrak{q}_\zeta$, and étaleness does not see it. The Kummer form gives the element $\varepsilon - c^m$ to monomialize, and the open part is the denominator.

Status: an example. It uses [Mat, Theorem 23.9, Corollary], Proposition 14.16.6 and, for Example 14.9.22, Theorem 14.18.6, part 1, and it adds no claim on the test valuations.

Lean: not in Lean.

**Example 14.16.12 (a regular chart that no isolated ideal reaches).** Take Example 14.15.10. Recall $A = k[x, y, w]$, $A' = k[s, y, w]$ with $x = s^2 - 1$, $\mathfrak{p}' = (s - 1, y, w)$, $\mathfrak{q} = (s + 1, y, w)$, and $\nu'(s - 1) = 1$, $\nu'(w) = 5$, $\nu'(y - xs) = 7$. Let $C = A'[t]$ with $t = (y - xs)/w$. Then $C = k[s, w, t]$, and its local ring $T$ at the center is the localization at $(s - 1, w, t)$.

1. No ideal with (Iso) reaches $T$. Let $\pi = wT$ and $P = \pi \cap A'$. The ideal $(y - xs, w)$ of $A'$ is prime of height two, with quotient $k[s]$, and it lies in $P$. The prime $P$ lies in $\mathfrak{p}'$, which has height three, and it does not contain $s - 1$. So $P = (y - xs, w)$, and $P \subseteq \mathfrak{q}$. The ring $A'_P$ is regular with the regular system of parameters $y - xs, w$. So $t \notin A'_P$, and $T \not\subseteq A'_P$. By Theorem 14.16.3, part 3, no nonzero $I'$ with (Iso) has $\mathcal{O}(A', I', \nu') = T$. The ideal $I' = (y - xs, w)$ of Example 14.15.10 gives this $T$, and it lies in $\mathfrak{q}$.
2. Merging repairs it. The element $g = s - 1$ is separating, and $hg = w(s - 1)$ with $h = w$ is a monomial in the regular system of parameters $s - 1, w, t$. The values $1$ and $5$ generate $\mathbb{Z}$. In the proof of Theorem 14.16.4 we get $\delta = 1$, $e = (1, 0)$, $E = s - 1$ and $W_1 = w/(s - 1)^5$, with the value $0$. So $T_1$ is the local ring at the center of $T[W_1^{\pm 1}]$. This is the ring of Exercise 2 of Section 14.15, with $v = W_1^{-1}$. So the ideal $I'' = (y - xs, w, (s - 1)^5)$ of that exercise has (Iso) and gives $T_1$. It has the form of the proof of Theorem 14.16.3, part 1, with $g^K = (s - 1)^5$.
3. The downstairs chart behaves the same way. Let $B = A[t_N]$ with $t_N = (y - x s_N)/w$ as in Example 14.15.10, so $B = k[x, w, t_N]$ and $B \subseteq A_w$. The norm of $g = s - 1$ is $(s - 1)(-s - 1) = -x$, so $a = x \in A \cap gA'$. The product $wx$ is a monomial in the regular system of parameters $x, w, t_N$ of $B$ at its center. So Proposition 14.16.6 applies. The argument of part 1, with $(y - x s_N, w)$ in place of $(y - xs, w)$, shows that no ideal with (Iso) reaches the local ring of $A'[t_N] = k[s, w, t_N]$ at the center.

Status: an example. It uses Theorems 14.16.3 and 14.16.4 and Proposition 14.16.6.

Lean: not in Lean.

**Remark 14.16.13 (why M does not give DM).** The property M of Definition 3.45.3 gives, for a state $(T, D)$ and a finite set $\Sigma$, a later state $(T_2, D_2)$ in which $\Sigma$ consists of monomials. A later state only needs $T \subseteq T_2$ and the elements of $D$ to be monomials (Definition 3.45.2, part 5). So $T_2$ is the local ring of an affine model $C_2 \subseteq C_{d_2}$ with some $d_2$, and nothing makes $d_2$ a monomial in $T_2$. If we put $d_2$ into $\Sigma$ and apply M again, we get a new state with a new denominator $d_3$. We see no way to stop this regress. The denominator matters, because each exceptional divisor of $T_2$ over $A'$ contains each denominator, and Theorem 14.16.3, part 3, forbids those whose image runs into another prime. So DM is the precise part of Iso that M does not reach. Section 14.17 proves the converse direction in rational rank one: DM($K$) gives M($K$) when $K$ has a state (Proposition 14.17.2). So for Example 14.9.20, DM($F_n$) contains statement 1 (Corollary 14.17.3). Whether M gives DM is Question 14.17.6. Section 14.18 shows that M gives DM up to one monomial element of a relative denominator ideal (Proposition 14.18.11), and it names the obstruction (Remark 14.18.13). Section 14.19 shows that only the exceptional prime divisors of $T_2$ matter: DM asks that they be coordinate hyperplanes of a regular system of parameters in which $f$ is a monomial (Corollary 14.19.4).

Status: a remark. It adds no claim.

Lean: not in Lean.

**Remark 14.16.14 (the three ideas).** We tested three ideas for Iso.

1. Separate by an element. Adding $g^K$ to the ideal keeps the local ring when $g$ lies in the radical of the denominator, as in the proof of Theorem 14.16.3, part 1. A product does not help: $I' J'$ lies in $\mathfrak{q}$ if $I'$ does. So the sum $I' + (g^K)$ is the useful form, and Theorem 14.16.3 says exactly when some ideal of this kind works.
2. Move the strict transforms. The primes $\mathfrak{q}$ are points of $\operatorname{Spec} A'$, and they do not move. The image in $\operatorname{Spec} A'$ of an exceptional divisor is fixed too. What can move is the center of $\nu'$, away from the bad divisors. Theorem 14.16.4 does this when the denominator is a monomial and the values are in a cyclic group.
3. Use the Kummer form. It gives an explicit separating element and the element $\varepsilon - c^m$ of $A$ (Example 14.16.11). It is tame and étale, but étaleness is local, and the obstruction is a subvariety through two points.

Kuhlmann and Novacoski [KN13, Theorem 1.2] write each finite extension inside the henselization as $F(a)$ with a henselian element $a$, and [KN13, Proposition 4.1] carries regularity up along it. Both are ascent results, and they do not control the other primes over the center.

Status: a remark. It adds no claim beyond Theorems 14.16.3 and 14.16.4.

Lean: not in Lean.

### Exercises

1. Let $C \supseteq A'$ be an affine model with a denominator $h$ that lies in no other prime over $\mathfrak{p}$. Show that $h$ is separating, and deduce Corollary 14.15.7, part 1, from Theorem 14.16.3, part 1.
2. Let $I', J' \subseteq A'$ be nonzero ideals. Show that $I' J'$ has (Iso) if and only if both $I'$ and $J'$ have (Iso). Hint: the primes $\mathfrak{q}$ are prime.
3. In Example 14.16.12, show that each denominator of $C = A'[t]$ lies in $wA'$. Hint: $(A' :_{A'} t) = wA'$, because $y - xs$ and $w$ have no common factor in $A'$.
4. In Example 14.16.11 with $m = 2$, write down $A'$, the two primes over $\mathfrak{p}$ and the element $a$. Check that $a$ is the norm of $g$ up to sign.
5. Let $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2$, $r = 2$, $\nu'(z_1) = 1$ and $\nu'(z_2) = \sqrt 2$. Show that the map $\varphi$ of the proof of Theorem 14.16.4 is injective, so its image is not cyclic. Show that there is no Laurent monomial $E$ in $z_1, z_2$ such that $z_1$ and $z_2$ are both positive powers of $E$ times monomials of value $0$. So Step 1 of the proof fails without property 2.

### What this section does not prove

- It does not prove Iso($F'/F$) or HD($F'/F$) for any extension where they are not trivial. Theorem 14.16.8 proves Iso($F'/F$) from DM($F'$), or from local uniformization on $F$ and DM($F$), when $\Gamma$ has rational rank one.
- It does not prove DM($K$) for any field $K$. DM($F_n$) is open for the test valuations.
- It does not prove Iso($F_n/F$) or statement 2 of Remark 14.14.16 for the test valuations. For Example 14.9.20 it reduces Iso($F_n/F$) to DM($F_n$). For Example 14.9.22, whose group has rational rank two, it gives no reduction. Section 14.18 gives the same reduction for it (Corollary 14.18.7).
- It does not prove statement 1 of Remark 14.14.16. Section 14.17 proves it for the test valuations up to a change of level (Theorem 14.17.10).
- It does not decide whether HD($F'/F$) implies Iso($F'/F$) in general. It proves the implication under DM($F$) and rational rank one, given local uniformization on $F'$.
- It does not decide whether M($F'$) implies DM($F'$) (Remark 14.16.13). Section 14.17 proves the converse in rational rank one, for fields with a state (Proposition 14.17.2). Section 14.18 proves the converse for each value group (Proposition 14.18.2).
- It does not prove kernel K3, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Definitions 14.16.1 and 14.16.7: definitions. DM($K$): open.
- Lemma 14.16.2: proved here.
- Theorem 14.16.3: proved here, given Lemma 14.13.5 and [Mat, Theorem 9.3].
- Theorem 14.16.4: proved here, given Lemma 14.16.2, Theorem 14.16.3, [Eis95, Chapter 13, Theorem A] and [Mat, Theorem 14.2].
- Corollary 14.16.5: proved here, given Theorem 14.16.4 and [Mat, Theorem 20.3].
- Proposition 14.16.6: proved here, given Lemma 14.15.2, Lemma 3.45.7, Corollary 14.16.5 and [Mat, Theorem 20.3].
- Theorem 14.16.8: proved here, given Lemma 14.15.2, Theorem 14.16.3, Corollary 14.16.5 and Proposition 14.16.6.
- Lemma 14.16.9: proved here, given fact (a) of Section 3.45.
- Corollary 14.16.10: proved here, given Theorem 14.16.8, Corollary 14.15.9 and Lemma 3.45.6. Its inputs statement 1 and DM($F_n$) are open.
- Examples 14.16.11 and 14.16.12: examples. Remarks 14.16.13 and 14.16.14: remarks.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The isolation condition (Iso) and the descent of Theorem 14.15.6 come from Section 14.15. The merging in Theorem 14.16.4 is a toric chart: it adjoins the Laurent monomials of value $0$ in the parameters that divide the denominator. Zariski used such monomial transforms in his proof of local uniformization in characteristic $0$. We do not cite a source for the form used here, and the proof is complete.

- [KN13] F.-V. Kuhlmann and J. Novacoski, Henselian elements, with an appendix by H. Knaf, J. Algebra 418 (2014), 44-65, arXiv 1311.6155. Used: Theorem 1.2 and Proposition 4.1, in Remark 14.16.14, for comparison only.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 9.3, incomparability, in the setting; Theorem 14.2, a regular local ring modulo part of a regular system of parameters is regular, in Theorem 14.16.4; Theorem 20.3, a regular local ring is a unique factorization domain, in Corollary 14.16.5, Proposition 14.16.6 and Theorem 14.16.8; Theorem 23.9 and its corollary, normality along an étale map, in Example 14.16.11.
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Springer, 1995. Used: Chapter 13, Theorem A, the dimension of an affine domain and of its local rings, in Theorem 14.16.4.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: through Example 14.15.10, in Example 14.16.12.
