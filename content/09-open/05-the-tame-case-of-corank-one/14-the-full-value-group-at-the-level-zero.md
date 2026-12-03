---
title: The full value group at the level zero
nodes: []
sources: [Kap42, Kuh10, Kuh-book, Ful93, Har, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The full value group at the level zero

When $G$ is finitely generated, the proof of Theorem 5.1.1 chooses the values of $x_1, \dots, x_m$ as a basis of $G$ (step (i)). Then the rational subfield $E' = k(x, W)$ of the last step has the value group $\Gamma$, and the proof needs M($E'$). Section 5.5 took it from Theorem 3.47.2, case (b), at the level $0$, through Proposition 3.50.7. That route has the cited input [Nar21] and [NN, Section 7] (through Proposition 3.46.16 and Theorem 3.46.5), [Ful93, Section 2.6] (through Lemma 3.47.4 and Lemma 3.50.2) and [Har, Chapter I, Theorem 1.8A] (through Proposition 3.47.5). This section proves M($E$) for each field $E$ in Setting RF with the value group $\Gamma_0$, without these inputs. Lemma 5.14.9 shows, without Theorem 3.46.15, that these are exactly the fields in case (b) at the level $0$. The proof has three steps. The extension $E | K_0$ is immediate, so $y$ is the limit of a pseudo Cauchy sequence $(b_r)$ of Laurent polynomials, and $\nu(y - K_0)$ has no maximum (Lemma 5.14.1). The henselization $K_0^h$ lies in the completion of $K_0$, so $(b_r)$ has no limit in $K_0^h$, and Lemma 5.11.1 gives the transcendental type (Lemma 5.14.2). One Taylor expansion at one $b_r$ then gives a regular local ring of dimension $m + 1$ in which a given finite set is monomial and totally ordered (Theorem 5.14.3). With Lemma 5.9.3 this gives M($E$) (Theorem 5.14.4). Corollaries 5.14.5 and 5.14.6 put the result into the proof of Theorem 5.1.1. Remark 5.14.8 gives the outside input of Theorem 5.1.1 that remains.

### The setting of the section

We work in Setting RF (Definition 3.46.1). So $k$ is algebraically closed of characteristic $p > 0$, $K_0 = k(u_1, \dots, u_m)$, $E = K_0(y)$ with $y$ transcendental over $K_0$, and $\nu$ is a valuation of $E$ of rank one, trivial on $k$, with the residue field $k$, such that $\nu(u_1), \dots, \nu(u_m)$ are linearly independent over $\mathbb{Q}$. Also $\Gamma_0 = \bigoplus_i\mathbb{Z}\nu(u_i)$, $\Gamma = \nu(E^\times)$ and $L_0 = k[u_1^{\pm 1}, \dots, u_m^{\pm 1}]$. In this section we assume that $\Gamma = \Gamma_0$.

For $\lambda \in \Gamma_0$ let $\epsilon(\lambda) \in \mathbb{Z}^m$ be the unique vector with $\lambda = \sum_i\epsilon(\lambda)_i\nu(u_i)$, and put $U_\lambda = u^{\epsilon(\lambda)} \in L_0$. Then $U_\lambda U_\mu = U_{\lambda + \mu}$, $\nu(U_\lambda) = \lambda$, and the elements $U_\lambda$ with $\lambda \in \Gamma_0$ form a basis of $L_0$ over $k$. Distinct elements $U_\lambda$ have distinct values. So for $f = \sum_\lambda p_\lambda U_\lambda \in L_0$ with $p_\lambda \in k$, not all $0$, we have $\nu(f) = \min\{\lambda : p_\lambda \ne 0\}$, as in the proof of Lemma 5.11.1, part 1. In particular $\nu(K_0^\times) = \Gamma_0$, and the residue field of $K_0$ is $k$. We put
$$S = \{\nu(y - b) : b \in K_0\} \subseteq \mathbb{R}, \qquad \delta = \sup S \in \mathbb{R} \cup \{\infty\}.$$
Each $\nu(y - b)$ is finite, because $y \notin K_0$. This set $S$ is the set $S(1)$ of Section 3.46. We write $K_0^h$ for the henselization of $K_0$ inside a henselization $E^h$ of $E$ (fact (a) of Section 3.45). For a polynomial $P$ we write $P^{[i]}$ for its Hasse derivatives, so that $P(b + Y) = \sum_{i \ge 0}P^{[i]}(b)Y^i$. A sequence $(b_r)_{r \ge 1}$ is *pseudo Cauchy* if $\nu(b_{r''} - b_{r'}) > \nu(b_{r'} - b_r)$ for $r < r' < r''$. An element $c$ is a *limit* of it if $\nu(c - b_r) = \nu(b_{r + 1} - b_r)$ for each large $r$. This is the form of Theorem 4.2.6. For a pseudo Cauchy sequence this is equivalent to: $\nu(c - b_r)$ increases strictly for large $r$. So the definition agrees with the one in Lemma 5.11.1. A pseudo Cauchy sequence in a field $L$ is of *transcendental type* if for each nonzero $P \in L[X]$ the value $\nu(P(b_r))$ is constant for large $r$ (Definition 3.23.12).

### The approximating sequence

**Lemma 5.14.1 (the immediate extension).** In the setting of the section:

1. The extension $E | K_0$ is immediate, and $S \subseteq \Gamma_0$.
2. The set $S$ has no largest element. So $S = S(1)$, and Proposition 3.46.11 gives the outcome (P) with $l = 0$, that is, case (b) at the level $0$.
3. For each $b \in K_0$ there is $b' \in L_0$ with $\nu(y - b') = \nu(y - b)$. So $S = \{\nu(y - b') : b' \in L_0\}$.
4. There is a sequence $(b_r)_{r \ge 1}$ in $L_0$ such that $\gamma_r = \nu(y - b_r)$ increases strictly and $\sup_r\gamma_r = \delta$. Each such sequence is a pseudo Cauchy sequence in $K_0$, with $\nu(b_{r'} - b_r) = \gamma_r$ for $r < r'$, and $y$ is a limit of it.

Status: elementary. We give the proof.

Lean: not in Lean (tamnd/singularity-lean#580)

*Proof.* (1) Both fields have the value group $\Gamma_0$ and the residue field $k$: for $K_0$ by the setting, and for $E$ by the hypothesis $\Gamma = \Gamma_0$ and Setting RF. So $E | K_0$ is immediate. Each element of $S$ is a value of an element of $E^\times$, so $S \subseteq \Gamma = \Gamma_0$.

(2) Let $b \in K_0$ and $\gamma = \nu(y - b)$. By part 1, $\gamma \in \Gamma_0$. The element $(y - b)/U_\gamma$ has the value $0$. Its residue is a nonzero element $c$ of the residue field $k$ of $E$. So $\nu((y - b)/U_\gamma - c) > 0$. Put $b' = b + cU_\gamma \in K_0$. Then $\nu(y - b') = \gamma + \nu((y - b)/U_\gamma - c) > \gamma$. So $\gamma$ is not the largest element of $S$. The set $S(1)$ of Section 3.46 is the set of values $\nu(y - b)$ with $b \in K_0$, so $S(1) = S$, and with the empty admissible sequence this is the outcome (P) of Proposition 3.46.11 with $l = 0$. This is the implication (i) gives (ii) of Remark 3.58.10, with the same proof.

(3) Let $b = f/g$ with $f, g \in L_0$ and $g \ne 0$, and let $\gamma = \nu(y - b)$. Write $g = \sum_\lambda q_\lambda U_\lambda$, let $\lambda_0 = \nu(g)$, and put $\varepsilon = 1 - g/(q_{\lambda_0}U_{\lambda_0}) \in L_0$. Each term of $\varepsilon$ is $-q_\lambda q_{\lambda_0}^{-1}U_{\lambda - \lambda_0}$ with $\lambda > \lambda_0$. So $\varepsilon = 0$ or $\nu(\varepsilon) > 0$. If $\varepsilon = 0$, then $b \in L_0$ and we take $b' = b$. Let $\varepsilon \ne 0$. For $N \ge 1$ put $b_N = f\,(q_{\lambda_0}U_{\lambda_0})^{-1}\sum_{j < N}\varepsilon^j \in L_0$. Since $g = q_{\lambda_0}U_{\lambda_0}(1 - \varepsilon)$, we have
$$b - b_N = \frac{f}{q_{\lambda_0}U_{\lambda_0}}\Big(\frac{1}{1 - \varepsilon} - \sum_{j < N}\varepsilon^j\Big) = \frac{f\varepsilon^N}{q_{\lambda_0}U_{\lambda_0}(1 - \varepsilon)}.$$
Here $\nu(1 - \varepsilon) = 0$, so $\nu(b - b_N) = \nu(b) + N\nu(\varepsilon)$ if $f \ne 0$, and $b - b_N = 0$ if $f = 0$. The value $\nu(\varepsilon)$ is a positive real number, so $\nu(b - b_N) > \gamma$ for large $N$. Take such an $N$ and $b' = b_N$. Then $\nu(y - b') = \nu((y - b) + (b - b')) = \gamma$. Since $L_0 \subseteq K_0$, this gives the equality of the two sets.

(4) By part 2, $S$ has no largest element. So there are $s_1 < s_2 < \cdots$ in $S$ with $\sup_rs_r = \delta$: if $\delta < \infty$, choose $s_r \in S$ with $s_r > \max(s_{r - 1}, \delta - 1/r)$, and if $\delta = \infty$, choose $s_r \in S$ with $s_r > \max(s_{r - 1}, r)$. Part 3 gives $b_r \in L_0$ with $\nu(y - b_r) = s_r$. Now let $(b_r)$ be any sequence in $L_0$ with $\gamma_r = \nu(y - b_r)$ strictly increasing and $\sup_r\gamma_r = \delta$. For $r < r'$ we have $b_{r'} - b_r = (y - b_r) - (y - b_{r'})$ and $\gamma_{r'} > \gamma_r$, so $\nu(b_{r'} - b_r) = \gamma_r$. So for $r < r' < r''$ we get $\nu(b_{r''} - b_{r'}) = \gamma_{r'} > \gamma_r = \nu(b_{r'} - b_r)$, and the sequence is pseudo Cauchy. Also $\nu(y - b_r) = \gamma_r = \nu(b_{r + 1} - b_r)$ for each $r$, so $y$ is a limit. $\square$

**Lemma 5.14.2 (the transcendental type).** In the setting of the section, let $(b_r)$ be a sequence as in Lemma 5.14.1, part 4, with $\gamma_r = \nu(y - b_r)$.

1. The sequence $(b_r)$ has no limit in $K_0^h$.
2. It is of transcendental type as a sequence in $K_0^h$: for each nonzero $P \in K_0^h[X]$ the value $\nu(P(b_r))$ is constant for large $r$.
3. Let $P \in K_0^h[X]$ be nonconstant, and put $\beta_i = \nu(P^{[i]}(y))$ for $i \ge 1$. Then $P(y) \ne 0$, and for each large $r$: $\nu(P(b_r)) = \nu(P(y))$, $\nu(P^{[i]}(b_r)) = \beta_i$ for each $i \ge 1$ with $P^{[i]} \ne 0$, and
$$\nu(P^{[i]}(b_r)) + i\gamma_r > \nu(P(b_r)) \quad \text{for each } i \ge 1 \text{ with } P^{[i]} \ne 0. \qquad (\mathrm{T}_r)$$

Status: a result of this project. Part 2 rests on Lemma 5.11.1, part 2, so on Volume 5, Theorem 4.5.24, and Lemma 6.23.3, which have written proofs here and do not use [Kuh10, Theorem 1.1] or [Kap42, Theorem 3]. Part 3 is Lemma 4.2.22, which has a written proof. Part 1 uses facts (a) and (b) of Section 3.45 for the density of $K_0$ in $K_0^h$. We do not claim that the statement is new. The proof is not yet in a journal, and no outside expert has read it.

Lean: not in Lean (tamnd/singularity-lean#580)

*Proof.* (1) First, $K_0$ is dense in $K_0^h$. The completion $\hat K_0$ of $(K_0, \nu)$ is complete of rank one, so it is henselian (fact (b) of Section 3.45). By fact (a) there is an embedding $\tau \colon K_0^h \to \hat K_0$ over $K_0$ that respects the valuations. Let $c \in K_0^h$ and $\beta \in \mathbb{R}$. The field $K_0$ is dense in $\hat K_0$, so there is $a \in K_0$ with $\nu(\tau(c) - a) > \beta$, and then $\nu(c - a) > \beta$. This is the argument of the proof of Corollary 5.10.4. Now let $c \in K_0^h$ be a limit of $(b_r)$. Then $\nu(c - b_r) = \nu(b_{r + 1} - b_r) = \gamma_r$ for large $r$. So $\nu(y - c) \ge \min(\nu(y - b_r), \nu(b_r - c)) = \gamma_r$ for large $r$, and $\nu(y - c) \ge \delta$. The element $y$ is transcendental over $K_0$, and $K_0^h$ is algebraic over $K_0$ (fact (a)). So $y \ne c$, and $\nu(y - c)$ is a real number. If $\delta = \infty$, this contradicts $\nu(y - c) \ge \delta$. Let $\delta < \infty$. Choose $a \in K_0$ with $\nu(c - a) > \nu(y - c)$. Then $\nu(y - a) = \nu(y - c) \ge \delta$. So $\nu(y - a)$ is an element of $S$ that is $\ge \sup S$, and it is the largest element of $S$. This contradicts Lemma 5.14.1, part 2. So there is no limit in $K_0^h$.

(2) Apply Lemma 5.11.1 with $N = E^h$ and $w_i = u_i$. The field $E^h$ is henselian, it contains $k$, and $\nu$ is trivial on $k$ with real values. The values $\nu(u_i)$ are linearly independent over $\mathbb{Q}$. Here $K' = K_0$, and $h_N(K_0) = K_0^h$. By Lemma 5.11.1, part 2, each pseudo Cauchy sequence in $K_0^h$ with no limit in $K_0^h$ is of transcendental type. The sequence $(b_r)$ lies in $L_0 \subseteq K_0^h$, and by part 1 it has no limit in $K_0^h$. If $\delta = \infty$, a direct argument also works, as in Step 1 of the proof of Proposition 5.9.2: $P(y) \ne 0$ because $y$ is transcendental over $K_0^h$, and $\nu(P(b_r) - P(y)) \ge \min_{i \ge 1}(\nu(P^{[i]}(y)) + i\gamma_r)$ tends to $\infty$, so $\nu(P(b_r)) = \nu(P(y))$ for large $r$.

(3) By part 2, Lemma 4.2.22 applies to $L = K_0^h$, the sequence $(b_r)$ and $z = y$, because $\gamma_r$ increases strictly. It gives $P(y) \ne 0$ and $\nu(P(b_r)) = \nu(P(y))$ for large $r$. It also gives that $\psi_r = \nu(P(y) - P(b_r))$ is equal to $\min_{i \ge 1}(\beta_i + i\gamma_r)$ for large $r$, and that $\psi_r$ increases strictly for large $r$. Lemma 4.2.22 for $P^{[i]}$, if $P^{[i]}$ is nonconstant, and the trivial case, if $P^{[i]}$ is a nonzero constant, give $\nu(P^{[i]}(b_r)) = \beta_i$ for large $r$. Let $r$ be large. If $\psi_r < \nu(P(y))$, then $\nu(P(b_r)) = \psi_r \ne \nu(P(y))$, which is false. So $\psi_r \ge \nu(P(y))$ for each large $r$. Since $\psi_r$ increases strictly, $\psi_r > \nu(P(y))$ for each large $r$. So for each $i \ge 1$ with $P^{[i]} \ne 0$ we get $\nu(P^{[i]}(b_r)) + i\gamma_r = \beta_i + i\gamma_r \ge \psi_r > \nu(P(y)) = \nu(P(b_r))$. These are finitely many conditions, each for large $r$. $\square$

### The chart

**Theorem 5.14.3 (a chart at the level zero).** In the setting of the section, let $\Sigma \subseteq E^\times$ be finite. Then there are $b \in L_0$, $a \in \Gamma_0$, $c \in k^\times$ and a basis $h_1, \dots, h_m$ of $\Gamma_0$ with each $h_i > 0$ with the following properties. Put $z_i = U_{h_i}$ and $T = (y - b)/U_a$.

1. The elements $z_1, \dots, z_m, T$ are algebraically independent over $k$, $E = k(z_1, \dots, z_m, T)$, and $\nu(T - c) > 0$.
2. The ring $A = k[z_1, \dots, z_m, T]_{(z_1, \dots, z_m, T - c)}$ is a regular local ring of dimension $m + 1$, essentially of finite type over $k$, with the fraction field $E$ and the regular system of parameters $z_1, \dots, z_m, T - c$. It is dominated by $\nu$. So $(A, D)$ with $D = \{z_1, \dots, z_m\}$ is a state of $E$ (Definition 3.45.2).
3. Each $\sigma \in \Sigma$ is $\sigma = v_\sigma z^{b_\sigma}$ with $v_\sigma \in A^\times$ and $b_\sigma \in \mathbb{Z}^m$, and $\nu(\sigma) = \sum_i(b_\sigma)_ih_i$. So each $\sigma$ is a monomial of $(A, D)$.
4. For $\sigma, \tau \in \Sigma$ with $\nu(\sigma) \ge \nu(\tau)$ we have $b_\sigma - b_\tau \in \mathbb{N}^m$, so $\tau$ divides $\sigma$ in $A$. If $\nu(\sigma) = \nu(\tau)$, then $\sigma/\tau \in A^\times$. So $\Sigma$ is totally ordered by divisibility in $A$.

Status: a result of this project, from the research notes. Its inputs are Lemmas 5.14.1 and 5.14.2 and the lattice lemma, Lemma 3.48.5, which is Volume 5, Lemma 2.1.4. The second proof of that lemma in Volume 5 is elementary, and it is in Lean as `Singularity.latticeLemma`. The theorem does not use Section 3.47, Section 3.46 beyond Definition 3.46.1, [Nar21], [NN], [Ful93], [Har], [Kuh10] or [Kap42]. We do not claim that the statement is new. The proof is new, and it is not yet in a journal. No outside expert has read it.

Lean: `Singularity.T2FiniteChainM.exists_monomialForm` (the main step, the monomial form of $P(y)$ in Step 4) and `Singularity.T2FiniteChainM.exists_isState_of_injective` (the ring of Step 3), in tamnd/singularity-lean#610, merged, on `main`. The Lean form is for $y$ with a support, as in Proposition 5.9.2. It takes as a hypothesis that the roots of each nonzero polynomial over $k[x]$ are far from $y$, and fact (M1) of Section 3.55 gives this hypothesis (`Singularity.T2FiniteChainM.exists_lt_of_mem_roots`) in place of Lemma 5.14.2 and Lemma 5.11.1. The theorem for each field in Setting RF is not in Lean (tamnd/singularity-lean#580).

*Proof.* The proof follows Steps 3 to 5 of the proof of Proposition 5.9.2. There the sequence comes from the support of a coordinate. Here it comes from Lemma 5.14.1.

Step 1 (the data). The field $E$ is the fraction field of $L_0[y]$. So each $\sigma \in \Sigma$ is $\sigma = f_\sigma(y)/f'_\sigma(y)$ with $f_\sigma, f'_\sigma \in L_0[Y] \setminus \{0\}$. Let $Z$ be the finite set of these polynomials. Take a sequence $(b_r)$ as in Lemma 5.14.1, part 4. Choose $r$ so large that Lemma 5.14.2, part 3, holds at $r$ for each nonconstant $P \in Z$. Put $b = b_r \in L_0$ and $a = \gamma_r = \nu(y - b)$. By Lemma 5.14.1, part 1, $a \in \Gamma_0$. Put $T = (y - b)/U_a \in E$. Then $\nu(T) = 0$. The residue field of $E$ is $k$, so the residue of $T$ is some $c \in k^\times$, and $\nu(T - c) > 0$.

Step 2 (the exponents). For $P \in Z$ write $P(b) = \sum_\lambda p_\lambda U_\lambda$ with $p_\lambda \in k$. Then $P(b) \ne 0$: for a constant $P$ this is clear, and for a nonconstant $P$ Lemma 5.14.2, part 3, gives $\nu(P(b)) = \nu(P(y)) < \infty$. Let $\lambda_P = \nu(P(b)) = \min\{\lambda : p_\lambda \ne 0\}$. For $i \ge 1$ with $P^{[i]} \ne 0$ write $P^{[i]}(b)U_a^i = \sum_\mu q_{i, \mu}U_\mu$ with $q_{i, \mu} \in k$. Each $\mu$ with $q_{i, \mu} \ne 0$ has $\mu \ge \nu(P^{[i]}(b)) + ia > \lambda_P$, by $(\mathrm{T}_r)$. Let $S_\Sigma \subseteq \Gamma_0$ be the finite set of these elements:

- $\lambda - \lambda_P$ for $P \in Z$ and $p_\lambda \ne 0$;
- $\mu - \lambda_P$ for $P \in Z$, $i \ge 1$ and $q_{i, \mu} \ne 0$;
- $\nu(\sigma) - \nu(\tau)$ for $\sigma, \tau \in \Sigma$ with $\nu(\sigma) \ge \nu(\tau)$.

Each element of $S_\Sigma$ is $\ge 0$. The group $\Gamma_0 \subseteq \mathbb{R}$ is ordered and free of rank $m$. Lemma 3.48.5 gives a basis $h_1, \dots, h_m$ of $\Gamma_0$ with each $h_i > 0$ and $S_\Sigma \subseteq \mathbb{N}h_1 + \cdots + \mathbb{N}h_m$. For $\lambda \in \Gamma_0$ write $\lambda = \sum_in_i(\lambda)h_i$ with $n(\lambda) \in \mathbb{Z}^m$. Put $z_i = U_{h_i}$. Then $U_\lambda = z^{n(\lambda)}$, because $\lambda \mapsto U_\lambda$ is a homomorphism. So $L_0 = k[z_1^{\pm 1}, \dots, z_m^{\pm 1}]$ and $K_0 = k(z_1, \dots, z_m)$. If $\lambda \in \sum_i\mathbb{N}h_i$, then $n(\lambda) \in \mathbb{N}^m$, because the $h_i$ are a basis. If also $\lambda > 0$, then $n(\lambda) \ne 0$.

Step 3 (the ring). We have $y = b + U_aT$ with $b, U_a \in K_0$. So $E = K_0(y) = k(z_1, \dots, z_m, T)$. This field has the transcendence degree $m + 1$ over $k$, and it is generated by $m + 1$ elements. So $z_1, \dots, z_m, T$ are algebraically independent over $k$. This proves part 1. So $k[z, T]$ is a polynomial ring in $m + 1$ variables, and $\mathfrak{n} = (z_1, \dots, z_m, T - c)$ is a maximal ideal of it with the residue field $k$. So $A = k[z, T]_{\mathfrak{n}}$ is a regular local ring of dimension $m + 1$ with the regular system of parameters $z_1, \dots, z_m, T - c$, essentially of finite type over $k$, with the fraction field $E$. Each $\phi \in k[z, T]$ is $\phi(0, c)$ plus a polynomial in $z_1, \dots, z_m, T - c$ with no constant term. Each $z_i$ and $T - c$ has a positive value. So $\nu(\phi) = 0$ if $\phi(0, c) \ne 0$, that is, if $\phi \notin \mathfrak{n}$, and $\nu(\phi) > 0$ if $\phi \in \mathfrak{n}$. So $A \subseteq \mathcal{O}_\nu$ and $\mathfrak{m}_A = A \cap \mathfrak{m}_\nu$. This proves part 2.

Step 4 (monomials). Let $P \in Z$. The Taylor formula gives
$$P(y) = P(b + U_aT) = \sum_{i \ge 0}P^{[i]}(b)U_a^iT^i = U_{\lambda_P}\Big(p_{\lambda_P} + \sum_{\lambda \ne \lambda_P}p_\lambda z^{n(\lambda - \lambda_P)} + \sum_{i \ge 1}\sum_\mu q_{i, \mu}z^{n(\mu - \lambda_P)}T^i\Big).$$
Each difference $\lambda - \lambda_P$ and $\mu - \lambda_P$ in the bracket is a positive element of $S_\Sigma \subseteq \sum_i\mathbb{N}h_i$, so its exponent $n(\cdot)$ lies in $\mathbb{N}^m \setminus \{0\}$. So each term after $p_{\lambda_P}$ lies in $\mathfrak{n}A = \mathfrak{m}_A$. Since $p_{\lambda_P} \in k^\times$, the bracket is a unit $v_P$ of $A$, and $P(y) = v_Pz^{n(\lambda_P)}$. Put $b_\sigma = n(\lambda_{f_\sigma}) - n(\lambda_{f'_\sigma})$ and $v_\sigma = v_{f_\sigma}/v_{f'_\sigma} \in A^\times$. Then $\sigma = v_\sigma z^{b_\sigma}$. Units of $A$ have the value $0$, so $\nu(\sigma) = \sum_i(b_\sigma)_ih_i$. This proves part 3.

Step 5 (the order). Let $\nu(\sigma) \ge \nu(\tau)$. Then $\sum_i(b_\sigma - b_\tau)_ih_i = \nu(\sigma) - \nu(\tau) \in S_\Sigma \subseteq \sum_i\mathbb{N}h_i$. The coordinates in the basis $h$ are unique, so $b_\sigma - b_\tau \in \mathbb{N}^m$, and $\sigma/\tau = (v_\sigma/v_\tau)z^{b_\sigma - b_\tau} \in A$. If $\nu(\sigma) = \nu(\tau)$, then $b_\sigma = b_\tau$ and $\sigma/\tau \in A^\times$. This proves part 4. $\square$

The chart has no blowing up and no toric step. The only choice is the index $r$, and Lemma 5.14.2 says that each large $r$ works. The proof uses $\Gamma = \Gamma_0$ twice: in Lemma 5.14.1, part 2, to write $\nu(y - b)$ as the value of a Laurent monomial, and in Step 1, to have $a \in \Gamma_0$, so that $U_a \in L_0$ and the expansion stays in $L_0[T]$.

### The property M

**Theorem 5.14.4 (the property M in case (b) at the level zero).** Let $E$ be in Setting RF with $\Gamma = \Gamma_0$.

1. For each finite set $Z \subset L_0[y] \setminus \{0\}$ there is a regular local ring $R$ with the properties (R1) to (R4) of Theorem 3.47.2, part 2, with the regular system of parameters $(z_1, \dots, z_m, t)$ and $t = T - c$.
2. M($E$) holds, and $\nu$ has local uniformization on $E$.

By Lemma 5.14.1, part 2, and Lemma 5.14.9, a field in Setting RF is in case (b) at the level $0$ if and only if $\Gamma = \Gamma_0$. So Theorem 3.47.2, parts 2 and 3, holds in case (b) at the level $0$ without the cited input of Section 3.47 and without Theorem 3.46.15.

Status: a result of this project. Its inputs are Theorem 5.14.3, Lemma 5.9.3, which is elementary, and Lemma 3.45.6, which has a written proof in Section 3.45. The sentence after part 2 also uses Lemma 5.14.9. We do not claim that the statement is new. The proof is not yet in a journal, and no outside expert has read it.

Lean: part 1 is not in Lean (tamnd/singularity-lean#580). Part 2 is proved in Lean for each prime $p$ by another route. A field $E$ in Setting RF with $\Gamma = \Gamma_0$ is in the setting of Target T1 with $r = m$: it has rank one, the residue field $k$, the value group $\Gamma_0 \cong \mathbb{Z}^m$ and $\operatorname{trdeg}_kE = m + 1$. So `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#712, Volume 9, Theorem 4.8.24) gives M($E$), and `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#667) gives local uniformization. The Lean proofs do not use Theorem 5.14.3, and no Lean theorem states part 2 in the form of Setting RF. No reader outside the project has checked these Lean proofs.

*Proof.* (1) Apply Theorem 5.14.3 to $\Sigma = \{1\} \cup \{f(y) : f \in Z\}$, and put $R = A$, $x_j = z_j$ and $t = T - c$. Then (R1) is part 2 of the theorem. For (R2), the values $h_1, \dots, h_m$ of the $z_j$ form a basis of the group $\Gamma_0$ of rank $m$, so they are linearly independent over $\mathbb{Q}$. Part 3 gives (R3) with $b(f) = b_{f(y)}$. Part 4 gives (R4) for $f, g \in Z$. For $g = 1$ and $\nu(f) \ge 0$ we have $\sum_ib(f)_ih_i = \nu(f) \ge 0$. To get $b(f) \ge 0$ we use that $1 \in \Sigma$. Then $\nu(f) - \nu(1) = \nu(f)$ lies in $S_\Sigma$, and Step 5 of the proof of Theorem 5.14.3 gives $b(f) - b(1) = b(f) \in \mathbb{N}^m$, with $b(1) = 0$. In the same way, for $\nu(f) \le 0$ we get $-b(f) \in \mathbb{N}^m$.

(2) Theorem 5.14.3, parts 2 to 4, gives the hypothesis of Lemma 5.9.3 for $E$: for each finite $\Sigma \subseteq E^\times$ there is a state of $E$ in which each element of $\Sigma$ is a monomial and $\Sigma$ is totally ordered by divisibility. So Lemma 5.9.3 gives M($E$). Lemma 3.45.6 gives local uniformization. $\square$

**Corollary 5.14.5 (statement 3 gives statement 1 at the level zero).** Let $(F, \nu)$ be a valued function field over $k$ of rank one with the residue field $k$ and $\operatorname{trdeg}_kF = m + 1$. Let $x_1, \dots, x_m, t \in F$, assume that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$, that $\Gamma_F = \bigoplus_i\mathbb{Z}\nu(x_i)$, and that $k(x, t) \subseteq F \subseteq k(x, t)^h$. Then M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project. It is the proof of (3) gives (1) of Proposition 3.50.7, with Theorem 5.14.4 in place of Theorem 3.47.2, part 3. It uses Corollary 5.10.4 in place of Lemma 3.45.8. Corollary 5.10.4 needs only facts (a) and (b) of Section 3.45. The proof is not yet in a journal, and no outside expert has read it.

Lean: the conclusions are proved in Lean for each prime $p$ by another route, because $(F, \nu)$ is in the setting of Target T1 with $r = m$ and the value group $\Gamma_F \cong \mathbb{Z}^m$. The proofs are `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#712, Volume 9, Theorem 4.8.24) for M($F$) and `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#667) for local uniformization. They do not use Theorem 5.14.4, and no Lean theorem has the hypotheses on $x$ and $t$ of this corollary. No reader outside the project has checked these Lean proofs.

*Proof.* Put $E' = k(x, t)$ and $\Gamma_0 = \bigoplus_i\mathbb{Z}\nu(x_i)$. Distinct monomials $x^a$ with $a \in \mathbb{N}^m$ have distinct values, so a nonzero polynomial in $x$ over $k$ has a finite value, and $x_1, \dots, x_m$ are algebraically independent over $k$. The field $E'^h$ is algebraic over $E'$ (fact (a) of Section 3.45), so $F$ is algebraic over $E'$. Since $\operatorname{trdeg}_kF = m + 1$, the element $t$ is transcendental over $k(x)$. The value group of $E'$ contains $\Gamma_0$ and lies in $\Gamma_F = \Gamma_0$, so it is $\Gamma_0$. The residue field of $E'$ contains $k$ and lies in the residue field $k$ of $F$, so it is $k$. The valuation on $E'$ has rank one, because its value group is a nonzero subgroup of $\mathbb{R}$. So $E'$ is in Setting RF with $u_i = x_i$, $y = t$ and $\Gamma = \Gamma_0$. Theorem 5.14.4 gives M($E'$). The field $F$ is finitely generated over $k$, so over $E'$, and it is algebraic over $E'$, so it is finite over $E'$. It lies in $E'^h$. So Corollary 5.10.4 gives M($F$), because $E'$ has rank one, and Lemma 3.45.6 gives local uniformization. $\square$

**Corollary 5.14.6 (the finitely generated case of Theorem 5.1.1).** Let $k$, $m$, $(F, \nu)$ and $G = \Gamma_F$ be as in Theorem 5.1.1, and assume that $G$ is finitely generated. Take steps (i) to (iii) of the proof of Theorem 5.1.1. Let $W = t'$ as in step (iv) if $\lambda = \infty$, and $W = V''$ as in step (v) if $\lambda < \infty$, and put $E' = k(x, W)$. Then $E'$ is in Setting RF with $u_i = x_i$, $y = W$ and $\Gamma = \Gamma_0$, M($E'$) holds, M($F$) holds, and $\nu$ has local uniformization on $F$. The proof does not use Section 3.47, Proposition 3.50.7, [Nar21], [NN], [Ful93] or [Har, Chapter I, Theorem 1.8A].

Status: a result of this project. It uses steps (i) to (v) of the proof of Theorem 5.1.1 up to the property HR($F$), which do not use Section 3.47, and Corollary 5.14.5. It carries the cited input of these steps (Remark 5.14.8). The proof is not yet in a journal, and no outside expert has read it.

Lean: M($F$) and local uniformization are proved in Lean for each prime $p$ by another route, through Target T1 with $r = m$: `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#712, Volume 9, Theorem 4.8.24) and `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#667). The Lean proof of M($F$) uses the T1 descent, Corollary 5.9.4, part 1, Proposition 5.9.2, Lemma 5.9.3 and Theorem 5.10.3. It does not use steps (iii) to (v) of the proof of Theorem 5.1.1 or Corollary 5.14.5. The statements about $E' = k(x, W)$ are not in Lean. No reader outside the project has checked these Lean proofs.

*Proof.* By step (i), the values $\nu(x_1), \dots, \nu(x_m)$ form a basis of $G$, so $\Gamma = G$. If $\lambda = \infty$, the proof of Proposition 3.55.19 up to its last sentence gives $k(x, t') \subseteq F \subseteq k(x, t')^h$ (step (iv)). If $\lambda < \infty$, Theorem 5.5.3 gives $V'' \in F$ with $k(x, V'') \subseteq F \subseteq k(x, V'')^h$ (step (v)). In both cases the hypotheses of Corollary 5.14.5 hold with $t = W$, because $\Gamma_F = G = \bigoplus_i\mathbb{Z}\nu(x_i)$. The proof of Corollary 5.14.5 shows that $E'$ is in Setting RF with $\Gamma = \Gamma_0$, and it gives M($E'$), M($F$) and local uniformization. $\square$

### Comparison and the outside input

**Remark 5.14.7 (comparison with Sections 3.47, 3.58 and 5.9).** (1) Section 3.47 proves case (b) at the level $0$ in Proposition 3.47.8. Its proof uses Proposition 3.46.16, so Theorem 3.46.5 with [Nar21] and [NN, Section 7], and Claim 2 uses [Har, Chapter I, Theorem 1.8A]. Proposition 3.50.7 adds [Ful93, Section 2.6] through its Status. Its step (3) gives (1) uses only Theorem 3.47.2, part 3, and Lemma 3.45.8, so [Ful93] enters there only through Theorem 3.47.2. Theorem 5.14.4 replaces Theorem 3.47.2, part 3, in this step when $\Gamma = \Gamma_0$, and Corollary 5.14.5 is the result.

(2) Remark 3.58.10 notes that Theorem 3.58.7 over the base $K_0$ gives M($E$) in case (b) at the level $0$. That route takes the transcendental type from Volume 5, Corollary 4.5.6, and it needs M($K_0$). For $m \ge 2$ Section 3.58 takes M($K_0$) from Theorem 3.47.2 in case V, that is, from Proposition 3.47.9, so from the toric chart of Proposition 3.47.5 with [Ful93, Section 2.6] and [Har, Chapter I, Theorem 1.8A]. For $m = 1$ it is direct, as in Example 3.45.13, part 3. The route of this section does not need M($K_0$). Lemma 5.14.2 gives the transcendental type from Lemma 5.11.1, without [Kuh10] and without [Kap42], and Theorem 5.14.3 makes one chart for $E$ at once.

(3) Theorem 5.14.3 contains the conclusion of Proposition 5.9.2 for the fields $E' = k(x, W)$ of Corollary 5.9.4. In Proposition 5.9.2 the sequence $(b_r)$ is the sequence of the truncations of the support of $W$, and Step 1 of its proof uses Theorem 4.2.6, so [Kap42, Theorem 3], when $\delta < \infty$. Theorem 5.14.3 needs no support, it holds for each field in Setting RF with $\Gamma = \Gamma_0$, and it does not use [Kap42]. With Corollary 5.10.5, Sections 5.9 and 5.10 already gave the finitely generated case of Theorem 5.1.1 without Section 3.47, but the Status of Theorem 5.1.1 still listed Theorem 3.47.2 for it. Corollary 5.14.6 gives this case from the proof in Section 5.5 directly.

(4) The suggested route of the research notes had three steps: rank one puts $K_0^h$ in the completion, so the sequence $(b_r)$ has no limit in $K_0^h$; the defectlessness of $K_0^h$ (Corollary 5.12.4) gives algebraic maximality, and [Kap42, Theorem 3] gives the transcendental type; a Taylor expansion at $b_r$ gives a chart. Lemma 5.14.2, part 1, is the first step. For the second step we use Lemma 5.11.1, part 2, which gives algebraic maximality and the transcendental type together, from Volume 5, Theorem 4.5.24, and Lemma 6.23.3. So [Kap42, Theorem 3] is not needed here. Theorem 5.14.3 is the third step.

Status: a reading inside the project. It had no second reader.

Lean: not in Lean (tamnd/singularity-lean#580)

**Remark 5.14.8 (the outside input of Theorem 5.1.1).** With Theorem 5.13.11 for a group $G$ that is not finitely generated and Corollary 5.14.6 for a finitely generated $G$, the proof of Theorem 5.1.1 at the end of Section 5.5 has this outside input, and no other.

1. [Kap42, Theorem 3], in the form of Theorem 4.2.6. It is used in Section 5.3, in Lemma 5.4.2, part 1, in Lemma 5.4.3 (through Proposition 5.4.8 and Lemma 4.5.18) and in Lemma 5.5.2, step (d), as Section 5.12 lists after Remark 5.12.6. Lemma 5.5.2 gives the value group of $k(x, W)$, which Theorem 5.5.3 needs in step (v). Section 5.7 gives the conclusion of Theorem 5.3.7 without it (Theorem 5.7.9), but the proof of Theorem 5.1.1 does not use that section, and Lemmas 5.4.2 and 5.5.2 still cite Theorem 4.2.6.
2. [Har, Chapter I, Theorem 4.8A, and Chapter II, Theorem 8.6A] and [Mat, Section 26], through Lemma 3.55.5, in step (ii) (Proposition 3.55.7) and in step (iv).
3. [Mat, Theorems 14.4, 15.1, 17.8, 23.1 and 23.7], through Lemma 5.13.7, in Theorem 5.13.11, so only when $G$ is not finitely generated.
4. The standard facts of Section 5.1, the quoted input, items 3 to 5: the Hahn field is henselian, Hensel's lemma, Krasner's lemma, the fundamental inequality, henselizations, the theorem of Ostrowski, the theorem of Lucas, the facts (St1) to (St6) of Section 4.5, and facts (a) to (c) of Section 3.45 (fact (c) is Krasner's lemma). The proof does not use Lemma 3.45.8 or facts (d) to (f) of Section 3.45: Corollary 5.10.4 gives M($F$) from facts (a) and (b).

The proof also rests on these results of this project, which had no outside reading: Volume 5, Theorem 4.5.24, and Lemma 6.23.3, through Section 5.11; Theorem 5.12.3, Corollary 5.12.4 and Proposition 5.12.5; Theorem 5.13.11 with Lemma 5.13.7 and Theorem 5.13.10; and Theorems 5.14.3 and 5.14.4 with Corollaries 5.14.5 and 5.14.6. It uses the lattice lemma, Lemma 3.48.5, which is known (Volume 5, Lemma 2.1.4), with an elementary second proof in Volume 5 that is in Lean. The proof uses neither [Kuh10, Theorem 1.1], [Kuh10b, Proposition 2.8], [Nar21], [NN], [Ful93] nor [Har, Chapter I, Theorem 1.8A]. So input (b) of the former Status of Theorem 5.1.1 is no longer needed. Theorem 5.1.1 is a result of this project with no outside check. This remark does not claim that Target T2 or the open problem is solved.

Status: a reading of the proof of Theorem 5.1.1 inside the project. The reading may miss a place that cites an outside result without its number. It had no second reader.

Lean: not in Lean (tamnd/singularity-lean#580)

### The converse at the level zero

**Lemma 5.14.9 (case (b) at the level zero has the full value group).** Let $E = K_0(y)$ be in Setting RF. We do not assume that $\Gamma = \Gamma_0$. Assume that $S = \nu(y - K_0)$ has no largest element, that is, the outcome (P) of Proposition 3.46.11 with $l = 0$ (case (b) at the level $0$). Then $\Gamma = \Gamma_0$, and $E | K_0$ is immediate.

Status: a result of this project. Its inputs are Lemma 5.11.1, part 2, Lemma 4.2.22 and facts (a) and (b) of Section 3.45. It does not use Theorem 3.46.15, [Kuh10], [Nar21] or [NN]. So it also gives the implication (ii) gives (i) of Remark 3.58.10 without Theorem 3.46.15. We do not claim that the statement is new. The proof is not yet in a journal, and no outside expert has read it.

Lean: not in Lean (tamnd/singularity-lean#580)

*Proof.* The paragraph after the setting gives $\nu(K_0^\times) = \Gamma_0$ and the residue field $k$ of $K_0$. It does not use the hypothesis $\Gamma = \Gamma_0$. Also $\delta = \sup S$ is defined as before.

Step 1 (the sequence). The set $S$ has no largest element. Choose $s_1 < s_2 < \cdots$ in $S$ with $\sup_rs_r = \delta$ as in the proof of Lemma 5.14.1, part 4, and choose $b_r \in K_0$ with $\nu(y - b_r) = s_r$. Put $\gamma_r = s_r$. The computation there does not use $\Gamma = \Gamma_0$. It gives $\nu(b_{r'} - b_r) = \gamma_r$ for $r < r'$. So $(b_r)$ is a pseudo Cauchy sequence in $K_0$, and $y$ is a limit of it.

Step 2 (no limit in $K_0^h$). The proof of Lemma 5.14.2, part 1, uses only facts (a) and (b) of Section 3.45, the equality $\nu(b_{r + 1} - b_r) = \gamma_r$ and the fact that $S$ has no largest element. It does not use $\Gamma = \Gamma_0$. So $(b_r)$ has no limit in $K_0^h$.

Step 3 (the transcendental type). Apply Lemma 5.11.1 with $N = E^h$, $w_i = u_i$ and $K' = K_0$, as in the proof of Lemma 5.14.2, part 2. The field $E^h$ is henselian, it contains $k$, and $\nu$ is trivial on $k$ with real values. The values $\nu(u_i)$ are linearly independent over $\mathbb{Q}$. Also $h_N(K_0) = K_0^h$. By Lemma 5.11.1, part 2, the sequence $(b_r)$ is of transcendental type in $K_0^h$.

Step 4 (the values). Let $P \in K_0[X]$ be nonzero. Lemma 4.2.22 applies with $L = K_0^h$, $a_r = b_r$ and $z = y$, because $\gamma_r$ increases strictly. It gives $P(y) \ne 0$, and $\nu(P(y))$ is the value of $\nu(P(b_r))$ for each large $r$. This value is finite, so $P(b_r) \in K_0^\times$ for each large $r$. So $\nu(P(y)) = \nu(P(b_r)) \in \nu(K_0^\times) = \Gamma_0$. Each element of $E^\times$ is $P(y)/Q(y)$ with nonzero $P, Q \in K_0[X]$. So $\Gamma \subseteq \Gamma_0$. Also $\Gamma_0 \subseteq \Gamma$, so $\Gamma = \Gamma_0$. The residue field of $E$ is $k$ by Setting RF, and $k$ is the residue field of $K_0$. So $E | K_0$ is immediate. $\square$

With Lemma 5.14.1, part 2, a field in Setting RF is in case (b) at the level $0$ if and only if $\Gamma = \Gamma_0$. So Theorems 5.14.3 and 5.14.4 hold for each field in case (b) at the level $0$.

### What this section does not prove

- It does not prove Theorem 3.47.2 in case (b) at a level $l \ge 1$. There the value group is larger than $\Gamma_0$, and $\nu(y - b)$ need not be the value of a Laurent monomial. The proof of Theorem 5.1.1 avoids this case by step (i) (Remark 5.5.5).
- It does not prove case V or case (a) of Theorem 3.47.2. Theorem 5.13.11 treats case (a).
- It does not remove [Kap42, Theorem 3] from Theorem 5.1.1. It only does not add it. Lemmas 5.4.2 and 5.5.2 still cite Theorem 4.2.6.
- It does not give a proof that an outside expert has read. The text had no check by a reader of the project who did not write it.
- It does not treat the wild case, and it does not prove local uniformization in positive characteristic in general. It does not claim that Target T2 or the open problem is solved.

### Status

- Lemma 5.14.1 is elementary. Lemma 5.14.2, Theorems 5.14.3 and 5.14.4, Corollaries 5.14.5 and 5.14.6 and Lemma 5.14.9 are results of this project with full written proofs. They are not in a journal, and no outside expert has read them.
- Their inputs are Lemma 5.11.1, part 2 (so Volume 5, Theorem 4.5.24, and Lemma 6.23.3), Lemma 4.2.22, Lemma 3.48.5 (known, Volume 5, Lemma 2.1.4), Lemma 5.9.3, Lemma 3.45.6, Corollary 5.10.4, and facts (a) and (b) of Section 3.45. Corollary 5.14.6 also uses steps (i) to (v) of the proof of Theorem 5.1.1 up to HR($F$).
- Remarks 5.14.7 and 5.14.8 are readings inside the project with no second reader.
- With this section the proof of Theorem 5.1.1 no longer uses Theorem 3.47.2, Proposition 3.50.7, [Nar21], [NN, Section 7], [Ful93, Section 2.6] or [Har, Chapter I, Theorem 1.8A]. Section 5.5 now cites Corollary 5.14.6 in step (vi) of the proof.
- Parts of Theorem 5.14.3 are in Lean, for $y$ with a support as in Proposition 5.9.2: the monomial form (`Singularity.T2FiniteChainM.exists_monomialForm`) and the ring of the chart (`Singularity.T2FiniteChainM.exists_isState_of_injective`), from tamnd/singularity-lean#610, merged. The Lean proof uses fact (M1) of Section 3.55 in place of Lemma 5.14.2. M and local uniformization in Theorem 5.14.4, part 2, and Corollaries 5.14.5 and 5.14.6 are proved in Lean for each prime $p$ by another route, through Target T1 (tamnd/singularity-lean#667 and #712, Volume 9, Section 4.8). No reader outside the project has checked these Lean proofs. The other statements of this section are not in Lean. The map has no nodes for these statements yet.

### Notes and references

The section comes from the research notes on the finitely generated case. The notes propose the route of Remark 5.14.7, part 4. We changed the notes in these points. The notes use the defectlessness of $K_0^h$ and [Kap42, Theorem 3] for the transcendental type. Lemma 5.11.1, part 2, gives it directly, so the section does not use [Kap42]. The notes take the sequence $(b_r)$ in $K_0$. Lemma 5.14.1, part 3, puts it in $L_0$, so that the Taylor expansion has Laurent polynomials as coefficients and Lemma 3.48.5 applies to their exponents. The notes do not say that each large index $r$ works for a given finite set. Lemma 5.14.2, part 3, gives this.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Theorem 3 is named in Remarks 5.14.7 and 5.14.8. The proofs of this section do not use it.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Named in Remarks 5.14.7 and 5.14.8. The proofs of this section do not use it.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations and the henselian property of complete fields of rank one, as facts (a) and (b) of Section 3.45, in Lemma 5.14.2, part 1. The section numbers were not compared.
- [Ful93] W. Fulton, Introduction to Toric Varieties. Named in Remark 5.14.7 because Lemma 3.47.4 and Lemma 3.50.2 cite Section 2.6. The proofs of this section do not use it. The proof of Lemma 3.48.5 in Section 3.48 cites it, and the second proof of Volume 5, Lemma 2.1.4, does not.
- [Har] R. Hartshorne, Algebraic Geometry. Chapter I, Theorem 1.8A, is named in Remark 5.14.7 because Propositions 3.47.5 and 3.47.8 use it. Chapter I, Theorem 4.8A, and Chapter II, Theorem 8.6A, are named in Remark 5.14.8. The proofs of this section do not use them.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Section 26 and Theorems 14.4, 15.1, 17.8, 23.1 and 23.7 are named in Remark 5.14.8. The proofs of this section do not use them. [Nar21] and [NN, Section 7] are the sources that Section 3.46 cites for Theorem 3.46.5. They are named in Remark 5.14.7 only.
