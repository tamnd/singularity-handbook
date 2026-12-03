---
title: Dense subfields, closures and henselizations
nodes: []
sources: [Kuh-book, Lan02, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Dense subfields, closures and henselizations

This section proves the facts on dense subfields, on closures in a complete field and on henselizations that the rest of the chapter uses. The statements are Lemma 3.45.5, facts (a) and (b) of Section 3.45, Lemma 3.57.1, and fact (M2) of Section 3.55. Section 3.45 and Section 7.2 quote facts (a) and (b) from the literature. Here we prove them from the decomposition theory of Volume 3, Section 3.4. All the results of this section are known, and we do not claim them as results of the project.

The section uses these results. Volume 3, Definition 3.1.3 (henselian field), Corollary 1.3.5 (extension of a valuation to an algebraic extension), Theorem 3.4.4 (conjugation), Definition 3.4.9 (the henselization as a decomposition field), Theorem 3.4.11 (the henselization is immediate and henselian) and Theorem 3.4.12 (Hensel's lemma gives a henselian field). From the theory of fields it uses the extension of embeddings to an algebraic closure and the theorem on natural irrationalities [Lan02, Chapter V, Theorem 2.8, and Chapter VI, Theorem 1.12]. It quotes the existence of the completion of a valued field with real values [Kuh-book]. Examples use Krasner's lemma, Volume 5, Lemma 4.10.1.

### Setting

A *valued field* is a field $L$ with a valuation $\nu$ (Volume 3, Definition 1.1.2). We write $\mathcal{O}_L$, $\mathfrak{m}_L$, $\kappa_L$ and $\Gamma_L = \nu(L^\times)$ for its valuation ring, the maximal ideal, the residue field and the value group, and we put $\nu(0) = \infty$. A subfield of $L$ carries the restriction of $\nu$, and we write $\nu$ for it. An embedding $\tau \colon L \to L'$ of valued fields *respects the valuations* if $\nu'(\tau(a)) = \nu(a)$ for each $a \in L$.

The valuation has *real values* if $\Gamma_L$ is a subgroup of $(\mathbb{R}, +)$. The valued field has *rank one* if it has real values and $\Gamma_L \ne 0$. With real values, $L$ is a metric space with the distance $e^{-\nu(a - b)}$. Cauchy sequences, limits, closed sets and completeness refer to this metric. A sequence $(a_r)$ converges to $a$ if and only if $\nu(a - a_r) \to \infty$. The ultrametric inequality $\nu(a + b) \ge \min(\nu(a), \nu(b))$ gives $\nu(a + b) = \nu(a)$ when $\nu(b) > \nu(a)$. We use it many times without a reference.

A valued field $(L, \nu)$ of rank one has a *completion* $(\hat L, \nu)$. It is a complete valued field of rank one that contains $L$, such that each element of $\hat L$ is a limit of a sequence in $L$. The completion is unique up to a unique isomorphism over $L$ that respects the valuations, and $\Gamma_{\hat L} = \Gamma_L$ [Kuh-book].

### Dense subfields

**Definition 8.2.1 (dense subfield).** Let $(L, \nu)$ be a valued field, and let $E \subseteq L$ be a subfield. The field $E$ is *dense* in $L$ if for each $z \in L$ and each $\gamma \in \Gamma_L$ there is $c \in E$ with $\nu(z - c) > \gamma$.

Lean: `Singularity.DenseSubfield` (with a multiplicative valuation $v$: for each $z \in L$ and each $y \in L^\times$ there is $c \in E$ with $v(z - c) < v(y)$)

Let $L$ have rank one. Then $E$ is dense in $L$ if and only if each element of $L$ is a limit of a sequence in $E$, that is, if and only if $L$ lies in the closure of $E$ in $\hat L$ (Lemma 8.2.5, part 5). This is the condition "$(L, \nu)$ lies in the completion of $(E, \nu)$" of [KK09]. The definition asks for the strict inequality $\nu(z - c) > \gamma$. If $\Gamma_L \ne 0$, then $\Gamma_L$ has no largest element, and the condition with $\ge$ gives the same notion. If $\Gamma_L = 0$, the two conditions differ, and Lemma 8.2.2, part 1, shows that the strict form is the right one.

**Lemma 8.2.2 (dense subfields).** Let $(L, \nu)$ be a valued field, and let $E \subseteq L$ be a dense subfield.

1. If $\nu$ is trivial on $E$, then $E = L$.
2. The extension $L/E$ is immediate: $\Gamma_E = \Gamma_L$, and the residue field of $E$ is the residue field of $L$.
3. Let $E'$ be a field with $E \subseteq E' \subseteq L$. Then $E$ is dense in $E'$, and $E'$ is dense in $L$.
4. Let $(L, \nu)$ have rank one. Then for each $z \in L$ and each real number $B$ there is $c \in E$ with $\nu(z - c) > B$.

Status: known. We give the proof.

Lean: `Singularity.DenseSubfield.eq_top_of_valuation_eq_one` (part 1), `Singularity.DenseSubfield.exists_valuation_sub_lt` and `Singularity.DenseSubfield.image_eq_range` (the value group in part 2), `Singularity.DenseSubfield.exists_valuation_sub_lt_one` (the residue field in part 2, in the form: each $z \in L$ of value $0$ has an element $c \in E$ with $\nu(z - c) > 0$), `Singularity.DenseSubfield.comap_subtype` and `Singularity.DenseSubfield.of_le` (part 3). Part 4 is not in Lean.

*Proof.* (1) Assume that $\nu$ is trivial on $E$. Then $\nu(c - c') = 0$ for all $c \ne c'$ in $E$. Assume that there is $z \in L$ with $z \notin E$. We apply the definition with $\gamma = 0$. It gives $c_0 \in E$ with $\nu(z - c_0) > 0$. If $c \in E$ also has $\nu(z - c) > 0$, then $\nu(c - c_0) \ge \min(\nu(z - c), \nu(z - c_0)) > 0$, so $c = c_0$. Now $z \ne c_0$, so $\gamma_1 = \nu(z - c_0)$ is an element of $\Gamma_L$. The definition with $\gamma_1$ gives $c \in E$ with $\nu(z - c) > \gamma_1 > 0$. Then $c = c_0$, and $\nu(z - c_0) > \nu(z - c_0)$. This is false. So $E = L$.

(2) Let $z \in L^\times$. The definition with $\gamma = \nu(z)$ gives $c \in E$ with $\nu(z - c) > \nu(z)$. Then $\nu(c) = \nu(z)$, because $c = z - (z - c)$. So $\nu(z) \in \Gamma_E$, and $\Gamma_L = \Gamma_E$. If $\nu(z) = 0$, then $c \in \mathcal{O}_E$ and $\nu(z - c) > 0$, so $z$ and $c$ have the same residue. Each nonzero residue of $L$ is the residue of an element $z$ with $\nu(z) = 0$, so it is a residue of $E$.

(3) Let $z \in E'$ and $\gamma \in \Gamma_{E'}$. Then $\gamma \in \Gamma_L$, and the density of $E$ in $L$ gives $c \in E$ with $\nu(z - c) > \gamma$. So $E$ is dense in $E'$. Let $z \in L$ and $\gamma \in \Gamma_L$. The density of $E$ gives $c \in E \subseteq E'$ with $\nu(z - c) > \gamma$. So $E'$ is dense in $L$.

(4) The group $\Gamma_L$ is a nonzero subgroup of $\mathbb{R}$, so it has an element $\gamma_0 > 0$. Choose an integer $n$ with $n\gamma_0 > B$. The definition with $\gamma = n\gamma_0$ gives $c \in E$ with $\nu(z - c) > n\gamma_0 > B$. $\square$

Part 4 is (F5) of Section 7.2, and part 2 is a part of (F4) of Section 7.2. Section 7.2 quotes them from Section 3.45.

### Henselizations

We recall the definitions of Volume 3. A valued field $(K, \nu)$ is *henselian* if $\nu$ has exactly one extension to each algebraic extension of $K$ (Volume 3, Definition 3.1.3). Let $K^s$ be a separable closure of $K$, let $w$ be an extension of $\nu$ to $K^s$, and let $D(w) = \{\sigma \in \operatorname{Gal}(K^s/K) : \sigma(\mathcal{O}_w) = \mathcal{O}_w\}$ be its decomposition group. The *henselization* $(K^h, \nu^h)$ is the fixed field $K^h$ of $D(w)$, with the restriction $\nu^h$ of $w$ (Volume 3, Definition 3.4.9). Another choice of $K^s$ and $w$ gives a field that is isomorphic to $K^h$ over $K$, by an isomorphism that respects the valuations (Volume 3, Theorem 3.4.4, and the remark after Definition 3.4.9). By Volume 3, Theorem 3.4.11, $K^h/K$ is immediate and $K^h$ is henselian. It is separable algebraic over $K$, because $K^h \subseteq K^s$. We write $\nu$ for $\nu^h$.

Note that $\sigma \in D(w)$ if and only if $w \circ \sigma = w$. Indeed, the valuation ring of $w \circ \sigma$ is $\sigma^{-1}(\mathcal{O}_w)$, and $D(w)$ is a group. Two valuations with the same valuation ring differ by an isomorphism $\varphi$ of ordered groups between the value groups. Here $w \circ \sigma$ and $w$ agree on $K$, so $\varphi$ is the identity on $\Gamma_K$. Each value $\gamma$ of $w$ has a multiple $n\gamma \in \Gamma_K$ with $n \ge 1$, because $K^s/K$ is algebraic. Then $n\varphi(\gamma) = n\gamma$, so $\varphi(\gamma) = \gamma$. The same argument shows that two extensions of $\nu$ to an algebraic extension of $K$ with the same valuation ring are equal. So in the definition of a henselian field it does not matter if we count valuations or valuation rings.

**Lemma 8.2.3 (the universal property of the henselization).** Let $(K, \nu)$ be a valued field, and let $(H, \nu_H)$ be a henselian valued field that is an extension of $(K, \nu)$. Then there is exactly one embedding $K^h \to H$ over $K$ that respects the valuations.

Status: known [Kuh-book]. It is fact (a) of Section 3.45, and a part of (F2) of Section 7.2. Volume 3, Section 3.4, quotes it. We give the proof.

This statement is not in Lean in this form. The minimality of the henselization inside a fixed field $\Omega$ is `Singularity.henselizationOver_le` (Volume 3, Section 3.4).

*Proof.* Let $\Omega_H$ be an algebraic closure of $H$. By Volume 3, Corollary 1.3.5, $\nu_H$ has an extension $w_H$ to $\Omega_H$, and it is the only one, because $H$ is henselian. Let $K^s$ be the separable closure of $K$ in $\Omega_H$, and let $w$ be the restriction of $w_H$ to $K^s$. Let $G = \operatorname{Gal}(K^s/K)$, $D = D(w)$, and let $Z$ be the fixed field of $D$. We may take $K^h = Z$. Indeed, another henselization is isomorphic to $Z$ over $K$ by an isomorphism $\varphi$ that respects the valuations, and $\tau \mapsto \tau \circ \varphi$ is a bijection between the embeddings of $Z$ and the embeddings of the other henselization.

Existence. Let $H_0 = K^s \cap H$. The extension $K^s/H_0$ is Galois, because $K^s/K$ is Galois. Let $\sigma \in \operatorname{Gal}(K^s/H_0)$. The compositum $HK^s$ is Galois over $H$, and the restriction to $K^s$ is an isomorphism $\operatorname{Gal}(HK^s/H) \to \operatorname{Gal}(K^s/H_0)$ [Lan02, Chapter VI, Theorem 1.12]. So $\sigma$ extends to an automorphism of $HK^s$ over $H$, and this extends to an automorphism $\sigma'$ of $\Omega_H$ [Lan02, Chapter V, Theorem 2.8]. The valuation $w_H \circ \sigma'$ of $\Omega_H$ extends $\nu_H$, because $\sigma'$ is the identity on $H$. So $w_H \circ \sigma' = w_H$. On $K^s$ this gives $w \circ \sigma = w$, so $\sigma \in D$. Thus $\operatorname{Gal}(K^s/H_0) \subseteq D$. A larger group has a smaller fixed field. So $Z$ lies in the fixed field of $\operatorname{Gal}(K^s/H_0)$, and this fixed field is $H_0$, because $K^s/H_0$ is Galois. So $Z \subseteq H_0 \subseteq H$. The valuations of $Z$ and of $H$ are both restrictions of $w_H$, so the inclusion $Z \subseteq H$ respects the valuations.

Uniqueness. Let $\tau \colon Z \to H$ be an embedding over $K$ that respects the valuations. The image $\tau(Z)$ is separable algebraic over $K$, so $\tau(Z) \subseteq K^s$. The map $\tau$ extends to an embedding $\sigma \colon K^s \to \Omega_H$ over $K$ [Lan02, Chapter V, Theorem 2.8]. The extension $K^s/K$ is normal, so $\sigma(K^s) = K^s$, and $\sigma \in G$. For $a \in Z$ we have $w(\sigma(a)) = w_H(\tau(a)) = \nu_H(\tau(a)) = w(a)$. So $w \circ \sigma$ and $w$ are two extensions to $K^s$ of the valuation $w|_Z$ of $Z$. The field $Z$ is henselian (Volume 3, Theorem 3.4.11, part 3), so $w \circ \sigma = w$, and $\sigma \in D$. Each element of $D$ is the identity on $Z$. So $\tau = \sigma|_Z$ is the inclusion $Z \subseteq H$. Thus the embedding of the first part is the only one. $\square$

**Lemma 8.2.4 (complete fields are henselian).**

1. Let $(K, \nu)$ be a complete valued field with real values. Let $f \in \mathcal{O}_K[X]$ be monic, and let $a_0 \in \mathcal{O}_K$ with $\nu(f(a_0)) > 0$ and $\nu(f'(a_0)) = 0$. Then there is $a \in \mathcal{O}_K$ with $f(a) = 0$ and $\nu(a - a_0) > 0$. So $\mathcal{O}_K$ satisfies Hensel's lemma, and $(K, \nu)$ is henselian.
2. Let $(K, \nu)$ be henselian, let $L/K$ be an algebraic extension, and let $w$ be the extension of $\nu$ to $L$. Then $(L, w)$ is henselian.
3. Let $(K, \nu)$ be henselian. Then $K^h = K$: the field $K$ with the identity is a henselization of $K$.

Status: known [Kuh-book]. Parts 1 and 2 are fact (b) of Section 3.45, and part 1 is a part of (F2) of Section 7.2. We give the proof.

This statement is not in Lean.

*Proof.* (1) Let $\varepsilon = \nu(f(a_0))$. We define $a_{n+1} = a_n - f(a_n)/f'(a_n)$, and we show by induction on $n$ that $a_n \in \mathcal{O}_K$, $\nu(f'(a_n)) = 0$, $\nu(a_n - a_0) > 0$ and $\nu(f(a_n)) \ge 2^n\varepsilon$. For $n = 0$ this is the hypothesis. Assume it for $n$. Let $h = -f(a_n)/f'(a_n)$. Then $\nu(h) = \nu(f(a_n)) \ge 2^n\varepsilon > 0$. So $a_{n+1} = a_n + h \in \mathcal{O}_K$, and $\nu(a_{n+1} - a_0) > 0$. In $\mathcal{O}_K[X, Y]$ we have $f(X + Y) = f(X) + f'(X)Y + Y^2g(X, Y)$ for a polynomial $g$ with coefficients in $\mathcal{O}_K$. With $X = a_n$ and $Y = h$ the first two terms cancel, so $f(a_{n+1}) = h^2g(a_n, h)$, and $\nu(f(a_{n+1})) \ge 2\nu(h) \ge 2^{n+1}\varepsilon$. In the same way $f'(a_{n+1}) - f'(a_n)$ is $h$ times an element of $\mathcal{O}_K$, so it has a positive value, and $\nu(f'(a_{n+1})) = 0$. This ends the induction. Now $\nu(a_{n+1} - a_n) = \nu(h) \ge 2^n\varepsilon$, and $2^n\varepsilon \to \infty$ because $\varepsilon$ is a positive real number. So $(a_n)$ is a Cauchy sequence. It has a limit $a \in K$. For large $n$ we have $\nu(a - a_n) > 0$, so $a \in \mathcal{O}_K$ and $\nu(a - a_0) > 0$. A polynomial map is continuous, so $f(a) = \lim f(a_n) = 0$. If $\nu(f(a_0)) = \infty$, then all $a_n$ are equal to $a_0$, and $a = a_0$.

Let $f \in \mathcal{O}_K[X]$ be monic, and let its reduction $\bar f$ have a simple root $\alpha \in \kappa_K$. Choose $a_0 \in \mathcal{O}_K$ with the residue $\alpha$. Then $\nu(f(a_0)) > 0$, and $\nu(f'(a_0)) = 0$ because $\bar f'(\alpha) \ne 0$. The first claim gives a root $a$ of $f$ with the residue $\alpha$. So $\mathcal{O}_K$ satisfies Hensel's lemma in the sense of Volume 3, Section 3.4, and Volume 3, Theorem 3.4.12, shows that $(K, \nu)$ is henselian.

(2) The valuation $\nu$ has exactly one extension $w$ to $L$, because $K$ is henselian. Let $M/L$ be algebraic, and let $u_1$ and $u_2$ be extensions of $w$ to $M$. Then $u_1$ and $u_2$ are extensions of $\nu$ to the algebraic extension $M/K$. So $u_1 = u_2$.

(3) Let $K^s$ be a separable closure of $K$, and let $w$ be an extension of $\nu$ to $K^s$. For $\sigma \in \operatorname{Gal}(K^s/K)$ the valuation $w \circ \sigma$ is an extension of $\nu$ to $K^s$. So $w \circ \sigma = w$, because $K$ is henselian. So $D(w)$ is the whole Galois group, and its fixed field is $K$. $\square$

Let $(H, \nu_H)$ be a henselian valued field, and let $A \subseteq H$ be a subfield. Lemma 8.2.3 gives exactly one embedding of $A^h$ in $H$ over $A$ that respects the valuations. We write $h_H(A)$ for its image. It is a henselization of $A$, and it is henselian. Its properties are in Lemma 3.52.1. We use the ones in Lemma 8.2.5, and we prove them there.

### Closures in a complete field

In the rest of this section $(\Omega, \nu)$ is a complete valued field with real values. By Lemma 8.2.4, $\Omega$ is henselian. For a subfield $A \subseteq \Omega$ we write $\bar A$ for the closure of $A$ in $\Omega$, and $h(A) = h_\Omega(A)$.

**Lemma 8.2.5 (closures).** Let $A \subseteq B$ be subfields of $\Omega$.

1. The closure $\bar A$ is a subfield of $\Omega$. It is complete and henselian, and $h(A) \subseteq \bar A$.
2. If $B \subseteq \bar A$, then $\bar B = \bar A$.
3. Let $H$ be a henselian subfield of $\Omega$ with $A \subseteq H$. Then $h_H(A) = h(A)$. In particular $h(A) \subseteq H$.
4. If $B \subseteq h(A)$, then $h(B) = h(A)$.
5. Let $F \subseteq \Omega$ be a subfield of rank one with $\bar F = \Omega$. Then $\Omega$ is a completion of $F$. A subfield $E \subseteq F$ is dense in $F$ if and only if $F \subseteq \bar E$, and then $\bar E = \Omega$.

Status: known. Parts 1 to 4 are Lemma 3.57.1, parts 1 to 3, and Lemma 3.52.1, parts 1 and 2. We give the proof.

Lean: part 1 without the completeness is in Lean in a form (tamnd/singularity-lean#578, box E1 of tamnd/singularity-lean#676). The closure of a subfield $A$ of a valued field $\Omega$ is `Singularity.valuationClosure`. It is henselian when $\Omega$ is algebraically closed with an archimedean value group (`Singularity.henselianLocalRing_valuationClosure`), and it contains the henselization of $A$ in $\Omega$ (`Singularity.henselizationOver_le_valuationClosure`). The completeness of $\bar A$ and parts 2 to 5 are not in Lean.

*Proof.* (1) Let $a, b \in \bar A$, with $a = \lim a_r$ and $b = \lim b_r$ for sequences in $A$. Then $a - b = \lim(a_r - b_r)$ and $ab = \lim a_rb_r$, because $\nu(ab - a_rb_r) \ge \min(\nu(a) + \nu(b - b_r), \nu(b_r) + \nu(a - a_r))$ and $\nu(b_r) = \nu(b)$ for large $r$ when $b \ne 0$. Let $a \ne 0$. For large $r$ we have $a_r \ne 0$ and $\nu(a_r) = \nu(a)$, and $\nu(a^{-1} - a_r^{-1}) = \nu(a_r - a) - 2\nu(a)$, so $a^{-1} = \lim a_r^{-1}$. So $\bar A$ is a subfield. It is closed in the complete space $\Omega$, so it is complete. Lemma 8.2.4, part 1, shows that it is henselian. Lemma 8.2.3 gives an embedding $A^h \to \bar A$ over $A$ that respects the valuations. With the inclusion $\bar A \subseteq \Omega$ it is an embedding $A^h \to \Omega$ of the same kind. By the uniqueness in Lemma 8.2.3 it is the embedding with the image $h(A)$. So $h(A) \subseteq \bar A$.

(2) We have $\bar A \subseteq \bar B$, because $A \subseteq B$. The set $\bar A$ is closed and contains $B$, so $\bar B \subseteq \bar A$.

(3) The embedding $A^h \to H$ with the image $h_H(A)$, followed by the inclusion $H \subseteq \Omega$, is an embedding $A^h \to \Omega$ over $A$ that respects the valuations. By the uniqueness in Lemma 8.2.3 its image is $h(A)$. So $h_H(A) = h(A) \subseteq H$.

(4) The field $h(A)$ is henselian, and it contains $B$. Part 3 for $B$ and $H = h(A)$ gives $h(B) \subseteq h(A)$. The field $h(B)$ is henselian, and it contains $A$. Part 3 for $A$ and $H = h(B)$ gives $h(A) \subseteq h(B)$.

(5) The field $\Omega$ is complete, it has rank one because $\Gamma_F \ne 0$, and each element of $\Omega$ is a limit of a sequence in $F$. So $\Omega$ is a completion of $F$. Let $E$ be dense in $F$, and let $z \in F$. Lemma 8.2.2, part 4, gives $c_r \in E$ with $\nu(z - c_r) > r$ for each $r \ge 1$. So $z = \lim c_r \in \bar E$. Conversely, let $F \subseteq \bar E$, let $z \in F$ and $\gamma \in \Gamma_F$. Then $z = \lim c_r$ for a sequence in $E$, and $\nu(z - c_r) > \gamma$ for large $r$. So $E$ is dense in $F$. In this case part 2 gives $\bar E = \bar F = \Omega$. $\square$

**Lemma 8.2.6 (a field is dense in its henselization).**

1. Let $(L, \nu)$ be a valued field of rank one. Then $L$ is dense in $L^h$.
2. Let $A \subseteq \Omega$ be a subfield of rank one. Then $A$ is dense in $h(A)$, and $\overline{h(A)} = \bar A$.

Status: known. It is fact (M2) of Section 3.55. We give the proof.

This statement is not in Lean in this form. The case of the fields of Target T1 is `Singularity.T1HenselizationDense.henselizationDense_holds` (Section 3.55).

*Proof.* (1) The completion $\hat L$ is complete with real values, so it is henselian by Lemma 8.2.4, part 1. Lemma 8.2.3 gives an embedding $\tau \colon L^h \to \hat L$ over $L$ that respects the valuations. Let $c \in L^h$ and $\gamma \in \Gamma_{L^h}$. Then $\gamma \in \Gamma_L$, because $L^h/L$ is immediate. The field $L$ is dense in $\hat L$ by Lemma 8.2.5, part 5, so there is $a \in L$ with $\nu(\tau(c) - a) > \gamma$. Now $\tau(c) - a = \tau(c - a)$, so $\nu(c - a) = \nu(\tau(c) - a) > \gamma$.

(2) The field $h(A)$ is the image of $A^h$ by an isomorphism over $A$ that respects the valuations. Part 1 shows that $A$ is dense in $A^h$, so $A$ is dense in $h(A)$. Part 1 of Lemma 8.2.5 gives $h(A) \subseteq \bar A$, and then part 2 gives $\overline{h(A)} = \bar A$. $\square$

Now let $k$, $x_1, \dots, x_m$, $K_0 = k(x)$ and the distance $\Lambda$ be as in Definition 8.1.1, with $K_0 \subseteq \Omega$. For $y \in \Omega$ we have $\Lambda(y) = \sup_{a \in K_0}\nu(y - a)$ in $\mathbb{R} \cup \{\infty\}$. The valuation of $K_0$ is the monomial valuation, so $K_0$ has rank one.

**Lemma 8.2.7 (the distance to $K_0$).** Let $y \in \Omega$.

1. $K_0$ is dense in $h(K_0)$.
2. $\Lambda(y) = \sup_{b \in h(K_0)}\nu(y - b)$.
3. $\Lambda(y) = \infty$ if and only if $y \in \bar K_0$. In particular $\Lambda(y) = \infty$ for each $y \in h(K_0)$.

Status: known. It is Lemma 3.57.1, part 4. We give the proof.

This statement is not in Lean.

*Proof.* (1) This is Lemma 8.2.6, part 2, for $A = K_0$.

(2) Let $\Lambda'$ be the supremum over $h(K_0)$. We have $K_0 \subseteq h(K_0)$, so $\Lambda(y) \le \Lambda'$. Let $b \in h(K_0)$. If $b = y$, then $y \in h(K_0) \subseteq \bar K_0$ by Lemma 8.2.6, part 2, and part 3 below gives $\Lambda(y) = \infty$. Let $b \ne y$. By part 1 there is $a \in K_0$ with $\nu(b - a) > \nu(y - b)$. Then $\nu(y - a) = \nu(y - b)$, so $\nu(y - b) \le \Lambda(y)$. So $\Lambda' \le \Lambda(y)$.

(3) By the definition of a supremum, $\Lambda(y) = \infty$ if and only if for each real number $B$ there is $a \in K_0$ with $\nu(y - a) > B$. This holds if and only if $y$ is a limit of a sequence in $K_0$, that is, $y \in \bar K_0$. The last claim follows from $h(K_0) \subseteq \bar K_0$. $\square$

The proof of part 2 uses part 3 only for $y \in h(K_0)$, and the proof of part 3 does not use part 2.

### Examples

**Example 8.2.8 (Laurent series).** Let $k$ be a field, let $\Omega = k((u))$ be the field of formal Laurent series, and let $\nu = \operatorname{ord}_u$. It is complete with real values. Each series $\sum_{n \ge n_0}c_nu^n$ is the limit of its partial sums, which lie in $k[u, u^{-1}]$. So $\overline{k(u)} = \Omega$, and $\Omega$ is a completion of $k(u)$. By Lemma 8.2.5, part 5, a subfield $E \subseteq k(u)$ is dense in $k(u)$ if and only if $\bar E = \Omega$. Lemma 8.2.6 gives $h(k(u)) \subseteq \Omega$, and $k(u)$ is dense in $h(k(u))$.

This statement is not in Lean.

**Example 8.2.9 (a henselization that is larger than the field).** Let $k$ and $\Omega = k((u))$ be as in Example 8.2.8, and let $\operatorname{char}k \ne 2$. The polynomial $f = X^2 - (1 + u)$ has the reduction $X^2 - 1 = (X - 1)(X + 1)$, and $1$ is a simple root, because $1 \ne -1$ in $k$. Lemma 8.2.4, part 1, gives $s \in \Omega$ with $s^2 = 1 + u$ and $\nu(s - 1) > 0$. We show that $s \in h(k(u))$ and $s \notin k(u)$.

Let $H = h(k(u))$, and let $\bar\Omega$ be an algebraic closure of $\Omega$, with the unique extension of $\nu$ (Lemma 8.2.4). The roots of $f$ are $s$ and $-s$, and they are distinct, so $s$ is separable over $H$. Each conjugate $s' \ne s$ of $s$ over $H$ is $-s$, and $\nu(s - (-s)) = \nu(2s) = 0$. The element $\beta = 1$ lies in $H$, and $\nu(s - 1) > 0$. Krasner's lemma (Volume 5, Lemma 4.10.1) gives $H(s) \subseteq H(1) = H$. So $s \in H$.

Assume that $s = g_1/g_2$ with $g_1, g_2 \in k[u]$ coprime. Then $g_1^2 = (1 + u)g_2^2$. The irreducible polynomial $1 + u$ divides the left side with an even multiplicity and the right side with an odd multiplicity. This is false. So $s \notin k(u)$, and $k(u) \ne h(k(u))$. By Lemma 8.2.4, part 3, the field $k(u)$ is not henselian. It is dense in $h(k(u))$ by Lemma 8.2.6.

This statement is not in Lean.

**Example 8.2.10 (a subfield that is not dense).** Let $k$ be a field, and let $E = k(u^2) \subseteq L = k(u)$, with $\nu = \operatorname{ord}_u$. Then $\Gamma_E = 2\mathbb{Z}$ and $\Gamma_L = \mathbb{Z}$. By Lemma 8.2.2, part 2, $E$ is not dense in $L$. Directly: $\nu(u - c) \le 1$ for each $c \in E$, because $\nu(c)$ is even and $\nu(u) = 1$. In $\Omega = k((u))$ the closure of $E$ is $k((u^2))$, and it does not contain $u$.

This statement is not in Lean.

**Example 8.2.11 (the trivial valuation).** Let $L$ be a field with the trivial valuation. Then $\Gamma_L = 0$, and Lemma 8.2.2, part 1, shows that $L$ is the only dense subfield of $L$. With the condition $\nu(z - c) \ge \gamma$ in place of $\nu(z - c) > \gamma$, each subfield would be dense. This is the reason for the strict inequality in Definition 8.2.1.

This statement is not in Lean.

**Example 8.2.12 (an element at a finite distance).** Let $p$ be a prime, let $k = \bar{\mathbb{F}}_p$, and let $H$, $x_1 = x^1$, $x_2 = x^{\sqrt2}$ and $t_1$ be as in Example 3.57.12. The field $H$ is complete with real values. Example 3.57.12 shows that $\Lambda(t_1) = 1$. So $t_1 \notin \bar K_0$ by Lemma 8.2.7, part 3, and $t_1 \notin h(K_0)$. The element $t_1$ is the limit of the elements $a_r$ of $K_0$ only in the weak sense that $\nu(t_1 - a_r)$ increases. These values tend to $1$ and not to $\infty$.

This statement is not in Lean.

### Exercises

1. Let $(L, \nu)$ be a valued field with $\Gamma_L \ne 0$. Show that $E$ is dense in $L$ if and only if for each $z \in L$ and each $\gamma \in \Gamma_L$ there is $c \in E$ with $\nu(z - c) \ge \gamma$. Hint: $\Gamma_L$ has an element larger than $\gamma$.
2. Let $E \subseteq E' \subseteq L$ be fields, let $E$ be dense in $E'$, and let $E'$ be dense in $L$. Show that $E$ is dense in $L$. Hint: use the ultrametric inequality with the same $\gamma$ twice.
3. Show that a field with the trivial valuation is henselian. Hint: let $x$ be algebraic over $K$ with $x^n + c_{n-1}x^{n-1} + \dots + c_0 = 0$ and $w(x) < 0$; compare $w(x^n)$ with $w(c_ix^i)$.
4. Let $(K, \nu)$ be a valued field of rank one. Show that $K^h$ embeds in $\hat K$ over $K$, and that the closure of $K^h$ in $\hat K$ is $\hat K$. Hint: Lemmas 8.2.3, 8.2.4 and 8.2.5.
5. In Example 8.2.9, let $\operatorname{char}k = 2$. Show that $X^2 - (1 + u)$ has the root $1 + u^{1/2}$ only in an inseparable extension, and that $1 + u$ is not a square in $k((u))$ when $k$ is perfect of characteristic $2$. Hint: in characteristic $2$ the square of a series has only even exponents.
6. Let $A \subseteq \Omega$ be a subfield of rank one, and let $B$ be a finite separable extension of $A$ inside $h(A)$. Show that $h(B) = h(A)$ and $\bar B = \bar A$. Hint: Lemma 8.2.5, parts 1, 2 and 4.

### What this section does not prove

- It does not prove the existence of the completion. It quotes it [Kuh-book].
- It does not prove Krasner's lemma. Volume 5, Lemma 4.10.1, proves it, and only Example 8.2.9 uses it in this section.
- It does not prove (F1) and (F6) of Section 7.2, on finite extensions of complete fields and on algebraic closures. The chapter does not use (F6). It uses (F1) through Lemma 7.2.2 in Section 8.5.

### Status

- All the statements of this section are known. The proofs are written for this chapter from the decomposition theory of Volume 3, Section 3.4, with the theorem on natural irrationalities [Lan02].
- Definition 8.2.1 and parts 1 to 3 of Lemma 8.2.2 are in Lean (Volume 9, Section 3.45). Lemma 8.2.5, part 1, without the completeness, is in Lean in a form (tamnd/singularity-lean#578). The other statements are not in Lean in the form of this section.
- A reading of Part 8 inside the project (research notes, full-reading-1-chapter8) checked each proof of this section as a referee and as a student, and it found no false step. The later sections of Part 8 now cite the parts of Lemmas 8.2.2 to 8.2.7 in place of new proofs of the same facts. No outside expert has read this section.

### Notes and references

The facts of this section are standard in valuation theory. The universal property of the henselization is in the book of Kuhlmann [Kuh-book] and in the book of Engler and Prestel, *Valued Fields*, Section 5.2. The notion of a field that lies in the completion of a subfield is the notion of Knaf and Kuhlmann [KK09].

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the completion of a valued field of rank one, and the universal property of the henselization, which this section proves.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: Chapter V, Theorem 2.8 (extension of embeddings), and Chapter VI, Theorem 1.12 (natural irrationalities), in the proof of Lemma 8.2.3.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: the notion of a field in the completion of a subfield.
