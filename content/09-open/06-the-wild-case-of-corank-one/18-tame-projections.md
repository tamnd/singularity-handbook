---
title: Tame projections
nodes: []
sources: [Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Tame projections

Theorem 6.17.9 is a case of a transfer principle. Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, and let $\mathbb{F}' \subseteq \mathbb{F}$ be a subfield that is a rational complete field of rational rank $m$ for the restriction of $\nu$. Assume that $[\mathbb{F} : \mathbb{F}']$ is finite and prime to $p$. Then each good element of $\mathbb{F}'$ is a good element of $\mathbb{F}$, that is $\mathcal{S}(\mathbb{F}') \subseteq \mathcal{S}(\mathbb{F})$ (Theorem 6.18.1). In particular each member of a rational coordinate system of $\mathbb{F}'$ lies in $\mathcal{S}(\mathbb{F})$. We call such a rational coordinate system of a subfield a tame projection of $\mathbb{F}$ (Definition 6.18.3). In Theorem 6.17.9 the subfield is the closure of $K(s)$ (Remark 6.18.6).

The section gives three ways to find a tame projection that has a given element $s$ as a member. The first is a count with the Newton polygon for a polynomial in one coordinate $T$ with coefficients in the closure $K$ of $k(X)$ (Corollary 6.18.8). The second is the order in $T$ of a power series in a positive rational coordinate system (Theorem 6.18.16). The third is a change to other coordinates of the same power series ring (Corollaries 6.18.19 and 6.18.21). The section also states the problem (TAME) and proves (SUP) $\Rightarrow$ (TAME) $\Rightarrow$ (UP) (Proposition 6.18.14).

The section treats tame cases only. In each of its results the degree of a projection is prime to $p$. The section does not show any element that it decides and that the earlier sections do not decide. For each example of the section, either an earlier statement of the chapter gives the same result, or we do not know whether the earlier sections decide it. The wild case is the case in which each projection that we find has a degree divisible by $p$. This case is open (Remark 6.18.26 and Problem 6.18.27). The section does not solve Problem 6.11.13, and it does not prove (UP) for any $m \ge 3$. (TAME) is open, and we do not know whether it is easier than (SUP).

The only input from the results of the project is Theorem 3.47.2, part 2, through Propositions 6.17.6 and 6.17.8, in part 4 of Theorem 6.18.1. Each statement below that gives "$s \in \mathcal{S}$" through a tame projection has this input, unless the degree of the projection is $1$. Corollary 6.18.25 has in addition the dependence of Proposition 6.12.13.

### The setting and standard facts

In this section $k$ is algebraically closed of characteristic $p > 0$, and $m \ge 1$. We use the notation of Sections 6.11, 6.12 and 6.17: rational complete fields, rational coordinate systems and the analytic regime (Definition 6.11.7), the set $\mathcal{S}$ (Section 6.11, before Proposition 6.11.11), positive rational coordinate systems, the embedding $\varepsilon$, the ring $k[[T, X]]$ and the numbers $q_i$ (Section 6.12), the open class (Section 6.12, before Corollary 6.12.2), $\operatorname{dist}$, and $d(s) = \operatorname{dist}(s, \mathbb{F}^p)$ (Section 6.17). For a rational complete field $L$ of rational rank $m$ of the analytic regime we write $\mathcal{S}(L)$ for the set $\mathcal{S}$ of Section 6.11 formed for $L$. Its definition does not use a rational coordinate system. We write $\mathcal{S} = \mathcal{S}(\mathbb{F})$. For a valued field $L$ we write $\Gamma_L$ for its value group, and $\Gamma = \Gamma_{\mathbb{F}}$. The closure of a subfield of a complete field is a closed subfield, because the field operations are continuous.

We use these facts of the chapter and of Section 6.17.

- (F1), (F4) and (F5) of Section 6.1. A finite extension of a complete field of rank one is complete, and the valuation has exactly one extension to it. So a subfield of a complete field that is finite over a complete subfield is closed. If $L | K$ is a finite extension of valued fields, then $[L : K] \ge e(L | K)f(L | K)$. A complete field of rank one is henselian.
- The lemma of Ostrowski, Volume 3, Theorem 3.1.4: if $(K, v)$ is henselian, $L | K$ is finite of degree $n$, and the residue field of $K$ has the characteristic $p > 0$, then $n = p^\nu ef$ with $e$ the ramification index, $f$ the degree of the extension of the residue fields and an integer $\nu \ge 0$. We use it only with $f = 1$.
- Lemma 6.2.1: if $L | C$ is a finite extension of fields of characteristic $p$, then $[L : L^p] = [C : C^p]$.
- The facts (P1) and (P2) of Section 6.11 and (P4) of Section 6.12. If $L$ is complete of characteristic $p$, then $L^p$ is complete and closed in $L$. If $u \notin L^p$, then $[L(u^{1/p}) : L] = p$, and a valuation of $L$ has exactly one extension to $L(u^{1/p})$. If $y \in L^\times$ and $p \nmid a$, then $L^p(y^a) = L^p(y)$.
- Lemma 6.17.1, part 1 (roots of $1 + \eta$ of an order prime to $p$), Lemma 6.17.2, parts 2, 3 and 5, Lemma 6.17.3, Lemma 6.17.4, Proposition 6.17.8 and Theorem 6.17.9, with their status.

Status: these are facts of the chapter, of Section 6.17 and of Volume 3, with their own status. The lemma of Ostrowski is a standard result that Volume 3 quotes from [Kuh-book].

Let $L$ be a complete field of rank one, and let $\Omega$ be an algebraic closure of $L$. By (F1) the valuation $\nu$ of $L$ has exactly one extension to each finite extension of $L$ in $\Omega$. These extensions agree on the intersections, so $\nu$ has exactly one extension to $\Omega$, again with real values. We call it $\nu$. If $\sigma$ is an automorphism of $\Omega$ over $L$, then $\nu \circ \sigma$ is also an extension of $\nu$ to $\Omega$, so $\nu \circ \sigma = \nu$.

We use one fact from commutative algebra, in the form of a statement on finite modules. It is the form of the preparation theorem of Weierstrass that the proof below uses.

- (N) Let $B$ be a ring, let $I$ be an ideal of $B$ such that $B$ is complete for the $I$-adic topology, and let $M$ be a $B$-module that is separated for the $I$-adic topology. If the classes of $\omega_1, \dots, \omega_n \in M$ generate $M/IM$ over $B/I$, then $\omega_1, \dots, \omega_n$ generate $M$ over $B$.

Status: a standard fact, quoted from [Mat, Theorem 8.4]. Section 6.12 quotes the same theorem in the proof of Proposition 6.12.4. This text does not prove it. The theorem number was not compared with the book.

### The transfer theorem

**Theorem 6.18.1 (transfer along a degree prime to $p$).** Let $\mathbb{F}$ be a rational complete field of rational rank $m$. Let $\mathbb{F}' \subseteq \mathbb{F}$ be a subfield such that $\mathbb{F}'$ with the restriction of $\nu$ is a rational complete field of rational rank $m$. Assume that $d = [\mathbb{F} : \mathbb{F}']$ is finite and that $p \nmid d$.

1. The extension $\mathbb{F} | \mathbb{F}'$ is separable, and $\mathbb{F}' \cap \mathbb{F}^p = \mathbb{F}'^p$.
2. $d = (\Gamma_{\mathbb{F}} : \Gamma_{\mathbb{F}'})$.
3. $\mathbb{F}$ is of the analytic regime if and only if $\mathbb{F}'$ is of the analytic regime.
4. Assume that $\mathbb{F}$ is of the analytic regime. Let $s \in \mathcal{S}(\mathbb{F}')$, let $\theta = s^{1/p}$ in an algebraic closure of $\mathbb{F}$, and put $M_1 = \mathbb{F}'(\theta)$ and $M = \mathbb{F}(\theta)$. Then $s \notin \mathbb{F}^p$, $[M : M_1] = (\Gamma_M : \Gamma_{M_1}) = d$, and $M$ is a rational complete field of rational rank $m$. So $s \in \mathcal{S}(\mathbb{F})$, and $\mathcal{S}(\mathbb{F}') \subseteq \mathcal{S}(\mathbb{F})$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. Parts 1 to 3 use only (F1), (F5), (P2), Lemma 6.2.1 and the lemma of Ostrowski (Volume 3, Theorem 3.1.4). Part 4 depends on Proposition 6.17.8, and so on Proposition 6.17.6 and on Theorem 3.47.2, part 2, which is a result of this project with cited input and is not in a journal. When the value group of $M_1$ is not finitely generated, this input is Theorem 3.47.2 in case (a), and this case has no literature support known to the project. Part 4 needs no input from Theorem 3.47.2 if $d = 1$, or if each class in the proof of Proposition 6.17.8 for $M | M_1$ is a monomial class as in Remark 6.17.7.

This statement is not in Lean.

*Proof.* (1) Let $\mathbb{F}_s$ be the separable closure of $\mathbb{F}'$ in $\mathbb{F}$. The extension $\mathbb{F} | \mathbb{F}_s$ is finite and purely inseparable, so its degree is a power of $p$. This degree divides $d$, and $p \nmid d$, so $\mathbb{F} = \mathbb{F}_s$. So $\mathbb{F} | \mathbb{F}'$ is separable. Clearly $\mathbb{F}'^p \subseteq \mathbb{F}' \cap \mathbb{F}^p$. Let $a \in \mathbb{F}$ with $a^p \in \mathbb{F}'$. The minimal polynomial of $a$ over $\mathbb{F}'$ divides $Z^p - a^p = (Z - a)^p$, and it is separable, because $a$ is separable over $\mathbb{F}'$. So it is $Z - a$, and $a \in \mathbb{F}'$. So $\mathbb{F}' \cap \mathbb{F}^p = \mathbb{F}'^p$.

(2) The field $\mathbb{F}'$ is complete of rank one, so it is henselian by (F5). The residue fields of $\mathbb{F}'$ and $\mathbb{F}$ are both $k$, so $f(\mathbb{F} | \mathbb{F}') = 1$. By (F1) the valuation of $\mathbb{F}$ is the only extension of the valuation of $\mathbb{F}'$. The lemma of Ostrowski gives $d = p^je$ with $e = (\Gamma_{\mathbb{F}} : \Gamma_{\mathbb{F}'})$ and an integer $j \ge 0$. Since $p \nmid d$, we get $j = 0$ and $d = e$.

(3) By Lemma 6.2.1 for the finite extension $\mathbb{F} | \mathbb{F}'$, we have $[\mathbb{F} : \mathbb{F}^p] = [\mathbb{F}' : \mathbb{F}'^p]$. Both fields have the rational rank $m$. So $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$ if and only if $[\mathbb{F}' : \mathbb{F}'^p] = p^{m+1}$.

(4) By part 3, $\mathbb{F}'$ is of the analytic regime, so $\mathcal{S}(\mathbb{F}')$ is defined. Since $s \in \mathcal{S}(\mathbb{F}')$, we have $s \notin \mathbb{F}'^p$, so $s \notin \mathbb{F}^p$ by part 1. By (P2), $[M : \mathbb{F}] = p$ and $[M_1 : \mathbb{F}'] = p$. By (F1), $M$ is complete, and $\nu$ has exactly one extension to $M$. Its restriction to $M_1$ is an extension of the valuation of $\mathbb{F}'$ to $M_1 = \mathbb{F}'(s^{1/p})$, and by (P2) it is the only one. So $M_1$ with this valuation is the field $\mathbb{F}'(s^{1/p})$ of the definition of $\mathcal{S}(\mathbb{F}')$. Since $s \in \mathcal{S}(\mathbb{F}')$, the field $M_1$ is a rational complete field of rational rank $m$. We have $\mathbb{F}' \subseteq M_1 \subseteq M$ and $\mathbb{F}' \subseteq \mathbb{F} \subseteq M$. So
$$[M : M_1] \cdot p = [M : \mathbb{F}'] = [M : \mathbb{F}] \cdot d = p \cdot d,$$
and $[M : M_1] = d$. The field $M_1$ is complete of rank one, so it is henselian by (F5). The residue field of $M_1$ is $k$. The residue field of $M$ is a finite extension of $k$ by (F4), so it is $k$, because $k$ is algebraically closed. The lemma of Ostrowski for $M | M_1$ gives $d = p^je'$ with $e' = (\Gamma_M : \Gamma_{M_1})$ and $j \ge 0$. Since $p \nmid d$, we get $j = 0$. So $[M : M_1] = (\Gamma_M : \Gamma_{M_1}) = d$, and $p \nmid d$. Proposition 6.17.8 for $L = M_1$ and $L' = M$ gives that $M$ is a rational complete field of rational rank $m$. Since $\mathbb{F}$ is of the analytic regime, $s \notin \mathbb{F}^p$ and $M = \mathbb{F}(s^{1/p})$, we get $s \in \mathcal{S}(\mathbb{F})$. $\square$

**Remark 6.18.2 (on the hypothesis).** Let $\mathbb{F}$, $\mathbb{F}'$ and $d$ be as in Theorem 6.18.1.

1. The hypothesis $p \nmid d$ is necessary. Let $\mathbb{F}$ be of the analytic regime with a rational coordinate system $(T, X)$, and let $\mathbb{F}'$ be the closure of $k(T^p, X)$ in $\mathbb{F}$. Then $\mathbb{F}'$ is a rational complete field of rational rank $m$ of the analytic regime with the rational coordinate system $(T^p, X)$, $[\mathbb{F} : \mathbb{F}'] = p$, and $s = T^p$ lies in $\mathcal{S}(\mathbb{F}')$ and in $\mathbb{F}^p$. So $s \notin \mathcal{S}(\mathbb{F})$.
2. If $p \mid d$, $s \notin \mathbb{F}'^p$ and $s \notin \mathbb{F}^p$, then the degree count of the proof of part 4 still gives $[M : M_1] = d$. It gives nothing more.
3. The converse direction is not proved. If $s \in \mathbb{F}'$ and $s \in \mathcal{S}(\mathbb{F})$, we do not know whether $s \in \mathcal{S}(\mathbb{F}')$. This would follow if each subfield of the form $M_1$ of a rational complete field $M$, with $[M : M_1]$ finite and prime to $p$, were rational. We do not know this.
4. In the setting of part 4, $(\Gamma_M : \Gamma_{\mathbb{F}}) = (\Gamma_{M_1} : \Gamma_{\mathbb{F}'})$. So $M | \mathbb{F}$ is immediate if and only if $M_1 | \mathbb{F}'$ is immediate. Also the map $\Gamma_{\mathbb{F}'}/p\Gamma_{\mathbb{F}'} \to \Gamma/p\Gamma$ is an isomorphism, so $\mathbb{F}$ is in the open class if and only if $\mathbb{F}'$ is in the open class.
5. Pairs with $d > 1$ exist. Let $\mathbb{F}'$ be a rational complete field of rational rank $m$ of the analytic regime with a rational coordinate system $(T, X)$, let $\ell \ne p$ be a prime, and assume that $\nu(X_1) \notin \ell\Gamma_{\mathbb{F}'}$. Then $\mathbb{F} = \mathbb{F}'(X_1^{1/\ell})$ is a rational complete field of rational rank $m$ of the analytic regime, and $d = \ell$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Proposition 6.11.11, part 4, Lemma 6.17.2, part 2, Lemma 6.17.4, (P1), (P2), (F1), (F4) and Lemma 6.2.1. The proof of part 5 is new in this text and had no check by a second person. Part 5 does not use Theorem 3.47.2.

This statement is not in Lean.

*Proof.* (1) The elements $T^p, X_1, \dots, X_m$ are algebraically independent over $k$, because $T$ is transcendental over $k(X)$. The field $\mathbb{F}'$ is a closed subfield of $\mathbb{F}$, so it is complete of rank one, with the valuation trivial on $k$. Its residue field lies between $k$ and $k$. Its value group lies in $\Gamma$ and contains the values $\nu(X_i)$, so it has the rational rank $m$. The field $k(T^p, X)$ is dense in $\mathbb{F}'$. So $\mathbb{F}'$ is a rational complete field of rational rank $m$ with the rational coordinate system $(T^p, X)$. The field $\mathbb{F}'(T)$ is finite over $\mathbb{F}'$, so it is closed in $\mathbb{F}$ by (F1). It contains $k(T, X)$, so $\mathbb{F}'(T) = \mathbb{F}$. The field $\mathbb{F}^p(X)$ is finite over the complete field $\mathbb{F}^p$ (P1), so it is closed. It contains $k(T^p, X)$, because $k = k^p$. So $\mathbb{F}' \subseteq \mathbb{F}^p(X)$. By Lemma 6.17.2, part 2, $\partial_T = 0$ on $\mathbb{F}^p(X)$, and $\partial_T(T) = 1$. So $T \notin \mathbb{F}^p(X)$, and $T \notin \mathbb{F}'$. If $T^p = a^p$ with $a \in \mathbb{F}'$, then $T = a \in \mathbb{F}'$, which is false. So $T^p \notin \mathbb{F}'^p$, and (P2) gives $[\mathbb{F} : \mathbb{F}'] = [\mathbb{F}'(T) : \mathbb{F}'] = p$. By Lemma 6.2.1, $[\mathbb{F}' : \mathbb{F}'^p] = [\mathbb{F} : \mathbb{F}^p] = p^{m+1}$, so $\mathbb{F}'$ is of the analytic regime. By Proposition 6.11.11, part 4, for $\mathbb{F}'$ and the system $(T^p, X)$, we get $T^p \in \mathcal{S}(\mathbb{F}')$. But $T^p \in \mathbb{F}^p$, and $\mathcal{S}(\mathbb{F}) \subseteq \mathbb{F} \setminus \mathbb{F}^p$.

(2) The proof of part 4 uses $p \nmid d$ only in part 1 (for $s \notin \mathbb{F}^p$) and in the last step. The count $[M : M_1] \cdot p = p \cdot d$ uses only $s \notin \mathbb{F}'^p$ and $s \notin \mathbb{F}^p$, through (P2).

(3) There is nothing to prove.

(4) By (F4), $(\Gamma_M : \Gamma_{\mathbb{F}}) \le [M : \mathbb{F}] = p$, so all the indices below are finite. We compute $(\Gamma_M : \Gamma_{\mathbb{F}'})$ in two ways:
$$(\Gamma_M : \Gamma_{\mathbb{F}}) \cdot d = (\Gamma_M : \Gamma_{\mathbb{F}'}) = d \cdot (\Gamma_{M_1} : \Gamma_{\mathbb{F}'}),$$
by Theorem 6.18.1, parts 2 and 4. So $(\Gamma_M : \Gamma_{\mathbb{F}}) = (\Gamma_{M_1} : \Gamma_{\mathbb{F}'})$. The residue fields are all $k$. So $M | \mathbb{F}$ is immediate if and only if $(\Gamma_M : \Gamma_{\mathbb{F}}) = 1$, if and only if $(\Gamma_{M_1} : \Gamma_{\mathbb{F}'}) = 1$, if and only if $M_1 | \mathbb{F}'$ is immediate. For the second claim, write $\Gamma' = \Gamma_{\mathbb{F}'}$. By part 2 of the theorem, $d\Gamma \subseteq \Gamma'$. Choose integers $a, b$ with $ad + bp = 1$. Let $\gamma \in \Gamma$. Then $\gamma = a(d\gamma) + p(b\gamma)$ with $d\gamma \in \Gamma'$, so the map is onto. Let $\gamma' \in \Gamma'$ with $\gamma' = p\gamma$ for some $\gamma \in \Gamma$. Then $\gamma' = a\,d\gamma' + b\,p\gamma' = p(a\,d\gamma + b\gamma')$, and $a\,d\gamma + b\gamma' \in \Gamma'$. So $\gamma' \in p\Gamma'$, and the map is injective. So $\dim_{\mathbb{F}_p}\Gamma'/p\Gamma' = \dim_{\mathbb{F}_p}\Gamma/p\Gamma$, and both fields have the rational rank $m$.

(5) Apply Lemma 6.17.4 to $L = \mathbb{F}'$, the rational coordinate system $(T, X)$, the prime $\ell$ and $b = (1, 0, \dots, 0) \in \mathbb{Z}^m$. It gives that $\mathbb{F} = \mathbb{F}'(X_1^{1/\ell})$ is a rational complete field of rational rank $m$ with $[\mathbb{F} : \mathbb{F}'] = \ell$. By (F1) the valuation of $\mathbb{F}$ restricts to the valuation of $\mathbb{F}'$. By Lemma 6.2.1, $\mathbb{F}$ is of the analytic regime. So Theorem 6.18.1 applies with $d = \ell$. $\square$

### Tame projections

**Definition 6.18.3 (projection).** Let $\mathbb{F}$ be a rational complete field of rational rank $m$. A *projection* of $\mathbb{F}$ is a family $\pi = (S, X'_1, \dots, X'_m)$ of elements of $\mathbb{F}$ that are algebraically independent over $k$, such that $\nu(X'_1), \dots, \nu(X'_m)$ are linearly independent over $\mathbb{Q}$ and $\mathbb{F}$ is finite over the closure $\mathbb{F}_\pi$ of $k(S, X')$ in $\mathbb{F}$. The elements $S, X'_1, \dots, X'_m$ are the *members* of $\pi$. The *degree* of $\pi$ is $[\mathbb{F} : \mathbb{F}_\pi]$. The projection is *tame* if its degree is prime to $p$.

This statement is not in Lean.

A rational coordinate system of $\mathbb{F}$ is a projection of degree $1$, because then $\mathbb{F}_\pi = \mathbb{F}$.

**Lemma 6.18.4 (the field of a projection).** Let $\pi$ be a projection of $\mathbb{F}$. Then $\mathbb{F}_\pi$ with the restriction of $\nu$ is a rational complete field of rational rank $m$ with the rational coordinate system $\pi$. A projection of degree $1$ is a rational coordinate system of $\mathbb{F}$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The field $\mathbb{F}_\pi$ is closed in the complete field $\mathbb{F}$, so it is complete. It contains $k$, and $\nu$ is trivial on $k$. Its value group lies in $\Gamma$ and contains the values $\nu(X'_i)$, which are not $0$. So the valuation has rank one, and the value group has the rational rank $m$. The residue field lies between $k$ and the residue field $k$ of $\mathbb{F}$. The members of $\pi$ are algebraically independent over $k$, the values $\nu(X'_i)$ are linearly independent over $\mathbb{Q}$, and $k(\pi)$ is dense in $\mathbb{F}_\pi$ by the definition of the closure. If the degree is $1$, then $\mathbb{F}_\pi = \mathbb{F}$. $\square$

**Corollary 6.18.5 (members of a tame projection).** Let $\mathbb{F}$ be of the analytic regime, and let $\pi$ be a tame projection of $\mathbb{F}$. Then $\mathbb{F}_\pi$ is of the analytic regime, $\mathcal{S}(\mathbb{F}_\pi) \subseteq \mathcal{S}(\mathbb{F})$, and each member of $\pi$ lies in $\mathcal{S}(\mathbb{F})$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It has the status of Theorem 6.18.1, part 4, and so it depends on Theorem 3.47.2, part 2, through Proposition 6.17.8, unless the degree of $\pi$ is $1$. It also uses Proposition 6.11.11, part 4.

This statement is not in Lean.

*Proof.* By Lemma 6.18.4, $\mathbb{F}_\pi$ is a rational complete field of rational rank $m$, and $[\mathbb{F} : \mathbb{F}_\pi]$ is finite and prime to $p$. By Theorem 6.18.1, part 3, $\mathbb{F}_\pi$ is of the analytic regime, and by part 4, $\mathcal{S}(\mathbb{F}_\pi) \subseteq \mathcal{S}(\mathbb{F})$. By Proposition 6.11.11, part 4, for $\mathbb{F}_\pi$ and its rational coordinate system $\pi$, each member of $\pi$ lies in $\mathcal{S}(\mathbb{F}_\pi)$. If the degree is $1$, then $\pi$ is a rational coordinate system of $\mathbb{F}$, and Proposition 6.11.11, part 4, for $\mathbb{F}$ gives the claim with no use of Theorem 6.18.1, part 4. $\square$

**Remark 6.18.6 (Theorem 6.17.9 as a case).** Let $\mathbb{F}$, $(T, X)$, $K$, $A$, $B$, $n$, $s$, $\theta$, $M$ and $M_1$ be as in Theorem 6.17.9, with $1 \le n < p$. Then $\pi = (s, X)$ is a projection of $\mathbb{F}$ of a degree of at most $n$. Its field $\mathbb{F}_\pi$ is the closure of $K(s)$, and $M_1 = \mathbb{F}_\pi(\theta)$. So $\pi$ is tame, and Corollary 6.18.5 gives $s \in \mathcal{S}$. The proof of Theorem 6.18.1, part 4, for this $\pi$ is the proof of Theorem 6.17.9, parts 3 and 4.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Lemma 6.17.3, (F1) and Corollary 6.18.5.

This statement is not in Lean.

*Proof.* By Lemma 6.17.3, part 3, $s$ is transcendental over $K$, so $s, X_1, \dots, X_m$ are algebraically independent over $k$. The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$. Let $\mathbb{F}_\pi$ be the closure of $k(s, X)$. It is a closed field that contains $k(X)$, so it contains $K$, and it contains $K(s)$. Also $k(s, X) \subseteq K(s)$. So $\mathbb{F}_\pi$ is the closure of $K(s)$. The polynomial $H = A - sB$ lies in $\mathbb{F}_\pi[Z]$. By Lemma 6.17.3, part 2, $H \ne 0$, $\deg H \le n$ and $H(T) = 0$. So $\mathbb{F}_\pi(T)$ is finite over $\mathbb{F}_\pi$ of a degree of at most $n$. By (F1) it is closed in $\mathbb{F}$. It contains $k(T, X)$, so it is $\mathbb{F}$. So $\pi$ is a projection of a degree of at most $n < p$. The field $\mathbb{F}_\pi(\theta)$ is finite over $\mathbb{F}_\pi$, so it is closed in $M$, and it contains $K(\theta)$. So it contains $M_1$. Conversely, $M_1$ is closed, and it contains $K$ and $s = \theta^p$, so it contains $\mathbb{F}_\pi$ and $\theta$. So $M_1 = \mathbb{F}_\pi(\theta)$. $\square$

### A count with the Newton polygon

The degree of a projection is the degree of a minimal polynomial. We bound it by a count of roots of a given value. The next lemma is the standard count of the Newton polygon, in the form that we need.

**Lemma 6.18.7 (roots of value zero).** Let $L$ be a complete field of rank one, let $\Omega$ be an algebraic closure of $L$ with the extension $\nu$ of the valuation, let $\mathcal{O}$ be the valuation ring of $\Omega$, and write $\bar y$ for the residue of $y \in \mathcal{O}$. Let $G = \sum_{i=0}^ng_iZ^i \in \Omega[Z]$ with $n \ge 1$, $g_n \ne 0$ and $\min_i\nu(g_i) = 0$. Put $I = \{i : \nu(g_i) = 0\}$.

1. The number of the roots $y$ of $G$ in $\Omega$ with $\nu(y) = 0$, counted with multiplicity, is $\max I - \min I$.
2. Let $\beta \ne 0$ be an element of the residue field of $\Omega$. The number of the roots $y$ of $G$ with $\nu(y) = 0$ and $\bar y = \beta$, counted with multiplicity, is the multiplicity of $\beta$ as a root of the polynomial $\bar G = \sum_i\bar g_iZ^i$.

Status: a standard fact on Newton polygons. The proof below is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* The field $\Omega$ is algebraically closed, so $G = g_n\prod_{l=1}^n(Z - y_l)$ with $y_l \in \Omega$. Let $P_-$, $P_0$ and $P_+$ be the sets of the indices $l$ with $\nu(y_l) < 0$, $\nu(y_l) = 0$ and $\nu(y_l) > 0$. For $l \in P_-$ we have $y_l \ne 0$ and $Z - y_l = (-y_l)(1 - y_l^{-1}Z)$. Put
$$u = g_n\prod_{l \in P_-}(-y_l), \qquad Q = \prod_{l \in P_-}(1 - y_l^{-1}Z) \cdot \prod_{l \in P_0 \cup P_+}(Z - y_l).$$
Then $G = uQ$. Each factor of $Q$ has its coefficients in $\mathcal{O}$, so $Q \in \mathcal{O}[Z]$. The reduction $\mathcal{O}[Z] \to \bar{\mathcal{O}}[Z]$ is a homomorphism of rings, and $\bar y_l^{-1} = 0$ for $l \in P_-$ and $\bar y_l = 0$ for $l \in P_+$. So, with $r = |P_+|$,
$$\bar Q = Z^r\prod_{l \in P_0}(Z - \bar y_l), \qquad \bar y_l \ne 0 \text{ for } l \in P_0.$$
So $\bar Q \ne 0$, and the least value of a coefficient of $Q$ is $0$. Write $Q = \sum_iQ_iZ^i$. Then $g_i = uQ_i$, so $0 = \min_i\nu(g_i) = \nu(u) + \min_i\nu(Q_i) = \nu(u)$. So $\nu(g_i) = 0$ if and only if $\nu(Q_i) = 0$, that is, if and only if $\bar Q_i \ne 0$. The polynomial $\bar Q$ has the coefficient $\prod_{l \in P_0}(-\bar y_l) \ne 0$ at $Z^r$ and the coefficient $1$ at $Z^{r + |P_0|}$, and no other nonzero coefficient below $Z^r$ or above $Z^{r+|P_0|}$. So $\min I = r$ and $\max I = r + |P_0|$. This proves part 1. For part 2, $\bar G = \bar u\bar Q$ with $\bar u \ne 0$. For $\beta \ne 0$ the multiplicity of $\beta$ as a root of $\bar Q$ is the number of the $l \in P_0$ with $\bar y_l = \beta$. $\square$

In the rest of this subsection $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime with a rational coordinate system $(T, X)$, which need not be positive, and $K$ is the closure of $k(X)$ in $\mathbb{F}$. Let
$$s = \sum_{i=0}^na_iT^i, \qquad a_i \in K, \qquad a_i \ne 0 \text{ for at least one } i \ge 1.$$
Put $\rho = \nu(T)$, $\mu_0 = \min_{i \ge 1}(\nu(a_i) + i\rho)$, $J = \{i \ge 1 : \nu(a_i) + i\rho = \mu_0\}$, $j_{\max} = \max J$, $j_{\min} = \min J$, and $c = s - a_0 = \sum_{i \ge 1}a_iT^i$. Each term of $c$ has a value of at least $\mu_0$, so $\nu(c) \ge \mu_0$. Put
$$N = j_{\max} \text{ if } \nu(c) = \mu_0, \qquad N = j_{\max} - j_{\min} \text{ if } \nu(c) > \mu_0.$$

**Corollary 6.18.8 (a count with the Newton polygon).** In this setting the family $\pi = (s, X)$ is a projection of $\mathbb{F}$ of a degree of at most $N$. If $N < p$, then $\pi$ is tame and $s \in \mathcal{S}$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Lemma 6.17.2, part 3, (F1), Lemma 6.18.7 and Corollary 6.18.5, and through Corollary 6.18.5 it depends on Theorem 3.47.2, part 2, unless the degree is $1$. The count of the roots of the value $\rho$ in the proof below, through Lemma 6.18.7, is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* Let $P(Z) = \sum_{i=0}^na_iZ^i \in K[Z]$. Assume that $s$ is algebraic over $K$. Then $T$ is a root of the polynomial $P(Z) - s$, which has its coefficients in the algebraic extension $K(s)$ of $K$ and is not $0$, because $a_i \ne 0$ for some $i \ge 1$. So $T$ is algebraic over $K$. This contradicts Lemma 6.17.2, part 3. So $s$ is transcendental over $K$, and $s, X_1, \dots, X_m$ are algebraically independent over $k$. In particular $c \ne 0$. Let $\mathbb{F}'$ be the closure of $k(s, X)$ in $\mathbb{F}$. It is closed and contains $k(X)$, so it contains $K$, $s$ and $c = s - a_0$. Put
$$H(Z) = \sum_{i=1}^na_iZ^i - c = \sum_{i=0}^nh_iZ^i \in \mathbb{F}'[Z], \qquad h_0 = -c, \quad h_i = a_i \text{ for } i \ge 1.$$
Then $H \ne 0$, $\deg H \ge 1$ and $H(T) = 0$. So $\mathbb{F}'(T)$ is finite over the complete field $\mathbb{F}'$, and it is closed in $\mathbb{F}$ by (F1). It contains $k(T, X)$, so $\mathbb{F}'(T) = \mathbb{F}$. The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$. So $\pi$ is a projection, $\mathbb{F}_\pi = \mathbb{F}'$, and its degree is the degree of the minimal polynomial $g$ of $T$ over $\mathbb{F}'$.

Let $\Omega$ be an algebraic closure of $\mathbb{F}$, with the extension $\nu$ of the valuation (see the setting). Let $y$ be a root of $g$ in $\Omega$. There is an automorphism $\sigma$ of $\Omega$ over $\mathbb{F}'$ with $\sigma(T) = y$, and $\nu \circ \sigma = \nu$. So $\nu(y) = \nu(T) = \rho$. The polynomial $g$ is monic and divides $H$. So the roots of $g$, with multiplicity, are among the roots of $H$ with multiplicity, and they all have the value $\rho$. So $\deg g$ is at most the number $q_\rho$ of the roots of $H$ of the value $\rho$, counted with multiplicity.

We compute $q_\rho$. For each $i$ we have $\nu(h_i) + i\rho \ge \mu_0$: for $i \ge 1$ by the definition of $\mu_0$, and for $i = 0$ because $\nu(c) \ge \mu_0$. Let $I$ be the set of the $i$ with $\nu(h_i) + i\rho = \mu_0$. Then $I = J \cup \{0\}$ if $\nu(c) = \mu_0$, and $I = J$ if $\nu(c) > \mu_0$. In each case $\max I - \min I = N$. Take $i_0 \in I$ and put
$$G(Z_1) = \frac{H(TZ_1)}{h_{i_0}T^{i_0}} = \sum_{i=0}^n\frac{h_iT^i}{h_{i_0}T^{i_0}}Z_1^i.$$
The coefficient of $Z_1^i$ has the value $\nu(h_i) + i\rho - \mu_0 \ge 0$, with equality exactly for $i \in I$. So $\min_i$ of these values is $0$, and the set of the indices with the value $0$ is $I$. The roots of $G$ are the elements $z/T$ for the roots $z$ of $H$, with the same multiplicities, and $\nu(z/T) = \nu(z) - \rho$. So $q_\rho$ is the number of the roots of $G$ of the value $0$. By Lemma 6.18.7, part 1, for the complete field $\mathbb{F}$, this number is $\max I - \min I = N$. So the degree of $\pi$ is at most $N$.

If $N < p$, then the degree lies in $\{1, \dots, N\}$, so it is prime to $p$, and $\pi$ is tame. Corollary 6.18.5 gives $s \in \mathcal{S}$. $\square$

**Remark 6.18.9 (on the count).** Let the setting be as in Corollary 6.18.8.

1. If $\nu(c) > \mu_0$, then $J$ has two or more elements. In each case $N \ge 1$.
2. If $N < p$, then $T$ is a simple root of $H$.
3. (One point.) Let $J = \{j\}$ with $j < p$. Then there is $T' \in \mathbb{F}$ with $\nu(T' / T - 1) > 0$ such that $(T', X)$ is a rational coordinate system of $\mathbb{F}$ and $s = a_0 + a_jT'^j$. So $s$ has the degree $j < p$ in $T'$ over the same field $K$, and Theorem 6.17.9 applies to $s$ in the system $(T', X)$. So Corollary 6.18.8 goes beyond Theorem 6.17.9 at most when $J$ has two or more elements.
4. (Other centres.) Let $b \in K$. Then $(T - b, X)$ is a rational coordinate system of $\mathbb{F}$ with the same field $K$. So Corollary 6.18.8 applies with $T - b$ in the place of $T$, with $\rho = \nu(T - b)$ and with the coefficients $a'_i \in K$ defined by $P(b + Y) = \sum_ia'_iY^i$. If $J = \{1\}$ for one centre $b$, then $N = 1$, and $(s, X)$ is a rational coordinate system of $\mathbb{F}$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Lemma 6.17.1, part 1, Lemma 6.17.2, part 3, (F1), Lemma 6.18.4, Lemma 6.18.7 and Corollary 6.18.8. The proof of part 3 below, that $T$ lies in the closure of $k(T', X)$, is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) If $J = \{j\}$, then $c = a_jT^j + \sum_{i \ge 1, i \ne j}a_iT^i$, the first term has the value $\mu_0$, and each other term has a larger value. So $\nu(c) = \mu_0$. If $\nu(c) = \mu_0$, then $N = j_{\max} \ge 1$. If $\nu(c) > \mu_0$, then $J$ has two or more elements, and $N = j_{\max} - j_{\min} \ge 1$.

(2) Assume that $T$ is a multiple root of $H$. Then $H'(T) = \sum_{i \ge 1}ia_iT^{i-1} = 0$. By Lemma 6.17.2, part 3, $T$ is transcendental over $K$, so $ia_i = 0$ for each $i \ge 1$, that is, $a_i = 0$ for each $i \ge 1$ with $p \nmid i$. So $J \subseteq p\mathbb{Z}$. Then $N$ is divisible by $p$, and $N \ge 1$ by part 1, so $N \ge p$.

(3) By part 1, $\nu(c) = \mu_0$. Put $\eta = c/(a_jT^j) - 1 = \sum_{i \ge 1, i \ne j}(a_i/a_j)T^{i-j}$. Each term has the value $\nu(a_i) + i\rho - \nu(a_j) - j\rho > 0$, so $\nu(\eta) > 0$. Since $1 \le j < p$, we have $p \nmid j$. By Lemma 6.17.1, part 1, there is $\omega \in \mathbb{F}$ with $\omega^j = 1 + \eta$ and $\nu(\omega - 1) > 0$. Put $T' = T\omega$. Then $\nu(T'/T - 1) > 0$ and $a_jT'^j = a_jT^j(1 + \eta) = c$, so $s = a_0 + a_jT'^j$. In the proof of Corollary 6.18.8 we saw that $s$ is transcendental over $K$. Since $T'^j = (s - a_0)/a_j$, also $T'$ is transcendental over $K$. So $T', X_1, \dots, X_m$ are algebraically independent over $k$. Let $\mathbb{F}''$ be the closure of $k(T', X)$ in $\mathbb{F}$. It contains $K$ and $T'$. Put $w = T/T' = \omega^{-1}$. Then $\nu(w - 1) > 0$. Divide the equation $\sum_{i \ge 1}a_iT^i = c = a_jT'^j$ by $a_jT'^j$. With $T = T'w$ we get $\Phi(w) = 0$ for
$$\Phi(W) = \sum_{i \ge 1}b_iW^i - 1 \in \mathbb{F}''[W], \qquad b_i = \frac{a_i}{a_j}T'^{i-j}.$$
Here $b_j = 1$, and $\nu(b_i) = \nu(a_i) + i\rho - \nu(a_j) - j\rho > 0$ for $i \ne j$, because $\nu(T') = \rho$. So the least value of a coefficient of $\Phi$ is $0$, and $\bar\Phi = W^j - 1$. The element $1$ is a simple root of $W^j - 1$, because $j \ne 0$ in $k$. Let $\Omega$ be an algebraic closure of $\mathbb{F}$ with the extension $\nu$. By Lemma 6.18.7, part 2, for the complete field $\mathbb{F}''$, exactly one root of $\Phi$ in $\Omega$, counted with multiplicity, has the value $0$ and the residue $1$. A root $y$ with $\nu(y - 1) > 0$ has the value $0$ and the residue $1$. So $w$ is this root, and it is a simple root of $\Phi$. So $w$ is separable over $\mathbb{F}''$. Let $\sigma$ be an automorphism of $\Omega$ over $\mathbb{F}''$. Then $\sigma(w)$ is a root of $\Phi$, and $\nu(\sigma(w) - 1) = \nu(\sigma(w - 1)) = \nu(w - 1) > 0$. So $\sigma(w) = w$. An element that is separable over $\mathbb{F}''$ and fixed by each automorphism of $\Omega$ over $\mathbb{F}''$ lies in $\mathbb{F}''$. So $w \in \mathbb{F}''$, and $T = T'w \in \mathbb{F}''$. So $\mathbb{F}''$ contains $k(T, X)$, and $\mathbb{F}'' = \mathbb{F}$. The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$. So $(T', X)$ is a rational coordinate system of $\mathbb{F}$, and its field $K$ is the closure of $k(X)$ as before. Theorem 6.17.9 applies with $A = a_jZ^j + a_0$, $B = 1$ and $n = j$.

(4) The element $T - b$ is transcendental over $K$, because $T$ is (Lemma 6.17.2, part 3). So $T - b, X_1, \dots, X_m$ are algebraically independent over $k$, and $T - b \ne 0$. The closure of $k(T - b, X)$ is closed, so it contains $K$ and $T - b$, so it contains $T$ and $k(T, X)$, and it is $\mathbb{F}$. So $(T - b, X)$ is a rational coordinate system, and the closure of $k(X)$ is $K$ for it. We have $s = P(T) = P(b + (T - b)) = \sum_ia'_i(T - b)^i$, and $\deg_YP(b + Y) = \deg P \ge 1$, so $a'_i \ne 0$ for some $i \ge 1$. If $J = \{1\}$, then $\nu(c) = \mu_0$ by part 1, so $N = 1$, and the degree of $(s, X)$ is $1$. By Lemma 6.18.4, $(s, X)$ is a rational coordinate system of $\mathbb{F}$. $\square$

**Example 6.18.10 (one point and a large degree).** Let $p \ge 3$, let $(T, X)$ be a rational coordinate system with $\nu(T) > 0$, and let $s = T^2 + T^{p+5}$. Then $J = \{2\}$, $\nu(c) = \mu_0$ and $N = 2 < p$. So $s \in \mathcal{S}$ by Corollary 6.18.8, although $s$ has the degree $p + 5$ in $T$. This is the case of Remark 6.18.9, part 3: $s = T'^2$ with $T' = T\omega$ and $\omega^2 = 1 + T^{p+3}$. Here $s \in \mathcal{S}$ follows also from Proposition 6.11.11, parts 3 and 4, with no use of Proposition 6.17.8.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Corollary 6.18.8, Remark 6.18.9, part 3, (P4) and Proposition 6.11.11, parts 3 and 4.

This statement is not in Lean.

*Proof.* Here $a_2 = a_{p+5} = 1$, the other $a_i$ are $0$, and $\rho = \nu(T) > 0$. So $\nu(a_2) + 2\rho = 2\rho < (p + 5)\rho$, $\mu_0 = 2\rho$, $J = \{2\}$, and $\nu(c) = \nu(s) = 2\rho = \mu_0$. So $N = j_{\max} = 2$. In Remark 6.18.9, part 3, we have $j = 2$ and $\eta = T^{p+3}$, and it gives the rational coordinate system $(T', X)$ with $s = T'^2$. By Proposition 6.11.11, part 4, $T' \in \mathcal{S}$, so $T' \notin \mathbb{F}^p$. By (P4), $\mathbb{F}^p(s) = \mathbb{F}^p(T'^2) = \mathbb{F}^p(T')$, so $s \notin \mathbb{F}^p$, and Proposition 6.11.11, part 3, gives $s \in \mathcal{S}$. $\square$

**Example 6.18.11 (the limit of the evidence).** In each example with two or more elements in $J$ that we computed, an earlier statement gives $s \in \mathcal{S}$ too. Here is one. Let $p \ge 5$ and $m = 1$, and assume that $\nu(X_1) = 1$ and $\nu(T) = 1/2$. We do not discuss here which fields have these values. Let $\lambda \in k^\times$ be the residue of $T^2/X_1$, and let $s = T(T^2 - \lambda X_1)$. Then $J = \{1, 3\}$, $\nu(c) > \mu_0$ and $N = 2 < p$, so Corollary 6.18.8 gives $s \in \mathcal{S}$. But $(s, T^2 - \lambda X_1)$ is a rational coordinate system of $\mathbb{F}$, so $s \in \mathcal{S}$ by Proposition 6.11.11, part 4. For $m = 1$ also Remark 6.11.14, part 2, gives $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$. So we have no example in which Corollary 6.18.8 is needed.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Corollary 6.18.8, Remark 6.12.5, part 2, Proposition 6.11.11, part 4, and Remark 6.11.14, part 2.

This statement is not in Lean.

*Proof.* Here $a_3 = 1$, $a_1 = -\lambda X_1$, $a_0 = a_2 = 0$ and $\rho = 1/2$. So $\nu(a_1) + \rho = 3/2 = \nu(a_3) + 3\rho$, $\mu_0 = 3/2$ and $J = \{1, 3\}$. Put $w = T^2 - \lambda X_1$. Since $\lambda$ is the residue of $T^2/X_1$, we have $\nu(T^2/X_1 - \lambda) > 0$, so $\nu(w) > 1$. So $\nu(c) = \nu(s) = 1/2 + \nu(w) > 3/2 = \mu_0$, and $N = 3 - 1 = 2$. Next, $w \ne 0$, $T = s/w$ and $X_1 = (T^2 - w)/\lambda$, so $k(s, w) = k(T, X_1)$. The value $\nu(w)$ is not $0$, so it is linearly independent over $\mathbb{Q}$. By Remark 6.12.5, part 2, $(s, w)$ is a rational coordinate system, with $s$ in the place of $T$. Proposition 6.11.11, part 4, gives $s \in \mathcal{S}$. $\square$

**Example 6.18.12 (where the count gives the degree $p$).** Let $m = 1$, write $x = X_1$, and assume that $\nu(x) = 1$, $\nu(T) = 1/p$ and $\nu(T^p - x) > 1$. We do not discuss here which fields have these values. Let $s = T^{p+1} - xT$. Then $J = \{1, p + 1\}$, $\nu(c) > \mu_0$ and $N = p$. So Corollary 6.18.8 gives only the bound $p$ for the degree of $(s, X)$, and the degree $p$ is divisible by $p$. No centre $b \in K$ in the sense of Remark 6.18.9, part 4, gives $N < p$. But $s$ is not a test case: with $w = T^p - x$, the family $(s, w)$ is a rational coordinate system of $\mathbb{F}$, so $s \in \mathcal{S}$ by Proposition 6.11.11, part 4.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Lemma 6.17.2, part 5, Remark 6.18.9, part 4, Remark 6.12.5, part 2, and Proposition 6.11.11, part 4.

This statement is not in Lean.

*Proof.* Put $\delta = \nu(T^p - x) - 1 > 0$. Here $a_{p+1} = 1$, $a_1 = -x$, the other $a_i$ are $0$, and $\rho = 1/p$. So $\nu(a_1) + \rho = 1 + 1/p = \nu(a_{p+1}) + (p + 1)\rho$, $\mu_0 = 1 + 1/p$ and $J = \{1, p + 1\}$. Also $c = s = T(T^p - x)$ has the value $1/p + 1 + \delta > \mu_0$. So $N = (p + 1) - 1 = p$.

Other centres. By Lemma 6.17.2, part 5, $\Gamma_K = \mathbb{Z}\nu(x) = \mathbb{Z}$, so $\nu(b) \in \mathbb{Z} \cup \{\infty\}$ for $b \in K$. In characteristic $p$ we have $(b + Y)^{p+1} = (b^p + Y^p)(b + Y)$, so
$$P(b + Y) - P(b) = (b^p - x)Y + bY^p + Y^{p+1}, \qquad a'_1 = b^p - x, \quad a'_p = b, \quad a'_{p+1} = 1,$$
and $a'_i = 0$ for the other $i \ge 1$. Put $Y = T - b$ and $c' = s - P(b) = \sum_{i \ge 1}a'_iY^i$.

First let $\nu(b) \ge 1$ (this includes $b = 0$). Then $\nu(Y) = 1/p$, because $\nu(T) = 1/p < \nu(b)$. We have $\nu(b^p) \ge p > 1$, so $\nu(a'_1) = 1$, and $\nu(a'_1) + 1/p = 1 + 1/p$. Next $\nu(a'_p) + p/p = \nu(b) + 1 \ge 2 > 1 + 1/p$, and $\nu(a'_{p+1}) + (p+1)/p = 1 + 1/p$. So $J = \{1, p + 1\}$ and $\mu_0 = 1 + 1/p$. Since $Y^p + b^p = T^p$, we get $c' = Y\big((T^p - x) + bY^{p-1}\big)$. Here $\nu(T^p - x) = 1 + \delta$ and $\nu(bY^{p-1}) \ge 1 + (p - 1)/p$, so $\nu(c') > 1/p + 1 = \mu_0$. So $N = p$.

Now let $\nu(b) \le 0$ and $b \ne 0$. Then $\nu(Y) = \nu(b)$, because $\nu(T) = 1/p > \nu(b)$. We have $\nu(b^p) = p\nu(b) \le 0 < 1 = \nu(x)$, so $\nu(a'_1) = p\nu(b)$. The three numbers $\nu(a'_1) + \nu(b)$, $\nu(a'_p) + p\nu(b)$ and $\nu(a'_{p+1}) + (p + 1)\nu(b)$ are all $(p + 1)\nu(b)$. So $J = \{1, p, p + 1\}$ and $\mu_0 = (p + 1)\nu(b)$. Next $\nu(s) = 1 + 1/p + \delta > 0$, and $P(b) = b^{p+1} - xb$ with $\nu(b^{p+1}) = (p + 1)\nu(b) < 1 + \nu(b) = \nu(xb)$, because $p\nu(b) \le 0 < 1$. So $\nu(P(b)) = (p + 1)\nu(b) \le 0 < \nu(s)$, and $\nu(c') = (p + 1)\nu(b) = \mu_0$. So $N = p + 1$.

Since $\nu(b) \in \mathbb{Z} \cup \{\infty\}$, these are all the cases, and $N \ge p$ for each centre.

The coordinate system. We have $\nu(w) = 1 + \delta$, so $w \ne 0$ and $\nu(w)$ is linearly independent over $\mathbb{Q}$. Also $s = Tw$, so $T = s/w$ and $x = T^p - w = (s/w)^p - w$. So $k(s, w) = k(T, x)$. By Remark 6.12.5, part 2, $(s, w)$ is a rational coordinate system, with $s$ in the place of $T$, and Proposition 6.11.11, part 4, gives $s \in \mathcal{S}$. $\square$

### The problem (TAME)

**Problem 6.18.13 (TAME).** Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, and let $s \in \mathbb{F} \setminus \mathbb{F}^p$. Show that there are an element $s' \in \mathbb{F}$ with $\mathbb{F}^p(s') = \mathbb{F}^p(s)$ and a tame projection $\pi$ of $\mathbb{F}$ such that $s'$ is a member of $\pi$.

Status: open.

This statement is not in Lean.

We say that (TAME) holds for $\mathbb{F}$ if the claim of Problem 6.18.13 holds for each $s \in \mathbb{F} \setminus \mathbb{F}^p$. A weaker form asks only for $s'$ and a tame projection $\pi$ with $s' \in \mathcal{S}(\mathbb{F}_\pi)$. This weaker form for $\mathbb{F}$ is the same as $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$. Indeed, if $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$, take $s' = s$ and a rational coordinate system $\pi$ of $\mathbb{F}$, which is a projection of degree $1$ with $\mathbb{F}_\pi = \mathbb{F}$. Conversely, Corollary 6.18.5 and Proposition 6.11.11, part 3, give $s \in \mathcal{S}$ from the weaker form. So the member form of Problem 6.18.13 is the form that asks for more than (UP).

We say that (SUP) holds for $\mathbb{F}$ if for each $s \in \mathbb{F} \setminus \mathbb{F}^p$ there are a rational coordinate system $\zeta' = (\zeta'_0, \dots, \zeta'_m)$ of $\mathbb{F}$ and an index $j$ with $\mathbb{F}^p(s) = \mathbb{F}^p(\zeta'_j)$.

**Proposition 6.18.14 (the chain of conditions).** Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime.

1. If (SUP) holds for $\mathbb{F}$, then (TAME) holds for $\mathbb{F}$.
2. If (TAME) holds for $\mathbb{F}$, then $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. Part 2 uses Corollary 6.18.5 and Proposition 6.11.11, part 3, and so it depends on Theorem 3.47.2, part 2, through Proposition 6.17.8. Part 1 uses no result of the project.

This statement is not in Lean.

*Proof.* (1) Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and let $\zeta'$ and $j$ be as in (SUP). Put $s' = \zeta'_j$ and $\pi = \zeta'$. Then $\pi$ is a projection of degree $1$, so it is tame, and $s'$ is a member of $\pi$.

(2) Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and let $s'$ and $\pi$ be as in Problem 6.18.13. By Corollary 6.18.5, $s' \in \mathcal{S}$, so $s' \notin \mathbb{F}^p$. Since $\mathbb{F}^p(s') = \mathbb{F}^p(s)$, Proposition 6.11.11, part 3, gives $s \in \mathcal{S}$. $\square$

The implication from (SUP) to $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ is in Section 6.11, in the paragraph "A sufficient condition" after Problem 6.11.13, with the identity as the automorphism. So (TAME) is a sufficient condition for (UP) that lies between (SUP) and (UP). (TAME) is open, and we do not know whether it is easier than (SUP).

**Remark 6.18.15 (on (TAME)).**

1. We do not know whether (TAME) for $\mathbb{F}$ implies (SUP) for $\mathbb{F}$, and we do not know whether $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ implies (TAME) for $\mathbb{F}$.
2. Let $p \ge 3$ and $s = T^2 + c$ with $c \in K$ for a rational coordinate system $(T, X)$. By Remark 6.18.6, $(s, X)$ is a tame projection of a degree of at most $2$. For some $c$ the element also satisfies the condition of (SUP). For example, let $c = X_1$, and assume that $\nu(T), \nu(X_2), \dots, \nu(X_m)$ are linearly independent over $\mathbb{Q}$. Then $(s, T, X_2, \dots, X_m)$ is a rational coordinate system. For a general $c$ we do not know a rational coordinate system that has a member $s'$ with $\mathbb{F}^p(s') = \mathbb{F}^p(s)$.
3. Theorem 6.18.1 holds for each $p$. For $p = 2$ a tame projection has an odd degree. Theorem 6.17.9 gives for $p = 2$ only the degree $1$, and Corollary 6.18.8 with $N < 2$ gives only the degree $1$.
4. The freedom in (TAME) is the choice of $s'$ in the class of $s$ (for example $s' = c^ps + b^p$) and the choice of all $m + 1$ members of the projection. A larger form (TAME$'$) also allows an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$ and an element $r \in \mathbb{F}$ with $\operatorname{dist}(r, \mathbb{F}^p) > d(s)$. It asks that $\varphi(s) + r$ satisfies the claim of Problem 6.18.13. (TAME$'$) for $\mathbb{F}$ also gives $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$.
5. The relation to Section 6.12. Proposition 6.12.16 is a form of (UP) that is equivalent to it, through the fields $E$ with $\mathbb{F}^p \subseteq E \subseteq \mathbb{F}$. A solution of Problem 6.12.17 for all fields of the open class with a given $m$ is the same as a solution of Problem 6.11.13 for this $m$ (the text after Problem 6.12.17). (TAME) is not equivalent to (UP) as far as we know; it is only a sufficient condition. The subfields are of a different kind: for a field $E$ of Proposition 6.12.16 with $E \ne \mathbb{F}$, the degree $[\mathbb{F} : E]$ is a power of $p$ larger than $1$, so $E$ is never the field $\mathbb{F}_\pi$ of a tame projection. If (TAME) holds for each $\mathbb{F}$ of the open class with a given $m \ge 3$, then Problem 6.12.17 and Problem 6.11.13 are solved for this $m$, by Proposition 6.18.14, part 2. We do not claim this for any $m$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Remark 6.18.6, Remark 6.12.5, part 2, Corollary 6.15.5, Proposition 6.11.11, parts 1 and 3, Proposition 6.18.14, Proposition 6.12.16, Problem 6.12.17 and the text after it, with their status. The proof of the claim on the subfields in part 5 is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) There is nothing to prove.

(2) By Lemma 6.17.3 with $A = Z^2 + c$ and $B = 1$, Remark 6.18.6 applies, and the degree is at most $2 < p$. Let $c = X_1$. Then $X_1 = s - T^2$, so $k(s, T, X_2, \dots, X_m) = k(T, X)$. By the assumption on the values, Remark 6.12.5, part 2, gives that $(s, T, X_2, \dots, X_m)$ is a rational coordinate system, with $s$ in the place of $T$. Its member $s$ has $\mathbb{F}^p(s) = \mathbb{F}^p(s)$.

(3) A degree prime to $2$ is odd. In Theorem 6.17.9, $1 \le n < 2$ forces $n = 1$, and then the degree is $1$. In Corollary 6.18.8 the degree is at most $N$, and $N < 2$ forces $N = 1$.

(4) The class: if $b, c \in \mathbb{F}$ and $c \ne 0$, then $\mathbb{F}^p(c^ps + b^p) = \mathbb{F}^p(s)$. For (TAME$'$), let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and let $\varphi$, $r$, $s'$ and $\pi$ be as there. The map $\varphi$ maps $\mathbb{F}^p$ onto $\mathbb{F}^p$ and keeps $\nu$, so $\varphi(s) \notin \mathbb{F}^p$ and $d(\varphi(s)) = d(s)$. By Corollary 6.15.5 for $\varphi(s)$ and $r$, the element $\varphi(s) + r$ is not in $\mathbb{F}^p$, and $\varphi(s) \in \mathcal{S}$ if and only if $\varphi(s) + r \in \mathcal{S}$. By Proposition 6.18.14, part 2, applied to the one element $\varphi(s) + r$, we get $\varphi(s) + r \in \mathcal{S}$. So $\varphi(s) \in \mathcal{S}$, and $s \in \mathcal{S}$ by Proposition 6.11.11, part 1.

(5) Let $\mathbb{F}^p \subseteq E \subseteq \mathbb{F}$ with $E \ne \mathbb{F}$. The extension $\mathbb{F} | E$ is finite, because $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$, and it is purely inseparable. So $[\mathbb{F} : E]$ is a power of $p$ larger than $1$, and it is not prime to $p$. The last claim of part 5 follows from Proposition 6.18.14, part 2, and the text after Problem 6.12.17. $\square$

### The order in one formal coordinate

In this subsection and the next ones $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime, and $\zeta = (\zeta_0, \dots, \zeta_m) = (T, X_1, \dots, X_m)$ is a positive rational coordinate system. Let $\mu$, $A = k[[Y_0, \dots, Y_m]]$, its maximal ideal $\mathfrak{m}$ and the embedding $\varepsilon \colon A \to \mathbb{F}$ with $\varepsilon(Y_i) = \zeta_i$ be as in Lemma 6.12.3. We write $k[[T, X]] = \varepsilon(A)$. The map $\varepsilon$ is injective (Lemma 6.12.3, part 2), and we use it to speak of the coefficients of an element of $k[[T, X]]$. Let $K$ be the closure of $k(X)$ in $\mathbb{F}$.

For $s = \varepsilon(f) \in k[[T, X]]$ let $\lambda = f(0) \in k$ be the constant coefficient. By Lemma 6.12.3, part 1, $\nu(s - \lambda) \ge \mu > 0$, so $\lambda$ is the residue of $s$. Let $\bar f = f(Y_0, 0, \dots, 0) \in k[[Y_0]]$. The *order of $s$ in $T$* is
$$o_T(s) = \operatorname{ord}_{Y_0}(\bar f - \lambda) \in \{1, 2, \dots\} \cup \{\infty\}.$$
It is at least $1$, because $\bar f(0) = \lambda$. Through $\varepsilon$, the ring $k[[T, X]]/(X_1, \dots, X_m)$ is $A/(Y_1, \dots, Y_m) = k[[Y_0]]$, and $o_T(s)$ is the order of the image of $s - \lambda$ in this discrete valuation ring.

**Theorem 6.18.16 (an order less than $p$ in one formal coordinate).** Let $s = \varepsilon(f) \in k[[T, X]]$ with the constant coefficient $\lambda$ and with $1 \le n = o_T(s) < \infty$. Put $s_1 = s - \lambda$ and $\pi = (s_1, X_1, \dots, X_m)$, and let $\mathbb{F}_\pi$ be the closure of $k(s_1, X)$ in $\mathbb{F}$.

1. $T$ is a root of a monic polynomial of the degree $n$ with coefficients in $\mathbb{F}_\pi$, and $\mathbb{F} = \mathbb{F}_\pi(T)$. So $[\mathbb{F} : \mathbb{F}_\pi] \le n$.
2. $\pi$ is a projection of $\mathbb{F}$.
3. If $p \nmid [\mathbb{F} : \mathbb{F}_\pi]$, then $s \in \mathcal{S}$. This holds if $n < p$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. Parts 1 and 2 use (N), Lemma 6.12.3, (F1) and Lemma 6.17.2, part 3. Part 3 uses Corollary 6.18.5 and Proposition 6.11.11, part 3, and so it depends on Theorem 3.47.2, part 2, through Proposition 6.17.8, unless the degree is $1$. The proof of part 2 below uses Lemma 6.17.2, part 3, in place of a count of $p$-degrees. This form of the step is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) Let $B = k[[Z_0, \dots, Z_m]]$ with the maximal ideal $\mathfrak{n}$, and put $f_1 = f - \lambda \in \mathfrak{m}$, so that $s_1 = \varepsilon(f_1)$. For $g = \sum_\alpha c_\alpha Z^\alpha \in B$ the series $\sum_\alpha c_\alpha f_1^{\alpha_0}Y_1^{\alpha_1} \cdots Y_m^{\alpha_m}$ converges in $A$, because its term of the index $\alpha$ lies in $\mathfrak{m}^{|\alpha|}$ and there are finitely many $\alpha$ of each degree. This gives a homomorphism of $k$-algebras $\varphi \colon B \to A$ with $\varphi(Z_0) = f_1$ and $\varphi(Z_i) = Y_i$ for $i \ge 1$. The ideal $\mathfrak{m}^N$ is closed in $A$, so $\varphi(\mathfrak{n}^N) \subseteq \mathfrak{m}^N$ for each $N$. Through $\varphi$ the ring $A$ is a $B$-module. The ideal $\mathfrak{n}^NA$ is generated by the images of the monomials of degree $N$, which lie in $\mathfrak{m}^N$. So $\bigcap_N\mathfrak{n}^NA \subseteq \bigcap_N\mathfrak{m}^N = 0$, and $A$ is separated for the $\mathfrak{n}$-adic topology. The ring $B$ is complete for the $\mathfrak{n}$-adic topology. We have $\mathfrak{n}A = (f_1, Y_1, \dots, Y_m)A$, and the image of $f_1$ in $A/(Y_1, \dots, Y_m) = k[[Y_0]]$ is $\bar f - \lambda$, which is $Y_0^n$ times a unit of $k[[Y_0]]$. So
$$A/\mathfrak{n}A = k[[Y_0]]/(\bar f - \lambda) = k[[Y_0]]/(Y_0^n).$$
The ring $B/\mathfrak{n} = k$ acts on it by scalars, because $\varphi$ is $k$-linear. The classes of $1, Y_0, \dots, Y_0^{n-1}$ generate this module over $k$. By (N), $A = \sum_{i < n}\varphi(B)Y_0^i$. So there are $g_0, \dots, g_{n-1} \in B$ with $Y_0^n = \sum_{i < n}\varphi(g_i)Y_0^i$. We apply $\varepsilon$ and get $T^n = \sum_{i < n}c_iT^i$ with $c_i = \varepsilon(\varphi(g_i))$.

We show that $\varepsilon(\varphi(g)) \in \mathbb{F}_\pi$ for each $g \in B$. Let $g_{\le N}$ be the sum of the terms of $g$ of a degree of at most $N$. The map $\varepsilon \circ \varphi$ is a homomorphism of $k$-algebras with $Z_0 \mapsto s_1$ and $Z_i \mapsto X_i$. So $\varepsilon(\varphi(g_{\le N})) = g_{\le N}(s_1, X) \in k[s_1, X] \subseteq \mathbb{F}_\pi$. Also $g - g_{\le N} \in \mathfrak{n}^{N+1}$, so $\varphi(g - g_{\le N}) \in \mathfrak{m}^{N+1}$, and Lemma 6.12.3, part 1, gives
$$\nu\big(\varepsilon(\varphi(g)) - g_{\le N}(s_1, X)\big) \ge (N + 1)\mu.$$
So $\varepsilon(\varphi(g))$ is a limit of elements of $\mathbb{F}_\pi$, and it lies in $\mathbb{F}_\pi$, because $\mathbb{F}_\pi$ is closed.

So $T$ is a root of the monic polynomial $Z^n - \sum_{i < n}c_iZ^i \in \mathbb{F}_\pi[Z]$. The field $\mathbb{F}_\pi(T)$ is finite over the complete field $\mathbb{F}_\pi$, so it is closed in $\mathbb{F}$ by (F1). It contains $k(T, X)$, which is dense in $\mathbb{F}$. So $\mathbb{F}_\pi(T) = \mathbb{F}$, and $[\mathbb{F} : \mathbb{F}_\pi] \le n$.

(2) The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$, and $\mathbb{F}$ is finite over $\mathbb{F}_\pi$ by part 1. We show that $s_1, X_1, \dots, X_m$ are algebraically independent over $k$. The $X_i$ are. Assume that $s_1$ is algebraic over $k(X)$. Then $K(s_1)$ is finite over the complete field $K$, so it is closed by (F1). It contains $k(s_1, X)$, and it lies in $\mathbb{F}_\pi$, because $\mathbb{F}_\pi$ is closed and contains $k(X)$. So $\mathbb{F}_\pi = K(s_1)$, and $\mathbb{F}_\pi$ is algebraic over $K$. By part 1, $T$ is algebraic over $\mathbb{F}_\pi$, so $T$ is algebraic over $K$. This contradicts Lemma 6.17.2, part 3. So $\pi$ is a projection.

(3) If $p \nmid [\mathbb{F} : \mathbb{F}_\pi]$, the projection $\pi$ is tame, and Corollary 6.18.5 gives $s_1 \in \mathcal{S}$. Now $s = 1^p \cdot s_1 + (\lambda^{1/p})^p$ with $\lambda^{1/p} \in k$, so $s \in \mathcal{S}$ by Proposition 6.11.11, part 3. If $n < p$, then the degree lies in $\{1, \dots, n\}$, so it is prime to $p$. $\square$

**Remark 6.18.17 (on Theorem 6.18.16).** Let $s$, $n$, $\lambda$, $s_1$ and $\pi$ be as in Theorem 6.18.16.

1. If $n = 1$, then $\mathbb{F}_\pi = \mathbb{F}$, and $(s_1, X)$ is a rational coordinate system. This is Proposition 6.12.9, part 1, with another proof, and it does not use Theorem 6.18.1.
2. For $p = 2$ the condition $n < p$ is $n = 1$. So the condition $n < p$ gives nothing new for $p = 2$. Part 3 of the theorem still applies for $p = 2$ when the degree of $\pi$ is odd, but we have no general way to compute the degree.
3. The degree of $\pi$ is the degree of the minimal polynomial of $T$ over $\mathbb{F}_\pi$, which divides the polynomial of part 1. So part 3 can apply with $n \ge p$. For example, let $s = T^N + c$ with $c \in \varepsilon(k[[Y_1, \dots, Y_m]])$ and an integer $N \ge 1$ with $p \nmid N$. Then $n = N$, the degree of $\pi$ divides $N$, and $s \in \mathcal{S}$, also for $N > p$.
4. Theorem 6.17.9 has $s \in K(T)$ of a degree less than $p$, and $(T, X)$ need not be positive. Theorem 6.18.16 has a power series in $T$ of any degree, with the bound $n$ on the order of $s(T, 0) - \lambda$. In a fixed coordinate system neither contains the other. For $s = X_1T^2 + X_2$ with $p \ge 3$ and $m \ge 2$, Theorem 6.17.9 applies and $o_T(s) = \infty$. For $s = T^2 + T^{p+5}$, Theorem 6.18.16 applies with $n = 2$, and $s$ is not of the form $A(T)/B(T)$ with $\max(\deg A, \deg B) < p$. Both are cases of Corollary 6.18.5, with the projections $(s, X)$ and $(s - \lambda, X)$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Theorem 6.18.16, Lemma 6.18.4, Proposition 6.12.9, part 1, Lemma 6.17.2, part 3, and Theorem 6.17.9.

This statement is not in Lean.

*Proof.* (1) By part 1 of the theorem, $[\mathbb{F} : \mathbb{F}_\pi] \le 1$. By part 2, $\pi$ is a projection of degree $1$, so it is a rational coordinate system by Lemma 6.18.4. The condition $o_T(s) = 1$ says that the coefficient of $T$ in $s$ is not $0$, which is the hypothesis of Proposition 6.12.9, part 1. Parts 1 and 2 of the theorem do not use Theorem 6.18.1.

(2) There is nothing more to prove.

(3) Let $\lambda = c(0)$ be the constant coefficient of $c$. Since $N \ge 1$, it is the constant coefficient of $s$, and $\bar f - \lambda = Y_0^N$, so $n = N$. The element $c - \lambda$ is a limit of polynomials in $X$, so it lies in $K \subseteq \mathbb{F}_\pi$. So $T^N = s_1 - (c - \lambda) \in \mathbb{F}_\pi$. The field $k$ is algebraically closed and $p \nmid N$, so $k$ contains $N$ distinct $N$-th roots of unity, and the roots of $Z^N - T^N$ are the $\omega T$ with $\omega^N = 1$. They all lie in $\mathbb{F} = \mathbb{F}_\pi(T)$ and they are distinct. So $\mathbb{F} | \mathbb{F}_\pi$ is a Galois extension. Each automorphism $\sigma$ of $\mathbb{F}$ over $\mathbb{F}_\pi$ maps $T$ to $\omega_\sigma T$ with $\omega_\sigma^N = 1$, and it fixes $k$. So $\sigma \mapsto \omega_\sigma$ is an injective homomorphism from the Galois group to the group of the $N$-th roots of unity. So the degree divides $N$, and it is prime to $p$. Part 3 of the theorem gives $s \in \mathcal{S}$.

(4) For $s = X_1T^2 + X_2$ take $A = X_1Z^2 + X_2$ and $B = 1$; then $n = 2 < p$ in Theorem 6.17.9. The constant coefficient of $s$ is $0$, and $s(T, 0) = 0$, so $o_T(s) = \infty$. For $s = T^2 + T^{p+5}$ we have $\bar f = Y_0^2 + Y_0^{p+5}$, so $n = 2$. The element $T$ is transcendental over $K$ (Lemma 6.17.2, part 3). So if $s = A(T)/B(T)$ with coprime $A, B \in K[Z]$, then $A = \gamma(Z^2 + Z^{p+5})$ and $B = \gamma$ for some $\gamma \in K^\times$, and $\max(\deg A, \deg B) = p + 5$. The last claim follows from Remark 6.18.6 and Theorem 6.18.16. $\square$

### Other coordinates of the same power series ring

The order $o_T(s)$ depends on the coordinate system. Proposition 6.12.4 gives many coordinate systems with the same ring $k[[T, X]]$. Write $v_i = \nu(\zeta_i)$. The values $v_1, \dots, v_m$ are linearly independent over $\mathbb{Q}$, and $v_0 = \sum_{i \ge 1}q_iv_i$ with unique $q_i \in \mathbb{Q}$. Put
$$C = \{0\} \cup \{i \ge 1 : q_i \ne 0\}.$$
For $j \in C$ the $m$ values $v_l$ with $l \ne j$ are linearly independent over $\mathbb{Q}$. For $j = 0$ this is clear. For $j \ge 1$ with $q_j \ne 0$, let $\sum_{l \ne j}\alpha_lv_l = 0$ with $\alpha_l \in \mathbb{Q}$. We put $v_0 = \sum_iq_iv_i$ in this relation. The coefficient of $v_j$ is then $\alpha_0q_j$, so $\alpha_0 = 0$, and then all $\alpha_l = 0$. This is the argument of the proof of Proposition 6.12.9, part 2.

**Definition 6.18.18 (admissible curve).** An *admissible curve* of $k[[T, X]]$ is an ideal $\mathfrak{p} = (X'_1, \dots, X'_m)$ of $k[[T, X]]$ for which there is a regular system of parameters $(T', X'_1, \dots, X'_m)$ of $k[[T, X]]$ with $\nu(X'_1), \dots, \nu(X'_m)$ linearly independent over $\mathbb{Q}$. By Proposition 6.12.4, $(T', X')$ is then a positive rational coordinate system with $k[[T', X']] = k[[T, X]]$, and $k[[T, X]]/\mathfrak{p}$ is the discrete valuation ring $k[[Y_0]]$ through the embedding of $(T', X')$, with $T' \mapsto Y_0$. For $s \in k[[T, X]]$ with the constant coefficient $\lambda$, let $o_{\mathfrak{p}}(s)$ be the order of the image of $s - \lambda$ in $k[[T, X]]/\mathfrak{p}$.

This statement is not in Lean.

**Corollary 6.18.19 (admissible curves).** Let $s \in k[[T, X]]$, and let $\mathfrak{p}$ be an admissible curve with $o_{\mathfrak{p}}(s) < p$. Then $s \in \mathcal{S}$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Proposition 6.12.4, Lemma 6.12.3 and Theorem 6.18.16, with the status of Theorem 6.18.16, part 3.

This statement is not in Lean.

*Proof.* Let $(T', X')$ be as in Definition 6.18.18. By Proposition 6.12.4 it is a positive rational coordinate system with $k[[T', X']] = k[[T, X]]$. The constant coefficient of $s$ is the residue of $s$, for both systems, so it is the same $\lambda$. Through the embedding of $(T', X')$, the ring $k[[T, X]]/\mathfrak{p}$ is $k[[Y_0]]$ with $T' \mapsto Y_0$. So $o_{T'}(s) = o_{\mathfrak{p}}(s)$, and $1 \le o_{T'}(s) < p$. Theorem 6.18.16, part 3, for $(T', X')$ gives $s \in \mathcal{S}$. $\square$

**Definition 6.18.20 (admissible direction).** Let $e_0, \dots, e_m$ be the standard basis of $k^{m+1}$. An *admissible direction* is a vector $d = e_j + \sum_{l \ne j}c_le_l \in k^{m+1}$ with $j \in C$, $c_l \in k$, and $c_l = 0$ unless $v_l < v_j$. For $j \in C$ let $W_j \subseteq k^{m+1}$ be the span of $e_j$ and of the $e_l$ with $v_l < v_j$.

This statement is not in Lean.

**Corollary 6.18.21 (the initial form).** Let $s = \varepsilon(f) \in k[[T, X]]$ with the constant coefficient $\lambda$ and $s \ne \lambda$. Let $r$ be the order of $f - \lambda$, that is the largest $r$ with $f - \lambda \in \mathfrak{m}^r$, and let $P \in k[Y_0, \dots, Y_m]$ be the initial form of $f - \lambda$, homogeneous of the degree $r$. Assume that $r < p$.

1. If $P(d) \ne 0$ for one admissible direction $d$, then $s \in \mathcal{S}$.
2. If $s \notin \mathcal{S}$, then $P$ vanishes on $W_j$ for each $j \in C$.
3. If $C = \{0, \dots, m\}$, then $s \in \mathcal{S}$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Corollary 6.18.19 and Proposition 6.12.4, with the status of Theorem 6.18.16, part 3. The proof of part 2 below uses that $k$ is infinite, in place of a bound by $p$ on the size of $k$. This form of the step is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) Let $d = e_j + \sum_{l \ne j}c_le_l$. Put $T' = \zeta_j$ and $X'_l = \zeta_l - c_l\zeta_j$ for $l \ne j$. The linear parts of these $m + 1$ elements are linearly independent over $k$. So their classes form a basis of $\mathfrak{m}/\mathfrak{m}^2$ (through $\varepsilon$), and they form a regular system of parameters by the lemma of Nakayama, as in the proof of Proposition 6.12.9. If $c_l \ne 0$, then $v_l < v_j$, so $\nu(X'_l) = v_l$. If $c_l = 0$, then $X'_l = \zeta_l$. So the values of the $X'_l$ are the $v_l$ with $l \ne j$, and they are linearly independent over $\mathbb{Q}$, because $j \in C$. So $\mathfrak{p} = (X'_l)_{l \ne j}$ is an admissible curve. Through $\varepsilon$, the ideal $\mathfrak{p}$ is the ideal $(Y_l - c_lY_j)_{l \ne j}$ of $A$, and $A/\mathfrak{p} = k[[Y_j]]$ with $Y_l \mapsto c_lY_j$. The image of $f - \lambda$ is $(f - \lambda)(c_0Y_j, \dots, Y_j, \dots, c_mY_j)$, with $Y_j$ at the place $j$. Write $f - \lambda = \sum_{e \ge r}P_e$ with $P_e$ homogeneous of the degree $e$ and $P_r = P$. Then the image is $\sum_{e \ge r}P_e(d)Y_j^e$, so it is $P(d)Y_j^r$ plus terms of a higher order. So $o_{\mathfrak{p}}(s) = r < p$, and Corollary 6.18.19 gives $s \in \mathcal{S}$.

(2) Let $j \in C$. By part 1, $P(d) = 0$ for each admissible direction $d$ with this $j$. These directions are exactly the points of $W_j$ with the coordinate $1$ at the place $j$. Let $Q$ be the restriction of $P$ to $W_j$, a polynomial in the coordinate $y_j$ and the coordinates $y_l$ with $v_l < v_j$. It is $0$ or homogeneous of the degree $r$. Write $Q = \sum_{e=0}^ry_j^{r-e}Q_e$ with $Q_e$ homogeneous of the degree $e$ in the $y_l$, $l \ne j$. Then $Q(1, y) = \sum_eQ_e(y)$ vanishes at each point with coordinates in $k$. The field $k$ is algebraically closed, so it is infinite, and a polynomial over an infinite field that vanishes at each point is the zero polynomial. So $\sum_eQ_e = 0$, and so each homogeneous part $Q_e$ is $0$. So $Q = 0$.

(3) First let $m \ge 2$. Two of the values $v_0, \dots, v_m$ can be equal only if $v_0 = v_i$ for one $i \ge 1$, because $v_1, \dots, v_m$ are linearly independent over $\mathbb{Q}$. Then $q_i = 1$ and $q_l = 0$ for $l \ne i$, so $C = \{0, i\}$, and this is not $\{0, \dots, m\}$. So the values are distinct. Let $j$ be the index of the largest value. Then $j \in C$ and $W_j = k^{m+1}$. The polynomial $P$ is not $0$. So $P$ does not vanish on $W_j$, and part 2 gives $s \in \mathcal{S}$.

Now let $m = 1$. Then $v_0 = q_1v_1$ with $q_1 \ne 0$, because $v_0 > 0$, so $C = \{0, 1\}$. If $v_0 \ne v_1$, the argument for $m \ge 2$ applies. Let $v_0 = v_1$. Let $\beta \in k^\times$ be the residue of $T/X_1$, and put $T^\circ = T - \beta X_1$. Then $\nu(T^\circ) > v_1$. The pair $(T^\circ, X_1)$ is a regular system of parameters of $k[[T, X_1]]$, because the linear parts are independent, and $\nu(X_1) \ne 0$. By Proposition 6.12.4 it is a positive rational coordinate system with $k[[T^\circ, X_1]] = k[[T, X_1]]$. The constant coefficient and the order $r$ of $s - \lambda$ are the same for the two systems, because they depend only on the ring and its maximal ideal. For $(T^\circ, X_1)$ the two values are different, and the first case applies. $\square$

**Example 6.18.22 (the element $T^2 + c$).** Let $p \ge 3$ and $s = T^2 + c$ with $c \in \varepsilon(k[[Y_1, \dots, Y_m]])$. Then $o_T(s) = 2$, and $s \in \mathcal{S}$ by Theorem 6.18.16. If $c - c(0)$ has no term of degree $1$, then $s$ has no linear part, and Proposition 6.12.9 does not apply in these coordinates. Several cases are decided by earlier statements of the chapter.

1. Let $c_0$ be the sum of the terms of $c$ in which each exponent is divisible by $p$. Then $c_0 \in \mathbb{F}^p$, and $s \in \mathcal{S}$ if and only if $s - c_0 \in \mathcal{S}$ (Proposition 6.11.11, part 3). So we can assume $c_0 = 0$. If then $c = 0$, then $s = T^2 \in \mathcal{S}$ by Lemma 6.12.6.
2. If the degree of $\pi = (s - \lambda, X)$ is $1$, then $\pi$ is a rational coordinate system, and $s \in \mathcal{S}$ by Proposition 6.11.11, parts 3 and 4. So Proposition 6.17.8 is used only when the degree is $2$.
3. If $2\nu(T) < \nu(c)$ and $\nu(T) \notin p\Gamma$, then $s \in \mathcal{S}$ by Proposition 6.11.11, part 5.
4. If $c = X_1^2$, then $s$ is a monomial, or a monomial times a unit, in a suitable positive rational coordinate system, and $s \in \mathcal{S}$ by Lemma 6.12.6 or Proposition 6.12.7.
5. If $m \le 2$, then $s \in \mathcal{S}$ by Remark 6.11.14, part 2. If $\mathbb{F}$ is not in the open class, then $s \in \mathcal{S}$ by Proposition 6.12.1, part 2.

So the example is of interest only for $m \ge 3$, $\mathbb{F}$ in the open class and a general $c$. For these we know no earlier statement that gives $s \in \mathcal{S}$. We do not show that the earlier sections leave it open.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Theorem 6.18.16, Lemma 6.18.4, Proposition 6.11.11, parts 3, 4 and 5, Lemma 6.12.6, Proposition 6.12.7, Proposition 6.12.4, Remark 6.12.5, part 2, Remark 6.11.14, part 2, and Proposition 6.12.1, part 2, with their status. In part 4 the case $v_0 = v_1$ needs a choice of the order of the two factors; the proof of this case below is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* The constant coefficient of $s$ is $\lambda = c(0)$, and $\bar f - \lambda = Y_0^2$. So $o_T(s) = 2 < p$, and Theorem 6.18.16 gives $s \in \mathcal{S}$. The linear part of $f - \lambda$ is the linear part of $c - \lambda$, because $T^2$ has degree $2$.

(1) Write $c_0 = \varepsilon(h(Y_1^p, \dots, Y_m^p))$ with $h \in k[[Y_1, \dots, Y_m]]$. Let $h'$ be the series whose coefficients are the $p$-th roots of the coefficients of $h$; they exist because $k$ is perfect. Then $h(Y_1^p, \dots, Y_m^p) = h'^p$, so $c_0 = \varepsilon(h')^p \in \mathbb{F}^p$. Proposition 6.11.11, part 3, with $b = -\varepsilon(h')$ gives the claim. If $c = 0$, then $s = T^2 = \zeta^v$ with $v = (2, 0, \dots, 0) \notin p\mathbb{Z}^{m+1}$, and Lemma 6.12.6 applies.

(2) By Theorem 6.18.16, part 2, and Lemma 6.18.4, a projection of degree $1$ is a rational coordinate system. Proposition 6.11.11, part 4, gives $s - \lambda \in \mathcal{S}$, and part 3 gives $s \in \mathcal{S}$. This does not use Theorem 6.18.1, part 4. By Theorem 6.18.16, part 1, the degree is $1$ or $2$.

(3) We have $\nu(s) = 2\nu(T)$. If $2\nu(T) = p\gamma$ with $\gamma \in \Gamma$, choose integers $a, b$ with $2a + pb = 1$; then $\nu(T) = 2a\nu(T) + pb\nu(T) = p(a\gamma + b\nu(T)) \in p\Gamma$, which is false. So $\nu(s) \notin p\Gamma$. So $s \notin \mathbb{F}^p$, and Proposition 6.11.11, part 5, with $b = 0$ gives $s \in \mathcal{S}$.

(4) Let $c = X_1^2$, and let $i \in k$ with $i^2 = -1$. Since $p \ne 2$, we have $i \ne -i$. Put $u = T + iX_1$ and $w = T - iX_1$. Then $uw = T^2 + X_1^2 = s$, and the linear parts of $u, w, X_2, \dots, X_m$ are linearly independent. So $(u, w, X_2, \dots, X_m)$ is a regular system of parameters of $k[[T, X]]$, and so is $(w, u, X_2, \dots, X_m)$. We use three cases.

Case $v_0 \ne v_1$ and ($q_1 \ne 0$ or $v_1 < v_0$). Then $\nu(w) = \min(v_0, v_1)$. If this minimum is $v_1$, then $\nu(w), v_2, \dots, v_m$ are the values $v_1, \dots, v_m$. If it is $v_0$, then $v_0 < v_1$, so $q_1 \ne 0$, and $v_0, v_2, \dots, v_m$ are linearly independent because $1 \in C$. In each case Proposition 6.12.4 shows that $(u, w, X_2, \dots, X_m)$ is a positive rational coordinate system, and $s = uw$ is the monomial with the exponent $(1, 1, 0, \dots, 0) \notin p\mathbb{Z}^{m+1}$. Lemma 6.12.6 gives $s \in \mathcal{S}$.

Case $v_0 = v_1$. Then $q_1 = 1$ and $q_l = 0$ for $l \ge 2$, so $1 \in C$, and $v_0, v_2, \dots, v_m$ are linearly independent. We have $\nu(u) \ge v_0$, $\nu(w) \ge v_0$ and $u + w = 2T$ with $\nu(2T) = v_0$, so $\nu(u) = v_0$ or $\nu(w) = v_0$. Put the one of $u$ and $w$ with the value $v_0$ at the second place, and the other one at the first place. By Proposition 6.12.4 this is a positive rational coordinate system, and Lemma 6.12.6 gives $s = uw \in \mathcal{S}$ as before.

Case $q_1 = 0$ and $v_0 < v_1$. Put $y = X_1/T$. Then $\nu(y) = v_1 - v_0 > 0$, and $k(T, y, X_2, \dots, X_m) = k(T, X)$. The values $v_1 - v_0, v_2, \dots, v_m$ are linearly independent over $\mathbb{Q}$: if $\alpha(v_1 - v_0) + \sum_{l \ge 2}\alpha_lv_l = 0$, then the coefficient of $v_1$ after we put $v_0 = \sum_iq_iv_i$ is $\alpha(1 - q_1) = \alpha$, so $\alpha = 0$, and then all $\alpha_l = 0$. By Remark 6.12.5, part 2, $\zeta' = (T, y, X_2, \dots, X_m)$ is a rational coordinate system, and it is positive. Here $s = T^2(1 + y^2)$, and $1 + y^2$ is a unit of $k[[\zeta']]$. Proposition 6.12.7 with the exponent $(2, 0, \dots, 0) \notin p\mathbb{Z}^{m+1}$, $b = 0$ and $c = 1$ gives $s \in \mathcal{S}$.

These cases cover all possibilities. If $q_1 \ne 0$, the first or the second case applies. If $q_1 = 0$, then $v_0 \ne v_1$, because $v_0 = v_1$ gives $q_1 = 1$; so the first case applies if $v_1 < v_0$, and the third case applies if $v_0 < v_1$.

(5) This is Remark 6.11.14, part 2, and Proposition 6.12.1, part 2. $\square$

**Example 6.18.23 (curves and lines).** Let $p \ge 5$, $m = 2$, and $s = X_2^2 + T^3$, and assume that $v_2 > v_0 > v_1$ and $q_2 = 0$. Then $C = \{0, 1\}$, the initial form $P = Y_2^2$ vanishes on $W_0$ and on $W_1$, and Corollary 6.18.21 gives nothing. But $o_T(s) = 3 < p$, so $s \in \mathcal{S}$ by Theorem 6.18.16. The curve that we use here is $(X_1, X_2)$, the line in the direction $e_0$, and the order along it is $3$, larger than $r = 2$. So Corollary 6.18.19 is stronger than Corollary 6.18.21 already on lines, because Corollary 6.18.21 uses only the lines along which the order is $r$. For $m = 2$ the element is in $\mathcal{S}$ by Remark 6.11.14, part 2, so the example only compares the two criteria.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Theorem 6.18.16, Corollary 6.18.21 and Remark 6.11.14, part 2.

This statement is not in Lean.

*Proof.* Since $q_2 = 0$, we have $v_0 = q_1v_1$, and $v_0 > 0$ gives $q_1 \ne 0$. So $C = \{0, 1\}$. The order of $s$ is $r = 2$, and $P = Y_2^2$. The value $v_1$ is the least value, so $W_1$ is the span of $e_1$, and $W_0$ is the span of $e_0$ and $e_1$. The polynomial $Y_2^2$ vanishes on both, so Corollary 6.18.21, part 1, does not apply, and part 3 does not apply because $2 \notin C$. Next $\bar f = Y_0^3$ and $\lambda = 0$, so $o_T(s) = 3$. $\square$

**Example 6.18.24 (an element with the order $\infty$).** Let $m \ge 2$ and $s = X_1T^p + X_2$. Then $o_T(s) = \infty$, and Theorem 6.18.16 does not apply. If $q_2 \ne 0$, then $s \in \mathcal{S}$ by Proposition 6.12.9, part 2. If $q_2 = 0$, then $s \in \mathcal{S}$ by earlier statements too: $s = T^p(X_1 + X_2T^{-p})$, and $X_1 + X_2T^{-p}$ is a member of a rational coordinate system. If $q_2 = 0$ and $v_2 < v_j$ for one $j \in C$, then Corollary 6.18.21, part 1, applies also.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Proposition 6.12.9, part 2, Remark 6.12.5, part 2, Proposition 6.11.11, parts 3 and 4, and Corollary 6.18.21, part 1. The claim on Corollary 6.18.21 is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* The constant coefficient is $0$ and $s(T, 0) = 0$, so $o_T(s) = \infty$. The linear part of $s$ is $X_2$, so Proposition 6.12.9, part 2, applies if $q_2 \ne 0$. Let $q_2 = 0$. The family $(T, X_1, X_2T^{-p}, X_3, \dots, X_m)$ generates $k(T, X)$ over $k$. Its last $m$ values $v_1, v_2 - pv_0, v_3, \dots, v_m$ are linearly independent over $\mathbb{Q}$: if $\alpha_1v_1 + \alpha_2(v_2 - pv_0) + \sum_{l \ge 3}\alpha_lv_l = 0$, then we put $v_0 = q_1v_1 + \sum_{l \ge 3}q_lv_l$, the coefficient of $v_2$ is $\alpha_2$, so $\alpha_2 = 0$, and then all $\alpha_l = 0$. By Remark 6.12.5, part 2, this family is a rational coordinate system. The values $v_1$ and $v_2 - pv_0$ are different, because they are linearly independent. Put $y = X_1 + X_2T^{-p}$. Then $\nu(y)$ is the smaller of the two values, so $y \ne 0$. Replace the one of $X_1$ and $X_2T^{-p}$ with the smaller value by $y$. The new family generates the same field, because the replaced element is $y$ minus the other one, and its last $m$ values are the same as before. By Remark 6.12.5, part 2, it is a rational coordinate system. Proposition 6.11.11, part 4, gives $y \in \mathcal{S}$, and part 3 with $c = T$ and $b = 0$ gives $s = T^py \in \mathcal{S}$. Last, let $q_2 = 0$ and $v_2 < v_j$ with $j \in C$. Then $j \ne 2$, and $d = e_j + e_2$ is an admissible direction. The order of $s$ is $r = 1 < p$, the initial form is $P = Y_2$, and $P(d) = 1$. So Corollary 6.18.21, part 1, gives $s \in \mathcal{S}$. $\square$

### The use in the iteration through good rings

Remark 6.12.14 gives a process for $s \in R = k(T, X)$ with $s \notin \mathbb{F}^p$: good rings $S_n$ with parameters $(x_n, t_n)$, elements $s_n = x_n^{a_n}u_n$, and $s = b_n^p + c_n^ps_n$ with $c_n \ne 0$. The process stops if $a_n \notin p\mathbb{Z}^m$ or if Proposition 6.12.13, part 3, applies. Otherwise it continues with $s_{n+1} = u_n - \lambda_n$, where $\lambda_n$ is the residue of $u_n$.

**Corollary 6.18.25 (a new stop).** In the process of Remark 6.12.14, assume that at one step $n$ the process continues, and that $k[[t_n, x_n]]$ has an admissible curve $\mathfrak{p}$ with $o_{\mathfrak{p}}(s_{n+1}) < p$. Then $s \in \mathcal{S}$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Lemma 6.12.12, Corollary 6.18.19, Proposition 6.12.13, part 2, and Proposition 6.11.11, part 3. It has the dependence of Corollary 6.18.19, and in addition the dependence of Proposition 6.12.13 and Remark 6.12.14: Lemma 3.50.6, Proposition 3.50.7, and Theorem 3.47.2 in case (a) when $\Gamma$ is not finitely generated.

This statement is not in Lean.

*Proof.* The field $R$ is a dense subfield of $\mathbb{F}$ that is in the Setting (Section 6.12, before Lemma 6.12.12). By Lemma 6.12.12, $(t_n, x_n)$ is a positive rational coordinate system, $S_n \subseteq k[[t_n, x_n]]$, and so $s_{n+1} \in k[[t_n, x_n]]$. Its constant coefficient is its residue, which is $0$. By Corollary 6.18.19 for the system $(t_n, x_n)$, $s_{n+1} \in \mathcal{S}$. By Proposition 6.12.13, part 2, for $s_n$, we get $s_n \in \mathcal{S}$. Then $s = b_n^p + c_n^ps_n$ with $c_n \ne 0$, and Proposition 6.11.11, part 3, gives $s \in \mathcal{S}$. $\square$

So if $s \notin \mathcal{S}$, then at each step and for each admissible curve $\mathfrak{p}$ of $k[[t_n, x_n]]$ the order $o_{\mathfrak{p}}(s_{n+1})$ is at least $p$ or infinite. More is true. Let $\mathfrak{p} = (X')$ with a regular system of parameters $(T', X')$ as in Definition 6.18.18, and let $\varepsilon'$ be the embedding of $(T', X')$. Then there is $b \in \varepsilon'(k[[Y_0]]) \subseteq k[[t_n, x_n]]$ with the constant coefficient $0$ such that $o_{\mathfrak{p}}(s_{n+1} - b^p)$ is infinite or not divisible by $p$. If this order is finite, $b$ can be a polynomial in $T'$. If $s \notin \mathcal{S}$, then $o_{\mathfrak{p}}(s_{n+1} - b^p)$ is at least $p + 1$ or infinite.

*Proof of these claims.* Let $g = \sum_{e \ge 1}g_eY_0^e \in k[[Y_0]]$ be the image of $s_{n+1}$ in $k[[t_n, x_n]]/\mathfrak{p} = k[[Y_0]]$. If $g \in k[[Y_0^p]]$, let $h \in k[[Y_0]]$ be the series with $h^p = g$, which exists because $k$ is perfect. Otherwise let $e_0$ be the least $e$ with $g_e \ne 0$ and $p \nmid e$, and put $h = \sum_{e < e_0, p \mid e}g_e^{1/p}Y_0^{e/p}$, a polynomial. Put $b = \varepsilon'(h)$. Then $h(0) = 0$, and the image of $s_{n+1} - b^p$ in $k[[Y_0]]$ is $g - h^p$. In the first case $g - h^p = 0$. In the second case each $e < e_0$ with $g_e \ne 0$ is divisible by $p$, so $g - h^p$ has no term of a degree less than $e_0$ and has the term $g_{e_0}Y_0^{e_0}$. So its order is $e_0$, which is not divisible by $p$. The constant coefficient of $s_{n+1} - b^p$ is $0$, so $o_{\mathfrak{p}}(s_{n+1} - b^p)$ is the order of $g - h^p$. Now $s_{n+1} \notin \mathbb{F}^p$ (Proposition 6.12.13, part 2), so $s_{n+1} - b^p \notin \mathbb{F}^p$, and Proposition 6.11.11, part 3, gives $s_{n+1} - b^p \in \mathcal{S}$ if and only if $s_{n+1} \in \mathcal{S}$. Assume $s \notin \mathcal{S}$. Then $s_{n+1} \notin \mathcal{S}$, as in the proof of Corollary 6.18.25. So $s_{n+1} - b^p \notin \mathcal{S}$, and Corollary 6.18.19 for $s_{n+1} - b^p \in k[[t_n, x_n]]$ gives that its order along $\mathfrak{p}$ is at least $p$ or infinite. It is not $p$, so it is at least $p + 1$ or infinite. This proof is new in this text and had no check by a second person. $\square$

### The wild case

**Remark 6.18.26 (the wild case).** Let $s \in k[[T, X]]$ with $s \notin \mathbb{F}^p$. Then $s \in \mathcal{S}$ unless the following holds. For each positive rational coordinate system $(T', X')$ of $\mathbb{F}$ with $s \in k[[T', X']]$ and each $b \in k[[T', X']]$, let $\lambda_b$ be the constant coefficient of $s - b^p$. If $\pi_b = (s - b^p - \lambda_b, X')$ is a projection, then its degree is divisible by $p$. In this case $\mathbb{F}$ is an extension of $\mathbb{F}_{\pi_b}$ of a degree divisible by $p$ with the same residue field, so $\mathbb{F} | \mathbb{F}_{\pi_b}$ has a ramification index divisible by $p$ or a defect. This necessary condition for $s \notin \mathcal{S}$ does not cover tame projections with other members, the elements $c^ps + b^p$ with $c \ne 1$, or automorphisms.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Corollary 6.18.5, Proposition 6.11.11, part 3, (F5) and the lemma of Ostrowski.

This statement is not in Lean.

*Proof.* Assume that for some $(T', X')$ and $b$ the family $\pi_b$ is a projection of a degree prime to $p$. By Corollary 6.18.5, $s - b^p - \lambda_b \in \mathcal{S}$. Now $s = (s - b^p - \lambda_b) + (b + \lambda_b^{1/p})^p$, so $s \in \mathcal{S}$ by Proposition 6.11.11, part 3. For the last claim, $\mathbb{F}_{\pi_b}$ is henselian by Lemma 6.18.4 and (F5), the residue fields are both $k$, and the lemma of Ostrowski gives $[\mathbb{F} : \mathbb{F}_{\pi_b}] = p^je$ with $e$ the ramification index. If $p$ divides this degree, then $p \mid e$ or $j \ge 1$. $\square$

**Problem 6.18.27 (the wild case in one coordinate system).** Let $m \ge 3$, let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, let $(T, X)$ be a positive rational coordinate system of $\mathbb{F}$, and let $s \in k[[T, X]]$ with $p < n = o_T(s) < \infty$, such that $[\mathbb{F} : \mathbb{F}_\pi]$ is divisible by $p$ for $\pi = (s - \lambda, X)$. Show that $s \in \mathcal{S}$, or find such an $s$ with $s \notin \mathcal{S}$.

Status: open.

This statement is not in Lean.

By Theorem 6.18.16, parts 1 and 2, $\pi$ is a projection in Problem 6.18.27. The case $n = p$ reduces to $n > p$ or $n = \infty$: if $o_T(s) = p$ and $\gamma \in k^\times$ is the coefficient of $Y_0^p$ in $\bar f$, then $s - (\gamma^{1/p}T)^p$ has the same constant coefficient and an order in $T$ larger than $p$ or infinite, and $\mathbb{F}^p(s - (\gamma^{1/p}T)^p) = \mathbb{F}^p(s)$. The elements with $o_T(s) = \infty$ are not in the problem, and Example 6.18.24 shows that such elements exist. So Problem 6.18.27 is a part of the wild case, not the whole wild case. A solution of it would not solve Problem 6.11.13. For $m \le 2$, (UP) holds by Remark 6.11.14, part 2.

### What this section does not prove

- It does not prove (UP), and it does not solve Problem 6.11.13. Theorem 7.14.1 solves Problem 6.11.13 by another route.
- (TAME) is open (Problem 6.18.13). We do not know whether (TAME) is easier than (SUP), and we do not know whether (UP) implies (TAME).
- It gives no element that it decides and that the earlier sections do not decide. For the element $T^2 + c$ of Example 6.18.22 with $m \ge 3$, $\mathbb{F}$ in the open class and a general $c$, we know no earlier statement that decides it, but we do not show that the earlier sections leave it open. It gives no example in which Corollary 6.18.8 is needed.
- It says nothing when each projection that we find has a degree divisible by $p$. Problem 6.18.27 is open, and it covers only a part of this wild case.
- It says nothing new for $p = 2$. For $p = 2$ the bounds $n < p$ and $N < p$ give only the degree $1$, which is Proposition 6.11.11, part 4, or Proposition 6.12.9, part 1. A projection of an odd degree would be tame for $p = 2$, but the section gives no general way to find one.
- It does not prove the converse of Theorem 6.18.1: an element of $\mathbb{F}'$ that lies in $\mathcal{S}(\mathbb{F})$ need not be shown to lie in $\mathcal{S}(\mathbb{F}')$.
- It does not compute the degree of the projection in Example 6.18.12, and it does not show that the fields of Examples 6.18.11 and 6.18.12 exist.
- When the degree of a projection is larger than $1$ and the classes in the proof of Proposition 6.17.8 are not monomial classes, it does not remove the dependence on Theorem 3.47.2 in case (a).

### Status

- Theorem 6.18.1 is a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. Parts 1 to 3 use (F1), (F5), (P2), Lemma 6.2.1 and the lemma of Ostrowski (Volume 3, Theorem 3.1.4). Part 4 depends on Proposition 6.17.8, and so on Proposition 6.17.6 and Theorem 3.47.2, part 2, which is a result of this project with cited input and is not in a journal; when the value group is not finitely generated, this input is Theorem 3.47.2 in case (a), which has no literature support known to the project. Part 4 needs no such input when $d = 1$ or when the classes are monomial classes (Remark 6.17.7).
- Remark 6.18.2 has the same status. It uses Proposition 6.11.11, part 4, Lemma 6.17.2, part 2, Lemma 6.17.4, (P1), (P2), (F1), (F4) and Lemma 6.2.1. The proof of its part 5 is new in this text and had no check by a second person.
- Lemma 6.18.4 has the same status. It uses no result of the project.
- Corollary 6.18.5 and Remark 6.18.6 have the same status. They depend on Theorem 6.18.1, part 4, unless the degree is $1$. Remark 6.18.6 uses Lemma 6.17.3.
- Lemma 6.18.7 is a standard fact. Its proof is new in this text and had no check by a second person.
- Corollary 6.18.8 has the status of Theorem 6.18.1, part 4. It uses Lemma 6.17.2, part 3, and Lemma 6.18.7. The count of the roots in its proof is new in this text and had no check by a second person.
- Remark 6.18.9 has the same status. It uses Lemma 6.17.1, part 1, Lemma 6.17.2, part 3, Lemma 6.18.7 and Theorem 6.17.9. The proof of its part 3 is new in this text and had no check by a second person.
- Examples 6.18.10, 6.18.11 and 6.18.12 have the same status. They use Corollary 6.18.8, Remark 6.18.9, (P4), Remark 6.12.5, part 2, Lemma 6.17.2, part 5, Proposition 6.11.11, parts 3 and 4, and Remark 6.11.14, part 2. Example 6.18.10 does not need Proposition 6.17.8.
- Problem 6.18.13 (TAME) is open.
- Proposition 6.18.14 has the same status as Theorem 6.18.1. Part 2 depends on Theorem 3.47.2, part 2, through Corollary 6.18.5. Part 1 uses no result of the project.
- Remark 6.18.15 has the same status. It uses Corollary 6.15.5, Proposition 6.11.11, parts 1 and 3, Remark 6.12.5, part 2, Proposition 6.12.16 and Problem 6.12.17 with the text after it. The proof of the claim on the subfields in its part 5 is new in this text and had no check by a second person.
- Theorem 6.18.16 has the same status. Parts 1 and 2 use (N), Lemma 6.12.3, (F1) and Lemma 6.17.2, part 3. Part 3 has the status of Corollary 6.18.5. The step of part 2 that uses Lemma 6.17.2, part 3, is new in this text and had no check by a second person.
- Remark 6.18.17 has the same status. It uses Proposition 6.12.9, part 1, Lemma 6.17.2, part 3, and Theorem 6.17.9.
- Corollaries 6.18.19 and 6.18.21 have the status of Theorem 6.18.16, part 3. They use Proposition 6.12.4. The step of the proof of Corollary 6.18.21, part 2, that uses that $k$ is infinite is new in this text and had no check by a second person.
- Examples 6.18.22, 6.18.23 and 6.18.24 have the same status. They use Proposition 6.11.11, parts 3, 4 and 5, Lemma 6.12.6, Proposition 6.12.7, Proposition 6.12.4, Remark 6.12.5, part 2, Proposition 6.12.9, part 2, Remark 6.11.14, part 2, and Proposition 6.12.1, part 2, with their status. Through Proposition 6.11.11, part 5, part 3 of Example 6.18.22 depends on Theorem 3.47.2 with its cited input. The proof of the case $v_0 = v_1$ in Example 6.18.22, part 4, is new in this text and had no check by a second person.
- Corollary 6.18.25 has the same status. It has in addition the dependence of Proposition 6.12.13 and Remark 6.12.14: Lemma 3.50.6, Proposition 3.50.7, and Theorem 3.47.2 in case (a) when $\Gamma$ is not finitely generated. The proof of the claims after it is new in this text and had no check by a second person.
- Remark 6.18.26 has the same status. It uses Corollary 6.18.5, Proposition 6.11.11, part 3, (F5) and the lemma of Ostrowski.
- Problem 6.18.27 is open.
- This section does not solve Problem 6.11.13. Theorem 7.14.1 solves Problem 6.11.13 by another route.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The idea of the section is that the proof of Theorem 6.17.9 uses only one property of the closure of $K(s)$: it is a rational complete field over which $\mathbb{F}$ has a degree prime to $p$. Each such subfield gives good elements, its own good elements (Theorem 6.18.1). A count of roots by the Newton polygon and the preparation theorem bound the degree of such a subfield. The lemma of Ostrowski is the only place where a bound by $p$ is used. When the degree is divisible by $p$, the extension can be wildly ramified or have a defect, and the section proves nothing in that case.

We use the lemma of Ostrowski in the form of Volume 3, Theorem 3.1.4, which Volume 3 quotes from [Kuh-book]. We use the statement (N) on finite modules in the form of [Mat, Theorem 8.4], which Section 6.12 also quotes. The theorem number in [Mat] was not compared with the book.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, the unique extension of the valuation, the fundamental inequality and henselian fields, through (F1), (F4) and (F5), and the lemma of Ostrowski through Volume 3, Theorem 3.1.4.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 8.4, as the statement (N); Section 26 ($p$-bases), through Lemma 6.2.1. The theorem number 8.4 was not compared with the book.
