---
title: "Blow-ups over the singular locus and toric charts"
nodes: [SG0000001H]
sources: [Mat, CLS, KK05, KK09, Kol07, Mac36, Vaq07, HMOS22]
status: drafted
drafted_by: writer
reviewed_by: []
---

## Blow-ups over the singular locus and toric charts

Section 14.40 proves $(\mathrm{Pt})$ for the discrete valuations of reduced type. The rest of the reduced type in dimension $4$ is open: rank one, $d = 0$, and either rational rank $1$ with a value group that is not finitely generated, or rational rank $2$ or $3$. This section tests four ideas for this rest. It proves what the ideas give, and it states what they do not give. The results are these.

1. Blow-ups whose centers lie over the singular locus compose to one blow-up of an ideal supported in the singular locus (Lemma 14.41.1). So, in rank one, $(\mathrm{Pt})$ above a model $C_0$ is equivalent to this local statement: at each affine model $C \supseteq C_0$, some finite sequence of blow-ups along $\mu$, with centers over the singular locus of $C$, ends at a regular local ring (Theorem 14.41.2). This is the condition on the centers that Kollár states for a strong resolution [Kol07, Section 1, item 5]. No resolution theorem is used.
2. If the rational rank is at least $2$, then for each quadratic sequence along $\mu$ the sum $\sum_i\delta_i$ of Section 14.40 converges, with an explicit bound, after [HOT, Proposition 5.12]. So Lemma 14.40.1, part 2, never applies to rational rank $2$ or $3$ (Proposition 14.41.3). If the sequence reaches $\mathcal{O}_\mu$ and $\Gamma \not\cong \mathbb{Z}$, then $\delta_i \to 0$. In Example 14.40.9 the bound is an equality (Example 14.41.7).
3. The toric chart of Proposition 14.39.8 is a punctual blow-up in each rational rank, if the elements to be uniformized are already monomials in a regular system of parameters (Proposition 14.41.4). So punctual embedded monomialization on a model gives $\mathrm{PLU}$ on that model (Proposition 14.41.5). This is an exact obstruction: the property M of Definition 3.45.3 is the same statement without the word punctual, and it is known only in transcendence degree at most $3$ (Theorem 3.48.7).
4. If a valuation is not an Abhyankar valuation, then no extension of it to a larger function field with trivially valued constants is an Abhyankar valuation (Proposition 14.41.6). So [KK05, Theorem 1.1] cannot be reached by an extension of the function field. The route of Knaf and Kuhlmann through a finite extension [KK09] needs a descent along a finite extension of the function field, and it gives local uniformization, not the punctual form (Remark 14.41.9).

The section also records what key polynomials give for rational rank $1$ (Remark 14.41.10) and why no counterexample to $(\mathrm{Pt})$ in rank one is known (Remark 14.41.11). It does not prove $(\mathrm{Pt})$ for any valuation of reduced type that is not discrete. $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$, kernel G, kernel K3, kernel P, Target T0 and $\mathrm{Res}(p, 4)$ stay open.

### The setting

We keep the settings of Sections 14.39 and 14.40. So $K$ is a field, $E/K$ is a function field of transcendence degree $n$, and $\mu$ is a valuation of $E/K$ with value group $\Gamma_\mu$ and residue field $\kappa_\mu$. Affine models, centers, $\mathcal{O}(C, J, \mu)$, punctual ideals, $\mathrm{PLU}$, fact (A), the intermediate ring lemma, the ideal $\mathfrak{s}(C)$ of the singular locus, quadratic sequences and the numbers $\delta_i$ are as there. The rational rank of $\mu$ is $\operatorname{rr}\Gamma_\mu = \dim_\mathbb{Q}(\Gamma_\mu \otimes \mathbb{Q})$. For $\alpha \in \mathbb{Z}^n$ and elements $x_1, \dots, x_n$ we write $x^\alpha = \prod_ix_i^{\alpha_i}$, and $\langle \alpha, v \rangle = \sum_i\alpha_iv_i$ for $v \in \mathbb{R}^n$.

Let $C \subseteq \mathcal{O}_\mu$ be a Noetherian domain with center $\mathfrak{c}$, and let $\mathfrak{a}$ be a nonzero ideal of $C$. An ideal $J$ of $C$ is *supported in $\mathfrak{a}$ near the center* if $\mathfrak{a}^NC_{\mathfrak{c}} \subseteq JC_{\mathfrak{c}}$ for some $N \ge 1$. A punctual ideal is an ideal supported in $\mathfrak{c}$ near the center. Definition 14.39.4, part 1, asks for an ideal $K'$ supported in $\mathfrak{s}(C)$ near the center with $\mathcal{O}(C, K', \mu)$ regular.

Let $D$ be an affine model with center $\mathfrak{d}$, and put $R = D_{\mathfrak{d}}$. The primes of $R$ are the primes $\mathfrak{q}R$ with $\mathfrak{q} \subseteq \mathfrak{d}$, and $R_{\mathfrak{q}R} = D_{\mathfrak{q}}$. So $\mathfrak{s}(D)R$ is the radical ideal of $R$ whose zero set is the set of primes $\mathfrak{q}'$ of $R$ with $R_{\mathfrak{q}'}$ not regular. It depends only on $R$, and we write $\mathfrak{s}(R) = \mathfrak{s}(D)R$.

### Blow-ups over the singular locus

**Lemma 14.41.1 (supported blow-ups).** Let $C \subseteq \mathcal{O}_\mu$ be a Noetherian domain with center $\mathfrak{c}$, let $\mathfrak{a}$ be a nonzero ideal of $C$, let $J$ be a nonzero ideal of $C$ supported in $\mathfrak{a}$ near the center, let $f \in J$ be $\mu$-minimal, and put $C' = C[J/f]$ and $S = \mathcal{O}(C, J, \mu)$.

1. Let $\mathfrak{q}$ be a prime of $S$, and put $\mathfrak{p} = \mathfrak{q} \cap C$. If $\mathfrak{a} \not\subseteq \mathfrak{p}$, then $f \notin \mathfrak{q}$ and $S_{\mathfrak{q}} = C_{\mathfrak{p}}$.
2. Let $I$ be an ideal of $C'$ with $\mathfrak{a}^MS \subseteq IS$ for some $M \ge 1$. Then there is an ideal $H'$ of $C$, supported in $\mathfrak{a}$ near the center, with $\mathcal{O}(C', I, \mu) = \mathcal{O}(C, H', \mu)$.
3. Let $C$ be an affine model and $\mathfrak{a} = \mathfrak{s}(C)$. Then each prime $\mathfrak{q}$ of $S$ with $S_{\mathfrak{q}}$ not regular contains $\mathfrak{s}(C)S$, and $\mathfrak{s}(C)S \subseteq \mathfrak{s}(S)$.

Status: proved here, given Lemma 14.13.5, Lemma 14.21.4 and Theorem 12.3.6. Parts 1 and 2 are the proofs of Lemma 14.39.1 and Lemma 14.39.2, part 1, with $\mathfrak{c}$ replaced by $\mathfrak{a}$. Part 3 is the argument in the proof of Theorem 14.39.5, part 2.

Lean: not in Lean.

*Proof.* 1. The maximal ideal of $S$ contracts to $\mathfrak{c}$, so $\mathfrak{p} \subseteq \mathfrak{c}$. The ideal $\mathfrak{a}^N$ is finitely generated, so there is a $t \in C \setminus \mathfrak{c}$ with $t\mathfrak{a}^N \subseteq J$. Choose $a \in \mathfrak{a} \setminus \mathfrak{p}$. Then $ta^N \in J$, so $ta^N/f \in C' \subseteq S$, and $ta^N = f \cdot (ta^N/f)$. The element $ta^N$ is not in $\mathfrak{p}$, because $t \notin \mathfrak{c} \supseteq \mathfrak{p}$ and $a \notin \mathfrak{p}$. So $ta^N \notin \mathfrak{q}$, and then $f \notin \mathfrak{q}$. Put $\mathfrak{q}' = \mathfrak{q} \cap C'$. Then $S_{\mathfrak{q}} = C'_{\mathfrak{q}'}$, and $f \notin \mathfrak{q}'$. Since $C \subseteq C' \subseteq C[1/f]$, we get $C'_{\mathfrak{q}'} = C_{\mathfrak{p}}$.

2. Put $I_1 = I + \mathfrak{a}^MC'$. Then $I_1S = IS$, so $\mathcal{O}(C', I_1, \mu) = \mathcal{O}(C', I, \mu)$ by Lemma 14.21.4. The ideal $I$ is not zero, because $\mathfrak{a}^MS \ne 0$. Let $\varphi_1, \dots, \varphi_a$ generate $I$, and let $c_1, \dots, c_b$ generate $\mathfrak{a}^M$. There is an $e \ge 1$ with $f^e\varphi_i \in J^e$ for each $i$. Put $H = (f^e\varphi_1, \dots, f^e\varphi_a) + J^e\mathfrak{a}^M$. Since $JC' = fC'$, we have $HC' = f^eI_1$. Let $\psi$ be a $\mu$-minimal element of $\{\varphi_1, \dots, \varphi_a, c_1, \dots, c_b\}$. Then $\psi$ is $\mu$-minimal in $I_1$, the element $h = f^e\psi$ lies in $H$, and each element of $H \subseteq f^eI_1$ has value at least $\mu(h)$. So $h$ is $\mu$-minimal in $H$. By Lemma 14.13.5, part 4, $fh$ is $\mu$-minimal in $H' = JH$, and $C[H'/(fh)]$ is the ring generated by $C'$ and $C[H/h]$, that is, $C'[HC'/h] = C'[I_1/\psi]$. So $\mathcal{O}(C, H', \mu) = \mathcal{O}(C', I_1, \mu) = \mathcal{O}(C', I, \mu)$. Finally $H'C_{\mathfrak{c}} \supseteq J^{e+1}\mathfrak{a}^MC_{\mathfrak{c}} \supseteq \mathfrak{a}^{N(e+1)+M}C_{\mathfrak{c}}$.

3. By Lemma 14.13.5, part 1, $C'$ is an affine model, and $S$ is its local ring at the center. Let $\mathfrak{q}$ be a prime of $S$ with $S_{\mathfrak{q}}$ not regular, and put $\mathfrak{p} = \mathfrak{q} \cap C$. If $\mathfrak{s}(C) \not\subseteq \mathfrak{p}$, then $C_{\mathfrak{p}}$ is regular, and $S_{\mathfrak{q}} = C_{\mathfrak{p}}$ by part 1. This is a contradiction. So $\mathfrak{s}(C) \subseteq \mathfrak{p} \subseteq \mathfrak{q}$. The ideal $\mathfrak{s}(S)$ is radical, and its minimal primes are primes $\mathfrak{q}$ with $S_{\mathfrak{q}}$ not regular. So $\mathfrak{s}(C)S \subseteq \mathfrak{s}(S)$. $\square$

**Theorem 14.41.2 (blow-ups over the singular locus).** Let $C$ be an affine model of $\mu$ over $K$ with center $\mathfrak{c}$. A *sequence of blow-ups along $\mu$ over $C$* of length $m \ge 0$ consists of affine models $D_0 = C, D_1, \dots, D_m$, nonzero ideals $I_i$ of $D_i$ and $\mu$-minimal elements $f_i \in I_i$ for $0 \le i < m$, such that $D_i[I_i/f_i] \subseteq D_{i+1} \subseteq R_{i+1}$, where $R_i$ is the local ring of $D_i$ at its center. So $R_0 = C_{\mathfrak{c}}$ and $R_{i+1} = \mathcal{O}(D_i, I_i, \mu)$, by the intermediate ring lemma.

1. Assume that $\mathfrak{s}(C)^{M_i}R_i \subseteq I_iR_i$ for some $M_i \ge 1$, for each $i < m$. Then $R_m = \mathcal{O}(C, H, \mu)$ for an ideal $H$ of $C$ supported in $\mathfrak{s}(C)$ near the center. So, if $R_m$ is regular, then $\mu$ is uniformized at $C$ inside the singular locus.
2. The hypothesis of part 1 holds if, for each $i < m$, the ideal $I_i$ is supported in $\mathfrak{s}(D_i)$ near the center of $D_i$.
3. Let $\mu$ have rank one and be nontrivial, and let $C_0$ be an affine model. Then $\mu$ is punctually uniformized at each affine model $C \supseteq C_0$ if and only if each affine model $C \supseteq C_0$ has a sequence of blow-ups along $\mu$ as in part 1 with $R_m$ regular.

Status: proved here, given Lemma 14.41.1, Lemma 14.13.5, Lemma 14.21.4 and Theorem 14.39.5.

Lean: not in Lean.

*Proof.* 1. Put $\mathfrak{a} = \mathfrak{s}(C)$. We show by induction on $i \le m$ that $R_i = \mathcal{O}(C, H_i, \mu)$ for an ideal $H_i$ of $C$ supported in $\mathfrak{a}$ near the center. For $i = 0$ take $H_0 = C$. Assume the claim for some $i < m$. Let $h_i \in H_i$ be $\mu$-minimal, and put $C_i = C[H_i/h_i]$. Its local ring at the center is $R_i$. Put $I'_i = I_iR_i \cap C_i$. Then $I'_iR_i = I_iR_i$, since $R_i$ is a localization of $C_i$. By Lemma 14.21.4, applied to $D_i$ and to $C_i$,
$$R_{i+1} = \mathcal{O}(D_i, I_i, \mu) = \mathcal{O}(R_i, I_iR_i, \mu) = \mathcal{O}(C_i, I'_i, \mu).$$
Now $\mathfrak{a}^{M_i}R_i \subseteq I'_iR_i$. Lemma 14.41.1, part 2, applied to $C$, $\mathfrak{a}$, $J = H_i$, $f = h_i$, $C' = C_i$, $S = R_i$ and $I = I'_i$, gives an ideal $H_{i+1}$ of $C$ supported in $\mathfrak{a}$ near the center with $R_{i+1} = \mathcal{O}(C, H_{i+1}, \mu)$. This proves the claim. With $H = H_m$, the last sentence is Definition 14.39.4, part 1, with $K' = H$.

2. We show by induction on $i$ that $\mathfrak{s}(C)R_i \subseteq \mathfrak{s}(R_i)$. For $i = 0$ there is nothing to prove. Assume it for $i < m$. Lemma 14.41.1, part 3, applied to $D_i$, $\mathfrak{a} = \mathfrak{s}(D_i)$, $J = I_i$ and $f = f_i$, gives $\mathfrak{s}(D_i)R_{i+1} \subseteq \mathfrak{s}(R_{i+1})$, because $R_{i+1}$ is the local ring of $D_i[I_i/f_i]$ at its center. Since $R_i \subseteq R_{i+1}$, we get $\mathfrak{s}(C)R_{i+1} \subseteq \mathfrak{s}(R_i)R_{i+1} = \mathfrak{s}(D_i)R_{i+1} \subseteq \mathfrak{s}(R_{i+1})$. Now if $\mathfrak{s}(D_i)^{N_i}R_i \subseteq I_iR_i$, then $\mathfrak{s}(C)^{N_i}R_i \subseteq \mathfrak{s}(R_i)^{N_i} \subseteq I_iR_i$.

3. If each $C \supseteq C_0$ has such a sequence, then part 1 shows that $\mu$ is uniformized inside the singular locus at each $C \supseteq C_0$, and Theorem 14.39.5, part 3, gives the claim. Conversely, let $\mu$ be punctually uniformized at $C$. If $C_{\mathfrak{c}}$ is regular, take $m = 0$. Otherwise $\mathfrak{s}(C) \subseteq \mathfrak{c}$. Let $J$ be punctual with $\mathcal{O}(C, J, \mu)$ regular, and let $f \in J$ be $\mu$-minimal. Then $\mathfrak{c}^NC_{\mathfrak{c}} \subseteq JC_{\mathfrak{c}}$ for some $N$, so $\mathfrak{s}(C)^NC_{\mathfrak{c}} \subseteq JC_{\mathfrak{c}}$, and $D_1 = C[J/f]$ with $I_0 = J$ is a sequence of length $1$ with $R_1$ regular. $\square$

Parts 1 and 2 do not use that $\mu$ has rank one. The hypothesis of part 1 says that, in $\operatorname{Spec} R_i$, the zero set of $I_i$ lies over the zero set of $\mathfrak{s}(C)$. This is the local form of the condition $p_0 \cdots p_{i-1}(Z_i) \subseteq \operatorname{Sing}X$ in [Kol07, Section 1, item 5], and the hypothesis of part 2 is the local form of the stronger condition $Z_i \subseteq \operatorname{Sing}X_i$ there. A global sequence of blow-ups $X_m \to \dots \to X_0 = \operatorname{Spec} C$ with the first condition and with $X_m$ regular gives, at the centers of $\mu$, a sequence as in part 1 with $R_m$ regular: take for $D_{i+1}$ the affine chart of the blow-up of $D_i$ that contains the center of $\mu$. So $(\mathrm{Pt})$ in rank one is a consequence of resolution of the affine models by blow-ups whose centers lie over the singular locus. We do not use, and we do not claim, any case of such a resolution in characteristic $p$ in dimension $4$. Part 3 says that the local statement along $\mu$ is also necessary. It does not reduce $(\mathrm{Pt})$ to a known statement.

### Quadratic sequences in rational rank at least two

**Proposition 14.41.3 (rational rank at least $2$ gives a convergent sum).** Let $\mu$ have rank one, let $R$ be a Noetherian local domain with fraction field $E$ and maximal ideal $\mathfrak{m}_R \ne 0$, dominated by $\mu$, and let $(R_i)$, $(x_i)$ and $(\delta_i)$ be as in the setting of Section 14.40.

1. $\delta_{i+1} \le \delta_i$ for each $i$.
2. If the quadratic sequence reaches $\mathcal{O}_\mu$ and $\Gamma_\mu \not\cong \mathbb{Z}$, then $\delta_i \to 0$.
3. Let $y_1, \dots, y_r \in \mathfrak{m}_R$, with $r \ge 2$, be elements whose values are linearly independent over $\mathbb{Q}$. Then
$$\sum_{i \ge 0}\delta_i \le \frac{\mu(y_1) + \dots + \mu(y_r)}{r - 1}.$$
4. If $\operatorname{rr}\Gamma_\mu \ge 2$, then elements as in part 3 exist with $r = \operatorname{rr}\Gamma_\mu$. So $\sum_i\delta_i$ converges, and Lemma 14.40.1, part 2, does not apply to $R$.

Status: proved here. Part 3 is [HOT, Proposition 5.12], whose proof we follow. There $R$ is a regular local ring and the valuation is the one defined by the sequence. The argument uses neither.

Lean: not in Lean.

*Proof.* 1. We have $x_i \in \mathfrak{m}_i \subseteq \mathfrak{m}_{i+1}$, so $\delta_{i+1} \le \mu(x_i) = \delta_i$.

2. By part 1 the $\delta_i$ decrease to a limit $\delta \ge 0$. The group $\Gamma_\mu$ is a subgroup of $\mathbb{R}$. It is not zero, because $\mathfrak{m}_R \ne 0$ is dominated by $\mu$, and it is not cyclic. So it is dense in $\mathbb{R}$. Assume $\delta > 0$, and choose $z \in E$ with $0 < \mu(z) < \delta$. Then $z \in \mathcal{O}_\mu$, so $z \in R_i$ for some $i$. Since $\mu(z) > 0$, we get $z \in \mathfrak{m}_\mu \cap R_i = \mathfrak{m}_i$, so $\delta_i \le \mu(z) < \delta$. This is a contradiction.

3. We show by induction on $l \ge 0$: there are $y^{(l)}_1, \dots, y^{(l)}_r \in \mathfrak{m}_l$ whose values are linearly independent over $\mathbb{Q}$ and such that $\Phi_l = \sum_j\mu(y^{(l)}_j)$ satisfies $(r - 1)\sum_{i=0}^{l-1}\delta_i + \Phi_l \le \Phi_0$. For $l = 0$ take $y^{(0)}_j = y_j$. Assume the claim for $l$, and write $y_j = y^{(l)}_j$ and $w_j = \mu(y_j)$. The $r + 1$ numbers $\delta_l, w_1, \dots, w_r$ lie in a $\mathbb{Q}$-vector space in which $w_1, \dots, w_r$ are independent. If $\delta_l$ is not in the span of $w_1, \dots, w_r$, put $j_0 = 1$. Otherwise $\delta_l = \sum_jc_jw_j$ with $c_j \in \mathbb{Q}$ not all zero, because $\delta_l > 0$, and we choose $j_0$ with $c_{j_0} \ne 0$. In both cases $\delta_l$ and the $w_j$ with $j \ne j_0$ are linearly independent over $\mathbb{Q}$. Put $y^{(l+1)}_{j_0} = x_l$ and $y^{(l+1)}_j = y_j/x_l$ for $j \ne j_0$. These elements lie in $R_l[\mathfrak{m}_l/x_l] \subseteq R_{l+1}$. Their values are $\delta_l$ and $w_j - \delta_l$ for $j \ne j_0$. These values are linearly independent over $\mathbb{Q}$, because they come from an independent family by an invertible integral change of coordinates. In particular $w_j - \delta_l \ne 0$, and $w_j - \delta_l \ge 0$ because $y_j \in \mathfrak{m}_l$. So all the new elements have positive value, and they lie in $\mathfrak{m}_\mu \cap R_{l+1} = \mathfrak{m}_{l+1}$. Finally, since $w_{j_0} \ge \delta_l$,
$$\Phi_{l+1} = \delta_l + \sum_{j \ne j_0}(w_j - \delta_l) = \Phi_l - w_{j_0} - (r - 2)\delta_l \le \Phi_l - (r - 1)\delta_l.$$
This proves the claim. Since $\Phi_l > 0$, we get $\sum_{i=0}^{l-1}\delta_i < \Phi_0/(r - 1)$ for each $l$, and part 3 follows.

4. Each element of $E^\times$ is $g/f$ with $f, g \in R \setminus \{0\}$, and the units of $R$ have value $0$. So the values of the nonzero elements of $\mathfrak{m}_R$ generate $\Gamma_\mu$ as a group. A generating set of a group of rational rank $r$ contains $r$ elements that are linearly independent over $\mathbb{Q}$. Part 3 applies. $\square$

So, for rational rank $2$ or $3$, the sufficient condition of Lemma 14.40.1, part 2, and of Remark 14.40.7 is never met, on any model. Condition (Q) of Proposition 14.40.2 can still hold with a convergent sum, as in Example 14.40.9. For rational rank $1$ part 3 gives nothing. We do not know whether a valuation of reduced type with $r = 1$ and $\Gamma$ not finitely generated has a regular model with $\sum_i\delta_i = \infty$.

### Punctual toric charts in each rational rank

**Proposition 14.41.4 (punctual toric charts).** Let $\mu$ be a nontrivial valuation of $E/K$ of rank one with $\kappa_\mu$ algebraic over $K$. Let $B$ be an affine model with $B_{\mathfrak{b}}$ regular. Then $\dim B_{\mathfrak{b}} = n$. Let $x_1, \dots, x_n \in B$ be a regular system of parameters of $B_{\mathfrak{b}}$, put $w = (\mu(x_1), \dots, \mu(x_n))$, and let $s$ be the dimension of the $\mathbb{Q}$-vector space spanned by $\mu(x_1), \dots, \mu(x_n)$. Let $Z \subseteq \mathcal{O}_\mu$ be a finite set, and assume that each $z \in Z$ has the form $z = \epsilon_zx^{a_z}$ with $\epsilon_z$ a unit of $B_{\mathfrak{b}}$ and $a_z \in \mathbb{Z}^n$. Then there are $u_1, \dots, u_n \in \mathbb{Z}^n$, with $y_j = x^{u_j}$, an element $h = x^\beta$ with $\beta \in \mathbb{N}^n$, and an $N \ge 1$, with these properties. Put
$$B' = B[y_1, \dots, y_n, y_{s+1}^{-1}, \dots, y_n^{-1}],\qquad I = (h, hy_1, \dots, hy_n, hy_{s+1}^{-1}, \dots, hy_n^{-1}) + \mathfrak{b}^N.$$

1. $B' \subseteq \mathcal{O}_\mu$, $I$ is a punctual ideal of $B$, $h$ is $\mu$-minimal in $I$, and $\mathcal{O}(B, I, \mu)$ is the local ring $R'$ of $B'$ at its center.
2. $R'$ is regular of dimension $n$, and $y_1, \dots, y_s$ is part of a regular system of parameters of $R'$. The values $\mu(y_1), \dots, \mu(y_s)$ are positive and linearly independent over $\mathbb{Q}$, and $y_{s+1}, \dots, y_n$ are units of $R'$.
3. $Z \subseteq R'$. Each $z \in Z$ is a unit of $R'$ times $y_1^{c_1} \cdots y_s^{c_s}$ with $c_j \in \mathbb{N}$. If $\mu(z) > 0$, then each $c_j > 0$. If $\mu(z) = 0$, then $z$ is a unit of $R'$.

Status: proved here, given Lemma 14.13.5, Lemma 3.43.2 (D1), [CLS, Theorem 11.1.9] and [Mat, Theorem 13.5]. It is the punctual form of Lemma 3.48.6, and for $s = n$ it is Steps 2 to 5 of the proof of Proposition 14.39.8.

Lean: not in Lean.

*Proof.* The residue field of $B_{\mathfrak{b}}$ lies in $\kappa_\mu$, so it is algebraic over $K$. By Lemma 3.43.2 (D1), whose proof works over each field, $\dim B_{\mathfrak{b}} = n$. Put $R = B_{\mathfrak{b}}$.

Step 1 (a regular cone in the rational hull of $w$). Let $W \subseteq \mathbb{R}^n$ be the smallest subspace defined over $\mathbb{Q}$ that contains $w$, and put $L = W \cap \mathbb{Z}^n$. The vectors $a \in \mathbb{Q}^n$ with $\langle a, w \rangle = 0$ form a subspace of dimension $n - s$, and $W$ is the subspace orthogonal to it. So $\dim W = s$, and $L$ is a lattice of rank $s$ in $W$ with $\mathbb{Z}^n/L$ torsion free. If $\langle a_z, w \rangle = 0$, then $a_z$ is orthogonal to $W$. Let $D$ be the set of the unit vectors $e_1, \dots, e_n$ and the vectors $a_z$ with $\langle a_z, w \rangle > 0$. Then $U = \{v \in W : \langle d, v \rangle > 0 \text{ for each } d \in D\}$ is an open convex cone in $W$ with $w \in U$. Choose points $q_1, \dots, q_s \in U \cap \mathbb{Q}^n$ near $w$ such that $w$ lies in the interior, relative to $W$, of the cone $\sigma_0$ that they span. Then $\sigma_0 \setminus \{0\} \subseteq U$. By [CLS, Theorem 11.1.9], applied to the lattice $L$, the fan of the faces of $\sigma_0$ has a refinement by regular cones. A cone of the refinement of dimension less than $s$ spans a proper subspace of $W$ defined over $\mathbb{Q}$, and $w$ lies in no such subspace. So $w$ lies in the interior of a regular cone $\sigma$ of dimension $s$. Its primitive generators $v_1, \dots, v_s$ form a basis of $L$, they lie in $U$, so they have positive integer coordinates, and $w = \sum_{j \le s}\lambda_jv_j$ with $\lambda_j > 0$. The $\lambda_j$ are linearly independent over $\mathbb{Q}$, because otherwise $w$ would lie in a proper subspace of $W$ defined over $\mathbb{Q}$. Since $\mathbb{Z}^n/L$ is free, we can extend $v_1, \dots, v_s$ to a basis $v_1, \dots, v_n$ of $\mathbb{Z}^n$. Let $u_1, \dots, u_n$ be the dual basis, $\langle u_j, v_i \rangle = \delta_{ij}$, and put $y_j = x^{u_j}$. For $d \in \mathbb{Z}^n$ we have $d = \sum_j\langle d, v_j \rangle u_j$, so $x^d = \prod_jy_j^{\langle d, v_j \rangle}$. Also $\mu(y_j) = \langle u_j, w \rangle$, which is $\lambda_j$ for $j \le s$ and $0$ for $j > s$. So $B' \subseteq \mathcal{O}_\mu$, and $y_{s+1}, \dots, y_n$ are units of $R'$.

Step 2 ($R'$ is regular). Put $R'' = R[y_1, \dots, y_n, y_{s+1}^{-1}, \dots, y_n^{-1}]$. Then $B' \subseteq R'' \subseteq R'$, so $R'$ is the local ring of $R''$ at its center $\mathfrak{n}$, by the intermediate ring lemma. Each $x_i = \prod_jy_j^{(v_j)_i}$, where $(v_j)_i \ge 1$ for $j \le s$. So $x_i \in (y_1, \dots, y_s)R''$, and $R''/(y_1, \dots, y_s)R''$ is a quotient of the Laurent polynomial ring $T = \kappa(\mathfrak{b})[Y_{s+1}^{\pm 1}, \dots, Y_n^{\pm 1}]$. The ideal $\mathfrak{n}$ contains $y_1, \dots, y_s$, and its residue field lies in $\kappa_\mu$, so it is algebraic over $\kappa(\mathfrak{b})$. Let $P$ be the prime of $T$ that maps to $\mathfrak{n}$. Then $T/P$ is a domain that is algebraic over the field $\kappa(\mathfrak{b})$, so it is a field, and $P$ is maximal. A maximal ideal of a polynomial ring in $n - s$ variables over a field is generated by $n - s$ elements (by the Nullstellensatz and induction on the number of variables), and $P$ is the extension of such an ideal. So the maximal ideal of $R'/(y_1, \dots, y_s)R'$, which is a localization of a quotient of $T$ at the image of $P$, is generated by $n - s$ elements. Lift them to $t_{s+1}, \dots, t_n \in R'$. Then the maximal ideal of $R'$ is $(y_1, \dots, y_s, t_{s+1}, \dots, t_n)$, and $\dim R' \le n$ by [Mat, Theorem 13.5]. The ring $R'$ is the local ring of the affine model $B'$ at a prime whose residue field is algebraic over $K$, so $\dim R' = n$ by (D1). So $R'$ is regular, with the regular system of parameters $y_1, \dots, y_s, t_{s+1}, \dots, t_n$.

Step 3 (a punctual ideal). Choose $\beta \in \mathbb{N}^n$ with $\beta + u_j \ge 0$ for each $j$ and $\beta - u_j \ge 0$ for $j > s$, coordinatewise. Then $hy_j$ and $hy_j^{-1}$ ($j > s$) lie in $B$. Choose $N \ge \max_{j \le s}\langle \beta, v_j \rangle$. The ideal $I$ is punctual, because it contains $\mathfrak{b}^N$. An element of $\mathfrak{b}^N$ is $\sum_{|\gamma| = N}r_\gamma x^\gamma$ with $r_\gamma \in R$, and $x^\gamma/h = \prod_jy_j^{\langle \gamma - \beta, v_j \rangle}$, where $\langle \gamma, v_j \rangle \ge |\gamma| = N \ge \langle \beta, v_j \rangle$ for $j \le s$. The factors with $j > s$ are units of $R''$. So $\mathfrak{b}^N/h \subseteq R'' \subseteq R' \subseteq \mathcal{O}_\mu$, and $I/h \subseteq R'$. So $h$ is $\mu$-minimal in $I$. By Lemma 14.13.5, part 5, $B[(h, hy_1, \dots, hy_{s+1}^{-1}, \dots)/h] = B'$, so $B' \subseteq B[I/h] \subseteq R'$, and $\mathcal{O}(B, I, \mu) = R'$ by the intermediate ring lemma.

Step 4 ($Z \subseteq R'$). Let $z \in Z$. Then $z = \epsilon_z\prod_jy_j^{\langle a_z, v_j \rangle}$, and $\epsilon_z$ and $y_j^{\pm 1}$ for $j > s$ are units of $R'$. If $\mu(z) > 0$, then $a_z \in D$, so $c_j = \langle a_z, v_j \rangle > 0$ for $j \le s$, because $v_j \in U$. If $\mu(z) = 0$, then $a_z$ is orthogonal to $W \ni v_j$, so $c_j = 0$ for $j \le s$. So $z \in R'$ in both cases. $\square$

The hypothesis on $Z$ is the strong one: each element of $Z$ is already a monomial in $x$. Proposition 14.39.8 gets this from the expansions of its Step 1, which need $s = n$. For $s < n$ an element of $B$ is not a monomial times a unit in general, and for the reduced type $s \le r \le 3 < 4 = n$ always holds. The proposition does not need $K$ perfect or $\kappa_\mu/K$ separable.

**Definition 14.41.5 (punctual monomialization).** Let $\mu$ be a nontrivial valuation of $E/K$ of rank one with $\kappa_\mu$ algebraic over $K$, and let $B$ be an affine model. We say that $\mathrm{PMon}(B)$ holds if, for each finite set $F \subseteq B \setminus \{0\}$, there is a punctual ideal $L$ of $B$ such that $R_L = \mathcal{O}(B, L, \mu)$ is regular and has a regular system of parameters $x_1, \dots, x_n$ in which each $f \in F$ is a unit of $R_L$ times a monomial $x^\alpha$ with $\alpha \in \mathbb{N}^n$.

Status: definition.

Lean: not in Lean.

**Proposition 14.41.6 (punctual monomialization gives PLU).** Let $\mu$ be a nontrivial valuation of $E/K$ of rank one with $\kappa_\mu$ algebraic over $K$.

1. For each affine model $B$, $\mathrm{PMon}(B)$ implies $\mathrm{PLU}(B)$.
2. Let $C_0$ be an affine model, and assume that each affine model $C \supseteq C_0$ lies in an affine model $B$ with $\mathrm{PMon}(B)$. Then $\mu$ is punctually uniformized at each affine model $C \supseteq C_0$. If $\mu$ also has local uniformization over $K$, then $(\mathrm{Pt})(C)$ holds for each such $C$.

Status: proved here, given Proposition 14.41.4, Lemma 14.21.4, Lemma 14.39.2 and Theorem 14.39.6.

Lean: not in Lean.

*Proof.* 1. Let $Z \subseteq \mathcal{O}_\mu$ be finite, and write $z = f_z/g_z$ with $f_z, g_z \in B \setminus \{0\}$. Apply $\mathrm{PMon}(B)$ to $F = \{f_z, g_z : z \in Z\}$. It gives a punctual $L$, a regular ring $R_L = \mathcal{O}(B, L, \mu)$ and a regular system of parameters $x_1, \dots, x_n$ of $R_L$ in which $z = \epsilon_zx^{a_z}$, with $\epsilon_z \in R_L^\times$ and $a_z \in \mathbb{Z}^n$. Let $l \in L$ be $\mu$-minimal, put $B_1 = B[L/l]$, and put $B_2 = B_1[x_1, \dots, x_n] \subseteq R_L$. By the intermediate ring lemma, $B_2$ is an affine model with the local ring $R_L$ at its center. Proposition 14.41.4, applied to $B_2$, $x$ and $Z$, gives a punctual ideal $I$ of $B_2$ with $\mathcal{O}(B_2, I, \mu)$ regular and containing $Z$. Put $I' = IR_L \cap B_1$. By Lemma 14.21.4, $\mathcal{O}(B_2, I, \mu) = \mathcal{O}(R_L, IR_L, \mu) = \mathcal{O}(B_1, I', \mu)$. The centers of $B_1$ and $B_2$ generate the maximal ideal of $R_L$, so $I'$ is punctual for $B_1$. By Lemma 14.39.2, part 1, $\mathcal{O}(B_1, I', \mu)$ is a punctual local ring of $B$. So $\mathrm{PLU}(B)$ holds.

2. By part 1 and Theorem 14.39.6, part 3, statement 3 implies statement 1. Theorem 14.39.6, part 4, gives the last claim. $\square$

So, for the reduced type, $(\mathrm{Pt})$ above $C_0$ follows from punctual monomialization on a cofinal set of models. The property M of Definition 3.45.3 asks for the same monomialization in a later state, that is, in some regular local ring above the given one, and not in a punctual local ring of a fixed model. It is known in transcendence degree at most $3$ (Theorem 3.48.7), and Theorem 3.47.2 proves it for the fields of Setting RF, which include valuations of rank one, $d = 0$ and a value group that is not finitely generated. We did not check whether the charts of these proofs are punctual blow-ups of a fixed model. We do not know $\mathrm{PMon}(B)$ for any valuation of reduced type with $n = 4$.

### Extensions of the function field

**Proposition 14.41.7 (extensions do not reach the Abhyankar case).** Let $\mu$ be a valuation of $E/K$ with rational rank $r$ and residue transcendence degree $d$ over $K$. Let $E'$ be a field that contains $E$ with $\operatorname{trdeg}(E'/E)$ finite, let $K'$ be a subfield of $E'$ that contains $K$ such that $E'/K'$ is a function field of transcendence degree $n'$, and let $\mu'$ be a valuation of $E'$ that extends $\mu$ and is trivial on $K'$, with rational rank $r'$ and residue transcendence degree $d'$ over $K'$. Then
$$n' - r' - d' \ge n - r - d.$$
In particular, if $\mu$ is not an Abhyankar valuation of $E/K$, then $\mu'$ is not an Abhyankar valuation of $E'/K'$. If $E'/E$ is finite and $K'/K$ is algebraic, then $r' = r$ and $d' = d$.

Status: proved here, given Volume 3, Theorem 2.1.4.

Lean: not in Lean.

*Proof.* Let $\kappa$ and $\kappa'$ be the residue fields of $\mu$ and $\mu'$. Since $\mu'$ is trivial on $K'$, the field $K'$ embeds in $\kappa'$, and $K \subseteq K'$. We compute $\operatorname{trdeg}(E'/K)$ and $\operatorname{trdeg}(\kappa'/K)$ in two ways:
$$n + \operatorname{trdeg}(E'/E) = \operatorname{trdeg}(K'/K) + n',\qquad d + \operatorname{trdeg}(\kappa'/\kappa) = \operatorname{trdeg}(K'/K) + d'.$$
All terms are finite. Also $r' = r + \operatorname{rr}(\Gamma_{\mu'}/\Gamma_\mu)$. So
$$n' - r' - d' = (n - r - d) + \big(\operatorname{trdeg}(E'/E) - \operatorname{rr}(\Gamma_{\mu'}/\Gamma_\mu) - \operatorname{trdeg}(\kappa'/\kappa)\big),$$
and the last bracket is at least $0$ by Volume 3, Theorem 2.1.4, applied to $(E'/E, \mu')$. If $E'/E$ is finite, the same theorem gives $\operatorname{rr}(\Gamma_{\mu'}/\Gamma_\mu) = 0$ and $\operatorname{trdeg}(\kappa'/\kappa) = 0$, so $r' = r$, and if also $\operatorname{trdeg}(K'/K) = 0$, then $d' = d$. $\square$

So an Abhyankar valuation above a valuation of reduced type must be nontrivial on the new constants. This leaves the setting of [KK05, Theorem 1.1], where the place is trivial on the constants, and the setting of $\mathrm{LU}(p, n)$.

**Remark 14.41.8 (the defect $n - r - d$).** For the reduced type with $n = 4$ we have $d = 0$ and $1 \le r \le 3$, so $n - r - d \ge 1$. By Proposition 14.41.7, adjoining variables, enlarging the constants or passing to a finite extension never lowers this number, as long as the constants stay trivially valued.

**Remark 14.41.9 (the route of Knaf and Kuhlmann).** In the notation of the ledger, let $\nu$ be a valuation of reduced type of a function field $F/k$ of transcendence degree $4$. By Volume 5, Theorem 5.1.2 [KK09], the place of $\nu$ extends to a finite extension $F'$ of $F$ on which it has local uniformization. One can take $F'/F$ Galois after a finite purely inseparable extension of $k$, with a purely inseparable residue field extension and a value group extension of $p$-power index. The extension again has rank one, and by Proposition 14.41.7 it has the same $r$ and $d$, so it is not an Abhyankar valuation. To use this route for $\nu$ one needs a descent of local uniformization along $F'/F$. This is a descent along a finite extension of the function field, not of the constants. Its case $F' \subseteq h(F)$ is the statement HD of the ledger, which is open, and the extension of [KK09] is not inside $h(F)$ in general. The route also gives local uniformization of the extension and not its punctual form, so even with such a descent, $(\mathrm{Pt})$ needs Theorem 14.41.2 or Proposition 14.41.6 on the field $F'$. We know no reduction of this descent to the descents $\mathrm{D}^{\mathrm{c}}_4$, $\mathrm{D}^{\mathrm{ins}}_4$ or $\mathrm{D}^{\mathrm{Gal}}_4$ of the ledger.

### Rational rank one and key polynomials

**Remark 14.41.10 (key polynomials).** Let $\nu$ be of reduced type with $r = 1$ and $\Gamma$ not finitely generated. Choose a transcendence basis $t_1, t_2, t_3, y$ of $F/k$ with $F$ finite over $k(t, y)$. On $k(t)(y)$ the valuation is described by a chain of MacLane-Vaquié steps over its restriction to $k(t)$ (Volume 3, Theorem 3.3.5, part 4, and Theorem 3.3.52; [Mac36], [Vaq07], [HMOS22]). By Definition 3.3.4, an augmentation $[\mu; \varphi, \gamma]$ with $\gamma < \infty$ has its values in the group generated by $\gamma$ and the values of $\mu$ on the polynomials of degree less than $\deg\varphi$. So a finite chain of ordinary augmentations over a restriction with a finitely generated value group gives a finitely generated value group. Since $F/k(t, y)$ is finite, the value group of $\nu$ on $k(t, y)$ has finite index in $\Gamma$, so it is not finitely generated. So for this $\nu$ the chain is infinite or has a limit step (case 2 or 3 of Theorem 3.3.52), or the restriction to $k(t)$ already has a value group that is not finitely generated. To use the chain for $(\mathrm{Pt})$, each step must become a punctual blow-up of a fixed model above $C_0$, and the finite extension $F/k(t, y)$ must be controlled. In characteristic $p$ this extension can have a defect. Proposition 14.41.4 handles the part of a step that is monomial. We did not find a way to make a limit step punctual, and we prove nothing here for $r = 1$. Theorem 3.47.2 gives monomialization along such chains in Setting RF, where $k$ is algebraically closed, and only in the non-punctual form.

### Is there a counterexample?

**Remark 14.41.11 (no counterexample is known).** A counterexample to $(\mathrm{Pt})$ in rank one would be a valuation $\mu$ of rank one with local uniformization and an affine model $C$ such that no sequence of blow-ups along $\mu$ over $C$, with centers over $\mathfrak{s}(C)$ as in Theorem 14.41.2, part 1, ends at a regular local ring. We know none. The obstruction of rank $2$ (Proposition 14.39.3 and Example 14.39.14) needs a coarsening with a singular center, and in rank one there is none. The singular points of $C$ away from the center do not obstruct, by Lemma 14.41.1, part 1. The example of Shannon [HLOST, Example 7.4] is an Abhyankar valuation, and it is punctually uniformized at each model (Example 14.39.14). The failure of the quadratic sequence in rank one, as in that example, is not a failure of $(\mathrm{Pt})$, because Theorem 14.41.2 allows all ideals over the singular locus, not only the maximal ideals. A counterexample for the reduced type in characteristic $p$ would have to defeat all such sequences at one model, and we have no candidate.

### Examples

**Example 14.41.12 (the bound of Proposition 14.41.3 is sharp).** Keep the notation of Example 14.40.9: $R = k[x, y]_{(x, y)}$, $\mu(x) = 1$, $\mu(y) = \sqrt 2$, and $a_i = \mu(u_i)$, $b_i = \mu(v_i)$ with $\sum_{i < l}\delta_i = (1 + \sqrt 2) - (a_l + b_l)$. We show that $a_l + b_l \to 0$. This answers Exercise 2 of Section 14.40, and with $y_1 = x$, $y_2 = y$ and $r = 2$ it gives equality in Proposition 14.41.3, part 3: $\sum_i\delta_i = 1 + \sqrt 2$. Put $M_i = \max(a_i, b_i)$. If $a_i < b_i$, then $(a_{i+1}, b_{i+1}) = (a_i, b_i - a_i)$, so $M_{i+1} = \max(a_i, b_i - a_i) \le M_i$, and the case $b_i < a_i$ is symmetric. So $M_i$ decreases. The quadratic sequence reaches $\mathcal{O}_\mu$ (Example 14.40.9), and $\Gamma_\mu = \mathbb{Z} + \mathbb{Z}\sqrt 2 \not\cong \mathbb{Z}$, so $\delta_i = \min(a_i, b_i) \to 0$ by Proposition 14.41.3, part 2. If from some $i_0$ on the smaller value were always $a_i$, then $a_i = a_{i_0} > 0$ for $i \ge i_0$, and $\delta_i$ would not tend to $0$. The same holds for $b_i$. So there are infinitely many $i$ at which the smaller value changes sides. At such an $i$, say with $a_i < b_i$ and $b_i - a_i < a_i$, we get $M_{i+1} = a_i = \delta_i$. So $M_{i+1} = \delta_i$ for infinitely many $i$, and since $M_i$ decreases, $M_i \to 0$. Then $a_i + b_i \le 2M_i \to 0$.

**Example 14.41.13 (a toric chart with $s < r$).** Let $k$ be a field, $B = k[x, y]$, and let $\mu$ be the monomial valuation of $k(x, y)$ in the coordinates $x$ and $y - x$ with $\mu(x) = 1$ and $\mu(y - x) = 1 + \sqrt 2$. It has rank one, $r = 2$ and residue field $k$. Its center on $B$ is $\mathfrak{b} = (x, y)$, and $x, y$ is a regular system of parameters with $w = (1, 1)$, so $s = 1 < r$. Proposition 14.39.8 does not apply to $x, y$. Let $Z = \{y^2/x\}$, with $a_z = (-1, 2)$ and $\mu(z) = 1$. In Proposition 14.41.4 we get $W = \mathbb{R}(1, 1)$, $v_1 = (1, 1)$, and we extend by $v_2 = (0, 1)$. The dual basis is $u_1 = (1, 0)$ and $u_2 = (-1, 1)$, so $y_1 = x$ and $y_2 = y/x$, with $\mu(y_2) = 0$. The choice $\beta = (1, 1)$ and $N = 2$ gives $h = xy$ and
$$I = (xy,\ x^2y,\ y^2,\ x^2) + (x, y)^2 = (x, y)^2.$$
So $\mathcal{O}(B, I, \mu) = \mathcal{O}(B, (x, y), \mu)$ is the first quadratic transform of $B_{\mathfrak{b}}$. With $u = y/x$ it is $k[x, u, u^{-1}]_{(x, u - 1)}$, because $\mu(u - 1) = \mu((y - x)/x) = \sqrt 2 > 0$. It is regular with the regular system of parameters $x, u - 1$, and $z = y_1u^2$ is a unit times $y_1$. The second parameter $u - 1$ is not a monomial in $x$ and $y$. This is the parameter $t_2$ of Step 2 of the proof.

### What stays open

1. $(\mathrm{Pt})(C)$ for the valuations of reduced type that are not discrete. By Theorem 14.41.2 it is equivalent, above $C_0$, to a sequence of blow-ups along $\nu$ with centers over the singular locus that ends at a regular local ring, at each model above $C_0$. By Proposition 14.41.6 it follows from punctual monomialization on a cofinal set of models. We know neither for $n = 4$ in characteristic $p$.
2. For $r = 1$ and $\Gamma$ not finitely generated: whether some regular model has $\sum_i\delta_i = \infty$, or satisfies condition (Q) of Proposition 14.40.2. For $r = 2$ or $3$ the sum always converges (Proposition 14.41.3), and condition (Q) with a convergent sum is open.
3. Whether the proofs of Theorem 3.48.7 and Theorem 3.47.2 can be made punctual, that is, whether they give $\mathrm{PMon}(B)$ in the sense of Definition 14.41.5.
4. A descent of local uniformization along the finite extensions of Volume 5, Theorem 5.1.2 (Remark 14.41.9). Its case inside the henselization is HD, which is open.
5. A counterexample to $(\mathrm{Pt})$ in rank one, or a proof that none exists (Remark 14.41.11).
6. $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$ for the valuations that are not discrete, and kernel G.

### Exercises

1. In Lemma 14.41.1, part 1, show that the hypothesis on $J$ is needed. Use the data of Exercise 1 of Section 14.39 with $\mathfrak{a} = (x, y, z)$.
2. Let $\mu$ be the order valuation of $k[x, y]_{(x, y)}$. Show that $\delta_i = 1$ for each $i$, so that the sum diverges. Explain why this does not contradict Proposition 14.41.3.
3. Check Proposition 14.41.3, part 3, for the first three steps of Example 14.40.9 with $y_1 = x$ and $y_2 = y$: compute $\Phi_0$, $\Phi_1$, $\Phi_2$, $\Phi_3$.
4. In Example 14.41.13, check that $B[I/h] = k[x, y/x, x/y]$ and that the center of $\mu$ on it is $(x, y/x - 1)$.
5. Let $E = k(x, y)$ with a discrete valuation $\mu$ with $d = 0$, and let $E' = E(z)$ with the extension $\mu'$ given by $\mu'(\sum_ic_iz^i) = \min_i\mu(c_i)$. Compute $r'$, $d'$ and $n'$, and check Proposition 14.41.7.
6. In Theorem 14.41.2, part 2, show by an example with $C = k[x, y, z]/(xy - z^2)$ that a sequence of blow-ups along $\mu$ can satisfy the hypothesis of part 1 without satisfying the hypothesis of part 2. (Hint: blow up an ideal supported at the origin of $C$, then an ideal of the chart whose zero set is the whole exceptional curve.)

### What this section does not prove

- It does not prove $(\mathrm{Pt})(C)$ or punctual local uniformization for any valuation of reduced type that is not discrete.
- It does not prove a resolution of affine models by blow-ups over the singular locus, in any characteristic or dimension. Theorem 14.41.2 only shows that such a resolution, along $\mu$, is equivalent to $(\mathrm{Pt})$ in rank one.
- It does not prove $\mathrm{PMon}(B)$ for any model, and it does not prove that the property M gives $\mathrm{PMon}$.
- It does not decide whether $\sum_i\delta_i$ can diverge for $r = 1$ and $\Gamma$ not finitely generated.
- It does not prove a descent along the finite extensions of [KK09], or HD.
- It gives no counterexample to $(\mathrm{Pt})$ in rank one.
- It does not prove $\mathrm{D}^{\mathrm{spl},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{rat},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$, $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$, $\mathrm{LU}^{\mathrm{ac}}(p, 4)$, kernel G, kernel K3, kernel P, Target T0 or $\mathrm{Res}(p, 4)$.
- Nothing in this section is in Lean.

### Status

- Lemma 14.41.1: proved here, given Lemma 14.13.5, Lemma 14.21.4 and Theorem 12.3.6.
- Theorem 14.41.2: proved here, given Lemma 14.41.1, Lemma 14.21.4 and Theorem 14.39.5.
- Proposition 14.41.3: proved here. Part 3 follows the proof of [HOT, Proposition 5.12].
- Proposition 14.41.4: proved here, given Lemma 14.13.5, Lemma 3.43.2 (D1), [CLS, Theorem 11.1.9] and [Mat, Theorem 13.5].
- Definition 14.41.5: definition.
- Proposition 14.41.6: proved here, given Proposition 14.41.4, Lemma 14.39.2 and Theorem 14.39.6.
- Proposition 14.41.7: proved here, given Volume 3, Theorem 2.1.4.
- Remarks 14.41.8 to 14.41.11: descriptions of what is missing. Remark 14.41.9 quotes Volume 5, Theorem 5.1.2 [KK09], and Remark 14.41.10 quotes Volume 3, Theorems 3.3.5 and 3.3.52.
- Examples 14.41.12 and 14.41.13: computed here. Example 14.41.12 uses Example 14.40.9 and Proposition 14.41.3.
- The status of row $\mathrm{D}^{\mathrm{spl}}_4$ does not change: it stays open for each prime $p$. The status of Corollary 14.10.20 and of row G does not change. An outside expert has not read this section. Nothing is in Lean.

### Notes and references

Lemma 14.41.1 and Theorem 14.41.2 are elementary consequences of Section 14.39, and we know no source that states them in this form. Proposition 14.41.3, part 3, is from [HOT]. Proposition 14.41.4 is the standard construction of a regular cone around a vector, done in the rational hull of the vector and followed by the step of Proposition 14.39.8 that makes a toric chart punctual. Proposition 14.41.7 is a direct consequence of the relative Abhyankar inequality.

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 13.5 (the height theorem), in Proposition 14.41.4.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties, Graduate Studies in Mathematics 124, AMS (2011). Used: Theorem 11.1.9, regular refinements of fans, in Proposition 14.41.4.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Cited for Theorem 1.1, in the discussion after Proposition 14.41.7.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Cited through Volume 5, Theorem 5.1.2, in Remark 14.41.9.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Annals of Mathematics Studies 166, Princeton University Press (2007), arXiv math/0508332. Used: Section 1, item 5 (Resolution by blowing up smooth centers), for the two conditions on the centers, in the remark after Theorem 14.41.2. We read the arXiv version.
- [Mac36] S. MacLane, A construction for absolute values in polynomial rings, Trans. Amer. Math. Soc. 40 (1936), 363-395. Cited through Volume 3, Theorem 3.3.5, in Remark 14.41.10.
- [Vaq07] M. Vaquié, Extension d'une valuation, Trans. Amer. Math. Soc. 359 (2007), 3439-3481. Cited through Volume 3, Theorem 3.3.5, in Remark 14.41.10.
- [HMOS22] F. J. Herrera Govantes, W. Mahboub, M. A. Olalla Acosta and M. Spivakovsky, Key polynomials for simple extensions of valued fields, J. Singul. 25 (2022), arXiv 1406.0657. Cited through Volume 3, Theorem 3.3.5, in Remark 14.41.10.
- [HOT] W. Heinzer, B. Olberding and M. Toeniskoetter, Asymptotic properties of infinite directed unions of local quadratic transforms, J. Algebra 479 (2017), 216-243, arXiv 1509.07545. Used: Proposition 5.12 (the bound on $\tau = \sum_n w(x_n)$), in Proposition 14.41.3. Its proof refers to an earlier preprint of Heinzer, Kim and Toeniskoetter, which we did not read. We read the arXiv version. It is not in the map of the project.
- [HLOST] W. Heinzer, K. A. Loper, B. Olberding, H. Schoutens and M. Toeniskoetter, Ideal theory of infinite directed unions of local quadratic transforms, J. Algebra 474 (2017), 213-239, arXiv 1505.06445. Cited for Example 7.4, in Remark 14.41.11. It is not in the map of the project.
