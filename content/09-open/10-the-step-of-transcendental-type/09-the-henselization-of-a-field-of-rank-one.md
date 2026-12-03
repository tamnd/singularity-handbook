---
title: The henselization of a valued field of rank one
nodes: []
sources: [Kuh-book, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The henselization of a valued field of rank one

This section is an appendix to the chapter. The claim on the henselization in Theorem 10.1.1, Lemma 10.3.11 and Propositions 10.7.1 and 10.7.4 use four facts on the henselization $E^h$ of a valued field $E$ of rank one. The first fact says what $E^h$ is when it sits inside a given henselian field. The second fact says that it is unique there. The third fact says that $E^h|E$ is immediate. The fourth fact says that $E$ is dense in $E^h$. Volume 3, Section 3.4 constructs the henselization as a decomposition field, and it proves that the henselization is immediate and henselian. It quotes the universal property. This section proves the universal property in the form that the chapter uses (Proposition 10.9.2). It proves the lemma of Hensel in a complete field of rank one (Lemma 10.9.3), it constructs the completion (Proposition 10.9.4), and it deduces the density (Theorem 10.9.5). Corollaries 10.9.6 and 10.9.7 give the consequences for pseudo Cauchy sequences. Example 10.9.8 computes the henselization of $k(u)$, and Example 10.9.9 gives a field of rank two that is not dense in its henselization.

### Setting

A valued field $(E, \nu)$ has *rank one* if its value group $\nu(E^\times)$ is not zero and has rank one. By Volume 3, Lemma 1.2.6, this means that $\nu(E^\times)$ is archimedean. By Hölder's theorem [Kuh-book], an archimedean ordered group embeds into $(\mathbb{R}, +)$ as an ordered group. We fix such an embedding and view the values in $\mathbb{R}$. A nonzero subgroup of $\mathbb{R}$ is cofinal in $\mathbb{R}$: for each real number $\gamma$ it has an element larger than $\gamma$.

Let $(L, \nu)$ be an algebraic extension of $(E, \nu)$. By Volume 3, Corollary 2.1.3, the quotient of its value group by $\nu(E^\times)$ is a torsion group. So its value group lies in the divisible hull of $\nu(E^\times)$, the embedding into $\mathbb{R}$ extends in exactly one way, and the values of $L$ are again real numbers. Two valuations of $L$ with the same valuation ring that agree on $E$ are then equal. Indeed, they differ by an order isomorphism $\varphi$ of value groups that is the identity on $\nu(E^\times)$. For each value $\gamma$ there is $n \ge 1$ with $n\gamma \in \nu(E^\times)$, so $n\varphi(\gamma) = n\gamma$, and $\varphi(\gamma) = \gamma$. So in algebraic extensions we may identify a valuation with its valuation ring, and we do this in the Galois arguments below.

A *valued $E$-embedding* $\iota \colon (K', \nu') \to (\Omega, \nu)$ of valued field extensions of $(E, \nu)$ is an $E$-embedding of fields with $\iota^{-1}(\mathcal{O}_\Omega) = \mathcal{O}_{K'}$. For $\sigma$ an isomorphism of fields and $\mathcal{O}$ a valuation ring, $\sigma(\mathcal{O})$ is a valuation ring. As in Volume 3, Section 3.4, the decomposition group of an extension $w$ of $\nu$ to a Galois extension $N$ of $E$ is $D(w) = \{\sigma \in \operatorname{Gal}(N|E) : \sigma(\mathcal{O}_w) = \mathcal{O}_w\}$.

Let $E \subseteq E'$ be valued fields of rank one. We say that $E$ is *dense* in $E'$ if for each $z \in E'$ and each real number $\gamma$ there is $c \in E$ with $\nu(z - c) > \gamma$. Since $\nu(E'^\times)$ is cofinal in $\mathbb{R}$, this is Definition 3.45.4.

### The henselization inside a henselian field

**Definition 10.9.1 (the henselization inside a henselian field).** Let $(\Omega, \nu)$ be a henselian valued field of rank one, and let $E \subseteq \Omega$ be a subfield on which $\nu$ is not trivial. Let $\bar\Omega$ be an algebraic closure of $\Omega$, and let $\bar\nu$ be the extension of $\nu$ to $\bar\Omega$. It exists by Volume 3, Corollary 1.3.5, and it is unique, because $\Omega$ is henselian (Volume 3, Definition 3.1.3). Let $E^s \subseteq \bar\Omega$ be the set of elements that are separable algebraic over $E$, let $\nu_s$ be the restriction of $\bar\nu$ to $E^s$, and let $D = D(\nu_s) \subseteq \operatorname{Gal}(E^s|E)$. The *henselization of $E$ inside $\Omega$* is the fixed field
$$E^h_\Omega = (E^s)^D,$$
with the restriction of $\bar\nu$. We write $E^h$ for $E^h_\Omega$ when $\Omega$ is clear.

This makes precise the phrase "the henselization of $E$ inside $L^h$" in Lemma 10.3.11 and Theorem 10.1.1.

Status: a standard definition. The field $E^s$ is a separable closure of $E$, and $\nu_s$ is an extension of $\nu|_E$ to it. So $E^h_\Omega$ is the henselization of $(E, \nu)$ in the sense of Volume 3, Definition 3.4.9, for this choice of the separable closure and of the extension.

This statement is not yet in Lean.

The definition uses $\bar\Omega$, but Proposition 10.9.2, part 4, shows that $E^h_\Omega$ does not depend on this choice. It applies to $\Omega = L^h$ for a valued field $L$ of rank one, because $L^h$ is henselian (Volume 3, Theorem 3.4.11, part 3) and $L^h|L$ is immediate. It applies to the field $H$ of Hahn series of Section 10.7, which is henselian [Kuh-book]. It applies to the completion $\hat E$ of Proposition 10.9.4.

**Proposition 10.9.2 (the universal property).** Let $(\Omega, \nu)$ and $E$ be as in Definition 10.9.1.

1. $E^h_\Omega \subseteq \Omega$.
2. Let $(K', \nu')$ be a henselization of $(E, \nu|_E)$ in the sense of Volume 3, Definition 3.4.9. Then there is exactly one valued $E$-embedding $\iota \colon K' \to \Omega$. Each valued $E$-embedding of $K'$ into $\Omega$ has the image $E^h_\Omega$.
3. $E^h_\Omega|E$ is separable algebraic and immediate, and $E^h_\Omega$ is henselian. A valued $E$-embedding $\iota$ as in part 2 preserves the values: $\nu(\iota(x)) = \nu'(x)$ for each $x \in K'$.
4. Let $\Omega' \subseteq \Omega$ be a subfield that contains $E$ and is henselian for the restriction of $\nu$. Then $E^h_{\Omega'} = E^h_\Omega$. In particular $E^h_\Omega$ does not depend on the choice of $\bar\Omega$.
5. If $(E, \nu|_E)$ is henselian, then $E^h_\Omega = E$. In particular $(E^h_\Omega)^h_\Omega = E^h_\Omega$.

This is the universal property that Volume 3 quotes after Theorem 3.4.11 from [Kuh-book], in the form that this chapter uses.

Status: standard ([Kuh-book]; A. J. Engler and A. Prestel, Valued Fields). We give a complete proof from Volume 3, Section 3.4, and from Galois theory [Lan02].

This statement is not yet in Lean. In Lean the minimality is `Singularity.henselizationOver_le` (Volume 3, after Theorem 3.4.11).

*Proof.* We use three facts of Galois theory. (G1) An embedding of a field $F$ into an algebraically closed field extends to each algebraic extension of $F$ [Lan02, Chapter V, Theorem 2.8]. (G2) Let $N|E$ be Galois, and let $F$ be an extension of $E$ such that $N$ and $F$ lie in a common field. Then $NF|F$ is Galois, and the restriction $\tau \mapsto \tau|_N$ is an isomorphism of $\operatorname{Gal}(NF|F)$ onto $\operatorname{Gal}(N|N \cap F)$ [Lan02, Chapter VI, Theorem 1.12]. (G3) If $N|E$ is Galois and $M$ is an intermediate field, then $N|M$ is Galois, and the fixed field of $\operatorname{Gal}(N|M)$ is $M$ [Lan02, Chapter VI, Section 1].

(1) Put $M = E^s \cap \Omega$. We show that $\operatorname{Gal}(E^s|M) \subseteq D$. Let $\sigma \in \operatorname{Gal}(E^s|M)$. The extension $E^s|E$ is Galois, so by (G2) with $N = E^s$ and $F = \Omega$ there is $\tau \in \operatorname{Gal}(E^s\Omega|\Omega)$ with $\tau|_{E^s} = \sigma$. By (G1) the map $\tau$ extends to an $\Omega$-embedding $\tilde\tau \colon \bar\Omega \to \bar\Omega$. Its image is an algebraically closed field that contains $\Omega$, and $\bar\Omega$ is algebraic over it, so $\tilde\tau$ is an automorphism. The ring $\tilde\tau^{-1}(\mathcal{O}_{\bar\nu})$ is a valuation ring of $\bar\Omega$, and its intersection with $\Omega$ is $\tilde\tau^{-1}(\mathcal{O}_{\bar\nu} \cap \Omega) = \mathcal{O}_\Omega$, because $\tilde\tau$ fixes $\Omega$. So it is the ring of an extension of $\nu$ to $\bar\Omega$. Since $\Omega$ is henselian, $\tilde\tau^{-1}(\mathcal{O}_{\bar\nu}) = \mathcal{O}_{\bar\nu}$. Intersect with $E^s$, which $\tilde\tau$ maps onto itself: $\sigma(\mathcal{O}_{\nu_s}) = \mathcal{O}_{\nu_s}$. So $\sigma \in D$. Hence $E^h_\Omega = (E^s)^D$ lies in the fixed field of $\operatorname{Gal}(E^s|M)$, which is $M$ by (G3). So $E^h_\Omega \subseteq M \subseteq \Omega$.

(2) Let $S'$ be the separable closure of $E$ and $w'$ the extension of $\nu$ to $S'$ that define $K'$, so that $K' = (S')^{D'}$ with $D' = D(w')$, and $\nu'$ is the restriction of $w'$. Let $\sigma \colon S' \to E^s$ be an $E$-isomorphism. Then
$$\sigma(\mathcal{O}_{w'}) = \mathcal{O}_{\nu_s} \implies \sigma(K') = E^h_\Omega. \tag{$*$}$$
Indeed, if $\sigma(\mathcal{O}_{w'}) = \mathcal{O}_{\nu_s}$, then for $\alpha \in \operatorname{Gal}(S'|E)$ we have $\alpha(\mathcal{O}_{w'}) = \mathcal{O}_{w'}$ if and only if $\sigma\alpha\sigma^{-1}(\mathcal{O}_{\nu_s}) = \mathcal{O}_{\nu_s}$. So $\sigma D'\sigma^{-1} = D$, and $\sigma$ maps the fixed field of $D'$ onto the fixed field of $D$.

Existence. By (G1) there is an $E$-embedding $\sigma_0 \colon S' \to \bar\Omega$. Its image consists of separable algebraic elements over $E$, so it lies in $E^s$. The image is separably closed, and $E^s$ is separable algebraic over it, so $\sigma_0(S') = E^s$. The ring $\sigma_0^{-1}(\mathcal{O}_{\nu_s})$ is the ring of an extension of $\nu|_E$ to $S'$. By Volume 3, Theorem 3.4.4, for the Galois extension $S'|E$, there is $\rho \in \operatorname{Gal}(S'|E)$ with $\rho(\mathcal{O}_{w'}) = \sigma_0^{-1}(\mathcal{O}_{\nu_s})$. Put $\sigma = \sigma_0\rho$. Then $\sigma(\mathcal{O}_{w'}) = \mathcal{O}_{\nu_s}$, and by $(*)$ the map $\iota = \sigma|_{K'}$ is an $E$-isomorphism of $K'$ onto $E^h_\Omega$. It is valued: $\iota^{-1}(\mathcal{O}_{\bar\nu} \cap E^h_\Omega) = \sigma^{-1}(\mathcal{O}_{\nu_s}) \cap K' = \mathcal{O}_{w'} \cap K' = \mathcal{O}_{K'}$. By part 1, $E^h_\Omega \subseteq \Omega$, and $\mathcal{O}_{\bar\nu} \cap \Omega = \mathcal{O}_\Omega$. So $\iota$ is a valued $E$-embedding into $\Omega$.

The image. Let $\iota \colon K' \to \Omega$ be any valued $E$-embedding. The elements of $\iota(K')$ are separable algebraic over $E$, so $\iota(K') \subseteq E^s$. As in the existence part, (G1) extends $\iota$ to an $E$-isomorphism $\sigma \colon S' \to E^s$. The rings $\sigma^{-1}(\mathcal{O}_{\nu_s})$ and $\mathcal{O}_{w'}$ are rings of extensions of $\nu'$ from $K'$ to $S'$. Indeed, $\sigma^{-1}(\mathcal{O}_{\nu_s}) \cap K' = \iota^{-1}(\mathcal{O}_\Omega) = \mathcal{O}_{K'}$, because $\bar\nu$ restricts to $\nu$ on $\Omega$. The field $K'$ is henselian by Volume 3, Theorem 3.4.11, part 3. So the two rings are equal, $\sigma(\mathcal{O}_{w'}) = \mathcal{O}_{\nu_s}$, and $(*)$ gives $\iota(K') = \sigma(K') = E^h_\Omega$.

Uniqueness. Let $\iota_1, \iota_2$ be valued $E$-embeddings of $K'$ into $\Omega$. Both have the image $E^h_\Omega$, so $\alpha = \iota_1^{-1}\iota_2$ is an $E$-automorphism of $K'$ with $\alpha(\mathcal{O}_{K'}) = \mathcal{O}_{K'}$. The field $S'$ is a separable closure of $K'$ and is normal over $E$, so by (G1) $\alpha$ extends to $\tilde\alpha \in \operatorname{Gal}(S'|E)$. The ring $\tilde\alpha^{-1}(\mathcal{O}_{w'})$ meets $K'$ in $\alpha^{-1}(\mathcal{O}_{K'}) = \mathcal{O}_{K'}$. Since $K'$ is henselian, $\tilde\alpha^{-1}(\mathcal{O}_{w'}) = \mathcal{O}_{w'}$. So $\tilde\alpha \in D'$, and $\tilde\alpha$ fixes $K' = (S')^{D'}$. Hence $\alpha$ is the identity, and $\iota_1 = \iota_2$.

(3) By Definition 10.9.1, $E^h_\Omega$ is a henselization in the sense of Volume 3, Definition 3.4.9. Volume 3, Theorem 3.4.11, parts 2 and 3, gives that it is immediate and henselian. It lies in $E^s$, so it is separable algebraic over $E$. Let $\iota$ be as in part 2 and $x \in K'^\times$. By Volume 3, Theorem 3.4.11, part 2, for $K'$ there is $c \in E$ with $\nu'(x) = \nu(c)$. Then $u = x/c$ and $u^{-1}$ lie in $\mathcal{O}_{K'}$. So $\iota(u)$ and $\iota(u)^{-1}$ lie in $\mathcal{O}_\Omega$, and $\nu(\iota(u)) = 0$. Hence $\nu(\iota(x)) = \nu(c) + \nu(\iota(u)) = \nu(c) = \nu'(x)$.

(4) Let $\bar\Omega'$ be any algebraic closure of $\Omega'$, and let $K'$ be the field $E^h_{\Omega'}$ defined with $\bar\Omega'$. It is a henselization of $E$ in the sense of Volume 3, Definition 3.4.9, and by part 1 it lies in $\Omega'$. The inclusion $K' \subseteq \Omega' \subseteq \Omega$ is a valued $E$-embedding into $\Omega$. By part 2 its image $K'$ is $E^h_\Omega$, defined with $\bar\Omega$. For $\Omega' = \Omega$ this shows that the choice of $\bar\Omega$ does not matter.

(5) Let $\sigma \in \operatorname{Gal}(E^s|E)$. The ring $\sigma^{-1}(\mathcal{O}_{\nu_s})$ is the ring of an extension of $\nu|_E$ to $E^s$. Since $E$ is henselian, it equals $\mathcal{O}_{\nu_s}$, so $\sigma \in D$. Hence $D = \operatorname{Gal}(E^s|E)$, and its fixed field is $E$ by (G3). The field $E^h_\Omega$ is henselian by part 3, so the first claim, for $E^h_\Omega$ in place of $E$, gives the second. $\square$

Part 2 has two consequences that the chapter uses. First, the henselization of $E$ inside $L^h$ in Lemma 10.3.11, the one inside $F^h$ in Theorem 10.1.1 and the one inside $H$ in Section 10.7 are the same valued field over $E$, up to exactly one valued $E$-isomorphism. Second, by part 4, if $E \subseteq L$ and $L \subseteq \Omega$ with $\Omega$ henselian, then the henselization of $E$ inside $L^h_\Omega$ is the henselization of $E$ inside $\Omega$.

### Hensel's lemma in a complete field of rank one

A sequence $(a_n)_{n \in \mathbb{N}}$ in a valued field $(F, \nu)$ of rank one is a *Cauchy sequence* if for each real number $\gamma$ there is $N$ with $\nu(a_n - a_m) > \gamma$ for all $n, m \ge N$. It *converges* to $a \in F$ if $\nu(a - a_n) \to \infty$. The field is *complete* if each Cauchy sequence in $F$ converges in $F$. A limit is unique, and the limit of a sequence in $\mathcal{O}_F$ lies in $\mathcal{O}_F$, because $\nu(a) \ge \min(\nu(a_n), \nu(a - a_n))$.

**Lemma 10.9.3 (Hensel's lemma in a complete field of rank one).** Let $(F, \nu)$ be a complete valued field of rank one, let $f \in \mathcal{O}_F[X]$, and let $a_0 \in \mathcal{O}_F$ with $\nu(f(a_0)) > 0$ and $\nu(f'(a_0)) = 0$. Then $f$ has a root $a \in \mathcal{O}_F$ with $\nu(a - a_0) \ge \nu(f(a_0))$. In particular $\mathcal{O}_F$ satisfies Hensel's lemma in the sense of Volume 3, Section 3.4, and $(F, \nu)$ is henselian.

Status: standard ([Kuh-book]; Engler and Prestel, Valued Fields). Volume 3, after Definition 3.1.3, quotes the conclusion "complete of rank one implies henselian" from [Kuh-book]. Volume 1, Lemma 4.4.3 is the case of a complete Noetherian local ring, which covers only discrete valuations.

This statement is not yet in Lean.

*Proof.* We use the Taylor formula of Lemma 10.3.2. Write $f = \sum_ja_jX^j$. By Lemma 10.3.2, part 1, $f^{[i]} = \sum_{j \ge i}\binom{j}{i}a_jX^{j - i}$. The binomial coefficients are integers, so $f^{[i]} \in \mathcal{O}_F[X]$, and $f^{[1]} = f'$. For $a, h \in \mathcal{O}_F$, part 3 gives
$$f(a + h) = f(a) + f'(a)h + h^2r, \qquad f'(a + h) = f'(a) + hs, \qquad r, s \in \mathcal{O}_F, \tag{$**$}$$
where the second formula is the Taylor formula for $f' \in \mathcal{O}_F[X]$.

Put $\varepsilon = \nu(f(a_0)) > 0$ and define $a_{n+1} = a_n - f(a_n)/f'(a_n)$. We show by induction on $n$ that $a_n \in \mathcal{O}_F$, $\nu(f'(a_n)) = 0$ and $\nu(f(a_n)) \ge 2^n\varepsilon$. For $n = 0$ this is the hypothesis. Assume it for $n$, and put $h = -f(a_n)/f'(a_n)$. Then $\nu(h) = \nu(f(a_n)) \ge 2^n\varepsilon > 0$, so $h \in \mathcal{O}_F$ and $a_{n+1} = a_n + h \in \mathcal{O}_F$. By $(**)$, $f(a_{n+1}) = f(a_n) + f'(a_n)h + h^2r = h^2r$, so $\nu(f(a_{n+1})) \ge 2\nu(h) \ge 2^{n+1}\varepsilon$. Also $\nu(f'(a_{n+1}) - f'(a_n)) \ge \nu(h) > 0 = \nu(f'(a_n))$, so $\nu(f'(a_{n+1})) = 0$. This completes the induction. If $f(a_n) = 0$ for some $n$, the sequence is constant from $n$ on.

We have $\nu(a_{n+1} - a_n) = \nu(f(a_n)) \ge 2^n\varepsilon$. So for $m > n$, $\nu(a_m - a_n) \ge \min_{n \le l < m}\nu(a_{l+1} - a_l) \ge 2^n\varepsilon$. Here we use that the values are real numbers: $2^n\varepsilon \to \infty$. So $(a_n)$ is a Cauchy sequence, and it converges to some $a \in \mathcal{O}_F$. By $(**)$ with $h = a - a_n$, the difference $f(a) - f(a_n)$ is $(a - a_n)$ times an element of $\mathcal{O}_F$. So $\nu(f(a)) \ge \min(\nu(f(a_n)), \nu(a - a_n)) \to \infty$, and $f(a) = 0$. Finally, each step has $\nu(a_{l+1} - a_l) \ge 2^l\varepsilon \ge \varepsilon$, so $\nu(a_n - a_0) \ge \varepsilon$ for each $n$. Since $\nu(a - a_n) \to \infty$, we get $\nu(a - a_0) \ge \varepsilon$.

Now let $f \in \mathcal{O}_F[X]$ be monic, and let $\alpha$ be a simple root of the reduction $\bar f$ in the residue field. Take $a_0 \in \mathcal{O}_F$ with residue $\alpha$. Then $\nu(f(a_0)) > 0$. The reduction of $f'$ is $\bar f'$, and $\bar f'(\alpha) \ne 0$, so $\nu(f'(a_0)) = 0$. The root $a$ has $\nu(a - a_0) > 0$, so its residue is $\alpha$. So $\mathcal{O}_F$ satisfies Hensel's lemma, and Volume 3, Theorem 3.4.12 shows that $(F, \nu)$ is henselian. $\square$

### The completion

**Proposition 10.9.4 (the completion).** Let $(E, \nu)$ be a valued field of rank one. There is a valued field extension $(\hat E, \hat\nu)$ of $(E, \nu)$ such that $\hat E$ is complete, $E$ is dense in $\hat E$, and $\hat\nu(\hat E^\times) = \nu(E^\times)$. The field $(\hat E, \hat\nu)$ is henselian.

Status: standard ([Kuh-book]; Engler and Prestel, Valued Fields). We give the construction, since the proof of Theorem 10.9.5 rests on it.

This statement is not yet in Lean.

*Proof.* Let $C$ be the set of Cauchy sequences in $E$, and let $Z \subseteq C$ be the set of sequences with $\nu(a_n) \to \infty$. A Cauchy sequence $(a_n)$ is bounded below in value: take $N$ with $\nu(a_n - a_N) > 0$ for $n \ge N$, so $\nu(a_n) \ge \min(\nu(a_N), 0)$ for $n \ge N$. So $C$ is a ring for the termwise operations: $a_nb_n - a_mb_m = a_n(b_n - b_m) + b_m(a_n - a_m)$. The set $Z$ is an ideal of $C$. It is closed under sums, because $\nu(z_n + z'_n) \ge \min(\nu(z_n), \nu(z'_n))$. If $(a_n) \in C$ and $(z_n) \in Z$, then $\nu(a_nz_n) = \nu(a_n) + \nu(z_n) \to \infty$, because the values $\nu(a_n)$ are bounded below.

Step 1: a sequence in $C \setminus Z$ has an eventually constant value. Let $(a_n) \in C \setminus Z$. There is a real number $\gamma$ with $\nu(a_n) < \gamma$ for infinitely many $n$. Take $N$ with $\nu(a_n - a_m) > \gamma$ for $n, m \ge N$, and fix $m \ge N$ with $\nu(a_m) < \gamma$. For each $n \ge N$ we get $\nu(a_n) = \nu(a_m + (a_n - a_m)) = \nu(a_m)$.

Step 2: $\hat E = C/Z$ is a field. Let $(a_n) \in C \setminus Z$, with $\nu(a_n) = \delta$ for $n \ge N$. Put $b_n = 1$ for $n < N$ and $b_n = a_n^{-1}$ for $n \ge N$. For $n, m \ge N$ we have $\nu(b_n - b_m) = \nu(a_m - a_n) - 2\delta$. So $(b_n) \in C$, and $(a_nb_n - 1) \in Z$. So the class of $(a_n)$ is invertible.

Step 3: the valuation. For a class $\alpha$ of $(a_n) \in C \setminus Z$ let $\hat\nu(\alpha)$ be the eventual value of $\nu(a_n)$, and put $\hat\nu(0) = \infty$. If $(a_n) - (a'_n) \in Z$, then eventually $\nu(a_n - a'_n) > \nu(a_n)$, so $\nu(a'_n) = \nu(a_n)$, and $\hat\nu$ is well defined. The rules $\hat\nu(\alpha\beta) = \hat\nu(\alpha) + \hat\nu(\beta)$ and $\hat\nu(\alpha + \beta) \ge \min(\hat\nu(\alpha), \hat\nu(\beta))$ hold, because they hold for all large $n$. The values of $\hat\nu$ are values of $\nu$, so $\hat\nu(\hat E^\times) = \nu(E^\times)$. The constant sequences give an embedding $E \to \hat E$, and $\hat\nu$ restricts to $\nu$.

Step 4: $E$ is dense. Let $\alpha$ be the class of $(a_n)$, and let $\gamma$ be real. Take $m$ with $\nu(a_n - a_m) > \gamma$ for all $n \ge m$. Then $\alpha - a_m$ is the class of $(a_n - a_m)_n$, and $\hat\nu(\alpha - a_m) \ge \gamma$ by Step 3. Raising $\gamma$ gives the strict inequality.

Step 5: $\hat E$ is complete. Let $(\alpha_k)$ be a Cauchy sequence in $\hat E$. By Step 4 choose $b_k \in E$ with $\hat\nu(\alpha_k - b_k) > k$. Then $\nu(b_k - b_l) \ge \min(\hat\nu(b_k - \alpha_k), \hat\nu(\alpha_k - \alpha_l), \hat\nu(\alpha_l - b_l))$, so $(b_k) \in C$. Let $\beta$ be its class. As in Step 4, $\hat\nu(\beta - b_k) \to \infty$. So $\hat\nu(\beta - \alpha_k) \ge \min(\hat\nu(\beta - b_k), \hat\nu(b_k - \alpha_k)) \to \infty$, and $(\alpha_k)$ converges to $\beta$.

Finally, $\hat E$ is complete of rank one, so it is henselian by Lemma 10.9.3. $\square$

### The density

**Theorem 10.9.5 (density).** Let $(\Omega, \nu)$ be a henselian valued field of rank one, and let $E \subseteq \Omega$ be a subfield on which $\nu$ is not trivial. Let $E^h = E^h_\Omega$.

1. $E$ is dense in $E^h$: for each $b \in E^h$ and each real number $\gamma$ there is $c \in E$ with $\nu(b - c) > \gamma$.
2. Let $\hat E$ be as in Proposition 10.9.4. The image of the valued $E$-embedding $\iota \colon E^h \to \hat E$ of Proposition 10.9.2 is the set of elements of $\hat E$ that are separable algebraic over $E$.

This is the fact that Lemma 10.3.11 uses, and that Section 3.23 (before Proposition 3.23.20) and Section 3.45 state for rank one.

Status: standard ([Kuh-book]; Engler and Prestel, Valued Fields). The proof below uses only Propositions 10.9.2 and 10.9.4 and, for part 2, the lemma of Krasner, which Volume 5, Lemma 4.10.1 proves.

This statement is not yet in Lean.

*Proof.* (1) By Proposition 10.9.4 the field $\hat E$ is henselian, of rank one, and contains $E$ as a valued subfield. The field $E^h$ is a henselization of $E$ in the sense of Volume 3, Definition 3.4.9 (Definition 10.9.1). So Proposition 10.9.2, part 2, for the henselian field $\hat E$ gives a valued $E$-embedding $\iota \colon E^h \to \hat E$, and by part 3 it preserves the values. Let $b \in E^h$ and $\gamma \in \mathbb{R}$. Since $E$ is dense in $\hat E$, there is $c \in E$ with $\hat\nu(\iota(b) - c) > \gamma$. Since $\iota$ fixes $E$, we have $\iota(b - c) = \iota(b) - c$, and so $\nu(b - c) = \hat\nu(\iota(b - c)) > \gamma$.

(2) By Proposition 10.9.2, part 2, the image of $\iota$ is $E^h_{\hat E}$, and it consists of separable algebraic elements over $E$. Conversely, let $x \in \hat E$ be separable algebraic over $E$. Put $H_0 = E^h_{\hat E}$. It is henselian (Proposition 10.9.2, part 3) and lies in $\hat E$. Let $x = x_1, x_2, \dots, x_n$ be the conjugates of $x$ over $H_0$ in an algebraic closure of $\hat E$, with the unique extension of $\hat\nu$. If $n = 1$, then $x \in H_0$. If $n \ge 2$, put $\kappa = \max_{i \ge 2}\hat\nu(x - x_i) < \infty$, and take $c \in E$ with $\hat\nu(x - c) > \kappa$, by the density of $E$ in $\hat E$. The lemma of Krasner (Volume 5, Lemma 4.10.1) for the henselian field $H_0$, $\alpha = x$ and $\beta = c$ gives $H_0(x) \subseteq H_0(c) = H_0$. So $x \in H_0$. $\square$

The proof of part 1 is the route that the chapter quotes: the lemma of Hensel in the completion makes $\hat E$ henselian, the uniqueness of the extension of the valuation gives the embedding of $E^h$ into $\hat E$, and the density of $E$ in $\hat E$ passes to $E^h$. The rank one is used twice: the iteration of Lemma 10.9.3 converges because $2^n\varepsilon \to \infty$ in $\mathbb{R}$, and the completion by sequences indexed by $\mathbb{N}$ makes $E$ dense, because the multiples $n\gamma$ of one positive value $\gamma$ are cofinal in the values. Example 10.9.9 shows that part 1 fails in rank two.

### Consequences

**Corollary 10.9.6 (dense subfields).** Let $(\Omega, \nu)$ be a valued field of rank one, and let $E \subseteq E' \subseteq \Omega$ be subfields such that $E$ is dense in $E'$. Then:

1. $E'|E$ is immediate.
2. Let $t \in \Omega \setminus E'$. Then $\nu(t - E) = \nu(t - E')$.
3. Let $t \in \Omega$. If the set $\nu(t - E) \cap \mathbb{R}$ is bounded above, then $t \notin E'$, $\nu(t - E) = \nu(t - E')$, and $\sup\nu(t - E) = \sup\nu(t - E')$.
4. Let $g = \sum_{j \le n}a_jX^j \in E'[X]$, and let $\kappa$ and $\beta$ be real numbers. There is $g' = \sum_{j \le n}a'_jX^j \in E[X]$ such that $\nu(g(c) - g'(c)) > \beta$ for each $c \in \Omega$ with $\nu(c) \ge \kappa$.

By Theorem 10.9.5, all four parts apply to $E' = E^h_\Omega$ when $\Omega$ is henselian.

Status: elementary.

This statement is not yet in Lean.

*Proof.* (1) Let $x \in E'^\times$. Take $c \in E$ with $\nu(x - c) > \nu(x)$. Then $\nu(c) = \nu(x)$. If $\nu(x) = 0$, take $c \in E$ with $\nu(x - c) > 0$. Then $c$ has the residue of $x$. So the value groups and the residue fields are equal.

(2) The inclusion $\nu(t - E) \subseteq \nu(t - E')$ holds because $E \subseteq E'$. Let $b \in E'$. Since $t \ne b$, the value $\nu(t - b)$ is a real number. Take $c \in E$ with $\nu(b - c) > \nu(t - b)$. Then $\nu(t - c) = \nu((t - b) + (b - c)) = \nu(t - b)$.

(3) If $t \in E'$, then for each real $\gamma$ there is $c \in E$ with $\nu(t - c) > \gamma$, so $\nu(t - E) \cap \mathbb{R}$ is not bounded above. So $t \notin E'$, and part 2 applies.

(4) If $\kappa \ge 0$ put $\kappa_- = 0$, and otherwise put $\kappa_- = -\kappa$. Take $a'_j \in E$ with $\nu(a_j - a'_j) > \beta + j\kappa_-$. For $\nu(c) \ge \kappa$ we have $j\nu(c) \ge -j\kappa_-$, so each term of $g(c) - g'(c) = \sum_j(a_j - a'_j)c^j$ has a value larger than $\beta$. $\square$

**Corollary 10.9.7 (a pCs over $E$ and over $E^h$).** Let $(\Omega, \nu)$ be a henselian valued field of rank one, let $E \subseteq \Omega$ be a subfield on which $\nu$ is not trivial, and let $E^h = E^h_\Omega$. Let $(c_\rho)$ be a pCs in $E$.

1. The numbers $\gamma_\rho$ of $(c_\rho)$ are the same in $E$ and in $E^h$, and an element of $\Omega$ is a limit of $(c_\rho)$ over $E$ if and only if it is a limit over $E^h$. If $(\gamma_\rho)$ is bounded above, then $(c_\rho)$ has a limit in $E$ if and only if it has a limit in $E^h$.
2. Let $t \in \Omega$ be a limit of $(c_\rho)$. Then $(c_\rho)$ is of transcendental type over $E$ if and only if it is of transcendental type over $E^h$, that is, for all $f \in E^h[X]$. It is of algebraic type over $E$ if and only if it is of algebraic type over $E^h$. In the transcendental case $t$ is transcendental over $E^h$, $\nu(t - E) = \nu(t - E^h)$, and no element of $E^h$ is a limit of $(c_\rho)$.
3. Let $t \in \Omega \setminus E^h$. The approximation type of $t$ over $E$ is transcendental, or algebraic, if and only if the approximation type of $t$ over $E^h$ is transcendental, or algebraic, respectively.

This is Lemma 10.3.11 with its density input made explicit.

Status: part 1 is elementary. Parts 2 and 3 are Lemma 10.3.11, parts 2 and 3, a result of this project (Lemma 3.58.5), with the density now proved in Theorem 10.9.5.

Lean: the first claim of part 2, for a pCs indexed by $\mathbb{N}$, is `Singularity.T9Henselization.isTranscendentalType_henselization_iff` (PR #730). The Lean field $\Omega$ is the algebraic closure $\bar\Omega$ of Definition 10.9.1, and the field of rank one in the Lean statement is $\Omega$. Then `Singularity.henselizationOver` is $E^h_\Omega$. The density input is `Singularity.henselizationOver_le_valuationClosure`. For a pCs indexed by any totally ordered set with no largest element, the first claim of part 2 is `Singularity.T9Family.isTranscendentalTypeFamily_henselization_iff` (PR #770, Section 10.8, Proposition 10.8.24). The other claims of part 2, and parts 1 and 3, are not in Lean.

*Proof.* (1) The numbers $\gamma_\rho = \nu(c_\sigma - c_\rho)$ and the condition $\nu(t - c_\rho) = \gamma_\rho$ for a limit $t$ (Definition 10.3.3) do not refer to the base field. Let $(\gamma_\rho)$ be bounded above by a real number $\beta$, and let $b \in E^h$ be a limit. By Theorem 10.9.5 take $c \in E$ with $\nu(b - c) > \beta$. For each $\rho$ we have $\gamma_\rho \le \beta < \nu(b - c)$, so $\nu(c - c_\rho) = \nu((b - c_\rho) - (b - c)) = \nu(b - c_\rho) = \gamma_\rho$. So $c \in E$ is a limit. The converse holds because $E \subseteq E^h$.

(2) Let $L^h$ be a henselization of $L = \Omega$. It is henselian and contains $\Omega$, so by Proposition 10.9.2, part 4, the henselization of $E$ inside $L^h$ is $E^h_\Omega = E^h$. So Lemma 10.3.11 applies with $L = \Omega$. Its proof uses the density of $E$ in $E^h$, which is Theorem 10.9.5, and Lemma 10.3.11, part 3, gives the first claim. The claim on the algebraic type is its negation, by Definition 10.3.5. In the transcendental case, Lemma 10.3.7, part 3, over the base $E^h$ shows that $t$ is transcendental over $E^h$. So $t \notin E^h$, and Corollary 10.9.6, part 2, gives $\nu(t - E) = \nu(t - E^h)$. Lemma 10.3.8, part 1, over the base $E^h$ shows that no element of $E^h$ is a limit.

(3) The statement for the transcendental type is Lemma 10.3.11, part 2, with $L = \Omega$ as in part 2. By Corollary 10.9.6, part 2, $\nu(t - E) = \nu(t - E^h)$. So the condition "no largest element" of Definition 10.3.6 is the same over $E$ and over $E^h$. The approximation type is algebraic exactly when this condition holds and the type is not transcendental. So the statement for the algebraic type follows. $\square$

Part 3 needs $t \notin E^h$. If $t \in E^h \setminus E$, then $\nu(t - E)$ has no largest element by Theorem 10.9.5, while $\nu(t - E^h)$ contains $\infty$. Part 1 needs the bound on $(\gamma_\rho)$: Exercise 6 gives a pCs in $E$ with a limit in $E^h$ and no limit in $E$.

The corollary does not depend on the choice of $\Omega$. Let $\Omega_1$ and $\Omega_2$ be two henselian fields of rank one that contain $(E, \nu)$, and let $\psi \colon E^h_{\Omega_1} \to E^h_{\Omega_2}$ be the valued $E$-isomorphism of Proposition 10.9.2, part 2. It preserves the values (part 3). For $f \in E^h_{\Omega_1}[X]$ let $f^\psi$ be the polynomial with the coefficients mapped by $\psi$. For $c \in E$ we have $f^\psi(c) = \psi(f(c))$, so $\nu(f^\psi(c)) = \nu(f(c))$. So a pCs in $E$ is of transcendental type over $E^h_{\Omega_1}$ if and only if it is of transcendental type over $E^h_{\Omega_2}$. In Theorem 10.1.1 we take $\Omega = F^h$. In Section 10.7 we take $\Omega = H$.

### Examples

**Example 10.9.8 (the henselization of $k(u)$).** Let $k$ be a field, let $E = k(u)$ with the $u$-adic valuation, $\nu(u) = 1$, and let $k((u))$ be the field of formal Laurent series. Then:

1. $k((u))$ is complete, and $E$ is dense in it, so $k((u))$ is a field $\hat E$ as in Proposition 10.9.4.
2. $E^h_{k((u))}$ is the set of elements of $k((u))$ that are separable algebraic over $k(u)$.
3. Let $\operatorname{char}k = p > 0$ and $y = -\sum_{i \ge 0}u^{p^i} \in k[[u]]$. Then $y^p - y = u$, $y \in E^h \setminus E$, and the truncations $y_n = -\sum_{i \le n}u^{p^i} \in E$ have $\nu(y - y_n) = p^{n+1}$.

*Proof.* (1) A Cauchy sequence of Laurent series has, for each $N$, the same coefficients in degrees below $N$ from some index on, and its limit is the series of these coefficients. The value $\nu$ of a series is the least degree with a nonzero coefficient. The truncations of a series are elements of $k[u, u^{-1}] \subseteq E$, so $E$ is dense.

(2) This is Theorem 10.9.5, part 2. Here the embedding $\iota$ is the inclusion: $E^h_{k((u))} \subseteq k((u))$ by Proposition 10.9.2, part 1, and by part 2 of that proposition the inclusion is the only valued $E$-embedding.

(3) We have $y^p = -\sum_{i \ge 1}u^{p^i}$, so $y^p - y = u$. The polynomial $X^p - X - u$ has the derivative $-1$, so it is separable, and $y \in E^h$ by part 2. Let $\nu_\infty$ be the valuation of $k(u)$ at infinity, with $\nu_\infty(u) = -1$. If $y$ were in $E$, then $\nu_\infty(y^p - y) = -1$. If $\nu_\infty(y) \ge 0$, then $\nu_\infty(y^p - y) \ge 0$. If $\nu_\infty(y) < 0$, then $\nu_\infty(y^p - y) = p\nu_\infty(y)$, which is divisible by $p$. Both cases are impossible, so $y \notin E$. The last claim holds because $y - y_n = -\sum_{i > n}u^{p^i}$. $\square$

Part 3 shows that the lemma of Hensel fails in $E$: $f = X^p - X - u$ and $a_0 = 0$ satisfy $\nu(f(0)) = 1 > 0$ and $\nu(f'(0)) = 0$, but $f$ has no root in $E$. In characteristic $p$ the root $y$ of the Artin-Schreier polynomial lies in $E^h$, as Theorem 10.9.5 predicts, and $E$ approximates it at each value, but not at the value $\infty$.

**Example 10.9.9 (rank two: no density).** Let $k$ be a field of characteristic different from $2$, let $K = k(x, y)$, and let $v$ be the monomial valuation with $v(x) = (0, 1)$ and $v(y) = (1, 0)$ in $\mathbb{Z}^2$ with the lexicographic order: $v(\sum a_{ij}x^iy^j)$ is the least $(j, i)$ with $a_{ij} \ne 0$. Let $K^h$ be a henselization of $(K, v)$, defined by an extension $w$ of $v$ to a separable closure $K^s$ of $K$. Let $s \in K^s$ be the square root of $1 + x$ with residue $1$. Then $s \in K^h$, and $v(s - c) < (1, 0)$ for each $c \in K$. So $K$ is not dense in $K^h$.

*Proof.* The two roots $\pm s$ of $X^2 - (1 + x)$ have the residues $\pm 1$, and $1 \ne -1$ in $k$. So exactly one root has the residue $1$. Let $N = K(s)$, a Galois extension of degree $2$, with the nontrivial automorphism $\sigma \colon s \mapsto -s$. The element $s - 1$ lies in the maximal ideal of $w|_N$, but $\sigma(s - 1) = -(s + 1)$ has the residue $-2 \ne 0$. So $\sigma$ does not preserve the valuation ring of $w|_N$. The decomposition group of $w|_N$ is trivial, and its decomposition field is $N$. By Volume 3, Theorem 3.4.11, part 1, $N \cap K^h = N$, so $s \in K^h$.

Let $v_1$ be the composite of $w$ with the projection $(a, b) \mapsto a$ of $\mathbb{Q}^2$ onto $\mathbb{Q}$. The projection is an order preserving homomorphism, so $v_1$ is a valuation of $K^s$. On $K$ it is the order of vanishing along $y = 0$, and its residue field on $K$ is $k(x)$: an element $P/Q$ with $P, Q \in k[x, y]$ and $v_1(P/Q) = 0$ has the residue $P(x, 0)/Q(x, 0)$ after we divide $P$ and $Q$ by the same power of $y$. Now let $c \in K$ with $v(s - c) \ge (1, 0)$. Then $v_1(s - c) \ge 1 > 0$. Since $v_1(s) = 0$, also $v_1(c) = 0$, and $c$ has the same $v_1$-residue $\bar c \in k(x)$ as $s$. Then $\bar c^2$ is the residue of $s^2 = 1 + x$, so $\bar c^2 = 1 + x$ in $k(x)$. This is impossible, because $1 + x$ is a polynomial of degree $1$ and so is not a square in $k(x)$. $\square$

In Example 10.9.9 let $c_n \in k[x]$ be the truncation in degree $n$ of the binomial series $1 + x/2 - x^2/8 + \dots$ of $\sqrt{1 + x}$. Then $c_n^2 \equiv 1 + x$ modulo $x^{n+1}$, and $v(s + c_n) = (0, 0)$. So $v(s - c_n) = v(1 + x - c_n^2) \ge (0, n + 1)$. The values $v(s - c)$ with $c \in K$ are unbounded in $\{0\} \times \mathbb{Z}$, but they stay below $(1, 0)$. So Corollary 10.9.6 and the proof of Lemma 10.3.11, part 1, do not work in rank two.

### Exercises

1. Show that a valued field $(F, \nu)$ is henselian if and only if it is equal to its henselization in the sense of Volume 3, Definition 3.4.9. Hint: the argument of the proof of Proposition 10.9.2, part 5, which does not use the rank, and Volume 3, Theorem 3.4.11, part 3.
2. Let $E \subseteq E_1 \subseteq \Omega$, with $\Omega$ henselian of rank one. Show that $E^h_\Omega \subseteq (E_1)^h_\Omega$. Hint: apply Proposition 10.9.2, parts 1 and 4, with $\Omega$ replaced by the henselian field $(E_1)^h_\Omega$.
3. Let $\operatorname{char}k \ne 2$ and $f = X^2 - (1 + u)$ over $k((u))$. Compute the first three Newton iterates $a_1, a_2, a_3$ of Lemma 10.9.3 from $a_0 = 1$, and check that $\nu(f(a_n)) \ge 2^n$. Compare $a_3$ with the binomial series of $\sqrt{1 + u}$. Hint: $a_1 = 1 + u/2$ and $f(a_1) = u^2/4$.
4. Let $k$ be countable. Show that $k(u)^h$ is countable and that $k((u))$ is not. Deduce that $k((u))$ contains elements that are transcendental over $k(u)$, and that $k(u)^h \ne k((u))$. Hint: a countable field has countably many polynomials over it, and $k((u))$ contains the series with coefficients in $\{0, 1\}$.
5. Let $E \subseteq E' \subseteq E''$ be valued fields of rank one with $E$ dense in $E'$ and $E'$ dense in $E''$. Show that $E$ is dense in $E''$. Deduce that if $E \subseteq E_1 \subseteq \Omega$, with $\Omega$ henselian of rank one and $E$ dense in $E_1$, then $E$ is dense in $(E_1)^h_\Omega$. Hint: the ultrametric inequality, and Theorem 10.9.5 for $E_1$.
6. In Example 10.9.8, part 3, show that the truncations $(y_n)$ form a pCs in $E$ with $\gamma_n = p^{n+1}$, that $y \in E^h$ is a limit, and that no element of $E$ is a limit. Explain why this does not contradict Corollary 10.9.7, part 1.
7. (The strong form of Hensel's lemma.) Let $F$ be complete of rank one, $f \in \mathcal{O}_F[X]$ and $a_0 \in \mathcal{O}_F$ with $\nu(f(a_0)) > 2\nu(f'(a_0))$. Show that $f$ has a root $a$ with $\nu(a - a_0) > \nu(f'(a_0))$. Hint: run the iteration of Lemma 10.9.3, and show by induction that $\nu(f'(a_n)) = \nu(f'(a_0))$ and that $\nu(f(a_n)) - 2\nu(f'(a_n))$ at least doubles at each step.
8. Let $\operatorname{char}k \ne 2$. Show that $\mathcal{O}_E$ for $E = k(u)$ with the $u$-adic valuation does not satisfy Hensel's lemma. Hint: $X^2 - (1 + u)$ has the simple residue root $1$, and $1 + u$ is not a square in $k(u)$.

### What this section does not prove

- It does not prove Hölder's theorem, which puts the values of a field of rank one into $\mathbb{R}$. It quotes it from [Kuh-book].
- It does not prove the facts (G1) to (G3) of Galois theory. It quotes them from [Lan02].
- It does not prove that the valuation ring of a henselian field satisfies Hensel's lemma, the converse of Volume 3, Theorem 3.4.12. The section does not need it.
- It does not prove that each pCs has a limit in some valued field extension. So Corollary 10.9.7, part 2, assumes a limit $t \in \Omega$. In the chapter the limit $t$ is always given.
- It does not prove that the field $H$ of Hahn series in Section 10.7 is henselian. Section 10.7 quotes this from [Kuh-book].
- It does not prove that the completion is unique up to a valued isomorphism. The proofs use only one completion, the one of Proposition 10.9.4.

### Status

- Definition 10.9.1 is a standard definition, in the form of Volume 3, Definition 3.4.9.
- Proposition 10.9.2, Lemma 10.9.3, Proposition 10.9.4 and Theorem 10.9.5 are standard ([Kuh-book]; Engler and Prestel, Valued Fields). We prove them in full from Volume 3, Section 3.4, Volume 5, Lemma 4.10.1, and the facts (G1) to (G3) of [Lan02].
- Corollary 10.9.6 is elementary. Corollary 10.9.7 restates Lemma 10.3.11, a result of this project (Lemma 3.58.5), and adds part 1.
- Examples 10.9.8 and 10.9.9 are standard examples, with complete proofs.
- The first claim of Corollary 10.9.7, part 2, is proved in Lean for a pCs indexed by $\mathbb{N}$ (PR #730), and for a pCs indexed by any totally ordered set with no largest element (PR #770). The other statements of this section are not in Lean. Volume 3, Section 3.4 lists the Lean names for the henselization as a decomposition field, for the immediacy, for Hensel's lemma in the henselization, and for the minimality `Singularity.henselizationOver_le`.

### Notes and references

The henselization goes back to Hensel's lemma for the $p$-adic numbers and to the decomposition theory of Hilbert. Nagata introduced the henselization of a local ring. For valued fields, the construction as a decomposition field and the universal property are in [Kuh-book] and in the book of Engler and Prestel. That a valued field of rank one is dense in its henselization is classical, and it fails in higher rank (Example 10.9.9). It is the reason why, in rank one, the distance of Section 3.23 can be computed over $E$ in place of $E^h$.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hölder's theorem, the henselian property of complete fields of rank one and of the fields of Hahn series. The universal property of the henselization and the density in rank one are also there. This section proves them.
- [Lan02] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics 211, Springer, 2002. Used: Chapter V, Theorem 2.8 (extension of embeddings into an algebraically closed field), Chapter VI, Theorem 1.12 (natural irrationalities), and Chapter VI, Section 1 (Galois extensions and intermediate fields).
- A. J. Engler and A. Prestel, Valued Fields, Springer Monographs in Mathematics, Springer, 2005. Used for comparison, for completions, henselian fields and the henselization.
- Volume 3, Section 3.4. Used: Definition 3.4.9, Theorems 3.4.4, 3.4.11 and 3.4.12.
- Volume 5, Lemma 4.10.1 (the lemma of Krasner). Used: in Theorem 10.9.5, part 2.
